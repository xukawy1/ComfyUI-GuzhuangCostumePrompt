# -*- coding: utf-8 -*-
"""v9.0：命中服装类元素时删掉预设自带服饰句；发型/头饰类不删。"""
import sys
sys.path.insert(0, "G:/ComfyUI-aki-v3.2/ComfyUI/custom_nodes/ComfyUI-GuzhuangCostumePrompt")
import guzhuang_nodes as g

ok = 0
def check(cond, msg):
    global ok
    assert cond, "FAIL: " + msg
    ok += 1

P = "唐宫贵妃·杨贵妃"

# 1) 图片节点：选肚兜 -> 删预设衣服句，保留发型/背景，含肚兜
r = g.build_prompt(preset=P, elements="藕荷绣荷花蜻蜓吊带肚兜", seed=1)
cn, en = r["positive_cn"], r["positive_en"]
check("雪白薄纱" not in cn and "齐胸襦裙" not in cn, "选肚兜删预设中文衣服句")
check("She wears a snow-white" not in en, "选肚兜删预设英文衣服句")
check("高髻" in cn and "牡丹" in cn, "保留预设发型句")
check("唐宫" in cn, "保留预设背景句")
check("肚兜" in cn, "含肚兜元素描述")

# 2) 选女仆装（服装类）
r2 = g.build_prompt(preset=P, elements="经典黑白女仆装", seed=1)
check("齐胸襦裙" not in r2["positive_cn"], "女仆装也删预设衣服")
check("女仆装" in r2["positive_cn"], "含女仆装元素")

# 3) 选发饰/发型/冠饰（非服装类）-> 预设衣服保留
for el, word in [("金累丝凤钗", "凤钗"), ("高盘双环髻 中分 额链流苏", "双环髻"), ("点翠翟冠", "翟冠")]:
    rr = g.build_prompt(preset=P, elements=el, seed=1)
    check("齐胸襦裙" in rr["positive_cn"], "选[%s]不删预设衣服" % el)
    check(word in rr["positive_cn"], "含[%s]元素" % el)

# 4) 多选：肚兜 + 发饰 -> 删衣服，两者都在
r4 = g.build_prompt(preset=P, elements="藕荷绣荷花蜻蜓吊带肚兜 金累丝凤钗", seed=1)
check("齐胸襦裙" not in r4["positive_cn"], "肚兜+发饰仍删预设衣服")
check("肚兜" in r4["positive_cn"] and "凤钗" in r4["positive_cn"], "肚兜和发饰都在")

# 5) 多人节点同样去重
chars = [{"preset": P, "keywords": "", "elements": "藕荷绣荷花蜻蜓吊带肚兜"}]
rg = g.build_group_prompt(count=1, characters=chars, manual_cn="")
check("齐胸襦裙" not in rg["positive_cn"], "多人节点选肚兜删预设衣服")
check("肚兜" in rg["positive_cn"], "多人节点含肚兜")

print("V90_DEDUP_PASS=%d FAIL=0" % ok)
