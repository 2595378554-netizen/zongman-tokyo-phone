// 东京交互地图纯逻辑：几何、地点解析、车程估算、SVG 生成。不依赖 DOM，便于测试。
const ZmMap = (() => {
  "use strict";
  const SIZE = 1000, KM_PER_UNIT = 60 / SIZE;

  // 本岛海岸线（含港区半岛），北在上，东京湾在右下。
  const MAINLAND = [[0, 0], [1000, 0], [1000, 190], [950, 235], [885, 250], [830, 290], [740, 320], [700, 340], [680, 400], [655, 460], [665, 515], [630, 560], [600, 610], [575, 680], [540, 740], [600, 775], [690, 785], [730, 830], [700, 880], [630, 905], [560, 915], [520, 960], [500, 1000], [0, 1000]];
  const AREAS = {
    shrine: { short: '灵山圣域', c: [140, 300], color: '#6fbf8f', poly: [[40, 170], [250, 160], [290, 300], [240, 430], [60, 450], [20, 320]] },
    chinatown: { short: '星汉不夜城', c: [430, 390], color: '#ff5f8f', poly: [[300, 310], [450, 300], [540, 380], [530, 470], [400, 500], [300, 430]] },
    bureau: { short: '镇抚司', c: [570, 255], color: '#8f7bd8', poly: [[470, 150], [650, 150], [700, 270], [610, 340], [500, 320], [460, 240]] },
    rhodes: { short: '罗德岛', c: [545, 570], color: '#5fb3d9', poly: [[470, 515], [600, 495], [630, 555], [590, 630], [505, 650], [460, 585]] },
    academy: { short: '天枢学园', c: [775, 620], color: '#ff8fb1', island: true, poly: [[690, 560], [820, 540], [880, 620], [830, 700], [710, 700], [670, 630]] },
    special_zone: { short: '天朝特区', c: [825, 405], color: '#e0b04a', island: true, poly: [[770, 360], [870, 350], [900, 420], [850, 470], [770, 450], [750, 400]] },
    port: { short: '重樱港区', c: [625, 840], color: '#ff9a6a', poly: [[550, 770], [690, 790], [715, 840], [680, 880], [600, 900], [530, 850]] }
  };
  const BRIDGES = { academy: [[628, 566], [684, 590]], special_zone: [[690, 372], [758, 398]] };
  const COASTAL = new Set(['port', 'academy', 'special_zone', 'rhodes']);

  // 城区识别关键词（按出现位置最早者为准，罗德岛的“港区”字样不进入港区关键词竞争）。
  const AREA_KW = {
    academy: ['天枢', '学园', '研讨会', '三一', '格黑娜', '山海经', '星炬', 'MMR', '高中部', '学生会', '侍奉部', '校医室'],
    bureau: ['镇抚司', '对空六课', '千代田', '咒术高专', '404', '暗面', '金库'],
    shrine: ['灵山', '鸣神', '神社', '后山', '圣堂', '礼拜堂', '绝云间', '静竹'],
    chinatown: ['星汉', '不夜城', '秋叶原', '涩谷', '涉谷', '歌剧院', '大剧院', '沙龙', '女仆', '甜品', '暗巷', '新宿'],
    rhodes: ['罗德岛', '研究所', '实验室', '禁书库', '观测室', '工坊'],
    special_zone: ['天朝特区', '群玉阁', '月海亭', '瑝珑', '使馆', '轨道电梯'],
    port: ['重樱', '港区', '东京湾', '码头', '船坞', '镇守府', '督察馆', '龙神祠']
  };
  const OFFMAP_KW = ['浮空神州', '近地轨道'];

  const SUBS = {
    academy_seminar: { a: 'academy', p: [735, 585], k: ['研讨会', 'C&C', '财务室', '书记室', '前会长密室', '特勤通道', '学生会外联部', '外联部'] },
    academy_trinity: { a: 'academy', p: [805, 578], k: ['三一', '格黑娜', '山海经', '玄龙门', '茶会', '风纪', '补课部', '大圣堂', '玫瑰庭院', '实现正义部'] },
    academy_torch: { a: 'academy', p: [845, 628], k: ['星炬', '校长室', '工学部', '虚质科学', '拉贝尔学部', '隧者'] },
    academy_mmr: { a: 'academy', p: [808, 672], k: ['MMR', 'M.M.R', '特教班', '校医室', '医务室', 'L班'] },
    academy_normal: { a: 'academy', p: [738, 668], k: ['普通科', '交流生', '剑道社', '剑道场', '茶道部', '委托公告栏', '灵罗', '裁缝室', '图书馆', '礼仪部', '护城河', '资料档案楼'] },
    academy_anime: { a: 'academy', p: [703, 625], k: ['高中部学生会', '侍奉部', '番剧社团', '社团活动楼', '社团', '秀知院', '高中部'] },
    bureau_hq: { a: 'bureau', p: [565, 200], k: ['高层', '议事厅', '统筹部', '外务筹策局', '终末地', '监督部', '天师协力部', '宏山', '急救中心', '医疗总管', '云岿山'] },
    bureau_sec6: { a: 'bureau', p: [630, 222], k: ['对空六课', '六课', '武道部', '作战室', '顶层茶室', '档案封存', '古舞剑馆', '初生之土'] },
    bureau_vault: { a: 'bureau', p: [635, 290], k: ['金库', '防卫科', '反击部队', '反击执法', '中央三角', '共鸣者', '调查组', '隔离带'] },
    bureau_ops: { a: 'bureau', p: [560, 300], k: ['暗面特勤', '暗部', '战术人形', '萨姆', '装甲', '整备库', '404', '天朝防卫队', '特种防卫队', '审讯室', '地铁'] },
    bureau_anime: { a: 'bureau', p: [505, 245], k: ['咒术高专', '公安对魔', '对魔课', '超能力', '暗面协力', '暗面联络', '特异对策'] },
    shrine_narukami: { a: 'shrine', p: [150, 225], k: ['鸣神大社', '大社本殿', '大社', '社务所', '天守神域', '天守净土', '海祇', '八重堂', '结界', '参道', '地脉井', '石阶'] },
    shrine_mountain: { a: 'shrine', p: [88, 330], k: ['后山', '静竹', '绝云间', '梦州', '星月别院', '古林别院', '木叶', '精灵', '灵脉聚节点', '温泉大宅', '仙居'] },
    shrine_chapel: { a: 'shrine', p: [200, 372], k: ['圣堂', '礼拜堂', '至深之处', '七丘', '星象神殿', '隐海修会', '祈祷'] },
    ct_theater: { a: 'chinatown', p: [372, 345], k: ['星环演艺', '演艺', '大剧院', '丽都', '星海音乐厅', '音乐厅', '歌剧院', 'K/DA', '排练厅'] },
    ct_maid: { a: 'chinatown', p: [460, 440], k: ['女仆咖啡', '美食工坊', '试吃', '甜品', '美发沙龙', '格里特', '商店街', '花店', '夜市'] },
    ct_akiba: { a: 'chinatown', p: [492, 368], k: ['秋叶原', 'Livehouse', '电玩', '地下偶像', '妄想天使', '录音棚', '街机', '零件街', '芯片', '手办'] },
    ct_salon: { a: 'chinatown', p: [372, 425], k: ['沙龙', '粉色妖精', '伊甸园', '翡翠', '绯月', '幽阁', '暗巷', '雅室', '拍场'] },
    rhodes_med: { a: 'rhodes', p: [585, 540], k: ['医疗部', '干员', '石棺', '母女驻地', '重装防卫', '东京分部', '接驳站'] },
    rhodes_lab: { a: 'rhodes', p: [512, 548], k: ['生命科学', '占星', '历史', '世界树', '梦境', '观测室', '银月'] },
    rhodes_lib: { a: 'rhodes', p: [540, 610], k: ['发条', '人偶', '工坊', '图书馆', '禁书库', '特摄'] },
    sz_jade: { a: 'special_zone', p: [835, 388], k: ['群玉阁', '总督府', '建设理事会', '理事会', '月海亭', '瑝珑', '令尹', '昭明商会', '往生堂', '轨道电梯', '接驳坪', '参事府', '执政商馆'] },
    sz_embassy: { a: 'special_zone', p: [808, 440], k: ['使馆', '贝洛伯格', '奥赫玛', '狼群', '枢密院', '媚华国际', '代表处'] },
    port_donghuang: { a: 'port', p: [598, 818], k: ['东煌', '督察馆', '逸仙', '镇守府', '天守主殿', '樱花茶室', '港务内务', '内务楼', '和风雅苑'] },
    port_dock: { a: 'port', p: [680, 832], k: ['海滨长廊', '码头', '栈桥', '港务大楼', '港务纪律', '演武场', '甲板', '跑道', '泊位', '编组站', '港区宿舍'] },
    port_shrine: { a: 'port', p: [622, 875], k: ['船坞', '商业街', '沙滩', '龙神', '温泉馆', '牧场', '观测礁'] }
  };
  // 地标：参与地点解析，并作为地图小字。
  const LANDMARKS = [
    { id: 'shinjuku', name: '新宿', a: 'chinatown', p: [335, 335], k: ['新宿'] },
    { id: 'shibuya', name: '涩谷', a: 'chinatown', p: [350, 458], k: ['涩谷', '涉谷'] },
    { id: 'ginza', name: '银座', a: 'bureau', p: [650, 395], k: ['银座'] },
    { id: 'tower', name: '东京塔', a: 'rhodes', p: [492, 505], k: ['东京塔'] },
    { id: 'seawalk', name: '临海漫步道', a: 'port', p: [575, 740], k: ['临海漫步道', '漫步道'] }
  ];

  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const r1 = n => Math.round(n * 10) / 10;
  const ptsAttr = pts => pts.map(p => p[0] + ',' + p[1]).join(' ');

  function bbox(poly) {
    const xs = poly.map(p => p[0]), ys = poly.map(p => p[1]);
    return { x0: Math.min(...xs), y0: Math.min(...ys), x1: Math.max(...xs), y1: Math.max(...ys) };
  }

  function bestIndex(text, kws) {
    let idx = -1, len = 0;
    for (const k of kws) {
      const i = text.indexOf(k);
      if (i >= 0 && (idx < 0 || i < idx || (i === idx && k.length > len))) { idx = i; len = k.length; }
    }
    return { idx, len };
  }
  function longest(text, kws) {
    let len = 0;
    for (const k of kws) if (k.length > len && text.includes(k)) len = k.length;
    return len;
  }
  function detectArea(text) {
    let best = null;
    for (const id of Object.keys(AREA_KW)) {
      const m = bestIndex(text, AREA_KW[id]);
      if (m.idx < 0) continue;
      if (!best || m.idx < best.idx || (m.idx === best.idx && m.len > best.len)) best = { id, idx: m.idx, len: m.len };
    }
    return best ? best.id : '';
  }

  // 自由文本地点 → {area, sub, x, y, label}；解析不了返回 null。
  function locate(text) {
    const s = String(text || '').trim();
    if (!s || OFFMAP_KW.some(k => s.includes(k))) return null;
    const area = detectArea(s);
    // 先只看「·」之后的具体点名，避免城区全名里的字样（如“鸣神大社”）抢占子分区。
    const dot = s.indexOf('·');
    const pick = t => {
      const cands = Object.keys(SUBS).map(id => ({ id, a: SUBS[id].a, p: SUBS[id].p, len: longest(t, SUBS[id].k) }))
        .concat(LANDMARKS.map(l => ({ id: 'lm_' + l.id, a: l.a, p: l.p, len: longest(t, l.k), lm: true })))
        .filter(x => x.len > 0 && (!area || x.a === area));
      cands.sort((x, y) => y.len - x.len);
      return cands[0];
    };
    const hit = (dot >= 0 && pick(s.slice(dot + 1))) || pick(s);
    if (hit) return { area: hit.a, sub: hit.lm ? '' : hit.id, x: hit.p[0], y: hit.p[1], label: s };
    if (!area) return null;
    return { area, sub: '', x: AREAS[area].c[0], y: AREAS[area].c[1], label: s };
  }

  // 同点多人按六边形环错开：第 1 圈 6 个，第 2 圈 12 个……
  function spread(n, r) {
    const out = [[0, 0]];
    for (let ring = 1; out.length < n; ring++) {
      const cnt = ring * 6;
      for (let i = 0; i < cnt && out.length < n; i++) {
        const t = (i / cnt) * Math.PI * 2 + ring * 0.4;
        out.push([r1(Math.cos(t) * r * ring), r1(Math.sin(t) * r * ring)]);
      }
    }
    return out.slice(0, n);
  }

  function landOf(areaId) { return AREAS[areaId] && AREAS[areaId].island ? areaId : 'main'; }
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  // 路线折点：岛与本岛、岛与岛之间都经由各自的大桥。
  function routePts(from, to) {
    const a = [from.x, from.y], b = [to.x, to.y];
    const la = landOf(from.area), lb = landOf(to.area);
    if (la === lb) return [a, b];
    const pts = [a];
    if (la !== 'main') pts.push(BRIDGES[la][1], BRIDGES[la][0]);
    if (lb !== 'main') pts.push(BRIDGES[lb][0], BRIDGES[lb][1]);
    pts.push(b);
    return pts;
  }
  function pathLen(pts) { let s = 0; for (let i = 1; i < pts.length; i++) s += dist(pts[i - 1], pts[i]); return s; }

  const CAR_SPEED = { 跑车: 90, 长轿: 60, 直升机: 200, 浮空车: 200, 游艇: 50 };
  // 出行方式与车程（分钟）。跨海步行不可用；游艇只往返临海城区；宇宙飞船不用于城内。
  function eta(from, to, ownedCars) {
    if (!from || !to) return [];
    const roadKm = pathLen(routePts(from, to)) * KM_PER_UNIT * 1.25;
    const airKm = dist([from.x, from.y], [to.x, to.y]) * KM_PER_UNIT;
    const cross = landOf(from.area) !== landOf(to.area);
    const mins = (km, v) => Math.max(1, Math.round(km / v * 60));
    const out = [
      { key: 'walk', icon: '🚶', label: '步行', km: r1(roadKm), min: mins(roadKm, 5), fare: 0, ok: !cross, why: cross ? '跨海无法步行' : '' },
      { key: 'maglev', icon: '🚝', label: '磁浮环线', km: r1(roadKm), min: mins(roadKm, 60) + 5, fare: Math.min(15, 8 + Math.round(roadKm / 4)), ok: true, why: '' },
      { key: 'taxi', icon: '🚕', label: '专车', km: r1(roadKm), min: mins(roadKm, 40), fare: Math.round(20 + roadKm * 6), ok: true, why: '' }
    ];
    for (const car of ownedCars || []) {
      if (!car || car.kind === '宇宙飞船') continue;
      const v = CAR_SPEED[car.kind];
      if (!v) continue;
      const fly = car.kind === '直升机' || car.kind === '浮空车';
      const yacht = car.kind === '游艇';
      const ok = !yacht || (COASTAL.has(from.area) && COASTAL.has(to.area) && from.area !== to.area);
      const km = fly || yacht ? airKm : roadKm;
      out.push({ key: 'car:' + car.id, icon: car.icon || '🚗', label: car.id, km: r1(km), min: mins(km, v), fare: 0, ok, why: ok ? '' : '游艇只往返临海城区', own: true });
    }
    return out;
  }
  function fastest(opts) {
    return (opts || []).filter(o => o.ok).sort((a, b) => a.min - b.min || a.fare - b.fare)[0] || null;
  }

  // 城区视野：包围盒放大 1.6 倍，居中。
  function areaView(id) {
    const A = AREAS[id];
    if (!A) return { x: 0, y: 0, w: SIZE };
    const b = bbox(A.poly);
    const w = Math.max(280, Math.max(b.x1 - b.x0, b.y1 - b.y0) * 1.6);
    return clampView({ x: (b.x0 + b.x1) / 2 - w / 2, y: (b.y0 + b.y1) / 2 - w / 2, w });
  }
  function clampView(v) {
    const w = Math.min(1100, Math.max(160, +v.w || SIZE));
    const x = Math.min(SIZE - w * 0.3, Math.max(-w * 0.7 + 0, +v.x || 0));
    const y = Math.min(SIZE - w * 0.3, Math.max(-w * 0.7 + 0, +v.y || 0));
    return { x: r1(x), y: r1(y), w: r1(w) };
  }
  function viewBox(v, aspect) {
    const k = aspect > 0 ? aspect : 1;
    const h = v.w * k;
    return [r1(v.x), r1(v.y + v.w / 2 - h / 2), r1(v.w), r1(h)].join(' ');
  }

  function curvePath(pts) {
    if (pts.length < 2) return '';
    let d = 'M' + pts[0][0] + ',' + pts[0][1];
    for (let i = 1; i < pts.length; i++) {
      const a = pts[i - 1], b = pts[i];
      const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = b[0] - a[0], dy = b[1] - a[1];
      d += ' Q' + r1(mx - dy * 0.12) + ',' + r1(my + dx * 0.12) + ' ' + b[0] + ',' + b[1];
    }
    return d;
  }

  function baseLayer(defs, at) {
    const land = '<polygon class="zmp-land" points="' + ptsAttr(MAINLAND) + '"/>';
    const islands = ['academy', 'special_zone'].map(id => '<polygon class="zmp-land" points="' + ptsAttr(AREAS[id].poly) + '"/>').join('');
    const contours = [70, 50, 30].map((r, i) => '<ellipse class="zmp-contour" cx="130" cy="290" rx="' + (r * 1.4) + '" ry="' + r + '"' + (i === 2 ? ' style="stroke-opacity:.9"' : '') + '/>').join('');
    const rivers = '<path class="zmp-river" d="M520,0 C540,120 600,200 610,300 S660,380 682,400"/><path class="zmp-river" d="M0,610 C150,570 300,610 470,650 S560,700 572,690"/>';
    const roads = '<path class="zmp-road" d="M140,300 L430,390 L570,255 L690,372"/><path class="zmp-road" d="M430,390 L545,570 L628,566"/><path class="zmp-road" d="M545,570 L560,700 L625,840"/>';
    const bridges = Object.keys(BRIDGES).map(id => { const [a, b] = BRIDGES[id]; return '<line class="zmp-bridge" x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '"/>'; }).join('');
    const maglev = '<path class="zmp-rail" d="M430,390 L570,255 L690,372 L825,405 L775,620 L628,566 L545,570 Z"/><path class="zmp-rail" d="M545,570 L625,840"/><path class="zmp-rail" d="M430,390 L140,300"/>';
    const elevator = '<line class="zmp-elev" x1="845" y1="392" x2="845" y2="250"/><g transform="' + at(845, 250) + '"><text class="zmp-emo" y="-2" text-anchor="middle">🏯</text><text class="zmp-lm" x="10" y="-4">群玉阁 · 轨道电梯</text></g>';
    return defs + '<rect class="zmp-sea" x="-1200" y="-1200" width="3400" height="3400"/>' + land + islands + rivers + contours + roads + maglev + bridges + elevator;
  }

  // opt: {view, aspect, mapDef, sel, showSubs, me, avatars, bubbles, markers, route}
  // 点状符号按屏幕像素绘制：px = 每屏幕像素对应的地图单位（按 360px 宽估算），缩放后保持大小不变。
  function svg(opt) {
    const o = opt || {};
    const view = o.view || { x: 0, y: 0, w: SIZE };
    const px = Math.round((o.px > 0 ? o.px : view.w / 360) * 1000) / 1000;
    const at = (x, y) => 'translate(' + r1(x) + ',' + r1(y) + ') scale(' + px + ')';
    const defs = '<defs><linearGradient id="zmpSeaL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe3ec"/><stop offset="1" stop-color="#ffd0de"/></linearGradient>'
      + '<linearGradient id="zmpSeaD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d1619"/><stop offset="1" stop-color="#151012"/></linearGradient>'
      + '<clipPath id="zmpClip" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5"/></clipPath></defs>';
    const defMap = {};
    (o.mapDef || []).forEach(d => { defMap[d.id] = d; });
    const areas = Object.keys(AREAS).map(id => {
      const A = AREAS[id], d = defMap[id] || { name: id, icon: '' };
      const on = o.sel === id ? ' on' : '';
      return '<g class="zmp-area' + on + '" data-zarea="' + id + '"><polygon points="' + ptsAttr(A.poly) + '" fill="' + A.color + '"/>'
        + '<text class="zmp-alabel" transform="' + at(A.c[0], A.c[1] - 22 * px) + '" text-anchor="middle">' + esc(d.icon) + ' ' + esc(view.w > 600 ? A.short : d.name) + '</text></g>';
    }).join('');
    const subs = o.showSubs ? Object.keys(SUBS).filter(id => o.showSubs === true || o.showSubs === SUBS[id].a).map(id => {
      const S = SUBS[id], d = defMap[S.a], sd = d && (d.subs || []).find(x => x.id === id);
      return '<g class="zmp-sub" data-zsub="' + S.a + '|' + id + '" transform="' + at(S.p[0], S.p[1]) + '"><circle r="5"/>'
        + '<text class="zmp-slabel" y="-9" text-anchor="middle">' + esc(sd ? sd.name : id) + '</text></g>';
    }).join('') : '';
    const lms = view.w > 700 ? '' : LANDMARKS.map(l => '<g class="zmp-lmg" transform="' + at(l.p[0], l.p[1]) + '"><circle class="zmp-lmdot" r="2.5"/><text class="zmp-lm" x="5" y="3.5">' + esc(l.name) + '</text></g>').join('');
    const route = o.route && o.route.length > 1 ? '<path class="zmp-route" d="' + curvePath(o.route) + '"/><g transform="' + at(o.route[o.route.length - 1][0], o.route[o.route.length - 1][1]) + '"><circle class="zmp-dest" r="8"/></g>' : '';
    const markers = (o.markers || []).map(m => '<g class="zmp-mk ' + esc(m.cls || '') + '" data-zmk="' + esc(m.key) + '" transform="' + at(m.x + (m.dx || 0) * px, m.y + (m.dy || 0) * px) + '"><circle r="11"/><text class="zmp-emo" text-anchor="middle" y="4.5">' + esc(m.icon) + '</text></g>').join('');
    const bubbles = (o.bubbles || []).map(b => '<g class="zmp-bub" data-zbub="' + esc(b.area) + '" transform="' + at(b.x, b.y) + '"><rect x="-21" y="-11" width="42" height="22" rx="11"/><text text-anchor="middle" y="4">👥' + b.n + '</text></g>').join('');
    // 同一锚点：已认识的逐个画头像，未认识的折叠成一个「?N」气泡（点击打开该子分区），整体在锚点下方环形错开。
    const groups = {};
    (o.avatars || []).forEach(a => { const k = a.x + ',' + a.y; (groups[k] = groups[k] || []).push(a); });
    const avs = Object.keys(groups).map(k => {
      const g = groups[k], known = g.filter(a => a.known || a.focus), unk = g.filter(a => !a.known && !a.focus);
      const items = known.slice();
      if (unk.length) items.push({ ghost: unk.length, sub: unk[0].sub, x: unk[0].x, y: unk[0].y });
      const off = spread(items.length, 25);
      const R = 11;
      return items.map((a, i) => {
        const tr = at(a.x + off[i][0] * px, a.y + (off[i][1] + 24) * px);
        if (a.ghost) return '<g class="zmp-av unk"' + (a.sub ? ' data-zsub="' + esc(a.sub) + '"' : '') + ' transform="' + tr + '"><circle class="zmp-ghost" r="' + R + '"/><text class="zmp-init" text-anchor="middle" y="4">?' + a.ghost + '</text><circle class="zmp-ring" r="' + R + '"/></g>';
        const inner = a.known
          ? '<circle r="' + R + '" fill="' + esc(a.color || '#ff8fb1') + '"/><text class="zmp-init" text-anchor="middle" y="4">' + esc((a.n || '?')[0]) + '</text>'
            + (a.img ? '<image href="' + esc(a.img) + '" x="-' + R + '" y="-' + R + '" width="' + (2 * R) + '" height="' + (2 * R) + '" clip-path="url(#zmpClip)" preserveAspectRatio="xMidYMin slice"/>' : '')
          : '<circle class="zmp-ghost" r="' + R + '"/><text class="zmp-init" text-anchor="middle" y="4">?</text>';
        return '<g class="zmp-av' + (a.known ? '' : ' unk') + (a.focus ? ' focus' : '') + '" data-zchar="' + esc(a.n) + '" transform="' + tr + '">' + inner + '<circle class="zmp-ring" r="' + R + '"/></g>';
      }).join('');
    }).join('');
    const me = o.me ? '<g class="zmp-me" transform="' + at(o.me.x, o.me.y) + '"><circle class="zmp-pulse" r="15"/><circle class="zmp-medot" r="6"/><text class="zmp-melabel" text-anchor="middle" y="-12">你在这里</text></g>' : '';
    return '<svg class="zmp-svg" id="zmpSvg" xmlns="http://www.w3.org/2000/svg" viewBox="' + viewBox(view, o.aspect) + '" preserveAspectRatio="xMidYMid meet">'
      + baseLayer(defs, at) + areas + lms + route + subs + markers + bubbles + avs + me + '</svg>';
  }

  return { SIZE, KM_PER_UNIT, AREAS, SUBS, LANDMARKS, BRIDGES, locate, detectArea, spread, eta, fastest, routePts, areaView, clampView, viewBox, svg, landOf };
})();
