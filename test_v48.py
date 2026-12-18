# -*- coding: utf-8 -*-
"""v4.8 新中式肚兜样式全集（43款）测试"""
import json, io, os, re, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guzhuang_nodes as g

P = F = 0
def ck(cond, msg):
    global P, F
    if cond: P += 1
    else: F += 1; print("FAIL:", msg)

d = json.load(io.open(os.path.join(HERE, "style_data.json"), encoding="utf-8"))
cat = d["elements"]["古风肚兜抹胸"]
items = cat["items"]
names = {it["name"] for it in items}

ck(d["version"] == "4.8", "version v4.8")
ck(len(items) == 82, "肚兜82款(39旧+43新)")
ck(len(g._load()["elements"]["古风肚兜抹胸"]["items"]) == 82, "_load 82款")

# v4.8 新增43款
NEW = [
    "方胜几何织锦肚兜","心形桃花刺绣肚兜","花瓣形牡丹织金肚兜","交叉挂脖缠枝莲肚兜",
    "单肩斜带墨绿肚兜","抹胸式金边团花肚兜","香云纱暗纹肚兜","苏绣双面绣肚兜",
    "缂丝百花肚兜","蕾丝镂空藕荷肚兜","扎染蓝白肚兜","金丝绒酒红肚兜","欧根纱叠层肚兜",
    "海水江崖龙纹肚兜","麒麟送子肚兜","鸳鸯戏水肚兜","金鱼锦鲤肚兜","宝相花团锦肚兜",
    "孔雀开屏肚兜","梅兰竹菊四君子肚兜","金鱼藻纹如意肚兜","团寿纹朱红肚兜","葫芦藤蔓肚兜",
    "仙鹤祥云肚兜","葡萄松鼠肚兜","鹅黄嫩柳肚兜","茄紫葡萄织金肚兜","孔雀绿松石肚兜",
    "胭脂红描金肚兜","墨黑描金云龙肚兜","藕粉金线牡丹肚兜","荷塘月色肚兜","竹林清风肚兜",
    "雪映红梅肚兜","水乡蓝印花肚兜","花朝节百花肚兜","月下琉璃肚兜","温泉雾气肚兜",
    "屏风仕女肚兜","端午艾虎五毒肚兜","七夕鹊桥肚兜","中秋玉兔肚兜","上元灯节肚兜",
]
ck(len(NEW) == 43, "新增清单43款")
for nm in NEW:
    ck(nm in names, "存在款:" + nm)
    it = next((x for x in items if x["name"] == nm), None)
    if not it:
        continue
    ck(len(it["cn"]) >= 150, "cn长度:" + nm)
    ck(len(it["en"]) >= 500, "en长度:" + nm)
    ck(not re.findall(r"[A-Za-z]", it["cn"]), "cn无英文:" + nm + " " + str(re.findall(r"[A-Za-z]", it["cn"])[:5]))
    ck(not re.findall(r"[\u4e00-\u9fff]", it["en"]), "en无中文:" + nm + " " + str(re.findall(r"[\u4e00-\u9fff]", it["en"])[:5]))
    r = g._match_elements(elements_text=nm)
    ck("古风肚兜抹胸" in r["categories"], "分类命中:" + nm)
    ck(nm in [i["name"] for _, i in r["selected"]], "精确命中:" + nm)
    out = g.build_prompt(elements=nm)
    ck(bool(out), "build_prompt:" + nm)

# 新别名命中
NEW_ALIASES = ["方胜形","心形肚兜","花瓣形","交叉挂脖","单肩斜带","抹胸式","香云纱","苏绣",
    "缂丝","蕾丝镂空","扎染","金丝绒","欧根纱","海水江崖","麒麟送子","鸳鸯戏水","锦鲤",
    "宝相花","孔雀开屏","四君子","如意纹","团寿","葫芦","仙鹤","葡萄","鹅黄","茄紫",
    "孔雀绿","描金","墨黑","荷塘月色","竹林清风","雪映红梅","蓝印花","花朝节","月下琉璃",
    "温泉","屏风仕女","五毒","七夕","鹊桥","玉兔","上元灯节","花灯"]
for a in NEW_ALIASES:
    ck(a in cat["aliases"], "别名存在:" + a)
    r = g._match_elements(elements_text=a)
    ck("古风肚兜抹胸" in r["categories"], "别名命中分类:" + a)

# 旧款全部保留（向后兼容）
for nm in ["敦煌飞天金凤肚兜","红兜兜正红织锦款","抓拍视角木窗红肚兜","先秦素麻帕腹","汉绛纱抱腹","唐织金诃子","清莲生贵子肚兜"]:
    ck(nm in names, "旧款保留:" + nm)

# 预设/分类数量不变
ck(len(d["presets"]) == 81, "81预设不变")
ck(len(d["elements"]) == 21, "21分类不变")
ck(len(cat["aliases"]) == 72, "肚兜别名72")

print("PASS=%d FAIL=%d" % (P, F))
if F: sys.exit(1)
