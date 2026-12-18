# -*- coding: utf-8 -*-
"""v4.7d 新中式肚兜系列 + 标签墙溢出修复测试"""
import json, io, os, re, sys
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

ck(d["version"] == "4.7d", "version v4.7d")
ck(len(items) == 39, "肚兜39款")
ck(len(g._load()["elements"]["古风肚兜抹胸"]["items"]) == 39, "_load 39款")

NEW = [
    "敦煌飞天金凤肚兜", "红兜兜正红织锦款", "抓拍视角木窗红肚兜", "胭脂杏蕊透绫罗肚兜",
    "喜上眉梢红梅肚兜", "云水尘清月白肚兜", "四季轮转主题肚兜组", "宝蓝织金凤凰肚兜",
    "藕荷金线蝶恋花肚兜", "新中式盘扣立领肚兜上衣", "石榴红喜庆团花肚兜", "水墨青花瓷肚兜",
    "金妆慵懒卧榻肚兜", "织金云肩披帛肚兜",
]
for nm in NEW:
    ck(nm in names, "存在款:" + nm)
    it = next(x for x in items if x["name"] == nm)
    ck(len(it["cn"]) >= 150, "cn长度:" + nm)
    ck(len(it["en"]) >= 500, "en长度:" + nm)
    ck(not re.findall(r"[A-Za-z]", it["cn"]), "cn无英文:" + nm)
    ck(not re.findall(r"[\u4e00-\u9fff]", it["en"]), "en无中文:" + nm)
    r = g._match_elements(elements_text=nm)
    ck("古风肚兜抹胸" in r["categories"], "分类命中:" + nm)
    ck(nm in [i["name"] for _, i in r["selected"]], "精确命中:" + nm)
    out = g.build_prompt(elements=nm)
    ck(bool(out), "build_prompt:" + nm)

# 新别名命中分类
NEW_ALIASES = ["红兜兜", "抓拍视角", "透绫罗", "缎带缚", "胭脂杏蕊", "喜上眉梢",
               "云水尘清", "四季轮转", "飞天伎乐", "金凤纹", "双环髻", "织金云肩"]
for a in NEW_ALIASES:
    ck(a in cat["aliases"], "别名存在:" + a)
    r = g._match_elements(elements_text=a)
    ck("古风肚兜抹胸" in r["categories"], "别名命中分类:" + a)

# 旧朝代款仍在（向后兼容）
OLD = ["先秦素麻帕腹", "汉绛纱抱腹", "唐织金诃子", "宋素罗抹胸", "明织金主腰", "清莲生贵子肚兜"]
for nm in OLD:
    ck(nm in names, "旧款保留:" + nm)

# 预设数量与分类数量不变
ck(len(d["presets"]) == 81, "81预设不变")
ck(len(d["elements"]) == 21, "21分类不变")

# 前端 JS 溢出修复关键点（静态检查）
WEB = os.path.join(HERE, "web", "guzhuang_prompt_ui.js")
js = io.open(WEB, encoding="utf-8").read()
ck("st.wallPx" in js, "JS实测高度变量名")
ck("scrollHeight" in js and "offsetHeight" in js, "JS实测DOM高度")
ck("requestAnimationFrame(function () { relayoutWall" in js, "JS回流后二次测量")
ck("root.style.overflow = \"hidden\"" in js, "JS根容器overflow隐藏兜底")
ck("if (st.wallPx && st.wallPx > 0) return st.wallPx" in js, "JS getHeight优先实测")
ck("document.title = \"NC:" not in js, "JS调试探针已清理")
ck("提示词预览（可修改）:" not in js, "JS全角括号键已修复")
ck("\"提示词预览（可修改）\"" in js, "JS全角括号键加引号")

print("PASS:", P, "| FAIL:", F, "| TOTAL:", P + F)
sys.exit(0 if F == 0 else 1)
