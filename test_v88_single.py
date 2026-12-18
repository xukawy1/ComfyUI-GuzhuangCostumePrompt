# -*- coding: utf-8 -*-
"""v8.8 回归：多人节点人数=1 时必须生成单人提示词，绝不套用多人构图模板。"""
import sys
sys.path.insert(0, "G:/ComfyUI-aki-v3.2/ComfyUI/custom_nodes/ComfyUI-GuzhuangCostumePrompt")
import guzhuang_nodes as g

ok = 0
def check(cond, msg):
    global ok
    assert cond, "FAIL: " + msg
    ok += 1

chars = [{"preset": "杨贵妃", "keywords": "", "elements": ""}]

# 1) 1 人：中文不得含任何多人构图词
r1 = g.build_group_prompt(count=1, characters=chars, manual_cn="")
cn, en = r1["positive_cn"], r1["positive_en"]
for w in ["多人", "群像", "排开", "扇形", "同框", "依次", "人物依次"]:
    check(w not in cn, "单人中文不应含 '%s'" % w)
for w in ["figures in one frame", "group composition", "group portrait", "arranged in sequence"]:
    check(w not in en, "单人英文不应含 '%s'" % w)
check("单人" in cn, "单人中文应含'单人'")
check("无其他人物" in cn, "单人应明确'无其他人物'")
check("a single figure" in en and "no other people" in en, "单人英文应明确 single/no other people")
check(r1["info_obj"]["count"] == 1, "info.count=1")
check(r1["info_obj"]["layout"] == g.GROUP_SINGLE_LAYOUT, "单人走专用构图")
check(r1["info_obj"]["blend"] == g.BLEND_OFF, "单人关闭背景融合")
check("split screen" not in r1["negative"], "单人负面词无拼接缝")

# 2) 即使手动选了多人构图，1 人也强制单人（防止下拉残留）
r1b = g.build_group_prompt(count=1, characters=chars, manual_cn="", layout="多人扇形展开")
check("群像" not in r1b["positive_cn"] and "扇形" not in r1b["positive_cn"],
      "手动选多人构图时 1 人也必须降级为单人")
check(r1b["info_obj"]["layout"] == g.GROUP_SINGLE_LAYOUT, "手动多人构图被单人覆盖")

# 3) 2/3 人仍保留多人构图（不能误伤）
r2 = g.build_group_prompt(count=2, characters=chars + chars, manual_cn="")
check("两人同框" in r2["positive_cn"], "2人仍为'两人同框'")
check("同框" in r2["positive_cn"], "2人保留同框构图")
r3 = g.build_group_prompt(count=3, characters=chars + chars + chars, manual_cn="")
check("三人同框" in r3["positive_cn"], "3人仍为'三人同框'")
check("品字形" in r3["positive_cn"], "3人保留品字形构图")
check(r3["info_obj"]["blend"] == g.BLEND_UNIFIED, "3人自动开启统一背景")

print("V88_SINGLE_PASS=%d FAIL=0" % ok)
