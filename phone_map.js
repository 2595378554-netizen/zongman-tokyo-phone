// 东京交互地图纯逻辑：几何、地点解析、车程估算、SVG 生成。不依赖 DOM，便于测试。
const ZmMap = (() => {
  "use strict";
  const SIZE = 1000, KM_PER_UNIT = 60 / SIZE;
  const ART = typeof ZM_MAP_ART !== 'undefined' ? ZM_MAP_ART : null;
  // 插画按原 1000 × 1000 世界坐标出血。仅修正显示位置，地点、距离、时间共用原逻辑。
  const FRAME = { x: -76, y: -268, w: 1152, h: 1536 };
  // 高清层沿用同一底图坐标。矩形为日景原稿上的像素范围，昼夜共用。
  const DETAILS = {
    shrine: [0,472,588,588], bureau: [668,433,600,450], chinatown: [400,742,600,450],
    rhodes: [578,1022,584,438], special_zone: [1056,790,576,432],
    port: [734,1416,640,480], academy: [980,1104,624,468]
  };
  function detailLayers(v) {
    if (!ART || !v || v.w >= 580) return [];
    const k = FRAME.w / 1752, cx = v.x + v.w / 2, cy = v.y + v.w / 2;
    const zoom = Math.min(1, (580 - v.w) / 116);
    const layers = [];
    for (const [id, [left, top, width, height]] of Object.entries(DETAILS)) {
      const x = FRAME.x + left*k, y = FRAME.y + top*k, w = width*k, h = height*k;
      // 只按视野中心选区，允许拖动穿过城区边界，不受上次点选的标签限制。
      const dist = Math.max(Math.abs((cx-x)/w - .5), Math.abs((cy-y)/h - .5));
      const opacity = zoom * Math.min(1, (.49-dist)/.15);
      if (opacity > 0) layers.push({ id, x, y, width:w, height:h, opacity });
    }
    return layers;
  }
  const CAPTIONS = {
    shrine: [168, 365], bureau: [556, 286], chinatown: [328, 467],
    special_zone: [823, 480], rhodes: [481, 651], academy: [785, 731], port: [603, 934]
  };
  const SHORT = {
    academy_seminar: '研讨会', academy_trinity: '三一学区', academy_torch: '星炬', academy_mmr: '校医室',
    academy_normal: '普通科', academy_anime: '高中部', bureau_hq: '统筹部', bureau_sec6: '对空六课',
    bureau_vault: '金库', bureau_ops: '暗面特勤', bureau_anime: '协力组', shrine_narukami: '鸣神大社',
    shrine_mountain: '后山仙居', shrine_chapel: '隐修圣堂', ct_theater: '星环剧院', ct_maid: '甜品街',
    ct_akiba: '秋叶原', ct_salon: '名流沙龙', rhodes_med: '医疗部', rhodes_lab: '观测室',
    rhodes_lib: '禁书库', sz_jade: '群玉阁', sz_embassy: '使馆区', port_donghuang: '镇守府',
    port_dock: '巡防码头', port_shrine: '龙神祠'
  };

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
    chinatown: ['星汉', '不夜城', '秋叶原', '涩谷', '涉谷', '歌剧院', '大剧院', '沙龙', '女仆', '甜品', '暗巷', '新宿', '白银侦探所'],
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
    shrine_mountain: { a: 'shrine', p: [88, 330], k: ['后山', '静竹', '绝云间', '梦州', '星月别院', '青华别院', '古林别院', '木叶', '精灵', '灵脉聚节点', '温泉大宅', '仙居'] },
    shrine_chapel: { a: 'shrine', p: [200, 372], k: ['圣堂', '礼拜堂', '至深之处', '七丘', '星象神殿', '隐海修会', '祈祷'] },
    ct_theater: { a: 'chinatown', p: [372, 345], k: ['星环演艺', '演艺', '大剧院', '丽都', '星海音乐厅', '音乐厅', '歌剧院', 'K/DA', '排练厅'] },
    ct_maid: { a: 'chinatown', p: [460, 440], k: ['女仆咖啡', '美食工坊', '试吃', '甜品', '美发沙龙', '格里特', '商店街', '花店', '夜市'] },
    ct_akiba: { a: 'chinatown', p: [492, 368], k: ['秋叶原', 'Livehouse', '电玩', '地下偶像', '妄想天使', '录音棚', '街机', '零件街', '芯片', '手办'] },
    ct_salon: { a: 'chinatown', p: [372, 425], k: ['沙龙', '粉色妖精', '伊甸园', '翡翠', '绯月', '幽阁', '暗巷', '白银侦探所', '侦探所', '雅室', '拍场'] },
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

  // 按昼夜插画量取的可点击轮廓、城区落点和住宅。全部使用与 FRAME 相同的世界坐标。
  const DISTRICTS = {
    academy: {
      c:[770,618], home:[842,557],
      poly:[[642,566],[670,536],[745,511],[807,495],[876,528],[906,568],[919,632],[890,679],[812,720],[725,717],[629,674],[619,624]]
    },
    bureau: {
      c:[555,207], home:[491,121],
      poly:[[417,140],[470,78],[519,115],[590,115],[626,78],[681,148],[689,224],[641,282],[540,284],[460,265],[413,221]]
    },
    shrine: {
      c:[152,294], home:[108,175],
      poly:[[-10,194],[87,146],[188,151],[247,219],[234,314],[173,369],[76,371],[-12,329]]
    },
    chinatown: {
      c:[405,386], home:[398,292],
      poly:[[260,324],[306,278],[404,243],[484,284],[555,364],[542,425],[449,468],[355,482],[263,440]]
    },
    rhodes: {
      c:[498,559], home:[483,590],
      poly:[[368,552],[427,468],[482,477],[565,442],[635,483],[636,535],[599,567],[574,623],[528,652],[450,625],[380,593]]
    },
    special_zone: {
      c:[817,377], home:[778,379],
      poly:[[707,364],[763,337],[845,309],[913,347],[934,395],[908,445],[830,474],[750,458],[706,422]]
    },
    port: {
      c:[595,826], home:[624,771],
      poly:[[459,832],[503,780],[604,741],[693,761],[764,824],[738,851],[671,885],[589,897],[506,877]]
    }
  };
  // 子地点钉在各自楼体、殿堂或栈桥上。学园校医室在操场北侧的独栋教学楼。
  const SITES = {
    academy_seminar:[766,596], academy_trinity:[738,540], academy_torch:[806,544],
    academy_mmr:[855,600], academy_normal:[711,647], academy_anime:[679,585],
    bureau_hq:[555,184], bureau_sec6:[627,133], bureau_vault:[645,222],
    bureau_ops:[471,133], bureau_anime:[471,222],
    shrine_narukami:[155,200], shrine_mountain:[34,204], shrine_chapel:[117,343],
    ct_theater:[369,444], ct_maid:[481,423], ct_akiba:[437,355], ct_salon:[292,409],
    rhodes_med:[588,525], rhodes_lab:[515,515], rhodes_lib:[523,608],
    sz_jade:[836,348], sz_embassy:[877,403],
    port_donghuang:[545,805], port_dock:[704,837], port_shrine:[556,867]
  };
  const PLACES = { shinjuku:[327,315], shibuya:[383,377], ginza:[496,169], tower:[430,535], seawalk:[640,810] };

  // 仅在绘制时统一转换旧坐标。角色、玩家、图钉和路线端点与按钮使用同一个落点。
  const anchors = new Map();
  for (const [id, s] of Object.entries(SUBS)) anchors.set(s.p.join(), SITES[id]);
  for (const l of LANDMARKS) anchors.set(l.p.join(), PLACES[l.id]);
  for (const [id, a] of Object.entries(AREAS)) {
    anchors.set(a.c.join(), DISTRICTS[id].c);
    anchors.set([a.c[0],a.c[1]+26].join(), DISTRICTS[id].home);
  }
  const artPoint = p => anchors.get(p.join()) || p;
  function artPosition(pos) {
    const [x,y] = artPoint([pos.x,pos.y]);
    return { ...pos, x, y };
  }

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

  // 插画按实际轮廓取景，示意图保留原视野。
  function areaView(id) {
    const A = ART ? DISTRICTS[id] : AREAS[id];
    if (!A) return { x: 0, y: 0, w: SIZE };
    const b = bbox(A.poly);
    const w = Math.max(280, Math.max(b.x1 - b.x0, b.y1 - b.y0) * (ART ? 1.16 : 1.6));
    return clampView({ x: (b.x0 + b.x1) / 2 - w / 2, y: (b.y0 + b.y1) / 2 - w / 2, w });
  }
  function clampView(v, aspect) {
    if (ART) {
      const k = aspect > 0 ? aspect : 1;
      const w = Math.min(1100, FRAME.h / k, Math.max(160, +v.w || SIZE));
      const mx = (FRAME.w - w) / 2;
      const my = (FRAME.h - w * k) / 2;
      const mid = (SIZE - w) / 2;
      return { x: Math.min(mid + mx, Math.max(mid - mx, +v.x || 0)),
               y: Math.min(mid + my, Math.max(mid - my, +v.y || 0)), w };
    }
    const w = Math.min(1100, Math.max(160, +v.w || SIZE));
    const x = Math.min(SIZE - w * 0.3, Math.max(-w * 0.7 + 0, +v.x || 0));
    const y = Math.min(SIZE - w * 0.3, Math.max(-w * 0.7 + 0, +v.y || 0));
    return { x: r1(x), y: r1(y), w: r1(w) };
  }
  function viewBox(v, aspect) {
    const k = aspect > 0 ? aspect : 1;
    if (ART) v = clampView(v, k);
    const h = v.w * k;
    return [r1(v.x), r1(v.y + v.w / 2 - h / 2), r1(v.w), r1(h)].join(' ');
  }

  // 闭合多边形 → 平滑曲线（Catmull-Rom 转三次贝塞尔），让海岸线和城区边界更像手绘。
  function smoothPath(pts, closed, t) {
    const k = (t == null ? 0.5 : t) / 3, n = pts.length;
    if (n < 3) return 'M' + pts.map(p => p.join(',')).join(' L');
    const P = i => closed ? pts[(i + n) % n] : pts[Math.max(0, Math.min(n - 1, i))];
    let d = 'M' + pts[0][0] + ',' + pts[0][1];
    for (let i = 0; i < (closed ? n : n - 1); i++) {
      const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2);
      d += ' C' + r1(p1[0] + (p2[0] - p0[0]) * k) + ',' + r1(p1[1] + (p2[1] - p0[1]) * k) + ' '
        + r1(p2[0] - (p3[0] - p1[0]) * k) + ',' + r1(p2[1] - (p3[1] - p1[1]) * k) + ' ' + p2[0] + ',' + p2[1];
    }
    return d + (closed ? 'Z' : '');
  }

  // 地标小插画（24×24 左右，原点在底部中心），颜色走 CSS 变量，两套主题自动换色。
  const ICONS = {
    torii: '<path class="ic-a" d="M-11,-15 Q0,-19 11,-15 L10,-12 L-10,-12Z"/><rect class="ic-a" x="-8" y="-12" width="2.6" height="12"/><rect class="ic-a" x="5.4" y="-12" width="2.6" height="12"/><rect class="ic-a" x="-9" y="-9" width="18" height="2"/>',
    tower: '<path class="ic-a" d="M0,-24 L4,-6 L7,0 L-7,0 L-4,-6Z"/><path class="ic-w" d="M-3,-8 L3,-8 M-1.6,-15 L1.6,-15" stroke-width="1.4"/><circle class="ic-b" cx="0" cy="-24" r="1.4"/>',
    clock: '<rect class="ic-a" x="-5" y="-20" width="10" height="20" rx="1"/><path class="ic-a" d="M-6,-20 L0,-26 L6,-20Z"/><circle class="ic-w" cx="0" cy="-13" r="3"/><rect class="ic-b" x="-11" y="-8" width="6" height="8"/><rect class="ic-b" x="5" y="-8" width="6" height="8"/>',
    pagoda: '<path class="ic-a" d="M-10,-6 L10,-6 L7,-10 L-7,-10Z M-8,-13 L8,-13 L5,-17 L-5,-17Z M-6,-20 L6,-20 L3,-24 L-3,-24Z"/><rect class="ic-b" x="-5" y="-6" width="10" height="6"/><rect class="ic-b" x="-3.5" y="-13" width="7" height="3"/><rect class="ic-b" x="-2.5" y="-20" width="5" height="3"/>',
    shield: '<path class="ic-a" d="M0,-24 L9,-20 L9,-11 Q9,-3 0,0 Q-9,-3 -9,-11 L-9,-20Z"/><path class="ic-w" d="M-4,-12 L-1,-9 L5,-16" stroke-width="2"/>',
    flask: '<path class="ic-a" d="M-3,-22 L3,-22 L3,-14 L9,-2 Q10,0 7,0 L-7,0 Q-10,0 -9,-2 L-3,-14Z"/><path class="ic-w" d="M-6,-5 L6,-5" stroke-width="1.6"/><circle class="ic-b" cx="2" cy="-3" r="1.4"/>',
    lantern: '<rect class="ic-b" x="-1" y="-24" width="2" height="4"/><ellipse class="ic-a" cx="0" cy="-12" rx="8" ry="9"/><path class="ic-w" d="M-8,-12 L8,-12 M-4,-20 Q-6,-12 -4,-4 M4,-20 Q6,-12 4,-4" stroke-width="1"/><rect class="ic-b" x="-3" y="-3.5" width="6" height="3.5"/>',
    lighthouse: '<path class="ic-a" d="M-4,-20 L4,-20 L6,0 L-6,0Z"/><path class="ic-w" d="M-4.6,-13 L4.6,-13 M-5.4,-6 L5.4,-6" stroke-width="2.2"/><rect class="ic-b" x="-3" y="-24" width="6" height="4"/><path class="ic-glow" d="M3,-22 L14,-27 L14,-17Z"/>',
    ship: '<path class="ic-a" d="M-12,-5 L12,-5 L8,0 L-9,0Z"/><rect class="ic-b" x="-6" y="-11" width="9" height="6"/><rect class="ic-a" x="-1" y="-16" width="3" height="5"/>'
  };
  const AREA_ICON = { shrine: 'torii', chinatown: 'lantern', bureau: 'shield', rhodes: 'flask', academy: 'clock', special_zone: 'pagoda', port: 'lighthouse' };
  const icon = (name, tr, cls) => '<g class="zmp-ic ' + (cls || '') + '" transform="' + tr + '">' + (ICONS[name] || '') + '</g>';

  function curvePath(pts) {
    if (pts.length < 2) return '';
    let d = 'M' + pts[0][0] + ',' + pts[0][1];
    for (let i = 1; i < pts.length; i++) {
      const a = pts[i - 1], b = pts[i];
      if (ART && ((a === PIER[0] && b === PIER[1]) || (a === PIER[1] && b === PIER[0]) ||
                  (a === PIER[2] && b === PIER[3]) || (a === PIER[3] && b === PIER[2]))) {
        d += ' L' + b[0] + ',' + b[1];
        continue;
      }
      const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = b[0] - a[0], dy = b[1] - a[1];
      d += ' Q' + r1(mx - dy * 0.12) + ',' + r1(my + dx * 0.12) + ' ' + b[0] + ',' + b[1];
    }
    return d;
  }

  function baseLayer(defs, at) {
    if (ART) {
      const photo = theme => '<image class="zmp-art ' + theme + '" x="' + FRAME.x + '" y="' + FRAME.y + '" width="' + FRAME.w + '" height="' + FRAME.h + '" preserveAspectRatio="none" data-paint="' + theme + '"/>';
      const rail = 'M144 312 C262 326 334 374 404 387 S496 234 560 248 S600 373 728 396';
      const train = '<g class="zmp-express"><rect x="-12" y="-4" width="24" height="8" rx="4" fill="#fff" stroke="#344d72" stroke-width="1.4"/><path stroke="#e46677" stroke-width="2.6" d="M-9 0H9"/><animateMotion dur="22s" repeatCount="indefinite" rotate="auto" path="' + rail + '"/></g>';
      const wake = '<g class="zmp-ferry"><path d="M-35 -5 L0 0 -35 5" fill="none" stroke="#f2fcff" stroke-width="1.8" opacity=".7"/><path fill="white" stroke="#467baf" d="M-9 -4H5L13 0 5 4H-9Z"/><rect x="-6" y="-2" width="9" height="4" fill="#3999ba"/><animateMotion dur="49s" repeatCount="indefinite" rotate="auto" path="M1070 740 Q920 744 833 935 T640 1280"/></g>';
      return defs + '<g class="zmp-sketch">' + sketchLayer(at) + '</g>' + photo('day') + photo('night') + train + wake;
    }
    return defs + sketchLayer(at);
  }

  function sketchLayer(at) {
    const coast = smoothPath(MAINLAND.slice(2, -1), false, 0.6);
    const landD = 'M-400,-400 L1400,-400 L1400,190 ' + coast.replace(/^M/, 'L') + ' L500,1400 L-400,1400Z';
    const isl = id => smoothPath(AREAS[id].poly.map(p => [p[0] + (p[0] - AREAS[id].c[0]) * 0.18, p[1] + (p[1] - AREAS[id].c[1]) * 0.18]), true, 0.7);
    // 浅滩（外描粗边）+ 陆地本体（纸纹滤镜）。
    const shoal = '<path class="zmp-shoal" d="' + coast + '"/>' + ['academy', 'special_zone'].map(id => '<path class="zmp-shoal" d="' + isl(id) + '"/>').join('');
    const land = '<path class="zmp-land" d="' + landD + '"/>' + ['academy', 'special_zone'].map(id => '<path class="zmp-land" d="' + isl(id) + '"/>').join('');
    const waves = [[760, 180], [900, 300], [930, 520], [880, 760], [800, 900], [930, 900], [700, 960], [960, 660]].map(([x, y]) => '<path class="zmp-wave" d="M' + x + ',' + y + ' q8,-6 16,0 t16,0 t16,0"/>').join('');
    const park = [[230, 560, 70, 40], [300, 220, 40, 26], [420, 700, 60, 34], [150, 820, 90, 50]].map(([x, y, rx, ry]) => '<ellipse class="zmp-park" cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '"/>').join('');
    const contours = [92, 70, 50, 30, 14].map(r => '<path class="zmp-contour" d="' + smoothPath([[130 - r * 1.5, 292], [130 - r * 0.6, 292 - r * 1.05], [130 + r * 0.8, 292 - r * 0.9], [130 + r * 1.45, 296], [130 + r * 0.5, 292 + r * 1.0], [130 - r * 0.9, 292 + r * 0.85]], true, 0.8) + '"/>').join('');
    const rivers = '<path class="zmp-river" d="M520,-20 C540,120 600,200 610,300 S660,380 690,398"/><path class="zmp-river" d="M-20,610 C150,570 300,610 470,650 S560,700 585,700"/>';
    const roadD = ['M140,300 C260,330 330,360 430,390 S520,300 570,255 S650,330 690,372', 'M430,390 C470,470 500,520 545,570 S600,570 628,566', 'M545,570 C552,640 556,690 575,740 S610,800 625,840', 'M140,300 C120,420 180,560 230,560'];
    const roads = roadD.map(d => '<path class="zmp-road-c" d="' + d + '"/>').join('') + roadD.map(d => '<path class="zmp-road" d="' + d + '"/>').join('');
    const bridges = Object.keys(BRIDGES).map(id => { const [a, b] = BRIDGES[id]; const L = 'x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '"'; return '<line class="zmp-bridge-c" ' + L + '/><line class="zmp-bridge" ' + L + '/>'; }).join('');
    const railD = 'M430,390 C480,330 530,280 570,255 C620,300 660,350 690,372 C740,380 790,395 825,405 C820,480 800,560 775,620 C720,600 670,575 628,566 C600,568 570,570 545,570 C500,500 460,440 430,390Z';
    const maglev = '<path class="zmp-rail-c" d="' + railD + '"/><path class="zmp-rail" d="' + railD + '"/><path class="zmp-rail" d="M545,570 C560,680 590,770 625,840"/><path class="zmp-rail" d="M430,390 C330,350 230,320 140,300"/>'
      + '<g class="zmp-train"><rect x="-9" y="-3.5" width="18" height="7" rx="3.5"/><animateMotion dur="26s" repeatCount="indefinite" rotate="auto" path="' + railD + '"/></g>';
    const ships = '<g class="zmp-boat" transform="translate(860,780)">' + ICONS.ship + '<animateTransform attributeName="transform" type="translate" values="860,780;760,880;860,780" dur="60s" repeatCount="indefinite"/></g>'
      + '<g class="zmp-boat" transform="translate(930,300) scale(.8)">' + ICONS.ship + '<animateTransform attributeName="transform" type="translate" values="930,300;920,460;930,300" dur="48s" repeatCount="indefinite"/></g>';
    const elevator = '<line class="zmp-elev-glow" x1="845" y1="392" x2="845" y2="-400"/><line class="zmp-elev" x1="845" y1="392" x2="845" y2="-400"/><g transform="' + at(845, 330) + '"><text class="zmp-lm" x="8" y="0">轨道电梯</text></g>';
    const vignette = '<rect class="zmp-vig" x="-1200" y="-1200" width="3400" height="3400" fill="url(#zmpVig)"/>';
    return '<rect class="zmp-sea" x="-1200" y="-1200" width="3400" height="3400"/><rect class="zmp-seatex" x="-1200" y="-1200" width="3400" height="3400" fill="url(#zmpWaves)"/>' + waves + ships + shoal + land + park + rivers + contours + roads + maglev + bridges + elevator + vignette;
  }

  function stampPin(m) {
    const glyph = m.cls === 'sched'
      ? '<path d="M-5 -4H5V5H-5Z M-5 -1H5 M-2.5 -6V-3 M2.5 -6V-3"/>'
      : m.cls?.startsWith('bounty')
      ? '<circle r="5"/><circle r="1.6"/><path d="M2 -2L6 -6"/>'
      : '<path d="M-6 0L0 -5.5 6 0M-4.5 -1V5H-1V1H1V5H4.5V-1"/>';
    return '<title>'+esc(m.title || m.key)+'</title><g class="zmp-symbol" transform="translate(0,-19)"><circle r="13" fill="transparent"/><path class="zmp-token" d="M0 15L-5 9A10.5 10.5 0 1 1 5 9Z"/><g stroke="#fff" fill="none" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">'+glyph+'</g></g>';
  }

  // 按屏幕像素排版。名称、人数、住宅入口共享一条标牌，图钉和头像避开已占用的位置。
  function atlasLayout(o, view, px, at, defMap) {
    const rects = [], tags = [], links = [], attached = new Set();
    const expanded = o.showSubs && view.w < 610;
    const bounds = viewBox(view, o.aspect).split(' ').map(Number);
    const reserve = (x, y, w, h) => rects.push([x, y, (w/2 + 2) * px, (h/2 + 2) * px]);
    const near = (x, y, w, h, keepVisible = true) => {
      // 优先保持原坐标，之后寻找最近的空位。
      let best = [x, y], score = Infinity;
      const test = (cx, cy, distance) => {
        const margin = Math.min(cx - bounds[0] - w * px / 2, bounds[0] + bounds[2] - cx - w * px / 2,
          cy - bounds[1] - h * px / 2, bounds[1] + bounds[3] - cy - h * px / 2);
        const cost = distance + (keepVisible ? Math.min(50, Math.max(0, 3 - margin / px)) * 2 : 0);
        if (cost >= score || rects.some(([a,b,r,s]) => Math.abs(cx-a) < r + w*px/2 && Math.abs(cy-b) < s + h*px/2)) return;
        best = [cx,cy]; score = cost;
      };
      test(x,y,0);
      for (let r=10;r<=180 && score>r;r+=10) {
        for (let i=0;i<16;i++) {
          const a = i * Math.PI / 8;
          test(x+Math.cos(a)*r*px,y+Math.sin(a)*r*px,r);
        }
      }
      reserve(best[0],best[1],w,h);
      return best;
    };
    const connect = (x,y,a,b) => {
      if (Math.hypot(a-x,b-y) < px*17) return;
      links.push('<path class="zmp-lead" d="M'+r1(x)+','+r1(y)+'L'+r1(a)+','+r1(b)+'"/>');
    };
    const names = Object.keys(AREAS);
    const hits = names.map(id => '<path class="zmp-region" data-zarea="'+id+'" d="'+smoothPath(DISTRICTS[id].poly,true,.55)+'"/>').join('');
    if (o.me) reserve(o.me.x,o.me.y,13,13);
    if (expanded) {
      const spots = Object.entries(SUBS).filter(([,s]) => o.showSubs===true || s.a===o.showSubs);
      // 先给每个固定落点留位，避免另一个标签、头像或任务图钉盖住点击入口。
      for (const [id] of spots) reserve(...SITES[id],13,13);
      for (const [id,S] of spots) {
        const [x,y]=SITES[id], name=SHORT[id] || id;
        const full = (defMap[S.a]?.subs || []).find(s=>s.id===id)?.name || name;
        const w = name.length * 12 + 16;
        // 建筑已拖出视野时，标签随它移走，避免吸附在屏幕边缘指向别处。
        const visible = x>=bounds[0] && x<=bounds[0]+bounds[2] && y>=bounds[1] && y<=bounds[1]+bounds[3];
        const [a,b]=near(x,y-21*px,w,23,visible);
        connect(x,y,a,b);
        tags.push('<g class="zmp-spot" data-zsub="'+S.a+'|'+id+'"><title>'+esc(full)+'</title>'
          +'<g transform="'+at(x,y)+'"><circle r="12" fill="transparent"/><circle r="4.5" class="zmp-pearl"/></g>'
          +'<g transform="'+at(a,b)+'"><rect class="zmp-tag-bg" x="'+(-w/2)+'" y="-11" width="'+w+'" height="22" rx="7"/><text y="4" text-anchor="middle">'+esc(name)+'</text></g></g>');
      }
    }
    for (const id of names) {
      if (expanded && (o.showSubs===true || o.showSubs===id)) continue;
      const A=AREAS[id], count=(o.bubbles||[]).find(b=>b.area===id);
      const home=(o.markers||[]).find(m=>m.area===id && (m.cls==='sale'||m.cls==='house'));
      const title=A.short, w=title.length*12.5+18+(count?25:0), hw=home?23:0;
      const [cx,cy]=CAPTIONS[id];
      const ww=(w+hw)/2;
      const x=view.w>=960 ? Math.max((ww+4)*px,Math.min(1000-(ww+4)*px,cx)) : cx;
      const [a,b]=near(x,cy,w+hw,25);
      const start=-ww;
      let tag='<g class="zmp-plaque'+(o.me?.area===id?' here':'')+'" transform="'+at(a,b)+'"><g data-zarea="'+id+'">'
        +'<rect class="zmp-tag-bg" x="'+start+'" y="-12.5" width="'+w+'" height="25" rx="8"/>'
        +'<text x="'+(start+9)+'" y="4.3">'+esc(title)+'</text>';
      if (count) tag+='<g data-zbub="'+id+'"><rect class="zmp-count" x="'+(start+w-25)+'" y="-9" width="21" height="18" rx="6"/><text class="zmp-count-t" text-anchor="middle" x="'+(start+w-14.5)+'" y="3.8">'+count.n+'</text></g>';
      tag+='</g>';
      if (home) {
        attached.add(home);
        tag+='<g class="zmp-home '+home.cls+'" data-zmk="'+esc(home.key)+'" transform="translate('+(ww-10)+',0)"><title>'+esc(home.title)+'</title><rect x="-10" y="-11" width="20" height="22" rx="7"/><path d="M-6 0L0 -5.5 6 0M-4.5 -1V5H-1V1H1V5H4.5V-1"/></g>';
      }
      tags.push(tag+'</g>');
    }
    if (view.w < 520) {
      for (const l of LANDMARKS) {
        if (o.sel && l.a !== o.sel) continue;
        const [x,y]=PLACES[l.id], [a,b]=near(x,y,l.name.length*11+12,16);
        tags.push('<text class="zmp-place" transform="'+at(a,b)+'" text-anchor="middle" y="3.5">'+esc(l.name)+'</text>');
      }
    }
    const pin = m => {
      const [x,y]=near(m.x,m.y-21*px,24,27);
      connect(m.x,m.y,x,y);
      return at(x,y+19*px);
    };
    const face = (x,y,dx,dy) => {
      const [a,b]=near(x+dx*px,y+dy*px,29,29);
      connect(x,y,a,b);
      return at(a,b);
    };
    return {hits, tags:tags.join(''), links, pin, face, attached};
  }

  // 从两幅画中量出的桥头。路线过桥时沿着桥面走，不改变里程计算。
  const PIER = [[643,371],[729,398],[595,562],[662,589]];
  function artRoute(pts) {
    const source = [...BRIDGES.special_zone,...BRIDGES.academy];
    return pts.map(p=>PIER[source.indexOf(p)] || artPoint(p));
  }

  // opt: {view, aspect, mapDef, sel, showSubs, me, avatars, bubbles, markers, route}
  // 点状符号按屏幕像素绘制：px = 每屏幕像素对应的地图单位（按 360px 宽估算），缩放后保持大小不变。
  function svg(opt) {
    const o = { ...opt };
    if (ART) {
      if (o.me) o.me = artPosition(o.me);
      if (o.avatars) o.avatars = o.avatars.map(artPosition);
      if (o.markers) o.markers = o.markers.map(artPosition);
      if (o.route) o.route = artRoute(o.route);
    }
    const view = o.view || { x: 0, y: 0, w: SIZE };
    const px = Math.round((o.px > 0 ? o.px : view.w / 360) * 1000) / 1000;
    const at = (x, y) => 'translate(' + r1(x) + ',' + r1(y) + ') scale(' + px + ')';
    const defs = '<defs><linearGradient id="zmpSeaL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe3ec"/><stop offset="1" stop-color="#ffd0de"/></linearGradient>'
      + '<linearGradient id="zmpSeaD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b1530"/><stop offset="1" stop-color="#0d0a18"/></linearGradient>'
      + '<pattern id="zmpWaves" width="40" height="22" patternUnits="userSpaceOnUse"><path class="zmp-wpat" d="M0,11 q10,-7 20,0 t20,0"/></pattern>'
      + '<radialGradient id="zmpVig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></radialGradient>'
      + '<radialGradient id="zmpGlow"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      + '<filter id="zmpShadow" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="1.2" stdDeviation="1.4" flood-color="#5a1a33" flood-opacity=".35"/></filter>'
      + '<filter id="zmpNeon" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
      + '<clipPath id="zmpClip" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5"/></clipPath></defs>';
    const defMap = {};
    (o.mapDef || []).forEach(d => { defMap[d.id] = d; });
    const layout = ART && atlasLayout(o, view, px, at, defMap);
    const areas = layout ? layout.hits : Object.keys(AREAS).map(id => {
      const A = AREAS[id], d = defMap[id] || { name: id, icon: '' };
      const on = o.sel === id ? ' on' : '';
      const label = view.w > 600 ? A.short : d.name;
      const pw = label.length * 12 + 34;
      const dd = smoothPath(A.poly, true, 0.55);
      return '<g class="zmp-area' + on + '" data-zarea="' + id + '" style="--ac:' + A.color + '"><path class="zmp-aglow" d="' + dd + '"/><path class="zmp-afill" d="' + dd + '"/>'
        + icon(AREA_ICON[id], at(A.c[0], A.c[1] - 34 * px), 'big')
        + '<g class="zmp-alabel" transform="' + at(A.c[0], A.c[1] - 22 * px) + '"><rect x="' + (-pw / 2) + '" y="-9" width="' + pw + '" height="18" rx="9"/><circle class="zmp-adot" cx="' + (-pw / 2 + 9) + '" cy="0" r="3.5"/><text x="5" y="4" text-anchor="middle">' + esc(label) + '</text></g></g>';
    }).join('');
    const subs = layout ? layout.tags : o.showSubs ? Object.keys(SUBS).filter(id => o.showSubs === true || o.showSubs === SUBS[id].a).map(id => {
      const S = SUBS[id], d = defMap[S.a], sd = d && (d.subs || []).find(x => x.id === id);
      return '<g class="zmp-sub" data-zsub="' + S.a + '|' + id + '" transform="' + at(S.p[0], S.p[1]) + '"><circle class="zmp-hit" r="13"/><rect class="zmp-sdot" x="-4.5" y="-4.5" width="9" height="9" rx="2" transform="rotate(45)"/>'
        + '<text class="zmp-slabel" y="-9" text-anchor="middle">' + esc(sd ? sd.name : id) + '</text></g>';
    }).join('') : '';
    const lms = layout ? '' : view.w > 700 ? icon('tower', at(492, 505), 'mini') : LANDMARKS.map(l => '<g class="zmp-lmg" transform="' + at(l.p[0], l.p[1]) + '">' + (l.id === 'tower' ? icon('tower', 'scale(.8)', 'mini') : '<circle class="zmp-lmdot" r="2.5"/>') + '<text class="zmp-lm" x="6" y="3.5">' + esc(l.name) + '</text></g>').join('');
    const points = o.route;
    const route = points && points.length > 1 ? '<path class="zmp-route-c" d="' + curvePath(points) + '"/><path class="zmp-route" d="' + curvePath(points) + '"/><g transform="' + at(...points[points.length - 1]) + '"><circle class="zmp-dest" r="8"/></g>' : '';
    const markers = (o.markers || []).filter(m => !layout || !layout.attached.has(m)).map(m => {
      const tr = layout ? layout.pin(m) : at(m.x + (m.dx || 0) * px, m.y + (m.dy || 0) * px);
      return '<g class="zmp-mk ' + esc(m.cls || '') + '" data-zmk="' + esc(m.key) + '" transform="' + tr + '">' + stampPin(m) + '</g>';
    }).join('');
    const bubbles = layout ? '' : (o.bubbles || []).map(b => '<g class="zmp-bub" data-zbub="' + esc(b.area) + '" transform="' + at(b.x, b.y) + '"><rect x="-21" y="-11" width="42" height="22" rx="11"/><circle class="zmp-bubic" cx="-10" cy="-2.5" r="3"/><path class="zmp-bubic" d="M-15.5,6 Q-10,-1 -4.5,6Z"/><text text-anchor="middle" x="5" y="4.2">' + b.n + '</text></g>').join('');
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
        const tr = layout ? layout.face(a.x,a.y,off[i][0],off[i][1]+24) : at(a.x + off[i][0] * px, a.y + (off[i][1] + 24) * px);
        if (a.ghost) return '<g class="zmp-av unk"' + (a.sub ? ' data-zsub="' + esc(a.sub) + '"' : '') + ' transform="' + tr + '"><circle class="zmp-ghost" r="' + R + '"/><text class="zmp-init" text-anchor="middle" y="4">?' + a.ghost + '</text><circle class="zmp-ring" r="' + R + '"/></g>';
        const inner = a.known
          ? '<circle r="' + R + '" fill="' + esc(a.color || '#ff8fb1') + '"/><text class="zmp-init" text-anchor="middle" y="4">' + esc((a.n || '?')[0]) + '</text>'
            + (a.img ? '<image href="' + esc(a.img) + '" x="-' + R + '" y="-' + R + '" width="' + (2 * R) + '" height="' + (2 * R) + '" clip-path="url(#zmpClip)" preserveAspectRatio="xMidYMin slice"/>' : '')
          : '<circle class="zmp-ghost" r="' + R + '"/><text class="zmp-init" text-anchor="middle" y="4">?</text>';
        const tag = !ART && a.known && view.w < 300 ? '<g class="zmp-ntag"><rect x="' + (-(a.n.length * 5.5 + 8) / 2) + '" y="' + (R + 2) + '" width="' + (a.n.length * 5.5 + 8) + '" height="12" rx="6"/><text y="' + (R + 11) + '" text-anchor="middle">' + esc(a.n) + '</text></g>' : '';
        return '<g class="zmp-av' + (a.known ? '' : ' unk') + (a.focus ? ' focus' : '') + (a.tier ? ' t-' + esc(a.tier) : '') + '" data-zchar="' + esc(a.n) + '" transform="' + tr + '"><circle class="zmp-halo" r="' + (R + 3.5) + '"/>' + inner + '<circle class="zmp-ring" r="' + R + '"/>' + tag + '</g>';
      }).join('');
    }).join('');
    const me = o.me ? '<g class="zmp-me" transform="' + at(o.me.x, o.me.y) + '"><circle class="zmp-pulse" r="15"/><circle class="zmp-pulse p2" r="15"/><circle class="zmp-mehalo" r="10"/><circle class="zmp-medot" r="6"/><g class="zmp-metag"><rect x="12" y="-8" width="54" height="16" rx="8"/><path d="M12.5,-4 L8,0 L12.5,4Z"/><text text-anchor="middle" x="39" y="3.5">你在这里</text></g></g>' : '';
    return '<svg class="zmp-svg" id="zmpSvg" xmlns="http://www.w3.org/2000/svg" viewBox="' + viewBox(view, o.aspect) + '" preserveAspectRatio="xMidYMid meet">'
      + baseLayer(defs, at) + areas + lms + route + (layout ? layout.links.join('') : '') + subs + markers + bubbles + avs + me + '</svg>';
  }

  return { SIZE, KM_PER_UNIT, AREAS, SUBS, LANDMARKS, BRIDGES, locate, detectArea, spread, eta, fastest, routePts, areaView, clampView, viewBox, detailLayers, svg, landOf };
})();
