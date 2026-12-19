# -*- coding: utf-8 -*-
"""古装服饰提示词 ComfyUI 节点（v3.2 多时代 · 脸型 · 布光 · 参考图）

数据来源：
  - 抖音博主「后宫佳丽三千」作品观察（39 套古装/神话/民国/港风/异域预设）
  - 抖音博主「星衢视界（杭州）文化传媒」：
      · 8 种 AI 女性角色脸型提示词
      · 6 种 AI 古风女主（明媚仙子/幻魂妖女/雍容贵气/冷艳侠女/元气甜妹/含泪破碎）
      · 8 种风格男系脸（蛇系/狐系/狼系/鹿系/犬系/猫系/兔系/天蝎系）
      · 10 种电影级布光（并补充轮廓光、窗光共 12 种）
  - 抖音博主「AI桃子」：
      · 第23集 6 种古风美女角色脸型（祸国殃民/英姿飒爽/国泰民安/冰肌玉骨/回眸一笑/我见犹怜）→ 古风气质脸
      · 第25集 6 种豪门女性人设脸（冒牌千金/绿茶秘书/心机继妹/复仇前妻/豪门长嫂/财阀独女）→ 豪门人设脸
      · 第21集 9 种 AI 女性角色意象脸（睡莲/月牙/赤焰/晚樱/海妖/蜜桃/白鹤/小熊/雪狼）→ 意象系脸
  - 公众号「吐槽君AI」旗袍角色设定提示词

功能：
  - 时代分类（古装/神话仙侠/民国/现代/动漫/异域民族/男性角色/古风气质脸/豪门人设脸/意象系脸）联动筛选预设角色
  - 8 种女性基础脸型覆盖（鹅蛋/瓜子/圆脸/方脸/菱形/长脸/心形/方圆），中英文详细描写
  - 21 种「人设脸」预设（自带脸型+妆造+发型+服饰+场景），可直接选用
  - 布光选择：12 种电影级布光叠加
  - 可选「人像参考图」「服饰参考图」IMAGE 输入：透传输出 + 把一致性要求与服饰参考图主色写入提示词
"""

import json
import os
import re

_HERE = os.path.dirname(os.path.abspath(__file__))
_DATA_FILE = os.path.join(_HERE, "style_data.json")
_DATA = None

AUTO_PRESET = "自动（按关键词匹配）"
ERA_AUTO = "全部时代"
FACE_AUTO = "自动"
LIGHT_AUTO = "自动（不指定）"

# v4.0 服饰元素（多分类多选 / 融合 / 随机）
ELEMENT_AUTO = "未选择"
ELEMENT_MODE_MIX = "多类融合（每类一款）"
ELEMENT_MODE_ALL = "多类全款展开"
ELEMENT_MODE_RANDOM = "随机造型（全局N款）"
ELEMENT_MODE_FIRST = "单类单款"
ELEMENT_MODES = [ELEMENT_MODE_MIX, ELEMENT_MODE_ALL, ELEMENT_MODE_RANDOM, ELEMENT_MODE_FIRST]

# v5.4 拍摄角度（机位/人物朝向；单选，追加控件保证旧工作流零迁移）
ANGLE_AUTO = "自动（不指定）"

# v4.2 视频提示词模块
VIDEO_AUTO = "自动（按关键词匹配）"
VIDEO_OUTPUT_NONE = "不生成（仅图片提示词）"
CAMERA_AUTO = "自动（按模板）"

# v4.5 多人场景模块
GROUP_LINK_AUTO = "随机（按种子）"
GROUP_LINK_NONE = "无（各自独立）"
GROUP_LAYOUT_AUTO = "自动（按人数）"
GROUP_SINGLE_LAYOUT = "单人居中（1人专用）"  # v8.8：单人专用构图，防止误用多人模板画出一群人
GROUP_MAX = 16  # v7.2：人数上限从 6 提升到 16（前端按实际人数显隐，体验上"加一个多一组"）

# v8.1 多人背景无缝衔接：提示词层约束，专治"左右两套背景 / 中间硬分界线"
BLEND_AUTO = "自动（双人以上启用）"
BLEND_UNIFIED = "统一场景·无缝背景"
BLEND_FEATHER = "柔和羽化过渡"
BLEND_OFF = "关闭"
BLEND_MODES = [BLEND_AUTO, BLEND_UNIFIED, BLEND_FEATHER, BLEND_OFF]

STYLE_WRITE = "AI写实电影感（抖音爆款）"
STYLE_CG = "3D超写实CG角色设定（漫剧风）"
STYLE_COMMON = "通用"
STYLES = [STYLE_WRITE, STYLE_CG, STYLE_COMMON]

SHOTS = ["半身特写", "胸像", "全身", "三视图角色设定", "四宫格表情"]
DETAILS = ["标准", "详细", "超详细"]
LANGS = ["中英双语", "仅中文", "仅英文"]

SHOT_CN = {
    "半身特写": "半身特写镜头，人物居中，9:16竖版构图",
    "胸像": "胸像特写，脸部、妆容与头饰为视觉中心，9:16竖版构图",
    "全身": "全身镜头，完整展示服饰层次与身姿，9:16竖版构图",
    "三视图角色设定": "三视图（正面/侧面/背面）完整展示，附带面部表情、服装细节、发型细节、配饰细节与配色材质说明，白色干净背景，柔和棚拍光线，排版整齐专业",
    "四宫格表情": "四宫格面部表情特写（微笑、凝视、侧首、垂眸），头饰与妆容细节清晰",
}
SHOT_EN = {
    "半身特写": "half-body close-up, subject centred, vertical 9:16 framing",
    "胸像": "bust portrait, face, makeup and headdress as the visual focus, vertical 9:16 framing",
    "全身": "full-body shot showing the complete costume layers and posture, vertical 9:16 framing",
    "三视图角色设定": "character turnaround sheet with front, side and back views, plus facial expression studies, costume details, hairstyle details, accessory details and a colour-and-material palette, clean white background, soft studio lighting, neat professional layout",
    "四宫格表情": "four-panel facial expression close-ups (smiling, gazing, head turned, eyes lowered), headdress and makeup clearly visible",
}

# v5.2：去掉锁死画风的统一前缀——「90年代经典古装剧修复感」「AI古装剧剧照质感」
#   会让所有角色无论朝代都套成同一个剧照风格，是"换角色出图一个样"的元凶之一。
#   改为只保留中性的成像介质说明，把画风主导权交还给每个角色自己的正文。
PREFIX_CN = {
    STYLE_WRITE: "写实人像摄影，",
    STYLE_CG: "3D超写实CG建模，角色设定图，",
    STYLE_COMMON: "",
}
PREFIX_EN = {
    STYLE_WRITE: "Photorealistic portrait, ",
    STYLE_CG: "3D ultra-realistic CG character design sheet, ",
    STYLE_COMMON: "",
}

# 写实风格下按时代区分的开头质感描述（避免现代/动漫/男性角色也套「古装剧剧照」）
ERA_PREFIX_CN = {
    "古装": PREFIX_CN[STYLE_WRITE],
    "神话仙侠": PREFIX_CN[STYLE_WRITE],
    "民国": "电影级写实摄影，民国复古电影剧照质感，老胶片颗粒感，",
    "现代": "电影级写实摄影，现代时尚人像大片质感，高级商业摄影，",
    "动漫": "二次元动漫插画质感，精致角色立绘，干净线条，通透上色，",
    "异域民族": "电影级写实摄影，异域风情电影剧照质感，浓郁色彩，",
    "男性角色": "电影级写实人像摄影，时尚男性写真大片质感，高级商业摄影，",
    "古风气质脸": "电影级写实摄影，古风仙侠定妆照质感，",
    "豪门人设脸": "电影级写实摄影，现代豪门短剧定妆照质感，",
    "意象系脸": "电影级写实摄影，高级时尚广告大片质感，",
}
ERA_PREFIX_EN = {
    "古装": PREFIX_EN[STYLE_WRITE],
    "神话仙侠": PREFIX_EN[STYLE_WRITE],
    "民国": "Cinematic photorealistic still, vintage Republican-era Chinese film frame, old film grain, ",
    "现代": "Cinematic photorealistic still, modern fashion editorial portrait, high-end commercial photography, ",
    "动漫": "High-quality anime illustration, refined character art, clean line art, luminous cel shading, ",
    "异域民族": "Cinematic photorealistic still, exotic period film frame, rich saturated colours, ",
    "男性角色": "Cinematic photorealistic portrait, modern male fashion editorial, high-end commercial photography, ",
    "古风气质脸": "Cinematic photorealistic still, costume xianxia character still, ",
    "豪门人设脸": "Cinematic photorealistic still, modern wealthy-family short-drama character still, ",
    "意象系脸": "Cinematic photorealistic still, high-fashion editorial campaign quality, ",
}


def _era_prefix(style, era_key, table, default):
    if style != STYLE_WRITE:
        return default
    return table.get(era_key, default)

QUALITY_CN = {
    STYLE_WRITE: {
        "标准": "画面干净，细节清晰。",
        "详细": "细节丰富，质感细腻，4K高清，浅景深，柔焦，电影级调色。",
        "超详细": "极致细节，织物纹理清晰，妆发层次分明，肤质真实，4K超高清，电影级渲染，浅景深，柔焦，电影级调色。",
    },
    STYLE_CG: {
        "标准": "电影级渲染，4K高清，排版整齐专业。",
        "详细": "电影级渲染，4K高清，质感细腻。",
        "超详细": "电影级渲染，4K超高清，织物与金属饰品纹理清晰，妆容发丝根根分明。",
    },
    STYLE_COMMON: {
        "标准": "细节清晰，高清。",
        "详细": "细节丰富，质感细腻，4K高清。",
        "超详细": "极致细节，织物纹理清晰，妆发层次分明，4K超高清。",
    },
}
QUALITY_EN = {
    STYLE_WRITE: {
        "标准": "clean frame, crisp details.",
        "详细": "rich detail, fine texture, 4K, shallow depth of field, soft focus, cinematic colour grading.",
        "超详细": "extreme detail, visible fabric weave, layered hair ornaments, realistic skin texture, 4K ultra HD, cinematic rendering, shallow depth of field, soft focus, cinematic colour grading.",
    },
    STYLE_CG: {
        "标准": "cinematic rendering, 4K.",
        "详细": "cinematic rendering, 4K, fine texture, neat professional layout.",
        "超详细": "cinematic rendering, 4K ultra HD, crisp fabric and metal texture, individual hair strands, neat professional layout.",
    },
    STYLE_COMMON: {
        "标准": "crisp details, high definition.",
        "详细": "rich detail, fine texture, 4K.",
        "超详细": "extreme detail, visible fabric weave, layered hair ornaments, 4K ultra HD.",
    },
}

# 从预设段落里裁掉尾部镜头/画质描述（预设里的这些由 shot / detail 动态拼接）
_CN_TAIL_MARKERS = ["，半身至全身", "，半身至七分身", "，半身到七分身", "，七分身", "，全身", "，半身特写", "，胸像"]
_EN_TAIL_MARKERS = [", half-body close-up", ", half to full body", ", half to three-quarter body", ", three-quarter body", ", full body", ", bust portrait"]

COLOR_EN = {
    "石榴红": "pomegranate red", "正红": "rich crimson red", "红": "rich crimson red",
    "宝蓝": "royal blue", "蓝": "royal blue", "藕荷": "lotus purple", "紫": "lotus purple",
    "青绿": "celadon green", "绿": "celadon green", "月白": "moon white", "白": "moon white",
    "粉": "peach pink", "黑": "ink black", "金": "imperial gold",
}
SCENE_EN = {
    "烛光": "flickering candlelight", "夜": "night with dim lantern glow", "雪": "falling snow on the shoulders",
    "雨": "fine drizzle and mist", "桃花": "drifting peach blossoms", "樱花": "falling cherry blossoms",
    "竹林": "bamboo grove with dappled light", "荷": "lotus pond", "宫殿": "palace hall with golden dragon pillars",
    "庭院": "deep courtyard with luxuriant flowers", "云海": "rolling sea of clouds", "月": "silver moonlight",
}
VIBE_EN = {
    "清冷": "cool and aloof", "娇媚": "charming and alluring", "端庄": "dignified and gentle",
    "英气": "heroic and resolute", "凄美": "pale and sorrowful, eyes glistening", "霸气": "imperious and commanding",
}

POSE_EN = {
    "回眸": "looking back over the shoulder, head turned, gaze drifting to the side",
    "持扇": "holding a round silk fan half covering the face, fingertips on the fan handle",
    "执壶": "holding a wine pot or cup, sleeve lifted, alluring posture",
    "拈花": "fingertips lightly holding a flower blossom near the cheek",
    "托腮": "resting the chin on one hand, elbow on the table, languid gaze",
    "抬袖": "arms gently raised, wide water-sleeves falling, graceful dance-like gesture",
    "叉腰": "one hand on the hip, upright back, dashing heroic posture",
    "舞蹈": "dancing pose, waist gently twisted, long sleeves and ribbons floating, one foot pointed",
    "抱兔": "holding a jade rabbit in both arms, eyes lowered with a soft smile",
    "琵琶": "holding a pipa lute half covering the face, fingers on the strings",
    "饮酒": "raising a cup to the lips, sipping wine, slightly tipsy expression",
    "倚栏": "leaning against a railing or window lattice, languid posture, wide sleeves hanging",
    "站立": "standing gracefully, hands folded in front, poised and dignified",
    "坐姿": "seated elegantly on a couch or mat, robes spread around, serene",
    "侧颜": "side profile close-up, chin slightly tucked, gaze level",
}
BODY_EN = {
    "纤细": "slender well-proportioned figure, long graceful neck, clear collarbones, willow-thin waist, light and airy bearing",
    "丰腴": "plump rounded Tang-dynasty figure, full moon face, soft shoulders, naturally curvy and abundant",
    "曲线": "shapely hourglass figure, distinct waist-to-hip ratio, trim waist, graceful curves",
    "高挑": "tall statuesque figure, straight shoulders, long neck, poised bearing",
    "娇小": "petite delicate frame, narrow shoulders, slim waist, dainty and endearing",
    "飘逸": "ethereal floating bearing, loose robes and wide sleeves, ribbons drifting like a fairy",
}

NEGATIVE_DEFAULT = (
    "低质量，模糊，五官崩坏，面部变形，多余手指，手部畸形，比例失调，肢体错位，服装穿模，头饰融化，"
    "文字，水印，logo，签名，现代服装，过曝，噪点，画面杂乱，解剖错误\n"
    "low quality, blurry, deformed face, bad anatomy, extra fingers, bad hands, wrong proportions, "
    "melted headdress, text, watermark, logo, signature, modern clothes, overexposed, noisy, messy"
)

# v8.1：多人画面接缝负面词（拼接缝/分屏/两套背景/透视断层）
NEGATIVE_SEAM = (
    "分屏，左右分割，中间分界线，竖直拼接缝，硬切，拼贴，两宫格，双联画，背景断层，两套背景，"
    "背景不连续，透视不一致，光线方向冲突，画面割裂，接缝，边缘错位\n"
    "split screen, diptych, side-by-side panels, vertical dividing line, hard seam, visible seam, "
    "collage, mismatched backgrounds, two different backgrounds, discontinuous background, "
    "inconsistent perspective, conflicting light direction, jarring cut, hard edge, panel border"
)

# v8.1：多人背景衔接正向句。强调"同一个连续空间 + 同一光源 + 同一透视线 + 交界羽化"
GROUP_BLEND_CN = {
    BLEND_UNIFIED: (
        "所有人处于同一个连续完整的场景空间，共享同一背景、同一地面平面与同一条透视消失线，"
        "统一主光源方向与色温，空气透视与景深连贯；人物之间自然遮挡与交接，背景无拼接缝、无左右分屏、无硬切分界线"
    ),
    BLEND_FEATHER: (
        "相邻人物交界处采用柔和羽化过渡与渐变融合，服装与背景在接触边缘自然衔接、光影连续，"
        "同一环境光包裹所有人物，杜绝生硬边界；背景浑然一体、不见任何接缝"
    ),
}
GROUP_BLEND_EN = {
    BLEND_UNIFIED: (
        "all figures inhabit one single continuous environment, sharing one background, one floor plane, "
        "one perspective vanishing line and one consistent key-light direction and colour temperature; "
        "coherent atmospheric perspective and depth of field; natural occlusion and handoff between figures, "
        "no seam, no split screen, no hard dividing line, no diptych"
    ),
    BLEND_FEATHER: (
        "soft feathered transitions and gradual blending at the junctions between neighbouring figures, "
        "costumes and background melting naturally into each other at contact edges with continuous light and shadow, "
        "one ambient light wrapping every figure, no hard boundary; the background is completely seamless"
    ),
}

# 参考图主色命名用调色板（中文名, RGB, 英文）
_COLOR_PALETTE = [
    ("正红", (196, 30, 40), "rich crimson red"),
    ("石榴红", (222, 72, 58), "pomegranate red"),
    ("酒红", (118, 22, 38), "wine red"),
    ("砖红", (170, 74, 58), "brick red"),
    ("玫红", (214, 70, 120), "rose red"),
    ("樱花粉", (244, 186, 198), "cherry blossom pink"),
    ("豆沙粉", (206, 140, 146), "dusty rose"),
    ("藕荷", (196, 168, 196), "lotus purple"),
    ("紫罗兰", (128, 84, 160), "violet"),
    ("宝蓝", (36, 72, 162), "royal blue"),
    ("藏青", (28, 44, 84), "navy blue"),
    ("湖蓝", (70, 158, 196), "lake blue"),
    ("天蓝", (140, 190, 224), "sky blue"),
    ("青绿", (52, 142, 124), "celadon green"),
    ("墨绿", (28, 84, 64), "ink green"),
    ("嫩绿", (156, 196, 110), "fresh green"),
    ("橄榄绿", (100, 108, 60), "olive green"),
    ("明黄", (238, 206, 84), "bright yellow"),
    ("橘黄", (230, 152, 66), "tangerine"),
    ("蜜桃橘", (246, 176, 140), "peach orange"),
    ("香槟金", (224, 204, 168), "champagne gold"),
    ("金色", (198, 162, 82), "gold"),
    ("驼色", (190, 150, 112), "camel"),
    ("米色", (220, 204, 178), "beige"),
    ("白", (242, 240, 236), "white"),
    ("银灰", (176, 180, 186), "silver grey"),
    ("炭灰", (74, 78, 84), "charcoal grey"),
    ("黑", (26, 26, 28), "black"),
    ("棕", (118, 82, 54), "brown"),
    ("咖啡", (84, 58, 40), "coffee brown"),
]

# 英文预设文本里可能出现的脸型词（选择脸型时先剔除，避免与用户所选脸型冲突）
_FACE_SCRUB_EN = [
    "full moon face", "square-round face", "heart-shaped face", "heart shaped face",
    "melon-seed face", "V-shaped face", "oval face", "round face", "square face",
    "diamond face", "diamond-shaped face", "long face", "baby face", "small round face",
]
# 中文预设文本里可能出现的脸型词
_FACE_SCRUB_CN = [
    "方圆脸", "鹅蛋脸", "椭圆脸", "瓜子小脸", "小巧瓜子脸", "巴掌小脸", "菱形脸", "心形脸", "瓜子脸",
    "国字脸", "满月脸", "圆润脸", "圆脸", "方脸", "长脸", "面若满月",
]


def _load():
    global _DATA
    if _DATA is None:
        with open(_DATA_FILE, "r", encoding="utf-8") as f:
            _DATA = json.load(f)
    return _DATA


def _reload():
    """测试 / 改数据后手动重载。"""
    global _DATA
    _DATA = None
    return _load()


def _preset_names():
    return [AUTO_PRESET] + [p["name"] for p in _load()["presets"]]


def _eras():
    d = _load()
    return [ERA_AUTO] + [e["name"] for e in d.get("eras", []) if e["name"] != ERA_AUTO]


def _face_names():
    d = _load()
    return [FACE_AUTO] + list(d.get("faces", {}).keys())


def _light_names():
    d = _load()
    return [LIGHT_AUTO] + list(d.get("light_mods", {}).keys())


def _clean_cn(text):
    for marker in _CN_TAIL_MARKERS:
        idx = text.find(marker)
        if idx != -1:
            return text[:idx].rstrip("，。 ")
    return text.rstrip("。 ")


def _clean_en(text):
    low = text
    cut = None
    for marker in _EN_TAIL_MARKERS:
        idx = low.find(marker)
        if idx != -1 and (cut is None or idx < cut):
            cut = idx
    if cut is not None:
        return low[:cut].rstrip(", .")
    return low.rstrip(". ")


# v5.1：manual_cn（「提示词预览（可修改）」框）陈旧检测。
#   根因：该框是会写进工作流的原生 STRING 控件。加载旧工作流 / 换角色后若残留别的角色文本，
#   后端旧逻辑无条件 `manual_cn 优先`，导致"选了 A 角色却生成 B 风格"。多人节点早有
#   _manual_stale（按人数）兜底，图片/视频节点缺失——这里补上按"角色/时代"的兜底。
#   原则：只在有强证据判定"这段文本属于别的角色"时才丢弃，用户基于当前角色的正常微调保留。
_MODERN_STRONG = (
    "西装", "高跟鞋", "牛仔裤", "职场", "街拍", "夜店", "露脐", "包臀", "晚礼服", "红毯",
    "T恤", "衬衫", "皮衣", "长靴", "酒吧", "机车", "都市时尚", "现代都市", "超短裙", "迷你裙",
)
_ANCIENT_STRONG = (
    "襦裙", "马面裙", "诃子", "披帛", "凤冠", "霞帔", "交领", "大袖衫", "广袖", "襦衣",
    "发髻", "步摇", "花钿", "宫装", "长袍", "纱幔", "织锦", "汉服",
)
_ANCIENT_ERAS = ("古装", "神话仙侠")


# 通用服饰/风格/年代词——它们在别名表里出现，但不具"角色身份"辨识度，
#   不能作为"这段文本属于哪个角色"的判据（否则正文里写"大袖衫/旗袍/清冷"就会误命中）。
_GENERIC_ALIAS = set(
    "宋制 宋代 褙子 百迭裙 抹胸 宋裤 清雅 明制 明代 马面裙 立领 袄裙 云肩 比甲 狄髻 "
    "清冷 清冷感 仙侠 仙尊 神女 雪山仙子 女儿国 国王 女王 西游女王 凤冠霞帔 孔雀 "
    "旗袍 民国 民国名媛 复古红 藏青花卉 淡紫玉兰 香槟色刺绣 上海滩 "
    "现代都市 都市御姐 现代街拍 摩登女郎 时尚御姐 御姐 蜜桃 贵妃 美人 舞姬 女神 "
    "大袖衫 薄纱大袖衫 蜜桃橘 时尚大片 大波浪 波浪 红唇 长卷发 高定 红毯 晚礼服 "
    " 港风 复古 街拍 通勤 长裙 风衣 托特包".split()
)


def _role_identity_terms(pr):
    """角色的高辨识度身份词：完整名 + 非通用别名（长度>=2）。"""
    out = {pr["name"]}
    for a in pr.get("aliases", []) or []:
        if a and len(a) >= 2 and a not in _GENERIC_ALIAS:
            out.add(a)
    return out


def _role_names_in(text, d):
    """返回 text 中提及的所有预设角色的规范名（高辨识度身份词，长词优先）。"""
    hits = set()
    if not text:
        return hits
    candidates = []
    for pr in d.get("presets", []):
        for term in _role_identity_terms(pr):
            candidates.append((term, pr["name"]))
    # 长词优先匹配，避免短词覆盖长词（如"贵妃"覆盖"杨玉环"之外的完整名）
    candidates.sort(key=lambda x: -len(x[0]))
    masked = text
    for term, canon in candidates:
        if term in masked:
            hits.add(canon)
            masked = masked.replace(term, " " * len(term))
    return hits


def _manual_stale_role(manual_cn, p, d):
    """True=预览框文本明显不属于当前角色，应丢弃并回退自动提示词。
    保守策略：只要文本里出现当前角色的名字/任一别名，就认定是用户基于当前角色的内容，一律保留，
    即使它同时提到了别的角色名（正文中用其他角色做比喻很常见）。"""
    if not manual_cn or not manual_cn.strip():
        return False
    s = manual_cn.strip()
    cur = p["name"]
    era = p.get("era", "")

    # 先判"当前角色自证"：当前角色高辨识度身份词出现在原文 -> 保留（不论别的角色）
    for nm in sorted(_role_identity_terms(p), key=len, reverse=True):
        if nm in s:
            return False

    # 证据1：文本提到了别的具名角色，且没有当前角色自证 -> 陈旧
    mentioned = _role_names_in(s, d)
    if mentioned:
        return True

    # 证据2/3：时代强冲突（需>=2个强信号词，避免单个工艺词误伤）
    mod_n = sum(1 for w in _MODERN_STRONG if w in s)
    anc_n = sum(1 for w in _ANCIENT_STRONG if w in s)
    if era in _ANCIENT_ERAS and mod_n >= 2 and anc_n == 0:
        return True
    if era in ("现代", "动漫", "豪门人设脸", "意象系脸") and anc_n >= 2 and mod_n == 0:
        return True
    return False


# v9.0：服装类元素命中时，删掉预设自带的整句服饰描述，避免和新元素衣服重复。
#   只针对"会替换套装"的分类；发型/头饰/发饰/冠饰/光影等是叠加元素，不触发删除。
_OUTFIT_CATEGORY_HINTS = (
    "肚兜", "抹胸", "裙", "礼服", "女仆", "哥特", "丝袜", "装", "袍", "衫", "旗袍", "襦裙",
)
_NON_OUTFIT_CATEGORY_HINTS = (
    "发型", "发髻", "发饰", "冠饰", "头饰", "光影", "三视图", "设计图", "摄影", "妆", "氛围",
)

def _has_outfit_element(elem):
    """命中的款式里是否含"服装类"（会替换预设衣服）。"""
    if not elem or not elem.get("selected"):
        return False
    for cat, _ in elem["selected"]:
        if any(h in cat for h in _NON_OUTFIT_CATEGORY_HINTS):
            continue
        if any(h in cat for h in _OUTFIT_CATEGORY_HINTS):
            return True
    return False


def _strip_costume_segments(text, costume):
    """v5.3：用预设 costume 字段里的长片段（≥4字）在正文里精确删除服饰描述。
    长片段都是衣服专名（如'织金锦袍''飞燕窄袖骑装'），误伤概率极低。
    验证：81/81 预设服饰片段全清除，发饰关键词误删 0。"""
    if not text or not costume:
        return text
    segs = [s.strip().strip("。；，") for s in
            re.split(r"[，,；;、（）()]", costume) if len(s.strip()) >= 4]
    segs = sorted(set(segs), key=len, reverse=True)  # 长片段优先，避免短片段先删破坏长片段
    out = text
    for seg in segs:
        if seg in out:
            out = out.replace(seg, "")
    # 清理删除后遗留的孤立标点
    out = re.sub(r"[，,]{2,}", "，", out)
    out = re.sub(r"；{2,}", "；", out)
    out = re.sub(r"^[，,；\s]+", "", out)
    out = re.sub(r"[，,；]+(?=[。！？])", "", out)
    out = re.sub(r"^[，,；\s]+", "", out)
    return out.strip()


def _strip_preset_outfit(base_cn, base_en, elem, preset=None):
    """命中服装类元素时，移除预设描述里的服饰句，保留面部/发型/头饰/背景/画质等。
    返回 (cn, en)。两道剥离：
      1) 动词法——删以服饰动词开头的整句（老句式）；
      2) 片段法(v5.3)——用 preset['costume'] 长片段精确删除（新句式/整段句式兜底）。
    preset 为 None 时只走动词法，保持向后兼容。"""
    if not _has_outfit_element(elem):
        return base_cn, base_en
    cn_verbs = ("身披", "身穿", "身着", "外披", "内穿", "内着", "内搭", "下系", "下穿",
                "下着", "腰间", "腰束", "肩绕", "肩披", "脚穿", "足登")
    sents_cn = [s for s in re.split(r"(?<=。)", base_cn) if s.strip()]
    keep_cn = [s for s in sents_cn if not re.match(r"^\s*(%s)" % "|".join(cn_verbs), s)]
    new_cn = "".join(keep_cn).strip("，。 ")
    sents_en = [s for s in re.split(r"(?<=\.)\s+", base_en) if s.strip()]
    keep_en = [s for s in sents_en if not re.match(r"^\s*She wears\b", s, re.I)]
    new_en = " ".join(keep_en).strip("，. ")
    # v5.3（2026-12-18）片段法兜底：命中服装元素时，按 costume 字段把残留服饰片段彻底抹掉
    #   根因：v5.2 的 _role_focus_cn 前置块绕过本函数把原服饰塞回；且动词表只覆盖老句式，
    #   26/81 新句式（直接名词/'上身穿'/'服饰：'开头）漏删。本函数 + focus strip_outfit 双层修复。
    if preset is not None:
        cost_cn = (preset.get("costume") or "").strip()
        if cost_cn:
            stripped = _strip_costume_segments(new_cn or base_cn, cost_cn)
            if stripped.strip():
                new_cn = stripped
    # 兜底：若误删到空，保留原文，避免出现无服饰的空描述
    return (new_cn or base_cn, new_en or base_en)


def _pick_face_by_keyword(d, keywords):
    """从关键词里识别脸型（长别名优先）。返回 (face_key, 命中别名)。"""
    faces = d.get("faces", {})
    best, best_alias = None, None
    for fname, fv in faces.items():
        for alias in sorted(fv.get("aliases", []), key=len, reverse=True):
            if alias and alias in keywords:
                if best is None or len(alias) > len(best_alias):
                    best, best_alias = fname, alias
    return best, best_alias


def _pick_light_by_keyword(d, keywords):
    lights = d.get("light_mods", {})
    for key in sorted(lights.keys(), key=len, reverse=True):
        if key and key in keywords:
            return key
    return None


def _match(keywords, era=None):
    """返回匹配结果 dict：preset / matched / color / scene / scene2 / vibe / vibe2 / pose / body / face / light"""
    d = _load()
    kw = keywords or ""
    pool = d["presets"]
    if era and era != ERA_AUTO and era not in (None, "__ALL__"):
        filtered = [p for p in pool if p.get("era") == era]
        if filtered:
            pool = filtered

    # 1) 先选预设：长别名优先 + 逐个别名剔除防止子串重复计分；含「舞」时给舞蹈类别名加权
    best, best_score, best_alias, best_hits = None, 0, None, []
    for p in pool:
        aliases = sorted(set(p.get("aliases", [])), key=len, reverse=True)
        work_p = kw
        score, alias_hit, hits = 0, None, []
        for alias in aliases:
            if alias and alias in work_p:
                score += len(alias)
                if alias_hit is None or len(alias) > len(alias_hit):
                    alias_hit = alias
                hits.append(alias)
                work_p = work_p.replace(alias, " ")
        if hits and "舞" in kw and any("舞" in h for h in hits):
            score += 1
        if score > best_score:
            best, best_score, best_alias, best_hits = p, score, alias_hit, hits

    if best is None:
        # 该时代内没有命中：优先用该时代第一个预设，而不是全库第一个（避免跨时代串戏）
        best = pool[0]

    # 2) 修饰词：只把实际命中的预设别名从工作串里剔除（避免「绿腰舞」的“绿”被当颜色）
    work = kw
    for alias in best_hits:
        work = work.replace(alias, " ")

    # 脸型 / 布光关键词先扫（长词优先，扫到即从工作串移除）
    face_key, face_alias = _pick_face_by_keyword(d, work)
    if face_alias:
        work = work.replace(face_alias, " ")
    light_key = _pick_light_by_keyword(d, work)
    if light_key:
        work = work.replace(light_key, " ")

    def pick(mapping):
        nonlocal work
        hit = None
        for key in sorted(mapping.keys(), key=len, reverse=True):
            if key and key in work:
                hit = key
                work = work.replace(key, " ", 1)
                break
        return hit

    color_key = pick(d.get("color_mods", {}))
    scene_key = pick(d.get("scene_mods", {}))
    vibe_key = pick(d.get("vibe_mods", {}))
    # 再扫一轮，允许同一类出现第二个修饰词（例：雪 + 宫殿）
    scene_key2 = pick(d.get("scene_mods", {}))
    vibe_key2 = pick(d.get("vibe_mods", {}))
    # 姿势 / 身材体态（单命中，长词优先）
    pose_key = pick(d.get("pose_mods", {}))
    body_key = pick(d.get("body_mods", {}))

    return {
        "preset": best, "matched": best_alias, "hits": best_hits,
        "color": color_key, "scene": scene_key, "scene2": scene_key2,
        "vibe": vibe_key, "vibe2": vibe_key2, "pose": pose_key, "body": body_key,
        "face": face_key, "light": light_key,
    }


def _scrub_face_cn(text):
    s = text or ""
    for term in _FACE_SCRUB_CN:
        if term in s:
            s = s.replace(term, "")
    s = re.sub(r"，{2,}", "，", s)
    s = s.replace("，。", "。").replace("。，", "。").strip("，")
    return s


def _scrub_face_en(text):
    s = text or ""
    for term in _FACE_SCRUB_EN:
        s = re.sub(r"(?i)" + re.escape(term) + r"\s*,?\s*", "", s)
    s = re.sub(r",\s*,+", ", ", s)
    s = re.sub(r"\.\s*,", ".", s)
    s = re.sub(r"\s{2,}", " ", s)
    return s.strip().lstrip(", ")


def _analyze_colors(image, k=3):
    """从 IMAGE 张量（torch / numpy 均可）提取服饰参考图主色，返回 [(中文名, 英文名), ...]。"""
    if image is None:
        return []
    try:
        arr = image
        if hasattr(arr, "detach"):
            arr = arr.detach().cpu()
        elif hasattr(arr, "cpu"):
            arr = arr.cpu()
        if hasattr(arr, "ndim") and arr.ndim == 4:
            arr = arr[0]
        if not hasattr(arr, "shape") or len(arr.shape) != 3 or arr.shape[-1] < 3:
            return []
        h, w = int(arr.shape[0]), int(arr.shape[1])
        step = max(1, min(h, w) // 48)
        sub = arr[::step, ::step, :3]
        if hasattr(sub, "reshape"):
            flat = sub.reshape(-1, 3)
            if hasattr(flat, "float"):
                flat = flat.float()
            vals = flat.tolist()
        else:
            vals = [[float(v) for v in row[:3]] for row in sub]
        if not vals:
            return []
        mx = 0.0
        for r, g, b in vals[:4000]:
            mx = max(mx, r, g, b)
        scale = 255.0 if mx <= 1.5 else 1.0
        buckets = {}
        for r, g, b in vals:
            R = int(min(255.0, max(0.0, r * scale)))
            G = int(min(255.0, max(0.0, g * scale)))
            B = int(min(255.0, max(0.0, b * scale)))
            key = (R // 24, G // 24, B // 24)
            acc = buckets.get(key)
            if acc is None:
                buckets[key] = [R, G, B, 1]
            else:
                acc[0] += R
                acc[1] += G
                acc[2] += B
                acc[3] += 1
        top = sorted(buckets.values(), key=lambda a: -a[3])[:48]
        cand = []
        for acc in top:
            n = acc[3]
            rgb = (acc[0] / n, acc[1] / n, acc[2] / n)
            # 跳过接近纯白 / 纯黑的背景像素（若全是黑白，后面兜底再取）
            if min(rgb) > 226 or max(rgb) < 28:
                continue
            cand.append((n, rgb))
        if not cand:
            cand = [(acc[3], (acc[0] / acc[3], acc[1] / acc[3], acc[2] / acc[3])) for acc in top]
        out, seen = [], set()
        for _n, rgb in cand:
            name, en = _nearest_color_name(rgb)
            if name in seen:
                continue
            seen.add(name)
            out.append((name, en))
            if len(out) >= k:
                break
        return out
    except Exception:
        return []


def _nearest_color_name(rgb):
    r, g, b = rgb
    best, best_d = None, 1e18
    for name, (pr, pg, pb), en in _COLOR_PALETTE:
        # 绿色通道加权更贴近人眼感知
        d = (r - pr) ** 2 * 0.9 + (g - pg) ** 2 * 1.2 + (b - pb) ** 2 * 0.9
        if d < best_d:
            best_d, best = d, (name, en)
    return best if best else ("杂色", "mixed colours")


def _ref_clauses(has_portrait=False, has_costume=False, costume_colors=None):
    """参考图写入提示词的一致性条款。返回 (cn, en)。"""
    cn, en = [], []
    if has_portrait:
        cn.append("人像参考：五官、脸型、年龄感与气质严格参考人像参考图，保持同一人物，不改变人物身份。")
        en.append("Portrait reference: facial features, face shape, apparent age and temperament strictly follow the portrait reference image, keeping the same person.")
    if has_costume:
        colors = costume_colors or []
        if colors:
            c_cn = "、".join(c[0] for c in colors)
            c_en = ", ".join(c[1] for c in colors)
            cn.append("服饰参考：服装形制、廓形、纹样与配饰严格参考服饰参考图，参考图服饰主色为%s，仅参考服饰本身，不改变人物与场景。" % c_cn)
            en.append("Costume reference: garment cut, silhouette, patterns and accessories strictly follow the costume reference image; its dominant colours are %s; reference the costume only, keeping the character and scene unchanged." % c_en)
        else:
            cn.append("服饰参考：服装形制、廓形、纹样与配饰严格参考服饰参考图，仅参考服饰本身，不改变人物与场景。")
            en.append("Costume reference: garment cut, silhouette, patterns and accessories strictly follow the costume reference image; reference the costume only, keeping the character and scene unchanged.")
    return "".join(cn), " ".join(en)


class GuzhuangCostumePrompt:
    """古装/多时代服饰提示词：关键词 -> 中文/英文正负向提示词（可选参考图）"""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "关键词": ("STRING", {
                    "multiline": True,
                    "default": "杨贵妃 绿腰舞 唐宫 烛光",
                    "placeholder": "输入关键词：杨贵妃 / 清宫 / 民国学生 / 现代甜妹 / 日系二次元 / 蛇系脸 / 鹅蛋脸 / 伦勃朗光 / 回眸 / 纤细 / 祸国殃民脸 / 睡莲脸 / 复仇前妻脸 ...",
                }),
                "时代分类": (_eras(), {"default": ERA_AUTO}),
                "预设角色": (_preset_names(), {"default": AUTO_PRESET}),
                # v4.4 折叠分组：次要控件标记 advanced，ComfyUI 自动收进可展开的「高级」区
                "脸型": (_face_names(), {"default": FACE_AUTO, "advanced": True}),
                "风格": (STYLES, {"default": STYLE_WRITE}),
                "景别": (SHOTS, {"default": "半身特写"}),
                "细节程度": (DETAILS, {"default": "详细", "advanced": True}),
                "布光": (_light_names(), {"default": LIGHT_AUTO}),
                "输出语言": (LANGS, {"default": "中英双语", "advanced": True}),
                "服饰元素": ("STRING", {
                    "multiline": True,
                    "default": "",
                    "placeholder": "多分类关键字：礼服 丝袜 女仆装 百褶裙 古装长裙 古代发型 肚兜 抹胸 霞帔 鎏金 漫剧发型 古风发髻 服装设计图 竹林；或写具体款名。空格/逗号分隔，留空则仅用预设角色。",
                    "tooltip": "填几个分类或款式关键字即可自动组合；配合下方「元素分类」「组合模式」使用。",
                }),
                "元素分类": (_element_names(), {"default": ELEMENT_AUTO, "advanced": True}),
                "组合模式": (ELEMENT_MODES, {"default": ELEMENT_MODE_MIX, "advanced": True}),
                "随机数量": ("INT", {"default": 3, "min": 1, "max": 20, "step": 1, "advanced": True}),
                "随机种子": ("INT", {"default": 0, "min": 0, "max": 999999999, "step": 1,
                                  "tooltip": "0=每次随机；固定数值=可复现同一组随机造型。", "advanced": True}),
            },
            "optional": {
                "人像参考图": ("IMAGE",),
                "服饰参考图": ("IMAGE",),
                "提示词预览（可修改）": ("STRING", {
                    "multiline": True,
                    "default": "",
                    "tooltip": "选预设/改参数后实时显示生成的中文提示词，可直接编辑；清空本框恢复自动生成。",
                }),
                "追加中文": ("STRING", {"multiline": True, "default": "", "advanced": True}),
                "追加英文": ("STRING", {"multiline": True, "default": "", "advanced": True}),
                "追加负面词": ("STRING", {"multiline": True, "default": "", "advanced": True}),
                # v4.4：视频能力已独立到「古装视频提示词」节点，本节点专注图片
                # v5.4：拍摄角度追加在 optional 末尾，旧工作流 widgets_values 索引零迁移。
                "拍摄角度": (_angle_names(), {"default": ANGLE_AUTO,
                                          "tooltip": "机位/人物朝向：正面/左右侧面/45°侧/俯拍/仰拍/过肩/荷兰角等；选后人物按该角度生成。"}),
            },
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING", "IMAGE", "IMAGE")
    RETURN_NAMES = ("正向提示词（中文）", "正向提示词（英文）", "负向提示词", "命中信息", "人像参考图（透传）", "服饰参考图（透传）")
    FUNCTION = "generate"
    CATEGORY = "古装提示词"
    DESCRIPTION = "【图片专用】多时代服饰头饰提示词 + 8基础脸型 + 21人设脸 + 12布光 + 16类154款服饰元素；多分类多选融合或随机生成；可选人像/服饰参考图。视频请用「古装视频提示词」节点。v4.4 控件分组折叠、节点更清爽。"

    def generate(self, 关键词="", 时代分类=ERA_AUTO, 预设角色=AUTO_PRESET, 脸型=FACE_AUTO,
                 风格=STYLE_WRITE, 景别="半身特写", 细节程度="详细", 布光=LIGHT_AUTO,
                 输出语言="中英双语", 服饰元素="", 元素分类=ELEMENT_AUTO, 组合模式=ELEMENT_MODE_MIX,
                 随机数量=3, 随机种子=0, 拍摄角度=ANGLE_AUTO, 人像参考图=None, 服饰参考图=None,
                 追加中文="", 追加英文="", 追加负面词="", **kwargs):
        manual = kwargs.get("提示词预览（可修改）", kwargs.get("提示词预览", "")) or ""
        colors = _analyze_colors(服饰参考图) if 服饰参考图 is not None else []
        ref_cn, ref_en = _ref_clauses(
            has_portrait=人像参考图 is not None,
            has_costume=服饰参考图 is not None,
            costume_colors=colors,
        )
        res = build_prompt(
            keywords=关键词, era=时代分类, preset=预设角色, face=脸型,
            style=风格, shot=景别, detail=细节程度, light=布光,
            output_lang=输出语言, extra_cn=追加中文, extra_en=追加英文,
            negative_extra=追加负面词, manual_cn=manual,
            ref_cn=ref_cn, ref_en=ref_en,
            elements=服饰元素, element_classify=元素分类, element_mode=组合模式,
            element_random_count=随机数量, seed=随机种子, angle=拍摄角度,
        )
        return (res["positive_cn"], res["positive_en"], res["negative"], res["info"],
                人像参考图, 服饰参考图)


def _keywords_hint(p):
    """预设角色对应的可用关键词（取别名前 3 个）。"""
    out = []
    for a in p.get("aliases", []):
        if a and a not in out:
            out.append(a)
        if len(out) >= 3:
            break
    return " ".join(out)


# ---------------- v4.0 服饰元素：多分类 / 融合 / 随机 ----------------
def _element_names():
    d = _load()
    return [ELEMENT_AUTO] + [o.get("name", k) for k, o in d.get("elements", {}).items()]


# ---------------- v5.4 拍摄角度：机位方向 / 俯仰角度 / 特殊视角 ----------------
def _angle_names():
    d = _load()
    return [ANGLE_AUTO] + list(d.get("angle_mods", {}).keys())


def _angle_prompt_parts(angle=ANGLE_AUTO, keywords=""):
    """解析拍摄角度 -> (中文片段, 英文片段, 角度名)。
    - 显式控件值优先；为 ANGLE_AUTO 时退而用关键词/别名匹配。
    - 返回 ('', '', '') 表示不注入角度。
    """
    d = _load()
    mods = d.get("angle_mods", {})
    if not mods:
        return "", "", ""
    key = ""
    if angle and angle != ANGLE_AUTO and angle in mods:
        key = angle
        source = "widget"
    else:
        kw = keywords or ""
        best, score = "", 0
        for name, obj in mods.items():
            s = 0
            if name in kw:
                s += 3
            for a in obj.get("aliases", []):
                if a and a in kw:
                    s += 2
            if s > score:
                best, score = name, s
        if best:
            key = best
            source = "keyword"
    if not key:
        return "", "", ""
    obj = mods[key]
    cn = (obj.get("cn") or "").strip()
    en = (obj.get("en") or "").strip()
    return cn, en, key


def _shot_with_angle(shot_cn, shot_en, angle_key):
    """v5.5：明确拍摄角度时，软化景别词里与机位冲突的"居中/正面"暗示，
    让构图服从already前置的拍摄角度锚点。无角度时原样返回。"""
    if not angle_key:
        return shot_cn, shot_en
    cn = (shot_cn or "").replace("人物居中", "构图严格服从上述拍摄角度")
    en = (shot_en or "").replace("subject centred", "framing strictly following the camera angle above")
    return cn, en


def _match_elements(elements_text="", classify="", mode=ELEMENT_MODE_MIX, random_count=3, seed=0):
    """把「服饰元素」关键字 + 可选「元素分类」解析成命中项列表。
    返回 dict: selected=[(分类名, {name,cn,en}), ...], categories=[分类名...], mode, count, seed。
    - classify 非「未选择」时只取该分类
    - elements_text 按分号/逗号/空格切词，命中分类别名或具体款式名
    - 组合模式决定每个分类取几款、是否随机
    """
    import random
    d = _load()
    els = d.get("elements", {})
    selected = []
    categories = []

    # 1) 确定目标分类集合
    targets = []
    if classify and classify != ELEMENT_AUTO and classify in els:
        targets = [classify]
    else:
        text = elements_text or ""
        tokens = [t for t in re.split(r"[;；,，、\s]+", text) if t]
        for tok in tokens:
            # 1a) 高置信「具体款式名」匹配：完全相等，或足够长的子串
            hit_item = None
            for cat, obj in els.items():
                for it in obj.get("items", []):
                    nm = it.get("name", "")
                    if not nm:
                        continue
                    if tok == nm or (len(tok) >= 5 and tok in nm) or (len(nm) >= 6 and nm in tok):
                        hit_item = (cat, it)
                        break
                if hit_item:
                    break
            if hit_item:
                cat, it = hit_item
                if cat not in targets:
                    targets.append(cat)
                if (cat, it) not in selected:
                    selected.append((cat, it))
                continue
            # 1b) 分类名/别名匹配（长别名优先，避免子串误判）
            best_cat, best_len = None, 0
            for cat, obj in els.items():
                names = [cat, obj.get("name", "")] + list(obj.get("aliases", []))
                for nm in names:
                    if nm and (tok == nm or (len(nm) >= 2 and (tok in nm or nm in tok))):
                        if len(nm) > best_len:
                            best_cat, best_len = cat, len(nm)
            if best_cat and best_cat not in targets:
                targets.append(best_cat)

    if not targets and not selected:
        return {"selected": [], "categories": [], "mode": mode, "count": 0, "seed": seed}

    rng = random.Random(seed) if seed else random.Random()

    # 2) 按组合模式取款
    if mode == ELEMENT_MODE_FIRST:
        for cat in targets:
            items = els.get(cat, {}).get("items", [])
            if items and (cat, items[0]) not in selected:
                selected.append((cat, items[0]))
    elif mode == ELEMENT_MODE_ALL:
        for cat in targets:
            for it in els.get(cat, {}).get("items", []):
                if (cat, it) not in selected:
                    selected.append((cat, it))
    elif mode == ELEMENT_MODE_RANDOM:
        pool = [(cat, it) for cat in targets for it in els.get(cat, {}).get("items", [])]
        n = max(1, min(int(random_count or 3), len(pool))) if pool else 0
        for p in (rng.sample(pool, n) if pool else []):
            if p not in selected:
                selected.append(p)
    else:  # ELEMENT_MODE_MIX 默认：每个目标分类随机一款（已有精确命中款的分类跳过）
        for cat in targets:
            items = els.get(cat, {}).get("items", [])
            if not items:
                continue
            if any(c == cat for c, _ in selected):
                continue
            selected.append((cat, rng.choice(items)))

    categories = []
    for cat, _ in selected:
        if cat not in categories:
            categories.append(cat)
    return {"selected": selected, "categories": categories, "mode": mode,
            "count": len(selected), "seed": seed}


def _element_prompt_parts(elem):
    """把命中的服饰元素转成中文/英文追加片段。"""
    if not elem or not elem.get("selected"):
        return "", "", []
    cn, en, names = [], [], []
    for cat, it in elem["selected"]:
        nm = it.get("name", "")
        if nm:
            names.append(nm)
        cn.append((nm + "：" + it.get("cn", "")) if nm else it.get("cn", ""))
        en.append(it.get("en", ""))
    mode = elem.get("mode", "")
    lead_cn = "服饰元素（%s，共%d款）：" % (mode, len(names))
    lead_en = "Outfit elements (%s, %d items): " % (mode, len(names))
    return lead_cn + "；".join(cn) + "。", lead_en + " ".join(en), names


def _element_anchor_parts(elem):
    """v5.6：把命中的服饰元素压成前置「造型元素锚点」——去掉元信息前缀
    （"服饰元素（融合，共N款）："），只保留款式名+描述，避免元信息稀释权重。
    返回 (cn, en)；未命中返回空串。元素本身很详细（每款70~150字），多款时
    锚点会较长，因此措辞仍强调"以本段服装造型为准"以对抗后文稀释。"""
    if not elem or not elem.get("selected"):
        return "", ""
    cn_items, en_items = [], []
    for cat, it in elem["selected"]:
        nm = it.get("name", "")
        c = (it.get("cn", "") or "").strip().rstrip("。；， ")
        e = (it.get("en", "") or "").strip().rstrip(". ")
        if c:
            cn_items.append((nm + "：" + c) if nm else c)
        if e:
            en_items.append(e)
    if not cn_items:
        return "", ""
    cn = "；".join(cn_items) + "。"
    en = " ".join(en_items) + "."
    return cn, en


# ---------- v4.2 视频提示词模块 ----------
def _video_template_names():
    d = _load()
    return [VIDEO_AUTO] + list(d.get("video_templates", {}).keys())


def _camera_names():
    d = _load()
    # 去重：style_data.camera_mods 已含 CAMERA_AUTO（自动（按模板）），
    # 早期直接 [CAMERA_AUTO]+keys 会产生两个"自动（按模板）"标签。
    names = [CAMERA_AUTO]
    for k in d.get("camera_mods", {}).keys():
        if k not in names:
            names.append(k)
    return names


def _motion_names():
    d = _load()
    return ["无"] + list(d.get("motion_mods", {}).keys())


def _video_duration_names():
    d = _load()
    return list(d.get("video_durations", {}).keys())


def _match_video_template(keywords="", template=VIDEO_AUTO):
    """按显式模板名或关键词命中视频模板。返回 (模板名, 模板dict)。"""
    d = _load()
    tpls = d.get("video_templates", {})
    if template and template != VIDEO_AUTO and template in tpls:
        return template, tpls[template]
    kw = keywords or ""
    best, score = None, 0
    for name, t in tpls.items():
        s = 0
        if name in kw:
            s += 3
        for a in t.get("aliases", []):
            if a and a in kw:
                s += 2
        if s > score:
            best, score = name, s
    if best:
        return best, tpls[best]
    return "", None


def build_video_prompt(base_cn="", base_en="", keywords="", template=VIDEO_AUTO,
                       camera=CAMERA_AUTO, motion="无", duration="8 秒",
                       extra_cn="", extra_en="", negative_extra="",
                       static_only=False):
    """基于图片提示词基底生成视频提示词（中/英/负向）。

    static_only=True 时（用户选「不生成」）返回空串，主节点借此保持旧行为。
    返回 dict: video_cn / video_en / video_negative / template / camera / motion / duration。
    """
    if static_only:
        return {"video_cn": "", "video_en": "", "video_negative": "",
                "template": "", "camera": "", "motion": "", "duration": ""}
    d = _load()
    tpl_name, tpl = _match_video_template(keywords, template)

    # 主体基底：优先用传入的图片提示词（已含人物/服饰/脸型/布光等一致性信息）
    cn_parts = []
    en_parts = []
    b_cn = (base_cn or "").strip()
    b_en = (base_en or "").strip()
    if b_cn:
        cn_parts.append(b_cn.rstrip("。") + "。")
    if b_en:
        en_parts.append(b_en.rstrip(".") + ".")

    # 模板动作/场景
    if tpl:
        cn_parts.append(tpl.get("cn", "").strip())
        en_parts.append(tpl.get("en", "").strip())

    # 运镜：显式优先，其次模板默认
    cam_key = camera if camera and camera != CAMERA_AUTO else (tpl.get("camera", "") if tpl else "")
    cam = d.get("camera_mods", {}).get(cam_key, {})
    cam_cn, cam_en = cam.get("cn", ""), cam.get("en", "")
    # 动作/动态词补充
    motion_cn, motion_en = "", ""
    if motion and motion != "无":
        mo = d.get("motion_mods", {}).get(motion, {})
        motion_cn, motion_en = mo.get("cn", ""), mo.get("en", "")
    elif tpl and tpl.get("motion"):
        motion_cn, motion_en = tpl.get("motion"), tpl.get("motion")

    dyn_cn, dyn_en = [], []
    if motion_cn:
        dyn_cn.append(motion_cn)
    if motion_en:
        dyn_en.append(motion_en)
    if cam_cn:
        dyn_cn.append(cam_cn)
    if cam_en:
        dyn_en.append(cam_en)
    dur = d.get("video_durations", {}).get(duration, {})
    if dur.get("cn"):
        dyn_cn.append(dur["cn"])
    if dur.get("en"):
        dyn_en.append(dur["en"])
    if dyn_cn:
        cn_parts.append("视频动态：" + "，".join(dyn_cn) + "。")
    if dyn_en:
        en_parts.append("Motion: " + ", ".join(dyn_en) + ".")

    if extra_cn and extra_cn.strip():
        cn_parts.append(extra_cn.strip().rstrip("。") + "。")
    if extra_en and extra_en.strip():
        en_parts.append(extra_en.strip().rstrip(".") + ".")

    cn_parts.append(d.get("video_quality_cn", "") + "。")
    en_parts.append(d.get("video_quality_en", "") + ".")

    negative = d.get("video_negative", "")
    if negative_extra and negative_extra.strip():
        negative = negative + "\n" + negative_extra.strip()

    return {
        "video_cn": "".join(cn_parts),
        "video_en": " ".join(en_parts),
        "video_negative": negative,
        "template": tpl_name,
        "camera": cam_key,
        "motion": motion if motion and motion != "无" else (tpl.get("motion", "") if tpl else ""),
        "duration": duration,
    }


# v5.2：角色造型前置块——把预设专属的发型/头饰/服饰/配饰结构化字段提到正文最前，
#   作为"本角色专属造型"强锚点。这 4 个字段 81 个预设几乎全不相同（审计：服饰 81/81 唯一、
#   头饰 80/81 唯一），前置后模型第一眼读到的是角色差异而非通用形容，解决"换角色出图同款"。
def _role_focus_cn(p, strip_outfit=False):
    # v5.3：strip_outfit=True（命中服装类元素）时跳过"服饰"段，
    #   避免前置块把 preset 原服饰又塞回提示词、与新增元素衣服重叠。
    #   发式/头饰/配饰照常保留——它们是叠加锚点，不与服装元素冲突。
    parts = []
    for label, key in (("发式", "hairstyle"), ("头饰", "headdress"),
                       ("服饰", "costume"), ("配饰", "accessories")):
        if strip_outfit and key == "costume":
            continue
        v = (p.get(key) or "").strip().rstrip("。；， ")
        if v:
            parts.append(label + "：" + v)
    if not parts:
        return ""
    return "本角色专属造型（重点呈现，勿与其他角色混同）：" + "；".join(parts) + "。"


def build_prompt(keywords="", era=ERA_AUTO, preset=AUTO_PRESET, face=FACE_AUTO,
                 style=STYLE_WRITE, shot="半身特写", detail="详细", light=LIGHT_AUTO,
                 output_lang="中英双语",
                 extra_cn="", extra_en="", negative_extra="", manual_cn="",
                 ref_cn="", ref_en="",
                 elements="", element_classify=ELEMENT_AUTO, element_mode=ELEMENT_MODE_MIX,
                 element_random_count=3, seed=0, angle=ANGLE_AUTO,
                 video_output=VIDEO_AUTO, video_template=VIDEO_AUTO, video_camera=CAMERA_AUTO,
                 video_motion="无", video_duration="8 秒",
                 video_cn="", video_en="", video_negative_extra=""):
    """核心生成逻辑。返回 dict：positive_cn / positive_en / negative / info 以及预设元信息（供前端预览用）。
    v4.2：video_output=VIDEO_AUTO 表示在图片基底上生成视频提示词；「不生成」则保留旧行为。"""
    keywords = keywords or ""
    preset = preset or AUTO_PRESET
    d = _load()
    faces = d.get("faces", {})

    m = _match(keywords, era)

    # v4.0 服饰元素匹配（多分类/融合/随机），独立于预设
    elem = _match_elements(elements, element_classify, element_mode, element_random_count, seed)
    elem_cn, elem_en, elem_names = _element_prompt_parts(elem)
    # v5.6：元素服饰前置锚点——去掉元信息前缀，只留款式名+描述，提到正文之前
    elem_anchor_cn, elem_anchor_en = _element_anchor_parts(elem)

    # v5.4 拍摄角度：显式控件优先，其次关键词别名匹配
    angle_cn, angle_en, angle_key = _angle_prompt_parts(angle, keywords)

    # 选预设
    p = None
    if preset and preset != AUTO_PRESET:
        for item in d["presets"]:
            if item["name"] == preset:
                p = item
                break
    if p is None:
        p = m["preset"]
        source = "keyword"
        matched_alias = m["matched"]
    else:
        source = "manual"
        matched_alias = preset

    # 脸型：显式参数优先，其次关键词里识别到的
    face_key = None
    face_from = ""
    if face and face != FACE_AUTO and face in faces:
        face_key, face_from = face, "widget"
    elif m["face"]:
        face_key, face_from = m["face"], "keyword"
    face_obj = faces.get(face_key) if face_key else None

    # 布光：显式参数优先，其次关键词
    light_key = None
    if light and light != LIGHT_AUTO and light in d.get("light_mods", {}):
        light_key = light
    elif m["light"]:
        light_key = m["light"]

    shot_cn = SHOT_CN.get(shot, SHOT_CN["半身特写"])
    shot_en = SHOT_EN.get(shot, SHOT_EN["半身特写"])
    qual_cn = QUALITY_CN.get(style, QUALITY_CN[STYLE_COMMON]).get(detail, QUALITY_CN[STYLE_COMMON]["详细"])
    qual_en = QUALITY_EN.get(style, QUALITY_EN[STYLE_COMMON]).get(detail, QUALITY_EN[STYLE_COMMON]["详细"])

    base_cn = _clean_cn(p["cn"])
    base_en = _clean_en(p["en"])
    if face_obj:
        base_cn = _scrub_face_cn(base_cn)
        base_en = _scrub_face_en(base_en)
    # v9.0：命中服装类元素时删掉预设自带服饰句，避免衣服重复
    # v5.3：传入 preset 做 costume 片段级兜底删除（覆盖新句式/整段句式）
    _hit_outfit = _has_outfit_element(elem)
    base_cn, base_en = _strip_preset_outfit(base_cn, base_en, elem, p)

    era_key = p.get("era", "")
    prefix_cn = _era_prefix(style, era_key, ERA_PREFIX_CN, PREFIX_CN.get(style, ""))
    prefix_en = _era_prefix(style, era_key, ERA_PREFIX_EN, PREFIX_EN.get(style, ""))

    # 中文
    # v5.2：角色专属造型前置——把本预设的发型/头饰/服饰/配饰提到最前作为强锚点，
    #   再接完整正文；脸型预设(face_obj)会 scrub 面部，前置块与其一致照常生成。
    focus_cn = _role_focus_cn(p, strip_outfit=_hit_outfit)
    # v5.5：角度前置为构图第一锚点。旧版把角度塞在 mods 末尾（倒数第二句），前面压着数百字
    #   容貌/服饰描述，后面紧跟"半身特写镜头，人物居中"把构图拉回标准正面 → 换角度出图几乎不变。
    cn_parts = [prefix_cn]
    if angle_cn:
        cn_parts.append("【拍摄角度·构图基准·最高优先级】" + angle_cn
                        + "；人物朝向、镜头机位与视线严格服从该角度，全画面构图以此为准，不受其他正面描述影响。")
    # v5.6：元素服饰前置为造型锚点（紧跟角度之后、角色正文之前）。
    #   _hit_outfit 时预设原服饰已被 strip，此段是唯一服装来源，必须前置；
    #   发型/头饰类元素作为叠加锚点前置同样能提升权重，不与预设冲突。
    if elem_anchor_cn:
        cn_parts.append("【服饰元素·本角色专属造型·最高优先级】" + elem_anchor_cn
                        + "；全身服装造型严格以本段为准，勿套用预设默认服饰或其他角色服装。")
    cn_parts.append(focus_cn + base_cn + "。")
    mods_cn = []
    # v5.5：角度已前置，不再进 mods（重复出现会稀释权重）
    if face_obj:
        mods_cn.append("脸型：" + face_obj["cn"])
    if m["color"]:
        mods_cn.append(d["color_mods"][m["color"]])
    if m["scene"]:
        mods_cn.append("氛围：" + d["scene_mods"][m["scene"]])
    if m["scene2"]:
        mods_cn.append("氛围：" + d["scene_mods"][m["scene2"]])
    if m["vibe"]:
        mods_cn.append("气质：" + d["vibe_mods"][m["vibe"]])
    if m["vibe2"]:
        mods_cn.append("气质：" + d["vibe_mods"][m["vibe2"]])
    if m["pose"]:
        mods_cn.append("姿势：" + d["pose_mods"][m["pose"]])
    if m["body"]:
        mods_cn.append("身材：" + d["body_mods"][m["body"]])
    if light_key:
        mods_cn.append("布光：" + d["light_mods"][light_key]["cn"])
    # v5.6：elem_cn 已前置为造型锚点，不再进 mods（重复出现会稀释权重）
    if extra_cn and extra_cn.strip():
        mods_cn.append(extra_cn.strip().strip("。"))
    if mods_cn:
        cn_parts.append("；".join(mods_cn) + "。")
    # v5.5：景别词与拍摄角度协调（去掉"人物居中"这类把构图拉回正面的暗示）
    shot_cn_a, _ = _shot_with_angle(shot_cn, shot_en, angle_key)
    cn_parts.append(shot_cn_a + "，")
    cn_parts.append(qual_cn)
    auto_cn = "".join(cn_parts)

    # English
    en_parts = [prefix_en]
    if angle_en:
        en_parts.append("[Camera angle / composition - PRIMARY, override other framing cues]: " + angle_en
                        + ". The subject orientation, camera position and gaze MUST strictly follow this angle across the entire frame, overriding any other frontal-facing descriptions.")
    # v5.6：元素服饰前置为造型锚点（紧跟角度之后、角色正文之前）
    if elem_anchor_en:
        en_parts.append("[Costume elements - PRIMARY, this character's signature outfit]: " + elem_anchor_en
                        + " The entire outfit MUST strictly follow these costume elements, never default to the preset clothing or another character's attire.")
    en_parts.append(base_en + ".")
    mods_en = []
    # v5.5：角度已前置，不再进 mods（重复出现会稀释权重）
    if face_obj:
        mods_en.append("face shape: " + face_obj["en"])
    if m["color"]:
        mods_en.append("color accent: " + COLOR_EN.get(m["color"], ""))
    if m["scene"]:
        mods_en.append("atmosphere: " + SCENE_EN.get(m["scene"], ""))
    if m["scene2"]:
        mods_en.append("atmosphere: " + SCENE_EN.get(m["scene2"], ""))
    vibe_en_extra = d.get("vibe_en_extra", {})
    if m["vibe"]:
        mods_en.append("mood: " + (VIBE_EN.get(m["vibe"]) or vibe_en_extra.get(m["vibe"], "")))
    if m["vibe2"]:
        mods_en.append("mood: " + (VIBE_EN.get(m["vibe2"]) or vibe_en_extra.get(m["vibe2"], "")))
    if m["pose"]:
        mods_en.append("pose: " + POSE_EN.get(m["pose"], ""))
    if m["body"]:
        mods_en.append("figure: " + BODY_EN.get(m["body"], ""))
    if light_key:
        mods_en.append("lighting: " + d["light_mods"][light_key]["en"])
    # v5.6：elem_en 已前置为造型锚点，不再进 mods（重复出现会稀释权重）
    if extra_en and extra_en.strip():
        mods_en.append(extra_en.strip().strip("."))
    if mods_en:
        en_parts.append(" ".join(x for x in mods_en if x) + ".")
    # v5.5：景别词与拍摄角度协调（去掉"subject centred"这类把构图拉回正面的暗示）
    _, shot_en_a = _shot_with_angle(shot_cn, shot_en, angle_key)
    en_parts.append(shot_en_a[:1].upper() + shot_en_a[1:] + ",")
    en_parts.append(qual_en)
    positive_en = " ".join(en_parts)

    negative = NEGATIVE_DEFAULT
    if negative_extra and negative_extra.strip():
        negative = negative + "\n" + negative_extra.strip()

    # 手动修改的提示词优先（前端「提示词预览（可修改）」框的值；为空则用自动生成）
    # v5.1：若预览框文本明显属于别的角色/时代（换角色或旧工作流残留），自动弃用，回退当前角色正文。
    manual_stale = _manual_stale_role(manual_cn, p, d)
    manual = bool(manual_cn and manual_cn.strip()) and not manual_stale
    positive_cn = manual_cn.strip() if manual else auto_cn

    # 参考图条款：无论自动还是手改都追加在末尾
    if ref_cn and positive_cn:
        positive_cn = positive_cn.rstrip() + ref_cn
    if ref_en and positive_en:
        positive_en = positive_en.rstrip() + " " + ref_en

    if output_lang == "仅中文":
        positive_en = ""
    elif output_lang == "仅英文":
        positive_cn = ""

    # v4.2 视频提示词：基于图片基底（未手改时的自动文本，保证人物/服饰一致性）生成
    vstatic = (video_output == VIDEO_OUTPUT_NONE)
    vinfo = build_video_prompt(
        base_cn=auto_cn, base_en=positive_en,
        keywords=keywords, template=video_template, camera=video_camera,
        motion=video_motion, duration=video_duration,
        extra_cn=video_cn, extra_en=video_en, negative_extra=video_negative_extra,
        static_only=vstatic,
    )
    if vstatic:
        # 允许独立传入的视频提示词（用于只填视频文本的模式）
        vinfo["video_cn"] = video_cn or ""
        vinfo["video_en"] = video_en or ""
        vinfo["video_negative"] = (vinfo.get("video_negative") or "") or ""

    kw_hint = _keywords_hint(p)
    info_obj = {
        "preset": p["name"],
        "preset_id": p["id"],
        "era": p.get("era", ""),
        "matched": matched_alias,
        "source": source,
        "face": face_key or "",
        "face_from": face_from,
        "colors": m["color"],
        "scene": m["scene"],
        "scene2": m["scene2"],
        "vibe": m["vibe"],
        "vibe2": m["vibe2"],
        "pose": m["pose"],
        "body": m["body"],
        "light": light_key or "",
        "style": style,
        "shot": shot,
        "angle": angle_key,
        "detail": detail,
        "manual_cn": manual,
        "manual_stale": manual_stale,
        "keywords_hint": kw_hint,
        "has_ref": bool(ref_cn),
        "element_categories": elem.get("categories", []),
        "element_names": elem_names,
        "element_mode": elem.get("mode", ""),
        "element_count": elem.get("count", 0),
        "seed": seed,
        "video_template": vinfo.get("template", ""),
        "video_camera": vinfo.get("camera", ""),
        "video_motion": vinfo.get("motion", ""),
        "video_duration": vinfo.get("duration", ""),
    }
    info = json.dumps(info_obj, ensure_ascii=False)

    return {
        "positive_cn": positive_cn,
        "positive_en": positive_en,
        "negative": negative,
        "info": info,
        "info_obj": info_obj,
        "auto_cn": auto_cn,
        "preset": p["name"],
        "preset_id": p["id"],
        "era": p.get("era", ""),
        "matched": matched_alias,
        "source": source,
        "face": face_key or "",
        "light": light_key or "",
        "angle": angle_key,
        "aliases": list(p.get("aliases", [])),
        "keywords_hint": kw_hint,
        "manual": manual,
        "element_categories": elem.get("categories", []),
        "element_names": elem_names,
        "element_mode": elem.get("mode", ""),
        "element_count": elem.get("count", 0),
        "seed": seed,
        "video_cn": vinfo.get("video_cn", ""),
        "video_en": vinfo.get("video_en", ""),
        "video_negative": vinfo.get("video_negative", ""),
        "video_template": vinfo.get("template", ""),
        "video_camera": vinfo.get("camera", ""),
        "video_motion": vinfo.get("motion", ""),
        "video_duration": vinfo.get("duration", ""),
        "video_info": vinfo,
    }




# ---------- v4.5 多人场景提示词模块 ----------
def _group_link_names():
    d = _load()
    return [GROUP_LINK_AUTO, GROUP_LINK_NONE] + list(d.get("group_links", {}).keys())


def _group_layout_names():
    d = _load()
    return [GROUP_LAYOUT_AUTO] + list(d.get("group_layouts", {}).keys())


def _single_character_desc(idx, preset, keywords, elements, light, seed):
    """为多人场景中单个角色生成 {cn, en, preset, matched} 描述（不含镜头/画质尾缀）。"""
    d = _load()
    preset = preset or AUTO_PRESET
    m = _match(keywords or "")
    p = None
    if preset and preset != AUTO_PRESET:
        for item in d["presets"]:
            if item["name"] == preset:
                p = item
                break
    if p is None:
        p = m["preset"]
        source, matched = "keyword", m["matched"]
    else:
        source, matched = "manual", preset

    base_cn = _clean_cn(p["cn"])
    base_en = _clean_en(p["en"])

    # 该角色的服饰元素（复用全局元素匹配器）
    elem = _match_elements(elements or "", "", ELEMENT_MODE_MIX, 3, seed + idx if seed else 0)
    elem_cn, elem_en, elem_names = _element_prompt_parts(elem)
    # v5.6：元素服饰前置锚点（去掉元信息前缀）
    elem_anchor_cn, elem_anchor_en = _element_anchor_parts(elem)
    # v9.0：命中服装类元素时删掉预设自带服饰句，避免衣服重复（发型/头饰类不删）
    # v5.3：传入 preset 做 costume 片段级兜底删除
    base_cn, base_en = _strip_preset_outfit(base_cn, base_en, elem, p)

    mods_cn, mods_en = [], []
    if m["color"]:
        mods_cn.append(d["color_mods"][m["color"]])
        mods_en.append("color accent: " + COLOR_EN.get(m["color"], ""))
    if m["pose"]:
        mods_cn.append("姿势：" + d["pose_mods"][m["pose"]])
        mods_en.append("pose: " + POSE_EN.get(m["pose"], ""))
    if m["vibe"]:
        mods_cn.append("气质：" + d["vibe_mods"][m["vibe"]])
        mods_en.append("mood: " + VIBE_EN.get(m["vibe"], ""))
    if light and light != LIGHT_AUTO and light in d.get("light_mods", {}):
        mods_cn.append("布光：" + d["light_mods"][light]["cn"])
        mods_en.append("lighting: " + d["light_mods"][light]["en"])
    # v5.6：elem 已前置为造型锚点，不再进 mods（重复出现会稀释权重）

    # v5.6：元素服饰锚点前置到该角色描述最前（strip 后是唯一服装来源）
    anchor_cn = anchor_en = ""
    if elem_anchor_cn:
        anchor_cn = "【服饰元素·本角色专属造型·最高优先级】" + elem_anchor_cn \
                    + "；全身服装造型严格以本段为准，勿套用预设默认服饰或其他角色服装。"
        anchor_en = "[Costume elements - PRIMARY, this character's signature outfit]: " + elem_anchor_en \
                    + " The entire outfit MUST strictly follow these costume elements, never default to the preset clothing or another character's attire."

    cn = anchor_cn + base_cn + ("；" + "；".join(mods_cn) + "。" if mods_cn else "。")
    en = anchor_en + base_en + (" " + " ".join(x for x in mods_en if x) + "." if mods_en else ".")
    return {
        "cn": cn, "en": en, "preset": p["name"], "matched": matched,
        "source": source, "elements": elem_names, "keywords": keywords or "",
    }


def build_group_prompt(count=2, keywords="", style=STYLE_WRITE, shot="全身",
                       detail="详细", light=LIGHT_AUTO, output_lang="中英双语",
                       layout=GROUP_LAYOUT_AUTO, link=GROUP_LINK_AUTO, link_seed=0,
                       characters=None, extra_cn="", extra_en="", negative_extra="",
                       manual_cn="", blend=BLEND_AUTO, angle=ANGLE_AUTO):
    """多人场景提示词：N 个角色各自预设/服饰/关键词 -> 统一构图 + 衔接动作 -> 中英文。"""
    count = max(1, min(int(count or 1), GROUP_MAX))
    d = _load()
    # v8.1：背景衔接模式。单人无需融合；自动模式在双人以上启用"统一场景 + 柔和羽化"。
    blend_mode = blend or BLEND_AUTO
    if blend_mode == BLEND_AUTO:
        blend_mode = BLEND_UNIFIED if count >= 2 else BLEND_OFF
    if count < 2:
        blend_mode = BLEND_OFF
    blend_cn = GROUP_BLEND_CN.get(blend_mode, "")
    blend_en = GROUP_BLEND_EN.get(blend_mode, "")
    characters = characters or []
    while len(characters) < count:
        characters.append({})

    import random
    rng = random.Random(link_seed) if link_seed else random.Random()

    # 逐个角色生成描述
    # v5.4 拍摄角度：作用于整幅画面的机位/视角（显式控件优先，其次关键词别名）
    angle_cn, angle_en, angle_key = _angle_prompt_parts(angle, keywords)

    chars = []
    for i in range(count):
        c = characters[i] if i < len(characters) else {}
        chars.append(_single_character_desc(
            idx=i,
            preset=c.get("preset", AUTO_PRESET),
            keywords=c.get("keywords", "") or (keywords if i == 0 else ""),
            elements=c.get("elements", ""),
            light=light,
            seed=link_seed,
        ))

    # 构图
    # v8.8：单人必须走单人构图，绝不套用"多人扇形展开/群像气势恢宏"等多人模板，
    #   否则"一人同框 + 群像气势恢宏"自相矛盾，模型会画出一群人。
    SINGLE_LAYOUT_CN = "单人居中构图，人物独占画面中心，无其他人物，背景简洁不拥挤"
    SINGLE_LAYOUT_EN = "single-subject centered composition, one person alone filling the frame, clean uncluttered background, no other people"
    layouts = d.get("group_layouts", {})
    layout_cn = layout_en = ""
    if count < 2:
        # 单人：无论自动还是手动选了多人构图，都强制单人构图标签
        key = GROUP_SINGLE_LAYOUT
        layout_cn, layout_en = SINGLE_LAYOUT_CN, SINGLE_LAYOUT_EN
    elif layout == GROUP_LAYOUT_AUTO:
        # 按人数自动推荐（2 人起）
        prefer = {2: ["双人对称中景", "双人前后错落", "并肩全身"],
                  3: ["三人品字形"], 4: ["多人扇形展开"]}.get(count, ["多人扇形展开"])
        key = prefer[0] if prefer[0] in layouts else (list(layouts.keys())[0] if layouts else "")
        if key in layouts:
            layout_cn, layout_en = layouts[key]["cn"], layouts[key]["en"]
    else:
        key = layout
        if key in layouts:
            layout_cn, layout_en = layouts[key]["cn"], layouts[key]["en"]

    # 衔接动作
    links = d.get("group_links", {})
    link_cn = link_en = ""
    if link == GROUP_LINK_AUTO:
        keys = list(links.keys())
        key_link = rng.choice(keys) if keys else ""
    elif link == GROUP_LINK_NONE:
        key_link = ""
    else:
        key_link = link
    if key_link in links:
        link_cn = "，" + links[key_link]["cn"]
        link_en = ", " + links[key_link]["en"]

    # 数量中文
    num_cn = {1: "一人", 2: "两人", 3: "三人", 4: "四人", 5: "五人", 6: "六人"}.get(count, "%d人" % count)
    num_en = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}.get(count, str(count))
    # v8.8：单人开头——中文"单人"、英文"a single figure one person only"，不用"同框"/"one figures"
    if count == 1:
        head_cn = "单人"
        head_en = "a single figure, one person only,"
    else:
        head_cn = num_cn + "同框"
        head_en = num_en + " figures in one frame,"

    # 前缀 / 画质 / 景别
    prefix_cn = _era_prefix(style, "古装", ERA_PREFIX_CN, PREFIX_CN.get(style, ""))
    prefix_en = _era_prefix(style, "古装", ERA_PREFIX_EN, PREFIX_EN.get(style, ""))
    shot_cn = SHOT_CN.get(shot, SHOT_CN["全身"])
    shot_en = SHOT_EN.get(shot, SHOT_EN["全身"])
    qual_cn = QUALITY_CN.get(style, QUALITY_CN[STYLE_COMMON]).get(detail, QUALITY_CN[STYLE_COMMON]["详细"])
    qual_en = QUALITY_EN.get(style, QUALITY_EN[STYLE_COMMON]).get(detail, QUALITY_EN[STYLE_COMMON]["详细"])

    # 组装中文：前缀 + 多人构图开头 + 角色依次描述（衔接词连接）+ 画质
    # 按人数智能分配位置标签（2人用左/右，3人用左/中/右，更多依次追加）
    _label_sets_cn = {
        1: ["画面人物"], 2: ["左侧人物", "右侧人物"],
        3: ["左侧人物", "中间人物", "右侧人物"],
        4: ["左侧人物", "中间人物", "右侧人物", "后方人物"],
        5: ["左侧人物", "中间人物", "右侧人物", "后方人物", "前方人物"],
        6: ["左侧人物", "中间人物", "右侧人物", "后方人物", "前方人物", "另一人物"],
    }
    # v7.2：7 人以上按空间方位循环扩展标签，避免全是"人物N"
    if count > 6:
        _extra_pos = ["左侧人物", "中间人物", "右侧人物", "后方人物", "前方人物",
                      "另一人物", "前景人物", "背景人物", "陪衬人物", "远景人物"]
        _label_sets_cn[count] = [_extra_pos[i % len(_extra_pos)] for i in range(count)]
    label_cn = _label_sets_cn.get(count, ["人物%d" % (i + 1) for i in range(count)])
    # v5.5：角度提到多人构图说明之前，作为全画面第一锚点（旧版在构图说明之后，权重被压低）。
    cn_parts = [prefix_cn]
    if angle_cn:
        cn_parts.append("【拍摄角度·构图基准·最高优先级】" + angle_cn
                        + "；全体人物朝向、镜头机位与视线严格服从该角度，全画面构图以此为准。")
    cn_parts.append(head_cn + "，" + (blend_cn + "，" if blend_cn else "") + (layout_cn + "，" if layout_cn else ""))
    seg_cn = []
    for i, ch in enumerate(chars):
        lbl = label_cn[i] if i < len(label_cn) else ("人物%d" % (i + 1))
        seg = "%s：%s" % (lbl, ch["cn"])
        if i > 0 and link_cn:
            seg = link_cn.strip("，") + "，" + seg
        seg_cn.append(seg)
    cn_parts.append("；".join(seg_cn) + "。")
    if extra_cn and extra_cn.strip():
        cn_parts.append(extra_cn.strip().strip("。") + "。")
    shot_cn_a, _ = _shot_with_angle(shot_cn, shot_en, angle_key)
    cn_parts.append(shot_cn_a + "，")
    cn_parts.append(qual_cn)
    auto_cn = "".join(cn_parts)

    # 组装英文
    _label_sets_en = {
        1: ["the figure"],
        2: ["the figure on the left", "the figure on the right"],
        3: ["the figure on the left", "the central figure", "the figure on the right"],
        4: ["the figure on the left", "the central figure", "the figure on the right", "the figure behind"],
        5: ["the figure on the left", "the central figure", "the figure on the right", "the figure behind", "the figure in front"],
        6: ["the figure on the left", "the central figure", "the figure on the right", "the figure behind", "the figure in front", "the other figure"],
    }
    # v7.2：7 人以上按空间方位循环扩展英文标签
    if count > 6:
        _extra_pos_en = ["the figure on the left", "the central figure", "the figure on the right",
                         "the figure behind", "the figure in front", "another figure",
                         "the figure in the foreground", "the figure in the background",
                         "the supporting figure", "the distant figure"]
        _label_sets_en[count] = [_extra_pos_en[i % len(_extra_pos_en)] for i in range(count)]
    label_en = _label_sets_en.get(count, ["figure %d" % (i + 1) for i in range(count)])
    # v5.5：角度提到多人构图说明之前，作为全画面第一锚点。
    en_parts = [prefix_en]
    if angle_en:
        en_parts.append("[Camera angle / composition - PRIMARY, override other framing cues]: " + angle_en
                        + ". All figures' orientation, camera position and gaze MUST strictly follow this angle across the entire frame.")
    en_parts.append(head_en + " " + (blend_en + ", " if blend_en else "") + (layout_en + ", " if layout_en else ""))
    seg_en = []
    for i, ch in enumerate(chars):
        lbl = label_en[i] if i < len(label_en) else ("figure %d" % (i + 1))
        seg = "%s: %s" % (lbl, ch["en"])
        if i > 0 and link_en:
            seg = link_en.strip(", ") + ", " + seg
        seg_en.append(seg)
    en_parts.append("; ".join(seg_en) + ".")
    if extra_en and extra_en.strip():
        en_parts.append(extra_en.strip().strip(".") + ".")
    _, shot_en_a = _shot_with_angle(shot_cn, shot_en, angle_key)
    en_parts.append(shot_en_a[:1].upper() + shot_en_a[1:] + ", ")
    en_parts.append(qual_en)
    positive_en = " ".join(en_parts)

    # v8.9：手动预览优先——但若手动文本是"人数变更前的陈旧文本"则丢弃，
    #   防止人数已降到 1、预览框却残留"群像/多人扇形展开"旧文本，导致出图仍是一群人。
    def _manual_stale(text, n):
        if not text or not text.strip():
            return False
        s = text.strip()
        # 文本里声明的人数（中文"N人同框"/"单人"，英文"N figures"/"one figure"）
        declared = None
        m = re.search(r"([一二两三四五六七八九十\d]+)人同框", s)
        if m:
            cn_num = {"一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5,
                      "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
            tok = m.group(1)
            declared = cn_num.get(tok, int(tok) if tok.isdigit() else None)
        if declared is None:
            m = re.search(r"\b(one|single)\b\s+figure", s, re.I)
            if m:
                declared = 1
        if declared is None:
            m = re.search(r"\b(two|three|four|five|six|seven|eight|nine|ten)\s+figures", s, re.I)
            if m:
                en_num = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
                          "seven": 7, "eight": 8, "nine": 9, "ten": 10}
                declared = en_num.get(m.group(1).lower())
        if declared is not None and declared != n:
            return True
        # 单人不许含群体构图残留词
        if n == 1:
            for w in ("群像", "扇形展开", "依次排开", "多人", "group portrait",
                      "arranged in sequence", "figures in one frame", "group composition"):
                if w in s:
                    return True
        return False

    manual_effective = "" if _manual_stale(manual_cn, count) else manual_cn
    positive_cn = manual_effective.strip() if (manual_effective and manual_effective.strip()) else auto_cn
    if output_lang == "仅中文":
        positive_en = ""
    elif output_lang == "仅英文":
        positive_cn = ""

    negative = NEGATIVE_DEFAULT
    if blend_mode != BLEND_OFF:
        negative = negative + "\n" + NEGATIVE_SEAM
    if negative_extra and negative_extra.strip():
        negative = negative + "\n" + negative_extra.strip()

    info_obj = {
        "count": count, "layout": key, "link": key_link, "link_seed": link_seed,
        "blend": blend_mode,
        "characters": [{"preset": ch["preset"], "matched": ch["matched"],
                        "source": ch["source"], "elements": ch["elements"]} for ch in chars],
        "style": style, "shot": shot, "detail": detail, "light": light,
        "angle": angle_key,
        "manual_cn": bool(manual_cn and manual_cn.strip()),
    }
    return {
        "positive_cn": positive_cn, "positive_en": positive_en, "negative": negative,
        "info": json.dumps(info_obj, ensure_ascii=False), "info_obj": info_obj,
        "auto_cn": auto_cn, "count": count, "layout": key, "link": key_link,
    }


class GuzhuangGroupPrompt:
    """v4.5 多人场景提示词节点：N 个角色独立配置 + 衔接动作 + 构图，输出中英文正负提示词。"""

    @classmethod
    def INPUT_TYPES(cls):
        # 为每个人生成一组控件（multiline 文本框 + 下拉），共 GROUP_MAX 组（v7.2 提升到 16）
        req = {
            "画面人数": ("INT", {"default": 2, "min": 1, "max": GROUP_MAX, "step": 1,
                              "tooltip": "画面中的人物数量，1-16 人；可拖动调整，只有 <= 人数的人物配置生效。"}),
            "场景关键词": ("STRING", {"multiline": True, "default": "",
                                  "placeholder": "整体场景/氛围关键词，可选：宫廷夜宴 / 春日园林 / 仙侠云海 ..."}),
            "风格": (STYLES, {"default": STYLE_WRITE}),
            "景别": (SHOTS, {"default": "全身"}),
            "构图": (_group_layout_names(), {"default": GROUP_LAYOUT_AUTO}),
            "衔接动作": (_group_link_names(), {"default": GROUP_LINK_AUTO,
                                          "tooltip": "角色之间的动作衔接；随机会按种子抽取，无则各自独立。"}),
            "衔接种子": ("INT", {"default": 0, "min": 0, "max": 999999999, "step": 1,
                              "tooltip": "衔接动作随机种子，0=每次随机；固定数值可复现。"}),
        }
        opt = {
            "布光": (_light_names(), {"default": LIGHT_AUTO}),
            "细节程度": (DETAILS, {"default": "详细"}),
            "输出语言": (LANGS, {"default": "中英双语"}),
        }
        # 每个角色 3 个控件：预设 / 专属关键词 / 服饰元素
        for i in range(1, GROUP_MAX + 1):
            opt["人物%d·预设" % i] = (_preset_names(), {"default": AUTO_PRESET})
            opt["人物%d·关键词" % i] = ("STRING", {"multiline": True, "default": ""})
            opt["人物%d·服饰" % i] = ("STRING", {"multiline": True, "default": ""})
        opt["追加中文"] = ("STRING", {"multiline": True, "default": ""})
        opt["追加英文"] = ("STRING", {"multiline": True, "default": ""})
        opt["追加负面词"] = ("STRING", {"multiline": True, "default": ""})
        opt["多人场景预览（可修改）"] = ("STRING", {"multiline": True, "default": "",
                                             "tooltip": "改参数后实时显示生成的多人中文提示词，可直接编辑；清空恢复自动生成。"})
        # v8.1：新控件追加到末尾而不是插在中间，保证旧多人工作流 widgets_values 索引零迁移。
        opt["背景融合"] = (BLEND_MODES, {"default": BLEND_AUTO,
                                      "tooltip": "多人画面背景无缝衔接：自动双人以上启用统一场景+羽化过渡，并追加拼接缝负面词；单人自动关闭。"})
        # v5.4：拍摄角度追加在末尾，旧工作流 widgets_values 索引零迁移。
        opt["拍摄角度"] = (_angle_names(), {"default": ANGLE_AUTO,
                                        "tooltip": "整幅画面的机位/视角：正面/左右侧面/俯拍/仰拍/过肩等；选后全员按该角度生成。"})
        return {"required": req, "optional": opt}

    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("正向提示词（中文）", "正向提示词（英文）", "负向提示词", "命中信息")
    FUNCTION = "generate"
    CATEGORY = "古装提示词"
    DESCRIPTION = "【多人专用】多人物场景提示词：1-16 人，每人独立设置角色预设/专属关键词/服饰元素；角色间衔接动作可指定或随机，多种构图；v8.1 新增「背景融合」：强制同一连续场景/共享光源透视/交界羽化，并追加分屏拼接缝负面词，根治双人多人中间硬分界线；输出中英文正负提示词可直接外接。"

    def generate(self, 画面人数=2, 场景关键词="", 风格=STYLE_WRITE, 景别="全身",
                 构图=GROUP_LAYOUT_AUTO, 衔接动作=GROUP_LINK_AUTO, 衔接种子=0,
                 布光=LIGHT_AUTO, 细节程度="详细", 输出语言="中英双语",
                 背景融合=BLEND_AUTO, 拍摄角度=ANGLE_AUTO,
                 追加中文="", 追加英文="", 追加负面词="", **kwargs):
        manual = kwargs.get("多人场景预览（可修改）", kwargs.get("多人场景预览", "")) or ""
        characters = []
        for i in range(1, GROUP_MAX + 1):
            characters.append({
                "preset": kwargs.get("人物%d·预设" % i, AUTO_PRESET),
                "keywords": kwargs.get("人物%d·关键词" % i, ""),
                "elements": kwargs.get("人物%d·服饰" % i, ""),
            })
        res = build_group_prompt(
            count=画面人数, keywords=场景关键词, style=风格, shot=景别,
            detail=细节程度, light=布光, output_lang=输出语言,
            layout=构图, link=衔接动作, link_seed=衔接种子,
            characters=characters, extra_cn=追加中文, extra_en=追加英文,
            negative_extra=追加负面词, manual_cn=manual, blend=背景融合,
            angle=拍摄角度,
        )
        return (res["positive_cn"], res["positive_en"], res["negative"], res["info"])



class GuzhuangVideoPrompt:
    """独立视频提示词节点（v4.2）：直接产出视频正向/负向提示词，供视频生成工作流复用。
    内部复用主节点的 build_prompt 得到人物/服饰基底，再叠加视频模板/运镜/动作/时长。"""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "关键词": ("STRING", {
                    "multiline": True, "default": "雪原武侠 清冷",
                    "placeholder": "输入人物/服饰/风格关键词，或直接写视频模板名：雪原武侠/神明少女/太极/街舞/霓裳羽衣舞/敦煌飞天...",
                }),
                "视频模板": (_video_template_names(), {"default": VIDEO_AUTO}),
                "运镜": (_camera_names(), {"default": CAMERA_AUTO}),
                "视频动作": (_motion_names(), {"default": "无"}),
                "视频时长": (_video_duration_names(), {"default": "8 秒"}),
                "视频预览（可修改）": ("STRING", {
                    "multiline": True, "default": "",
                    "tooltip": "改参数后实时显示生成的中文视频提示词，可直接编辑；清空则恢复自动生成。",
                }),
            },
            "optional": {
                # 基底人物/服饰：折叠收起，需要时展开
                "预设角色": (_preset_names(), {"default": AUTO_PRESET, "advanced": True}),
                "时代分类": (_eras(), {"default": ERA_AUTO, "advanced": True}),
                "脸型": (_face_names(), {"default": FACE_AUTO, "advanced": True}),
                "布光": (_light_names(), {"default": LIGHT_AUTO, "advanced": True}),
                "服饰元素": ("STRING", {"multiline": True, "default": "", "advanced": True}),
                "输出语言": (LANGS, {"default": "中英双语", "advanced": True}),
                "视频追加词": ("STRING", {"multiline": True, "default": ""}),
                "视频负面词": ("STRING", {"multiline": True, "default": ""}),
                # v5.4：拍摄角度追加在末尾，旧工作流 widgets_values 索引零迁移。
                "拍摄角度": (_angle_names(), {"default": ANGLE_AUTO,
                                          "tooltip": "机位/人物朝向基底：正面/左右侧面/俯拍/仰拍等；选后人物按该角度生成，叠加在视频动态之上。"}),
            },
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("视频提示词（中文）", "视频提示词（英文）", "视频负向提示词", "命中信息")
    FUNCTION = "generate"
    CATEGORY = "古装提示词"
    DESCRIPTION = "【视频专用】古装/多时代视频提示词：12 套视频模板（雪原武侠/神明少女/太极/街舞/霓裳羽衣舞/敦煌飞天等）+ 运镜/动作/时长；输出（中文/英文/负向）可直接外接 Wan2.2/MiniMax-H3 等视频工作流的文本编码器。图片请用「古装服饰提示词」节点。v4.4 控件分组折叠。"

    def generate(self, 关键词="", 视频模板=VIDEO_AUTO, 运镜=CAMERA_AUTO, 视频动作="无",
                 视频时长="8 秒",
                 预设角色=AUTO_PRESET, 时代分类=ERA_AUTO, 脸型=FACE_AUTO,
                 布光=LIGHT_AUTO, 服饰元素="", 输出语言="中英双语",
                 视频追加词="", 视频负面词="", 拍摄角度=ANGLE_AUTO, **kwargs):
        # 预览控件名含全角括号，不能作形参，统一从 kwargs 取
        manual = kwargs.get("视频预览（可修改）", kwargs.get("视频预览", "")) or ""
        base = build_prompt(
            keywords=关键词, era=时代分类, preset=预设角色, face=脸型, light=布光,
            elements=服饰元素, output_lang=输出语言, seed=0, angle=拍摄角度,
        )
        v = build_video_prompt(
            base_cn=base["positive_cn"], base_en=base["positive_en"],
            keywords=关键词, template=视频模板, camera=运镜,
            motion=视频动作, duration=视频时长,
            extra_cn=视频追加词, extra_en=视频追加词,
            negative_extra=视频负面词, static_only=False,
        )
        info = {
            "template": v.get("template", ""), "camera": v.get("camera", ""),
            "motion": v.get("motion", ""), "duration": v.get("duration", ""),
            "preset": base.get("preset", ""), "keywords": 关键词,
            "angle": base.get("angle", ""),
        }
        info_s = json.dumps(info, ensure_ascii=False)
        vcn, ven = v["video_cn"], v["video_en"]
        # v5.1：视频预览框若有"别的角色/时代"的陈旧残留文本（换角色或旧工作流），丢弃它，用当前角色生成的视频词。
        manual_stale = False
        if manual and manual.strip():
            _d = _load()
            _p = next((x for x in _d.get("presets", []) if x["name"] == base.get("preset")), None)
            if _p is not None:
                manual_stale = _manual_stale_role(manual, _p, _d)
            if not manual_stale:
                vcn = manual  # 用户基于当前角色的手工编辑保留
        if 输出语言 == "仅中文":
            ven = ""
        elif 输出语言 == "仅英文":
            vcn = ""
        return (vcn, ven, v["video_negative"], info_s)


def build_meta():
    """供前端下拉联动使用的元数据。"""
    d = _load()
    by_era = {ERA_AUTO: [p["name"] for p in d["presets"]]}
    for e in d.get("eras", []):
        name = e["name"]
        if name == ERA_AUTO:
            continue
        by_era[name] = [p["name"] for p in d["presets"] if p.get("era") == name]
    return {
        "auto_preset": AUTO_PRESET,
        "era_auto": ERA_AUTO,
        "face_auto": FACE_AUTO,
        "light_auto": LIGHT_AUTO,
        "eras": _eras(),
        "faces": _face_names(),
        "lights": _light_names(),
        "presets_by_era": by_era,
        "preset_era": {p["name"]: p.get("era", "") for p in d["presets"]},
        "preset_face": {p["name"]: p.get("face", "") for p in d["presets"]},
        "element_auto": ELEMENT_AUTO,
        "elements": _element_names(),
        "element_modes": ELEMENT_MODES,
        "element_categories": {o.get("name", k): [it.get("name", "") for it in o.get("items", [])]
                               for k, o in d.get("elements", {}).items()},
        # v5.4 拍摄角度元数据
        "angle_auto": ANGLE_AUTO,
        "angles": _angle_names(),
        "angle_categories": d.get("angle_categories", []),
        "angle_by_category": {c: [n for n, o in d.get("angle_mods", {}).items()
                                  if o.get("category") == c]
                              for c in d.get("angle_categories", [])},
        # v4.2 视频模块元数据
        "video_auto": VIDEO_AUTO,
        "video_output_none": VIDEO_OUTPUT_NONE,
        "video_templates": _video_template_names(),
        "video_camera": _camera_names(),
        "video_motion": _motion_names(),
        "video_duration": _video_duration_names(),
        # v4.5 多人模块元数据
        "group_max": GROUP_MAX,
        "group_links": _group_link_names(),
        "group_layouts": _group_layout_names(),
        "group_blends": BLEND_MODES,
    }


def _register_routes(routes=None):
    """注册前端实时预览接口 POST /guzhuang/preview 与 GET /guzhuang/meta（非 ComfyUI 环境自动跳过）。"""
    if routes is None:
        try:
            from server import PromptServer  # type: ignore
            routes = PromptServer.instance.routes
        except Exception as exc:  # pragma: no cover
            print("[GuzhuangCostumePrompt] 未注册预览接口（非 ComfyUI 环境可忽略）:", exc)
            return False
    try:
        from aiohttp import web  # type: ignore
    except Exception as exc:  # pragma: no cover
        print("[GuzhuangCostumePrompt] 缺少 aiohttp，跳过预览接口:", exc)
        return False

    async def _guzhuang_preview(request):
        try:
            data = await request.json()
        except Exception:
            data = {}
        if not isinstance(data, dict):
            data = {}
        res = build_prompt(
            keywords=data.get("关键词", data.get("keywords", "")) or "",
            era=data.get("时代分类", data.get("era", ERA_AUTO)) or ERA_AUTO,
            preset=data.get("预设角色", data.get("preset", AUTO_PRESET)) or AUTO_PRESET,
            face=data.get("脸型", data.get("face", FACE_AUTO)) or FACE_AUTO,
            style=data.get("风格", data.get("style", STYLE_WRITE)) or STYLE_WRITE,
            shot=data.get("景别", data.get("shot", "半身特写")) or "半身特写",
            detail=data.get("细节程度", data.get("detail", "详细")) or "详细",
            light=data.get("布光", data.get("light", LIGHT_AUTO)) or LIGHT_AUTO,
            output_lang=data.get("输出语言", data.get("output_lang", "中英双语")) or "中英双语",
            extra_cn=data.get("追加中文", data.get("extra_cn", "")) or "",
            extra_en=data.get("追加英文", data.get("extra_en", "")) or "",
            negative_extra=data.get("追加负面词", data.get("negative_extra", "")) or "",
            manual_cn=data.get("提示词预览（可修改）", data.get("manual_cn", "")) or "",
            elements=data.get("服饰元素", data.get("elements", "")) or "",
            element_classify=data.get("元素分类", data.get("element_classify", ELEMENT_AUTO)) or ELEMENT_AUTO,
            element_mode=data.get("组合模式", data.get("element_mode", ELEMENT_MODE_MIX)) or ELEMENT_MODE_MIX,
            element_random_count=data.get("随机数量", data.get("element_random_count", 3)) or 3,
            seed=data.get("随机种子", data.get("seed", 0)) or 0,
            angle=data.get("拍摄角度", data.get("angle", ANGLE_AUTO)) or ANGLE_AUTO,
            video_output=data.get("视频输出", data.get("video_output", VIDEO_AUTO)) or VIDEO_AUTO,
            video_template=data.get("视频模板", data.get("video_template", VIDEO_AUTO)) or VIDEO_AUTO,
            video_camera=data.get("运镜", data.get("video_camera", CAMERA_AUTO)) or CAMERA_AUTO,
            video_motion=data.get("视频动作", data.get("video_motion", "无")) or "无",
            video_duration=data.get("视频时长", data.get("video_duration", "8 秒")) or "8 秒",
            video_cn=data.get("视频追加词", data.get("video_cn", "")) or "",
            video_en=data.get("视频追加词", data.get("video_en", "")) or "",
            video_negative_extra=data.get("视频负面词", data.get("video_negative_extra", "")) or "",
        )
        return web.json_response(res)

    async def _guzhuang_group_preview(request):
        try:
            data = await request.json()
        except Exception:
            data = {}
        if not isinstance(data, dict):
            data = {}
        count = int(data.get("画面人数", data.get("count", 2)) or 2)
        characters = []
        for i in range(1, GROUP_MAX + 1):
            characters.append({
                "preset": data.get("人物%d·预设" % i, data.get("preset%d" % i, AUTO_PRESET)) or AUTO_PRESET,
                "keywords": data.get("人物%d·关键词" % i, data.get("kw%d" % i, "")) or "",
                "elements": data.get("人物%d·服饰" % i, data.get("elem%d" % i, "")) or "",
            })
        res = build_group_prompt(
            count=count, keywords=data.get("场景关键词", data.get("keywords", "")) or "",
            style=data.get("风格", data.get("style", STYLE_WRITE)) or STYLE_WRITE,
            shot=data.get("景别", data.get("shot", "全身")) or "全身",
            detail=data.get("细节程度", data.get("detail", "详细")) or "详细",
            light=data.get("布光", data.get("light", LIGHT_AUTO)) or LIGHT_AUTO,
            output_lang=data.get("输出语言", data.get("output_lang", "中英双语")) or "中英双语",
            layout=data.get("构图", data.get("layout", GROUP_LAYOUT_AUTO)) or GROUP_LAYOUT_AUTO,
            link=data.get("衔接动作", data.get("link", GROUP_LINK_AUTO)) or GROUP_LINK_AUTO,
            link_seed=int(data.get("衔接种子", data.get("link_seed", 0)) or 0),
            characters=characters,
            extra_cn=data.get("追加中文", data.get("extra_cn", "")) or "",
            extra_en=data.get("追加英文", data.get("extra_en", "")) or "",
            negative_extra=data.get("追加负面词", data.get("negative_extra", "")) or "",
            manual_cn=data.get("多人场景预览（可修改）", data.get("manual_cn", "")) or "",
            blend=data.get("背景融合", data.get("blend", BLEND_AUTO)) or BLEND_AUTO,
            angle=data.get("拍摄角度", data.get("angle", ANGLE_AUTO)) or ANGLE_AUTO,
        )
        return web.json_response(res)

    async def _guzhuang_meta(request):
        return web.json_response(build_meta())

    routes.post("/guzhuang/preview")(_guzhuang_preview)
    routes.post("/guzhuang/group-preview")(_guzhuang_group_preview)
    routes.get("/guzhuang/meta")(_guzhuang_meta)
    return True


_registered = _register_routes()
