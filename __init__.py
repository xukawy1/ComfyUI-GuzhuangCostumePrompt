# -*- coding: utf-8 -*-
"""ComfyUI 自定义节点：古装服饰提示词 (GuzhuangCostumePrompt)"""

try:
    from .guzhuang_nodes import GuzhuangCostumePrompt, GuzhuangVideoPrompt, GuzhuangGroupPrompt
    from .seam_blend_node import GuzhuangSeamBlend
except ImportError:  # 兼容非包方式加载
    from guzhuang_nodes import GuzhuangCostumePrompt, GuzhuangVideoPrompt, GuzhuangGroupPrompt
    from seam_blend_node import GuzhuangSeamBlend

NODE_CLASS_MAPPINGS = {
    "GuzhuangCostumePrompt": GuzhuangCostumePrompt,
    "GuzhuangVideoPrompt": GuzhuangVideoPrompt,
    "GuzhuangGroupPrompt": GuzhuangGroupPrompt,
    "GuzhuangSeamBlend": GuzhuangSeamBlend,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "GuzhuangCostumePrompt": "古装服饰提示词（图片）",
    "GuzhuangVideoPrompt": "古装视频提示词（视频）",
    "GuzhuangGroupPrompt": "古装多人场景提示词（多人）",
    "GuzhuangSeamBlend": "古装画面无缝融合（接缝消除）",
}

# 前端实时预览扩展（选预设/改参数 → 实时刷新提示词、可编辑预览、自动填关键词）
WEB_DIRECTORY = "./web"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
