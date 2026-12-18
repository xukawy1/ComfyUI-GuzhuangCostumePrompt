# -*- coding: utf-8 -*-
"""v4.6 历代肚兜考据系列测试"""
import json, io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guzhuang_nodes as g

P = F = 0
def ck(cond, msg):
    global P, F
    if cond: P += 1
    else: F += 1; print("FAIL:", msg)

d = json.load(io.open(os.path.join(HERE,"style_data.json"), encoding="utf-8"))
cat = d["elements"]["古风肚兜抹胸"]
items = cat["items"]

ck(d["version"] == "4.6", "version")
ck(len(items) == 25, "肚兜25款")
ck(len(g._load()["elements"]["古风肚兜抹胸"]["items"]) == 25, "_load 25款")

DYNASTY = [
    ("先秦素麻帕腹","帕腹"),("汉绛纱抱腹","抱腹"),("汉素锦心衣","心衣"),
    ("魏晋彩缯两裆","两裆"),("南北朝绣纹裲裆","裲裆"),("唐织金诃子","诃子"),
    ("唐藕荷诃子","诃子"),("宋素罗抹胸","抹胸"),("宋藕荷绣花抹胸","抹胸"),
    ("明织金主腰","主腰"),("明莲纹主腰","主腰"),("清如意云肩肚兜","肚兜"),
    ("清五毒纹肚兜","肚兜"),("清莲生贵子肚兜","肚兜"),
]
names = {it["name"] for it in items}
for nm, _ in DYNASTY:
    ck(nm in names, "存在款:"+nm)
    it = next(x for x in items if x["name"]==nm)
    ck(len(it["cn"]) >= 150, "cn长度:"+nm)
    ck(len(it["en"]) >= 500, "en长度:"+nm)
    ck(not re.findall(r"[A-Za-z]", it["cn"]), "cn无英文:"+nm)
    ck(not re.findall(r"[\u4e00-\u9fff]", it["en"]), "en无中文:"+nm)
    r = g._match_elements(elements_text=nm)
    ck("古风肚兜抹胸" in r["categories"], "分类命中:"+nm)
    ck(nm in [i["name"] for _,i in r["selected"]], "精确命中:"+nm)
    out = g.build_prompt(elements=nm)
    blob = json.dumps(out, ensure_ascii=False) if isinstance(out,dict) else str(out)
    ck(nm in blob, "进提示词:"+nm)

for a in ["帕腹","抱腹","心衣","两裆","裲裆","主腰","兜肚","亵衣"]:
    ck(a in cat["aliases"], "别名:"+a)
    r = g._match_elements(elements_text=a)
    ck("古风肚兜抹胸" in r["categories"], "别名命中:"+a)

# 多款组合 + 分类全量
ck(len(g._match_elements(elements_text="唐织金诃子; 明织金主腰")["selected"]) == 2, "多款组合")
ck(len(g._match_elements(classify="古风肚兜抹胸", mode=g.ELEMENT_MODE_ALL)["selected"]) == 25, "分类全量25")

# 节点注册（映射在 __init__.py，此处验证类可导入）
ck(hasattr(g, "GuzhuangCostumePrompt"), "节点类注册")

print("\n结果: PASS={} FAIL={}".format(P,F))
sys.exit(1 if F else 0)
