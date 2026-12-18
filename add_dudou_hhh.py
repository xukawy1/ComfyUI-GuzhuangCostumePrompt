# -*- coding: utf-8 -*-
"""
v4.7d：抖音「嘿嘿嘿」（粉丝2.5万，肚兜合集·新中式国风古韵系列）视觉标签提炼。
来源：主页 755 件作品，逐条读取置顶与最新代表作品（第213/215/236-241集等）配图。
共性：AI 生成新中式肚兜，重点在肚兜形制/面料纹样/配色 + 发髻头饰 + 场景光影。
新增 14 款到「古风肚兜抹胸」分类，与朝代考据款互补。款名/关键词零冲突。
"""
import json, io, os

BASE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(BASE, "style_data.json")
d = json.load(io.open(P, encoding="utf-8"))

NEW = [
    {
        "name": "敦煌飞天金凤肚兜",
        "cn": "新中式敦煌飞天风肚兜，兜面呈倒梯形贴身剪裁，红细绳挂颈、两侧系带束于腰后，下摆收尖缀小流苏。兜面为孔雀蓝绿缎地，以金线绣展翅凤凰与卷草祥云纹，中央一团火焰宝珠纹，边缘镶赭红滚边与金绦，华贵绚丽。发式为双环髻（哪吒头），余发垂肩，插金步摇与红色流苏簪，耳坠细长金坠。颈戴红绳宝珠项链，腕系金镯。背景为敦煌莫高窟壁画，飞天伎乐与藻井纹样斑驳，暖金侧光自画壁透出，仙气飘飘，美到发光，半身特写，金线璀璨，高清写实。",
        "en": "A new-Chinese-style Dunhuang flying-apsara dudou, a close-fitting inverted-trapezoid panel hung from the neck on thin red cords and tied at the back, the pointed hem finished with small tassels. The front is peacock teal satin embroidered in gold thread with a spread-wing phoenix and scrolling auspicious clouds, a flaming jewel motif at the centre, the edges bound in ochre-red piping and gold braid, opulent and resplendent. Hair in twin loop buns (Nezha style) with loose strands over the shoulders, a gold hairpin with red tassels, long slender gold earrings. A red-cord gem necklace and gold bangles. Set against a Mogao Grottoes mural of flying apsaras and caisson ceiling patterns, warm golden side-light glowing through the painted wall, ethereal, luminous beauty, half-body close-up, dazzling gold thread, high-definition realism.",
    },
    {
        "name": "红兜兜正红织锦款",
        "cn": "新中式正红织锦肚兜，兜面为饱满的菱弧形，红绳挂颈、双肩细带，两侧系带绕至腰后打结，下摆圆润。整块兜面为大红织锦缎，满织缠枝莲与暗纹团花，金线勾边，正中一枚盘长结配流苏，喜庆浓烈；边缘镶金绦并缀细密珍珠。搭配红色披帛与同色系纱裙，肩上缠绕织金披巾。发式为高盘发髻，满插红珊瑚珠花与金凤簪，垂红色流苏步摇，耳戴金环红宝坠，颈佩金璎珞。场景为中式婚庆或年节布置，红灯笼与红绸，暖红光影，红色系主打，美到发光，半身特写，织锦光泽，高清写实。",
        "en": "A new-Chinese-style bright-red brocade dudou, a full lozenge-arc panel hung from the neck on red cords with thin shoulder straps, side bands tied behind the waist, the hem rounded. The whole front is vivid red brocade satin woven all over with scrolling lotus and tonal roundel motifs outlined in gold thread, an endless-knot with tassels at the centre, joyous and rich; the edges trimmed with gold braid and fine pearls. Worn with a red silk shawl and matching gauze skirt, a gold-woven stole draped over the shoulders. Hair in a high coiled bun filled with red coral flowers and gold phoenix pins, red tasselled hairpins, gold hoop earrings set with red gems, a gold filigree necklace. Set in a Chinese wedding or festive scene with red lanterns and red silk, warm red lighting, a red-dominant palette, luminous beauty, half-body close-up, brocade sheen, high-definition realism.",
    },
    {
        "name": "抓拍视角木窗红肚兜",
        "cn": "新中式抓拍视角肚兜写真，兜面为倒梯形，黑蓝织带挂颈并在胸前收拢成蝴蝶结系带，两侧细带绕腰，下摆微尖。兜面为砖红与藕荷粉织锦，满布细密缠枝暗纹，织带滚深蓝黑边，撞色醒目，胸前蝴蝶结垂短流苏。搭配红色织锦披肩与浅色高腰纱裙。发式为齐刘海低盘发，斜插玉簪与珠花，耳坠细长流苏耳环，颈戴细链小坠。场景为中式木格花窗前，窗外绿植虚化，自然光自窗棂斜射，抓拍瞬间、回眸的自然感，浅景深虚化，暖调柔光，半身特写，高清写实。",
        "en": "A new-Chinese-style candid-angle dudou portrait, an inverted-trapezoid panel hung on navy-blue woven cords gathered at the chest into a bow knot, thin side bands around the waist, the hem slightly pointed. The front is brick-red and lotus-pink brocade densely woven with fine scrolling motifs, the straps piped in deep navy-black, a striking colour contrast, short tassels on the chest bow. Worn with a red brocade shawl and a light high-waisted gauze skirt. Hair in a low coiled bun with straight bangs, a jade pin and pearl flowers placed aslant, long tassel earrings, a fine chain necklace. Set before a Chinese wooden lattice window with blurred greenery outside, natural light slanting through the lattice, a candid captured moment, natural turning-gaze feel, shallow depth of field, warm soft light, half-body close-up, high-definition realism.",
    },
    {
        "name": "胭脂杏蕊透绫罗肚兜",
        "cn": "新中式透绫罗肚兜，兜面为轻薄微透的菱格形，细缎带挂颈、两侧束带，下摆轻盈飘垂。兜面为胭脂粉与杏蕊色双层绫罗，内层薄纱微透肌理，外层绣杏花与蕊蕊细蕊纹，缎带缚于肩颈与腰侧，飘带垂落，轻盈妩媚；边缘缀细珍珠与金线滚边。搭配同色系薄纱披帛与高腰襦裙。发式为慵懒低鬟，斜簪杏花与珍珠钗，耳坠水滴珍珠，颈戴细金链。场景为春日花树下，杏花纷落，柔焦逆光，玉骨冰肌、缎带缚的诗意氛围，浅景深，柔粉暖调，半身特写，薄纱通透质感，高清写实。",
        "en": "A new-Chinese-style sheer-gauze dudou, a light semi-transparent diamond panel hung on thin satin cords with side bands, the airy hem falling freely. The front is double-layer gauze in rouge pink and apricot-blossom tones, the inner sheer veil faintly revealing the skin, the outer layer embroidered with apricot flowers and delicate stamens, satin ribbons bound at the shoulders and waist with trailing streamers, light and alluring; the edges strung with fine pearls and gold-thread piping. Worn with a matching sheer silk shawl and a high-waisted ru skirt. Hair in a languid low chignon with an apricot-flower pin and pearl hairpin, teardrop pearl earrings, a fine gold chain. Set under a spring blossom tree with falling apricot petals, soft backlight, a poetic mood of jade-like skin bound by satin ribbons, shallow depth of field, soft pink warm tones, half-body close-up, translucent gauze texture, high-definition realism.",
    },
    {
        "name": "喜上眉梢红梅肚兜",
        "cn": "新中式喜上眉梢主题肚兜，兜面为圆润的桃形，红绳挂颈、两侧系带，下摆圆垂。兜面为米白缎地，以彩线绣喜鹊登梅枝图，两只喜鹊栖于红梅怒放的枝头，寓意喜上眉梢，边缘镶红色滚边与金线绦，缀小珍珠。搭配红色绣花披肩与月白纱裙。发式为双垂髻，簪红梅与金喜字簪，耳坠红宝流苏，颈戴红绳玉坠。场景为冬日梅园或窗前红梅，雪花点缀，暖红光晕，古典美、喜气洋洋，半身特写，绣工精细，高清写实。",
        "en": "A new-Chinese-style 'joy upon the brow' themed dudou, a rounded peach-shaped panel hung from the neck on red cords with side bands, the hem falling roundly. The front is cream satin embroidered in coloured threads with magpies on a plum branch — two magpies perched on a blossoming red plum bough, symbolising joy on the brow, the edges bound in red piping and gold braid with small pearls. Worn with a red embroidered shawl and a moon-white gauze skirt. Hair in twin hanging buns with red-plum and gold 'double-happiness' pins, red-gem tassel earrings, a red-cord jade pendant. Set in a winter plum garden or before a window with red plum blossoms, snowflakes, a warm red glow, classical beauty, festive joy, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "云水尘清月白肚兜",
        "cn": "新中式云水意境肚兜，兜面为修长的倒梯形，素白细带挂颈、两侧束带，下摆缀银色流苏。兜面为月白与淡青渐变软缎，以银线绣山水云雾与孤舟远影纹，取云水尘清、山河影满之意，画面空灵留白，边缘镶淡青绲边。搭配月白薄纱披帛与淡青齐腰裙。发式为素雅低髻，斜插白玉簪与银步摇，耳坠细银坠，颈戴白玉佩。场景为云雾缭绕的山巅或水墨远山，冷月光晕与薄雾，清冷空灵、桂冷吹香雪的诗意，淡青冷调，半身特写，高清写实。",
        "en": "A new-Chinese-style cloud-and-water mood dudou, an elongated inverted-trapezoid panel hung on plain white cords with side bands, the hem finished with silver tassels. The front is soft satin graduating from moon-white to pale cyan, embroidered in silver thread with misty mountains, clouds and a lone boat on distant waters, evoking clear clouds and water with full reflections of rivers and mountains, an airy composed composition with negative space, the edges bound in pale-cyan piping. Worn with a moon-white sheer shawl and a pale-cyan waist skirt. Hair in an elegant low bun with a white-jade pin and silver hairpin, slim silver earrings, a white-jade pendant. Set on a mist-shrouded mountain peak or ink-wash distant hills, cool moonlight halo and thin fog, a cold ethereal poetic mood, pale-cyan cool tones, half-body close-up, high-definition realism.",
    },
    {
        "name": "四季轮转主题肚兜组",
        "cn": "新中式四季轮转主题肚兜，兜面为经典倒梯形，织带挂颈、两侧系带，下摆圆润。以四款一组呈现：春款嫩绿绣桃花燕语、夏款藕粉绣荷塘蛙鸣、秋款金黄绣菊雁南飞、冬款月白绣梅雪，各自边缘镶对应色滚边与金线，绣工因季而异。搭配各季薄纱披帛与同色纱裙。发式随季变换，春簪花、夏戴莲、秋插菊、冬簪梅，耳坠流苏，颈戴细金链。场景为花木轮转的四季庭院，柔光因季冷暖变化，春夏秋冬各成一景，古典美，半身特写，高清写实。",
        "en": "A new-Chinese-style four-seasons themed dudou set, classic inverted-trapezoid panels hung on woven cords with side bands, rounded hems. Presented as a set of four: spring in tender green embroidered with peach blossoms and swallows, summer in lotus pink with lotus ponds and frogs, autumn in golden yellow with chrysanthemums and southbound geese, winter in moon-white with plum and snow, each edged in matching piping and gold thread, embroidery varied by season. Worn with seasonal sheer shawls and matching gauze skirts. Hairstyles shift with the seasons — flower pins in spring, lotus in summer, chrysanthemum in autumn, plum in winter — with tassel earrings and fine gold chains. Set in a courtyard cycling through the four seasons, soft light shifting warm and cool, each season its own scene, classical beauty, half-body close-up, high-definition realism.",
    },
    {
        "name": "宝蓝织金凤凰肚兜",
        "cn": "新中式宝蓝织金肚兜，兜面为饱满的倒梯形，深蓝织带挂颈、两侧束带，下摆收尖缀金流苏。兜面为宝蓝缎地，通体以金线织金凤凰展翅与缠枝牡丹纹，金碧辉煌，中央凤凰口衔宝珠，边缘镶金绦与红珊瑚珠，华贵大气。搭配金色织锦披肩与深蓝纱裙。发式为高耸云髻，满插金凤与点翠簪，垂红流苏步摇，耳坠金凤红宝坠，颈戴金璎珞。场景为宫殿或藻井之下，暖金灯光辉煌，凤凰于飞的华彩，国风古韵，半身特写，金线织金璀璨，高清写实。",
        "en": "A new-Chinese-style royal-blue gold-brocade dudou, a full inverted-trapezoid panel hung on deep-blue woven cords with side bands, the pointed hem finished with gold tassels. The front is royal-blue satin woven throughout in gold thread with a spread-wing golden phoenix and scrolling peonies, resplendent, the central phoenix holding a jewel in its beak, the edges bound in gold braid and red coral beads, majestic and opulent. Worn with a gold brocade shawl and a deep-blue gauze skirt. Hair in a tall cloud bun filled with gold phoenixes and kingfisher-feather pins, red tasselled hairpins, gold-phoenix earrings with red gems, a gold filigree necklace. Set in a palace hall or beneath a caisson ceiling, resplendent warm golden light, the glory of a soaring phoenix, national-style classical charm, half-body close-up, dazzling gold brocade, high-definition realism.",
    },
    {
        "name": "藕荷金线蝶恋花肚兜",
        "cn": "新中式藕荷蝶恋花肚兜，兜面为柔美的菱弧形，藕荷色细带挂颈、两侧束带，下摆圆润缀珍珠。兜面为藕荷粉缎地，以金线与彩线绣蝶恋花纹，数只彩蝶翻飞于盛放牡丹与缠枝之间，蝶翼以金线勾轮廓，边缘镶淡金滚边，柔美雅致。搭配藕荷色纱质披帛与米白高腰裙。发式为低垂云髻，簪珍珠蝴蝶钗与绢花，耳坠珍珠蝶坠，颈戴细链。场景为春日牡丹亭或花窗前，柔光透花，蝶影翩跹，温婉国风，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style lotus-pink butterfly-and-flower dudou, a graceful lozenge-arc panel hung on lotus-pink cords with side bands, the rounded hem strung with pearls. The front is lotus-pink satin embroidered in gold and coloured threads with a butterflies-among-flowers motif, several colourful butterflies fluttering among blooming peonies and scrolling vines, their wings outlined in gold, the edges bound in pale-gold piping, soft and elegant. Worn with a lotus-pink gauze shawl and a cream high-waisted skirt. Hair in a low cloud bun with a pearl-butterfly pin and silk flowers, pearl butterfly earrings, a fine chain necklace. Set in a spring peony pavilion or before a flower lattice, soft light through blossoms, fluttering butterfly shadows, gentle national style, half-body close-up, delicate embroidery, high-definition realism.",
    },
    {
        "name": "新中式盘扣立领肚兜上衣",
        "cn": "新中式改良肚兜上衣，形制为抹胸式短款上衣，宽肩带织锦质感，两侧以传统盘扣系合，下摆收于高腰，兼具肚兜的贴身与上衣的端庄。面料为墨绿或酱红织锦，满织暗纹团花，盘扣为手工盘花扣，边缘镶金线绲边，立领处点缀小珍珠。搭配同色高腰马面裙与薄纱披肩。发式为利落低髻，插素雅玉簪与珍珠钗，耳坠细金坠，颈戴白玉佩。场景为中式茶室或书房，木格窗与案头清供，柔和自然光，新中式雅致、端庄含蓄，半身特写，织锦质感，高清写实。",
        "en": "A new-Chinese-style modernised dudou top, a cropped tube-style top with broad woven shoulder straps, the two sides fastened with traditional frog buttons, the hem tucked into a high waist, combining the close fit of a dudou with the decorum of a top. The fabric is dark-green or deep-red brocade woven all over with tonal roundel motifs, hand-made flower frog buttons, gold-thread piping at the edges, small pearls at the stand collar. Worn with a matching high-waisted horse-face skirt and a sheer shawl. Hair in a neat low bun with a plain jade pin and pearl hairpin, slim gold earrings, a white-jade pendant. Set in a Chinese tea room or study with lattice windows and scholar's desk ornaments, soft natural light, elegant new-Chinese style, demure and refined, half-body close-up, brocade texture, high-definition realism.",
    },
    {
        "name": "石榴红喜庆团花肚兜",
        "cn": "新中式石榴红肚兜，兜面为饱满圆润的桃形，红绳挂颈、两侧束带，下摆圆垂缀金流苏。兜面为石榴红缎地，以金线绣大团花与石榴多子纹，团花层层绽放，石榴咧嘴露籽寓意多子多福，边缘镶金绦与红珠。搭配红色绣花披肩与马面裙。发式为喜庆高盘髻，满插珠花与金簪，垂红流苏，耳戴金环红宝坠，颈佩金璎珞。场景为年节喜宴，红灯笼与中国结，暖红光影，喜气热烈，古典美，半身特写，金线绣工璀璨，高清写实。",
        "en": "A new-Chinese-style pomegranate-red dudou, a full rounded peach-shaped panel hung on red cords with side bands, the rounded hem strung with gold tassels. The front is pomegranate-red satin embroidered in gold thread with large roundels and pomegranate fertility motifs, layered blossoms, a split pomegranate showing its seeds symbolising many children and blessings, the edges bound in gold braid and red beads. Worn with a red embroidered shawl and a horse-face skirt. Hair in a festive high coiled bun filled with pearl flowers and gold pins with red tassels, gold hoop earrings with red gems, a gold filigree necklace. Set at a festive banquet with red lanterns and Chinese knots, warm red lighting, joyous and fervent, classical beauty, half-body close-up, dazzling gold embroidery, high-definition realism.",
    },
    {
        "name": "水墨青花瓷肚兜",
        "cn": "新中式青花瓷意趣肚兜，兜面为典雅倒梯形，月白细带挂颈、两侧束带，下摆缀青色流苏。兜面为月白缎地，以靛蓝绣青花缠枝莲与山水纹，摹青花瓷釉色晕染之效，蓝白相映清雅脱俗，边缘镶青色绲边。搭配月白薄纱披帛与白色纱裙。发式为素雅低髻，插青花瓷簪与白玉钗，耳坠蓝宝坠，颈戴白玉佩。场景为青花瓷瓶与博古架前，或烟雨江南白墙黛瓦，清冷柔光，青花雅韵、国风古韵，半身特写，蓝白清雅，高清写实。",
        "en": "A new-Chinese-style blue-and-white porcelain dudou, an elegant inverted-trapezoid panel hung on moon-white cords with side bands, the hem finished with cyan tassels. The front is moon-white satin embroidered in indigo with blue-and-white scrolling lotus and landscape motifs, imitating the glaze-bleed of blue-and-white porcelain, a refined contrast of blue and white, the edges bound in cyan piping. Worn with a moon-white sheer shawl and a white gauze skirt. Hair in a plain low bun with a porcelain hairpin and white-jade hairpin, blue-gem earrings, a white-jade pendant. Set before blue-and-white porcelain vases and a curio shelf, or among the white walls and black tiles of misty Jiangnan, cool soft light, blue-and-white elegance, national-style classical charm, half-body close-up, refined blue-and-white palette, high-definition realism.",
    },
    {
        "name": "金妆慵懒卧榻肚兜",
        "cn": "新中式慵懒卧榻肚兜写真，兜面为贴身倒梯形，细缎带挂颈、两侧松系，下摆自然垂落。兜面为香槟金或藕粉缎地，以金线绣简洁缠枝纹，边缘镶细金绦，质地柔滑光泽，配同色缎带飘垂。搭配薄纱披帛与高腰纱裙。发式为慵懒散发或松散低髻，几缕碎发垂落，簪一支金钗，耳坠细金坠，颈戴细链。场景为中式拔步床或软榻，锦被与靠枕，暖调侧逆光，慵懒妩媚、玉骨冰肌的氛围，浅景深，暖金柔光，半身特写，缎面光泽，高清写实。",
        "en": "A new-Chinese-style languorous reclining-boudoir dudou portrait, a close-fitting inverted-trapezoid panel hung on thin satin cords loosely tied at the sides, the hem falling naturally. The front is champagne-gold or lotus-pink satin embroidered in gold thread with simple scrolling motifs, the edges bound in fine gold braid, a silky lustrous texture with matching satin streamers. Worn with a sheer shawl and a high-waisted gauze skirt. Hair loose or in a loose low bun with a few stray locks, a single gold pin, slim gold earrings, a fine chain necklace. Set on a Chinese canopy bed or soft daybed with brocade quilts and cushions, warm side-backlight, a languorous alluring mood of jade-like skin, shallow depth of field, warm golden soft light, half-body close-up, satin sheen, high-definition realism.",
    },
    {
        "name": "织金云肩披帛肚兜",
        "cn": "新中式织金云肩配肚兜，兜面为经典倒梯形，织带挂颈、两侧束带，下摆缀流苏。兜面为大红或宝蓝织金缎，满织团花与吉祥纹，肩部另覆一件织金如意云肩，云肩如意头造型层叠，缀珍珠与流苏，与肚兜上下呼应。搭配织金披帛与马面裙。发式为华丽高髻，满插珠翠金凤与步摇，耳坠红宝金坠，颈戴金璎珞。场景为中式殿堂或喜宴，暖金灯火与帷幔，华丽典雅、国风古韵，半身特写，织金璀璨层次丰富，高清写实。",
        "en": "A new-Chinese-style gold-brocade cloud-collar with dudou, a classic inverted-trapezoid panel hung on woven cords with side bands, the hem finished with tassels. The front is bright-red or royal-blue gold-brocade satin woven all over with roundels and auspicious motifs, the shoulders additionally draped in a gold-woven ruyi cloud collar with layered ruyi-shaped lobes strung with pearls and tassels, echoing the dudou above and below. Worn with a gold-woven shawl and a horse-face skirt. Hair in an ornate high bun filled with pearl-and-jade gold phoenixes and hairpins, red-gem gold earrings, a gold filigree necklace. Set in a Chinese hall or banquet with warm golden lamplight and draperies, gorgeous and elegant, national-style classical charm, half-body close-up, resplendent layered gold brocade, high-definition realism.",
    },
]

# 校验冲突：新 name 不得与全库已有 name/alias 冲突
used = {}
for k, v in d["elements"].items():
    for a in v.get("aliases", []):
        used.setdefault(a, []).append("alias@" + k)
    for it in v.get("items", []):
        used.setdefault(it["name"], []).append("item@" + k)
for w in d["presets"]:
    nm = w.get("name") if isinstance(w, dict) else w
    used.setdefault(nm, []).append("preset")
    if isinstance(w, dict):
        for a in w.get("aliases", []):
            used.setdefault(a, []).append("preset-alias")

import re
for it in NEW:
    assert it["name"] not in used, "款名冲突: " + it["name"] + " -> " + str(used.get(it["name"]))
    assert not re.findall(r"[A-Za-z]", it["cn"]), "cn混入英文: " + it["name"] + " " + str(re.findall(r"[A-Za-z]", it["cn"])[:5])
    assert not re.findall(r"[\u4e00-\u9fff]", it["en"]), "en混入中文: " + it["name"] + " " + str(re.findall(r"[\u4e00-\u9fff]", it["en"])[:5])

cat = d["elements"]["古风肚兜抹胸"]
existing = {it["name"] for it in cat["items"]}
added = 0
for it in NEW:
    if it["name"] in existing:
        continue
    cat["items"].append(it)
    added += 1

# 新增别名（查重：不与任何已有别名/款名/预设名冲突）
NEW_ALIASES = ["红兜兜", "抓拍视角", "透绫罗", "缎带缚", "胭脂杏蕊", "喜上眉梢", "云水尘清", "四季轮转", "飞天伎乐", "金凤纹", "双环髻", "织金云肩"]
for a in NEW_ALIASES:
    assert a not in used, "别名冲突: " + a + " -> " + str(used.get(a))
    if a not in cat["aliases"]:
        cat["aliases"].append(a)

d["version"] = "4.7d"
json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("新增款数:", added, "| 肚兜总款数:", len(cat["items"]))
print("版本:", d["version"])
print("新增别名:", NEW_ALIASES)
print("全部校验通过: 款名零冲突 / cn纯中文 / en纯英文 / 别名零冲突")
