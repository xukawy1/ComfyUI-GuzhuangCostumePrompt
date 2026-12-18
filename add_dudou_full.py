# -*- coding: utf-8 -*-
"""
v4.8：抖音「嘿嘿嘿」新中式肚兜系列 —— 按样式维度穷举全集。
来源博主约755件AI生成新中式肚兜图文；受浏览器canvas渲染/反爬限制无法逐条翻完，
故基于已采集真实样本（238集青绿织金凤凰/流光溢彩、241集金紫织锦抓拍、置顶红兜兜、
敦煌壁画、透绫罗、14links绿缎银线牡丹等）提炼设计维度矩阵后系统穷举，
覆盖形制×面料纹样×配色×系带×发髻头饰×场景光影的全部典型组合。
新增到「古风肚兜抹胸」分类，与已有39款零重复、款名/别名零冲突。
"""
import json, io, os, re

BASE = r"G:\ComfyUI-aki-v3.2\ComfyUI\custom_nodes\ComfyUI-GuzhuangCostumePrompt"
P = os.path.join(BASE, "style_data.json")
d = json.load(io.open(P, encoding="utf-8"))

# 每款：形制 + 面料纹样 + 配色 + 系带结构 + 外衣下裙 + 发髻头饰 + 配饰妆容 + 场景光影
NEW = [
    # ===== A. 形制扩展组 =====
    {
        "name": "方胜几何织锦肚兜",
        "cn": "新中式方胜形肚兜，兜面为两个菱形相叠的方胜造型，线条挺括对称，红织带挂颈、两侧束带绕腰。兜面为正红织锦缎，满织回纹与方胜纹，金线勾边，中央缀一枚盘长结与红流苏。搭配红色织锦披帛与马面裙。发式为高盘髻，满插金簪与珠花，垂红流苏步摇，耳坠金环红宝，颈戴金璎珞。场景为中式喜宴，红灯笼与雕花屏风，暖红光影，端庄喜庆，半身特写，织锦光泽，高清写实。",
        "en": "A new-Chinese-style fangsheng-geometry dudou, the panel cut as two overlapping rhombi in a symmetrical 'fangsheng' form with crisp lines, hung on red woven cords with side bands around the waist. The front is bright-red brocade satin woven all over with key-fret and interlocking-diamond motifs outlined in gold thread, an endless knot with a red tassel at the centre. Worn with a red brocade shawl and a horse-face skirt. Hair in a high coiled bun filled with gold pins and pearl flowers, red tasselled hairpins, gold hoop earrings with red gems, a gold filigree necklace. Set at a Chinese festive banquet with red lanterns and a carved screen, warm red lighting, dignified and joyous, half-body close-up, brocade sheen, high-definition realism.",
    },
    {
        "name": "心形桃花刺绣肚兜",
        "cn": "新中式心形肚兜，兜面为饱满对称的桃心造型，粉细带挂颈、两侧系带，下摆圆润缀小珍珠。兜面为水红真丝缎，以彩线绣桃花与并蒂枝，粉白花瓣层层晕染，金线勾叶脉，边缘镶淡粉绲边。搭配粉色薄纱披帛与白色高腰纱裙。发式为双垂髻，簪桃花绢花与珍珠钗，耳坠桃花粉晶，颈戴细金链。场景为春日桃花林，花瓣纷飞，柔焦逆光，甜美温婉，浅景深，柔粉暖调，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style heart-shaped dudou, the panel cut as a full symmetrical peach-heart with pink thin cords hung from the neck and side bands, the rounded hem strung with small pearls. The front is water-red silk satin embroidered in coloured threads with peach blossoms and twin blossom branches, pink-white petals in layered washes, gold-thread leaf veins, the edges bound in pale-pink piping. Worn with a pink sheer shawl and a white high-waisted gauze skirt. Hair in twin hanging buns with peach-blossom silk flowers and pearl hairpins, pink-crystal blossom earrings, a fine gold chain. Set in a spring peach orchard with drifting petals, soft backlight, sweet and gentle, shallow depth of field, soft pink warm tones, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "花瓣形牡丹织金肚兜",
        "cn": "新中式花瓣形肚兜，兜面边缘呈层叠花瓣轮廓，造型柔美别致，金织带挂颈、两侧束带。兜面为玫瑰金粉缎地，以金线满绣牡丹盛放与缠枝叶，花瓣边缘晕金，华贵柔媚，中央缀一颗珍珠宝珠。搭配金色织锦披肩与藕粉纱裙。发式为高耸云髻，满插金牡丹与点翠簪，垂金流苏步摇，耳坠金凤粉宝，颈戴金璎珞。场景为宫廷牡丹亭，暖金灯光，花团锦簇，华美大气，半身特写，金线璀璨，高清写实。",
        "en": "A new-Chinese-style petal-shaped dudou, the panel edged in layered flower-petal contours, a soft and distinctive silhouette, hung on gold woven cords with side bands. The front is rose-gold pink satin embroidered all over in gold thread with blooming peonies and scrolling leaves, gilded petal edges, opulent and alluring, a pearl jewel at the centre. Worn with a gold brocade shawl and a lotus-pink gauze skirt. Hair in a tall cloud bun filled with gold peonies and kingfisher-feather pins, gold tasselled hairpins, gold-phoenix earrings with pink gems, a gold filigree necklace. Set in a palace peony pavilion under warm golden lamplight, clusters of blossoms, gorgeous and majestic, half-body close-up, dazzling gold thread, high-definition realism.",
    },
    {
        "name": "交叉挂脖缠枝莲肚兜",
        "cn": "新中式交叉挂脖肚兜，兜面为修长倒梯形，两条织带自胸前交叉绕颈而上，勾勒锁骨线条，两侧束带绕腰。兜面为宝蓝缎地，以金线绣缠枝莲纹，莲花连环绽放、枝蔓绵延，边缘镶金绦与蛙边盘扣。搭配宝蓝织锦披帛与深蓝纱裙。发式为高髻，插金凤簪与步摇，耳坠蓝宝金坠，颈戴金璎珞。场景为宫殿藻井之下，暖金灯光，端庄华丽，国风古韵，半身特写，金线织锦，高清写实。",
        "en": "A new-Chinese-style criss-cross halter dudou, an elongated inverted-trapezoid panel with two woven cords crossing over the chest and wrapping up around the neck to trace the collarbone, side bands around the waist. The front is royal-blue satin embroidered in gold thread with scrolling lotus, blossoms linked in chains and trailing vines, the edges bound in gold braid with frog-button trim. Worn with a royal-blue brocade shawl and a deep-blue gauze skirt. Hair in a high bun with a gold-phoenix pin and hairpin, blue-gem gold earrings, a gold filigree necklace. Set beneath a palace caisson ceiling under warm golden lamplight, dignified and resplendent, national-style classical charm, half-body close-up, gold-thread brocade, high-definition realism.",
    },
    {
        "name": "单肩斜带墨绿肚兜",
        "cn": "新中式单肩斜带肚兜，兜面为不对称斜裁造型，一条宽织带自单肩斜跨而下，露出单侧肩颈，线条利落时髦，腰侧束带固定。兜面为墨绿丝绒缎，以金线绣竹叶与云纹暗花，质感厚重华贵，边缘镶金线绲边。搭配墨绿披帛与黑色高腰裙。发式为利落高马尾盘髻，插玉簪与金饰，耳坠细长金坠，颈戴玉佩。场景为中式茶室或书房，木格窗与柔和自然光，新中式雅致、清冷克制，半身特写，丝绒质感，高清写实。",
        "en": "A new-Chinese-style one-shoulder diagonal-strap dudou, an asymmetric diagonally cut panel with one broad woven band running from a single shoulder across the body, baring one shoulder and neck, a sleek modern line, secured by side bands at the waist. The front is dark-green velvet satin embroidered in gold thread with bamboo leaves and cloud motifs as tonal brocade, a rich heavy texture, the edges bound in gold-thread piping. Worn with a dark-green shawl and a black high-waisted skirt. Hair in a sleek high ponytail bun with a jade pin and gold ornaments, long slender gold earrings, a jade pendant. Set in a Chinese tea room or study with lattice windows and soft natural light, elegant new-Chinese style, cool and restrained, half-body close-up, velvet texture, high-definition realism.",
    },
    {
        "name": "抹胸式金边团花肚兜",
        "cn": "新中式抹胸式肚兜，兜面为宽幅横向抹胸造型，上缘平直贴合，两侧以细带系于颈后，端庄含蓄。兜面为酒红织锦缎，满织金色团花与宝相花纹，团花饱满层叠，边缘镶宽金边与珍珠，雍容华贵。搭配酒红披帛与暗红马面裙。发式为高盘髻，满插珠翠与金凤，垂红流苏，耳戴金环红宝，颈佩金璎珞。场景为中式殿堂，雕梁画栋与暖金灯火，华彩富丽，半身特写，织锦光泽，高清写实。",
        "en": "A new-Chinese-style tube-top dudou, a broad horizontal bandeau panel with a straight fitted upper edge tied behind the neck by thin cords, demure and refined. The front is wine-red brocade satin woven all over with gold roundels and baoxiang floral medallions, full layered blossoms, the edges bound in a wide gold border with pearls, majestic and opulent. Worn with a wine-red shawl and a dark-red horse-face skirt. Hair in a high coiled bun filled with pearls, jade and gold phoenixes with red tassels, gold hoop earrings with red gems, a gold filigree necklace. Set in a Chinese hall with carved beams and warm golden lamplight, resplendent and rich, half-body close-up, brocade sheen, high-definition realism.",
    },

    # ===== B. 面料工艺组 =====
    {
        "name": "香云纱暗纹肚兜",
        "cn": "新中式香云纱肚兜，兜面为经典倒梯形，莨绸质地的细带挂颈、两侧束带，下摆自然垂坠。兜面为黑褐香云纱，色泽乌亮、肌理细腻，织入低调的缠枝暗纹，边缘镶赭色绲边与细金线，古朴沉静。搭配香云纱披帛与墨色纱裙。发式为低盘髻，插木簪与珍珠钗，耳坠细金坠，颈戴玉佩。场景为中式庭院回廊，青砖黛瓦、天光柔和，古朴雅致、东方静气，半身特写，香云纱亚光质感，高清写实。",
        "en": "A new-Chinese-style gambiered-gauze dudou, a classic inverted-trapezoid panel hung on thin cords of the same gauze with side bands, the hem falling naturally. The front is black-brown gambiered Canton gauze, a deep lustre and fine texture woven with subtle scrolling tonal motifs, the edges bound in ochre piping and fine gold thread, antique and serene. Worn with a gambiered-gauze shawl and an ink-coloured gauze skirt. Hair in a low coiled bun with a wooden pin and pearl hairpin, slim gold earrings, a jade pendant. Set in a Chinese courtyard corridor with grey bricks and dark tiles under soft daylight, antique and elegant, an Eastern tranquility, half-body close-up, matte gauze texture, high-definition realism.",
    },
    {
        "name": "苏绣双面绣肚兜",
        "cn": "新中式苏绣肚兜，兜面为柔美的菱弧形，白色细带挂颈、两侧束带，下摆圆润缀珍珠。兜面为米白软缎，以苏绣双面绣技法绣猫戏牡丹与金鱼水波，针法细腻、色彩过渡自然，正反皆成画，边缘镶淡金绲边。搭配米白薄纱披帛与浅色纱裙。发式为低垂云髻，簪珍珠钗与绢花，耳坠珍珠坠，颈戴细链。场景为江南园林花窗前，柔光透窗、光影斑驳，精巧雅致、闺秀气质，半身特写，苏绣细腻针脚，高清写实。",
        "en": "A new-Chinese-style Suzhou-embroidery dudou, a graceful lozenge-arc panel hung on white thin cords with side bands, the rounded hem strung with pearls. The front is cream soft satin worked in Suzhou double-sided embroidery with a cat playing among peonies and goldfish in rippling water, fine stitches and natural colour gradients, a finished picture on both faces, the edges bound in pale-gold piping. Worn with a cream sheer shawl and a light gauze skirt. Hair in a low cloud bun with a pearl hairpin and silk flowers, pearl earrings, a fine chain. Set before a Jiangnan garden flower window with soft light and dappled shadows, exquisite and elegant, a refined lady's charm, half-body close-up, delicate Suzhou stitches, high-definition realism.",
    },
    {
        "name": "缂丝百花肚兜",
        "cn": "新中式缂丝肚兜，兜面为端庄的倒梯形，金织带挂颈、两侧束带，下摆缀流苏。兜面以缂丝工艺织就百花不落地纹样，各色花卉密布、通经断纬、层次分明，如织就的画卷，边缘镶织金绲边与珍珠。搭配织金披帛与鹅黄纱裙。发式为高髻，满插金花与珠钗，垂金流苏，耳坠金坠，颈戴金璎珞。场景为宫廷花厅，暖金灯光与满室花卉，华美精致，半身特写，缂丝织理，高清写实。",
        "en": "A new-Chinese-style kesi-woven dudou, a dignified inverted-trapezoid panel hung on gold woven cords with side bands, the hem finished with tassels. The front is woven in kesi tapestry technique with an all-over 'hundred flowers' motif, densely packed blooms of many colours, weft-faced weaving with crisp layers like a woven painting, the edges bound in gold-woven piping and pearls. Worn with a gold-woven shawl and a goose-yellow gauze skirt. Hair in a high bun filled with gold flowers and pearl pins with gold tassels, gold earrings, a gold filigree necklace. Set in a palace flower hall under warm golden lamplight surrounded by blooms, gorgeous and refined, half-body close-up, kesi weave texture, high-definition realism.",
    },
    {
        "name": "蕾丝镂空藕荷肚兜",
        "cn": "新中式蕾丝镂空肚兜，兜面为轻透的菱格形，细缎带挂颈、两侧束带，下摆缀细珍珠。兜面为藕荷色蕾丝与真丝拼接，钩织镂空缠枝花纹，通透玲珑、隐约透出肌理，边缘缀睫毛蕾丝与珍珠，浪漫精致。搭配藕荷薄纱披帛与同色纱裙。发式为慵懒低鬟，簪珍珠与绢花，耳坠水滴珍珠，颈戴细金链。场景为花房或窗前，柔光逆照、花影朦胧，浪漫柔美、玉骨冰肌，浅景深，柔粉暖调，半身特写，蕾丝通透质感，高清写实。",
        "en": "A new-Chinese-style lace openwork dudou, a light sheer diamond panel hung on thin satin cords with side bands, the hem strung with fine pearls. The front is lotus-pink lace combined with silk, crocheted openwork scrolling floral patterns, airy and delicate faintly revealing the skin, the edges finished with eyelash lace and pearls, romantic and refined. Worn with a lotus-pink sheer shawl and a matching gauze skirt. Hair in a languid low chignon with pearls and silk flowers, teardrop pearl earrings, a fine gold chain. Set in a conservatory or before a window with soft backlight and hazy flower shadows, romantic and soft, jade-like skin, shallow depth of field, soft pink warm tones, half-body close-up, translucent lace texture, high-definition realism.",
    },
    {
        "name": "扎染蓝白肚兜",
        "cn": "新中式扎染肚兜，兜面为随性的倒梯形，白棉细带挂颈、两侧束带，下摆自然垂落。兜面为蓝白扎染棉绸，靛蓝晕染出云雾与山水意象，蓝白交融、边缘自然晕开，质朴清新，边缘锁边处理。搭配白色薄纱披帛与浅蓝纱裙。发式为简单低髻，簪蓝染布花与木簪，耳坠银坠，颈戴细绳。场景为江南水乡或染坊庭院，白墙黛瓦、天光明净，清新质朴、文艺气息，半身特写，扎染晕色质感，高清写实。",
        "en": "A new-Chinese-style tie-dye dudou, a casual inverted-trapezoid panel hung on white cotton thin cords with side bands, the hem falling naturally. The front is blue-and-white tie-dyed cotton silk, indigo washed into clouds and mountains, blue and white blending with naturally feathered edges, rustic and fresh, the edges overlocked. Worn with a white sheer shawl and a light-blue gauze skirt. Hair in a simple low bun with a dyed-cloth flower and wooden pin, silver earrings, a thin cord necklace. Set in a Jiangnan waterside town or a dye-house courtyard with white walls, dark tiles and clear daylight, fresh and rustic, an artistic mood, half-body close-up, tie-dye bleed texture, high-definition realism.",
    },
    {
        "name": "金丝绒酒红肚兜",
        "cn": "新中式金丝绒肚兜，兜面为饱满的桃形，金织带挂颈、两侧束带，下摆圆垂缀金流苏。兜面为酒红金丝绒，绒面光泽随光流转，以金线绣简约缠枝与团花，质感奢华厚重，边缘镶金线绲边。搭配酒红披帛与暗红马面裙。发式为高盘髻，满插金饰与红宝珠花，垂金流苏，耳坠红宝金坠，颈戴金璎珞。场景为冬日暖室或喜宴，暖金灯光与帷幔，华贵温暖，半身特写，丝绒光泽，高清写实。",
        "en": "A new-Chinese-style gold-velvet dudou, a full peach-shaped panel hung on gold woven cords with side bands, the rounded hem strung with gold tassels. The front is wine-red gold velvet, the pile shifting in lustre with the light, embroidered in gold thread with simple scrolling vines and roundels, a luxurious heavy texture, the edges bound in gold-thread piping. Worn with a wine-red shawl and a dark-red horse-face skirt. Hair in a high coiled bun filled with gold ornaments and ruby pearl flowers with gold tassels, ruby-gold earrings, a gold filigree necklace. Set in a warm winter chamber or a banquet with golden lamplight and draperies, luxurious and warm, half-body close-up, velvet lustre, high-definition realism.",
    },
    {
        "name": "欧根纱叠层肚兜",
        "cn": "新中式欧根纱叠层肚兜，兜面为轻盈的倒梯形，细缎带挂颈、两侧束带，下摆多层飘垂。兜面为月白与藕粉双层欧根纱，外层挺括微透、内层柔纱，层层叠叠如云，边缘缀细珍珠与金线，轻盈通透。搭配同色薄纱披帛与高腰纱裙。发式为松散低鬟，簪珍珠与绢花，耳坠水滴珍珠，颈戴细链。场景为花树下或水边，柔光逆照、轻纱飞舞，仙气灵动、玉骨冰肌，浅景深，柔粉冷调，半身特写，薄纱层叠质感，高清写实。",
        "en": "A new-Chinese-style organza layered dudou, a light inverted-trapezoid panel hung on thin satin cords with side bands, the hem falling in multiple layers. The front is double-layer organza in moon-white and lotus-pink, the crisp outer layer semi-sheer over a soft inner veil, layered like clouds, the edges strung with fine pearls and gold thread, airy and translucent. Worn with a matching sheer shawl and a high-waisted gauze skirt. Hair in a loose low chignon with pearls and silk flowers, teardrop pearl earrings, a fine chain. Set under blossom trees or by water with soft backlight and fluttering gauze, ethereal and lively, jade-like skin, shallow depth of field, soft pink cool tones, half-body close-up, layered sheer texture, high-definition realism.",
    },

    # ===== C. 纹样主题组 =====
    {
        "name": "海水江崖龙纹肚兜",
        "cn": "新中式海水江崖龙纹肚兜，兜面为庄严的倒梯形，金织带挂颈、两侧束带，下摆缀金流苏。兜面为明黄缎地，以金线绣正龙戏珠，龙身盘曲有力，下摆绣海水江崖与立水纹，寓意江山永固，边缘镶织金绲边。搭配明黄织锦披帛与金黄纱裙。发式为高耸旗髻，满插金凤与东珠，垂金流苏，耳坠金坠，颈戴金璎珞。场景为宫殿宝座前，暖金灯火辉煌，威严华贵，半身特写，金线织金，高清写实。",
        "en": "A new-Chinese-style sea-and-mountain dragon dudou, a solemn inverted-trapezoid panel hung on gold woven cords with side bands, the hem finished with gold tassels. The front is bright-yellow satin embroidered in gold thread with a frontal dragon playing with a pearl, the dragon coiling powerfully, the hem worked with rolling waves and mountain motifs symbolising an enduring realm, the edges bound in gold-woven piping. Worn with a bright-yellow brocade shawl and a golden gauze skirt. Hair in a tall Manchu-inspired flag headdress filled with gold phoenixes and pearls with gold tassels, gold earrings, a gold filigree necklace. Set before a palace throne under resplendent golden lamplight, majestic and opulent, half-body close-up, gold-thread brocade, high-definition realism.",
    },
    {
        "name": "麒麟送子肚兜",
        "cn": "新中式麒麟送子肚兜，兜面为圆润的桃形，红绳挂颈、两侧束带，下摆圆垂缀金流苏。兜面为大红缎地，以金线与彩线绣麒麟踏祥云、背驮童子，寓意早生贵子，周围环绕蝙蝠与祥云，边缘镶金绦与红珠。搭配红色绣花披肩与马面裙。发式为喜庆高盘髻，满插珠花金簪，垂红流苏，耳戴金环红宝，颈佩金璎珞。场景为婚庆喜宴，红灯笼与红绸，暖红光影，吉祥喜庆，半身特写，绣工璀璨，高清写实。",
        "en": "A new-Chinese-style qilin-bearing-a-child dudou, a rounded peach-shaped panel hung on red cords with side bands, the rounded hem strung with gold tassels. The front is bright-red satin embroidered in gold and coloured threads with a qilin treading auspicious clouds carrying a child on its back, symbolising the blessing of a son, surrounded by bats and cloud scrolls, the edges bound in gold braid and red beads. Worn with a red embroidered shawl and a horse-face skirt. Hair in a festive high coiled bun filled with pearl flowers and gold pins with red tassels, gold hoop earrings with red gems, a gold filigree necklace. Set at a wedding banquet with red lanterns and red silk, warm red lighting, auspicious and joyous, half-body close-up, dazzling embroidery, high-definition realism.",
    },
    {
        "name": "鸳鸯戏水肚兜",
        "cn": "新中式鸳鸯戏水肚兜，兜面为柔美的菱弧形，藕粉细带挂颈、两侧束带，下摆圆润缀珍珠。兜面为水粉缎地，以彩线绣一对鸳鸯嬉戏于荷塘，荷叶舒展、水波荡漾，寓意夫妻和顺，边缘镶淡粉绲边与金线。搭配水粉薄纱披帛与白色纱裙。发式为低垂云髻，簪珍珠钗与荷花绢花，耳坠珍珠坠，颈戴细链。场景为夏日荷塘，荷花盛开、柔光粼粼，温婉浪漫，浅景深，柔粉暖调，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style mandarin-ducks dudou, a graceful lozenge-arc panel hung on lotus-pink thin cords with side bands, the rounded hem strung with pearls. The front is water-pink satin embroidered in coloured threads with a pair of mandarin ducks playing in a lotus pond, spread leaves and rippling water, symbolising marital harmony, the edges bound in pale-pink piping and gold thread. Worn with a water-pink sheer shawl and a white gauze skirt. Hair in a low cloud bun with a pearl hairpin and lotus silk flowers, pearl earrings, a fine chain. Set at a summer lotus pond with blooming lotuses and shimmering soft light, gentle and romantic, shallow depth of field, soft pink warm tones, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "金鱼锦鲤肚兜",
        "cn": "新中式金鱼锦鲤肚兜，兜面为灵动的倒梯形，橙金细带挂颈、两侧束带，下摆缀金流苏。兜面为橙金缎地，以彩线绣数尾锦鲤嬉戏于水波莲叶之间，鱼鳞以金线勾出、栩栩如生，寓意年年有余，边缘镶金绦。搭配橙色织锦披帛与浅金纱裙。发式为高髻，插金饰与珠花，垂金流苏，耳坠金坠，颈戴金链。场景为宫廷金鱼缸或池畔，暖金光影，灵动吉祥，半身特写，金线绣工，高清写实。",
        "en": "A new-Chinese-style goldfish-and-koi dudou, a lively inverted-trapezoid panel hung on orange-gold thin cords with side bands, the hem finished with gold tassels. The front is orange-gold satin embroidered in coloured threads with several koi playing among ripples and lotus leaves, scales picked out in gold thread, lifelike, symbolising abundance year after year, the edges bound in gold braid. Worn with an orange brocade shawl and a light-gold gauze skirt. Hair in a high bun with gold ornaments and pearl flowers with gold tassels, gold earrings, a gold chain. Set by a palace goldfish bowl or pond under warm golden light, lively and auspicious, half-body close-up, gold-thread embroidery, high-definition realism.",
    },
    {
        "name": "宝相花团锦肚兜",
        "cn": "新中式宝相花肚兜，兜面为端方的方胜形，宝蓝织带挂颈、两侧束带，下摆圆垂。兜面为宝蓝缎地，以金线绣宝相花团锦纹，花瓣层叠对称、宝相庄严，间饰联珠纹，边缘镶金绦与珍珠，富丽堂皇。搭配宝蓝织锦披帛与深蓝马面裙。发式为高耸云髻，满插金凤与点翠，垂珠链步摇，耳坠蓝宝金坠，颈戴金璎珞。场景为佛殿或宫廷藻井之下，暖金灯火，庄严华美，半身特写，金线织锦，高清写实。",
        "en": "A new-Chinese-style baoxiang-flower dudou, a square-fangsheng panel hung on royal-blue woven cords with side bands, the hem falling roundly. The front is royal-blue satin embroidered in gold thread with baoxiang floral roundels, layered symmetrical petals of solemn beauty, interspersed with pearl-roundel motifs, the edges bound in gold braid and pearls, sumptuous and grand. Worn with a royal-blue brocade shawl and a deep-blue horse-face skirt. Hair in a tall cloud bun filled with gold phoenixes and kingfisher feathers with pearl-chain hairpins, blue-gem gold earrings, a gold filigree necklace. Set in a Buddhist hall or beneath a palace caisson ceiling under warm golden lamplight, solemn and gorgeous, half-body close-up, gold-thread brocade, high-definition realism.",
    },
    {
        "name": "孔雀开屏肚兜",
        "cn": "新中式孔雀开屏肚兜，兜面为华美的倒梯形，孔雀绿织带挂颈、两侧束带，下摆缀翠色流苏。兜面为孔雀蓝绿缎地，以金线与翠线绣孔雀开屏，尾羽眼斑以珍珠与亮片缀成，流光溢彩，边缘镶金绦。搭配孔雀绿织锦披帛与深绿纱裙。发式为高髻，满插点翠与金凤，垂翠流苏，耳坠翠宝金坠，颈戴金璎珞。场景为宫廷或园林，暖金侧光与花影，华彩绚丽，半身特写，金翠交辉，高清写实。",
        "en": "A new-Chinese-style peacock-spread dudou, a resplendent inverted-trapezoid panel hung on peacock-teal woven cords with side bands, the hem finished with emerald tassels. The front is peacock-teal satin embroidered in gold and emerald threads with a peacock displaying its tail, the eye-spots of the feathers formed of pearls and sequins, iridescent, the edges bound in gold braid. Worn with a peacock-teal brocade shawl and a deep-green gauze skirt. Hair in a high bun filled with kingfisher feathers and gold phoenixes with emerald tassels, emerald-gem gold earrings, a gold filigree necklace. Set in a palace or garden under warm golden side-light with flower shadows, dazzling and gorgeous, half-body close-up, gold and emerald brilliance, high-definition realism.",
    },
    {
        "name": "梅兰竹菊四君子肚兜",
        "cn": "新中式四君子主题肚兜，兜面为典雅的倒梯形，素色细带挂颈、两侧束带，下摆缀银流苏。兜面为月白软缎，以水墨彩线分绘梅、兰、竹、菊四景，梅傲雪、兰幽谷、竹挺拔、菊凌霜，清雅高洁，边缘镶淡墨绲边。搭配月白薄纱披帛与素色纱裙。发式为素雅低髻，插白玉簪与银步摇，耳坠细银坠，颈戴白玉佩。场景为文人书斋或竹林庭院，柔和自然光，清雅脱俗、文人气韵，半身特写，水墨韵味，高清写实。",
        "en": "A new-Chinese-style Four Gentlemen dudou, an elegant inverted-trapezoid panel hung on plain thin cords with side bands, the hem finished with silver tassels. The front is moon-white soft satin painted in ink and coloured threads with the four scenes of plum, orchid, bamboo and chrysanthemum — plum defying snow, orchid in the valley, upright bamboo, chrysanthemum braving frost — refined and noble, the edges bound in pale-ink piping. Worn with a moon-white sheer shawl and a plain gauze skirt. Hair in an elegant low bun with a white-jade pin and silver hairpin, slim silver earrings, a white-jade pendant. Set in a scholar's study or a bamboo courtyard under soft natural light, refined and otherworldly, a literati charm, half-body close-up, ink-wash charm, high-definition realism.",
    },
    {
        "name": "金鱼藻纹如意肚兜",
        "cn": "新中式如意纹肚兜，兜面为圆润的如意头形，金织带挂颈、两侧束带，下摆缀金流苏。兜面为茄紫缎地，以金线绣如意云头与缠枝纹，如意层叠吉祥，间缀小珍珠，边缘镶金绦。搭配茄紫织锦披帛与紫色纱裙。发式为高髻，插金饰与紫晶珠花，垂金流苏，耳坠紫晶金坠，颈戴金璎珞。场景为中式厅堂，暖金灯火，典雅富贵，半身特写，金线织锦，高清写实。",
        "en": "A new-Chinese-style ruyi-motif dudou, the panel cut as a rounded ruyi-head, hung on gold woven cords with side bands, the hem finished with gold tassels. The front is aubergine-purple satin embroidered in gold thread with layered ruyi cloud-heads and scrolling vines, auspicious and layered, interspersed with small pearls, the edges bound in gold braid. Worn with an aubergine brocade shawl and a purple gauze skirt. Hair in a high bun with gold ornaments and amethyst pearl flowers with gold tassels, amethyst-gold earrings, a gold filigree necklace. Set in a Chinese reception hall under warm golden lamplight, elegant and rich, half-body close-up, gold-thread brocade, high-definition realism.",
    },
    {
        "name": "团寿纹朱红肚兜",
        "cn": "新中式团寿纹肚兜，兜面为端方的倒梯形，红织带挂颈、两侧束带，下摆圆垂缀金流苏。兜面为朱红缎地，以金线绣团寿纹与蝙蝠纹，寿字圆润、五福捧寿，寓意福寿绵长，边缘镶金绦与珍珠。搭配朱红织锦披帛与暗红马面裙。发式为高盘髻，满插珠花金簪与玛瑙，垂红流苏，耳戴金环红宝，颈佩金璎珞。场景为祝寿喜堂，红绸与寿字挂轴，暖红光影，吉祥富贵，半身特写，金线绣工，高清写实。",
        "en": "A new-Chinese-style roundel-longevity dudou, a dignified inverted-trapezoid panel hung on red woven cords with side bands, the rounded hem strung with gold tassels. The front is vermilion satin embroidered in gold thread with roundel shou-longevity characters and bats, five bats encircling the character symbolising longevity and blessings, the edges bound in gold braid and pearls. Worn with a vermilion brocade shawl and a dark-red horse-face skirt. Hair in a high coiled bun filled with pearl flowers, gold pins and agate with red tassels, gold hoop earrings with red gems, a gold filigree necklace. Set in a birthday celebration hall with red silk and hanging longevity scrolls, warm red lighting, auspicious and rich, half-body close-up, gold-thread embroidery, high-definition realism.",
    },
    {
        "name": "葫芦藤蔓肚兜",
        "cn": "新中式葫芦藤蔓肚兜，兜面为圆润的桃形，绿细带挂颈、两侧束带，下摆圆垂。兜面为鹅黄缎地，以彩线绣葫芦与缠绕藤蔓，葫芦饱满、枝叶舒展，寓意福禄绵延，边缘镶绿色绲边与金线。搭配鹅黄薄纱披帛与浅绿纱裙。发式为双垂髻，簪葫芦形金饰与绢花，耳坠绿玉坠，颈戴细金链。场景为夏日藤架下，阳光透过叶片，清新灵动，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style gourd-and-vine dudou, a rounded peach-shaped panel hung on green thin cords with side bands, the hem falling roundly. The front is goose-yellow satin embroidered in coloured threads with gourds and twining vines, full gourds and spreading leaves symbolising continuous blessings and prosperity, the edges bound in green piping and gold thread. Worn with a goose-yellow sheer shawl and a light-green gauze skirt. Hair in twin hanging buns with gourd-shaped gold ornaments and silk flowers, green-jade earrings, a fine gold chain. Set under a summer trellis with sunlight filtering through leaves, fresh and lively, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "仙鹤祥云肚兜",
        "cn": "新中式仙鹤祥云肚兜，兜面为修长的倒梯形，月白细带挂颈、两侧束带，下摆缀银流苏。兜面为月白软缎，以银线与彩线绣仙鹤翔于祥云之上，鹤羽洁白、仙姿飘逸，寓意延年益寿，边缘镶淡青绲边。搭配月白薄纱披帛与淡青纱裙。发式为素雅高髻，插白玉簪与银步摇，耳坠细银坠，颈戴白玉佩。场景为云雾山巅或仙境，仙气缭绕、冷月光晕，清雅出尘，半身特写，绣工精细，高清写实。",
        "en": "A new-Chinese-style crane-and-cloud dudou, an elongated inverted-trapezoid panel hung on moon-white thin cords with side bands, the hem finished with silver tassels. The front is moon-white soft satin embroidered in silver and coloured threads with a crane soaring above auspicious clouds, white plumage and an ethereal bearing symbolising longevity, the edges bound in pale-cyan piping. Worn with a moon-white sheer shawl and a pale-cyan gauze skirt. Hair in an elegant high bun with a white-jade pin and silver hairpin, slim silver earrings, a white-jade pendant. Set on a mist-shrouded peak or in a fairyland with swirling clouds and cool moonlight, refined and otherworldly, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "葡萄松鼠肚兜",
        "cn": "新中式葡萄松鼠肚兜，兜面为柔美的菱弧形，紫细带挂颈、两侧束带，下摆圆润缀珍珠。兜面为茄紫缎地，以彩线绣紫葡萄串与松鼠，葡萄颗颗饱满、松鼠灵动可爱，寓意多子多福，边缘镶金线绲边。搭配茄紫薄纱披帛与米色纱裙。发式为低鬟，簪紫晶珠花与绢花，耳坠紫晶坠，颈戴细链。场景为秋日葡萄架下，暖阳斜照，丰饶灵动，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style grape-and-squirrel dudou, a graceful lozenge-arc panel hung on purple thin cords with side bands, the rounded hem strung with pearls. The front is aubergine-purple satin embroidered in coloured threads with bunches of purple grapes and a squirrel, plump grapes and a lively charming squirrel symbolising fertility and fortune, the edges bound in gold-thread piping. Worn with an aubergine sheer shawl and a cream gauze skirt. Hair in a low chignon with amethyst pearl flowers and silk flowers, amethyst earrings, a fine chain. Set under an autumn grape arbor with slanting warm sunlight, abundant and lively, half-body close-up, fine embroidery, high-definition realism.",
    },

    # ===== D. 配色扩展组 =====
    {
        "name": "鹅黄嫩柳肚兜",
        "cn": "新中式鹅黄嫩柳肚兜，兜面为清新的倒梯形，嫩绿细带挂颈、两侧束带，下摆缀珍珠。兜面为鹅黄真丝缎，以彩线绣垂柳与新燕，柳丝轻柔、燕子呢喃，春意盎然，边缘镶嫩绿绲边。搭配鹅黄薄纱披帛与白色纱裙。发式为双垂髻，簪柳枝与绢花，耳坠绿玉坠，颈戴细金链。场景为春日柳岸边，微风拂柳、柔光，清新明媚，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style goose-yellow willow dudou, a fresh inverted-trapezoid panel hung on tender-green thin cords with side bands, the hem strung with pearls. The front is goose-yellow silk satin embroidered in coloured threads with drooping willows and new swallows, soft willow strands and calling swallows, full of spring, the edges bound in tender-green piping. Worn with a goose-yellow sheer shawl and a white gauze skirt. Hair in twin hanging buns with willow sprigs and silk flowers, green-jade earrings, a fine gold chain. Set on a spring willow bank with a breeze stirring the branches under soft light, fresh and bright, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "茄紫葡萄织金肚兜",
        "cn": "新中式茄紫织金肚兜，兜面为华贵的菱弧形，金织带挂颈、两侧束带，下摆缀金流苏。兜面为茄紫缎地，通体以金线织缠枝葡萄与卷草纹，金紫交辉、华贵大气，边缘镶织金绲边与珍珠。搭配茄紫织锦披帛与紫色纱裙。发式为高髻，满插金饰与紫晶珠花，垂金流苏，耳坠紫晶金坠，颈戴金璎珞。场景为宫廷夜宴，暖金灯火，华彩富丽，半身特写，金线织锦，高清写实。",
        "en": "A new-Chinese-style aubergine gold-brocade dudou, a resplendent lozenge-arc panel hung on gold woven cords with side bands, the hem finished with gold tassels. The front is aubergine satin woven throughout in gold thread with scrolling grapes and vines, gold and purple glowing together, majestic and opulent, the edges bound in gold-woven piping and pearls. Worn with an aubergine brocade shawl and a purple gauze skirt. Hair in a high bun filled with gold ornaments and amethyst pearl flowers with gold tassels, amethyst-gold earrings, a gold filigree necklace. Set at a palace night banquet under warm golden lamplight, gorgeous and rich, half-body close-up, gold-thread brocade, high-definition realism.",
    },
    {
        "name": "孔雀绿松石肚兜",
        "cn": "新中式孔雀绿肚兜，兜面为典雅的倒梯形，松石绿细带挂颈、两侧束带，下摆缀绿松石串流苏。兜面为孔雀绿真丝缎，以金线绣缠枝莲与绿松石镶嵌纹，色泽明艳、绿意盎然，边缘镶金绦。搭配孔雀绿薄纱披帛与月白纱裙。发式为高髻，插点翠与金凤，垂绿松石流苏，耳坠绿松石金坠，颈戴金璎珞。场景为水榭或园林，天光透绿、柔光，明丽高贵，半身特写，丝缎光泽，高清写实。",
        "en": "A new-Chinese-style peacock-green dudou, an elegant inverted-trapezoid panel hung on turquoise thin cords with side bands, the hem finished with turquoise-bead tassels. The front is peacock-green silk satin embroidered in gold thread with scrolling lotus and turquoise-inlay motifs, a vivid luminous green, the edges bound in gold braid. Worn with a peacock-green sheer shawl and a moon-white gauze skirt. Hair in a high bun with kingfisher feathers and a gold phoenix with turquoise tassels, turquoise-gold earrings, a gold filigree necklace. Set in a waterside pavilion or garden with daylight filtering through greenery under soft light, bright and noble, half-body close-up, satin lustre, high-definition realism.",
    },
    {
        "name": "胭脂红描金肚兜",
        "cn": "新中式胭脂红描金肚兜，兜面为饱满的桃形，金织带挂颈、两侧束带，下摆缀金流苏。兜面为胭脂红缎地，以金线描缠枝牡丹与蝴蝶，红金相映、艳丽华贵，边缘镶金绦与珍珠。搭配胭脂红织锦披帛与暗红纱裙。发式为高盘髻，满插金凤与珠花，垂红流苏，耳坠红宝金坠，颈戴金璎珞。场景为喜宴或婚房，红烛与红绸，暖红光影，浓艳喜庆，半身特写，描金光泽，高清写实。",
        "en": "A new-Chinese-style rouge-red gold-traced dudou, a full peach-shaped panel hung on gold woven cords with side bands, the hem finished with gold tassels. The front is rouge-red satin traced in gold thread with scrolling peonies and butterflies, red and gold set against each other, gorgeous and opulent, the edges bound in gold braid and pearls. Worn with a rouge-red brocade shawl and a dark-red gauze skirt. Hair in a high coiled bun filled with gold phoenixes and pearl flowers with red tassels, ruby-gold earrings, a gold filigree necklace. Set at a banquet or bridal chamber with red candles and red silk, warm red lighting, rich and joyous, half-body close-up, gold-trace lustre, high-definition realism.",
    },
    {
        "name": "墨黑描金云龙肚兜",
        "cn": "新中式墨黑描金肚兜，兜面为端庄的倒梯形，金织带挂颈、两侧束带，下摆缀金流苏。兜面为墨黑缎地，以金线描云龙纹与火焰宝珠，龙腾云海、金线熠熠，神秘威严，边缘镶织金绲边。搭配墨黑织锦披帛与黑色马面裙。发式为高髻，插金凤与点翠，垂金流苏，耳坠金坠，颈戴金璎珞。场景为暗调殿堂，暖金侧光打亮金线，神秘华贵，半身特写，金线璀璨，高清写实。",
        "en": "A new-Chinese-style ink-black gold-traced dudou, a dignified inverted-trapezoid panel hung on gold woven cords with side bands, the hem finished with gold tassels. The front is ink-black satin traced in gold thread with cloud-dragon motifs and a flaming jewel, a dragon soaring through seas of clouds with gleaming gold lines, mysterious and majestic, the edges bound in gold-woven piping. Worn with an ink-black brocade shawl and a black horse-face skirt. Hair in a high bun with a gold phoenix and kingfisher feathers with gold tassels, gold earrings, a gold filigree necklace. Set in a dim hall with warm golden side-light catching the gold lines, mysterious and opulent, half-body close-up, dazzling gold thread, high-definition realism.",
    },
    {
        "name": "藕粉金线牡丹肚兜",
        "cn": "新中式藕粉金线肚兜，兜面为柔美的菱弧形，藕粉细带挂颈、两侧束带，下摆圆润缀珍珠。兜面为藕粉缎地，以金线绣牡丹缠枝，花朵以粉金渐变晕染，柔美雅致，边缘镶淡金绲边。搭配藕粉薄纱披帛与米白纱裙。发式为低垂云髻，簪珍珠牡丹与绢花，耳坠珍珠坠，颈戴细链。场景为春日牡丹亭，柔光透花、光影斑驳，温婉国风，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style lotus-pink gold-thread dudou, a graceful lozenge-arc panel hung on lotus-pink thin cords with side bands, the rounded hem strung with pearls. The front is lotus-pink satin embroidered in gold thread with scrolling peonies, the blossoms washed in a pink-to-gold gradient, soft and elegant, the edges bound in pale-gold piping. Worn with a lotus-pink sheer shawl and a cream gauze skirt. Hair in a low cloud bun with pearl peonies and silk flowers, pearl earrings, a fine chain. Set in a spring peony pavilion with soft light through blossoms and dappled shadows, gentle national style, half-body close-up, fine embroidery, high-definition realism.",
    },

    # ===== E. 场景意境组 =====
    {
        "name": "荷塘月色肚兜",
        "cn": "新中式荷塘月色肚兜，兜面为清雅的倒梯形，月白细带挂颈、两侧束带，下摆缀银流苏。兜面为淡青软缎，以银线绣荷塘月色，荷叶亭亭、月光洒波，画面空灵静谧，边缘镶淡青绲边。搭配月白薄纱披帛与白纱裙。发式为素雅低髻，插白玉簪与银步摇，耳坠细银坠，颈戴白玉佩。场景为夏夜荷塘，月光如洗、薄雾轻笼，清冷诗意，半身特写，银线清辉，高清写实。",
        "en": "A new-Chinese-style moonlit-lotus-pond dudou, an elegant inverted-trapezoid panel hung on moon-white thin cords with side bands, the hem finished with silver tassels. The front is pale-cyan soft satin embroidered in silver thread with a moonlit lotus pond, tall lotus leaves and moonlight on the water, an airy tranquil composition, the edges bound in pale-cyan piping. Worn with a moon-white sheer shawl and a white gauze skirt. Hair in an elegant low bun with a white-jade pin and silver hairpin, slim silver earrings, a white-jade pendant. Set at a summer-night lotus pond with washing moonlight and thin mist, a cold poetic mood, half-body close-up, silvery glow, high-definition realism.",
    },
    {
        "name": "竹林清风肚兜",
        "cn": "新中式竹林清风肚兜，兜面为修长的倒梯形，竹青细带挂颈、两侧束带，下摆缀玉流苏。兜面为竹青真丝缎，以墨线绣竹叶与竹节，疏密有致、清雅挺拔，边缘镶深绿绲边。搭配竹青薄纱披帛与月白纱裙。发式为清雅低髻，插竹节玉簪与银钗，耳坠绿玉坠，颈戴玉佩。场景为竹林小径，阳光穿透竹叶、光影斑驳，清风徐来、清雅出尘，半身特写，水墨韵味，高清写实。",
        "en": "A new-Chinese-style bamboo-grove breeze dudou, an elongated inverted-trapezoid panel hung on bamboo-green thin cords with side bands, the hem finished with jade tassels. The front is bamboo-green silk satin embroidered in ink thread with bamboo leaves and stems, spaced with artistic balance, refined and upright, the edges bound in deep-green piping. Worn with a bamboo-green sheer shawl and a moon-white gauze skirt. Hair in a refined low bun with a bamboo-joint jade pin and silver hairpin, green-jade earrings, a jade pendant. Set on a bamboo-grove path with sunlight piercing the leaves and dappled shadows, a clear breeze and refined otherworldliness, half-body close-up, ink-wash charm, high-definition realism.",
    },
    {
        "name": "雪映红梅肚兜",
        "cn": "新中式雪映红梅肚兜，兜面为圆润的桃形，红绳挂颈、两侧束带，下摆缀白狐毛与红流苏。兜面为正红缎地，以金线与彩线绣红梅傲雪，枝干遒劲、红花似火，积雪压枝，边缘镶白色绲边。搭配红色绣花披帛与月白纱裙。发式为高盘髻，满插红梅与金凤，垂红流苏，耳戴红宝金坠，颈佩金璎珞。场景为冬日雪梅园，雪花纷飞、红白相映，清艳傲骨，半身特写，绣工精细，高清写实。",
        "en": "A new-Chinese-style snow-and-red-plum dudou, a rounded peach-shaped panel hung on red cords with side bands, the hem finished with white fur and red tassels. The front is bright-red satin embroidered in gold and coloured threads with red plum defying snow, gnarled branches and fire-like blossoms under snow-laden boughs, the edges bound in white piping. Worn with a red embroidered shawl and a moon-white gauze skirt. Hair in a high coiled bun filled with red plum and gold phoenixes with red tassels, ruby-gold earrings, a gold filigree necklace. Set in a winter snow-plum garden with falling snowflakes and a red-white contrast, delicate and proud, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "水乡蓝印花肚兜",
        "cn": "新中式蓝印花肚兜，兜面为朴素的倒梯形，靛蓝细带挂颈、两侧束带，下摆自然垂落。兜面为蓝白棉布，蓝印花工艺印出缠枝花卉与戏曲人物，蓝白分明、质朴清新，边缘锁边并缀小铃铛。搭配蓝白薄纱披帛与素色裙。发式为简单双髻，簪蓝花布饰与银簪，耳坠银坠，颈戴细绳。场景为江南水乡石桥边，白墙黛瓦、河水映影，清新文艺，半身特写，蓝印花质感，高清写实。",
        "en": "A new-Chinese-style blue-print dudou, a plain inverted-trapezoid panel hung on indigo thin cords with side bands, the hem falling naturally. The front is blue-and-white cotton printed in the blue-dye resist technique with scrolling flowers and opera figures, crisp blue and white, rustic and fresh, the edges overlocked with small bells. Worn with a blue-white sheer shawl and a plain skirt. Hair in simple twin buns with dyed-cloth ornaments and a silver pin, silver earrings, a thin cord necklace. Set by a stone bridge in a Jiangnan waterside town with white walls, dark tiles and reflections in the water, fresh and artistic, half-body close-up, blue-print texture, high-definition realism.",
    },
    {
        "name": "花朝节百花肚兜",
        "cn": "新中式花朝节肚兜，兜面为繁盛的花瓣形，彩织带挂颈、两侧束带，下摆缀花串流苏。兜面为米白缎地，以彩线绣百花争艳，牡丹、芍药、海棠、蔷薇层层绽放，色彩缤纷、花香似闻，边缘镶彩线绲边与珍珠。搭配彩色薄纱披帛与浅色纱裙。发式为高髻，满插各色绢花与珠钗，垂花流苏，耳坠花形坠，颈戴花环。场景为花朝节游园，花海如潮、彩旗招展，明媚热烈，半身特写，繁花似锦，高清写实。",
        "en": "A new-Chinese-style flower-birthday-festival dudou, a flourishing petal-shaped panel hung on multicoloured woven cords with side bands, the hem finished with flower-garland tassels. The front is cream satin embroidered in coloured threads with a hundred blooming flowers — peonies, herbaceous peonies, crabapples and roses in layered bloom, a riot of colour, the edges bound in coloured-thread piping and pearls. Worn with a colourful sheer shawl and a light gauze skirt. Hair in a high bun filled with silk flowers of every colour and pearl pins with floral tassels, flower-shaped earrings, a flower garland. Set at a flower festival garden party with seas of blossoms and colourful banners, bright and festive, half-body close-up, a profusion of flowers, high-definition realism.",
    },
    {
        "name": "月下琉璃肚兜",
        "cn": "新中式月下琉璃肚兜，兜面为梦幻的菱弧形，银细带挂颈、两侧束带，下摆缀琉璃珠流苏。兜面为月白纱缎，缀满琉璃珠片与亮片，月色下流光溢彩、如星河倾泻，边缘镶银线绲边。搭配月白薄纱披帛与银纱裙。发式为高髻，插银冠与水晶步摇，垂琉璃流苏，耳坠琉璃坠，颈戴水晶链。场景为月夜庭院或水榭，月光与琉璃交辉，梦幻唯美，半身特写，流光溢彩，高清写实。",
        "en": "A new-Chinese-style moonlit-glass dudou, a dreamy lozenge-arc panel hung on silver thin cords with side bands, the hem finished with glass-bead tassels. The front is moon-white gauze satin covered in glass beads and sequins, iridescent under the moonlight like a spilled galaxy, the edges bound in silver-thread piping. Worn with a moon-white sheer shawl and a silver gauze skirt. Hair in a high bun with a silver crown and crystal hairpin with glass tassels, glass earrings, a crystal necklace. Set in a moonlit courtyard or waterside pavilion with moonlight and glass glints interplaying, dreamy and beautiful, half-body close-up, iridescent brilliance, high-definition realism.",
    },
    {
        "name": "温泉雾气肚兜",
        "cn": "新中式温泉雾气肚兜写真，兜面为贴身的倒梯形，细缎带挂颈、两侧松系，下摆自然垂落。兜面为藕粉真丝缎，以金线绣简洁缠枝，缎面柔滑、水汽氤氲，边缘镶细金绦。搭配薄纱披帛与高腰纱裙。发式为慵懒湿发低鬟，簪珍珠与绢花，耳坠水滴珍珠，颈戴细链。场景为中式温泉汤池或雾气回廊，白雾缭绕、暖调柔光，慵懒妩媚、玉骨冰肌，浅景深，暖白柔调，半身特写，缎面水光质感，高清写实。",
        "en": "A new-Chinese-style hot-spring mist dudou portrait, a close-fitting inverted-trapezoid panel hung on thin satin cords loosely tied at the sides, the hem falling naturally. The front is lotus-pink silk satin embroidered in gold thread with simple scrolling vines, a silky surface wreathed in vapour, the edges bound in fine gold braid. Worn with a sheer shawl and a high-waisted gauze skirt. Hair in a languid damp low chignon with pearls and silk flowers, teardrop pearl earrings, a fine chain. Set in a Chinese hot-spring pool or a misty corridor with curling white steam and warm soft light, languorous and alluring, jade-like skin, shallow depth of field, warm-white soft tones, half-body close-up, satin sheen with moisture, high-definition realism.",
    },
    {
        "name": "屏风仕女肚兜",
        "cn": "新中式屏风仕女肚兜写真，兜面为典雅的倒梯形，素色细带挂颈、两侧束带，下摆缀珍珠流苏。兜面为月白软缎，以彩线绣仕女人物与团花，画意十足，边缘镶淡金绲边。搭配月白薄纱披帛与素雅纱裙。发式为古典高髻，插玉簪与步摇，耳坠珍珠坠，颈戴玉佩。场景为中式屏风前，屏风绘山水仕女，柔光斜射、古典雅致，如画中人，半身特写，画意韵味，高清写实。",
        "en": "A new-Chinese-style screen-and-lady dudou portrait, an elegant inverted-trapezoid panel hung on plain thin cords with side bands, the hem finished with pearl tassels. The front is moon-white soft satin embroidered in coloured threads with a lady figure and roundels, thoroughly painterly, the edges bound in pale-gold piping. Worn with a moon-white sheer shawl and a plain elegant gauze skirt. Hair in a classical high bun with a jade pin and hairpin, pearl earrings, a jade pendant. Set before a Chinese folding screen painted with landscapes and ladies with slanting soft light, classical and refined, like a figure in a painting, half-body close-up, painterly charm, high-definition realism.",
    },

    # ===== F. 节令主题组 =====
    {
        "name": "端午艾虎五毒肚兜",
        "cn": "新中式端午五毒肚兜，兜面为传统的倒梯形，五彩绳挂颈、两侧束带，下摆缀彩流苏。兜面为鹅黄缎地，以彩线绣艾草、虎头与五毒纹（蛇蝎蜈蚣壁虎蟾蜍），寓意驱邪避毒、平安吉祥，边缘镶五彩绲边。搭配鹅黄薄纱披帛与浅色纱裙。发式为双髻，簪艾草与五彩绳饰，耳坠彩坠，颈戴五彩绳。场景为端午庭院，艾草菖蒲与香囊，暖阳柔光，民俗喜庆，半身特写，绣工精细，高清写实。",
        "en": "A new-Chinese-style Dragon-Boat-Festival five-poison dudou, a traditional inverted-trapezoid panel hung on five-colour cords with side bands, the hem finished with colourful tassels. The front is goose-yellow satin embroidered in coloured threads with mugwort, a tiger head and the five poisonous creatures (snake, scorpion, centipede, gecko, toad), symbolising warding off evil and safety, the edges bound in five-colour piping. Worn with a goose-yellow sheer shawl and a light gauze skirt. Hair in twin buns with mugwort and five-colour-cord ornaments, colourful earrings, a five-colour cord necklace. Set in a Dragon-Boat-Festival courtyard with mugwort, calamus and sachets under warm soft sunlight, folkloric and festive, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "七夕鹊桥肚兜",
        "cn": "新中式七夕鹊桥肚兜，兜面为浪漫的菱弧形，银蓝细带挂颈、两侧束带，下摆缀星点流苏。兜面为靛蓝缎地，以银线绣鹊桥相会，喜鹊搭桥、牛郎织女于星河相聚，星光点点，边缘镶银线绲边与珍珠。搭配靛蓝薄纱披帛与月白纱裙。发式为高髻，插银簪与鹊形金饰，垂星光流苏，耳坠星钻坠，颈戴银链。场景为七夕夜空，银河璀璨、鹊桥隐现，浪漫唯美，半身特写，银线星光，高清写实。",
        "en": "A new-Chinese-style Qixi magpie-bridge dudou, a romantic lozenge-arc panel hung on silver-blue thin cords with side bands, the hem finished with star-point tassels. The front is indigo satin embroidered in silver thread with the magpie-bridge rendezvous, magpies forming a bridge for the cowherd and weaver girl to meet among the stars, starlight twinkling, the edges bound in silver-thread piping and pearls. Worn with an indigo sheer shawl and a moon-white gauze skirt. Hair in a high bun with a silver pin and magpie-shaped gold ornaments with starlit tassels, star-diamond earrings, a silver chain. Set under a Qixi night sky with a brilliant Milky Way and a faint magpie bridge, romantic and beautiful, half-body close-up, silvery starlight, high-definition realism.",
    },
    {
        "name": "中秋玉兔肚兜",
        "cn": "新中式中秋玉兔肚兜，兜面为圆润的月形，月白细带挂颈、两侧束带，下摆缀银流苏。兜面为月白缎地，以银线与彩线绣玉兔捣药与桂树圆月，玉兔乖巧、桂香浮动，寓意团圆美满，边缘镶淡金绲边。搭配月白薄纱披帛与浅金纱裙。发式为高髻，插玉兔金饰与桂花，垂银流苏，耳坠玉兔坠，颈戴白玉佩。场景为中秋月夜，圆月高悬、桂影婆娑，温馨团圆，半身特写，绣工细腻，高清写实。",
        "en": "A new-Chinese-style Mid-Autumn jade-rabbit dudou, the panel cut as a full moon, hung on moon-white thin cords with side bands, the hem finished with silver tassels. The front is moon-white satin embroidered in silver and coloured threads with a jade rabbit pounding medicine beneath an osmanthus tree and full moon, the rabbit adorable and osmanthus fragrance drifting, symbolising reunion, the edges bound in pale-gold piping. Worn with a moon-white sheer shawl and a light-gold gauze skirt. Hair in a high bun with jade-rabbit gold ornaments and osmanthus with silver tassels, jade-rabbit earrings, a white-jade pendant. Set on a Mid-Autumn moonlit night with a high full moon and swaying osmanthus shadows, warm and reunited, half-body close-up, fine embroidery, high-definition realism.",
    },
    {
        "name": "上元灯节肚兜",
        "cn": "新中式上元灯节肚兜，兜面为华美的倒梯形，红金织带挂颈、两侧束带，下摆缀灯彩流苏。兜面为正红缎地，以金线绣花灯与灯谜，各式宫灯、走马灯流光溢彩，边缘镶金绦与珍珠。搭配红色织锦披帛与马面裙。发式为高髻，满插金凤与珠花，垂红灯流苏，耳戴红宝金坠，颈佩金璎珞。场景为上元灯节夜市，花灯如海、火树银花，热闹绚烂，半身特写，流光溢彩，高清写实。",
        "en": "A new-Chinese-style Lantern-Festival dudou, a resplendent inverted-trapezoid panel hung on red-gold woven cords with side bands, the hem finished with lantern-coloured tassels. The front is bright-red satin embroidered in gold thread with lanterns and riddles, palace lanterns and revolving lanterns aglow, the edges bound in gold braid and pearls. Worn with a red brocade shawl and a horse-face skirt. Hair in a high bun filled with gold phoenixes and pearl flowers with red-lantern tassels, ruby-gold earrings, a gold filigree necklace. Set at a Lantern-Festival night market with a sea of lanterns and dazzling fireworks, lively and brilliant, half-body close-up, iridescent glow, high-definition realism.",
    },
]

# ---- 校验冲突 ----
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

seen = set()
for it in NEW:
    assert it["name"] not in used, "款名冲突: " + it["name"] + " -> " + str(used.get(it["name"]))
    assert it["name"] not in seen, "本次重复: " + it["name"]
    seen.add(it["name"])
    assert not re.findall(r"[A-Za-z]", it["cn"]), "cn混入英文: " + it["name"] + " " + str(re.findall(r"[A-Za-z]", it["cn"])[:8])
    assert not re.findall(r"[\u4e00-\u9fff]", it["en"]), "en混入中文: " + it["name"] + " " + str(re.findall(r"[\u4e00-\u9fff]", it["en"])[:8])

cat = d["elements"]["古风肚兜抹胸"]
existing = {it["name"] for it in cat["items"]}
added = 0
for it in NEW:
    if it["name"] in existing:
        continue
    cat["items"].append(it)
    added += 1

NEW_ALIASES = ["方胜形", "心形肚兜", "花瓣形", "交叉挂脖", "单肩斜带", "抹胸式", "香云纱", "苏绣", "缂丝", "蕾丝镂空", "扎染", "金丝绒", "欧根纱", "海水江崖", "麒麟送子", "鸳鸯戏水", "锦鲤", "宝相花", "孔雀开屏", "四君子", "如意纹", "团寿", "葫芦", "仙鹤", "葡萄", "鹅黄", "茄紫", "孔雀绿", "描金", "墨黑", "荷塘月色", "竹林清风", "雪映红梅", "蓝印花", "花朝节", "月下琉璃", "温泉", "屏风仕女", "五毒", "七夕", "鹊桥", "玉兔", "上元灯节", "花灯"]
for a in NEW_ALIASES:
    assert a not in used, "别名冲突: " + a + " -> " + str(used.get(a))
    if a not in cat["aliases"]:
        cat["aliases"].append(a)

d["version"] = "4.8"
json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("新增款数:", added, "| 肚兜总款数:", len(cat["items"]))
print("版本:", d["version"])
print("新增别名数:", len(NEW_ALIASES))
print("全部校验通过: 款名零冲突 / cn纯中文 / en纯英文 / 别名零冲突（仅写 G 盘）")
