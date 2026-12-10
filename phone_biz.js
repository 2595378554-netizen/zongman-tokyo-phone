// 星汉商馆。构建时嵌入宿主桥接层，沿用当前聊天的变量和楼层账本。
const BIZ_KEY = 'zm_biz_v1';
const bizAPI = (() => {
  const E = ZM_ENGINE;
  const byId = rows => Object.fromEntries(rows.map(row => [row.id, row]));
  const types = byId(E.BIZ_TYPES), slots = byId(E.BIZ_SLOTS), menus = byId(E.BIZ_MENUS);
  const events = byId(E.BIZ_EVENTS_POOL);
  const level = shop => E.BIZ_LEVELS[shop.lv - 1];
  const sources = { gift: '背包', odd: '奇物', rp: '剧情物品' };
  const dayOf = st => st.calendarDate || E.START_DATE_KEY;
  const fail = err => ({ ok: false, err });
  const emptyDaily = day => ({ day, visitors: {}, hosted: {}, events: {}, eventResolved: {} });
  const sum = (rows, amount) => rows.reduce((total, row) => total + amount(row), 0);
  function read(v = getV()) {
    // Detach the working copy, including nested staff and display cases, before any mutation.
    const b = JSON.parse(JSON.stringify(v[BIZ_KEY] || {}));
    b.shops = (Array.isArray(b.shops) ? b.shops : []).filter(s => s && slots[s.slotId] && types[s.typeId]);
    for (const s of b.shops) {
      s.id = s.slotId;
      s.lv = Math.min(5, Math.max(1, Math.trunc(Number(s.lv)) || 1));
      s.staff = Array.isArray(s.staff) ? s.staff : [];
      s.menus = Array.isArray(s.menus) ? s.menus.filter(id => menus[id]?.typeId === s.typeId) : [];
      if (!s.menus.length) s.menus.push(E.BIZ_MENUS.find(m => m.typeId === s.typeId && !m.cost).id);
      s.showcase = Array.isArray(s.showcase) ? s.showcase : [];
      s.daysOpen = Number(s.daysOpen) || 0;
      s.totalProfit = Number(s.totalProfit) || 0;
      s.reputation = Math.min(100, Math.max(0, Number(s.reputation ?? types[s.typeId].baseRep) || 0));
      s.settledDays = s.settledDays || {};
      if (s.lastOpenDay && !s.settledDays[s.lastOpenDay]) s.settledDays[s.lastOpenDay] = s.lastNet || true;
    }
    b.daily = Object.assign(emptyDaily(''), b.daily);
    b.logs = Array.isArray(b.logs) ? b.logs : [];
    return b;
  }
  function freeStarter(st, b = read()) {
    return Boolean(st && st.开局商铺) && !b.shops.some(s => s.slotId === 'xinghan_main');
  }
  function validName(value) {
    return typeof value === 'string' && Array.from(value.trim()).length >= 2 &&
      Array.from(value.trim()).length <= 18 && !/[\r\n\u0000-\u001f\u2028\u2029]/.test(value);
  }
  function trait(name, st) {
    const tag = E.BIZ_STAR_TAGS[name] || 'local', c = E.CHAR_MAP[name] || {};
    const generic = /神社|圣域/.test(c.loc) ? '神社茶席向导' : /港区|舰/.test(c.loc) ? '港湾迎宾' :
      /学园|学生/.test(c.loc + c.role) ? '学园联络员' : c.tier === '纯血天朝' ? '雅集主理' : '街区熟客向导';
    const labels = { maid: ['🎀', '看板女仆'], idol: ['🎤', '顶流吸客'], finance: ['💰', '精算掌柜'],
      fashion: ['👗', '高定审美'], guard: ['🛡️', '镇场护卫'], tea: ['🍵', '风雅疗愈'], tech: ['⚙️', '赛博极客'] };
    const [icon, label] = labels[tag] || ['🌟', generic];
    const phase = '①②③④'.indexOf(st.角色[name]?.阶段 || '①');
    return { tag, icon, label,
      flowBonus: tag === 'maid' || tag === 'idol' ? 0.18 : tag !== 'local' ? 0 : 0.10 + 0.02 * Math.max(0, phase),
      priceBonus: ({ fashion: 0.16, guard: 0.10, tea: 0.12 })[tag] || 0,
      costCut: tag === 'finance' ? 0.10 : 0, repBonus: tag === 'tea' ? 2 : 0, isGuard: tag === 'guard' };
  }
  function displayBonus({ src, name }) {
    if (src !== 'gift') return 0.10;
    const grade = ['SSR', 'SR', 'R'].find(g => (E.GIFT_POOL[g] || []).some(n => n === name || name.startsWith(n + '（')) ||
      new RegExp('(?:^|[（(【\\s])' + g + '(?:$|[）)】·\\s])').test(name));
    return ({ SSR: 0.12, SR: 0.10, R: 0.08 })[grade] || 0.06;
  }
  function pickEvent(shop, wx, seed) {
    const options = E.BIZ_EVENTS_POOL.filter(e => (e.wxTiers.includes('any') || e.wxTiers.includes(wx.tier)) &&
      (e.types.includes('any') || e.types.includes(shop.typeId)));
    const weight = e => (e.wxTiers.includes('any') ? 1 : 3) * (e.types.includes('any') ? 1 : 3);
    let roll = seed % sum(options, weight);
    return options.find(e => (roll -= weight(e)) < 0);
  }
  const weather = st => E.getWeather(dayOf(st), st.天气, st.时刻);
  const daySeed = (shop, st) => E.detHash('biz_day:' + dayOf(st) + ':' + shop.id);
  function preview(shop, st) {
    const lv = level(shop), type = types[shop.typeId], wx = weather(st);
    const event = shop.eventDay === dayOf(st) && events[shop.eventId] || pickEvent(shop, wx, daySeed(shop, st));
    const staff = shop.staff.map(name => trait(name, st)), menu = shop.menus.map(id => menus[id]);
    const menuBonus = sum(menu, m => m.grossBonus), base = lv.baseGross + menuBonus;
    const repMul = 0.85 + Math.min(100, Math.max(0, shop.reputation)) / 100 * 0.45;
    const staffFlow = sum(staff, t => t.flowBonus + (type.favTags.includes(t.tag) ? 0.06 : 0) +
      (t.tag === 'tech' && ['arcade', 'spa'].includes(type.id) ? 0.18 : 0));
    const staffPrice = sum(staff, t => t.priceBonus), showBonus = sum(shop.showcase, displayBonus);
    const wet = ['rain', 'extreme'].includes(wx.tier) || /雨|雪/.test(wx.name);
    const fair = wx.tier === 'scenic' || /晴|气爽/.test(wx.name);
    const wxMul = wx.tier === 'aether' ? 1.10 : wet ? (type.rainBonus ? 1.12 : 0.85) : fair ? 1.15 : 1;
    const gross = Math.round(base * repMul * (1 + staffFlow + staffPrice + showBonus) * wxMul);
    const costRate = Math.max(0.15, 0.28 - sum(staff, t => t.costCut)), cost = Math.round(gross * costRate);
    const guardWin = event.needGuard && staff.some(t => t.isGuard);
    const eventCash = event.cashDelta + (guardWin ? 600 : 0);
    const net = Math.min(lv.netCap, Math.max(150, gross - cost + eventCash));
    const repDelta = Math.min(100 - shop.reputation, event.repDelta + sum(menu, m => m.repBonus) +
      sum(staff, t => t.repBonus) + (guardWin ? 2 : 0));
    return { base, menuBonus, repMul, staffFlow, staffPrice, showBonus, wx, wxMul, gross, costRate,
      cost, event, guardWin, eventCash, net, netCap: lv.netCap, repDelta };
  }
  function feed(b, shop, st) {
    const day = dayOf(st), id = shop.id, seed = daySeed(shop, st);
    if (b.daily.day !== day) b.daily = emptyDaily(day);
    const d = b.daily;
    const busy = new Set(b.shops.flatMap(s => s.staff));
    const order = st.订单?.who || [];
    for (const n of (Array.isArray(order) ? order : [order])) busy.add(n);
    const slot = E.slotBucket(st.时刻);
    for (const entry of st.日程 || []) {
      if (!entry.done && entry.day === day && E.slotBucket(entry.slot) === slot) busy.add(entry.who);
    }
    const pool = E.CHARS_DEF.map(c => c[0]).filter(n => !busy.has(n));
    const local = E.MAP_DEF.find(a => a.id === slots[shop.slotId].area).subs.flatMap(s => s.chars || []);
    const prior = d.visitors[id] || [], picks = prior.filter(n => pool.includes(n));
    const choose = (preferred, salt) => {
      const options = preferred.filter(n => !picks.includes(n));
      if (options.length) picks.push(options[E.detHash(seed + ':' + salt) % options.length]);
    };
    if (picks.length < 2 && !picks.some(n => st.角色[n]?.已认识)) choose(pool.filter(n => st.角色[n]?.已认识), 'regular');
    if (picks.length < 2) choose(seed % 3 ? pool.filter(n => local.includes(n)) : pool, 'guest');
    while (picks.length < Math.min(2, pool.length)) choose(pool, 'extra' + picks.length);
    d.visitors[id] = picks;
    d.events[id] = d.events[id] || pickEvent(shop, weather(st), seed).id;
    // The shop snapshot carries its cached event so the preview needs only (shop, st).
    shop.eventDay = day; shop.eventId = d.events[id];
    return { visitors: picks, event: events[shop.eventId], hosted: d.hosted[id] || [], eventResolved: !!d.eventResolved[id] };
  }
  function dailyFeed(id) {
    const b = read(), shop = b.shops.find(s => s.id === id);
    if (!shop) return null;
    const before = JSON.stringify(b.daily), result = feed(b, shop, curState());
    if (before !== JSON.stringify(b.daily)) saveV(v => { v[BIZ_KEY] = b; });
    return result;
  }
  function achievementIds(shops) {
    const ids = [];
    if (shops.length) ids.push('first_shop');
    if (shops.some(s => level(s).vipRoom)) ids.push('shop_lv3');
    if (shops.length >= E.BIZ_MAX_SHOPS) ids.push('shop_empire');
    if (sum(shops, s => s.totalProfit) >= 50000) ids.push('shop_profit_50k');
    return ids;
  }
  function change(id, action) {
    const b = read(), st = curState(), shop = b.shops.find(s => s.id === id);
    if (id !== null && !shop) return fail('找不到这家店');
    const lines = [], vars = {}, result = action({ b, st, shop, lines, vars });
    if (result?.err) return result;
    const got = getV().zm_ach || [];
    const earned = achievementIds(b.shops).filter(key => !got.includes(key));
    if (earned.length) {
      vars.zm_ach = [...got, ...earned];
      for (const key of earned) {
        const a = E.ACHIEVEMENTS_DEF.find(x => x.id === key);
        if (st.钱包 !== '∞') lines.push(`钱包：+${a.reward}（成就解锁：${a.name}）`);
        lines.push(`经验：+${a.xp}`);
      }
    }
    const saved = ledgerPush(lines, v => Object.assign(v, vars, { [BIZ_KEY]: b }), true);
    return saved ? { ok: true, ...result, earned } : fail('保存未成功，请重试');
  }
  function charge(st, amount, why, lines) {
    if (st.钱包 === '∞' || !amount) return true;
    if (st.钱包 < amount) return false;
    lines.push(`钱包：-${amount}（${why}）`); return true;
  }
  function open({ slotId, typeId, customName } = {}) {
    return change(null, ({ b, st, lines }) => {
      const slot = slots[slotId];
      if (!Object.hasOwn(slots, slotId) || !slot.typeIds.includes(typeId)) return fail('请选择本铺位可用的业态');
      if (b.shops.some(s => s.slotId === slotId)) return fail('此铺位已开业');
      if (b.shops.length >= E.BIZ_MAX_SHOPS) return fail('最多同时经营三家店');
      if (st.等级 < slot.reqLv && !cheatCfg().unlockAll) return fail('龙脉权限等级不足');
      const free = slotId === 'xinghan_main' && freeStarter(st, b);
      if (customName != null && typeof customName !== 'string') return fail('请填写店名');
      const contract = free && st.开局商铺.typeId === typeId ? st.开局商铺.name : '';
      const name = customName?.trim() || (validName(contract) ? contract : types[typeId].name);
      if (!validName(name)) return fail('店名请输入 2～18 个字');
      if (!charge(st, free ? 0 : slot.cost, '盘店·' + name, lines)) return fail('余额不足');
      b.shops.push({ id: slotId, slotId, typeId, name, lv: 1, reputation: types[typeId].baseRep,
        staff: [], menus: [E.BIZ_MENUS.find(m => m.typeId === typeId && !m.cost).id], showcase: [],
        daysOpen: 0, totalProfit: 0, lastOpenDay: '', lastNet: 0, settledDays: {} });
      return { shopId: slotId };
    });
  }
  function upgrade(id) {
    return change(id, ({ shop, st, lines }) => {
      const next = E.BIZ_LEVELS[shop.lv];
      if (!next) return fail('已达到最高等级');
      if (!charge(st, next.upCost, '商铺装修·' + shop.name, lines)) return fail('余额不足');
      shop.lv++; shop.reputation = Math.min(100, shop.reputation + 5);
    });
  }
  function unlock(id, menuId) {
    return change(id, ({ shop, st, lines }) => {
      const m = menus[menuId];
      if (!m || m.typeId !== shop.typeId || shop.menus.includes(menuId)) return fail('招牌不可重复或跨店研发');
      if (shop.lv < m.reqLv || shop.menus.length >= level(shop).menuCap) return fail('请先升级店铺');
      if (!charge(st, m.cost, '研发·' + m.name, lines)) return fail('余额不足');
      shop.menus.push(m.id); shop.reputation = Math.min(100, shop.reputation + 2);
    });
  }
  function toggle(id, name) {
    return change(id, ({ b, st, shop }) => {
      if (shop.staff.includes(name)) { shop.staff = shop.staff.filter(n => n !== name); return; }
      if (!E.CHAR_MAP[name] || !st.角色[name]?.已认识) return fail('请先在剧情中结识她');
      if (b.shops.some(s => s.staff.includes(name))) return fail('她正在另一家店当班，请先撤班');
      if (shop.staff.length >= level(shop).staffCap) return fail('本店工位已满');
      shop.staff.push(name);
      for (const s of b.shops) if (b.daily.visitors[s.id]?.includes(name)) feed(b, s, st);
    });
  }
  function place(id, name, src) {
    return change(id, ({ shop, st, lines }) => {
      if (!Object.hasOwn(sources, src) || !st[sources[src]].includes(name)) return fail('行囊里没有这件物品');
      if (shop.showcase.length >= level(shop).showCap) return fail('展示柜已满');
      shop.showcase.push({ name, src }); lines.push(`${sources[src]}-：${name}`);
    });
  }
  function remove(id, idx, expected) {
    return change(id, ({ shop, st, lines }) => {
      const item = shop.showcase[idx];
      if (!Number.isInteger(idx) || !item || (expected && (expected.name !== item.name || expected.src !== item.src))) return fail('陈列已变动');
      if (item.src === 'rp' && st.剧情物品.includes(item.name)) return fail('行囊已有同名剧情物品，请先腾出位置');
      lines.push(`${sources[item.src]}+：${item.name}`); shop.showcase.splice(idx, 1);
    });
  }
  function settle(id) {
    return change(id, ({ b, st, shop, lines, vars }) => {
      const day = dayOf(st);
      if (shop.lastOpenDay === day || shop.settledDays[day]) return fail('本店今日已完成营业结算，请推进到次日后再开业');
      feed(b, shop, st);
      const p = preview(shop, st), v = getV();
      if (st.钱包 !== '∞') lines.push(`钱包：+${p.net}（商铺营业·${shop.name}）`);
      const xp = v.zm_biz_xp_day || {}, fav = v.zm_biz_fav_day || {}, rewarded = fav[day] || [];
      const gain = Math.max(0, Math.min(8, 16 - (xp[day] || 0)));
      if (gain > 0) lines.push(`经验：+${gain}`);
      vars.zm_biz_xp_day = { ...xp, [day]: (xp[day] || 0) + gain };
      const staff = shop.staff.filter(n => !rewarded.includes(n));
      staff.forEach(n => lines.push(`${n}：好感+1（商铺当班·免限）`));
      vars.zm_biz_fav_day = { ...fav, [day]: [...rewarded, ...staff] };
      shop.lastOpenDay = day; shop.settledDays[day] = shop.lastNet = p.net;
      shop.daysOpen++; shop.totalProfit += p.net; shop.reputation += p.repDelta;
      b.logs = [{ day, shopId: id, name: shop.name, net: p.net, gross: p.gross, cost: p.cost,
        event: p.event.title, repDelta: p.repDelta }, ...b.logs].slice(0, 20);
      return { net: p.net, xp: gain, repDelta: p.repDelta };
    });
  }
  function mark(id, name, day, eventId) {
    return change(id, ({ b, shop, st }) => {
      if (day && day !== dayOf(st)) return fail('日期已更新，请重新查看今日店务');
      const f = feed(b, shop, st);
      if (name !== null) {
        if (!f.visitors.includes(name) || f.hosted.includes(name)) return fail('今天已接待或访客已离店');
        b.daily.hosted[id] = [...f.hosted, name];
      } else {
        if (f.eventResolved || (eventId && f.event.id !== eventId)) return fail('这场店务已处理');
        b.daily.eventResolved[id] = true;
      }
    });
  }
  return {
    zmBiz: () => read(), zmBizCanFreeStarter: freeStarter, zmBizStaffTrait: (n, st = curState()) => trait(n, st),
    zmBizCalcPreview: preview, zmBizDailyFeed: dailyFeed, zmBizOpenShop: open,
    zmBizRename: (id, name) => change(id, ({ shop }) => { if (!validName(name)) return fail('店名请输入 2～18 个字'); shop.name = name.trim(); }),
    zmBizUpgrade: upgrade, zmBizUnlockMenu: unlock, zmBizToggleStaff: toggle, zmBizPlaceShowcase: place,
    zmBizRemoveShowcase: remove, zmBizShowBonus: displayBonus, zmBizSettleDay: settle,
    zmBizMarkHosted: (id, name, day) => typeof name === 'string' ? mark(id, name, day) : fail('请选择来访伙伴'), zmBizMarkEventResolved: (id, day, event) => mark(id, null, day, event),
    zmBizValuation: () => sum(read().shops, s => slots[s.slotId].cost + sum(E.BIZ_LEVELS.slice(0, s.lv), lv => lv.upCost) +
      sum(s.menus, id => menus[id].cost)), zmBizAchievementIds: () => achievementIds(read().shops)
  };
})();
