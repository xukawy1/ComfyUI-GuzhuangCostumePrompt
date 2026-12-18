# 多人场景提示词模块（v4.5）

> 对应 ComfyUI 节点「古装多人场景提示词（多人）」(GuzhuangGroupPrompt)。
> 1-6 人同框，每人独立设置角色预设/专属关键词/服饰元素，角色之间用衔接动作连接，可指定或随机（种子可复现）。

## 构图库（7 种）

| 构图 | 中文 | English |
|---|---|---|
| 双人对称中景 | 双人对称构图，两人分列画面左右、构图均衡，中景展示半身与互动 | symmetrical two-person composition, figures placed left and right in balance, a medium shot showing half bodies and interaction |
| 双人前后错落 | 双人前后错落站位，一前一后有景深层次，前景人物清晰、后景人物虚化 | staggered front-back placement with depth, one figure ahead and one behind, the foreground sharp and the background softly blurred |
| 三人品字形 | 三人品字形构图，一人居中靠前、两人分列后方左右，主次分明层次丰富 | three-person pyramid composition, one figure centred forward and two flanking behind, clear hierarchy and rich layers |
| 多人扇形展开 | 多人扇形展开构图，人物依次排开、错落有致，群像气势恢宏 | fan-shaped group composition, figures arranged in sequence with varied spacing, a majestic group portrait |
| 对坐近景 | 两人对坐近景构图，隔着案几相望，焦点集中在面部神情与手部动作 | close composition of two seated facing each other across a table, focus on facial expressions and hand gestures |
| 并肩全身 | 双人并肩全身构图，从头到脚完整展示两人服饰与身姿，衣袂飘逸 | full-body side-by-side composition showing both figures head to toe, complete costumes and flowing sleeves |
| 主从构图 | 主从构图，主角居中突出、配角环绕呼应，主次有序氛围和谐 | hierarchical composition with the lead figure centred prominent and supporting figures arranging around, orderly and harmonious |

## 衔接动作库（16 种）

| 动作 | 中文 | English |
|---|---|---|
| 并肩而立 | 两人并肩而立、肩膀轻贴，目光同向望向远方，姿态自然放松 | standing side by side with shoulders lightly touching, gazing into the same distance, natural and relaxed |
| 十指相扣 | 两人十指相扣、手牵手，指节交缠紧扣，亲密依偎 | interlacing fingers and holding hands tightly, fingers entwined, intimately close |
| 回眸对望 | 一人回眸、一人凝望，四目相对含情脉脉，氛围暧昧 | one glancing back while the other gazes on, eyes meeting with affection, an intimate atmosphere |
| 执手同行 | 两人执手缓步同行，衣袂随风轻扬，背影缱绻 | walking slowly hand in hand, sleeves fluttering in the wind, a tender trailing figure |
| 相倚而坐 | 两人相倚而坐，头轻靠肩，神态安然惬意 | sitting leaning against each other, head resting lightly on the shoulder, calm and content |
| 共撑一伞 | 两人共撑一把油纸伞，身体微微靠拢，雨中缱绻 | sharing a single oil-paper umbrella, bodies drawn slightly closer, tender in the rain |
| 对坐抚琴 | 一人抚琴、一人静听，对坐案前，琴音袅袅意境悠远 | one playing the guqin while the other listens, seated opposite at a table, music lingering |
| 递花浅笑 | 一人递出一枝花、一人含笑接过，动作温柔含情 | one offering a flower while the other receives it with a smile, a gentle affectionate gesture |
| 以扇遮面 | 一人以团扇半遮面、一人侧首含笑窥视，含蓄俏皮 | one half-hiding behind a round fan while the other peeks with a smile, reserved and playful |
| 衣袖相牵 | 两人衣袖轻轻相牵，广袖交叠，姿态飘逸 | sleeves lightly touching and joined, wide sleeves overlapping, a flowing graceful pose |
| 背靠背立 | 两人背靠背而立，各自远眺，默契十足气场相合 | standing back to back each gazing afar, tacit understanding and matched presence |
| 搀扶同行 | 一人搀扶另一人手臂，缓步而行，关怀备至 | one supporting the other's arm, walking slowly, attentive and caring |
| 举杯对饮 | 两人举杯对饮、相视一笑，觥筹交错气氛融融 | raising cups in a toast and smiling at each other, a warm convivial atmosphere |
| 主仆随行 | 一人前行、一人稍后随行，主仆有别、仪态庄重 | one leading while the other follows a step behind, a distinct hierarchy and dignified bearing |
| 共舞旋转 | 两人执手共舞、衣袂旋转飞扬，舞姿轻盈灵动 | holding hands and dancing together, sleeves spinning and flying, a light graceful dance |
| 回身牵衣 | 一人回身、一人牵住衣袖，欲行又止情意绵绵 | one turning back while the other holds the hem, about to leave yet lingering affectionately |

## 用法

- 画布搜索框输入「古装」添加「古装多人场景提示词（多人）」节点。
- 标签页：`场景`（人数/风格/景别/构图/衔接动作/种子/布光）、`人物1..N`（每人预设/关键词/服饰）、`追加`、`预览`。
- 每个人的「服饰」框可填元素分类或具体款名，如 `光影氛围 丁达尔光穿林`、`古风发饰 点翠嵌宝发梳`、`日常丝袜 肉色超薄连裤袜`、`现代短裙 高腰梯形短裙`。
- 衔接动作选「随机（按种子）」并固定种子可复现同一组动作；选「无（各自独立）」则不加衔接句。
- 输出「正向提示词（中文）/（英文）/负向提示词」可直接外接图像/视频生成的文本编码器。
- 后端接口：POST `/guzhuang/group-preview`（前端实时预览用）；元数据见 `/guzhuang/meta` 的 group_* 字段。
