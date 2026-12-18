# -*- coding: utf-8 -*-
"""v8.1 图像级接缝融合节点：消除双人/多人图中间的硬分界线。

思路：
  1) 在接缝两侧取样做逐通道色彩均衡（消除"一边暖一边冷"的断层）；
  2) 用可调宽度的平滑/线性渐变遮罩做交叉淡化（消除竖直硬切）；
  3) 可选在接缝带内做轻微柔化，抹掉残留的 1px 边线。
只依赖 ComfyUI 自带的 torch，不依赖第三方节点。
"""

import torch
import torch.nn.functional as F

BLEND_SMOOTH = "平滑（推荐）"
BLEND_LINEAR = "线性"
BLEND_CURVES = [BLEND_SMOOTH, BLEND_LINEAR]

COLOR_ON = "开启（推荐）"
COLOR_OFF = "关闭"
COLOR_MODES = [COLOR_ON, COLOR_OFF]


def _match_color(left, right, seam, feather):
    """让右图在接缝附近的颜色统计贴近左图，仅做温和增益/偏置，避免整体变色。"""
    w = left.shape[-1]  # NCHW
    band = max(8, int(w * 0.06))
    half = feather * w / 2.0
    ls = int(max(0.0, seam * w - half - band))
    le = int(min(w, seam * w - half))
    rs = int(min(w - 1, seam * w + half))
    re = int(min(w, seam * w + half + band))
    if le - ls < 4 or re - rs < 4:
        ls, le, rs, re = 0, w // 2, w // 2, w

    # 注意：这里是 NCHW，宽度在最后一个维度，必须切 [..., :, x0:x1]；
    # 之前写成 [..., x0:x1, :] 切到了高度，纯色/窄图会出现空切片 -> std=NaN -> 整图 NaN。
    lm = left[..., :, ls:le].mean(dim=(0, 2, 3))
    rm = right[..., :, rs:re].mean(dim=(0, 2, 3))
    ld = left[..., :, ls:le].std(dim=(0, 2, 3))
    rd = right[..., :, rs:re].std(dim=(0, 2, 3))
    eps = 1e-4
    gain = (ld + eps) / (rd + eps)
    gain = torch.clamp(gain, 0.6, 1.6)
    bias = lm - rm * gain
    bias = torch.clamp(bias, -0.25, 0.25)
    return torch.clamp(right * gain.view(1, -1, 1, 1) + bias.view(1, -1, 1, 1), 0.0, 1.0)


class GuzhuangSeamBlend:
    """把左右两张图按渐变遮罩无缝融合，专治双人/多人画面中间的分界线。"""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "左侧图像": ("IMAGE", {"tooltip": "接缝左侧人物/背景图（作为色彩基准）。"}),
                "右侧图像": ("IMAGE", {"tooltip": "接缝右侧人物/背景图（尺寸不同会自动缩放对齐）。"}),
            },
            "optional": {
                "接缝位置": ("FLOAT", {"default": 0.5, "min": 0.05, "max": 0.95, "step": 0.01,
                                   "tooltip": "接缝在画面宽度的相对位置，0.5 为正中间。"}),
                "融合宽度": ("FLOAT", {"default": 0.15, "min": 0.02, "max": 0.8, "step": 0.01,
                                   "tooltip": "交叉淡化带占画面宽度的比例；分界越硬调越大，建议 0.08~0.22。过大时两人靠近的手臂/衣服会被混叠。"}),
                "色彩均衡": (COLOR_MODES, {"default": COLOR_ON,
                                       "tooltip": "仅在接缝附近做色彩对齐；不会改变角色主体服饰颜色。"}),
                "羽化曲线": (BLEND_CURVES, {"default": BLEND_SMOOTH}),
                "边缘柔化": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 12.0, "step": 0.5,
                                   "tooltip": "仅在接缝带内轻微软化残留细线；0=关闭。"}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("无缝融合图像",)
    FUNCTION = "blend"
    CATEGORY = "古装提示词/图像后期"
    DESCRIPTION = "【v8.1 新增】双人/多人画面接缝融合：接缝两侧色彩均衡 + 渐变羽化遮罩 + 带内柔化，消除中间竖直分界线。"

    def blend(self, 左侧图像, 右侧图像, 接缝位置=0.5, 融合宽度=0.15,
              色彩均衡=COLOR_ON, 羽化曲线=BLEND_SMOOTH, 边缘柔化=1.0):
        left = 左侧图像
        right = 右侧图像
        if left is None or right is None:
            raise ValueError("左右两侧图像都不能为空")

        # 统一 batch 与尺寸（NCHW）
        left_nchw = left.permute(0, 3, 1, 2)
        right_nchw = right.permute(0, 3, 1, 2)
        if right_nchw.shape[2:] != left_nchw.shape[2:]:
            right_nchw = F.interpolate(right_nchw, size=left_nchw.shape[2:], mode="bicubic", align_corners=False)
        if right_nchw.shape[0] != left_nchw.shape[0]:
            right_nchw = right_nchw[:1].repeat(left_nchw.shape[0], 1, 1, 1)
        left_nchw = left_nchw.to(torch.float32)
        right_nchw = right_nchw.to(torch.float32)

        seam = float(max(0.05, min(0.95, 接缝位置)))
        feather = float(max(0.02, min(0.8, 融合宽度)))
        start = max(0.0, seam - feather / 2.0)
        end = min(1.0, seam + feather / 2.0)
        if end <= start:
            end = min(1.0, start + 1e-3)

        w = left_nchw.shape[-1]
        xs = torch.linspace(0.0, 1.0, steps=w, device=left_nchw.device).view(1, 1, 1, w)

        if 色彩均衡 == COLOR_ON:
            # 关键修复：色彩对齐只作用在接缝带内，绝不改动角色主体的服饰颜色。
            # 之前直接替换整张右图，导致两个不同色系的角色被拉成同一套颜色。
            right_matched = _match_color(left_nchw, right_nchw, seam, feather)
            color_w = (1.0 - ((xs - seam) / max(feather * 1.2, 1e-3)).abs()).clamp(0.0, 1.0)
            right_nchw = right_nchw * (1.0 - color_w) + right_matched * color_w

        t = ((xs - start) / (end - start)).clamp(0.0, 1.0)
        if 羽化曲线 == BLEND_LINEAR:
            mask = 1.0 - t
        else:
            mask = 1.0 - (t * t * (3.0 - 2.0 * t))
        out = left_nchw * mask + right_nchw * (1.0 - mask)

        soften = float(边缘柔化 or 0.0)
        if soften > 0:
            r = int(round(soften))
            k = max(3, r * 2 + 1)
            blurred = F.avg_pool2d(out, kernel_size=k, stride=1, padding=k // 2)
            band = (1.0 - ((xs - seam) / max(feather * 0.75, 1e-3)).abs()).clamp(0.0, 1.0)
            out = out * (1.0 - band) + blurred * band

        return (torch.clamp(out, 0.0, 1.0).permute(0, 2, 3, 1),)


NODE_CLASS_MAPPINGS = {"GuzhuangSeamBlend": GuzhuangSeamBlend}
NODE_DISPLAY_NAME_MAPPINGS = {"GuzhuangSeamBlend": "古装画面无缝融合（接缝消除）"}
