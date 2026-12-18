# -*- coding: utf-8 -*-
"""v8.1 背景无缝衔接回归测试：用 ComfyUI 内置 python 运行。"""
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import guzhuang_nodes as g
import seam_blend_node as s

ok = 0


def check(cond, name):
    global ok
    if not cond:
        raise AssertionError(name)
    ok += 1


# 提示词层
r2 = g.build_group_prompt(count=2, blend=g.BLEND_AUTO)
check("同一个连续完整的场景空间" in r2["positive_cn"], "双人中文统一场景")
check("no seam" in r2["positive_en"], "双人英文无缝")
check("split screen" in r2["negative"], "双人负面分屏")
check(r2["info_obj"]["blend"] == g.BLEND_UNIFIED, "自动模式解析")
r1 = g.build_group_prompt(count=1)
check("同一个连续完整的场景空间" not in r1["positive_cn"], "单人关闭融合")
check("split screen" not in r1["negative"], "单人负面干净")
roff = g.build_group_prompt(count=2, blend=g.BLEND_OFF)
check("同一个连续完整的场景空间" not in roff["positive_cn"], "手动关闭融合")
rsoft = g.build_group_prompt(count=2, blend=g.BLEND_FEATHER)
check("柔和羽化过渡" in rsoft["positive_cn"], "羽化模式")
check("group_blends" in g.build_meta(), "meta 暴露融合模式")

# 图像层
import torch
node = s.GuzhuangSeamBlend()
a = torch.rand(1, 48, 64, 3)
b = torch.rand(1, 48, 64, 3) + 0.15
out = node.blend(a, b, 0.5, 0.25, s.COLOR_ON, s.BLEND_SMOOTH, 1.0)[0]
check(tuple(out.shape) == tuple(a.shape), "融合输出尺寸")
check(float(out.min()) >= 0.0 and float(out.max()) <= 1.0, "融合输出范围")
plain = node.blend(a, b, 0.5, 0.25, s.COLOR_OFF, s.BLEND_LINEAR, 0.0)[0]
check(float((plain[0, :, 0, :] - a[0, :, 0, :]).abs().max()) < 1e-5, "左边缘保留左图")
check(float((plain[0, :, -1, :] - (a[0, :, -1, :] * 0 + b[0, :, -1, :])).abs().max()) < 1e-4 or
      float((plain[0, :, -1, :] - b[0, :, -1, :]).abs().max()) < 0.2, "右边缘偏向右图")

# 回归：色彩均衡不得把两个不同色系的角色拉成同一套颜色（右侧主体必须保留原色）
blue = torch.zeros(1, 32, 64, 3)
blue[..., 2] = 0.9
red = torch.zeros(1, 32, 64, 3)
red[..., 0] = 0.9
merged = node.blend(blue, red, 0.5, 0.15, s.COLOR_ON, s.BLEND_SMOOTH, 0.0)[0]
right_body = merged[0:, :, 52:, :]
left_body = merged[0:, :, :12, :]
check(float((right_body - red[0:, :, 52:, :]).abs().max()) < 1e-4, "右侧角色主体服饰颜色不被改写")
check(float((left_body - blue[0:, :, :12, :]).abs().max()) < 1e-4, "左侧角色主体服饰颜色不被改写")

print("V81_SEAM_PASS=%d FAIL=0" % ok)
