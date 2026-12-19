// 古装提示词节点前端扩展 v11.8 —— 换角色强制重置预览框/服饰元素/元素分类残留，杜绝黑丝等全局元素串到每个古装角色；保留 v11.7 元素分类默认未选择；保留 v11.6 换角色/旧工作流提示词串角色修复：后端返回 info.manual_stale 标记预览框文本是否属于别的角色/时代，前端检测到此标记即强制丢弃旧文本、回填当前角色正文并解锁，写回下游 prompt 也随之为当前角色。保留 v11.5 脸预设归位 / v11.4 跳动修复 / v11.3 换角色实时更新。
// v11.4 —— FIX 提示词预览疯狂跳动：新版 ComfyUI DOMWidget.value 赋值会触发 callback，syncKeyword 回填→callback→schedule→refresh 无限循环(5秒200+请求)；加 setSilent 静默写入，程序化回填不再触发回调链。
//   v10.0 是整个标签面板一起滚(把分类标签/关键词也带走)，用户要求滚动只作用于款式区。
//   实现：款式列表(cascade 的 sub)统一包进 .gz-style-scroll 容器(固定高度+overflow-y:auto)，
//         panel 不再整体滚动、按内容实测撑开节点(款式区封顶 STYLE_SCROLL_H 所以高度有限)。
//   保留 v10.0 的 wheel 拦截/rAF 写回对抗 LiteGraph 每帧清零 scrollTop；命中目标改为鼠标所在的款式区。
//   保留 v9.6 关键词置顶 / v9.5 pointerdown 点击修复 / v9.3 高亮+chip。
// 三个独立节点（画布搜索框输入「古装」即可添加）：
//   1) GuzhuangCostumePrompt  古装服饰提示词（图片）
//   2) GuzhuangVideoPrompt    古装视频提示词（视频）
//   3) GuzhuangGroupPrompt    古装多人场景提示词（多人）
// v7.2 核心：标签不再常驻占位置。节点里每个分类显示一行「▶ 分类名」标题；
//   点某分类标题只展开该分类的候选标签（一排几个、CSS flex-wrap 自动多排），其他分类不受影响；再点收起。
//   点标签写回对应控件并实时刷新提示词，选中项高亮。
//   用 addDOMWidget 实现（serialize=false，不写入工作流；原生控件全部保留）。
import { app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";

const CLASS_PHOTO = "GuzhuangCostumePrompt";
const CLASS_VIDEO = "GuzhuangVideoPrompt";
const CLASS_GROUP = "GuzhuangGroupPrompt";

const AUTO = "自动（按关键词匹配）";
const CAM_AUTO = "自动（按模板）";
const ELEMENT_AUTO = "未选择";
const ANGLE_AUTO = "自动（不指定）";  // v11.9 拍摄角度默认项
const LINK_AUTO = "随机（按种子）";
const LAYOUT_AUTO = "自动（按人数）";
const GROUP_MAX = 16;  // v7.2：人数上限 6->16
const PREVIEW_MIN_H = 130;
const PREVIEW_BOOT_H = 230;
// v11.0：只有「款式列表」单独滚动——固定可视高度，款式超出时在款式区内滚动；上方标签区固定不动。
const STYLE_SCROLL_H = 260;
// v10.0 遗留：面板可视高度兜底值（未实测时用）。v11.0 节点高度按内容实测，款式区封顶所以总高有限。
const WALL_VIEW_H = 420;

// ================= 标签墙分组定义（每个参数一组，候选值取自该控件 options.values） =================
// 每个条目：{ title: 分组标题, widget: 对应控件名 }
function wallGroups(cls, node) {
  if (cls === CLASS_PHOTO) {
    return [
      { title: "时代分类", widget: "时代分类" },
      { title: "预设角色", widget: "预设角色" },
      { title: "风格", widget: "风格" },
      { title: "景别", widget: "景别" },
      // v11.9：拍摄角度标签墙分组（正面/左右侧/俯拍/仰拍/过肩等）
      { title: "拍摄角度", widget: "拍摄角度" },
      { title: "布光", widget: "布光" },
      { title: "脸型", widget: "脸型" },
      { title: "输出语言", widget: "输出语言" },
      { title: "元素分类", widget: "元素分类" },
      { title: "组合模式", widget: "组合模式" },
    ];
  }
  if (cls === CLASS_VIDEO) {
    return [
      { title: "视频模板", widget: "视频模板" },
      { title: "运镜", widget: "运镜" },
      // v11.9：拍摄角度标签墙分组（视频人物/机位朝向基底）
      { title: "拍摄角度", widget: "拍摄角度" },
      { title: "视频动作", widget: "视频动作" },
      { title: "视频时长", widget: "视频时长" },
      { title: "预设角色", widget: "预设角色" },
      { title: "时代分类", widget: "时代分类" },
      { title: "布光", widget: "布光" },
      { title: "输出语言", widget: "输出语言" },
      // v9.2：与图片节点一致，视频也能按「元素分类」展开该类款式并多选写回「服饰元素」。
      //   视频节点无独立"元素分类"控件，分类名在 renderWall 里从 /guzhuang/meta 取。
      { title: "元素分类", widget: "元素分类" },
    ];
  }
  var cw = findWidget(node, "画面人数");
  var count = cw ? (parseInt(cw.value, 10) || 2) : 2;
  count = Math.max(1, Math.min(GROUP_MAX, count));
  var defs = [
    { title: "构图", widget: "构图" },
    { title: "衔接动作", widget: "衔接动作" },
    { title: "风格", widget: "风格" },
    { title: "景别", widget: "景别" },
    // v11.9：拍摄角度标签墙分组（作用于整幅画面的机位/视角）
    { title: "拍摄角度", widget: "拍摄角度" },
    { title: "布光", widget: "布光" },
    { title: "输出语言", widget: "输出语言" },
    { title: "背景融合", widget: "背景融合" },
  ];
  for (var i = 1; i <= count; i++) {
    defs.push({ title: "人物" + i + "·预设", widget: "人物" + i + "·预设" });
  }
  return defs;
}

// ================= 通用工具 =================
function findWidget(node, name) {
  var ws = node.widgets || [];
  for (var i = 0; i < ws.length; i++) {
    if (ws[i] && ws[i].name === name) return ws[i];
  }
  return null;
}
// v11.4：新版 ComfyUI 的 DOMWidgetImpl.value 是 accessor，赋值会同步触发 widget.callback。
//   程序化回填(关键词/预览框等)必须静默写入，否则 callback→schedule→refresh→回填 无限循环
//   （表现为提示词预览疯狂跳动、5秒200+次 preview 请求）。此 helper 用 st._silent 计数包裹赋值，
//   callback 包装检测到 _silent>0 时跳过 schedule/onPreviewInput 逻辑。用户真实操作不经过此 helper。
function setSilent(node, w, v) {
  if (!w) return;
  var st = node && node._gz47;
  if (!st) { try { w.value = v; } catch (e) {} return; }
  st._silent = (st._silent || 0) + 1;
  try { w.value = v; } catch (e) {}
  st._silent = Math.max(0, (st._silent || 1) - 1);
}
function val(node, name, dflt) {
  var w = findWidget(node, name);
  return w ? (w.value == null ? dflt : w.value) : dflt;
}
var _metaCache = null;
async function getMeta() {
  if (_metaCache) return _metaCache;
  try {
    var r = await api.fetchApi("/guzhuang/meta");
    if (r.ok) _metaCache = await r.json();
  } catch (e) {}
  return _metaCache;
}
function comboValues(w) {
  if (!w) return [];
  var vals = [];
  try {
    if (w.options && Array.isArray(w.options.values)) vals = w.options.values.slice();
    else if (Array.isArray(w.values)) vals = w.values.slice();
  } catch (e) {}
  // v11.1：去重——后端 camera_mods 已含「自动（按模板）」+ 手动前置导致运镜出现两个自动标签；
  //   前端兜底去重，Ctrl+F5 即刻生效（无需重启后端），保留首次出现顺序。
  var seen = {}, out = [];
  for (var i = 0; i < vals.length; i++) {
    var k = String(vals[i]);
    if (seen[k]) continue;
    seen[k] = 1; out.push(vals[i]);
  }
  return out;
}
function setComboValues(w, list) {
  if (!w || !list) return;
  try {
    if (w.options) w.options.values = list;
    if (Array.isArray(w.values)) w.values = list;
  } catch (e) {}
}

// ===== v11.10：COMBO 合法值清洗（修复新版 ComfyUI "Value not in list: ''"）=====
// 新版 ComfyUI(0.49+)会在出图前严格校验 COMBO 控件的当前值必须在选项列表内。
// 标签墙"取消选择/一键清空/删chip"曾把 COMBO 写成空串 ""，或旧工作流残留空串，
// 导致 validate_prompt 失败 → "Output will be ignored" → 节点根本不执行
// （表现为：选了拍摄角度/服饰元素却毫无反应）。这里统一回填为合法默认值。
var COMBO_DEFAULTS = {
  "时代分类": "全部时代",
  "预设角色": "自动（按关键词匹配）",
  "脸型": "自动",
  "风格": "AI写实电影感（抖音爆款）",
  "景别": "半身特写",
  "细节程度": "详细",
  "布光": "自动（不指定）",
  "输出语言": "中英双语",
  "元素分类": "未选择",
  "组合模式": "多类融合（每类一款）",
  "拍摄角度": "自动（不指定）",
  "视频模板": "自动（按关键词匹配）",
  "运镜": "自动（按模板）",
  "视频动作": "无",
  "视频时长": "8 秒",
  "构图": "自动（按人数）",
  "衔接动作": "随机（按种子）",
  "背景融合": "自动（双人以上启用）"
};
// 取一个 COMBO 控件的合法默认值；非 COMBO（STRING/INT）返回 null。
function comboDefault(w) {
  if (!w) return null;
  var vals = comboValues(w);
  if (!vals.length) return null;                 // 没有选项列表 = 非 COMBO，不处理
  var name = String(w.name || "");
  var d = COMBO_DEFAULTS[name];
  if (!d && /^人物\d+·预设$/.test(name)) d = "自动（按关键词匹配）";
  if (d != null && vals.indexOf(d) >= 0) return d;  // 官方默认在列表里，用它
  // 兜底：列表里第一个非空项（保证一定是合法值）
  for (var i = 0; i < vals.length; i++) {
    if (String(vals[i]) !== "") return vals[i];
  }
  return null;
}
// 扫描节点所有 COMBO：空串/不在列表里的值 → 静默回填合法默认。
// 用 setSilent 避免触发 callback 引起 refresh 死循环。
function sanitizeCombos(node) {
  var ws = node.widgets || [];
  for (var i = 0; i < ws.length; i++) {
    var w = ws[i];
    if (!w || w.name === "__标签墙__") continue;
    var vals = comboValues(w);
    if (!vals.length) continue;
    var cur = w.value == null ? "" : String(w.value);
    var ok = false;
    for (var j = 0; j < vals.length; j++) {
      if (String(vals[j]) === cur) { ok = true; break; }
    }
    if (!ok) {
      var d = comboDefault(w);
      if (d != null) setSilent(node, w, d);
    }
  }
}
// v11.8：换预设角色时强制清空"上一个角色遗留"的状态——
//   预览框手改文本、服饰元素文本、元素分类（如残留的"暗黑丝袜"）。
//   否则后端会把这些全局元素/旧文本继续套到新角色上，导致所有角色同款。
function resetPreviewForRole(node, st) {
  var pw = findWidget(node, st.previewName);
  if (pw) setSilent(node, pw, "");
  st.userEdited = false;
  // 图片/视频：清空服饰元素文本 + 元素分类重置为未选择
  var ew = findWidget(node, "服饰元素");
  if (ew) setSilent(node, ew, "");
  var cw = findWidget(node, "元素分类");
  if (cw) setSilent(node, cw, ELEMENT_AUTO);
  if (st.multiSel) st.multiSel["top|元素分类"] = [];
  // 多人：清掉每个人的服饰残留
  if (st.cls === CLASS_GROUP) {
    for (var i = 1; i <= 6; i++) {
      var fw = findWidget(node, "人物" + i + "·服饰");
      if (fw) setSilent(node, fw, "");
      if (st.multiSel) st.multiSel["p" + i + "|元素分类"] = [];
    }
  }
}
async function syncPresetListByEra(node) {
  var meta = await getMeta();
  if (!meta) return;
  var ew = findWidget(node, "时代分类");
  var pw = findWidget(node, "预设角色");
  if (!ew || !pw) return;
  // v9.2：预设候选始终保持全量，绝不按时代裁剪。
  //   旧逻辑把"预设角色"缩到当前时代（古装仅21款/全库81款），选预设还会反推时代并锁死列表，
  //   导致单人/视频预设标签比多人"人物N·预设"少一大截。时代分类只作为提示词参数，不再缩减候选。
  var all = (meta.presets_by_era && meta.presets_by_era[meta.era_auto || "全部时代"]) || null;
  if (all) setComboValues(pw, [meta.auto_preset || AUTO].concat(all));
}
async function syncEraFromPreset(node) {
  var meta = await getMeta();
  if (!meta) return;
  var ew = findWidget(node, "时代分类");
  var pw = findWidget(node, "预设角色");
  if (!ew || !pw) return;
  var pv = pw.value;
  if (pv && meta.preset_era && meta.preset_era[pv] && ew.value !== meta.preset_era[pv]) {
    setSilent(node, ew, meta.preset_era[pv]);
  }
  await syncPresetListByEra(node);
}
function getLink(graph, id) {
  if (!graph || !graph.links) return null;
  if (typeof graph.links.get === "function") return graph.links.get(id);
  return graph.links[id];
}
function syncTarget(graph, node, outIndex, text) {
  if (!graph || !text) return;
  try {
    var out = node.outputs && node.outputs[outIndex];
    var ids = (out && out.links) || [];
    for (var k = 0; k < ids.length; k++) {
      var link = getLink(graph, ids[k]);
      if (!link) continue;
      var target = graph.getNodeById(link.target_id);
      if (!target) continue;
      var slot = (target.inputs || [])[link.target_slot];
      var wname = (slot && slot.widget && slot.widget.name) || (slot && slot.name);
      if (!wname) continue;
      var ws = target.widgets || [];
      for (var j = 0; j < ws.length; j++) {
        if (ws[j] && ws[j].name === wname && ws[j].value !== text) {
          ws[j].value = text;
          target.setDirtyCanvas && target.setDirtyCanvas(true, true);
        }
      }
    }
  } catch (e) {}
}
function makeGrowable(pw) {
  if (!pw) return;
  try {
    pw.computeSize = undefined;
    pw.computeLayoutSize = function () {
      // v8.2：预览框最多 360px，超出后内部滚动；避免长提示词把节点无限拉长。
      return { minHeight: PREVIEW_MIN_H, maxHeight: 360, minWidth: 0 };
    };
    pw.computedHeight = undefined;
    var tune = function () {
      var els = [pw.element, pw.inputEl && pw.inputEl.inputEl];
      for (var i = 0; i < els.length; i++) {
        var el = els[i];
        if (!el || !el.style) continue;
        el.style.overflowY = "auto";
        el.style.overflowX = "hidden";
        el.style.resize = "none";
        el.style.whiteSpace = "pre-wrap";
        el.style.maxHeight = "none";
      }
    };
    tune();
    setTimeout(tune, 200);
    setTimeout(tune, 800);
  } catch (e) {}
}

// ================= 参数收集 =================
function collectPhoto(node) {
  return {
    关键词: val(node, "关键词", ""),
    时代分类: val(node, "时代分类", "全部时代"),
    预设角色: val(node, "预设角色", AUTO),
    脸型: val(node, "脸型", "自动"),
    风格: val(node, "风格", "AI写实电影感（抖音爆款）"),
    景别: val(node, "景别", "半身特写"),
    细节程度: val(node, "细节程度", "详细"),
    布光: val(node, "布光", "自动（不指定）"),
    输出语言: val(node, "输出语言", "中英双语"),
    服饰元素: val(node, "服饰元素", ""),
    元素分类: val(node, "元素分类", ELEMENT_AUTO),
    组合模式: val(node, "组合模式", "多类融合（每类一款）"),
    随机数量: val(node, "随机数量", 3),
    随机种子: val(node, "随机种子", 0),
    拍摄角度: val(node, "拍摄角度", ANGLE_AUTO),
    追加中文: val(node, "追加中文", ""),
    追加英文: val(node, "追加英文", ""),
    追加负面词: val(node, "追加负面词", ""),
    "提示词预览（可修改）": "",
  };
}
function collectVideo(node) {
  return {
    关键词: val(node, "关键词", ""),
    视频模板: val(node, "视频模板", AUTO),
    运镜: val(node, "运镜", CAM_AUTO),
    视频动作: val(node, "视频动作", "无"),
    视频时长: val(node, "视频时长", "8 秒"),
    预设角色: val(node, "预设角色", AUTO),
    时代分类: val(node, "时代分类", "全部时代"),
    脸型: val(node, "脸型", "自动"),
    布光: val(node, "布光", "自动（不指定）"),
    服饰元素: val(node, "服饰元素", ""),
    输出语言: val(node, "输出语言", "中英双语"),
    视频追加词: val(node, "视频追加词", ""),
    视频负面词: val(node, "视频负面词", ""),
    拍摄角度: val(node, "拍摄角度", ANGLE_AUTO),
    视频输出: AUTO,
    "提示词预览（可修改）": "",
  };
}
function collectGroup(node) {
  var body = {
    画面人数: val(node, "画面人数", 2),
    场景关键词: val(node, "场景关键词", ""),
    风格: val(node, "风格", "AI写实电影感（抖音爆款）"),
    景别: val(node, "景别", "全身"),
    构图: val(node, "构图", LAYOUT_AUTO),
    衔接动作: val(node, "衔接动作", LINK_AUTO),
    衔接种子: val(node, "衔接种子", 0),
    布光: val(node, "布光", "自动（不指定）"),
    细节程度: val(node, "细节程度", "详细"),
    输出语言: val(node, "输出语言", "中英双语"),
    背景融合: val(node, "背景融合", "自动（双人以上启用）"),
    拍摄角度: val(node, "拍摄角度", ANGLE_AUTO),
    追加中文: val(node, "追加中文", ""),
    追加英文: val(node, "追加英文", ""),
    追加负面词: val(node, "追加负面词", ""),
    "多人场景预览（可修改）": "",
  };
  for (var i = 1; i <= GROUP_MAX; i++) {
    body["人物" + i + "·预设"] = val(node, "人物" + i + "·预设", AUTO);
    body["人物" + i + "·关键词"] = val(node, "人物" + i + "·关键词", "");
    body["人物" + i + "·服饰"] = val(node, "人物" + i + "·服饰", "");
  }
  return body;
}

// ================= 标签墙：一排几个、自动换行分好多排 =================
function css(el) {
  el.style.boxSizing = "border-box";
  el.style.width = "100%";
}
function makeWallElement(st) {
  var root = document.createElement("div");
  css(root);
  root.className = "gz-tagwall";
  root.style.fontFamily = "sans-serif";
  root.style.userSelect = "none";
  root.style.padding = "2px 2px 4px 2px";
  root.style.overflow = "hidden"; // v11.0：滚动交给内部款式区(.gz-style-scroll)，根节点不溢出
  root.style.maxWidth = "100%";
  // ===== v9.5 关键修复：真实鼠标"点不动" =====
  // 根因：LiteGraph 画布在 mousedown 阶段就把 DOM 控件区域判定为"拖动节点"。
  //   真人点鼠标必有 1~3px 抖动，画布认为是拖动 → 吞掉后续 click → 按钮看似点不动。
  //   程序化 click 无抖动所以能通过，这解释了"自动化能点、真人点不动"。
  // 修复：在 pointerdown（按下瞬间，早于画布判定）直接触发该按钮的 onclick，
  //   并把 onclick 换空防止 click 再次触发（否则展开又收起=没反应）；
  //   同时在 pointerdown/mousedown 的捕获阶段阻止冒泡到画布。
  // 统一在根节点委托，覆盖所有分类按钮/标签/款式/×删除/人数±/人物卡片，不动各处业务逻辑。
  function _gzClickTarget(el) {
    while (el && el !== root) {
      if (typeof el.onclick === "function") return el;
      el = el.parentElement;
    }
    return null;
  }
  try {
    root.addEventListener("pointerdown", function (e) {
      var t = _gzClickTarget(e.target);
      if (!t) return; // 输入框/文本域等不走这里，保留原生拖动选择
      try { e.preventDefault(); } catch (_) {}
      try { e.stopPropagation(); } catch (_) {}
      var oc = t.onclick;
      t.onclick = function (ev) { try { ev.preventDefault(); ev.stopPropagation(); } catch (_) {} };
      try { oc(e); } catch (err) { console.error("[古装提示词] 点击处理异常", err); }
    }, true);
    root.addEventListener("mousedown", function (e) {
      if (_gzClickTarget(e.target)) { try { e.stopPropagation(); } catch (_) {} }
    }, true);
    root.addEventListener("click", function (e) {
      if (_gzClickTarget(e.target)) { try { e.stopPropagation(); } catch (_) {} }
    }, true);
    // v11.0：滚轮只作用于鼠标所在的「款式区」(.gz-style-scroll)，不再滚动整个面板、不带动上方标签。
    //   实测：LiteGraph 在 canvas 上捕获 wheel 后 stopPropagation，DOM widget 的 root 收不到 wheel；
    //   但 document 捕获阶段能看到 target 在 root 子树内(款式按钮)。故在 document 捕获阶段拦截：
    //   preventDefault 阻止画布缩放 + 手动滚动鼠标所在的款式区。passive:false 才能 preventDefault。
    try {
      document.addEventListener("wheel", function (e) {
        if (!root.contains || !root.contains(e.target)) return;
        // 找到鼠标所在(或最近祖先)的款式滚动容器；不在款式区内则不拦截(让标签区正常)。
        var el = e.target;
        var box = null;
        while (el && el !== root) {
          if (el.className && typeof el.className === "string" && el.className.indexOf("gz-style-scroll") >= 0) { box = el; break; }
          el = el.parentElement;
        }
        if (!box || !root.contains(box)) return;
        if (!(box.scrollHeight > box.clientHeight + 2)) return;
        // 同步阻止画布缩放（必须同步，异步无效）。
        try { e.preventDefault(); } catch (_) {}
        try { e.stopImmediatePropagation(); } catch (_) {}
        // 每个款式区按 data-key 独立记录滚动位置，重绘后同 key 可恢复。
        var key = box._gzKey || (box.getAttribute && box.getAttribute("data-key")) || "default";
        if (!st.styleScrollTops) st.styleScrollTops = {};
        var d = (e.deltaY || 0) * 1.1;
        var maxScroll = Math.max(0, box.scrollHeight - box.clientHeight);
        st.styleScrollTops[key] = Math.max(0, Math.min(maxScroll, (st.styleScrollTops[key] || 0) + d));
        // LiteGraph 每帧把 DOM widget 内 scrollTop 清零 -> 持续 rAF 循环把各款式区目标值写回。
        try { b.scrollTop = st.styleScrollTops[key]; } catch (_) {}
        startStyleScrollSync(st);
      }, { capture: true, passive: false });
    } catch (_) {}
  } catch (_) { /* 桩环境/旧浏览器无 addEventListener：退化回原生 onclick，不影响功能 */ }
  st.wallEl = root;
  return root;
}
// v7.2 折叠逻辑：每个分类独立展开/收起（点"时代分类"只展开该组，互不影响）。
function toggleGroup(node, key) {
  var st = node && node._gz47;
  if (!st) return;
  if (!st.openGroups) st.openGroups = {};
  st.openGroups[key] = !st.openGroups[key];
  renderWall(node);
  relayoutWall(node);
}
// v11.0 兜底面板高度：node 初始化未实测 wallPx 时用它占位，之后按内容实测覆盖。
function wallViewHeight(st) {
  if (st && st.cls === CLASS_GROUP) return WALL_VIEW_H + 110; // 多人节点多一行人数条+人物卡片，面板略高
  return WALL_VIEW_H;
}
// v11.0 滚动同步：LiteGraph 每帧把 DOM widget 内可滚动元素的 scrollTop 清零。
//   启动持续 rAF 循环，把各款式区的目标滚动位置(styleScrollTops, 按 data-key)写回。
function startStyleScrollSync(st) {
  if (!st || st._gzSyncing || typeof requestAnimationFrame !== "function") return;
  st._gzSyncing = true;
  var tick = function () {
    var boxes = st.styleBoxes || [];
    var any = false;
    for (var i = 0; i < boxes.length; i++) {
      var b = boxes[i];
      if (!b || !b.isConnected || !(b.scrollHeight > b.clientHeight + 2)) continue;
      var k = b._gzKey || (b.getAttribute && b.getAttribute("data-key")) || "default";
      var want = (st.styleScrollTops && st.styleScrollTops[k]) || 0;
      if (want > 0) { try { b.scrollTop = want; } catch (_) {} any = true; }
    }
    if (any) requestAnimationFrame(tick);
    else st._gzSyncing = false;
  };
  requestAnimationFrame(tick);
}
// v11.0：给所有「款式区」(.gz-style-scroll)套固定高度+overflow-y:auto，并恢复各自滚动位置。
//   panel 本身不滚动，按内容实测撑开节点；只有款式区内部滚动。
//   renderWall/renderGroupPanel 每次重建后必须调用，否则款式区丢失滚动样式。
function applyStyleBoxes(st) {
  if (!st) return;
  if (!st.styleBoxes) st.styleBoxes = [];
  if (!st.styleScrollTops) st.styleScrollTops = {};
  for (var i = 0; i < st.styleBoxes.length; i++) {
    var b = st.styleBoxes[i];
    if (!b) continue;
    b.style.display = "block";
    b.style.height = "auto"; // v11.1：内容少时自适应高度，超出 maxHeight 才滚动（不浪费空间）
    b.style.maxHeight = STYLE_SCROLL_H + "px";
    b.style.overflowY = "auto";
    b.style.overflowX = "hidden";
    b.style.overscrollBehavior = "contain";
    var key = b._gzKey || (b.getAttribute && b.getAttribute("data-key")) || "default";
    var want = st.styleScrollTops[key] || 0;
    if (want > 0) { try { b.scrollTop = want; } catch (_) {} }
  }
  if (Object.keys(st.styleScrollTops).some(function (k) { return st.styleScrollTops[k] > 0; })) {
    startStyleScrollSync(st); // 重建后若有非零滚动位置，恢复并持续守卫
  }
}
// 高度布局 v11.0：panel 不滚动、按内容实测撑开节点；款式区封顶 STYLE_SCROLL_H，所以总高度有限。
//   上方分类标签/关键词固定可见，下方款式区独立滚动，两者互不干扰。
function relayoutWall(node) {
  var st = node && node._gz47;
  if (!st || !st.wallWidget) return;
  if (!st.openGroups) st.openGroups = {};
  try {
    if (st.wallPanel) {
      // 款式区先套固定高度+滚动样式（测量 panel 高度前必须先封顶款式区，否则会把款式全算进来）。
      applyStyleBoxes(st);
      // 测量前复位宿主/面板旧约束，避免"上一轮撑高值"参与本轮测量形成正反馈。
      var hosts = [];
      var p = st.wallEl.parentElement;
      if (p) hosts.push(p);
      var dw = st.wallEl.closest ? st.wallEl.closest(".dom-widget") : null;
      if (dw && hosts.indexOf(dw) < 0) hosts.push(dw);
      for (var hc = 0; hc < hosts.length; hc++) {
        hosts[hc].style.minHeight = "0px";
        hosts[hc].style.height = "auto";
        hosts[hc].style.maxHeight = "none";
      }
      st.wallPanel.style.display = "block";
      st.wallPanel.style.height = "auto";
      st.wallPanel.style.maxHeight = "none";
      st.wallPanel.style.overflowY = "visible";
      st.wallPanel.style.overflowX = "hidden";
      var px = Math.max(st.wallPanel.scrollHeight || 0, st.wallPanel.offsetHeight || 0);
      st.wallPx = px > 0 ? Math.min(px + 8, 2600) : wallViewHeight(st) + 8;
      for (var hi = 0; hi < hosts.length; hi++) {
        hosts[hi].style.minHeight = st.wallPx + "px";
      }
      try { if (typeof st.wallWidget.computedHeight !== "undefined") st.wallWidget.computedHeight = st.wallPx; } catch (e) {}
    }
  } catch (e) {}
  try { typeof node.arrange === "function" && node.arrange(); } catch (e) {}
  // 节点高度按实测内容：展开变高、收起变矮。阈值仅防真正失控值。
  try {
    if (typeof node.computeSize === "function" && typeof node.setSize === "function") {
      var sz = node.computeSize();
      if (sz && sz[1] > 0 && sz[1] < 2800 && Math.abs(sz[1] - node.size[1]) > 1) {
        node.setSize([node.size[0], sz[1]]);
      }
    } else if (typeof node.expandToFitContent === "function") {
      node.expandToFitContent();
    }
  } catch (e) {}
  node.setDirtyCanvas && node.setDirtyCanvas(true, true);
  app.canvas && app.canvas.setDirty && app.canvas.setDirty(true, true);
}
// ================= v8.0 多人节点整合配置面板 =================
// 统一面板：场景风格分类（折叠标签）+ 画面人数（步进+滑条）+ 人物卡片（只渲染前 N 个）。
// 每个人物卡片：标题行显示"人物N · 当前预设"，展开后可点预设标签、编辑关键词/服饰。
// 原生控件全部隐藏（值/序列化/回调保留），由本面板统一接管，彻底消除系统与原生控件混排的重叠。
function _gzBtn(bg, fg) {
  return "font-size:11px;line-height:1;padding:1px 7px;border-radius:3px;cursor:pointer;" +
    "border:1px solid #4a6a8a;background:" + (bg || "#2a3644") + ";color:" + (fg || "#c9d6e4") + ";";
}
function _gzTagBtn(active) {
  // v9.4：放大点击热区——画布缩放到 35% 时按钮仍有足够高度可点中。
  return "font-size:12px;line-height:1.35;padding:5px 8px;border-radius:3px;cursor:pointer;" +
    "border:1px solid " + (active ? "#7fe3a1" : "#3a5570") + ";" +
    "background:" + (active ? "#1f6b3a" : "#2a3644") + ";" +
    "color:" + (active ? "#eafff0" : "#c9d6e4") + ";white-space:nowrap;";
}
// 实际人数上限 = 后端"画面人数"控件的 max（未重启=6，重启后=16）；前端写死16会出现空壳卡片。
function groupMaxOf(node) {
  var cw = findWidget(node, "画面人数");
  var m = GROUP_MAX;
  try { if (cw && cw.options && typeof cw.options.max === "number") m = cw.options.max; } catch (e) {}
  return Math.max(1, Math.min(GROUP_MAX, m));
}
function groupPersonCount(node) {
  var cw = findWidget(node, "画面人数");
  var n = cw ? (parseInt(cw.value, 10) || 1) : 1;
  return Math.max(1, Math.min(groupMaxOf(node), n));
}
function setGroupCount(node, n) {
  n = Math.max(1, Math.min(groupMaxOf(node), n | 0));
  var cw = findWidget(node, "画面人数");
  if (cw) { cw.value = n; if (typeof cw.callback === "function") cw.callback(n); }
  // v8.7：人数变化是结构性变化，旧的手动预览描述（含旧人数）立即失效。
  //   同步清空预览框 + 解除手动编辑锁，确保即时点"运行"也不会用旧人数提示词出图。
  var st = node && node._gz47;
  if (st) {
    st.userEdited = false;
    var gpv = findWidget(node, st.previewName || "多人场景预览（可修改）");
    if (gpv) setSilent(node, gpv, "");
  }
  renderWall(node);
  relayoutWall(node);
  schedule(node, "param");
}
// 通用"分类行"：标题可点击展开/收起该组的标签。
function appendGroupSection(parent, node, st, defs, sectionTitle) {
  var sec = document.createElement("div");
  sec.style.cssText = "margin-bottom:5px;";
  var stl = document.createElement("div");
  stl.textContent = sectionTitle;
  stl.style.cssText = "font-size:10px;color:#8fd3a8;font-weight:bold;margin:2px 0 3px 1px;";
  sec.appendChild(stl);
  for (var gi = 0; gi < defs.length; gi++) {
    (function (g) {
      var w = findWidget(node, g.widget);
      var values = comboValues(w);
      if (!values.length) return;
      var box = document.createElement("div");
      box.style.cssText = "margin-bottom:3px;";
      var key = g.widget;
      var isOpen = !!st.openGroups[key];
      var head = document.createElement("div");
      head.style.cssText =
        "display:flex;align-items:center;gap:5px;cursor:pointer;padding:2px 6px;" +
        "border:1px solid #4a6a8a;border-radius:4px;background:#26333f;color:#9fd2ff;font-size:11px;font-weight:bold;";
      var arrow = document.createElement("span");
      arrow.textContent = isOpen ? "▼" : "▶";
      arrow.style.cssText = "font-size:9px;color:#7fb3ff;";
      var hlabel = document.createElement("span");
      hlabel.textContent = g.title;
      var cur = document.createElement("span");
      cur.style.cssText = "font-weight:normal;color:#8fd3a8;font-size:10px;margin-left:auto;max-width:55%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;";
      var curVal = w ? w.value : null;
      cur.textContent = curVal ? String(curVal) : "";
      head.appendChild(arrow); head.appendChild(hlabel); head.appendChild(cur);
      head.onclick = function (e) {
        e.preventDefault(); e.stopPropagation();
        st.openGroups[key] = !st.openGroups[key];
        renderWall(node); relayoutWall(node);
      };
      box.appendChild(head);
      if (isOpen) {
        var tags = document.createElement("div");
        tags.style.cssText = "display:flex;flex-wrap:wrap;gap:3px;align-content:flex-start;max-width:100%;overflow:hidden;padding:3px 2px 4px 2px;";
        for (var vi = 0; vi < values.length; vi++) {
          (function (v) {
            var t = document.createElement("button");
            t.type = "button"; t.textContent = v;
            var active = (v === curVal);
            t.style.cssText = _gzTagBtn(active);
            t.onclick = function (e) {
              e.preventDefault(); e.stopPropagation();
              try { if (w) { w.value = v; if (typeof w.callback === "function") w.callback(v); } } catch (err) {}
              renderWall(node); relayoutWall(node); schedule(node, "param");
            };
            tags.appendChild(t);
          })(values[vi]);
        }
        box.appendChild(tags);
      }
      sec.appendChild(box);
    })(defs[gi]);
  }
  parent.appendChild(sec);
}
function appendGzTextField(parent, node, label, w, placeholder) {
  if (!w) return;
  var lab = document.createElement("div");
  lab.textContent = label;
  lab.style.cssText = "font-size:10px;color:#8aa0b5;margin:3px 0 1px 1px;";
  parent.appendChild(lab);
  var ta = document.createElement("textarea");
  ta.rows = 2;
  ta.value = w.value == null ? "" : String(w.value);
  ta.placeholder = placeholder || "";
  ta.style.cssText = "width:100%;box-sizing:border-box;font-size:11px;padding:3px 5px;border-radius:3px;border:1px solid #3a5570;background:#1c2733;color:#dce6f0;resize:vertical;";
  ta.oninput = function () {
    try { w.value = ta.value; } catch (e) {}
    schedule(node, "param");
  };
  parent.appendChild(ta);
}

function _gzBarBtn(active) {
  // v9.4：放大点击热区——画布缩放到 35% 时按钮仍有足够高度可点中。
  return "font-size:12px;line-height:1.35;padding:6px 10px;border-radius:4px;cursor:pointer;" +
    "border:1px solid " + (active ? "#7fe3a1" : "#4a6a8a") + ";" +
    "background:" + (active ? "#1f6b3a" : "#26333f") + ";" +
    "color:" + (active ? "#eafff0" : "#9fd2ff") + ";white-space:nowrap;font-weight:bold;";
}
// ===== v9.3 上级分类高亮 + 关键词汇总 =====
// 分类按钮只要"下面有任一标签被选中"就高亮：多选数组非空 / 单选值非默认且在候选内 / 文本框有内容。
function catHasSelection(node, st, d, ns, vals) {
  var mkey = ns + "|" + d.key;
  if (d.multi) return !!(st.multiSel && st.multiSel[mkey] && st.multiSel[mkey].length);
  var w = findWidget(node, d.writeWidget || d.widget);
  if (d.kind === "text") return !!(w && w.value != null && String(w.value).trim());
  var cv = w && w.value != null ? String(w.value) : "";
  if (!cv) return false;
  var arr = vals || comboValues(w);
  if (arr.length && cv === arr[0]) return false; // 首项通常是"自动/未选择"默认，不算选中
  return arr.indexOf(cv) >= 0;
}
function _splitVals(s) {
  return String(s == null ? "" : s).split(/[\s,，、]+/).filter(function (x) { return !!x; });
}
// 结构化标签条目：{ text, kind, widget?, value?, key?, ns }
//   kind=field 单选控件值 / multi 多选分类 / style 款式(写入服饰元素控件)
// 删除时据此反向取消上方选择。
function _entry(text, kind, ns, widget, value, key) {
  return { text: text, kind: kind, ns: ns, widget: widget || "", value: value || "", key: key || "" };
}
// 图片/视频：汇总 top 作用域所有选中标签。
function topTagEntries(node, st, cls) {
  var out = [];
  var groups = wallGroups(cls, node);
  for (var i = 0; i < groups.length; i++) {
    (function (g) {
      var mkey = "top|" + g.widget;
      if (g.widget === "元素分类") {
        var sel = (st.multiSel && st.multiSel[mkey]) || [];
        for (var a = 0; a < sel.length; a++) out.push(_entry("元素分类-" + sel[a], "multi", "top", "", sel[a], "元素分类"));
        var ew = findWidget(node, "服饰元素");
        var styles = _splitVals(ew && ew.value);
        for (var b = 0; b < styles.length; b++) out.push(_entry("元素分类-" + styles[b], "style", "top", "服饰元素", styles[b], "元素分类"));
        return;
      }
      var w = findWidget(node, g.widget);
      var arr = comboValues(w);
      var cv = w && w.value != null ? String(w.value) : "";
      if (!cv || (arr.length && cv === arr[0])) return;
      if (arr.indexOf(cv) < 0) return;
      out.push(_entry(g.title + "-" + cv, "field", "top", g.widget, cv, g.widget));
    })(groups[i]);
  }
  return out;
}
// 多人：汇总某个人物卡片的选中标签。
function personTagEntries(node, st, idx) {
  var out = [];
  var ns = "p" + idx;
  var pw = findWidget(node, "人物" + idx + "·预设");
  var pvals = comboValues(pw);
  var pv = pw && pw.value != null ? String(pw.value) : "";
  if (pv && pv !== AUTO && pvals.indexOf(pv) >= 0) out.push(_entry("预设角色-" + pv, "field", ns, "人物" + idx + "·预设", pv, "preset"));
  var sel = (st.multiSel && st.multiSel[ns + "|元素分类"]) || [];
  for (var a = 0; a < sel.length; a++) out.push(_entry("元素分类-" + sel[a], "multi", ns, "人物" + idx + "·服饰", sel[a], "元素分类"));
  var ew = findWidget(node, "人物" + idx + "·服饰");
  var styles = _splitVals(ew && ew.value);
  for (var b = 0; b < styles.length; b++) out.push(_entry("元素分类-" + styles[b], "style", ns, "人物" + idx + "·服饰", styles[b], "元素分类"));
  return out;
}
// 手动补充的自由关键词（不属于任何上方选择，删除只删文本）。
function extraOf(st, ns) {
  if (!st.extraKw) st.extraKw = {};
  if (!st.extraKw[ns]) st.extraKw[ns] = [];
  return st.extraKw[ns];
}
function entriesFor(node, st, ns) {
  var list = st.cls === CLASS_GROUP
    ? personTagEntries(node, st, parseInt(String(ns).replace("p", ""), 10) || 1)
    : topTagEntries(node, st, st.cls);
  var extras = extraOf(st, ns);
  for (var i = 0; i < extras.length; i++) list.push(_entry(extras[i], "extra", ns));
  return list;
}
// 删除一个关键词标签：反向取消上方对应选择，再重绘并回写汇总文本。
function removeKeywordTag(node, st, e) {
  if (!st || !node || !e) return;
  if (e.kind === "field") {
    var w = findWidget(node, e.widget);
    // v11.10：COMBO 取消选择必须回填合法默认，不能写空串（新版 ComfyUI 会拒绝执行）；STRING 仍清空。
    if (w && String(w.value) === e.value) { var _d = comboDefault(w); w.value = _d != null ? _d : ""; if (typeof w.callback === "function") w.callback(w.value); }
  } else if (e.kind === "multi") {
    var mkey = e.ns + "|" + e.key;
    var arr = (st.multiSel && st.multiSel[mkey]) || [];
    var ix = arr.indexOf(e.value);
    if (ix >= 0) arr.splice(ix, 1);
    st.multiSel[mkey] = arr;
  } else if (e.kind === "style") {
    var sw = findWidget(node, e.widget);
    if (sw) {
      var parts = _splitVals(sw.value);
      var sx = parts.indexOf(e.value);
      if (sx >= 0) parts.splice(sx, 1);
      sw.value = parts.join(" ");
      if (typeof sw.callback === "function") sw.callback(sw.value);
    }
  } else if (e.kind === "extra") {
    var ex = extraOf(st, e.ns);
    var exx = ex.indexOf(e.value);
    if (exx >= 0) ex.splice(exx, 1);
  }
  try { renderWall(node); relayoutWall(node); } catch (err) {}
  schedule(node, "bar");
}
// v11.2 一键清空：反向取消该作用域(ns)下所有上方选择 + 清空自由关键词。
//   图片/视频 ns="top" 清空整组；多人 ns="pN" 只清对应人物卡片，互不影响。
function clearAllKeywords(node, st, ns) {
  if (!st || !node) return;
  var entries = entriesFor(node, st, ns);
  for (var i = 0; i < entries.length; i++) {
    var e = entries[i];
    if (e.kind === "field") {
      var w = findWidget(node, e.widget);
      // v11.10：COMBO 清空回填合法默认（同上），STRING 仍清空。
      if (w && String(w.value) === e.value) { var _d = comboDefault(w); w.value = _d != null ? _d : ""; if (typeof w.callback === "function") w.callback(w.value); }
    } else if (e.kind === "multi") {
      var mkey = e.ns + "|" + e.key;
      if (st.multiSel) st.multiSel[mkey] = [];
    } else if (e.kind === "style") {
      var sw = findWidget(node, e.widget);
      if (sw) { sw.value = ""; if (typeof sw.callback === "function") sw.callback(sw.value); }
    }
  }
  if (st.extraKw) st.extraKw[ns] = [];
  // 内容已清空，该命名空间下的款式区滚动位置一并回顶。
  if (st.styleScrollTops) {
    for (var k in st.styleScrollTops) {
      if (Object.prototype.hasOwnProperty.call(st.styleScrollTops, k) && k.indexOf(ns + "|") === 0) {
        delete st.styleScrollTops[k];
      }
    }
  }
  try { renderWall(node); relayoutWall(node); } catch (err) {}
  syncKeyword(node, st);
  schedule(node, "bar");
}
// 渲染关键词 chip 条（每个标签右上角 × 删除 + 末尾补充输入框）。
function appendKeywordChips(parent, node, st, ns) {
  var box = document.createElement("div");
  box.style.cssText = "border:1px solid #33475c;border-radius:4px;background:#141c25;padding:4px 5px;margin:2px 0 5px;";
  var lab = document.createElement("div");
  lab.style.cssText = "font-size:10px;color:#8fd3a8;font-weight:bold;margin-bottom:3px;display:flex;align-items:center;justify-content:space-between;gap:6px;";
  var labTx = document.createElement("span");
  labTx.textContent = "关键词（点 × 删除；删除会同步取消上方选择）";
  lab.appendChild(labTx);
  // v11.2：一键清空——点击清空该作用域下所有关键词chip（反向取消上方选择+清空自由关键词）。
  var clr = document.createElement("button");
  clr.type = "button";
  clr.textContent = "清空全部";
  clr.title = "一键清空该区域所有关键词（同时取消上方分类选择）";
  clr.style.cssText = "font-size:10px;padding:1px 6px;border-radius:3px;border:1px solid #ff9a9a;background:#8f2b2b;color:#fff;cursor:pointer;white-space:nowrap;";
  clr.onclick = function (ev) { ev.preventDefault(); ev.stopPropagation(); clearAllKeywords(node, st, ns); };
  lab.appendChild(clr);
  box.appendChild(lab);
  var flow = document.createElement("div");
  flow.style.cssText = "display:flex;flex-wrap:wrap;gap:4px;align-items:center;";
  var entries = entriesFor(node, st, ns);
  if (!entries.length) {
    var empty = document.createElement("span");
    empty.textContent = "（在上方选择标签后自动汇总）";
    empty.style.cssText = "font-size:10px;color:#7f93a8;";
    flow.appendChild(empty);
  }
  for (var i = 0; i < entries.length; i++) {
    (function (e) {
      var chip = document.createElement("span");
      chip.style.cssText = "position:relative;display:inline-block;font-size:10px;line-height:1.3;padding:2px 16px 2px 6px;" +
        "border-radius:3px;background:#1f6b3a;border:1px solid #7fe3a1;color:#eafff0;white-space:nowrap;";
      var tx = document.createElement("span");
      tx.textContent = e.text;
      chip.appendChild(tx);
      var x = document.createElement("button");
      x.type = "button"; x.textContent = "×"; x.title = "删除该标签并取消上方选择";
      x.style.cssText = "position:absolute;top:-5px;right:-4px;width:13px;height:13px;line-height:11px;" +
        "padding:0;border-radius:50%;border:1px solid #ff9a9a;background:#8f2b2b;color:#fff;font-size:10px;cursor:pointer;";
      x.onclick = function (ev) { ev.preventDefault(); ev.stopPropagation(); removeKeywordTag(node, st, e); };
      chip.appendChild(x);
      flow.appendChild(chip);
    })(entries[i]);
  }
  var inp = document.createElement("input");
  inp.type = "text";
  inp.placeholder = "＋ 补充关键词，回车添加";
  inp.style.cssText = "font-size:10px;width:110px;padding:2px 4px;border-radius:3px;border:1px solid #3a5570;background:#1c2733;color:#dce6f0;";
  inp.onkeydown = function (ev) {
    if (ev.key !== "Enter" && ev.keyCode !== 13) return;
    ev.preventDefault && ev.preventDefault();
    var v = String(inp.value || "").trim();
    if (v) extraOf(st, ns).push(v);
    inp.value = "";
    try { renderWall(node); relayoutWall(node); } catch (err) {}
    schedule(node, "bar");
  };
  flow.appendChild(inp);
  box.appendChild(flow);
  // v9.6：关键词区置顶——插到展开的款式面板(gz-openpanel)之前。
  //   否则元素分类展开82款时面板高达1000px，被CAP封顶后下方"提示词预览"控件上移，
  //   把排在最后的关键词区整个盖住，用户看不见。置顶后关键词永远在最上方。
  var openPanel = parent.querySelector ? parent.querySelector(".gz-openpanel") : null;
  if (openPanel && openPanel.parentNode === parent) {
    parent.insertBefore(box, openPanel);
  } else {
    parent.appendChild(box);
  }
}
// 把汇总文本写回关键词控件（图片/视频="关键词"，多人="人物N·关键词"）。
function syncKeyword(node, st) {
  if (!st || !node) return;
  try {
    if (st.cls === CLASS_GROUP) {
      var n = groupPersonCount(node);
      for (var i = 1; i <= n; i++) {
        var kw = findWidget(node, "人物" + i + "·关键词");
        if (kw) setSilent(node, kw, entriesFor(node, st, "p" + i).map(function (e) { return e.text; }).join(" "));
      }
    } else {
      var kw = findWidget(node, "关键词");
      if (kw) setSilent(node, kw, entriesFor(node, st, "top").map(function (e) { return e.text; }).join(" "));
    }
  } catch (e) {}
}
// v8.5 横排分类按钮条（元素分类级联款式）：按钮一排几个；点某个只展开该分类（互斥），标签在下方独立面板平铺、不滚动。
// defs: [{key,title,widget,values?,mode?,kind?}]
//   mode: 默认(写控件,再点清空) | set(写入文本控件) | append(文本增删)
//   kind: text(渲染输入框,只刷预览不失焦)
//   ns: 命名空间，避免不同人物卡片展开状态串台
function appendHBar(parent, node, st, defs, ns) {
  if (!st.multiSel) st.multiSel = {};
  var bar = document.createElement("div");
  bar.style.cssText = "display:flex;flex-wrap:wrap;gap:4px;margin:2px 0 3px;";
  parent.appendChild(bar);
  var openKey = null;
  for (var i = 0; i < defs.length; i++) {
    (function (d) {
      var key = ns + "|" + d.key;
      var isOpen = !!st.openGroups[key];
      if (isOpen) openKey = key;
      var btn = document.createElement("button");
      btn.type = "button";
      var mkey = ns + "|" + d.key;
      // v9.3：只要该分类下有任一标签被选中（单选非默认 / 多选非空 / 文本有值），上级分类按钮就高亮。
      var chosen = catHasSelection(node, st, d, ns, d.values || comboValues(findWidget(node, d.widget))) ? "✔" : "";
      btn.textContent = (isOpen ? "▼ " : "") + (chosen ? chosen : "") + d.title;
      btn.style.cssText = _gzBarBtn(isOpen || !!chosen);
      btn.onclick = function (e) {
        e.preventDefault(); e.stopPropagation();
        for (var j = 0; j < defs.length; j++) st.openGroups[ns + "|" + defs[j].key] = false;
        st.openGroups[key] = !isOpen;
        // v11.1：切换分类→所有滚动框收起/重建，清掉该命名空间下所有滚动位置回到顶部。
        if (st.styleScrollTops) {
          var pref = ns + "|";
          for (var sk in st.styleScrollTops) if (sk.indexOf(pref) === 0) st.styleScrollTops[sk] = 0;
        }
        renderWall(node); relayoutWall(node);
      };
      bar.appendChild(btn);
    })(defs[i]);
  }
  if (!openKey) return;
  var d = null;
  for (var k = 0; k < defs.length; k++) if ((ns + "|" + defs[k].key) === openKey) { d = defs[k]; break; }
  if (!d) return;
  var panel = document.createElement("div");
  // v9.6：标记"展开面板"，关键词区会插到它之前，保证关键词置顶不被预览框遮挡。
  panel.className = "gz-openpanel";
  panel.style.cssText = "border:1px solid #33475c;border-radius:4px;background:#1a242f;padding:4px 5px;margin:0 0 5px;";
  parent.appendChild(panel);
  var w = findWidget(node, d.writeWidget || d.widget);
  var cur = w && w.value != null ? String(w.value) : "";
  if (d.kind === "text") {
    var ta2 = document.createElement("textarea");
    ta2.value = cur;
    if (d.placeholder) ta2.placeholder = d.placeholder;
    ta2.style.cssText = "width:100%;min-height:46px;resize:vertical;font-size:11px;line-height:1.4;" +
      "border:1px solid #3a5570;border-radius:3px;background:#141c25;color:#dbe6f2;padding:4px 6px;box-sizing:border-box;";
    ta2.oninput = function () {
      var ww = findWidget(node, d.widget);
      if (ww) ww.value = ta2.value;
      schedule(node, "param");
    };
    panel.appendChild(ta2);
    return;
  }
  // v11.1：任何分类展开后的标签列表都各自独立滚动（内容超出时），不再撑爆节点。
  //   预设角色(82款)、元素分类候选、场景标签等一视同仁；按 _gzKey 独立记录滚动位置。
  if (!st.styleBoxes) st.styleBoxes = [];
  var tagsBox = document.createElement("div");
  tagsBox.className = "gz-style-scroll";
  tagsBox._gzKey = ns + "|" + d.key + "|tags";
  try { tagsBox.setAttribute("data-key", tagsBox._gzKey); } catch (_) {}
  tagsBox.style.cssText = "border:1px solid #33475c;border-radius:4px;background:#141c25;padding:4px 6px;margin:2px 0 5px;";
  st.styleBoxes.push(tagsBox);
  var tags = document.createElement("div");
  tags.style.cssText = "display:flex;flex-wrap:wrap;gap:3px;align-content:flex-start;";
  // v9.1：多人节点顶部「构图/衔接动作/风格…」这排只有 {key,title,widget}、没传 values，
  //   旧代码 d.values||[] 得到空数组 → 点按钮虽切换了展开态，标签区却是空的，视觉上"点不开"。
  //   这里兜底：未显式给 values 时，直接从该控件的 combo 选项读取。
  var vals = d.values || comboValues(findWidget(node, d.widget));
  var mkey = ns + "|" + d.key;
  for (var vi = 0; vi < vals.length; vi++) {
    (function (v) {
      var b = document.createElement("button");
      b.type = "button"; b.textContent = v;
      var active;
      var vWidgetName = d.writeWidgetFor ? d.writeWidgetFor(v) : (d.writeWidget || d.widget);
      if (d.multi) {
        var arr = st.multiSel[mkey] || [];
        active = arr.indexOf(v) >= 0;
      } else {
        var vw = findWidget(node, vWidgetName);
        var vcur = vw && vw.value != null ? String(vw.value) : cur;
        active = (d.noWrite && d.catKey) ? (st[d.catKey] === v)
               : (d.mode === "append") ? (vcur.indexOf(v) >= 0)
               : (vcur === v);
      }
      b.style.cssText = _gzTagBtn(active);
      b.onclick = function (e) {
        e.preventDefault(); e.stopPropagation();
        if (d.multi) {
          // 多选：分类选中态存数组，多个分类可同时高亮
          var arr = st.multiSel[mkey] || [];
          var ix = arr.indexOf(v);
          if (ix >= 0) arr.splice(ix, 1); else arr.push(v);
          st.multiSel[mkey] = arr;
        } else {
          var ww = findWidget(node, vWidgetName);
          if (ww && !d.noWrite) {
            // v8.6：实时读控件当前值，避免用渲染快照导致连点多选互相覆盖。
            var real = ww.value == null ? "" : String(ww.value);
            if (d.mode === "append") {
              var parts = real ? real.split(/[\s,，、]+/) : [];
              var idx = parts.indexOf(v);
              if (idx >= 0) parts.splice(idx, 1); else parts.push(v);
              ww.value = parts.join(" ");
            } else {
              // v11.10：再点一次取消选择时，COMBO 回填合法默认而非空串（新版 ComfyUI 拒绝空串），STRING 仍清空。
              ww.value = (real === v) ? (comboDefault(ww) != null ? comboDefault(ww) : "") : v;
            }
            if (typeof ww.callback === "function") ww.callback(ww.value);
          }
          if (d.catKey) st[d.catKey] = (st[d.catKey] === v) ? "" : v;
          if (d.key === "元素分类") st.activeElemCat = (st.activeElemCat === v) ? "" : v;
        }
        syncKeyword(node, st);
        renderWall(node); relayoutWall(node); schedule(node, "bar");
      };
      tags.appendChild(b);
    })(vals[vi]);
  }
  tagsBox.appendChild(tags);
  panel.appendChild(tagsBox); // v11.1：标签列表包进独立滚动框

  // v11.7：级联款式区——只展示用户已点选的分类；未选任何分类时保持「未选择」，不再默认塞肚兜款式。
  if (d.cascade) {
    // v11.0：款式列表单独一个滚动窗体——上方分类标签/关键词固定不动，这里内部滚动。
    //   一个 ns 下所有已选分类的款式合并进同一个 .gz-style-scroll，按 data-key 记录滚动位置。
    if (!st.styleBoxes) st.styleBoxes = [];
    var styleBox = document.createElement("div");
    styleBox.className = "gz-style-scroll";
    styleBox._gzKey = ns + "|style"; // 桩 DOM 无 setAttribute，以自定义属性为准
    try { styleBox.setAttribute("data-key", styleBox._gzKey); } catch (_) {}
    styleBox.style.cssText = "border:1px solid #33475c;border-radius:4px;background:#141c25;padding:4px 6px;margin:2px 0 5px;";
    panel.appendChild(styleBox);
    st.styleBoxes.push(styleBox);
    var sboxBody = styleBox; // 款式 sub 直接挂到滚动容器内
    var mkeyC = ns + "|" + d.key;
    var sel = (st.multiSel[mkeyC] || []).slice();
    var sw = findWidget(node, d.cascade.styleWidget);
    var scur = sw && sw.value != null ? String(sw.value) : "";
    for (var ci = 0; ci < sel.length; ci++) {
      (function (cat) {
        var items = _elementItems(cat);
        var sub = document.createElement("div");
        sub.style.cssText = "border-top:1px dashed #33475c;margin-top:6px;padding-top:5px;";
        var lbl = document.createElement("div");
        var title = (cat === "古风肚兜抹胸" ? "肚兜款式" : "款式·" + cat) + "(" + items.length + ") · 可多选";
        lbl.textContent = title;
        lbl.style.cssText = "font-size:10px;color:#e0b060;font-weight:bold;margin-bottom:3px;";
        sub.appendChild(lbl);
        if (items.length) {
          var fwrap = document.createElement("div");
          fwrap.style.cssText = "display:flex;flex-wrap:wrap;gap:3px;align-content:flex-start;";
          for (var fi = 0; fi < items.length; fi++) {
            (function (sv) {
              var fb = document.createElement("button");
              fb.type = "button"; fb.textContent = sv;
              fb.style.cssText = _gzTagBtn(scur.indexOf(sv) >= 0);
              fb.onclick = function (e) {
                e.preventDefault(); e.stopPropagation();
                var sww = findWidget(node, d.cascade.styleWidget);
                if (sww) {
                  var creal = sww.value == null ? "" : String(sww.value);
                  var parts = creal ? creal.split(/[\s,，、]+/) : [];
                  var ix = parts.indexOf(sv);
                  if (ix >= 0) parts.splice(ix, 1); else parts.push(sv);
                  sww.value = parts.join(" ");
                  if (typeof sww.callback === "function") sww.callback(sww.value);
                }
                syncKeyword(node, st);
                renderWall(node); relayoutWall(node); schedule(node, "bar");
              };
              fwrap.appendChild(fb);
            })(items[fi]);
          }
          sub.appendChild(fwrap);
        } else {
          var empty = document.createElement("div");
          empty.textContent = "该类暂无可选款式";
          empty.style.cssText = "font-size:10px;color:#7f93a8;padding:2px 0;";
          sub.appendChild(empty);
        }
        sboxBody.appendChild(sub); // v11.0：款式挂进独立滚动容器，不再直接挂 panel
      })(sel[ci]);
    }
    if (!sel.length) {
      var hint = document.createElement("div");
      hint.textContent = "未选择元素分类 · 请先在上方点选分类，再选款式";
      hint.style.cssText = "font-size:10px;color:#7f93a8;padding:2px 0;";
      styleBox.appendChild(hint);
    }
  }
}

function _metaOf() { return _metaCache || {}; }
// v5.0：脸型类人设预设（动物系男脸/古风气质脸/豪门人设脸/意象系脸）展示上归到「脸型」标签，
//   不再混在「预设角色」里。这些是带完整妆造的预设，点击仍写入「预设角色」控件以保留效果。
var _FACE_ERAS = { "男性角色": 1, "古风气质脸": 1, "豪门人设脸": 1, "意象系脸": 1 };
function facePresetSet() {
  var s = {};
  var pe = _metaOf().preset_era || {};
  for (var k in pe) if (_FACE_ERAS[pe[k]]) s[k] = 1;
  return s;
}
function _elementItems(cat) {
  var ec = _metaOf().element_categories || {};
  return (ec[cat] || []).slice();
}
function renderGroupPanel(node) {
  var st = node && node._gz47;
  if (!st || !st.wallEl) return;
  var root = st.wallEl;
  root.innerHTML = "";
  if (!st.openGroups) st.openGroups = {};
  if (!st.openPersons) st.openPersons = {};

  st.styleBoxes = []; // v11.0：每次重绘清空款式区引用，appendHBar 会重新收集
  var panel = document.createElement("div");
  panel.className = "gz-tagpanel";
  panel.style.cssText = "max-width:100%;";
  st.wallPanel = panel;
  root.appendChild(panel);

  var vtag = document.createElement("div");
  vtag.textContent = "古装多人场景 v11.8 · 换角色重置元素残留 · 元素分类默认未选择 · 提示词串角色已修复 · 关键词一键清空";
  vtag.style.cssText = "font-size:10px;color:#7fb3ff;font-weight:bold;margin:0 0 4px 1px;";
  panel.appendChild(vtag);

  appendHBar(panel, node, st, [
    { key: "构图", title: "构图", widget: "构图" },
    { key: "衔接动作", title: "衔接动作", widget: "衔接动作" },
    { key: "风格", title: "风格", widget: "风格" },
    { key: "景别", title: "景别", widget: "景别" },
    { key: "布光", title: "布光", widget: "布光" },
    { key: "输出语言", title: "输出语言", widget: "输出语言" },
    { key: "背景融合", title: "背景融合", widget: "背景融合" },
  ], "scene");

  var n = groupPersonCount(node);
  var gMax = groupMaxOf(node);
  var cntBox = document.createElement("div");
  cntBox.style.cssText = "display:flex;align-items:center;gap:7px;padding:4px 6px;margin:3px 0 5px;" +
    "border:1px solid #4a6a8a;border-radius:4px;background:#26333f;";
  var cntLabel = document.createElement("span");
  cntLabel.textContent = "画面人数";
  cntLabel.style.cssText = "color:#9fd2ff;font-size:11px;font-weight:bold;white-space:nowrap;";
  var maxHint = document.createElement("span");
  maxHint.textContent = gMax < GROUP_MAX ? ("上限" + gMax + "·重启后端解锁" + GROUP_MAX) : ("上限" + GROUP_MAX);
  maxHint.style.cssText = "color:#e0b060;font-size:9px;white-space:nowrap;";
  var minus = document.createElement("button");
  minus.type = "button"; minus.textContent = "−";
  minus.style.cssText = _gzBtn("#2a3644");
  var num = document.createElement("span");
  num.textContent = String(n);
  num.style.cssText = "color:#8fd3a8;font-size:13px;font-weight:bold;min-width:16px;text-align:center;";
  var plus = document.createElement("button");
  plus.type = "button"; plus.textContent = "+";
  plus.style.cssText = _gzBtn("#2a3644");
  var range = document.createElement("input");
  range.type = "range";
  range.min = "1"; range.max = String(gMax); range.value = String(n); range.step = "1";
  range.style.cssText = "flex:1;min-width:70px;accent-color:#7fe3a1;";
  minus.onclick = function (e) { e.preventDefault(); e.stopPropagation(); setGroupCount(node, groupPersonCount(node) - 1); };
  plus.onclick = function (e) { e.preventDefault(); e.stopPropagation(); setGroupCount(node, groupPersonCount(node) + 1); };
  range.oninput = function () { num.textContent = range.value; };
  range.onchange = function () { setGroupCount(node, parseInt(range.value, 10) || 1); };
  cntBox.appendChild(cntLabel);
  cntBox.appendChild(minus); cntBox.appendChild(num); cntBox.appendChild(plus);
  cntBox.appendChild(range);
  cntBox.appendChild(maxHint);
  panel.appendChild(cntBox);

  var ph = document.createElement("div");
  ph.textContent = "人物配置（" + n + " 人 · 点人物展开预设/元素/关键词/服饰）";
  ph.style.cssText = "font-size:10px;color:#8fd3a8;font-weight:bold;margin:2px 0 3px 1px;";
  panel.appendChild(ph);
  var elemCats = (_metaOf().elements || []).filter(function (x) { return x !== _metaOf().element_auto && x !== "未选择"; });
  for (var i = 1; i <= n; i++) {
    (function (idx) {
      var pw = findWidget(node, "人物" + idx + "·预设");
      var pVals = comboValues(pw);
      var pCur = pw ? pw.value : null;
      var isOpen = !!st.openPersons[idx];

      var card = document.createElement("div");
      card.style.cssText = "border:1px solid #3a5570;border-radius:5px;margin-bottom:4px;background:#1e2833;";
      var head = document.createElement("div");
      head.style.cssText = "display:flex;align-items:center;gap:6px;cursor:pointer;padding:3px 7px;background:#26333f;color:#9fd2ff;font-size:11px;font-weight:bold;";
      var arrow = document.createElement("span");
      arrow.textContent = isOpen ? "▼" : "▶";
      arrow.style.cssText = "font-size:9px;color:#7fb3ff;";
      var name = document.createElement("span");
      name.textContent = "人物" + idx;
      var cur = document.createElement("span");
      cur.style.cssText = "font-weight:normal;color:#8fd3a8;font-size:10px;margin-left:auto;max-width:58%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;";
      cur.textContent = pCur ? String(pCur) : "";
      head.appendChild(arrow); head.appendChild(name); head.appendChild(cur);
      head.onclick = function (e) {
        e.preventDefault(); e.stopPropagation();
        st.openPersons[idx] = !st.openPersons[idx];
        renderWall(node); relayoutWall(node);
      };
      card.appendChild(head);
      if (isOpen) {
        var body = document.createElement("div");
        body.style.cssText = "padding:4px 6px 5px 6px;";
        var catKey = "p" + idx + "_元素分类";
        // v11.7：多人元素分类默认「未选择」——不再预置肚兜，也不回退到第一个分类。
        if (!st[catKey]) st[catKey] = "";
        var defs = [
          { key: "preset", title: "预设角色(" + pVals.length + ")", widget: "人物" + idx + "·预设", values: pVals },
          // v8.5：分类与款式合并——点分类即在同面板列出该类款式；分类名不再写进服饰控件，避免混入款式。
          { key: "元素分类", title: "元素分类(" + elemCats.length + ")", widget: "人物" + idx + "·服饰", values: elemCats, mode: "set", noWrite: true, catKey: catKey, multi: true,
            cascade: { styleWidget: "人物" + idx + "·服饰" } },
        ];
        appendHBar(body, node, st, defs, "p" + idx);
        // v9.3：人物卡片合并"专属关键词/服饰元素"为单一关键词区（上方选中标签汇总 + × 删除）。
        syncKeyword(node, st);
        appendKeywordChips(body, node, st, "p" + idx);
        card.appendChild(body);
      }
      panel.appendChild(card);
    })(i);
  }
  st.anyOpen = true;
  st.groupCount = n + 6;
  st.wallRows = 0;
  applyStyleBoxes(st); // v11.0：款式区创建后套滚动样式并恢复位置
}

function renderWall(node) {
  var st = node && node._gz47;
  if (!st || !st.wallEl) return;
  // v9.3：每次重绘都先回写汇总文本，保证关键词 chip 与上方选择一致（含初始化/人数变化）。
  try { syncKeyword(node, st); } catch (e) {}
  if (st.cls === CLASS_GROUP) { renderGroupPanel(node); return; }
  var root = st.wallEl;
  root.innerHTML = "";
  if (!st.openGroups) st.openGroups = {};
  st.styleBoxes = []; // v11.0：每次重绘清空款式区引用，appendHBar 会重新收集

  var panel = document.createElement("div");
  panel.className = "gz-tagpanel";
  panel.style.cssText = "max-width:100%;";
  st.wallPanel = panel;
  root.appendChild(panel);

  var vtag = document.createElement("div");
  vtag.textContent = "分类标签 v11.10 · 修复COMBO空串(新版ComfyUI拒绝执行) · 拍摄角度 · 换角色重置残留 · 角色造型前置";
  vtag.style.cssText = "font-size:10px;color:#7fb3ff;font-weight:bold;margin:0 0 4px 1px;";
  panel.appendChild(vtag);

  var defs = [];
  var groups = wallGroups(st.cls, node);
  var rendered = 0;
  for (var gi = 0; gi < groups.length; gi++) {
    (function (g) {
      var w = findWidget(node, g.widget);
      var vals = comboValues(w);
      // v9.2：视频节点无"元素分类"控件，分类名从 /guzhuang/meta 的 element_categories 取。
      if (st.cls === CLASS_VIDEO && g.widget === "元素分类" && !vals.length) {
        var ec = _metaOf().element_categories || {};
        vals = Object.keys(ec);
      }
      if (!vals.length) return;
      rendered++;
      // v5.0：脸型类人设预设归到「脸型」组——预设角色组排除它们，脸型组纳入它们。
      //   这些是带完整妆造的预设，点选仍写入「预设角色」控件（writeWidget），保证生成效果不变。
      var fpSet = facePresetSet();
      if (g.widget === "预设角色") {
        vals = vals.filter(function (v) { return !fpSet[v]; });
        if (!vals.length) return;
      } else if (g.widget === "脸型") {
        var extra = [];
        for (var fpn in fpSet) if (vals.indexOf(fpn) < 0) extra.push(fpn);
        vals = vals.concat(extra);
      }
      // v8.5/v9.2：图片与视频节点「元素分类」合并款式——选中分类后即在同面板列出该类全部款式，多选写回「服饰元素」。
      if ((st.cls === CLASS_PHOTO || st.cls === CLASS_VIDEO) && g.widget === "元素分类") {
        // v11.7：默认「未选择」——不再预置肚兜分类，用户点选后才展开对应款式。
        defs.push({ key: g.widget, title: g.title, widget: g.widget, values: vals,
                    catKey: "activeElemCat", multi: true, cascade: { styleWidget: "服饰元素" } });
      } else if (g.widget === "脸型") {
        // v5.0：脸型分组混排——真实脸型写「脸型」控件，人设脸预设写「预设角色」控件。
        defs.push({ key: g.widget, title: g.title, widget: g.widget, values: vals,
                    writeWidgetFor: function (v) { return fpSet[v] ? "预设角色" : "脸型"; } });
      } else {
        defs.push({ key: g.widget, title: g.title, widget: g.widget, values: vals });
      }
    })(groups[gi]);
  }
  appendHBar(panel, node, st, defs, "top");

  // v9.3：合并"关键词/服饰元素"为单一关键词区——上方选中标签自动汇总为"上级-下级"chip，带 × 删除。
  syncKeyword(node, st);
  appendKeywordChips(panel, node, st, "top");

  var anyOpen = false;
  for (var oi = 0; oi < defs.length; oi++) if (st.openGroups["top|" + defs[oi].key]) { anyOpen = true; break; }
  st.anyOpen = anyOpen;
  st.groupCount = rendered;
  st.wallRows = 0;
  applyStyleBoxes(st); // v11.0：款式区创建后套滚动样式并恢复位置
}

function syncGroupWidgets(node) {
  // v8.0：人物显隐/新增由顶部整合面板按画面人数渲染卡片完成；
  // 原生人物控件在 boot 已全隐藏并保留序列化，这里仅触发一次画布刷新即可。
  try { node.setDirtyCanvas && node.setDirtyCanvas(true, true); } catch (e) {}
}

// ================= 预览刷新 =================
function schedule(node, reason) {
  var st = node._gz47;
  if (!st) return;
  clearTimeout(st.timer);
  st.timer = setTimeout(function () {
    refresh(node, reason).catch(function (e) {});
  }, 40);
}

async function refresh(node, reason) {
  var st = node._gz47;
  if (!st) return;
  // v11.10：每次刷新前兜底清洗 COMBO 空串，确保提交给 ComfyUI 的控件值始终合法。
  try { sanitizeCombos(node); } catch (e) {}
  // v11.3：用户主动改参数/标签时(FIX 换角色不更新)——解除"手动编辑"锁，让预览框跟随新角色/参数重生成。
  //   旧代码只有 reason==="preset" 才解锁，但该 reason 在 v8.x 版本演进中已不再使用：
  //   标签墙点击走 "bar"、控件回调走 "param"。导致工作流加载时(preview旧文本≠autoValue→userEdited=true)
  //   之后换角色永远不刷新预览框，旧 manual_cn 经后端"手动优先"把新角色锁死(画面一直是同一个人)。
  //   "restore"(预览框清空后恢复)仍保留手动逻辑，不在此解锁。
  if (reason === "preset" || reason === "param" || reason === "bar") st.userEdited = false;
  var seq = ++st.seq;
  var isGroup = st.cls === CLASS_GROUP;
  var isVideo = st.cls === CLASS_VIDEO;
  var body = isGroup ? collectGroup(node) : isVideo ? collectVideo(node) : collectPhoto(node);
  var url = isGroup ? "/guzhuang/group-preview" : "/guzhuang/preview";
  var res;
  try {
    var r = await api.fetchApi(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    if (!r.ok) throw new Error("HTTP " + r.status);
    res = await r.json();
  } catch (e) {
    return;
  }
  if (seq !== st.seq || node._gz47 !== st) return;
  st.last = res;
  st.autoValue = res.positive_cn || "";

  // v8.7：人数是结构性变化——只要人数变了，旧的手动预览文本（含 N 人描述）即失效，
  //   必须强制丢弃并按新人数重生成，否则后端 manual_cn 会优先覆盖，导致减人后仍按旧人数出图。
  if (isGroup) {
    var cntNow = groupPersonCount(node);
    if (st.lastGroupCount != null && cntNow !== st.lastGroupCount) {
      st.userEdited = false;
      var gpv = findWidget(node, st.previewName);
      if (gpv) setSilent(node, gpv, "");
    }
    st.lastGroupCount = cntNow;
  }

  if ((reason === "preset" || reason === "param" || reason === "bar") && !isGroup) {
    // v9.3：关键词控件已由标签汇总接管，不再回填 keywords_hint（否则会覆盖"上级-下级"汇总文本）。
    // v11.3：param/bar 也同步——换角色/改参数时关键词汇总文本跟随刷新。
    syncKeyword(node, st);
  }

  // v11.6：后端已判定预览框文本属于"别的角色/时代"时（换角色或旧工作流残留），强制丢弃旧文本，
  //   用当前角色正确文本回填，并解锁——否则加载旧工作流后预览框/下游 prompt 会锁在旧角色上。
  var manual_stale = false;
  try {
    var _info = typeof res.info === "string" ? JSON.parse(res.info) : (res.info || {});
    manual_stale = !!_info.manual_stale;
  } catch (e) { manual_stale = false; }
  if (manual_stale) { st.userEdited = false; }

  var pw = findWidget(node, st.previewName);
  if (pw) {
    var cur = (pw.value == null ? "" : pw.value).toString();
    if (manual_stale) {
      // 后端判定旧文本串角色——无条件回填当前角色正文，并同步关键词/下游
      setSilent(node, pw, st.autoValue);
      st.userEdited = false;
    } else if (reason === "init") {
      if (cur.trim() === "") { setSilent(node, pw, st.autoValue); st.userEdited = false; }
      else st.userEdited = cur !== st.autoValue;
    } else if (!st.userEdited) {
      setSilent(node, pw, st.autoValue);
    }
  }
  node.setDirtyCanvas && node.setDirtyCanvas(true, true);
  app.graph && app.graph.setDirtyCanvas && app.graph.setDirtyCanvas(true, false);
  pushToTargets(node);
}

function onPreviewInput(node, value) {
  var st = node._gz47;
  if (!st) return;
  var v = (value == null ? "" : value).toString();
  clearTimeout(st.pendingClear);
  if (v.trim() === "") {
    st.userEdited = false;
    st.pendingClear = setTimeout(function () {
      var cur = (findWidget(node, st.previewName) || {}).value || "";
      if (cur.toString().trim() === "" && node._gz47 === st) refresh(node, "restore").catch(function () {});
    }, 800);
  } else if (st.autoValue !== null && v === st.autoValue) {
    st.userEdited = false;
  } else {
    st.userEdited = true;
  }
  pushToTargets(node);
}

function pushToTargets(node) {
  var st = node._gz47;
  if (!st || !app.graph) return;
  var g = app.graph;
  var pv = (findWidget(node, st.previewName) || {}).value || "";
  var exec = pv && pv.toString().trim() ? pv : st.autoValue || "";
  syncTarget(g, node, 0, exec);
  if (st.last) {
    if (st.last.positive_en) syncTarget(g, node, 1, st.last.positive_en);
    if (st.last.negative) syncTarget(g, node, 2, st.last.negative);
  }
  g.setDirtyCanvas && g.setDirtyCanvas(true, false);
  node.setDirtyCanvas && node.setDirtyCanvas(true, true);
}

// ================= 节点初始化 =================
function boot(node, cls) {
  if (!node || node._gz47) return;
  var previewName = cls === CLASS_GROUP ? "多人场景预览（可修改）"
    : cls === CLASS_VIDEO ? "视频预览（可修改）" : "提示词预览（可修改）";
  var st = {
    cls: cls, previewName: previewName, autoValue: null, userEdited: false,
    // v11.8：跟踪当前预设角色；一旦换角色，强制清空预览框手改文本 + 全局服饰元素，
    //   用新角色原文回填，杜绝"换角色仍沿用上一个角色的服饰/头饰"。
    lastPreset: null,
    timer: null, seq: 0, last: null, pendingClear: null,
    wallWidget: null, wallEl: null, wallPanel: null, openGroups: {}, anyOpen: false, groupCount: 0, wallPx: 0, wallRows: 0, wallTimer: null,
    styleBoxes: [], styleScrollTops: {}, _gzSyncing: false,
  };
  node._gz47 = st;
  // v11.10：节点加载/新建后立刻清洗 COMBO 空串——旧工作流里已存进去的 '' 会在这里
  //   被回填成合法默认，避免 ComfyUI 0.49+ 出图前 validate_prompt 报 "Value not in list" 而跳过节点。
  try { sanitizeCombos(node); } catch (e) {}
  makeGrowable(findWidget(node, previewName));

  // 保证节点宽度容得下每排多个标签
  if (node.size && node.size[0] < 500) {
    try { node.setSize([500, node.size[1]]); } catch (e) { node.size[0] = 500; }
  }

  // 创建标签墙（DOM 控件，不写入工作流）
  try {
    if (typeof node.addDOMWidget === "function") {
      var el = makeWallElement(st);
      var ww = node.addDOMWidget("__标签墙__", "gzTagWall", el, {
        serialize: false,
        hideOnZoom: false,
        // v11.0：节点高度按 panel 实测内容(wallPx)；款式区已封顶 STYLE_SCROLL_H，所以总高有限。
        //   返回 wallPx+8；未初始化时用 wallViewHeight 兜底。
        getHeight: function () {
          if (st.wallPx && st.wallPx > 0) return st.wallPx + 8;
          return wallViewHeight(st) + 8;
        },
        // 节点画布边框高度由 computeSize() 取各控件 getMinHeight() 决定，必须与实际一致。
        getMinHeight: function () {
          if (st.wallPx && st.wallPx > 0) return st.wallPx + 8;
          return wallViewHeight(st) + 8;
        },
      });
      try { ww.serialize = false; } catch (e) {}
      try { if (ww.options) ww.options.serialize = false; } catch (e) {}
      st.wallWidget = ww;
    }
  } catch (e) {}

  // v7.2：隐藏被标签墙覆盖的原生下拉控件（仅界面隐藏，值/序列化/回调全部保留），
  //   并把标签墙 widget 移到 widgets 数组最前，使其渲染在节点顶部（原下拉控件位置）。
  try {
    var groupWidgets = wallGroups(cls, node);
    var hideSet = {};
    // v7.2：多人节点保留原生人物控件(预设/关键词/服饰)供编辑，只隐藏共享下拉(风格/景别/布光/构图/衔接/输出语言)
    if (cls === CLASS_GROUP) {
      // v8.0：多人节点所有原生控件（共享下拉 + 画面人数 + 全部人物N组）全部隐藏，
      //   由顶部整合面板统一接管，避免 DOM 面板与原生控件混排造成重叠。
      hideSet["画面人数"] = true;
      hideSet["场景关键词"] = true;
      hideSet["细节程度"] = true;
      hideSet["衔接种子"] = true;
      hideSet["追加中文"] = true;
      hideSet["追加英文"] = true;
      hideSet["追加负面词"] = true;
      for (var _gi = 1; _gi <= GROUP_MAX; _gi++) {
        hideSet["人物" + _gi + "·预设"] = true;
        hideSet["人物" + _gi + "·关键词"] = true;
        hideSet["人物" + _gi + "·服饰"] = true;
      }
    }
    for (var hgi = 0; hgi < groupWidgets.length; hgi++) {
      hideSet[groupWidgets[hgi].widget] = true;
    }
    // v9.3：图片/视频节点把"服饰元素""关键词"合并进标签墙的单一关键词区，原生控件只保留值不显示。
    if (cls === CLASS_PHOTO || cls === CLASS_VIDEO) {
      hideSet["服饰元素"] = true;
      hideSet["关键词"] = true;
    }
    var allw = node.widgets || [];
    for (var hwi = 0; hwi < allw.length; hwi++) {
      var hw = allw[hwi];
      if (!hw || hw === st.wallWidget || hw.name === "__标签墙__") continue;
      if (!hideSet[hw.name]) continue;
      // 隐藏原生控件：保留在 widgets 数组（序列化值不丢失），仅不渲染
      try { hw.hidden = true; } catch (e) {}
      try { if (hw.options) hw.options.hidden = true; } catch (e) {}
      if (typeof hw.domElement !== "undefined" && hw.domElement && hw.domElement.style) {
        try { hw.domElement.style.display = "none"; } catch (e) {}
      }
      if (hw.inputEl && hw.inputEl.style) { try { hw.inputEl.style.display = "none"; } catch (e) {} }
    }
    // v7.2：图片/视频节点标签墙置顶（上一轮需求）；多人节点保持在末尾，
    //   避免展开面板的计算高度压住中间的"画面人数"/人物控件造成重叠。
    var wpos = allw.indexOf(st.wallWidget);
    if (wpos > 0) {
      allw.splice(wpos, 1);
      allw.unshift(st.wallWidget);
    }
  } catch (e) {}

  // v7.2：多人节点初始按人数显隐人物组
  try { syncGroupWidgets(node); } catch (e) {}

  // 包装所有控件回调：改参数 -> 刷新 + 重绘标签墙；预览框 -> 手改标记
  var ws = node.widgets || [];
  for (var i = 0; i < ws.length; i++) {
    (function (w) {
      if (!w) return;
      var nm = w.name;
      if (nm === "__标签墙__") return;
      var orig = w.callback;
      w.callback = function (v) {
        var r;
        try { if (orig) r = orig.apply(this, arguments); } catch (e) {}
        // v11.4：程序化回填(setSilent)触发的 callback 直接返回，避免 refresh↔回填死循环。
        if (st._silent > 0) return r;
        try {
          if (nm === st.previewName) {
            onPreviewInput(node, v);
          } else {
            // v11.8：换预设角色 → 强制重置预览框手改文本 + 全局服饰元素，
            //   确保用新角色原文出图，不继承上一角色的服饰/头饰。
            if (nm === "预设角色" || (st.cls === CLASS_GROUP && /^人物\d+·预设$/.test(nm))) {
              var roleNow = (v == null ? "" : String(v));
              if (st.lastPreset != null && roleNow !== st.lastPreset) {
                resetPreviewForRole(node, st);
              }
              st.lastPreset = roleNow;
            }
            if (nm === "预设角色") syncEraFromPreset(node).catch(function () {});
            if (nm === "时代分类") syncPresetListByEra(node).catch(function () {});
            if (nm === "画面人数") {
              try { syncGroupWidgets(node); } catch (e) {}
              setTimeout(function () {
                try { relayoutWall(node); } catch (e) {}
              }, 80);
            }
            clearTimeout(st.wallTimer);
            st.wallTimer = setTimeout(function () {
              try { renderWall(node); } catch (e) {}
            }, 60);
            schedule(node, "param");
          }
        } catch (e) {}
        return r;
      };
    })(ws[i]);
  }

  var origConn = node.onConnectionsChange;
  node.onConnectionsChange = function () {
    try { if (origConn) origConn.apply(this, arguments); } catch (e) {}
    setTimeout(function () { try { pushToTargets(node); } catch (e) {} }, 60);
  };

  // 先同步预设列表，再渲染标签墙（异步）
  setTimeout(function () {
    try {
      Promise.resolve(syncPresetListByEra(node)).then(function () {
        try { renderWall(node); relayoutWall(node); } catch (e) {}
      }).catch(function () { try { renderWall(node); relayoutWall(node); } catch (e) {} });
    } catch (e) { try { renderWall(node); relayoutWall(node); } catch (e) {} }
    // v11.8：清理旧工作流残留——「元素分类=某具体类(如暗黑丝袜) 且 服饰元素文本为空」
    //   会让后端自动从该类随机抽款套到每个角色（古装角色被塞黑丝的根因）。
    //   只在"选了分类却没填任何款"时重置为未选择；用户主动填了服饰元素的保留。
    try {
      var _cw = findWidget(node, "元素分类");
      var _ew = findWidget(node, "服饰元素");
      if (_cw && _cw.value && String(_cw.value) !== ELEMENT_AUTO) {
        var _etxt = _ew && _ew.value != null ? String(_ew.value).trim() : "";
        if (!_etxt) setSilent(node, _cw, ELEMENT_AUTO);
      }
      // 记录当前预设，避免首次加载后第一次换角色被误判为"变化前无基准"
      var _pw0 = findWidget(node, "预设角色");
      if (_pw0) st.lastPreset = _pw0.value == null ? "" : String(_pw0.value);
    } catch (e) {}
    refresh(node, "init").catch(function () {});
  }, 120);
  // 兜底：再延迟渲染一次，确保 meta 异步返回后标签填全
  setTimeout(function () { try { renderWall(node); relayoutWall(node); } catch (e) {} }, 700);
  setTimeout(function () {
    try { app.canvas && app.canvas.setDirty && app.canvas.setDirty(true, true); } catch (e) {}
  }, 300);
  // v7.2：默认全收起态把节点画布高度压回紧凑（工作流可能存了旧的大 size）。
  // 此时标签墙 getMinHeight 只算各分类标题行；setSize 双向生效（可缩小）。
  setTimeout(function () {
    try {
      if (st.anyOpen) return;
      if (typeof node.computeSize === "function" && typeof node.setSize === "function") {
        var sz = node.computeSize();
        if (sz && sz[1] > 0 && sz[1] < node.size[1]) {
          node.setSize([node.size[0], sz[1]]);
        }
      }
      node.setDirtyCanvas && node.setDirtyCanvas(true, true);
    } catch (e) {}
  }, 260);
}

app.registerExtension({
  name: "GuzhuangPrompt.TagWall.v1110",
  nodeCreated(node) {
    var cls = node && (node.comfyClass || node.type);
    if (cls !== CLASS_PHOTO && cls !== CLASS_VIDEO && cls !== CLASS_GROUP) return;
    setTimeout(function () {
      try { boot(node, cls); } catch (e) { console.error("[古装提示词] 标签墙初始化失败", e); }
    }, 120);
  },
});
