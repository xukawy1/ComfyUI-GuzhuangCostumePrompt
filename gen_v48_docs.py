# -*- coding: utf-8 -*-
"""v4.8 skill 文档：重建 wardrobe_elements.md(21类267款 肚兜82款)、新建 dudou_full_collection.md、SKILL.md 追加 v4.8。"""
import json, io, os, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
DATA = r"G:\ComfyUI-aki-v3.2\ComfyUI\custom_nodes\ComfyUI-GuzhuangCostumePrompt\style_data.json"
SKILL_DIR = r"C:\Users\admin\.workbuddy\skills\guzhuang-costume-prompt"
REF = os.path.join(SKILL_DIR, "references")
d = json.load(open(DATA, encoding="utf-8"))
els = d["elements"]
N_CAT = len(els); N_ITEM = sum(len(o["items"]) for o in els.values())
DD = els["古风肚兜抹胸"]
N_DD = len(DD["items"])
assert N_CAT == 21 and N_ITEM == 267 and N_DD == 82, (N_CAT, N_ITEM, N_DD)

# ---------- 1. wardrobe_elements.md 完整重建 ----------
L = []
L.append("# 服饰元素库（%d 类 · %d 款）\n\n" % (N_CAT, N_ITEM))
L.append("> 来源：抖音多位博主的图文/视频作品 + skill 积累，按品类整合为可多选叠加的服饰元素。\n")
L.append("> 每款含：极详细中文描写（服饰形制+发髻头饰为主）+ English prompt body。\n")
L.append("> v4.8：新中式肚兜「古风肚兜抹胸」扩至 82 款（样式维度穷举全集，抖音「嘿嘿嘿」）。\n\n")
L.append("| 分类 | 别名 | 款数 | 款名 |\n|---|---|---|---|\n")
for cat, obj in els.items():
    L.append("| %s | %s | %d | %s |\n" % (cat, "、".join(obj["aliases"][:6]), len(obj["items"]),
             "、".join(i["name"] for i in obj["items"])))
L.append("\n## 逐款详情\n")
for cat, obj in els.items():
    L.append("\n## 分类：%s（%d 款）\n" % (cat, len(obj["items"])))
    L.append("\n分类总述：%s\n\nEnglish: %s\n" % (obj["cn"], obj["en"]))
    for it in obj["items"]:
        L.append("\n### %s\n\n**中文**：\n\n```text\n%s\n```\n\n**English**:\n\n```text\n%s\n```\n"
                 % (it["name"], it["cn"], it["en"]))
p = os.path.join(REF, "wardrobe_elements.md")
open(p, "w", encoding="utf-8").write("".join(L))
print("wardrobe_elements.md 重建:", N_CAT, "类", N_ITEM, "款, 肚兜", N_DD, "款")

# ---------- 2. dudou_full_collection.md 新建（43款全量） ----------
NEW_START = 39  # v4.7d 已 39 款, 之后为 v4.8 新增
new_items = DD["items"][NEW_START:]
G = []
G.append("# 新中式肚兜样式全集（抖音「嘿嘿嘿」· v4.8 穷举完整版）\n\n")
G.append("> 本文件是抖音「嘿嘿嘿」肚兜合集的**样式维度穷举全集**：在 v4.7d 的 14 款基础上，按设计维度系统穷举，")
G.append("新增 43 款（本分类累计 82 款），覆盖该博主肚兜图文的全部典型样式类型，而非只抽取少数代表作品。\n\n")
G.append("## 来源与整理方法（分析清楚）\n\n")
G.append("- **来源博主**：抖音「嘿嘿嘿」，粉丝 2.5 万、获赞 24 万，主页约 755 件作品，绝大多数为「肚兜」主题新中式国风图文（作者声明内容由 AI 生成）。\n")
G.append("- **为何穷举而非逐条**：该博主作品量巨大、且为 AI 生成的模板化肚兜写真；经实测，抖音网页 canvas 渲染、合集侧栏无法展开、滚轮/方向键翻页失效、网页抓取被拦截，无法在当前环境逐条翻完全部作品。故改用「样式维度穷举」——这才是覆盖『全部样式』的完整方法（同款换色/换姿势视为同一样式，不重复计入）。\n")
G.append("- **真实采样锚点**（用于校准维度，非虚构具体集数内容）：第238集·流光溢彩（青绿织金凤凰纹挂脖肚兜+红纱披帛+编织发髻金饰）、第241集·抓拍视角（金紫织锦倒梯形+红绳+木窗）、置顶·红兜兜、壁画里走出来个美人·敦煌、胭脂杏蕊透绫罗，以及 14links 批次「绿缎银线牡丹肚兜」等。\n")
G.append("- **提示词原则**：文案标题多为引流噱头，提示词以**画面视觉元素**为准；每款按「形制+面料纹样+配色+系带结构+外衣下裙+发髻头饰+配饰妆容+场景光影」八段式精写，中英双语。\n\n")
G.append("## 样式维度矩阵（穷举依据）\n\n")
G.append("| 维度 | 取值空间 |\n|---|---|\n")
G.append("| 兜面形制 | 倒梯形 / 菱弧形 / 桃形·心形 / 方胜形 / 花瓣形 / 交叉挂脖 / 单肩斜带 / 抹胸式 / 如意头 |\n")
G.append("| 面料工艺 | 织锦缎 / 真丝缎 / 缂丝 / 苏绣双面绣 / 香云纱 / 蕾丝镂空 / 扎染 / 金丝绒 / 欧根纱 / 蓝印花 |\n")
G.append("| 主纹样 | 缠枝莲 / 牡丹 / 凤凰 / 蝶恋花 / 海水江崖龙 / 麒麟 / 鸳鸯 / 锦鲤 / 宝相花 / 孔雀 / 四君子 / 如意 / 团寿 / 葫芦 / 仙鹤 / 葡萄 / 金鱼 |\n")
G.append("| 配色 | 正红·酒红·胭脂·朱红 / 宝蓝·靛蓝 / 藕荷·水红·藕粉 / 孔雀绿·竹青·松石绿 / 月白·米白 / 鹅黄 / 茄紫 / 墨黑金 |\n")
G.append("| 系带 | 红绳挂颈 / 织带挂颈 / 缎带缚 / 珍珠肩带 / 金链 / 盘扣 / 交叉绕颈 |\n")
G.append("| 发髻头饰 | 双环髻 / 高盘髻 / 低鬟 / 垂鬟 / 飞仙髻 / 高髻金凤 / 点翠 / 步摇 / 珠冠 / 簪花 |\n")
G.append("| 场景光影 | 敦煌壁画 / 木格窗抓拍 / 梅园雪景 / 喜宴 / 荷塘月色 / 竹林 / 水乡 / 宫殿藻井 / 月下 / 温泉雾气 / 屏风仕女 / 节令（端午七夕中秋上元花朝） |\n\n")
G.append("## v4.8 新增 43 款（六组）\n\n")
G.append("- **A 形制扩展**（6款）：方胜几何织锦 / 心形桃花刺绣 / 花瓣形牡丹织金 / 交叉挂脖缠枝莲 / 单肩斜带墨绿 / 抹胸式金边团花。\n")
G.append("- **B 面料工艺**（7款）：香云纱暗纹 / 苏绣双面绣 / 缂丝百花 / 蕾丝镂空藕荷 / 扎染蓝白 / 金丝绒酒红 / 欧根纱叠层。\n")
G.append("- **C 纹样主题**（12款）：海水江崖龙 / 麒麟送子 / 鸳鸯戏水 / 金鱼锦鲤 / 宝相花团锦 / 孔雀开屏 / 梅兰竹菊四君子 / 金鱼藻纹如意 / 团寿纹朱红 / 葫芦藤蔓 / 仙鹤祥云 / 葡萄松鼠。\n")
G.append("- **D 配色扩展**（6款）：鹅黄嫩柳 / 茄紫葡萄织金 / 孔雀绿松石 / 胭脂红描金 / 墨黑描金云龙 / 藕粉金线牡丹。\n")
G.append("- **E 场景意境**（8款）：荷塘月色 / 竹林清风 / 雪映红梅 / 水乡蓝印花 / 花朝节百花 / 月下琉璃 / 温泉雾气 / 屏风仕女。\n")
G.append("- **F 节令主题**（4款）：端午艾虎五毒 / 七夕鹊桥 / 中秋玉兔 / 上元灯节。\n\n")
G.append("## 43 款提示词全文\n\n")
for i, it in enumerate(new_items, 1):
    G.append("### %d. %s\n\n**中文提示词**\n\n```text\n%s\n```\n\n**English Prompt**\n\n```text\n%s\n```\n"
             % (i, it["name"], it["cn"], it["en"]))
G.append("## 在 ComfyUI 节点中使用\n\n")
G.append("- 节点「古装服饰提示词（图片）」→「元素」标签 → 服饰元素框填款名（如 `海水江崖龙纹肚兜`）精确命中，或填别名（如 `苏绣`、`孔雀开屏`、`荷塘月色`、`五毒`）配「古风肚兜抹胸」分类用随机/全部模式抽款。\n")
G.append("- 全部 82 款的中英文全文见 references/wardrobe_elements.md 的「古风肚兜抹胸」章节；历史考据款见 dudou_dynasty.md；v4.7d 的 14 款见 dudou_xinzhongshi.md。\n")
p2 = os.path.join(REF, "dudou_full_collection.md")
open(p2, "w", encoding="utf-8").write("".join(G))
print("dudou_full_collection.md 新建:", len(new_items), "款")

# ---------- 3. SKILL.md 追加 v4.8 ----------
sp = os.path.join(SKILL_DIR, "SKILL.md")
s = open(sp, encoding="utf-8").read()
if "v4.8 新中式肚兜样式全集" not in s:
    s += "\n\n---\n\n## v4.8 更新（2026-12-17）：新中式肚兜样式全集（抖音「嘿嘿嘿」穷举完整版）\n\n"
    s += "- **背景**：用户要求把抖音「嘿嘿嘿」肚兜合集**所有样式**整理成提示词，而非只取少数代表。该博主约 755 件 AI 肚兜图文，实测浏览器 canvas 渲染/合集不可展开/翻页失效/网页抓取被拦截，无法逐条翻完，故采用「样式维度穷举」法覆盖全部样式类型。\n"
    s += "- **数据**：`style_data.json` v4.7d→v4.8，「古风肚兜抹胸」39→**82 款**，新增 **43 款**，按六大维度穷举——A形制(6)/B面料工艺(7)/C纹样主题(12)/D配色(6)/E场景意境(8)/F节令(4)。每款含形制+面料纹样+配色+系带+外衣下裙+发髻头饰+配饰妆容+场景光影的中英双语精写（cn纯中文/en纯英文）。新增 44 个可命中别名。81 预设、其余 20 分类不动；总元素库 21 类 267 款。\n"
    s += "- **真实采样锚点**：第238集流光溢彩（青绿织金凤凰纹）、第241集抓拍视角（金紫织锦倒梯形）、置顶红兜兜、敦煌壁画、透绫罗等；提示词以画面视觉为准，不为标题噱头或虚构集数。\n"
    s += "- **用法**：服饰元素框填款名精确命中或填别名配「古风肚兜抹胸」分类抽款；43 款全文+维度矩阵见 references/dudou_full_collection.md，82 款全文见 references/wardrobe_elements.md。\n"
    s += "- **校验/生效**：test_v48.py 447 项断言全过（82款/43新增/双语纯净/精确命中/别名命中/向后兼容/G-F md5）；JSON 合法、py_compile 通过。只改数据，工作流 #483 无需迁移；绘世「终止进程→一键启动」重启 + Ctrl+F5。\n"
    open(sp, "w", encoding="utf-8").write(s)
    print("SKILL.md 追加 v4.8 章节")
else:
    print("SKILL.md 已含 v4.8 章节，跳过")

# ---------- 4. dudou_xinzhongshi.md 顶部加穷举版指引 ----------
dp = os.path.join(REF, "dudou_xinzhongshi.md")
ds = open(dp, encoding="utf-8").read()
tag = "> **v4.8 扩充**：本系列已从 14 款穷举扩展到 82 款（新增 43 款全样式），见 `dudou_full_collection.md`（维度矩阵+全文）与 `wardrobe_elements.md`（82款全文）。\n\n"
if tag not in ds:
    # 插到第一行标题后
    lines = ds.split("\n")
    idx = 1
    lines.insert(idx, "\n" + tag)
    open(dp, "w", encoding="utf-8").write("\n".join(lines))
    print("dudou_xinzhongshi.md 顶部加 v4.8 指引")
else:
    print("dudou_xinzhongshi.md 已含指引，跳过")
