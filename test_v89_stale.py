# -*- coding: utf-8 -*-
"""v8.9 回归：人数变更后残留的陈旧手动预览文本必须被丢弃，正常手动文本不误伤。"""
import sys
sys.path.insert(0, "G:/ComfyUI-aki-v3.2/ComfyUI/custom_nodes/ComfyUI-GuzhuangCostumePrompt")
import guzhuang_nodes as g

ok = 0
def check(cond, msg):
    global ok
    assert cond, "FAIL: " + msg
    ok += 1

chars = [{"preset": "武媚娘传奇·花冠唐装", "keywords": "", "elements": "女侠短打劲装"}]

# 1) 真实历史陈旧文本：人数=1，文本却是"一人同框+群像" -> 丢弃
stale = ("电影级写实摄影，一人同框，多人扇形展开构图，人物依次排开、错落有致，群像气势恢宏，"
         "画面人物：武媚娘传奇同款唐宫美人，红唇额间花钿。全身镜头。")
r = g.build_group_prompt(count=1, characters=chars, manual_cn=stale)
check(r["positive_cn"] != stale, "陈旧群像文本应被丢弃")
check("群像" not in r["positive_cn"] and "单人居中" in r["positive_cn"], "改为单人构图")

# 2) 声明人数不符：文本"三人同框"但人数=2 -> 丢弃
stale3 = "三人同框，甲、乙、丙依次排开，画面人物：某某。全身镜头。"
r = g.build_group_prompt(count=2, characters=chars + chars, manual_cn=stale3)
check(r["positive_cn"] != stale3, "3人陈旧文本在2人时应丢弃")
check("两人同框" in r["positive_cn"], "改为2人构图")

# 3) 正常手动文本（人数相符、无群体残留词）-> 保留，不误伤
good = "单人，冷艳侠女立于竹林，手持长剑，回眸。电影级写实，全身镜头。"
r = g.build_group_prompt(count=1, characters=chars, manual_cn=good)
check(r["positive_cn"] == good, "人数相符的正常手动文本应原样保留")

# 4) 2人正常手动文本保留
good2 = "两人同框，左侧女子抚琴、右侧女子焚香，古风雅集。全身镜头。"
r = g.build_group_prompt(count=2, characters=chars + chars, manual_cn=good2)
check(r["positive_cn"] == good2, "2人正常手动文本应原样保留")

# 5) 空文本 -> 走自动
r = g.build_group_prompt(count=1, characters=chars, manual_cn="")
check("单人居中" in r["positive_cn"], "空文本走自动单人")

print("V89_STALE_PASS=%d FAIL=0" % ok)
