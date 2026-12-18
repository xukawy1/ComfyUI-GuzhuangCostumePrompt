# -*- coding: utf-8 -*-
"""v4.6 新增：各朝代肚兜/亵衣考据系列（依据抖音「宛橙寻迹·亵衣藏风雅」演变链条）"""
import json, io, os, hashlib

BASE = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(BASE, "style_data.json")

# 14 款：先秦帕腹 → 汉抱腹/心衣 → 魏晋两裆/裲裆 → 唐诃子 → 宋抹胸 → 明主腰 → 清肚兜
NEW_ITEMS = [
    {
        "name": "先秦素麻帕腹",
        "cn": "先秦时期最古老的贴身亵衣，一方素色麻葛布横向围裹于腰腹，以细麻绳系结在身前，布料保留天然葛麻的米灰本色与质朴肌理，边缘手工锁边并留细微毛边；衣片薄而贴身，随呼吸起伏在腹前形成自然褶皱，朴素无华，开后世兜肚之先河。搭配同色系素麻交领短襦与及踝布裙，裙腰以宽布条系扎；发式为原始双环髻，仅以打磨木簪与骨簪固定，无金玉头饰；颈间佩一枚素面玉玦，耳垂素圆玉珰；足着草编麻履。场景为上古村落的晨光庭院，黄土矮墙与远山，柔和自然侧光洒落，写实质感，历史考据风，全身构图，细节丰富，高清。",
        "en": "The most ancient undergarment of the pre-Qin era: a single piece of plain hemp cloth wrapped horizontally around the lower torso and tied at the front with thin hemp cords. The fabric keeps the natural grey-beige colour and rustic texture of undyed kudzu hemp, with hand-stitched edges and slight raw fraying; thin and close-fitting, it falls into natural folds over the abdomen with each breath — unadorned, yet the forerunner of all later dudou. Worn with a matching plain hemp cross-collar short jacket and an ankle-length cloth skirt fastened by a wide cloth sash; hair in a primitive double-loop bun held only by polished wooden and bone pins, no gold or jade ornaments; a plain jade pendant at the neck and simple round jade earplugs; straw-woven sandals. Set in a morning courtyard of an ancient village with earthen walls and distant hills, soft natural side light, realistic texture, historically researched style, full-body composition, rich detail, high definition."
    },
    {
        "name": "汉绛纱抱腹",
        "cn": "汉代抱腹，《释名·释衣服》记载：抱腹，上下有带，抱裹其腹，上无裆者也。以绛红色轻纱为兜面，上缘与下缘各缝一条细绢带，上带绕颈、下带束腰，将腹部紧紧抱裹，后背完全镂空露出，是汉代女子贴身衣的典型形制；纱面以朱砂染就，色浓而不艳，隐约透出肌肤。搭配汉代曲裾深衣，衣缘镶织锦边；发式为高髻，簪玉质发钗与步摇，步摇随行动轻颤；耳戴珠玑耳珰，颈佩琉璃珠串。场景为汉代宫苑廊下，朱漆立柱与纱帘，午后暖光斜照，考据严谨，半身构图，织纹清晰，高清写实。",
        "en": "Han-dynasty baofu (belly wrap). The Shiming · Shiyifu records: the baofu has straps above and below, wraps the abdomen, and has no crotch. A crimson gauze front panel with a fine silk band sewn to both the upper and lower edges — the upper band ties around the neck, the lower around the waist, binding the abdomen tightly while the entire back is left open, the canonical form of Han women's underwear. The gauze is dyed with cinnabar, rich yet not gaudy, faintly revealing the skin. Worn with a Han-style curved-hem shenyi robe with brocade-trimmed borders; hair in a high bun pinned with a jade hairpin and a swaying buyao hairpin that trembles with movement; beaded ear ornaments and a string of glass beads at the neck. Set under the corridor of a Han palace garden, red-lacquer pillars and gauze curtains, warm afternoon slanting light, rigorous historical detail, half-body composition, clear weave, high-definition realism."
    },
    {
        "name": "汉素锦心衣",
        "cn": "汉代心衣，《释名》记载：抱腹而施钩肩，钩肩之间施一裆，以掩心也。即在抱腹基础上于双肩加钩带，两带之间连一片护心兜，用以遮护心胸，是抱腹的进阶形制。兜面为米白色素锦，织有暗纹云气纹，钩肩带以细丝编成，绕过双肩在颈后相接；护心片呈倒三角，边缘缀细珠。搭配汉代直裾袍与素色纨扇；发式为堕马髻，斜簪一支玉凤钗，鬓边垂一缕碎发；耳戴明珠耳坠，腕间绕玉镯。场景为汉代闺阁，木榻与博山炉青烟袅袅，晨光透窗棂，温婉含蓄，考据风，半身特写，织锦纹理细腻，高清。",
        "en": "Han-dynasty xinyi (heart-covering undergarment). The Shiming records: a baofu with hook-straps added at the shoulders, and a panel between the hooks to cover the heart — an advanced form of the belly wrap. The front is cream-white brocade woven with subtle cloud-motif patterns; the shoulder hooks are braided from fine silk and meet behind the neck; the heart-covering panel is inverted triangular, edged with tiny beads. Worn with a Han straight-hem robe and a plain white silk fan; hair in the falling-horse bun skewered with a single jade phoenix pin, a wisp of hair at the temple; bright pearl earrings and a jade bangle. Set in a Han boudoir with a wooden couch and curling incense from a boshan censer, morning light through the lattice window, gentle and reserved, researched style, half-body close-up, fine brocade texture, high definition."
    },
    {
        "name": "魏晋彩缯两裆",
        "cn": "魏晋南北朝两裆（亦称裲裆），形制为前后两片衣片，肩部以带相连，侧边能够开合，以扣带系结，护住胸背而不连缀成整体，穿着轻便，是当时男女皆用的贴身护身衣。衣片为天青色与藕荷色拼缯，前片绣连续的忍冬纹，后片素面，肩带以织锦条为之；下缘垂细穗。搭配魏晋广袖衫与齐腰襦裙，外罩素纱帔；发式为魏髻，簪金质莲花钗与步摇，发间插鲜花；耳戴翠玉坠，颈佩细金链。场景为魏晋竹林，风动竹影，斑驳日光，清雅名士风，考据严谨，全身构图，衣纹流畅，高清写实。",
        "en": "Wei-Jin and Northern/Southern Dynasties liangdang (also called liangdang vest): a garment of two separate panels, front and back, joined at the shoulders with straps and openable at the sides, fastened with toggles — protecting chest and back without being sewn into one piece, light and easy to wear, used by both men and women as close-fitting body armour-clothing. The panels are patchworked sky-blue and lotus-pink silk; the front embroidered with continuous honeysuckle motifs, the back plain, shoulder straps of woven brocade, fine tassels along the hem. Worn with a Wei-Jin wide-sleeve shirt and a waist-length ru skirt, draped in a plain gauze shawl; hair in a Wei-style bun with a gold lotus pin and swaying hairpin, fresh flowers tucked in; jade earrings and a fine gold chain. Set in a Wei-Jin bamboo grove with shifting bamboo shadows and dappled sunlight, elegant literati style, rigorous research, full-body composition, flowing drapery, high-definition realism."
    },
    {
        "name": "南北朝绣纹裲裆",
        "cn": "南北朝裲裆，承两裆之制而更趋精致，前胸后背各一片，肩部以宽阔织锦带相连，腰侧以丝绦系结开合，衣片较两裆更长，下摆及腰。兜面为深青缎地，以彩线绣满团窠联珠纹，团窠内置对鸟与卷草，绣工细密华美，边缘压一道金色绦边。搭配北朝圆领窄袖袍与红色造影裙，腰系镂金腰带；发式为双鬟望仙髻，满插金钿与珠宝花钗，垂长流苏；耳坠金环宝石，颈绕多层璎珞。场景为北朝石窟寺前，暖金夕照与石刻佛影，华贵静穆，考据风，半身至全身，绣纹纤毫毕现，高清。",
        "en": "Northern and Southern Dynasties liangdang, a more refined development of the two-panel garment: one panel for the chest and one for the back, joined at the shoulders by broad brocade bands and fastened at the waist with silk cords that can be opened; the panels are longer than earlier examples, the hem reaching the waist. The front is deep teal satin densely embroidered in coloured threads with pearl-roundel medallions containing paired birds and scrolling vines, exquisite fine workmanship, edged with a gold braid. Worn with a Northern Dynasties round-collar narrow-sleeve robe and a red pleated skirt, a pierced-gold belt at the waist; hair in a double-loop immortality-gazing bun filled with gold floral pins and jewel hairpins and long tassels; gold hoop earrings set with gems and layered pearl necklaces. Set before a Northern Dynasties grotto temple in warm golden sunset with carved Buddhist shadows, opulent and serene, researched style, half-to-full body, embroidery visible in minute detail, high definition."
    },
    {
        "name": "唐织金诃子",
        "cn": "唐代诃子，无肩带的抹胸式贴身衣，以一整幅长方形布帛从胸下束至腋下，系带在背后结成交叉，前胸平整贴合，故又称诃子裙的内衬。兜面为宝蓝缎地，织金团花与缠枝葡萄纹排布规整，金线细密华贵，上缘与下缘缀金色联珠边。搭配盛唐齐胸襦裙，裙为石榴红，外披大袖纱罗衫，帔帛绕臂；发式为高耸双环望仙髻，满插金凤凰钗与牡丹花钿，额贴花钿、斜红；耳戴珠串长坠，颈佩金珠链。场景为唐代宫廷夜宴，宫灯与烟雾，暖调光影，雍容华贵，考据严谨，半身特写，织金光泽璀璨，高清写实。",
        "en": "Tang-dynasty hezi, a strapless bustier-style undergarment: a single rectangular length of cloth bound from below the bust to the armpits, its ties crossed and knotted at the back, the front smooth and close-fitting — also the lining of the hezi skirt. The front is royal-blue satin woven with neat rows of gold roundels and scrolling grapevines in fine luxurious gold thread, the upper and lower edges trimmed with gold pearl-roundel borders. Worn with a High Tang chest-high ru skirt in pomegranate red, draped in a wide-sleeve gauze jacket with a silk shawl around the arms; hair in a tall double-loop immortality bun filled with gold phoenix pins and peony floral ornaments, forehead with floral marks and reddish cheek streaks; long beaded earrings and a gold bead necklace. Set at a Tang court night banquet with palace lanterns and incense haze, warm-toned lighting, stately and opulent, rigorous research, half-body close-up, resplendent metallic sheen, high-definition realism."
    },
    {
        "name": "唐藕荷诃子",
        "cn": "唐代诃子又一式，柔美清雅，用一整幅藕荷色薄绢自胸下束起，背后系带垂成长结，前胸以金线绣折枝牡丹与流云，绣色淡雅，绢面轻薄微透，随呼吸轻起伏。搭配中唐淡青色齐胸襦裙与白纱大袖衫，肩绕淡粉帔帛；发式为抛家髻，簪一支金质牡丹花钗并垂步摇，鬓边贴金色花钿；耳戴珍珠坠，腕绕金钏。场景为唐代庭院牡丹花丛，午后柔光与蜂蝶，色调温润，仕女画意境，考据风，半身构图，绣纹雅致，高清。",
        "en": "A second Tang hezi style, soft and elegant: a single length of lotus-pink sheer silk bound from below the bust, the back ties falling in long knots, the front embroidered in gold thread with Sprigs of peony and flowing clouds in delicate colours, the thin translucent silk rising and falling faintly with the breath. Worn with a mid-Tang pale-cyan chest-high ru skirt and a white gauze wide-sleeve jacket, a pale-pink shawl around the shoulders; hair in the paojia bun with a gold peony floral pin and swaying ornament, gold floral marks at the temple; pearl drop earrings and gold bracelets. Set amid peonies in a Tang courtyard in soft afternoon light with bees and butterflies, warm harmonious tones, the mood of a classical ladies' painting, researched style, half-body composition, elegant embroidery, high definition."
    },
    {
        "name": "宋素罗抹胸",
        "cn": "宋代抹胸，以一整幅素色罗帛束于胸腹之间，上缘平直齐腋，下缘覆至腰际，两侧以细带系结，取代唐诃子而更显内敛素雅，是宋代女子的基本贴身衣。兜面为月白色素罗，轻薄挺括，仅在胸口以同色线绣极淡的缠枝纹，近乎无饰；下缘缀一道细窄素边。搭配宋代淡青色直领对襟褙子与白色褶裙，褙子窄袖修长；发式为宋代朝天髻，簪一支白玉簪，不尚繁饰；耳戴素银耳环，颈佩细银链。场景为宋代书斋窗下，竹影与茶烟，清冷自然光，极简雅致，考据严谨，半身构图，罗纹细腻，高清写实。",
        "en": "Song-dynasty moxiong (breast wrap): a single length of plain silk gauze bound across the chest and abdomen, the upper edge straight to the armpits, the lower reaching the waist, tied at both sides with thin bands — replacing the Tang hezi with a more reserved and understated look, the basic undergarment of Song women. The front is moon-white plain gauze, light yet crisp, embroidered only with the faintest same-colour scrolling vines at the centre, almost unadorned, the hem finished with a narrow plain border. Worn with a Song pale-cyan straight-collar open-front beizi and a white pleated skirt, the beizi with long narrow sleeves; hair in the Song sky-facing bun pinned with a single white jade hairpin, eschewing elaborate ornament; plain silver earrings and a fine silver chain. Set by a study window in the Song style with bamboo shadows and tea vapour, cool natural light, minimal and refined, rigorous research, half-body composition, fine gauze texture, high-definition realism."
    },
    {
        "name": "宋藕荷绣花抹胸",
        "cn": "宋代抹胸又一式，于素雅中见精巧，藕荷色素罗为面，胸口以彩线绣折枝梅花与双蝶，针脚细密，花色清淡，下缘压一道浅金绦边，两侧系带缀小珍珠。搭配宋代浅碧色对襟旋袄与细褶千褶裙，外罩素纱直领褙子；发式为宋代盘福髻，簪玉簪与一支绢花，鬓边抹淡妆；耳戴珍珠耳坠，腕间系素色丝绦。场景为宋代庭院梅树下，落梅与薄雪，柔和冬日侧光，清丽含蓄，考据风，半身特写，刺绣纤巧，高清。",
        "en": "A second Song moxiong, exquisite within its restraint: lotus-pink plain gauze as the face, the centre embroidered in coloured threads with a sprig of plum blossom and two butterflies in fine close stitches and delicate hues, the hem pressed with a pale-gold braid, small pearls on the side ties. Worn with a Song pale-green open-front padded jacket and a finely pleated thousand-pleat skirt, draped in a plain-gauze straight-collar beizi; hair in the panfu bun with a jade pin and a single silk flower, light makeup at the temple; pearl drop earrings and a plain silk cord at the wrist. Set beneath a plum tree in a Song courtyard with falling blossoms and light snow, soft winter side light, delicate and reserved, researched style, half-body close-up, dainty embroidery, high definition."
    },
    {
        "name": "明织金主腰",
        "cn": "明代主腰，形制为贴身束腰之衣，前片呈方形遮护胸腹，两侧与肩部皆缀襻带，可收紧束身，兼具抹胸与束腰之用，比前代更注重收束身形。兜面为石青色织金缎，满织缠枝莲与八宝纹，金线细密，前襟缀一排金扣襻，下缘镶深色锦边；腰侧襻带以丝绦编成。搭配明代立领对襟袄与马面裙，裙为绛色，外披云肩；发式为明代高髻，戴金累丝凤冠与珠串，鬓边簪花；耳戴金坠，颈佩金璎珞。场景为明代闺阁，雕花拔步床与宫灯，暖黄光晕，端庄华美，考据严谨，半身构图，织金纹理清晰，高清写实。",
        "en": "Ming-dynasty zhuyao (body-binding bodice), a close-fitting waist-binding garment: a square front panel covering chest and abdomen, with loops and ties at both sides and the shoulders that can be drawn tight, serving as both bustier and corset, more focused on shaping the silhouette than earlier forms. The front is blue-grey gold-brocaded satin woven all over with scrolling lotus and eight-treasure motifs in fine gold thread, a row of gold toggles down the front, the hem bordered in dark brocade; the side ties braided from silk cords. Worn with a Ming stand-collar open-front jacket and a red horse-face skirt, draped in a yunjian cloud collar; hair in a Ming high bun with a gold filigree phoenix crown and pearl strands, flowers at the temple; gold drop earrings and a gold necklace. Set in a Ming boudoir with a carved canopy bed and palace lanterns, warm yellow glow, dignified and opulent, rigorous research, half-body composition, clear brocade texture, high-definition realism."
    },
    {
        "name": "明莲纹主腰",
        "cn": "明代主腰又一式，清雅居家，兜面为米白色素缎，胸口以彩线绣一大朵并蒂莲与鹭鸶，寓意吉祥，绣色柔和，前襟襻带以素色丝编结，下摆缀细密珍珠滚边，收腰合体。搭配明代交领短袄与月白素裙，外罩浅蓝比甲；发式为明代三绺头，簪一根玉簪与几朵素绢花，妆容淡雅；耳戴玉坠，腕绕玉镯。场景为明代民居庭院，芭蕉与粉墙，晨光柔和，温婉恬静，考据风，半身特写，刺绣柔和，高清。",
        "en": "A second Ming zhuyao, refined for domestic wear: the front of cream-white plain satin embroidered in coloured threads with a large twin-stem lotus and an egret, an auspicious motif in soft hues, the front ties braided from plain silk, the hem edged with fine pearls, fitted and cinched at the waist. Worn with a Ming cross-collar short jacket and a moon-white plain skirt, layered under a pale-blue sleeveless bijia vest; hair styled in the three-lock Ming coiffure with a jade pin and a few plain silk flowers, light elegant makeup; jade drop earrings and a jade bangle. Set in a Ming courtyard with banana plants and whitewashed walls in soft morning light, gentle and tranquil, researched style, half-body close-up, soft embroidery, high definition."
    },
    {
        "name": "清如意云肩肚兜",
        "cn": "清代肚兜，挂颈系腰的经典形制，兜面呈菱形或如意云头形，上角以红绳挂于颈间，两侧系带束于腰后，下角呈圆弧垂至小腹，护住胸腹。兜面为正红色缎地，胸心以金线与彩线绣如意云纹与蝙蝠衔桃，寓意福寿，边缘镶黑色锦边并缀一排小金铃，中央缀一枚长命锁。搭配清代大襟袄与马面裙，或作外穿配坎肩；发式为清代旗头或低髻，戴钿子与珠花，垂长流苏；耳戴金环，腕戴玉镯与金镯。场景为清代闺房，红木家具与宫灯，暖调光影，喜庆华贵，考据严谨，半身特写，绣纹金线璀璨，高清写实。",
        "en": "Qing-dynasty dudou, the classic form hung from the neck and tied at the waist: a diamond or ruyi-cloud-shaped front panel, the top point hung from the neck on a red cord, side ties fastened behind the waist, the rounded bottom point falling to the lower abdomen to cover chest and belly. The front is true-red satin embroidered at the centre in gold and coloured threads with ruyi cloud motifs and bats holding peaches, symbolising blessings and longevity, the edges bordered in black brocade strung with tiny gold bells and centred with a longevity lock. Worn with a Qing front-opening jacket and horse-face skirt, or layered outside with a sleeveless vest; hair in a Qing flag headdress or low bun with a dianzi headdress and pearl flowers and long tassels; gold hoop earrings, jade and gold bracelets. Set in a Qing boudoir with rosewood furniture and palace lanterns in warm lighting, festive and opulent, rigorous research, half-body close-up, resplendent gold embroidery, high-definition realism."
    },
    {
        "name": "清五毒纹肚兜",
        "cn": "清代端午应节肚兜，形制为上尖下方的兜肚，红绳挂颈、丝带束腰，专为驱邪避毒而制。兜面为鹅黄色绸地，中央以彩线绣五毒纹，蝎子、蛇、蜈蚣、壁虎、蟾蜍环绕一朵艾草，针法质朴生动，四角缀小流苏，下缘压一道蓝布边。搭配清代夏季浅色单袄与竹布裙，赤足或着绣花鞋；发式为双丫髻，簪艾草与五色丝线，童年稚趣；耳戴小银环，腕系五彩绳。场景为端午庭院，艾草菖蒲与阳光，民俗气息，色调明快，考据风，半身构图，绣纹生动，高清。",
        "en": "A Qing Dragon-Boat-Festival dudou made for the season: a pouch-shaped panel pointed at the top and square at the bottom, hung from the neck on a red cord and bound at the waist with silk bands, created to ward off evil and poison. The front is goose-yellow silk embroidered in coloured threads with the Five Poisons — scorpion, snake, centipede, gecko and toad — encircling a sprig of mugwort, the stitching rustic and lively, small tassels at the four corners and a blue cloth border at the hem. Worn with a light-coloured summer Qing jacket and bamboo cloth skirt, barefoot or in embroidered shoes; hair in twin child buns pinned with mugwort and five-colour threads, childlike charm; small silver hoops and a five-colour cord at the wrist. Set in a Dragon Boat Festival courtyard with mugwort and calamus in sunlight, folk custom atmosphere, bright tones, researched style, half-body composition, lively embroidery, high definition."
    },
    {
        "name": "清莲生贵子肚兜",
        "cn": "清代婚俗肚兜，为新妇祈子之物，兜面呈饱满的倒梯形，红绳挂颈、两侧丝带束腰，下摆圆润垂腹。兜面为大红缎地，以金线与彩线绣莲生贵子图，胖娃娃怀抱莲花坐于莲叶之上，间饰蝙蝠与缠枝莲，寓意连生贵子、多子多福，绣工繁复喜庆；边缘镶金绦并缀一圈珍珠。搭配清代新娘大襟红袄与绣花马面裙，外罩红盖头与云肩；发式为旗头大拉翅，满插珠花与金凤，垂红色流苏；耳戴金环坠，颈佩金璎珞。场景为清代婚房，红烛高挂与喜字，暖红光影，喜庆吉祥，考据严谨，半身特写，金线璀璨绣工精细，高清写实。",
        "en": "A Qing wedding dudou, an undergarment for a bride praying for a son: a full inverted-trapezoid panel hung from the neck on a red cord and bound at the waist with side silk bands, the rounded hem falling over the belly. The front is bright-red satin embroidered in gold and coloured threads with the lotus-and-child motif — a chubby child holding a lotus and seated on a lotus leaf, surrounded by bats and scrolling lotus, symbolising the blessing of many sons, the workmanship elaborate and festive; the edges bordered in gold braid and ringed with pearls. Worn with a bride's red Qing front-opening jacket and embroidered horse-face skirt, draped in a red veil and cloud collar; hair in a large flag-wing headdress filled with pearl flowers and gold phoenixes with red tassels; gold hoop earrings and a gold necklace. Set in a Qing bridal chamber with red candles and double-happiness characters, warm red lighting, joyous and auspicious, rigorous research, half-body close-up, resplendent gold thread and fine embroidery, high-definition realism."
    },
]

ADD_ALIASES = ["帕腹", "抱腹", "心衣", "两裆", "裲裆", "主腰", "兜肚", "亵衣"]

# 更新分类描述
NEW_CN = "以历代贴身亵衣——帕腹、抱腹、心衣、两裆、诃子、抹胸、主腰、肚兜为主体的考据系列，按先秦至清代演变脉络呈现各朝形制、面料纹样、系带结构与典型搭配，兼顾历史考据与古典韵味。"
NEW_EN = "A research-based series of historical undergarments — pafu, baofu, xinyi, liangdang, hezi, moxiong, zhuyao and dudou — tracing the evolution from the pre-Qin era to the Qing dynasty, presenting each period's cut, fabric, motifs, fastening structure and typical styling, balancing historical accuracy with classical charm."

def main():
    with io.open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    cat = data["elements"]["古风肚兜抹胸"]
    existing = {it["name"] for it in cat["items"]}
    added = 0
    for it in NEW_ITEMS:
        if it["name"] not in existing:
            cat["items"].append(it)
            existing.add(it["name"])
            added += 1
    for a in ADD_ALIASES:
        if a not in cat["aliases"]:
            cat["aliases"].append(a)
    cat["cn"] = NEW_CN
    cat["en"] = NEW_EN
    data["version"] = "4.6"
    with io.open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("added items:", added, "| total:", len(cat["items"]), "| version:", data["version"])
    print("md5:", hashlib.md5(io.open(JSON_PATH,"rb").read()).hexdigest())

if __name__ == "__main__":
    main()
