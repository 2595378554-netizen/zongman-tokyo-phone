# -*- coding: utf-8 -*-
"""综漫东京2077 · 龙脉密约手机 v3 完整前端 UI（完整复刻原版高质感界面 + 6部位混搭 + 55+侍奉 + 盲盒/资产/拍卖/娱乐城）"""

PHONE_UI_JS = r"""
(function () {
  "use strict";
  const E = window.zmEngine ? window.zmEngine() : null;
  const $v = document.getElementById('view');
  const rosterCount = E ? E.CHARS_DEF.length : 0;
  const activeRosterCount = st => (st && st.角色) ? Object.keys(st.角色).length : rosterCount;

  /* ===== 金额友好格式化（1万以上写X万，与原版一致） ===== */
  function fmtMoney(n) {
    if (n === '∞' || n === Infinity) return '∞';
    const x = Number(n || 0);
    if (!isFinite(x)) return '0';
    const a = Math.abs(x), sg = x < 0 ? '-' : '';
    if (a >= 10000 && a % 100 === 0) return sg + String(Math.round(a / 100) / 100).replace(/\.0+$/, '') + '万';
    return sg + a.toLocaleString('en-US');
  }
  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function rnd(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function animOn() { return !document.documentElement.classList.contains('no-anim'); }

  function toast(m) {
    UI.lastToast = { m, t: Date.now() };
    const t = document.getElementById('toast');
    if (t) t.textContent = m;
    else {
      const d = document.createElement('div');
      d.style.cssText = 'position:fixed;left:50%;bottom:66px;transform:translateX(-50%);background:rgba(34,24,32,.92);color:#ffd6e5;padding:7px 14px;border-radius:18px;font-size:12px;z-index:9999;box-shadow:0 6px 20px rgba(0,0,0,.35)';
      d.textContent = m; document.body.appendChild(d); setTimeout(() => d.remove(), 2400);
    }
  }
  function floatMoney(amt, tag) {
    if (!animOn()) return;
    const d = document.createElement('div'); d.className = 'lr-float-money';
    d.textContent = (amt >= 0 ? '+¥' : '-¥') + fmtMoney(Math.abs(amt)) + (tag ? ' · ' + tag : '');
    document.body.appendChild(d); setTimeout(() => d.remove(), 1200);
  }
  function showStamp(txt, hot) {
    if (!animOn()) return;
    const d = document.createElement('div'); d.className = 'lr-stamp' + (hot ? ' hot' : '');
    d.textContent = txt; document.body.appendChild(d); setTimeout(() => d.remove(), 920);
  }

  /* ===== 原生 SVG 图标套件（与原版一致） ===== */
  const SVG_IC = {
    backup: '<svg class="lric" viewBox="0 0 24 24" aria-hidden="true"><path class="du" d="M5 4h11l3 3v13a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4z"/><path d="M5 4h11l3 3v13a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4zM8 4v5h7V4M8 21v-7h8v7"/></svg>',
    charlink: '<svg class="lric" viewBox="0 0 24 24" aria-hidden="true"><circle class="du" cx="9" cy="8" r="3.5"/><path d="M14 20v-1.5a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4V20"/><circle cx="9" cy="8" r="3.5"/><path d="M15 9h6M18 6l3 3-3 3"/></svg>',
    biz: '<svg class="lric" viewBox="0 0 24 24" aria-hidden="true"><path class="du" d="M4 10h16v11H4z"/><path d="M3 10l2-6h14l2 6a3 3 0 0 1-4 2 3 3 0 0 1-5 0 3 3 0 0 1-5 0 3 3 0 0 1-4-2zM5 13v8h14v-8M9 21v-6h5v6"/></svg>',
    home: '<svg class="lric" viewBox="0 0 24 24"><path class="du" d="M4 11l8-7 8 7v9a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/><path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h3.5v-6.5h5V21H18a1 1 0 0 0 1-1V9.5"/></svg>',
    date: '<svg class="lric" viewBox="0 0 24 24"><path class="du" d="M12 21s-7-4.5-9-9.5C1.5 7.5 4.5 4 8 4c2 0 3.4 1.1 4 2.4C12.6 5.1 14 4 16 4c3.5 0 6.5 3.5 5 7.5-2 5-9 9.5-9 9.5z"/><path d="M12 20.5s-7-4.4-8.8-9.1C1.8 7.6 4.6 4.5 8 4.5c1.9 0 3.3 1 4 2.3.7-1.3 2.1-2.3 4-2.3 3.4 0 6.2 3.1 4.8 6.9-1.8 4.7-8.8 9.1-8.8 9.1z"/></svg>',
    sms: '<svg class="lric" viewBox="0 0 24 24"><path class="du" d="M4 5h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H9l-5 3v-3a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M21 11.5a8.5 8.5 0 0 1-8.5 8.5 8.7 8.7 0 0 1-3.8-.9L3 21l1.9-5.7A8.5 8.5 0 1 1 21 11.5z"/><circle cx="9" cy="11.5" r=".8" fill="currentColor"/><circle cx="12.5" cy="11.5" r=".8" fill="currentColor"/><circle cx="16" cy="11.5" r=".8" fill="currentColor"/></svg>',
    her: '<svg class="lric" viewBox="0 0 24 24"><circle class="du" cx="9.5" cy="8" r="3.8"/><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7.5" r="3.5"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 4.13a3.5 3.5 0 0 1 0 6.74"/></svg>',
    bag: '<svg class="lric" viewBox="0 0 24 24"><rect class="du" x="4" y="8" width="16" height="13" rx="2"/><path d="M6 8h12l1 12a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1L6 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    cal: '<svg class="lric" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M16 3v4M8 3v4M3 10h18"/><path d="M8 14h2M14 14h2M8 17.5h2"/></svg>',
    ach: '<svg class="lric" viewBox="0 0 24 24"><path d="M7 4h10v6a5 5 0 0 1-10 0V4z"/><path d="M7 6H4v2a3 3 0 0 0 3 3M17 6h3v2a3 3 0 0 1-3 3"/><path d="M12 15v4M8 21h8"/></svg>',
    map: '<svg class="lric" viewBox="0 0 24 24"><path d="M12 21s-6-5.3-6-10a6 6 0 1 1 12 0c0 4.7-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>',
    sg: '<svg class="lric" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3"/><circle cx="8" cy="12" r="1.5" fill="currentColor"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/><circle cx="16" cy="12" r="1.5" fill="currentColor"/></svg>',
    wallet: '<svg class="lric" viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18"/><circle cx="16.5" cy="14.5" r="1.2" fill="currentColor"/></svg>',
    me: '<svg class="lric" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M5 20a7 7 0 0 1 14 0"/></svg>',
    smsset: '<svg class="lric" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.01a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.01a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>',
    theme: '<svg class="lric" viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    update: '<svg class="lric" viewBox="0 0 24 24"><path d="M21 12a9 9 0 0 1-15.3 6.4"/><path d="M3 12a9 9 0 0 1 15.3-6.4"/><path d="M18.3 2.5v3.2h-3.2"/><path d="M5.7 21.5v-3.2h3.2"/></svg>',
    twist: '<svg class="lric" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="8.5" cy="8.5" r="1.3" fill="currentColor"/><circle cx="15.5" cy="8.5" r="1.3" fill="currentColor"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/><circle cx="8.5" cy="15.5" r="1.3" fill="currentColor"/><circle cx="15.5" cy="15.5" r="1.3" fill="currentColor"/></svg>',
    roster: '<svg class="lric" viewBox="0 0 24 24"><path class="du" d="M4 5h16v14H4z"/><path d="M4 5h16v14H4zM8 9h8M8 13h5M15 13l1.5 1.5L19 12"/></svg>',
    cheat: '<svg class="lric" viewBox="0 0 24 24"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    th_auto: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 3v18a9 9 0 0 0 0-18z" fill="currentColor" stroke="none"/></svg>',
    th_dark: '<svg viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    th_light: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
  };
  const MICO_TINT = {
    biz: ['#fff4da', '#905316', 'rgba(203,148,52,.20)', '#ffd487'],
    cal: ['#eef4ff', '#3b82f6', 'rgba(59,130,246,.18)', '#93c5fd'],
    ach: ['#fff8e6', '#d97706', 'rgba(217,119,6,.18)', '#fcd34d'],
    sg: ['#fdf4ff', '#c026d3', 'rgba(192,38,211,.18)', '#f0abfc'],
    map: ['#ecfeff', '#0891b2', 'rgba(8,145,178,.18)', '#67e8f9'],
    wallet: ['#fff1f2', '#e11d48', 'rgba(225,29,72,.18)', '#fda4af'],
    me: ['#fff0f6', '#ec4899', 'rgba(236,72,153,.18)', '#f9a8d4'],
    smsset: ['#f3f4f6', '#4b5563', 'rgba(156,163,175,.18)', '#d1d5db'],
    theme: ['#eef2ff', '#6366f1', 'rgba(99,102,241,.18)', '#a5b4fc'],
    charlink: ['#fdf2f8', '#db2777', 'rgba(219,39,119,.18)', '#f9a8d4'],
    backup: ['#eff6ff', '#2563eb', 'rgba(37,99,235,.18)', '#93c5fd'],
    update: ['#ecfdf5', '#059669', 'rgba(16,185,129,.18)', '#6ee7b7'],
    twist: ['#fef2f2', '#dc2626', 'rgba(220,38,38,.18)', '#fca5a5'],
    roster: ['#faf5ff', '#9333ea', 'rgba(147,51,234,.20)', '#d8b4fe'],
    cheat: ['#fff7ed', '#ea580c', 'rgba(234,88,12,.18)', '#fdba74']
  };

  /* ===== 全局 UI 状态 ===== */
  const UI = {
    view: 'home', nav: 'home', _lastNav: '', _lastPk: '', _prevV: 'home',
    hist: [], _keepHist: false, _rv: '', _rvId: '', _rvNav: 'home', _navDir: '', _wantScroll: null,
    ffOpen: false, homeFolds: { recent: false, news: false, rec: true, bounty: false },
    dateFilt: 'ok', dateQ: '', multi: false, sel: [],
    blind: false, random: false, rec: null,
    bHours: 2, bPlace: '', bCall: '', bCar: '', bMirSpot: '', bForms: {},
    oMode: 'set', oSel: '默认约会装', oCustom: '', mixTab: '上衣', mixSel: {},
    aSel: [], aCustom: '', mOpen: { 'o:Lv1 · 好看日常': true, 'a:Lv1 · 亲密接触': true, 'a:Lv1 · 擦边动手': true },
    pmOn: false, pmVenue: '', pmCustom: '', pmTier: 4000, pmAdds: [], pmAddC: '', cpSel: '',
    twistDraft: null, twistFilter: 'mix', twistBindBounty: true,
    fAmin: '', fAmax: '', fJob: '', fPer: '', fLook: '', fOth: '',
    smsTab: 'dm', smsQ: '', chatWith: '', chatDraft: {}, grpWith: '', momFilt: 'all', momCompose: false, momReplyId: '',
    forumBoard: 'all', forumCompose: false, forumPostBoard: 'city', forumReplyId: '', forumHandle: '', forumExp: {},
    herFilt: 'known', herArea: 'all', herQ: '', girl: '', gOpen: '', gSrc: 'bag', gBag: -1, gTier: 1, gText: '', gSay: '',
    rosterQ: '', rosterOpen: {}, rosterDraft: null, rosterBusy: false,
    bagSeg: 'bag', bagSub: 'items', itemFilt: 'all', tradeTab: 'shop', gachaAI: false, aiBusy: '', estateFilt: 'all', estAddOpen: false, estAddType: '房', houseId: '', gres: '', mres: '', gsK: -1, gsTo: '', gsSay: '',
    useK: -1, useTo: '', useText: '', suK: -1, suTo: '', suText: '', manual: '', cpK: -1, cpTo: '', cpTxt: '',
    mapArea: 'academy', zmpView: null, zmpSel: '', zmpFilt: 'all', zmpLayers: { char: true, sched: true, bounty: true, house: true }, zmpDest: '', zmpMode: '', zmpFocus: '', sgTab: 'slot', sgBet: 50, sgMsg: '选个筹码，试试今天的龙脉手气吧！', sgLog: [], sgBusy: false, sgResCls: '', bj: null,
    sgFx: {
      slot: { reels: ['🍒', '💎', '🐉'], win: '', hi: [0, 0, 0] },
      rou: { deg: 0, num: null, col: '', win: false },
      dice: { vals: [4, 5, 3], sum: 12, win: false, rolled: false },
      omi: { state: 'idle', rank: '', desc: '', delta: 0 }
    },
    achTab: 'ach', calDay: '', calAdd: false, calEdit: '', calParty: false, calAll: false,
    bountyConfirm: '',
    updBusy: '', updRes: null,
    lastToast: null, fetchedModels: [], fetchingModels: false, editBuiltin: false, grpAtOpen: false, grpDraft: '', chatMemoOpen: false, grpMemoOpen: false
  };

  /* ===== 辅助读取/保存扩展数据 ===== */
  function extV() { return (window.zmGetV ? window.zmGetV() : {}) || {}; }
  function patchExt(fn) { if (window.zmPatchV) window.zmPatchV(fn); }
  function assetD() {
    const a = extV().zm_assets || {};
    return { cars: Array.isArray(a.cars) ? a.cars : [], houses: Array.isArray(a.houses) ? a.houses : [], keys: a.keys || {} };
  }
  function cheatD() { return window.zmCheatCfg ? window.zmCheatCfg() : { infMoney: false, maxLv: false, unlockAll: false, unlockAllMenu: false, favCap: E.DEFAULT_FAV_CAP || 20, skipGate: false }; }
  function lvOk(st, req) {
    const ch = cheatD();
    if (ch.maxLv) return true;
    return (st.等级 || 1) >= req;
  }
  const STAGE_REQ_TXT = { 1: '防线①', 2: '防线②(破25)', 3: '防线③(破50)', 4: '防线④(破75)', 5: '终极誓约(破100)' };
  function charStageTier(st, c) {
    if (!c) return 1;
    const ch = cheatD();
    const stIdx = Math.max(0, ['①', '②', '③', '④'].indexOf(c.阶段 || '①'));
    const brk = +c.突破 || 0;
    let tier = brk >= 4 ? 5 : Math.max(stIdx + 1, Math.min(4, brk + 1));
    if (ch.skipGate || (st && st.无视卡点)) {
      const f = +c.好感 || 0;
      const byFav = f >= 100 ? 5 : f >= 75 ? 4 : f >= 50 ? 3 : f >= 25 ? 2 : 1;
      tier = Math.max(tier, byFav);
    }
    return tier;
  }
  function isVowFree(st, c) {
    if (!c || (+c.好感 || 0) < 100) return false;
    if (E && typeof E.isVowFree === 'function' && E.isVowFree(st, c)) return true;
    const ch = cheatD();
    return (+c.突破 || 0) >= 4 || !!(ch.skipGate || (st && st.无视卡点));
  }
  function isVowOrder(st, ord) {
    if (!ord) return false;
    if (ord.vow) return true;
    const who = Array.isArray(ord.who) ? ord.who : (ord.who ? [ord.who] : []);
    return who.length > 0 && who.every(n => isVowFree(st, st && st.角色 && st.角色[n]));
  }
  function isHourlyCoupon(name) {
    const ci = cpInfo(name);
    return ci.g === 'book' && !ci.prem && (ci.k.some(k => /免费|半价|多人/.test(k)) || /免费|半价|多人/.test(String(name || '')));
  }
  function menuCheck(st, reqLv, reqStage, curStage) {
    const ch = cheatD();
    if (ch.unlockAllMenu) return { ok: true, why: '' };
    const lvNeed = reqLv || 1;
    const stNeed = reqStage || lvNeed;
    const lvPass = lvOk(st, lvNeed);
    const stPass = curStage === null || curStage >= stNeed;
    if (lvPass && stPass) return { ok: true, why: '' };
    if (!lvPass && !stPass) return { ok: false, why: `需Lv${lvNeed}且${STAGE_REQ_TXT[stNeed]}` };
    if (!lvPass) return { ok: false, why: `需Lv${lvNeed}` };
    return { ok: false, why: `需${STAGE_REQ_TXT[stNeed]}` };
  }
  function cpInfo(name) {
    return (E.COUPONS_DEF || []).find(c => c.k.some(k => String(name).includes(k))) || { k: [], i: '🎟', g: 'any', d: '使用后按券面效果执行' };
  }
  function askCoupon(cp, target) {
    const before = target && window.zmState().角色[target].醋意;
    const title = target ? `🛡 安抚${target}` : `🎟 使用 ${cp}`;
    const text = target
      ? `【使用特权券】我对${target}使用了一张「${cp}」。（终端已扣券，仅她的醋意由 ${before} 降至 ${Math.max(0, before - 2)}，状态更新中无需重复记账。她会如何回应这份安抚？）`
      : `【使用特权券】我使用了一张「${cp}」（${cpInfo(cp).d}），请立即在当前剧情中生效！（特权生效后，在场角色会作何反应，局势将如何展开？）`;
    askSheet(text, title, () => {
      const live = window.zmState();
      if (!live.优惠券.includes(cp)) { toast('这张券已用完'); return false; }
      if (target && (!before || live.角色[target].醋意 !== before)) {
        toast('醋意已变化，请重新选择'); return false;
      }
      UI.cpK = -1;
      const line = target ? `平息醋意：${target}｜${cp}` : `优惠券-：${cp}`;
      if (!window.zmLedger([line])) { toast('用券保存失败'); return false; }
      render();
    }, false, '放进输入框或发送都会消耗 1 张券，关闭弹窗可取消。');
  }
  function colOf(n) { return (E.CHAR_MAP[n] && E.CHAR_MAP[n].color) || '#d4547f'; }
  function charFormObj(n, overrideId) {
    if (!E || typeof E.currentCharForm !== 'function') return null;
    const st = typeof window.zmState === 'function' ? window.zmState() : null;
    return E.currentCharForm(st, n, overrideId);
  }
  function charImgKey(n, preferPortrait, formId) {
    const f = charFormObj(n, formId);
    if (!f || !f.imgKey || !E) return n;
    const map = preferPortrait ? E.PORTRAIT_MAP : E.AVATAR_MAP;
    if (map && map[f.imgKey]) return f.imgKey;
    return n;
  }
  function charFormHasArt(f, portrait) {
    if (!f || !f.imgKey || !E) return false;
    const map = portrait ? E.PORTRAIT_MAP : E.AVATAR_MAP;
    return !!(map && map[f.imgKey]);
  }
  function setCharForm(n, formId) {
    if (!E || typeof E.resolveCharForm !== 'function') return;
    const f = E.resolveCharForm(n, formId);
    if (!f) return;
    window.zmLedger([`${n}：形态→${f.name}`]);
    toast(`✨ ${n} 已切换为「${f.name}（${f.height}）」`);
    render();
  }
  function formSwitchHtml(n, activeId, mode) {
    if (!E || typeof E.getCharForms !== 'function') return '';
    const cfg = E.getCharForms(n);
    if (!cfg || !Array.isArray(cfg.forms) || cfg.forms.length < 2) return '';
    const cur = charFormObj(n, activeId) || cfg.forms[0];
    const attr = mode === 'book' ? 'data-bform' : 'data-cform';
    const missingOwn = !charFormHasArt(cur, true);
    return `<div class="form-sw">
      <div class="form-sw-hd"><span>✨ 双形态切换${mode === 'book' ? ' · ' + esc(n) : ''}</span><small>${esc(cur.badge || cur.name)} · ${esc(cur.height || '')}</small></div>
      <div class="form-sw-row">${cfg.forms.map(f => `<button type="button" class="form-btn ${f.id === cur.id ? 'on' : ''}" ${attr}="${esc(n)}|${esc(f.id)}"><b>${esc(f.name)}</b><small>${esc(f.short || f.height || '')}</small></button>`).join('')}</div>
      ${missingOwn ? `<div class="form-note">🖼️ 该形态暂未放入专属立绘（<code>portraits/${esc(cur.imgKey)}.webp</code>），当前先回退显示默认立绘，放图构建后自动切换。</div>` : ''}
    </div>`;
  }
  function characterImageUrl(n, idx, portrait) {
    if (!E) return '';
    const files = portrait ? E.PORTRAIT_MAP : E.AVATAR_MAP;
    const bases = portrait ? E.PORTRAIT_BASES : E.AVATAR_BASES;
    const file = files[n], base = bases[idx];
    return file && base ? base + encodeURIComponent(file) + '?v=' + E.ART_REVISION : '';
  }
  window.__zmImgErr = function (img) {
    if (!img) return;
    const nm = img.getAttribute('data-nm') || '';
    const nxt = (+img.getAttribute('data-try') || 0) + 1;
    const portrait = img.getAttribute('data-portrait') === '1';
    const u = characterImageUrl(nm, nxt, portrait);
    if (u) { img.setAttribute('data-try', String(nxt)); img.src = u; return; }
    if (portrait) {
      const avatar = characterImageUrl(nm, 0, false);
      if (avatar) {
        img.setAttribute('data-portrait', '0');
        img.setAttribute('data-try', '0');
        img.src = avatar;
        return;
      }
    }
    if (img.parentElement) img.parentElement.classList.add('img-fail');
  };
  function characterImgTag(n, preferPortrait = false, formId = '') {
    const key = charImgKey(n, preferPortrait, formId);
    const portrait = !!(preferPortrait && E && E.PORTRAIT_MAP[key]);
    const u = characterImageUrl(key, 0, portrait);
    if (!u) return '';
    return `<img src="${esc(u)}" loading="lazy" decoding="async" data-nm="${esc(key)}" data-portrait="${portrait ? 1 : 0}" data-try="0" onerror="window.__zmImgErr(this)" alt="${esc(n)}">`;
  }
  function avHtml(n, extra, formId) {
    const img = characterImgTag(n, false, formId), ex = extra ? (' ' + extra) : '';
    if (img) return `<div class="av"${ex} style="background:${colOf(n)}">${img}<span class="av-fb">${esc((n || '?')[0])}</span></div>`;
    return `<div class="av"${ex} style="background:${colOf(n)}">${esc((n || '?')[0])}</div>`;
  }

  /* ===== 6部位混搭解析（原版移植） ===== */
  const MIX_SELF = '她自己挑';
  const isNoWear = n => /^不穿|^不戴/.test(String(n || ''));
  const MIX_MENU = (function () {
    const res = {};
    if (!E) return res;
    E.MIX_PARTS.forEach(p => { res[p] = []; });
    let curP = '', curG = null, lv = 1;
    String(E.MIX_DEF_TEXT || '').split(/\r?\n/).forEach(l => {
      const s = l.trim(); if (!s) return;
      const pm = s.match(/^【(上衣|下衣|内衣|袜子|鞋子|配饰)】$/);
      if (pm) { curP = pm[1]; curG = null; lv = 1; return; }
      if (!curP) return;
      const gm = s.match(/^◆\s*Lv(\d+)(?:[（(]([^）)]+)[）)])?/);
      if (gm) { lv = +gm[1] || 1; curG = { g: 'Lv' + lv + (gm[2] ? '·' + gm[2] : ''), lv, items: [] }; res[curP].push(curG); return; }
      const im = s.match(/^[·•\-]\s*(.+)$/);
      if (im && curG) { const f = im[1].split(/[｜|]/).map(x => x.trim()); if (f[0]) curG.items.push({ n: f[0], p: Math.max(0, +f[1] || 0), lv }); }
    });
    return res;
  })();
  const OUTFIT_TOTAL = E ? E.MENU_OUTFITS_GROUPS.reduce((s, g) => s + g.items.length, 0) : 0;
  const MIX_TOTAL = E ? E.MIX_PARTS.reduce((s, p) => s + (MIX_MENU[p] || []).reduce((a, g) => a + g.items.length, 0), 0) : 0;
  const ACT_TOTAL = E ? E.MENU_ACTS_GROUPS.reduce((s, g) => s + g.items.length, 0) : 0;

  function mixPick(st) {
    const sel = UI.mixSel || {};
    let sum = 0, cnt = 0; const parts = [];
    E.MIX_PARTS.forEach(p => {
      const chosen = sel[p];
      if (chosen) {
        const it = (MIX_MENU[p] || []).flatMap(g => g.items).find(x => x.n === chosen);
        sum += it ? it.p : 0; cnt++;
        parts.push(`${p}【${chosen}】`);
      } else parts.push(`${p}【${MIX_SELF}】`);
    });
    if (!cnt) return null;
    return { n: `自由混搭（${parts.join('｜')}｜※写着「不穿/不戴」的部位确实真空未穿戴，请严格描写；写着「她自己挑」的部位按人设自然搭配）`, p: sum, cnt, parts };
  }

  /* ===== 每日推荐生成（本地生成，带风险分级与赏金） ===== */
  const REC_TIER = {
    低: { k: '低', ic: '🟢', nm: '无风险', off: 0.9, xp: 10, bounty: 0 },
    中: { k: '中', ic: '🟡', nm: '中风险', off: 0.8, xp: 18, bounty: 0 },
    高: { k: '高', ic: '🔴', nm: '高危赏金', off: 0.65, xp: 28, bounty: 1800 },
    稀: { k: '稀', ic: '💎', nm: '稀有特邀', off: 0.5, xp: 40, bounty: 3500 }
  };
  const REC_CONDS = [
    '约定：全程牵手不能松开，否则罚她轻吻你脸颊',
    '插曲：附近可能恰好有认识她的熟人路过，小心暗流涌动',
    '福利：终端附赠双人甜品与饮品免单',
    '插曲：傍晚可能有微雨，需要共用一把有点小的樱花伞',
    '约定：结束前要让她亲口说一句平时绝不会说的撒娇话'
  ];
  function ensureDailyRec(st, forceNew) {
    const day = E.dayKey(st.日期) || 'd0';
    const v = extV();
    let R = v.zm_daily_rec;
    if (!forceNew && R && R.day === day && Array.isArray(R.items) && R.items.length) return R;
    const pool = Object.keys(st.角色).filter(n => lvOk(st, st.角色[n].需求等级 || 1));
    if (!pool.length) return { day, items: [], re: 0 };
    const tiers = Math.random() < 0.3 ? ['低', '高', '稀'] : ['低', '中', '高'];
    const items = [];
    const used = new Set();
    tiers.forEach(tk => {
      const cands = pool.filter(n => !used.has(n));
      if (!cands.length) return;
      const who = pick(cands); used.add(who);
      const plc = tk === '稀' ? pick(E.PREM_VENUES).n : pick(E.COMMON_PLACES);
      items.push({ who: [who], tier: tk, place: plc, cond: pick(REC_CONDS), used: false });
    });
    const nextRe = forceNew ? ((R && R.day === day ? (+R.re || 0) : 0) + 1) : 0;
    R = { day, items, re: nextRe };
    patchExt(vv => { vv.zm_daily_rec = R; });
    return R;
  }

  /* ===== 悬赏委托板（本地精选池轮换 + AI 贴合剧情刷单，严格正经赚钱任务） ===== */
  function ensureDailyBounties(st, forceNew) {
    const day = E.dayKey(st.日期) || 'd0';
    const v = extV();
    let B = v.zm_bounty_board;
    if (!forceNew && B && B.day === day && Array.isArray(B.items) && B.items.length) return B;
    const pool = Array.isArray(E.BOUNTY_POOL) ? E.BOUNTY_POOL : [];
    const eligible = pool.filter(x => lvOk(st, x.reqLv || 1));
    const basePool = eligible.length ? eligible : pool;
    const doneSet = new Set((st.悬赏 || []).filter(x => x.done).map(x => x.title));
    const activeTitle = st.当前悬赏 && !st.当前悬赏.done ? st.当前悬赏.title : '';
    const prevTitles = new Set(forceNew && B && Array.isArray(B.items) ? B.items.map(x => x.title) : []);
    let cands = basePool.filter(x => !doneSet.has(x.title) && x.title !== activeTitle && !prevTitles.has(x.title));
    if (cands.length < 3) cands = basePool.filter(x => x.title !== activeTitle && !prevTitles.has(x.title));
    if (cands.length < 3) cands = basePool.filter(x => x.title !== activeTitle);
    const shuffled = cands.slice().sort(() => Math.random() - 0.5);
    const items = [];
    const usedCat = new Set();
    for (const it of shuffled) {
      if (items.length >= 3) break;
      if (!usedCat.has(it.cat)) {
        usedCat.add(it.cat);
        items.push(Object.assign({}, it, { ai: false, used: false }));
      }
    }
    for (const it of shuffled) {
      if (items.length >= 3) break;
      if (!items.some(x => x.title === it.title)) {
        items.push(Object.assign({}, it, { ai: false, used: false }));
      }
    }
    const nextRe = forceNew ? ((B && B.day === day ? (+B.re || 0) : 0) + 1) : 0;
    B = { day, items, ai: false, re: nextRe };
    patchExt(vv => { vv.zm_bounty_board = B; });
    return B;
  }

  function acceptBounty(st, q, boardIdx) {
    if (!q || !q.title) return;
    if (st.当前悬赏 && !st.当前悬赏.done) {
      toast(`⚠️ 当前已有进行中的委托「${st.当前悬赏.title}」，同一时间仅限接取 1 条！`);
      return;
    }
    const clean = s => String(s == null ? '' : s).replace(/[｜|\r\n]+/g, '·').trim();
    const rank = q.rank || 'B';
    const cat = q.cat || '专项委托';
    const client = q.client || '龙脉悬赏板';
    const place = q.place || st.地点 || '东京';
    const reward = Number(q.reward) || 2200;
    const xp = Number(q.xp) || 22;
    const desc = q.desc || q.title;
    const src = q.source || (q.ai ? 'ai' : 'board');
    const ledgerLine = `悬赏接取：${clean(q.title)}｜${reward}｜${clean(desc)}｜${clean(place)}｜${clean(client)}｜${rank}｜${clean(cat)}｜${xp}｜${src}`;
    const preview = `【龙脉悬赏·接取委托】我通过龙脉终端正式接下[${rank}级·${cat}]正经悬赏「${q.title}」（委托方：${client}｜地点：${place}｜报酬：¥${fmtMoney(reward)}）。\n任务目标：${desc}\n我随即整装出发，前往对接并着手处理这项正经事务。（抵达现场后，对接人与眼下局势会有怎样的反应与展开？）`;
    askSheet(preview, '📜 接取悬赏委托', () => {
      UI.bountyConfirm = '';
      window.zmLedger([ledgerLine]);
      if (typeof boardIdx === 'number' && boardIdx >= 0) {
        patchExt(vv => {
          if (vv.zm_bounty_board && vv.zm_bounty_board.items && vv.zm_bounty_board.items[boardIdx]) {
            vv.zm_bounty_board.items[boardIdx].used = true;
          }
        });
      }
      showStamp(`📜 接取[${rank}级]委托`, false);
    });
  }

  /* ===== 每日商店货架（优惠券 + 奇物 + 盲袋） ===== */
  const SHOP_INDEX = new Map((E?.SHOP_CATALOG || []).map((x, i) => [x.n, i]));
  const SHOP_GRADES = { N: '日常', R: '精品', SR: '典藏', SSR: '黑金' };
  const SHOP_RATES = [100, 100, 95, 92, 88, 85];
  const GIFT_TAGS = { '甜点茶饮': '🍡', '香氛美妆': '💄', '珠宝奢品': '💍', '宅物潮玩': '🎮', '和风雅礼': '🏮' };
  const shop = { hall: 'all', tag: '', query: '', detail: '', receipt: null, scroll: 0 };
  const shopLevel = st => cheatD().maxLv ? 5 : Math.max(1, Math.min(5, st.等级 || 1));
  const shopDay = st => E.dayKey(st.日期) || 'd0';

  function sampleStock(pool, count) {
    const rows = pool.slice();
    for (let i = 0; i < Math.min(count, rows.length); i++) {
      const j = i + Math.floor(Math.random() * (rows.length - i));
      [rows[i], rows[j]] = [rows[j], rows[i]];
    }
    return rows.slice(0, count);
  }

  function localOdds(exclude, count) {
    const pool = Object.entries(E.ODD_LOCAL).flatMap(([c, items]) =>
      items.map(([n, e]) => ({ n, e, c }))).filter(x => !exclude.includes(x.n));
    return sampleStock(pool, count).map(x => {
      const catalog = E.SHOP_CATALOG[SHOP_INDEX.get(x.n)];
      const p = catalog?.p || pick([220, 500, 1200]);
      return { ...x, p, k: p < 400 ? '小' : p < 900 ? '普通' : '稀有' };
    });
  }

  function dailyShelf(st, previous, refresh) {
    const old = previous || {};
    const keep = previous && !refresh;
    const known = Object.keys(st.角色).filter(k => st.角色[k].已认识);
    const items = keep ? old.items : sampleStock(E.SHOP_COUPON_POOL, 5).map(([n, p]) => {
      return { n: n === '指名半价券' ? `指名半价券「${pick(known) || '早濑优香'}」` : n, p };
    });
    if (!keep && Math.random() < 0.55) {
      const pv = pick(E.PREM_VENUES);
      items.unshift({ n: `高级约会券「${pv.n}」`, p: Math.ceil(pv.p * 0.75 / 10) * 10, prem: true });
    }
    const keptOdds = keep ? old.odd || [] : [];
    const takenOdds = old.takenOdds || (old.oddBought || []).map(i => old.odd?.[i]?.n).filter(Boolean);
    const odd = keptOdds.concat(localOdds([...keptOdds.map(x => x.n), ...(refresh ? (old.odd || []).map(x => x.n) : [])], 6 - keptOdds.length));
    const flash = sampleStock(E.SHOP_CATALOG.filter(x => x.g === 'R' && !old.flash?.includes(x.n) &&
      !old.flashBought?.includes(x.n) && !takenOdds.includes(x.n) &&
      !(x.kind === '剧情物品' && st.剧情物品.includes(`${x.n}（${x.e}）`))), 2).map(x => x.n);
    return { day: shopDay(st), items, bought: keep ? old.bought || [] : [], odd, takenOdds,
      bag: old.bag || null, flash, flashBought: old.flashBought || [], refreshes: (old.refreshes || 0) + (refresh ? 1 : 0) };
  }

  function ensureDailyShop(st) {
    const old = extV().zm_daily_shop;
    if (old?.day === shopDay(st) && Array.isArray(old.flash)) return old;
    const shelf = dailyShelf(st, old?.day === shopDay(st) && Array.isArray(old.items) ? old : null, false);
    patchExt(v => { v.zm_daily_shop = shelf; });
    return shelf;
  }

  function shopOffer(key, st, shelf) {
    let source = key[0];
    const i = Number(key.slice(1));
    let x;
    if (source === 'c') {
      const cp = shelf.items[i];
      if (!cp) return;
      const info = cpInfo(cp.n);
      x = { ...cp, icon: info.i, g: cp.prem ? 'SR' : 'R', tag: '特权', kind: '特权券', e: info.d };
    } else if (source === 'o') {
      const odd = shelf.odd[i];
      if (!odd) return;
      x = { ...odd, icon: '✨', g: ({ '小': 'N', '普通': 'R', '稀有': 'SR' })[odd.k], hall: 'odd', tag: odd.c, kind: '奇物' };
    } else {
      x = E.SHOP_CATALOG[i];
      if (!x || !['s', 'f'].includes(source) || (source === 'f' && !shelf.flash.includes(x.n))) return;
    }
    // 同件精品在常驻柜台也会优先使用今天的闪购名额。
    if ((source === 's' || source === 'o') && shelf.flash.includes(x.n) && !shelf.flashBought.includes(x.n) && !x.ai) source = 'f';
    const lv = shopLevel(st);
    const rate = source === 'f' ? 70 : source === 's' ? SHOP_RATES[lv] : 100;
    const price = source === 'c' ? x.p : Math.ceil(x.p * rate / 1000) * 10;
    const inventory = x.kind === '礼物' ? `${x.n}（${x.g}）` : x.kind === '特权券' ? x.n : `${x.n}（${x.e}）`;
    const limitedOdd = x.hall === 'odd';
    const sold = (source === 'c' && shelf.bought.includes(i)) || (source === 'f' && shelf.flashBought.includes(x.n)) ||
      (limitedOdd && shelf.takenOdds.includes(x.n));
    const owned = x.kind === '剧情物品' && st.剧情物品.includes(inventory);
    const lock = lv < (x.lv || 1) ? `🔒 需 Lv${x.lv} 解锁` : sold ? '今日已购' : owned ? '已持有' : '';
    return { ...x, key, source, i, price, paid: st.钱包 === '∞' ? 0 : price, inventory, lock };
  }

  function shopStockUpdate(v, offer, goesInBag) {
    const d = { ...v.zm_daily_shop };
    if (offer.source === 'c') d.bought = d.bought.concat(offer.i);
    if (offer.source === 'f') d.flashBought = d.flashBought.concat(offer.n);
    if (offer.hall === 'odd') d.takenOdds = d.takenOdds.concat(offer.n);
    v.zm_daily_shop = d;
    if (goesInBag && offer.kind !== '特权券') recordShopCost(v, offer.kind, offer.inventory, offer.paid);
  }

  function recordShopCost(v, kind, item, paid) {
    // 背包用字符串存物品，同款混装时取保守估价。清空后再买就按新一批计价。
    const inventory = window.zmState()[kind === '礼物' ? '背包' : kind];
    const costs = v.zm_shop_costs || {};
    const lowest = inventory.includes(item) ? Math.min(costs[item] ?? paid, paid) : paid;
    v.zm_shop_costs = { ...costs, [item]: lowest };
  }

  function inspectPurchase(expected, day) {
    const st = window.zmState(), d = ensureDailyShop(st);
    const offer = shopOffer(expected.key, st, d);
    let error = '';
    if (day !== d.day || !offer || offer.inventory !== expected.inventory || offer.paid !== expected.paid) error = '货架或价格已更新，请重新查看';
    else if (offer.lock) error = offer.lock;
    else if (st.钱包 !== '∞' && st.钱包 < offer.paid) error = '余额不足';
    if (error) {
      const message = document.getElementById('shopMessage');
      if (message) message.textContent = error;
      toast(error); return null;
    }
    return offer;
  }

  function giftAffection(grade) { return ({ N: 3, R: 5, SR: 8, SSR: 14 })[grade] || 3; }
  function giftGrade(item) { return item.match(/（(SSR|SR|R|N)）$/)?.[1] || item.match(/SSR|SR|R/)?.[0] || 'N'; }
  function giftLines(n, fav) { return [`${n}：好感+${fav}（免限）`, `${n}：醋意-1`]; }
  function wardrobeCue(item) {
    const product = E.SHOP_CATALOG[SHOP_INDEX.get(item.split('（')[0])];
    return product?.hall === 'wear' ? '我请她当场试穿，由她依心意决定是否换上、怎样搭配。' : '';
  }

  function buyShop(expected, day, to) {
    const offer = inspectPurchase(expected, day);
    if (!offer) return false;
    const pay = offer.paid ? [`钱包：-${offer.paid}（百货·${offer.n}）`] : [];
    const update = v => shopStockUpdate(v, offer, !to);
    if (to) {
      if (offer.kind !== '礼物' || !window.zmState().角色[to]?.已认识) return false;
      const base = giftAffection(offer.g);
      if (!giveCalendarGift(to, { cost: offer.paid, base, lines: [...pay, ...giftLines(to, base)], update })) return false;
      shop.detail = '';
    } else {
      const prefix = { '礼物': '礼物', '奇物': '奇物', '剧情物品': '物品', '特权券': '优惠券' }[offer.kind];
      if (!window.zmLedger([...pay, `${prefix}+：${offer.inventory}`], update)) { toast('保存失败，请重试'); return false; }
      if (offer.ai) checkAchieve(window.zmState(), 'ai_curio');
      if (shop.detail || ['奇物', '剧情物品'].includes(offer.kind)) {
        shop.detail = offer.key;
        shop.receipt = offer;
      }
    }
    if (offer.paid) floatMoney(-offer.paid, offer.n);
    toast(to ? `已送给${to}` : `已入背包 · ${offer.n}`);
    render();
    return true;
  }

  /* ===== 成就检查 ===== */
  function checkAchieve(st, id) {
    const v = extV();
    const got = Array.isArray(v.zm_ach) ? v.zm_ach : [];
    if (got.includes(id)) return false;
    const a = E.ACHIEVEMENTS_DEF.find(x => x.id === id);
    if (!a) return false;
    const xp = Number(a.xp) || ({ 铜: 15, 银: 25, 金: 40, 传说: 60 }[a.tier] || 15);
    patchExt(vv => { vv.zm_ach = (Array.isArray(vv.zm_ach) ? vv.zm_ach : []).concat([id]); });
    const lns = [`钱包：+${a.reward}（成就解锁：${a.name}）`];
    if (xp > 0) lns.push(`经验：${xp}`);
    window.zmLedger(lns);
    showStamp(`🏆 成就解锁 · ${a.name}（+${xp}XP）`, true);
    floatMoney(a.reward, a.name);
    return true;
  }
  function autoAchieves(st) {
    if (st.等级 >= 2) checkAchieve(st, 'lv2_up');
    if (st.等级 >= 3) checkAchieve(st, 'lv3_up');
    if (st.等级 >= 4) checkAchieve(st, 'lv4_up');
    if (st.等级 >= 5) checkAchieve(st, 'lv5_up');
    const totH = assetD().houses.length + (st.自定义不动产 || []).filter(x => x.type !== '车').length;
    if (totH >= 3) checkAchieve(st, 'estate_3');
    if (st.钱包 !== '∞' && (+st.钱包 || 0) >= 100000) checkAchieve(st, 'rich_100k');
    if ((st.剧情物品 || []).length >= 3) checkAchieve(st, 'rp_items_3');
    if ((st.S结算次数 || 0) >= 1) checkAchieve(st, 'first_s_date');
  }

  /* ===== 通用确认发送弹层（与原版 askSheet 一致） ===== */
  function askSheet(previewText, title, onDone, onSendOnly = false, hint = '') {
    const old = document.getElementById('lr-ask'); if (old) old.remove();
    const d = document.createElement('div'); d.id = 'lr-ask';
    d.style.cssText = 'position:fixed;inset:0;z-index:9998;background:rgba(0,0,0,.48);display:flex;align-items:flex-end;justify-content:center;padding:10px';
    d.innerHTML = `<div class="gsec ask"><h4>${esc(title || '✉️ 确认发送')}<button class="icon-btn" id="askX">✕</button></h4>
      <div class="ask-pv">${esc(previewText)}</div>
      <textarea id="askAdd" rows="2" placeholder="补一句你的话或动作（可不填）"></textarea>
      ${hint ? `<div class="note">${esc(hint)}</div>` : ''}
      <div class="ops"><button class="btn sub" id="askFill">✍️ 放进输入框</button><button class="btn main" id="askGo">💗 发送并触发</button></div></div>`;
    document.body.appendChild(d);
    const fin = (fill) => {
      const extra = (d.querySelector('#askAdd').value || '').trim();
      const full = extra ? (previewText + '\n' + extra) : previewText;
      d.remove();
      if (onDone && (!fill || !onSendOnly) && onDone() === false) return;
      window.zmSendChat(full, !fill);
      if (fill) toast('✍️ 已填入酒馆输入框');
    };
    d.querySelector('#askX').onclick = () => d.remove();
    d.querySelector('#askFill').onclick = () => fin(true);
    d.querySelector('#askGo').onclick = () => fin(false);
  }

  /* 通用确认弹层：花钱 / 不可撤销操作统一走这里（不发送到酒馆） */
  function confirmSheet(title, desc, okLabel, onOk, danger) {
    const old = document.getElementById('lr-cfm'); if (old) old.remove();
    const d = document.createElement('div'); d.id = 'lr-cfm';
    d.style.cssText = 'position:fixed;inset:0;z-index:9998;background:rgba(0,0,0,.48);display:flex;align-items:flex-end;justify-content:center;padding:10px';
    d.innerHTML = `<div class="gsec ask"><h4>${esc(title)}<button class="icon-btn" id="cfmX">✕</button></h4>
      <div class="ask-pv">${esc(desc)}</div>
      <div class="ops"><button class="btn sub" id="cfmNo">再想想</button><button class="btn ${danger ? 'bwarn' : 'main'}" id="cfmOk">${esc(okLabel || '确认')}</button></div></div>`;
    document.body.appendChild(d);
    const close = () => d.remove();
    d.querySelector('#cfmX').onclick = close;
    d.querySelector('#cfmNo').onclick = close;
    d.querySelector('#cfmOk').onclick = () => { close(); onOk && onOk(); };
  }

  /* ===== 页面容器与底部5格导航 ===== */
  const TOPV = ['home', 'date', 'sms', 'her', 'bag'];
  function updNav(st) {
    const nav = document.getElementById('nav'); if (!nav) return;
    const on = TOPV.includes(UI.view);
    nav.classList.toggle('on', on);
    if (!on) return;
    const sms = window.zmSmsData();
    const grp = window.zmGrpData ? window.zmGrpData() : { unread: {} };
    const mom = window.zmMomData ? window.zmMomData() : { unread: 0 };
    const forum = window.zmForumData ? window.zmForumData() : { unread: 0 };
    const sm = Object.values(sms.unread || {}).reduce((a, x) => a + (+x || 0), 0)
      + Object.values(grp.unread || {}).reduce((a, x) => a + (+x || 0), 0)
      + (+mom.unread || 0)
      + (+forum.unread || 0);
    const ib = (st.日程 || []).filter(x => !x.done).length;
    const herBd = Object.keys(st.角色 || {}).filter(n => st.角色[n].已认识 && E.pendingGate(st, n)).length;
    const T = [['home', SVG_IC.home, '首页', ib], ['date', SVG_IC.date, '约会', 0], ['sms', SVG_IC.sms, '聊天', sm], ['her', SVG_IC.her, '她们', herBd], ['bag', SVG_IC.bag, '行囊', 0]];
    const cur = UI.nav;
    const pop = UI._lastNav && UI._lastNav !== cur; UI._lastNav = cur;
    nav.innerHTML = T.map(([k, i, l, b]) => `<button data-nav="${k}" class="${cur === k ? ('on' + (pop ? ' pop' : '')) : ''}"><i>${i}</i>${l}${b ? `<em>${b > 9 ? '9+' : b}</em>` : ''}</button>`).join('');
    nav.querySelectorAll('[data-nav]').forEach(b => b.onclick = () => { UI.hist = []; UI._keepHist = false; UI.nav = b.dataset.nav; UI.view = b.dataset.nav; UI._wantScroll = 0; render(); });
  }

  /* ===== 统一导航栈：进入子页面自动入栈，返回键回到真正的上一页并恢复滚动位置 ===== */
  const NAV_ID = { girl: 'girl', chat: 'chatWith', grp: 'grpWith', house: 'houseId', biz: 'bizId' };
  function navId(view) { const f = NAV_ID[view]; return f ? String(UI[f] || '') : ''; }
  function navTrack() {
    const prev = UI._rv, cur = UI.view, curId = navId(cur);
    if (!prev) return;
    if (prev === cur && UI._rvId === curId) return;
    if (UI._navDir === 'back') return;
    if (TOPV.includes(cur) && UI._keepHist) {
      UI._keepHist = false;
      UI.hist.push({ view: prev, id: UI._rvId, nav: UI._rvNav, scroll: $v.scrollTop || 0 });
      UI.nav = cur; UI._navDir = 'fwd';
      if (UI._wantScroll == null) UI._wantScroll = 0;
      return;
    }
    if (TOPV.includes(cur)) {
      UI.hist = []; UI.nav = cur; UI._navDir = 'tab';
      if (UI._wantScroll == null) UI._wantScroll = 0;
      return;
    }
    const hit = UI.hist.findIndex(e => e.view === cur && (e.id || '') === curId);
    if (hit >= 0) UI.hist.length = hit;
    else {
      UI.hist.push({ view: prev, id: UI._rvId, nav: UI._rvNav, scroll: $v.scrollTop || 0 });
      if (UI.hist.length > 30) UI.hist.shift();
    }
    UI._navDir = 'fwd';
    if (UI._wantScroll == null) UI._wantScroll = 0;
  }
  function goBack() {
    const e = UI.hist.pop();
    UI._navDir = 'back';
    if (!e) { UI.view = TOPV.includes(UI.nav) ? UI.nav : 'home'; UI._wantScroll = 0; return render(); }
    UI.view = e.view; if (e.nav) UI.nav = e.nav;
    const f = NAV_ID[e.view]; if (f && e.id) UI[f] = e.id;
    UI._wantScroll = e.scroll || 0;
    render();
  }

  function page(title, sub, body, opt) {
    opt = opt || {};
    const pk = UI.view + '|' + UI.nav + '|' + title;
    const chg = pk !== UI._lastPk;
    if (!opt.back && !TOPV.includes(UI.view)) opt.back = goBack;
    const animCls = !chg ? '' : (UI._navDir === 'back' ? ' lr-back' : UI._navDir === 'fwd' ? ' lr-fwd' : (!TOPV.includes(UI.view) && TOPV.includes(UI._prevV) ? ' lr-fwd' : (TOPV.includes(UI.view) && !TOPV.includes(UI._prevV) ? ' lr-back' : ' lr-enter')));
    UI._prevV = UI.view; UI._lastPk = pk;
    $v.innerHTML = `<div class="bar">${opt.back ? '<button class="icon-btn" id="back">‹</button>' : ''}<h1>${title}${sub ? `<small>${sub}</small>` : ''}</h1>${opt.right || ''}</div>
      <div class="body${opt.smsBody ? ' sms-body' : ''}${animCls}">${body}<div class="toast" id="toast"></div></div>`;
    if (UI.lastToast && Date.now() - UI.lastToast.t < 3500) {
      const t = document.getElementById('toast'); if (t) t.textContent = UI.lastToast.m;
    }
    const b = document.getElementById('back'); if (b && opt.back) b.onclick = opt.back;
    const clk = document.getElementById('clock');
    if (clk) { const st = window.zmState(); clk.textContent = (st && st.时刻) ? st.时刻 : '15:30'; }
  }

  /* ===== 天气 2.0 控制面板 & 东京突发速报辅助 ===== */
  function getTwistCfg() {
    if (typeof window.zmTwistCfg === 'function') return window.zmTwistCfg();
    return { dateRate: 25, dateFlavor: 'mix', newsOn: true, newsEvery: 4, combatDice: true };
  }
  function saveTwistCfg(patch) {
    if (typeof window.zmTwistSaveCfg === 'function') return window.zmTwistSaveCfg(patch);
    return Object.assign(getTwistCfg(), patch || {});
  }
  function ensureBreakingNews(st) {
    const cfg = getTwistCfg();
    let d = typeof window.zmNewsData === 'function' ? window.zmNewsData() : { day: '', items: [] };
    if (cfg.newsOn && typeof window.zmNewsRefresh === 'function' && (!d.day || d.day !== (st.calendarDate || E.START_DATE_KEY))) {
      d = window.zmNewsRefresh(false);
    }
    return d && Array.isArray(d.items) ? d : { day: '', items: [] };
  }
  function launchBreakingNews(st, it) {
    if (!it) return;
    const cfg = getTwistCfg();
    const wx = E.getWeather(st.calendarDate, st.天气, st.时刻);
    const wxLine = wx ? `当前气象：${wx.icon} ${wx.name}${wx.tempStr ? '（' + wx.tempStr + '）' : ''}` : '';
    const isAction = it.kind === 'combat' || it.kind === 'duty';
    const dice = (isAction && cfg.combatDice) ? E.rollFateDice() : null;
    const canBindBounty = isAction && !(st.当前悬赏 && !st.当前悬赏.done);
    const head = it.kind === 'combat'
      ? `【东京突发战情·紧急出动】`
      : it.kind === 'duty'
        ? `【龙脉特勤·紧急公干】`
        : `【东京突发奇遇·立刻赶去】`;
    const promptLines = [
      `${head}我收到终端速报「${it.title}」（地点：${it.place}${it.partner ? '｜涉事/协战：' + it.partner : ''}），当即动身赶往现场！`,
      `现场简报：${it.desc}`,
      ...(wxLine ? [wxLine] : []),
      ...(dice ? [`🎲 行动命运判定：${dice.badge}（${dice.desc}）`] : []),
      isAction
        ? `（请按务实特勤/热血实战节奏推进现场交锋与处置${canBindBounty ? `；本事件已同步挂入进行中悬赏「${it.title}」，解决并交差后请在<状态更新>写“悬赏完成：${it.title}”` : ''}。绝不涉及NTR。）`
        : `（请严格贴合涉事角色性格、当前好感与防线阶段自然展开这场突发奇遇，绝不涉及NTR。）`
    ];
    askSheet(promptLines.join('\n'), it.kind === 'combat' ? '⚔️ 紧急出动迎战' : it.kind === 'duty' ? '📋 紧急出勤公干' : '🚀 前往现场奇遇', () => {
      if (typeof window.zmNewsDismiss === 'function') window.zmNewsDismiss(it.uid || it.id);
      if (canBindBounty) {
        const clean = s => String(s == null ? '' : s).replace(/[｜|\r\n]+/g, '·').trim();
        const rk = it.rank || (it.kind === 'combat' ? 'A' : 'B');
        const rew = Number(it.reward) || 4200;
        const xp = Number(it.xp) || 35;
        const line = `悬赏接取：${clean(it.title)}｜${rew}｜${clean(it.desc)}｜${clean(it.place)}｜${clean(it.client || it.district || '龙脉应急频道')}｜${rk}｜${clean(it.cat || '紧急战情')}｜${xp}｜news`;
        window.zmLedger([line, `地点：${clean(it.place)}`]);
        showStamp(it.kind === 'combat' ? '⚔️ 战情挂单出动' : '📋 急单出勤', true);
      } else {
        window.zmLedger([`地点：${String(it.place || st.地点).replace(/[｜|\r\n]+/g, '·')}`]);
        showStamp(it.kind === 'combat' ? '⚔️ 紧急出动' : '🚀 赶赴现场', false);
      }
    });
  }

  function openWeatherSheet(st) {
    const old = document.getElementById('lr-wx'); if (old) old.remove();
    const key = st.calendarDate || E.START_DATE_KEY;
    const wx = E.getWeather(key, st.天气, st.时刻);
    const season = E.seasonOfDate(key);
    const sNames = ['春季', '夏季', '秋季', '冬季'];
    const seasonPool = (E.WEATHER_POOL || []).filter(w => Array.isArray(w.seasons) && w.seasons.includes(season) && w.tier !== 'aether');
    const aetherPool = (E.WEATHER_POOL || []).filter(w => w.tier === 'aether');
    const tierCls = wx && ['aether', 'extreme', 'rain'].includes(wx.tier) ? wx.tier : '';
    const d = document.createElement('div'); d.id = 'lr-wx';
    d.style.cssText = 'position:fixed;inset:0;z-index:9998;background:rgba(0,0,0,.48);display:flex;align-items:flex-end;justify-content:center;padding:10px';
    d.innerHTML = `<div class="gsec wx-sheet">
      <h4 style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px">
        <span>🌤️ 东京气象与龙脉天象（${sNames[season] || '春季'}）</span>
        <button class="icon-btn" id="wxX">✕</button>
      </h4>
      <div class="wx-hero">
        <div class="wx-ic">${wx ? wx.icon : '🌤️'}</div>
        <div class="wx-info">
          <div class="wx-nm">${esc(wx ? wx.name : '晴朗微风')}
            ${wx && wx.tempStr ? `<span class="wx-temp">${esc(wx.tempStr)}</span>` : ''}
            <span class="wx-badge ${tierCls}">${esc((E.WEATHER_TIER_LABEL && E.WEATHER_TIER_LABEL[wx && wx.tier]) || '当前气象')}</span>
          </div>
          <div class="wx-desc">${esc(wx ? wx.vibe : '')}</div>
          ${wx && wx.effect && wx.effect !== wx.vibe ? `<div class="wx-desc"><b>环境联动：</b>${esc(wx.effect)}</div>` : ''}
        </div>
      </div>
      ${wx && wx.combatBoost >= 1 ? `<div class="wx-alert">${wx.combatBoost >= 2 ? '⚡ 龙脉/以太读数剧烈波动：全城空洞裂隙与突发战斗概率显著提升！' : '🌀 恶劣/异象气象预警：室外交通易受阻，突发险情与留宿事件概率上升。'}</div>` : ''}
      <div class="ops" style="display:flex;gap:6px;margin-bottom:10px">
        <button class="btn main sm" id="wxShift" style="flex:1">🎲 临时变天</button>
        <button class="btn sub sm" id="wxReset" ${st.天气 ? '' : 'disabled'}>↩️ 恢复预报</button>
        <button class="btn sub sm" id="wxGoCal">📅 七日历</button>
      </div>
      <div class="sec" style="margin-top:6px"><label>${sNames[season] || '本季'}气象一键指定</label>
        <div class="wx-grid">${seasonPool.map(w => `<button type="button" class="wx-opt ${w.tier === 'extreme' ? 'extreme' : ''} ${wx && wx.name === w.name ? 'on' : ''}" data-wxset="${esc(w.name)}"><span>${w.icon}</span><span>${esc(w.name)}</span></button>`).join('')}</div>
      </div>
      <div class="sec" style="margin-top:6px"><label>🌌 2077 龙脉 / 以太异象</label>
        <div class="wx-grid">${aetherPool.map(w => `<button type="button" class="wx-opt aether ${wx && wx.name === w.name ? 'on' : ''}" data-wxset="${esc(w.name)}"><span>${w.icon}</span><span>${esc(w.name)}</span></button>`).join('')}</div>
      </div>
      <div style="display:flex;gap:6px;margin-top:6px">
        <input id="wxCustom" placeholder="或手填自定义天气（如：台风夜停电、血月微雨）" style="flex:1;margin:0">
        <button class="btn sub sm" id="wxCustomGo">设定</button>
      </div>
    </div>`;
    document.body.appendChild(d);
    const applyWx = val => {
      if (typeof window.zmWeatherSet === 'function') window.zmWeatherSet(val);
      else window.zmLedger([val ? `天气：${val}` : '天气：重置']);
      d.remove();
      toast(val ? `🌤️ 天气已切换为「${val}」并同步给 AI` : '↩️ 已恢复东京自动气象预报');
      render();
    };
    d.querySelector('#wxX').onclick = () => d.remove();
    d.onclick = e => { if (e.target === d) d.remove(); };
    d.querySelector('#wxShift').onclick = () => {
      const cands = [...seasonPool, ...aetherPool].filter(w => !wx || w.name !== wx.name);
      const next = pick(cands.length ? cands : seasonPool);
      applyWx(next.name);
    };
    d.querySelector('#wxReset').onclick = () => applyWx('');
    d.querySelector('#wxGoCal').onclick = () => { d.remove(); openCalendar(); };
    d.querySelectorAll('[data-wxset]').forEach(b => b.onclick = () => applyWx(b.dataset.wxset));
    d.querySelector('#wxCustomGo').onclick = () => {
      const v = (d.querySelector('#wxCustom').value || '').trim();
      if (!v) return toast('请先输入自定义天气名称');
      applyWx(v);
    };
  }

  /* ==================== 1. 🏠 首页 ==================== */
  function homeFold(key, title, count, summary, inner) {
    const open = !!UI.homeFolds[key];
    return `<div class="fold hfold ${open ? 'open' : ''}" data-hf-key="${key}">
      <button class="fh" data-hfold="${key}"><span class="tri">▶</span><span class="ft">${title}</span><span class="fn">${count}</span><span class="fs">${esc(summary || '')}</span></button>
      <div class="fb hfb">${inner}</div></div>`;
  }
  function homeView(st) {
    const curXp = st.经验 || 0, prevReq = E.LV_XP[st.等级 - 1] || 0, nextReq = st.下一级 || prevReq;
    const pct = st.等级 >= 5 ? 100 : Math.min(100, Math.round(((curXp - prevReq) / Math.max(1, nextReq - prevReq)) * 100));
    const signed = window.zmSignedToday();
    const rec = ensureDailyRec(st, false);
    const liveRecs = (rec.items || []).map((it, k) => ({ it, k })).filter(x => !x.it.used);
    const key = st.calendarDate, wx = E.getWeather(key, st.天气, st.时刻);
    const appointments = E.analyzeAppointments(st);
    const outlook = [
      ...E.calendarHolidays(key),
      ...E.getWorldEvents(key).map(event => event.short),
      ...E.getBirthdaysOn(st, key).known.map(n => '🎂 ' + n),
      ...(st.大事件 || []).filter(event => event.day === key).map(event => event.title)
    ];
    const payday = window.zmPaydayInfo();
    const tCfg = getTwistCfg();
    const news = ensureBreakingNews(st);
    const newsItems = tCfg.newsOn ? (news.items || []) : [];

    const hero = `<div class="hero">
      <div class="when">
        <span>📅 <b>${esc(key ? E.calendarLabel(key) : st.日期)}</b></span>
        <span>🕒 <b>${esc(st.时刻)}</b></span>
        ${wx ? `<button class="plc home-wx" id="homeWeather" title="点击查看气象与临时变天">${wx.icon} ${esc(wx.name)}${wx.tempStr ? ' ' + esc(wx.tempStr) : ''}</button>` : ''}
        <button class="plc" id="goMapPlc">📍 ${esc(st.地点)}</button>
        <button class="ffb ${UI.ffOpen ? 'on' : ''}" id="ffBtn" title="快进时间">⏩</button>
      </div>
      ${UI.ffOpen ? `<div class="ffpop">
        <button data-ff="时间流逝到了傍晚黄昏时分。">🌆 推进到傍晚</button>
        <button data-ff="夜幕降临，东京霓虹渐次亮起。">🌙 推进到晚上</button>
        <button data-ff="转眼已是深夜时分。">🌌 推进到深夜</button>
        <button data-ff="一夜过去，迎来第二天清爽的早晨。" id="homeNextDay">🌅 推进到明天</button>
      </div>` : ''}
      <button class="money" id="goWallet">
        <span class="mv">${st.钱包 === '∞' ? '∞ 黑卡' : '¥' + fmtMoney(st.钱包)}</span>
        <span class="ml">人民币余额 · 点看明细 ›</span>
      </button>
      <button class="lvline" id="goMe">
        <b>Lv${st.等级} ${esc(st.称号)}</b>
        <div class="gauge lv"><i style="width:${pct}%"></i></div>
        <small>${st.等级 >= 5 ? 'MAX' : curXp + '/' + nextReq}</small>
        <span class="go">›</span>
      </button>
    </div>
    <div class="qa">
      <button id="qaSign" ${signed ? 'disabled' : ''}><i>📅</i>${signed ? '已签到' : '签到'}${signed ? '' : '<em class="n">领</em>'}</button>
      <button id="qaMap"><i>🗺️</i>东京全图</button>
      <button id="qaTwist"><i>🎲</i>意外/战情${newsItems.length ? `<em>${newsItems.length}</em>` : ''}</button>
      <button id="qaSg"><i>🎰</i>娱乐城</button>
      <button id="qaCal"><i>📆</i>日程${(st.日程 || []).filter(x => !x.done).length ? `<em>${(st.日程 || []).filter(x => !x.done).length}</em>` : ''}</button>
      <button id="qaBiz"><i>🏪</i>商铺</button>
    </div>`;

    const isVowOrd = isVowOrder(st, st.订单);
    const orderCard = st.订单 ? `<div class="ordercard">
      <div class="ol"><b>${isVowOrd ? '💍 进行中的恋人约会：' : '🔥 进行中的密约：'}</b>${esc(Array.isArray(st.订单.who) ? st.订单.who.join('、') : st.订单.who)}</div>
      <div class="rem">📍 ${esc(st.订单.place || '自定')} · 👗 ${esc(st.订单.outfit || '默认装').slice(0, 32)}</div>
      ${(st.订单.acts && st.订单.acts.length) ? `<div class="note" style="margin-top:4px">✨ ${esc(st.订单.acts.join('、'))}</div>` : ''}
      <div class="oops">
        <button class="btn sub" id="ordExt">${isVowOrd ? '⏱ 多陪1小时' : '⏱ 延长1小时'}</button>
        <button class="btn main" id="ordEnd">💗 结束并结算</button>
      </div>
    </div>` : '';

    const gatesDue = Object.keys(st.角色).map(n => ({ n, g: E.pendingGate(st, n) })).filter(x => x.g);
    const gatesHtml = gatesDue.map(({ n, g }) => `<div class="ib ev">
      <div class="ih"><span class="ic">💌</span><div class="it">里程碑突破 · ${esc(n)}（${g.at} ${esc(g.title)}）<small>${esc(g.desc)} · 好感已达瓶颈，点此触发专属剧情</small></div>
      <button class="btn main sm" data-gogate="${esc(n)}">前往突破</button></div></div>`).join('');

    const schDue = [...appointments.due, ...appointments.overdue].map(item => {
      const { x, index, overdue } = item;
      return `<div class="ib${overdue ? ' cal-overdue' : ''}"><div class="ih"><span class="cal-avatar">${avHtml(x.who)}</span>
        <div class="it">日程 · ${esc(x.who)} ${appointmentBadges(item)}
        <small>${esc(x.day)} ${esc(x.slot)} · ${esc(x.place || '待定')} · ${esc(x.what)}</small></div>
        <button class="btn main sm" data-go-sch="${index}">${overdue ? '补约' : '赴约'}</button></div></div>`;
    }).join('');

    const recHtml = homeFold('rec', '💡 今日推荐', liveRecs.length, liveRecs.length ? liveRecs.map(({ it }) => it.who[0]).join('、') : '已处理完毕', `<div class="bops hf-ops"><button class="btn sub sm" id="recRe">🔄 换一批</button></div>
      ${liveRecs.length ? liveRecs.map(({ it, k }) => {
        const tr = REC_TIER[it.tier] || REC_TIER['中'];
        const n = it.who[0], c = st.角色[n] || {};
        const isVow = isVowFree(st, c), isCel = c.阶位 === '纯血天朝';
        const priceTag = isVow ? '<span class="tag vow">💍 誓约免单</span>' : isCel ? '<span class="tag">📜 天朝私宴</span>' : `<span class="tag">折扣 ${Math.round(tr.off * 10)}折</span>`;
        return `<div class="rcard ${it.tier === '稀' ? 'rare' : ''}">
          <div class="rcard-hd">${avHtml(n)}
            <div class="rcard-ttl"><b>${esc(n)} · ${esc(c.阶位 || '')}</b>
              <div class="rcard-badges"><span class="risk ${it.tier}">${tr.ic} ${tr.nm}</span>${priceTag}${tr.bounty ? `<span class="tag">赏金+¥${fmtMoney(tr.bounty)}</span>` : ''}</div>
            </div>
          </div>
          <div class="rcard-bd">📍 推荐地点：<b>${esc(it.place)}</b><div class="rcard-ln">✨ ${esc(it.cond)}</div></div>
          <div class="rcard-ft"><button class="btn main sm" style="flex:1" data-accrec="${k}">${isVow ? '💍 接受邀约去赴约' : '💗 接受推荐去下单'}</button><button class="btn sub sm" data-skiprec="${k}">换个</button></div>
        </div>`;
      }).join('') : '<div class="ibempty">今日推荐已处理完毕，可点右上角「🔄 换一批」或去「约会」自由点单。</div>'}`);

    const questsBoard = ensureDailyBounties(st, false);
    const activeBounty = st.当前悬赏 && !st.当前悬赏.done ? st.当前悬赏 : null;
    if (!activeBounty && UI.bountyConfirm) UI.bountyConfirm = '';
    const activeBountyCard = activeBounty ? `<div class="bactive" id="activeBountyCard">
      <div class="bhd">
        <span class="brank ${esc(activeBounty.rank || 'B')}">${esc(activeBounty.rank || 'B')}级</span>
        <span class="bcat">${esc(activeBounty.cat || '专项委托')}</span>
        <span class="bsrc">🔥 进行中</span>
        <span class="bpay">💰 ¥${fmtMoney(activeBounty.reward)}<small>+${activeBounty.xp || 22}XP</small></span>
      </div>
      <div class="bttl">📜 ${esc(activeBounty.title)}</div>
      <div class="bmeta"><span>🏛️ ${esc(activeBounty.client || '龙脉悬赏板')}</span><span>📍 ${esc(activeBounty.place || '东京')}</span></div>
      <div class="bdesc">${esc(activeBounty.desc || activeBounty.title)}</div>
      <div class="bft">
        <button class="btn bmain" id="bActTurnin">✅ 交差验收</button>
        <button class="btn sub" id="bActClaim">💰 补领</button>
        <button class="btn bwarn" id="bActDrop">放弃</button>
      </div>
    </div>` : '';

    const storyOpenBounties = (st.悬赏 || []).filter(q => !q.done && q.status === 'open');
    const boardOpenBounties = (questsBoard.items || [])
      .map((it, k) => ({ it, k }))
      .filter(({ it }) => !it.used && (!activeBounty || it.title !== activeBounty.title) && !storyOpenBounties.some(s => s.title === it.title));
    const renderBountyCard = (q, idxAttr, srcBadge) => {
      const rk = q.rank || 'B';
      const locked = !!activeBounty;
      return `<div class="bcard rk-${esc(rk)}">
        <div class="bhd">
          <span class="brank ${esc(rk)}">${esc(rk)}级</span>
          <span class="bcat">${esc(q.cat || '专项委托')}</span>
          ${srcBadge ? `<span class="bsrc">${srcBadge}</span>` : ''}
          <span class="bpay">💰 ¥${fmtMoney(q.reward)}<small>+${q.xp || 22}XP</small></span>
        </div>
        <div class="bttl">${esc(q.title)}</div>
        <div class="bmeta"><span>🏛️ ${esc(q.client || '龙脉悬赏板')}</span><span>📍 ${esc(q.place || '东京')}</span></div>
        <div class="bdesc">${esc(q.desc || q.title)}</div>
        <div class="bft">
          <button class="btn bmain" ${idxAttr} ${locked ? 'disabled' : ''}>${locked ? '🔒 已有进行中委托（仅限1条）' : '📜 接取委托'}</button>
        </div>
      </div>`;
    };
    const bountyCardsHtml = [
      ...storyOpenBounties.map((q, si) => renderBountyCard(q, `data-bacc-story="${si}"`, '📌 剧情派单')),
      ...boardOpenBounties.map(({ it, k }) => renderBountyCard(it, `data-bacc="${k}"`, it.ai ? '✨ AI贴合剧情' : ''))
    ].join('');
    const bountyBusy = UI.aiBusy === 'bounty';
    const bountyCnt = storyOpenBounties.length + boardOpenBounties.length;
    const bountyHtml = homeFold('bounty', '📜 悬赏委托', bountyCnt, (activeBounty ? '🔒 已有进行中委托 · ' : '') + (st.悬赏完成数 ? `累计已办 ${st.悬赏完成数} 单` : '正经赚钱任务'), `
      <div class="bops hf-ops">
        <button class="btn sub sm" id="bountyRe" ${bountyBusy ? 'disabled' : ''}>🔄 换一批</button>
        <button class="btn sub sm" id="bountyAi" ${bountyBusy ? 'disabled' : ''}>${bountyBusy ? '✨ 拟定中...' : '✨ AI刷单'}</button>
      </div></div>
      ${bountyCardsHtml || '<div class="ibempty">当前公告板委托已处理完毕，可点右上角「🔄 换一批」或「✨ AI刷单」刷新正经悬赏。</div>'}`);

    const rc = (st.最近 || []).slice(-8).reverse();
    const recentFold = rc.length ? `<div class="fold hf ${UI.homeFolds.recent ? 'open' : ''}">
      <button class="fh" id="foldRec"><span class="tri">▶</span><span class="ft">📝 最近动态</span><span class="fn">${rc.length}</span><span class="fs">${esc(rc[0])}</span></button>
      ${UI.homeFolds.recent ? `<div class="fb"><div class="recent">${rc.map(x => `<span>${esc(x)}</span>`).join('')}</div></div>` : ''}
    </div>` : '';

    const todayBar = outlook.length || payday.canClaim ? `<div class="home-cal">
      <button class="btn sub" id="homeCalOutlook">📅 今日历象${outlook.length ? ' · ' + esc(outlook.join(' · ')) : ' · 月度发薪'}</button>
      ${paydayButton(payday, 'homePayday')}</div>` : '';
    const breakingHtml = tCfg.newsOn ? homeFold('news', '📡 东京突发速报', newsItems.length, newsItems[0] ? newsItems[0].title : '暂无未处理速报', `<div class="bn-wrap">
      <div class="bops hf-ops">
        <button class="btn sub sm" id="bnRefresh">🔄 刷情报</button>
        <button class="btn sub sm" id="bnHub">🎲 加料器</button>
      </div>
      ${newsItems.length ? newsItems.map((it, idx) => {
        const kd = it.kind === 'combat' ? 'combat' : it.kind === 'duty' ? 'duty' : 'daily';
        const tagTxt = kd === 'combat' ? `⚔️ 紧急战情${it.rank ? '·' + it.rank + '级' : ''}` : kd === 'duty' ? `📋 紧急公干${it.rank ? '·' + it.rank + '级' : ''}` : '🌸 突发奇遇';
        const ctaTxt = kd === 'combat' ? '⚔️ 立刻出动迎战' : kd === 'duty' ? '📋 立刻出勤处理' : '🚀 立刻赶去';
        return `<div class="bn-card ${kd}">
          <div class="bn-hd">
            <span class="bn-tag ${kd}">${esc(tagTxt)}</span>
            <span class="bn-loc">📍 ${esc(it.district || it.place)}</span>
            ${it.reward ? `<span class="bn-pay">💰 ¥${fmtMoney(it.reward)}</span>` : ''}
          </div>
          <div class="bn-ttl">${esc(it.title)}</div>
          <div class="bn-desc">${esc(it.desc)}</div>
          <div class="bn-ops">
            <button class="btn ${kd}-go" data-bngo="${idx}">${ctaTxt}</button>
            <button class="btn sub" data-bndel="${esc(it.uid || it.id)}">忽略</button>
          </div>
        </div>`;
      }).join('') : '<div class="ibempty">当前暂无未处理速报，可点右上角「🔄 刷情报」或去「🎲 意外/战情」随时抽一条突发事件。</div>'}
    </div>`) : '';
    const todoCnt = (st.订单 ? 1 : 0) + gatesDue.length + appointments.due.length + appointments.overdue.length + (activeBounty ? 1 : 0);
    const todoHtml = todoCnt ? `<div class="home-todo"><div class="ibh">📌 待办 <span class="fn">${todoCnt}</span><small class="todo-hint">先处理这些，剧情不会卡住</small></div>${orderCard + gatesHtml + schDue + activeBountyCard}</div>` : '';
    page('🐉 龙脉密约', '综漫东京2077 · 你的专属掌控终端', hero + todoHtml + todayBar + recHtml + breakingHtml + bountyHtml + recentFold, {
      right: '<button class="icon-btn" id="topMore" title="更多">⚙️</button>'
    });

    document.getElementById('topMore').onclick = () => { UI.view = 'more'; render(); };
    document.getElementById('qaBiz').onclick = () => gotoShops(true);
    $v.querySelectorAll('[data-hfold]').forEach(b => b.onclick = () => {
      const k = b.dataset.hfold; UI.homeFolds[k] = !UI.homeFolds[k];
      const box = b.closest ? b.closest('.hfold') : null;
      if (box && box.classList) box.classList.toggle('open', !!UI.homeFolds[k]); else render();
    });
    document.getElementById('goMapPlc').onclick = () => { UI.view = 'map'; render(); };
    document.getElementById('qaMap').onclick = () => { UI.view = 'map'; render(); };
    document.getElementById('qaTwist').onclick = () => { UI.view = 'twist'; render(); };
    document.getElementById('qaSg').onclick = () => { UI.view = 'sg'; render(); };
    document.getElementById('qaCal').onclick = openCalendar;
    bindClick('homeWeather', () => openWeatherSheet(st));
    bindClick('homeCalOutlook', openCalendar);
    bindClick('homePayday', claimCalendarPayday);
    bindClick('bnRefresh', () => {
      if (typeof window.zmNewsRefresh === 'function') window.zmNewsRefresh(true);
      toast('📡 已刷新东京突发速报');
      render();
    });
    bindClick('bnHub', () => { UI.view = 'twist'; render(); });
    $v.querySelectorAll('[data-bngo]').forEach(b => b.onclick = () => {
      const it = newsItems[+b.dataset.bngo];
      if (it) launchBreakingNews(st, it);
    });
    $v.querySelectorAll('[data-bndel]').forEach(b => b.onclick = () => {
      if (typeof window.zmNewsDismiss === 'function') window.zmNewsDismiss(b.dataset.bndel);
      toast('已忽略该条速报');
      render();
    });
    document.getElementById('goWallet').onclick = () => { UI.view = 'wallet'; render(); };
    document.getElementById('goMe').onclick = () => { UI.view = 'me'; render(); };
    document.getElementById('ffBtn').onclick = () => { UI.ffOpen = !UI.ffOpen; render(); };
    $v.querySelectorAll('[data-ff]').forEach(b => b.onclick = () => {
      UI.ffOpen = false;
      const names = [...new Set(appointments.today.map(({ x }) => x.who))];
      const nextDay = /第二天|明天/.test(b.dataset.ff);
      const warning = names.length && nextDay ?
        `⚠️ 提醒：今天还有与 ${names.join('、')} 的约定尚未赴约，直接推进到明天将计入爽约账本！\n\n` : '';
      askSheet(warning + '【时间快进】' + b.dataset.ff, '⏩ 推进时间');
    });

    const signBtn = document.getElementById('qaSign');
    if (signBtn && !signed) signBtn.onclick = () => calendarSignIn(st);
    const fr = document.getElementById('foldRec'); if (fr) fr.onclick = () => { UI.homeFolds.recent = !UI.homeFolds.recent; render(); };
    const oe = document.getElementById('ordExt'); if (oe) oe.onclick = () => {
      if (isVowOrd) {
        askSheet('【恋人约会·多陪一会】我舍不得这么早分开，拉住她的手提议再多相处1小时。（听闻我想多留她一会儿，满心偏爱我的她会流露出怎样的甜笑与神情，接下来这一小时气氛会如何升温？）', '⏱ 多陪 1 小时');
      } else {
        askSheet('【龙脉密约·延长订单】我将本次密约延长1小时。（听闻我主动加钟留她，她会流露出怎样的神情反应，接下来这一小时气氛会如何升温？）', '⏱ 延长订单');
      }
    };
    const od = document.getElementById('ordEnd'); if (od) od.onclick = () => {
      const who = Array.isArray(st.订单.who) ? st.订单.who[0] : (st.订单.who || '对方');
      const endTxt = isVowOrd
        ? `这次和${who}的甜蜜约会圆满结束，我们依依惜别。（请在本回合按规则输出<约会结算>，并在<状态更新>里写“订单：无”）`
        : `这次和${who}的密约圆满结束，我们依依惜别。（请在本回合按规则输出<约会结算>，并在<状态更新>里写“订单：无”）`;
      askSheet(endTxt, '💗 结束并结算', () => window.zmLedger(['订单：无']));
    };
    $v.querySelectorAll('[data-gogate]').forEach(b => b.onclick = () => { UI.girl = b.dataset.gogate; UI.gOpen = ''; UI.view = 'girl'; render(); });
    $v.querySelectorAll('[data-go-sch]').forEach(b => b.onclick = () => {
      const item = appointments.entries[+b.dataset.goSch]; if (!item) return;
      if (item.overdue) makeUpAppointment(st, item.x);
      else goToAppointment(item.x);
    });
    document.getElementById('recRe').onclick = () => { ensureDailyRec(st, true); toast('🔄 已刷新今日推荐'); render(); };
    $v.querySelectorAll('[data-skiprec]').forEach(b => b.onclick = () => {
      const k = +b.dataset.skiprec;
      patchExt(vv => { if (vv.zm_daily_rec && vv.zm_daily_rec.items[k]) vv.zm_daily_rec.items[k].used = true; });
      render();
    });
    $v.querySelectorAll('[data-accrec]').forEach(b => b.onclick = () => {
      const k = +b.dataset.accrec; const it = (rec.items || [])[k]; if (!it) return;
      resetBookDraft();
      UI.sel = it.who.slice(); UI.rec = Object.assign({ k }, it); UI.bPlace = it.place;
      UI.view = 'book'; render();
    });
    const bRe = document.getElementById('bountyRe');
    if (bRe) bRe.onclick = () => {
      ensureDailyBounties(st, true);
      toast('🔄 已刷新本地悬赏委托板');
      render();
    };
    const bAi = document.getElementById('bountyAi');
    if (bAi) bAi.onclick = async () => {
      if (UI.aiBusy) return;
      if (typeof window.zmAiGenBounties !== 'function') return toast('⚠️ 当前环境不支持 AI 刷单');
      UI.aiBusy = 'bounty'; render();
      const r = await window.zmAiGenBounties();
      UI.aiBusy = '';
      if (r && r.ok && Array.isArray(r.items) && r.items.length) {
        const day = E.dayKey(st.日期) || 'd0';
        patchExt(vv => {
          const prevRe = (vv.zm_bounty_board && vv.zm_bounty_board.day === day) ? (+vv.zm_bounty_board.re || 0) : 0;
          vv.zm_bounty_board = { day, items: r.items, ai: true, re: prevRe + 1 };
        });
        showStamp('✨ AI 新单上架', true);
        toast(`✨ AI 已结合剧情拟定 ${r.items.length} 条正经悬赏委托！`);
      } else {
        toast(`⚠️ AI 刷单失败（${(r && r.err) || '未知错误'}），保持现有委托板`);
      }
      render();
    };
    const bTurnin = document.getElementById('bActTurnin');
    if (bTurnin && activeBounty) bTurnin.onclick = () => {
      UI.bountyConfirm = '';
      askSheet(
        `【龙脉悬赏·交差验收】我已办妥委托「${activeBounty.title}」（委托方：${activeBounty.client || '龙脉悬赏板'}），现带回成果与凭证办理验收结算。（若剧情中委托目标确已达成，请描写交差反馈并在末尾<状态更新>中写“悬赏完成：${activeBounty.title}”，勿重复写钱包+该笔赏金）`,
        '✅ 悬赏交差验收'
      );
    };
    const bClaim = document.getElementById('bActClaim');
    if (bClaim && activeBounty) bClaim.onclick = () => {
      const rew = activeBounty.reward || 2200;
      confirmSheet('💰 手动补领赏金', `仅在正文已演完委托「${activeBounty.title}」、但 AI 漏写结算标签时使用。\n确认后将直接入账 ¥${fmtMoney(rew)} 与经验，并结束该委托。`, '确认补领', () => {
      window.zmLedger([`悬赏完成：${activeBounty.title}`]);
      floatMoney(rew, '悬赏赏金');
      showStamp('✅ 委托办结', true);
      toast(`✅ 委托已补领结算，赏金 ¥${fmtMoney(rew)} 与经验已到账！`);
      render();
      });
    };
    const bDrop = document.getElementById('bActDrop');
    if (bDrop && activeBounty) bDrop.onclick = () => {
      confirmSheet('🚫 放弃委托', `放弃「${activeBounty.title}」后不会获得任何赏金，名额会被释放，可以重新接单。`, '确认放弃', () => {
        window.zmLedger([`悬赏放弃：${activeBounty.title}`]);
        toast('🚫 已放弃当前悬赏委托，可重新接取新单');
        render();
      }, true);
    };
    $v.querySelectorAll('[data-bacc]').forEach(b => b.onclick = () => {
      const k = +b.dataset.bacc;
      const it = (questsBoard.items || [])[k];
      if (it) acceptBounty(st, it, k);
    });
    $v.querySelectorAll('[data-bacc-story]').forEach(b => b.onclick = () => {
      const si = +b.dataset.baccStory;
      const it = storyOpenBounties[si];
      if (it) acceptBounty(st, it, -1);
    });
  }

  /* ==================== 2. 💘 专属预约墙 ==================== */
  function resetBookDraft() {
    UI.blind = false; UI.random = false; UI.rec = null;
    UI.bHours = 2; UI.bPlace = ''; UI.bCall = ''; UI.bCar = ''; UI.bMirSpot = ''; UI.bForms = {};
    UI.oMode = 'set'; UI.oSel = '默认约会装'; UI.oCustom = ''; UI.mixSel = {};
    UI.aSel = []; UI.aCustom = ''; UI.pmOn = false; UI.pmVenue = ''; UI.pmCustom = ''; UI.pmAdds = []; UI.pmAddC = ''; UI.cpSel = '';
  }

  function dateView(st) {
    const activeCnt = activeRosterCount(st);
    const attCnt = Object.keys(st.角色).filter(n => st.角色[n].学伴).length;
    const vowCnt = Object.keys(st.角色).filter(n => (+st.角色[n].好感 || 0) >= 100).length;
    const filts = [
      ['ok', '✨ 当前可约'], ['vow', `💍 满好感 (${vowCnt})`], ['all', `全部 (${activeCnt})`], ['未入会', '未入会'], ['一阶·灰印', '一阶灰印'],
      ['二阶·银印', '二阶银印'], ['三阶·金印', '三阶金印'], ['四阶', '四阶主母'],
      ['纯血天朝', '📜 纯血天朝'], ['att', `📚 专属学伴 (${attCnt})`]
    ];
    const allNames = Object.keys(st.角色);
    const okCount = allNames.filter(n => lvOk(st, st.角色[n].需求等级 || 1)).length;
    const list = allNames.filter(n => {
      const c = st.角色[n], d = E.CHAR_MAP[n] || {};
      if (UI.dateQ && !n.includes(UI.dateQ) && !(d.series || '').includes(UI.dateQ) && !(c.位置 || '').includes(UI.dateQ)) return false;
      if (UI.dateFilt === 'ok') return lvOk(st, c.需求等级 || 1);
      if (UI.dateFilt === 'vow') return (+c.好感 || 0) >= 100;
      if (UI.dateFilt === 'att') return !!c.学伴;
      if (UI.dateFilt !== 'all') return (c.阶位 || '').includes(UI.dateFilt);
      return true;
    }).sort((a, b) => {
      const ca = st.角色[a], cb = st.角色[b];
      const ua = lvOk(st, ca.需求等级 || 1) ? 1 : 0, ub = lvOk(st, cb.需求等级 || 1) ? 1 : 0;
      if (ua !== ub) return ub - ua;
      const va = isVowFree(st, ca) ? 1 : 0, vb = isVowFree(st, cb) ? 1 : 0;
      if (va !== vb) return vb - va;
      const fa = +ca.好感 || 0, fb = +cb.好感 || 0;
      if (fa !== fb) return fb - fa;
      const ka = ca.已认识 ? 1 : 0, kb = cb.已认识 ? 1 : 0;
      if (ka !== kb) return kb - ka;
      const aa = ca.学伴 ? 1 : 0, ab = cb.学伴 ? 1 : 0;
      if (aa !== ab) return ab - aa;
      return ca.需求等级 - cb.需求等级;
    });

    const cards = list.map(n => {
      const c = st.角色[n], d = E.CHAR_MAP[n] || { color: '#777', series: '综漫', role: '' };
      const ok = lvOk(st, c.需求等级 || 1), isCel = c.阶位 === '纯血天朝', isAtt = !!c.学伴, isVow = isVowFree(st, c), waitVow = !isVow && (+c.好感 || 0) >= 100, isSel = UI.multi && UI.sel.includes(n);
      const badge = !ok ? `<span class="fbadge lk">🔒 Lv${c.需求等级}</span>` : isVow ? '<span class="fbadge vow">💍 誓约免单</span>' : waitVow ? '<span class="fbadge hot">💌 破100免单</span>' : isAtt ? '<span class="fbadge hm">📚 专属学伴</span>' : isCel ? '<span class="fbadge cel">📜 私人拜帖</span>' : c.好感 >= 60 ? '<span class="fbadge hot">常约指名</span>' : '<span class="fbadge">本日可约</span>';
      const pImg = characterImgTag(n, true);
      const cf = charFormObj(n);
      const priceHtml = isVow ? '<b>恋人直约 · ¥0</b>' : isCel ? '<b>天朝私宴</b>' : `60分 <b>¥${fmtMoney(c.时薪)}</b>`;
      const ctaTxt = !ok ? `🔒 需 Lv${c.需求等级}` : UI.multi ? (isSel ? '✓ 已选中' : '+ 加入同场') : isVow ? '💍 甜蜜邀约' : isCel ? '📜 呈递拜帖' : '💗 指名预约';
      return `<div class="card fcard ${ok ? '' : 'lk'} ${isSel ? 'sel' : ''}" data-pick="${esc(n)}">
        <div class="ck">✓</div>
        <div class="fphoto ${pImg ? '' : 'fphoto-txt'}" style="background:linear-gradient(145deg,${d.color},#1d1526)">${badge}${cf ? `<span class="form-pill">${esc(cf.short || '双形态')}</span>` : ''}${pImg}
          <div class="finit" ${pImg ? 'style="display:none"' : ''}>${esc(n[0])}</div>
          <div class="fgrad"><div class="fname">${esc(n)}</div><div class="fsub">${esc(d.series)} · ${esc(c.位置.split('·')[0])}</div></div>
        </div>
        <div class="finfo">
          <div class="ftags"><span class="ftag">${esc(c.阶位)}</span><span class="ftag">${isVow ? '终极誓约' : '防线' + esc(c.阶段)}</span></div>
          <div class="fprice"><span>${priceHtml}</span><small>♥ ${c.好感}</small></div>
          <div class="jfav"><i style="width:${Math.min(100, c.好感)}%"></i></div>
          <div class="fcta">${ctaTxt}</div>
        </div>
      </div>`;
    }).join('');

    const body = `<div class="fbanner">
      <div class="fbanner-t"><span>✦ 龙脉专属出勤名单 · CAST LIST</span><b>Lv${st.等级} 可约 ${okCount}/${allNames.length} 名</b></div>
      <div class="mode" style="margin:6px 0 0">
        <button class="btn sub ${UI.multi ? '' : 'on'}" id="m1">单人指名</button>
        <button class="btn sub ${UI.multi ? 'on' : ''}" id="m2">${lvOk(st, 4) ? '多人同场指名' : '🔒 多人指名 Lv4'}</button>
      </div>
    </div>
    <div class="searchbar"><input id="dateSearch" value="${esc(UI.dateQ)}" placeholder="🔍 搜索${activeCnt}位已启用角色名 / 作品 / 城区…"></div>
    <div class="fbar">${filts.map(([k, l]) => `<button class="fchip ${UI.dateFilt === k ? 'on' : ''}" data-df="${esc(k)}">${esc(l)}</button>`).join('')}</div>
    ${!UI.multi ? `<div class="fquick">
      <div class="card fqcard" id="randCard"><i>🎲</i><div><b>随机邂逅匹配</b><small>按年龄·职业·性格·禁忌风味抽选路人美少女</small></div><span>›</span></div>
      <div class="card fqcard gold" id="blindCard"><i>🎁</i><div><b>盲盒秘密指名（半价）</b><small>${lvOk(st, 3) ? '从当前已解锁角色里随机派单，见面揭晓' : 'Lv3 解锁（或使用盲盒订单券）'}</small></div><span>›</span></div>
    </div>` : ''}
    <div class="fwall ${UI.multi ? 'multi' : ''}">${cards || `<div class="empty" style="grid-column:1/-1">${UI.dateFilt === 'vow' ? '暂无满好感角色（好感达 100 并完成终极誓约突破后，约会免时薪、服装与互动料金）' : '该筛选下暂无角色'}</div>`}</div>
    ${UI.multi ? `<div class="fbar-stick"><div class="fsum">已选 ${UI.sel.length} 位对象<strong>${lvOk(st, 5) ? '多人同场（不限人数）' : '双人同场（Lv5解锁3人+）'}</strong></div><button class="btn main" id="goMulti" ${UI.sel.length < 2 ? 'disabled' : ''}>💗 下一步（${UI.sel.length}人）</button></div>` : ''}`;

    page('💗 专属预约墙', '随龙脉等级解锁更高阶位与玩法', body);

    document.getElementById('m1').onclick = () => { UI.multi = false; UI.sel = []; render(); };
    document.getElementById('m2').onclick = () => {
      if (!lvOk(st, 4)) return toast('🔒 龙脉权限 Lv4 解锁双人同场，Lv5 解锁三人以上！');
      UI.multi = true; UI.sel = []; render();
    };
    const ds = document.getElementById('dateSearch');
    if (ds) ds.oninput = e => { UI.dateQ = e.target.value.trim(); UI._wantScroll = $v.scrollTop || 0; render(); const i = document.getElementById('dateSearch'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } };
    $v.querySelectorAll('[data-df]').forEach(b => b.onclick = () => { UI.dateFilt = b.dataset.df; render(); });
    const rc = document.getElementById('randCard'); if (rc) rc.onclick = () => { resetBookDraft(); UI.random = true; UI.sel = []; UI.view = 'book'; render(); };
    const bc = document.getElementById('blindCard'); if (bc) bc.onclick = () => {
      const hasCp = (st.优惠券 || []).some(x => x.includes('盲盒'));
      if (!lvOk(st, 3) && !hasCp) return toast('🔒 Lv3 解锁随时盲盒订单（或去商店买一张盲盒订单券）');
      resetBookDraft(); UI.blind = true; UI.sel = []; UI.view = 'book'; render();
    };
    const gm = document.getElementById('goMulti'); if (gm) gm.onclick = () => {
      const picked = UI.sel.slice(); resetBookDraft(); UI.sel = picked; UI.view = 'book'; render();
    };
    $v.querySelectorAll('[data-pick]').forEach(el => el.onclick = () => {
      const n = el.dataset.pick, c = st.角色[n] || {};
      if (!lvOk(st, c.需求等级 || 1)) return toast(`🔒 ${n}（${c.阶位}）需龙脉权限 Lv${c.需求等级} 解锁`);
      if (UI.multi) {
        const maxN = lvOk(st, 5) ? 5 : 2;
        if (UI.sel.includes(n)) UI.sel = UI.sel.filter(x => x !== n);
        else if (UI.sel.length < maxN) UI.sel.push(n);
        else toast(lvOk(st, 5) ? '单次最多同场 5 人' : 'Lv4 最多双人同场，Lv5 解锁多人！');
        render(); return;
      }
      resetBookDraft(); UI.sel = [n]; UI.view = 'book'; render();
    });
  }

  /* ==================== 3. 💘 预约下单详情页（原版完整STEP流程+6部位混搭+55侍奉） ==================== */
  function bookView(st) {
    const B = UI.blind, R = UI.random && !B, names = (B || R) ? [] : UI.sel;
    const one = B || R || names.length === 1;
    const isCel = !B && !R && names.length > 0 && names.every(n => st.角色[n] && st.角色[n].阶位 === '纯血天朝');
    const vowNames = (B || R) ? [] : names.filter(n => isVowFree(st, st.角色[n]));
    const allVow = !B && !R && names.length > 0 && vowNames.length === names.length;
    const hasVow = vowNames.length > 0;
    const paidHourNames = (B || R) ? [] : names.filter(n => {
      const c = st.角色[n];
      return c && c.阶位 !== '纯血天朝' && !isVowFree(st, c);
    });
    const paidOptNames = (B || R) ? [] : names.filter(n => !isVowFree(st, st.角色[n]));
    const optCnt = (B || R) ? 1 : paidOptNames.length;

    // 费用计算（满好感终极誓约免除个人时薪、服装指名与侍奉玩法费，仅保留外部包场与惊喜加项费）
    const uoDisc = 1, gwDisc = 1, mkDisc = 1;
    const baseRate = paidHourNames.reduce((s, n) => s + ((st.角色[n] && st.角色[n].时薪) || 0), 0);
    if (UI.cpSel && isHourlyCoupon(UI.cpSel) && (baseRate <= 0 || (/多人/.test(UI.cpSel) && paidHourNames.length < 2))) {
      UI.cpSel = '';
    }
    let hourCost = (B || R || baseRate <= 0) ? 0 : Math.round(baseRate * UI.bHours * uoDisc);
    if (UI.rec && REC_TIER[UI.rec.tier]) hourCost = Math.round(hourCost * REC_TIER[UI.rec.tier].off);
    if (UI.cpSel && cpInfo(UI.cpSel).k.some(k => /免费/.test(k))) hourCost = Math.max(0, hourCost - Math.round(baseRate * 2 * uoDisc));
    if (UI.cpSel && /半价/.test(UI.cpSel)) hourCost = Math.round(hourCost * 0.5);
    if (UI.cpSel && /多人/.test(UI.cpSel) && paidHourNames.length > 1) hourCost = Math.round(hourCost * 0.72);

    // 双锁制：计算本场目标角色的最低突破防线阶段（盲盒/随机暂按玩家等级）并自动清理超出当前防线的旧勾选项
    const curStage = (B || R || !names.length) ? null : Math.min(...names.map(n => charStageTier(st, st.角色[n])));
    const callGate = menuCheck(st, 2, 3, curStage);
    if (!callGate.ok && UI.bCall) UI.bCall = '';
    if (UI.oSel && UI.oSel !== '默认约会装' && UI.oSel !== '她自己挑' && UI.oSel !== '✨ 她的专属约会装') {
      const og = E.MENU_OUTFITS_GROUPS.find(g => g.items.some(x => x.n === UI.oSel));
      if (og && !menuCheck(st, og.lv, og.lv, curStage).ok) UI.oSel = '默认约会装';
    }
    E.MIX_PARTS.forEach(p => {
      const chosen = UI.mixSel && UI.mixSel[p];
      if (chosen) {
        const it = (MIX_MENU[p] || []).flatMap(g => g.items).find(x => x.n === chosen);
        if (it && !menuCheck(st, it.lv, it.lv, curStage).ok) delete UI.mixSel[p];
      }
    });
    if (UI.aSel.length) {
      UI.aSel = UI.aSel.filter(n => {
        const ag = E.MENU_ACTS_GROUPS.find(g => g.items.some(x => x.n === n));
        return !ag || menuCheck(st, ag.lv, ag.stage || ag.lv, curStage).ok;
      });
    }

    // 服装费用
    let outfitCost = 0, outfitDesc = UI.oSel;
    if (UI.oMode === 'mix') {
      const mp = mixPick(st);
      if (mp) { outfitCost = mp.p * optCnt; outfitDesc = mp.n; } else { outfitDesc = '自由混搭（未选部位，按默认服装）'; }
    } else {
      const found = E.MENU_OUTFITS_GROUPS.flatMap(g => g.items).find(x => x.n === UI.oSel);
      if (found) {
        outfitCost = Math.round(found.p * gwDisc * mkDisc) * optCnt;
        outfitDesc = found.custom ? (UI.oCustom.trim() || found.n) : found.n;
      }
    }
    // 行为/侍奉费用
    const allActs = E.MENU_ACTS_GROUPS.flatMap(g => g.items);
    const pickedActs = UI.aSel.map(n => allActs.find(x => x.n === n)).filter(Boolean);
    const actsCost = pickedActs.reduce((s, x) => s + x.p, 0) * optCnt;
    // 高级包场费用
    let premCost = 0, premDesc = '';
    const hasPremCp = UI.cpSel && cpInfo(UI.cpSel).prem;
    if (UI.pmOn || hasPremCp) {
      if (hasPremCp) {
        const m = UI.cpSel.match(/「([^」]+)」/); premDesc = m ? m[1] : '高级包场';
      } else if (UI.pmVenue === '__c') {
        premDesc = UI.pmCustom.trim() || '自定义尊享包场'; premCost += Math.round(UI.pmTier * mkDisc);
      } else {
        const pv = E.PREM_VENUES.find(x => x.n === UI.pmVenue);
        if (pv) { premDesc = pv.n; premCost += Math.round(pv.p * mkDisc); }
      }
      UI.pmAdds.forEach(an => {
        const ad = E.PREM_ADDS.find(x => x.n === an);
        if (ad) premCost += Math.round(ad.p * mkDisc);
      });
    }
    const total = hourCost + outfitCost + actsCost + premCost;

    // 顶部 Hero
    let head = '';
    if (B) {
      head = `<div class="card rand"><div class="row"><div class="av" style="background:linear-gradient(135deg,#f5b942,#ff5f8f)">🎁</div>
        <div><div class="nm">盲盒秘密指名（半价）</div><div class="rl">从已解锁角色中随机抽选一位赴约，见面揭晓</div></div></div></div>`;
    } else if (R) {
      head = `<div class="sec"><label>🔍 随机邂逅筛选条件（均可留空真随机）</label>
        <div class="row" style="gap:6px"><input id="fAmin" type="number" min="18" value="${esc(UI.fAmin)}" placeholder="最小年龄"><input id="fAmax" type="number" min="18" value="${esc(UI.fAmax)}" placeholder="最大年龄"></div></div>
        <div class="sec"><label>身份 / 职业</label><input id="fJob" value="${esc(UI.fJob)}" placeholder="如：女大学生、茶艺师、新婚人妻、女秘书"></div>
        <div class="sec"><label>性格</label><div class="chips">${E.RANDOM_POOL.PERS.slice(0, 10).map(p => `<button type="button" class="chip ${UI.fPer.includes(p) ? 'on' : ''}" data-rper="${esc(p)}">${esc(p)}</button>`).join('')}</div><input id="fPer" value="${esc(UI.fPer)}" placeholder="可多选或手填"></div>
        <div class="sec"><label>外貌与禁忌风味</label><input id="fLook" value="${esc(UI.fLook)}" placeholder="如：黑长直、黑丝、眼镜、反差人妻"></div>`;
    } else if (one) {
      const n = names[0], c = st.角色[n] || {}, d = E.CHAR_MAP[n] || { color: '#666', series: '', role: '', voice: '' };
      const isAtt = !!c.学伴, isVow = isVowFree(st, c), waitVow = !isVow && (+c.好感 || 0) >= 100;
      const cf = charFormObj(n, UI.bForms && UI.bForms[n]);
      const tone = isVow ? '💍 已立下满好感终极誓约，毫无保留地偏爱你、满心期待与你独处' : isAtt ? '📚 你的专属学伴，随时随地贴身侍候' : c.好感 >= 70 ? '防线已近瓦解，私下对你极度顺从' : c.好感 >= 35 ? '芳心已有隐秘动摇，越界时嘴硬心软' : '尚存礼教与矜持，但难抗纯血龙脉威压';
      const bImg = characterImgTag(n, true, cf ? cf.id : '');
      const fSw = formSwitchHtml(n, cf ? cf.id : '', 'book');
      head = `<div class="bhero">
        <div class="bhero-img" style="background:linear-gradient(145deg,${d.color},#1b1424)">${bImg ? `${bImg}<span class="av-fb">${esc(n[0])}</span>` : esc(n[0])}</div>
        <div class="bhero-info">
          <div><div class="bhero-nm">${esc(n)} <span class="fbadge ${isVow ? 'vow' : isAtt ? 'hm' : isCel ? 'cel' : 'hot'}" style="position:static">${isVow ? '💍 终极誓约' : isAtt ? '📚 学伴' : isCel ? '📜 拜帖' : '指名中'}</span></div>
            <div class="bhero-sub">${esc(d.series)} · ${esc(cf ? (cf.role || c.关系) : c.关系)}</div>
            <div class="tags" style="margin-top:4px"><span class="tag">${esc(c.阶位)}</span><span class="tag">${isVow ? '终极誓约' : '防线' + esc(c.阶段)}</span>${cf ? `<span class="tag">${esc(cf.badge || cf.name)}</span>` : ''}</div>
          </div>
          <div><div class="bhero-rate">${isVow ? '💍 终极誓约直约 · 时薪/装扮/互动全免' : isCel ? '天朝私宴拜帖 · 免时薪' : `基本料金：60分 ¥${fmtMoney(c.时薪)}`} ｜ ♥ ${c.好感}/100</div>
            <div class="jfav" style="margin-top:4px"><i style="width:${Math.min(100, c.好感)}%"></i></div>
          </div>
        </div>
      </div>
      ${fSw}
      <div class="sysprof"><b>📡 龙脉终端侧写 · 专属档案</b>${esc(n)}${cf ? `【${esc(cf.name)}·${esc(cf.height)}】` : ''}：好感 ${c.好感}/100 · 防线${esc(c.阶段)}（${esc(E.STAGE_LABEL[c.阶段] || '')}）${c.醋意 ? ' · 醋意' + '★'.repeat(c.醋意) : ''}｜${tone}<br>💬 ${esc(cf && cf.voice ? cf.voice : d.voice)}</div>
      ${waitVow ? '<div class="note lr-tip-pink" style="margin-top:6px">💌 她已满好感 100！前往她的档案完成「100 · 终极誓约」突破后，约会即可永久免除时薪、装扮与互动料金。</div>' : ''}`;
    } else {
      const multiForms = names.map(n => formSwitchHtml(n, UI.bForms && UI.bForms[n], 'book')).filter(Boolean).join('');
      const bonds = E.matchBonds ? E.matchBonds(names) : [];
      const bondHtml = bonds.map(b => `<div class="bond-card"><div class="bond-hd"><strong>✨ 羁绊共鸣 · ${esc(b.name)}</strong><span class="bond-tag">${esc(b.tag)}</span></div><div class="bond-cue">${esc(b.cue)}</div></div>`).join('');
      const multiVowNote = allVow
        ? '<br><small>💍 全员均已立下终极誓约，时薪、装扮与亲密互动全部免单（仅外部包场及惊喜加项照常计费）。</small>'
        : (hasVow ? `<br><small>💍 ${esc(vowNames.join('、'))} 已享终极誓约免单，本次个人料金仅按其余 ${paidOptNames.length} 位计算。</small>` : '');
      head = `<div class="avs">${names.map(n => avHtml(n, '', UI.bForms && UI.bForms[n])).join('')}</div>
        ${multiForms}${bondHtml}
        <div class="sysprof"><b>${allVow ? `💍 满好感誓约同游（${names.length}位）` : `👯 多人同场指名（${names.length}位）`}</b>${names.map(n => { const cf = charFormObj(n, UI.bForms && UI.bForms[n]); return `${esc(n)}${cf ? `[${esc(cf.name)}]` : ''}(${esc(st.角色[n].阶位)}·♥${st.角色[n].好感}${isVowFree(st, st.角色[n]) ? '·💍免单' : ''})`; }).join(' ｜ ')}${multiVowNote}</div>`;
    }

    // STEP 1: 时长套餐
    const step1 = `<div class="sec"><div class="stephd"><span class="stp">STEP 1</span> ${allVow ? '选择相处时长（DATE）' : '选择派遣套餐（COURSE）'}</div>
      <div class="cgrid">${[2, 3, 4, 6].map(h => {
        const pr = (B || R) ? '见面结算' : allVow ? '💍 恋人直约 ¥0' : (baseRate <= 0 && isCel) ? '天朝私宴' : ('¥' + fmtMoney(Math.round(baseRate * h * uoDisc)));
        return `<button type="button" class="ccard ${UI.bHours === h ? 'on' : ''}" data-hrs="${h}"><b>${h === 6 ? '通宵（6小时）' : h * 60 + '分（' + h + '小时）'}</b><small>${B ? '盲盒半价' : pr}</small></button>`;
      }).join('')}</div></div>`;

    // STEP 2: 地点 + 私宅/自置产业 + 专车/自置载具
    const A = assetD();
    const custProps = (st.自定义不动产 || []).filter(x => x.type !== '车');
    const custVehs = (st.自定义不动产 || []).filter(x => x.type === '车');
    const rooms = window.zmBiz().shops.filter(s => bizLevel(s).vipRoom).map(s => s.name + '·VIP私密包厢');
    const isBizRoom = () => !UI.rec && rooms.includes(UI.bPlace.trim());
    const allOwnHouses = A.houses.concat(custProps.map(x => x.name));
    const allOwnCars = A.cars.map(cid => { const co = E.CARS_DEF.find(x => x.id === cid) || { icon: '🚗' }; return { id: cid, icon: co.icon }; }).concat(custVehs.map(x => ({ id: x.name, icon: '🛸' })));
    const isMirrorCar = !!(UI.bCar && (E.CARS_DEF.find(x => x.id === UI.bCar && x.mirror) || /魔镜/.test(UI.bCar)));
    const step2 = `<div class="sec"><div class="stephd"><span class="stp">STEP 2</span> ${allVow ? '选择约会地点与出行载具' : '选择派遣地点与迎送专车'}</div>
      ${UI.rec ? `<div class="note lr-tip-pink"><b>🔒 今日推荐限定地点：${esc(UI.rec.place)}</b><br><span class="subnote">享受推荐折扣与赏金，地点已锁定</span></div>` : `
      <div class="chips">${E.COMMON_PLACES.map(p => `<button type="button" class="chip ${UI.bPlace === p ? 'on' : ''}" data-plc="${esc(p)}">${esc(p)}</button>`).join('')}</div>
      ${allOwnHouses.length ? `<div style="margin:4px 0"><small class="mu">🏠 我的名下房产 / 产业（免开房费·绝对主场）：</small><div class="chips">${allOwnHouses.map(h => `<button type="button" class="chip ${UI.bPlace.includes(h) ? 'on' : ''}" data-plc="${esc(h)}（我的名下产业）">🏠 ${esc(h)}</button>`).join('')}</div></div>` : ''}
      ${rooms.length ? `<div class="chips">${rooms.map(room => bizButton('bizroom', room, '💎 ' + room + '（名下商铺免包厢费）')).join('')}</div>` : ''}
      <input id="bkPlace" value="${esc(UI.bPlace)}" placeholder="点击上方地点或直接手写东京任意地点">`}
      ${allOwnCars.length ? `<div class="sec"><label>🚗 选载具出行（专属出行体验）</label><div class="chips">
        <button type="button" class="chip ${!UI.bCar ? 'on' : ''}" data-car="">不用载具</button>
        ${allOwnCars.map(co => `<button type="button" class="chip ${UI.bCar === co.id ? 'on' : ''}" data-car="${esc(co.id)}">${co.icon} ${esc(co.id)}</button>`).join('')}
      </div>
      ${isMirrorCar ? `<div style="margin-top:6px"><small style="color:#c93d74">🪞 魔镜长轿高危贴脸停靠选址（里看外清清楚楚，外看里只是镜子）：</small>
        <div class="chips">${E.MIRROR_SPOTS.map(sp => `<button type="button" class="chip ${UI.bMirSpot === sp ? 'on' : ''}" data-mir="${esc(sp)}">${esc(sp)}</button>`).join('')}</div></div>` : ''}</div>` : ''}
    </div>`;

    // STEP 3: 称呼（双锁：需玩家 Lv2 且角色防线③·破50）
    const step3 = callGate.ok
      ? `<div class="sec"><div class="stephd"><span class="stp">STEP 3</span> 她对你的专属称呼</div>
         <div class="chips">${E.CALL_NAMES.map(nm => `<button type="button" class="chip ${UI.bCall === nm ? 'on' : ''}" data-call="${esc(nm)}">${esc(nm)}</button>`).join('')}</div>
         <input id="bkCall" value="${esc(UI.bCall)}" placeholder="不填则按她的性格与阶位自由称呼"></div>`
      : `<div class="sec lockd"><label>🔒 定制她对你的专属称呼</label><div class="note" style="margin-top:0">${esc(callGate.why)} 解锁（可在金手指中一键放行）</div></div>`;

    // STEP 4: 服装指名（整套 vs 6部位自由混搭！双锁：玩家等级 × 角色防线）
    let outfitBody = '';
    if (UI.oMode === 'mix') {
      const tab = UI.mixTab || '上衣';
      const pTabs = E.MIX_PARTS.map(p => `<button type="button" class="chip ${tab === p ? 'on' : ''}" data-mixtab="${p}">${E.MIX_IC[p]}${p}${UI.mixSel[p] ? ' ✓' : ''}</button>`).join('');
      const nw = (MIX_MENU[tab] || []).flatMap(G => G.items).filter(x => isNoWear(x.n));
      const topRow = `<div class="chips" style="margin:6px 0 4px">
        <button type="button" class="chip ${!UI.mixSel[tab] ? 'on' : ''}" data-mixself="1">🙂 她自己挑<small style="opacity:.75;margin-left:4px">免费</small></button>
        ${nw.map(x => { const chk = menuCheck(st, x.lv, x.lv, curStage); const pr = Math.round(x.p * gwDisc * mkDisc); return `<button type="button" class="chip ${UI.mixSel[tab] === x.n ? 'on' : ''}" data-mixit="${esc(x.n)}" ${chk.ok ? '' : 'disabled'}>🚫 ${esc(x.n)}<small style="opacity:.75;margin-left:4px">${chk.ok ? (allVow ? '免单' : pr ? '¥' + pr : '免费') : '🔒' + esc(chk.why)}</small></button>`; }).join('')}
      </div>`;
      const grps = (MIX_MENU[tab] || []).map(G => ({ ...G, items: G.items.filter(x => !isNoWear(x.n)) })).filter(G => G.items.length).map(G => {
        const chk = menuCheck(st, G.lv, G.lv, curStage), gk = 'mix:' + tab + ':' + G.g, open = !!UI.mOpen[gk];
        const hasSel = G.items.some(x => UI.mixSel[tab] === x.n);
        return `<div class="mgrp ${chk.ok ? '' : 'lk'}"><button type="button" class="mgh ${open ? 'on' : ''}" data-mg="${esc(gk)}">
          <span>${open ? '▾' : '▸'} ${chk.ok ? '' : '🔒 '}${esc(G.g)}${hasSel ? ' <b style="color:#ff5f8f">· 已选</b>' : ''}</span>
          <small>${G.items.length}款${chk.ok ? '' : ' · ' + esc(chk.why)}</small></button>
          ${open ? `<div class="chips mgb">${G.items.map(x => { const pr = Math.round(x.p * gwDisc * mkDisc); return `<button type="button" class="chip ${UI.mixSel[tab] === x.n ? 'on' : ''}" data-mixit="${esc(x.n)}" ${chk.ok ? '' : 'disabled'}>${esc(x.n)}<small style="opacity:.75;margin-left:4px">${allVow ? '免单' : '¥' + pr}</small></button>`; }).join('')}</div>` : ''}
        </div>`;
      }).join('');
      const mp = mixPick(st);
      outfitBody = `<div class="chips">${pTabs}</div>${topRow}${grps}
        ${mp ? `<div class="msum">当前混搭（${mp.cnt}部位 · ${allVow ? '💍 誓约免单 ¥0' : '¥' + fmtMoney(mp.p * optCnt) + (hasVow ? ' · 含誓约免单' : '')}）：${esc(mp.parts.join(' ｜ '))}</div>` : `<div class="note">点选6大部位自由搭配（${MIX_TOTAL}款精选单品）；未选部位由她自己挑，想要真空/赤足请点上方「🚫 不穿」。</div>`}`;
    } else {
      const freeO = ['默认约会装', '她自己挑'];
      if (one && names[0] && (st.角色[names[0]].约会次数 || 0) >= 3) freeO.push('✨ 她的专属约会装');
      const grps = E.MENU_OUTFITS_GROUPS.map(G => {
        const chk = menuCheck(st, G.lv, G.lv, curStage), gk = 'o:' + G.g, open = !!UI.mOpen[gk];
        const hasSel = G.items.some(x => UI.oSel === x.n);
        return `<div class="mgrp ${chk.ok ? '' : 'lk'}"><button type="button" class="mgh ${open ? 'on' : ''}" data-mg="${esc(gk)}">
          <span>${open ? '▾' : '▸'} ${chk.ok ? '' : '🔒 '}${esc(G.g)}${hasSel ? ' · 已选' : ''}</span>
          <small>${G.items.length}套${chk.ok ? '' : ' · ' + esc(chk.why)}</small></button>
          ${open ? `<div class="chips mgb">${G.items.map(x => { const pr = Math.round(x.p * gwDisc * mkDisc); return `<button type="button" class="chip ${UI.oSel === x.n ? 'on' : ''}" data-mo="${esc(x.n)}" ${chk.ok ? '' : 'disabled'}>${x.custom ? '✏️ ' : ''}${esc(x.n)}<small style="opacity:.75;margin-left:4px">${allVow ? '免单' : '¥' + pr}</small></button>`; }).join('')}</div>` : ''}
        </div>`;
      }).join('');
      const needCust = E.MENU_OUTFITS_GROUPS.flatMap(g => g.items).some(x => x.custom && UI.oSel === x.n);
      outfitBody = `<div class="chips">${freeO.map(n => `<button type="button" class="chip ${UI.oSel === n ? 'on' : ''}" data-mo="${esc(n)}">${esc(n)}<small style="opacity:.75;margin-left:4px">免费</small></button>`).join('')}</div>
        ${grps}${needCust ? `<input id="oCustom" value="${esc(UI.oCustom)}" placeholder="写下你想让她穿的整套定制服装…" style="margin-top:6px">` : ''}
        <div class="msum">已选穿搭：${esc(outfitDesc)}${allVow ? '（💍 誓约免单 ¥0）' : outfitCost ? ' · ¥' + fmtMoney(outfitCost) + (hasVow ? ' · 含誓约免单' : '') : '（免费）'}</div>`;
    }
    const step4 = `<div class="sec"><div class="stephd"><span class="stp">STEP 4</span> 👗 服装指名（整套 / 6部位自由混搭）</div>
      <div class="chips"><button type="button" class="chip ${UI.oMode === 'set' ? 'on' : ''}" data-omode="set">👗 整套指名（${OUTFIT_TOTAL}套）</button><button type="button" class="chip ${UI.oMode === 'mix' ? 'on' : ''}" data-omode="mix">✨ 自由混搭（6部位·${MIX_TOTAL}款）</button></div>${outfitBody}</div>`;

    // STEP 5: 侍奉与玩法选配（96项，双锁：玩家等级 × 角色防线阶段！）
    const actGrps = E.MENU_ACTS_GROUPS.map(G => {
      const chk = menuCheck(st, G.lv, G.stage || G.lv, curStage), gk = 'a:' + G.g, open = !!UI.mOpen[gk];
      const selN = G.items.filter(x => UI.aSel.includes(x.n)).length;
      return `<div class="mgrp ${chk.ok ? '' : 'lk'}"><button type="button" class="mgh ${open ? 'on' : ''}" data-mg="${esc(gk)}">
        <span>${open ? '▾' : '▸'} ${chk.ok ? '' : '🔒 '}${esc(G.g)}</span>
        <small>${G.items.length}项${selN ? ' · 已选' + selN : (chk.ok ? '' : ' · ' + esc(chk.why))}</small></button>
        ${open ? `<div class="chips mgb">${G.items.map(x => `<button type="button" class="chip ${UI.aSel.includes(x.n) ? 'on' : ''}" data-ma="${esc(x.n)}" ${chk.ok ? '' : 'disabled'}>${x.custom ? '✏️ ' : ''}${esc(x.n)}<small style="opacity:.75;margin-left:4px">${allVow ? '免单' : '¥' + x.p}</small></button>`).join('')}</div>` : ''}
      </div>`;
    }).join('');
    const needActCust = pickedActs.some(x => x.custom);
    const stageTip = curStage === null
      ? ''
      : cheatD().unlockAllMenu
        ? `<div class="note" style="margin:0 0 6px">🔓 已开启金手指「无视等级与防线」，全尺度玩法与装扮已放行。</div>`
        : `<div class="note" style="margin:0 0 6px">🔒 双锁尺度：当前${one ? esc(names[0]) : '本场最低防线'}为 <b>${esc(STAGE_REQ_TXT[curStage])}</b>（玩家 Lv${st.等级}）。随好感完成 25 / 50 / 75 / 100 突破将逐步解锁更高尺度与装扮。</div>`;
    const step5 = `<div class="sec"><div class="stephd"><span class="stp">STEP 5</span> 💗 侍奉与玩法选配（96项 · 双锁制 · 可多选）</div>
      ${stageTip}${actGrps}
      ${needActCust ? `<textarea id="aCustom" rows="2" placeholder="写下你希望她做的专属要求…" style="margin-top:6px">${esc(UI.aCustom)}</textarea>` : ''}
      ${pickedActs.length ? `<div class="msum">已选 ${pickedActs.length} 项：${esc(pickedActs.map(x => x.custom ? (UI.aCustom.trim() || x.n) : x.n).join('、'))} · ${allVow ? '💍 誓约免单 ¥0' : '¥' + fmtMoney(actsCost) + (hasVow ? ' · 含誓约免单' : '')}</div>` : ''}
    </div>`;

    // STEP 6: 💎 高级包场约会（Lv3解锁或有高级约会券）
    let step6 = '';
    if (!B && !R && !UI.rec) {
      if (!UI.pmOn && !hasPremCp) {
        step6 = `<div class="sec"><label>💎 高级包场约会 <small class="mu">全程包场免撞人 · 评分至少A · 额外+3~6好感</small></label>
          <div class="chips"><button type="button" class="chip" id="pmOnBtn">${isBizRoom() ? '💎 已选商铺包厢 · ¥0' : lvOk(st, 3) ? '💎 升级为高级包场约会' : '🔒 Lv3 解锁高级包场'}</button></div></div>`;
      } else {
        const pv = E.PREM_VENUES.find(x => x.n === UI.pmVenue);
        step6 = `<div class="sec pm"><label>💎 高级包场约会 ${hasPremCp ? '' : '<button type="button" class="chip" id="pmOffBtn" style="margin-left:6px">取消包场</button>'}</label>
          <div class="note" style="margin-top:0">保证：全程私密包场不撞熟人；结算评分至少A；好感额外+${Math.min(6, 3 + UI.pmAdds.length)}！</div>
          <div class="vgh">选择包场圣地（15处）</div>
          ${hasPremCp ? `<div class="note">🎟 已使用高级约会券：<b>${esc(premDesc)}</b>（场地费全免）</div>` : `
          <div class="chips">${E.PREM_VENUES.map(v => `<button type="button" class="chip ${UI.pmVenue === v.n ? 'on' : ''}" data-pmv="${esc(v.n)}">${esc(v.n)}<small style="opacity:.75;margin-left:4px">¥${fmtMoney(Math.round(v.p * mkDisc))}</small></button>`).join('')}
            <button type="button" class="chip ${UI.pmVenue === '__c' ? 'on' : ''}" data-pmv="__c">✍️ 自己写场地</button></div>
          ${UI.pmVenue === '__c' ? `<input id="pmCustom" value="${esc(UI.pmCustom)}" placeholder="写下你想包场的地点…"><div class="chips" style="margin-top:4px">${[1500, 4000, 8000].map(t => `<button type="button" class="chip ${UI.pmTier === t ? 'on' : ''}" data-pmt="${t}">¥${fmtMoney(t)}</button>`).join('')}</div>` : ''}
          ${pv ? `<div class="note">${esc(pv.d)}</div>` : ''}`}
          <div class="vgh">惊喜加项（每加一项，结算好感再+1）</div>
          <div class="chips">${E.PREM_ADDS.map(a => `<button type="button" class="chip ${UI.pmAdds.includes(a.n) ? 'on' : ''}" data-pma="${esc(a.n)}">${esc(a.n)}<small style="opacity:.75;margin-left:4px">¥${Math.round(a.p * mkDisc)}</small></button>`).join('')}</div>
          ${UI.pmAdds.some(an => E.PREM_ADDS.find(x => x.n === an && x.custom)) ? `<input id="pmAddC" value="${esc(UI.pmAddC)}" placeholder="写下你想准备的惊喜加项">` : ''}
        </div>`;
      }
    }

    // STEP 7: 优惠券（免时薪时自动收起时薪类特权券，避免白白消耗）
    const allBookCp = E.itemStacks(st.优惠券).filter(({ item }) => {
      const ci = cpInfo(item);
      return B ? ci.g === 'blind' : ci.g === 'book';
    });
    const usableCp = allBookCp.filter(({ item }) => {
      if (B) return true;
      if (!isHourlyCoupon(item)) return true;
      if (baseRate <= 0) return false;
      if (/多人/.test(item) && paidHourNames.length < 2) return false;
      return true;
    });
    const hiddenHourlyCnt = allBookCp.length - usableCp.length;
    const step7 = usableCp.length
      ? `<div class="sec"><label>🎟 使用特权优惠券</label><div class="chips">
        ${usableCp.map(({ item, label }) => `<button type="button" class="chip ${UI.cpSel === item ? 'on' : ''}" data-cp="${esc(item)}">${cpInfo(item).i} ${esc(label)}</button>`).join('')}
      </div>${hiddenHourlyCnt ? '<div class="note" style="margin-top:4px">💍 本次无需支付时薪（或无可叠多人计费），已自动隐藏时薪类特权券以防误用。</div>' : ''}</div>`
      : (hiddenHourlyCnt ? `<div class="sec"><label>🎟 特权优惠券</label><div class="note" style="margin-top:0">💍 本次基础料金已免除，已自动收起时薪类特权券以防白白消耗。</div></div>` : '');

    // STEP 8: 约会暗骰意外 & 天气联动提示（模块 A）
    const tCfg = getTwistCfg();
    const curWx = E.getWeather(st.calendarDate, st.天气, st.时刻);
    const previewPlace = (UI.pmOn || hasPremCp) ? premDesc : (UI.bPlace.trim() || '星汉不夜城·夜市与甜品摊');
    const wxOrderHint = E.getWeatherHintForOrder ? E.getWeatherHintForOrder(curWx, previewPlace, outfitDesc) : '';
    const step8 = `<div class="sec"><label>🎲 STEP 8 · 约会暗骰意外（暗箱封存 · 剧情中揭晓）</label>
      ${wxOrderHint ? `<div class="wx-order-hint">${esc(wxOrderHint)}</div>` : ''}
      <div class="chips">${[[0, '关闭'], [25, '轻度 25%'], [50, '活跃 50%'], [100, '必出 100%']].map(([r, lb]) => `<button type="button" class="chip ${tCfg.dateRate === r ? 'on' : ''}" data-drate="${r}">${lb}</button>`).join('')}</div>
      ${tCfg.dateRate > 0 ? `<div class="chips" style="margin-top:4px">${[['mix', '🎭 综合（含偶发险情）'], ['date', '💞 纯约会日常/修罗场'], ['action', '⚔️ 必出遇敌/特勤险情']].map(([fv, lb]) => `<button type="button" class="chip ${tCfg.dateFlavor === fv ? 'on' : ''}" data-dflav="${fv}">${lb}</button>`).join('')}</div>` : ''}
    </div>`;

    const title = B ? '🎁 盲盒秘密指名' : R ? '🎲 随机邂逅匹配' : allVow ? (one ? `💍 邀约 ${names[0]}` : `💍 恋人同游（${names.length}人）`) : isCel ? '📜 呈递天朝私人拜帖' : (one ? `预约 ${names[0]}` : `多人同场（${names.length}人）`);
    const dockSumTxt = st.钱包 === '∞'
      ? '合计：¥0（真龙黑卡免单）'
      : allVow
        ? (total === 0 ? '合计：¥0（💍 终极誓约免单）' : `外部包场费：¥${fmtMoney(total)}（💍 个人料金全免）`)
        : `合计经费：¥${fmtMoney(total)}`;
    const dockBtnTxt = allVow ? '💍 生成约会邀约' : isCel ? '📜 生成拜帖回执' : '💗 生成预约回执';
    const body = `${head}${step1}${step2}${step3}${step4}${step5}${step6}${step7}${step8}
      <div class="bk-dock"><div class="bk-sum"><b>${dockSumTxt}</b>${st.钱包 !== '∞' && total > st.钱包 ? '<span style="color:#d0342c">余额不足</span>' : `${UI.bHours || 1} 小时`}</div><button class="btn main" id="bkGo">${dockBtnTxt}</button></div>`;

    page(title, `当前权限 Lv${st.等级} · 余额 ${st.钱包 === '∞' ? '∞' : '¥' + fmtMoney(st.钱包)}`, body, { back: goBack });

    const syncInputs = () => {
      const g = id => { const el = document.getElementById(id); return el ? el.value : null; };
      if (g('bkPlace') !== null) UI.bPlace = g('bkPlace');
      if (g('bkCall') !== null) UI.bCall = g('bkCall');
      if (g('oCustom') !== null) UI.oCustom = g('oCustom');
      if (g('aCustom') !== null) UI.aCustom = g('aCustom');
      if (g('pmCustom') !== null) UI.pmCustom = g('pmCustom');
      if (g('pmAddC') !== null) UI.pmAddC = g('pmAddC');
      if (g('fAmin') !== null) UI.fAmin = g('fAmin');
      if (g('fAmax') !== null) UI.fAmax = g('fAmax');
      if (g('fJob') !== null) UI.fJob = g('fJob');
      if (g('fPer') !== null) UI.fPer = g('fPer');
      if (g('fLook') !== null) UI.fLook = g('fLook');
    };
    $v.querySelectorAll('[data-bform]').forEach(b => b.onclick = () => {
      syncInputs();
      const [nm, fid] = String(b.dataset.bform || '').split('|');
      if (nm && fid) {
        UI.bForms = Object.assign({}, UI.bForms, { [nm]: fid });
        render();
      }
    });
    $v.querySelectorAll('[data-hrs]').forEach(b => b.onclick = () => { syncInputs(); UI.bHours = +b.dataset.hrs; render(); });
    bizBind('bizroom', room => { syncInputs(); UI.bPlace = room; UI.pmOn = false; UI.pmAdds = []; if (cpInfo(UI.cpSel).prem) UI.cpSel = ''; render(); });
    $v.querySelectorAll('[data-plc]').forEach(b => b.onclick = () => { syncInputs(); UI.bPlace = b.dataset.plc; render(); });
    $v.querySelectorAll('[data-car]').forEach(b => b.onclick = () => { syncInputs(); UI.bCar = b.dataset.car; render(); });
    $v.querySelectorAll('[data-mir]').forEach(b => b.onclick = () => { syncInputs(); UI.bMirSpot = b.dataset.mir; render(); });
    $v.querySelectorAll('[data-call]').forEach(b => b.onclick = () => { syncInputs(); UI.bCall = b.dataset.call; render(); });
    $v.querySelectorAll('[data-rper]').forEach(b => b.onclick = () => { syncInputs(); const p = b.dataset.rper; UI.fPer = UI.fPer.includes(p) ? UI.fPer.replace(p, '').replace(/[、，]+/g, '、').replace(/^、|、$/g, '') : (UI.fPer ? UI.fPer + '、' + p : p); render(); });
    $v.querySelectorAll('[data-omode]').forEach(b => b.onclick = () => { syncInputs(); UI.oMode = b.dataset.omode; render(); });
    $v.querySelectorAll('[data-mixtab]').forEach(b => b.onclick = () => { syncInputs(); UI.mixTab = b.dataset.mixtab; render(); });
    $v.querySelectorAll('[data-mixself]').forEach(b => b.onclick = () => { syncInputs(); UI.mixSel[UI.mixTab || '上衣'] = ''; render(); });
    $v.querySelectorAll('[data-mixit]').forEach(b => b.onclick = () => { syncInputs(); const p = UI.mixTab || '上衣'; UI.mixSel[p] = UI.mixSel[p] === b.dataset.mixit ? '' : b.dataset.mixit; render(); });
    $v.querySelectorAll('[data-mg]').forEach(b => b.onclick = () => { syncInputs(); UI.mOpen[b.dataset.mg] = !UI.mOpen[b.dataset.mg]; render(); });
    $v.querySelectorAll('[data-mo]').forEach(b => b.onclick = () => { syncInputs(); UI.oSel = b.dataset.mo; render(); });
    $v.querySelectorAll('[data-ma]').forEach(b => b.onclick = () => { syncInputs(); const n = b.dataset.ma; UI.aSel = UI.aSel.includes(n) ? UI.aSel.filter(x => x !== n) : UI.aSel.concat([n]); render(); });
    const pOn = document.getElementById('pmOnBtn'); if (pOn) pOn.onclick = () => { if (!lvOk(st, 3)) return toast('🔒 龙脉权限 Lv3 解锁高级包场'); syncInputs(); UI.pmOn = true; UI.pmVenue = E.PREM_VENUES[0].n; render(); };
    const pOff = document.getElementById('pmOffBtn'); if (pOff) pOff.onclick = () => { syncInputs(); UI.pmOn = false; UI.pmVenue = ''; UI.pmAdds = []; render(); };
    $v.querySelectorAll('[data-pmv]').forEach(b => b.onclick = () => { syncInputs(); UI.pmVenue = b.dataset.pmv; render(); });
    $v.querySelectorAll('[data-pmt]').forEach(b => b.onclick = () => { syncInputs(); UI.pmTier = +b.dataset.pmt; render(); });
    $v.querySelectorAll('[data-pma]').forEach(b => b.onclick = () => { syncInputs(); const n = b.dataset.pma; UI.pmAdds = UI.pmAdds.includes(n) ? UI.pmAdds.filter(x => x !== n) : UI.pmAdds.concat([n]); render(); });
    $v.querySelectorAll('[data-cp]').forEach(b => b.onclick = () => { syncInputs(); UI.cpSel = UI.cpSel === b.dataset.cp ? '' : b.dataset.cp; render(); });
    $v.querySelectorAll('[data-drate]').forEach(b => b.onclick = () => { syncInputs(); saveTwistCfg({ dateRate: +b.dataset.drate }); render(); });
    $v.querySelectorAll('[data-dflav]').forEach(b => b.onclick = () => { syncInputs(); saveTwistCfg({ dateFlavor: b.dataset.dflav }); render(); });

    document.getElementById('bkGo').onclick = () => {
      syncInputs();
      if (st.钱包 !== '∞' && (+st.钱包 || 0) < total) return toast(`⚠️ 余额不足（需 ¥${fmtMoney(total)}，可签到/开箱或开启龙傲天黑卡）`);
      if (UI.pmOn && !UI.pmVenue) return toast('💎 请先选一个高级包场地点');
      const finalPlace = (UI.pmOn || hasPremCp) ? premDesc : (UI.bPlace.trim() || '星汉不夜城·夜市与甜品摊');
      const actNames = pickedActs.map(x => x.custom ? (UI.aCustom.trim() || x.n) : x.n);
      const pmAddNames = UI.pmAdds.map(an => { const ad = E.PREM_ADDS.find(x => x.n === an); return ad && ad.custom ? (UI.pmAddC.trim() || an) : an; });

      const buildReceipt = () => {
        let tgtNames = names.slice(), hiddenLines = [];
        if (B) {
          const pool = Object.keys(st.角色).filter(n => lvOk(st, st.角色[n].需求等级 || 1));
          tgtNames = [pick(pool.length ? pool : Object.keys(st.角色))];
          hiddenLines.push(`盲盒揭晓对象：${tgtNames[0]}（${st.角色[tgtNames[0]].阶位}）`);
        } else if (R) {
          const RP = E.RANDOM_POOL;
          const j = pick(RP.JOBS);
          const age = rnd(Math.max(18, +UI.fAmin || j[1]), Math.max(18, +UI.fAmax || j[2]));
          tgtNames = ['随机邂逅少女'];
          hiddenLines.push(`年龄：${age}岁｜身份：${UI.fJob.trim() || j[0]}｜性格：${UI.fPer.trim() || pick(RP.PERS)}\n气质：${pick(RP.VIBES)}｜外貌：${UI.fLook.trim() || (pick(RP.BODY) + '、' + pick(RP.FACE) + '、' + pick(RP.HAIR))}\n隐藏一面：${pick(RP.HIDDEN)}`);
        }
        const cfgNow = getTwistCfg();
        let rolledTwist = null;
        if (cfgNow.dateRate > 0 && Math.random() * 100 < cfgNow.dateRate && typeof E.rollTwist === 'function') {
          rolledTwist = E.rollTwist(st, {
            mode: cfgNow.dateFlavor || 'mix',
            targets: R ? [] : tgtNames,
            place: finalPlace,
            prem: !!(UI.pmOn || hasPremCp || isBizRoom()),
            strictVenue: true,
            includeCombat: cfgNow.dateFlavor !== 'date',
            unlockAll: !!cheatD().unlockAllMenu,
            withDice: cfgNow.combatDice !== false
          });
          if (rolledTwist) {
            hiddenLines.push(`本场约会暗骰插曲（请在约会推进中自然引爆）：[${rolledTwist.catLabel}] ${rolledTwist.icon} ${rolledTwist.title} — ${rolledTwist.desc}${rolledTwist.dice ? `\n行动命运判定：${rolledTwist.dice.badge}（${rolledTwist.dice.desc}）` : ''}`);
          }
        }
        const hiddenRoll = hiddenLines.length ? `<抽取>\n${hiddenLines.join('\n')}\n</抽取>` : '';
        const headLine = allVow ? `【龙脉私约·满心恋人甜蜜邀约】` : isCel ? `【天朝私帖·特邀私宴同游】` : B ? `【龙脉密约·盲盒秘密指名】` : R ? `【龙脉密约·随机邂逅匹配】` : `【龙脉密约·新订单】`;
        const tgtLine = B ? '盲盒对象（见面揭晓）' : R ? tgtNames.join('、') : tgtNames.map(n => {
          const tc = st.角色[n];
          if (!tc) return n;
          return isVowFree(st, tc)
            ? `${n}（好感${tc.好感}｜终极誓约·满心恋人）`
            : `${n}（好感${tc.好感}｜防线${tc.阶段}·${E.STAGE_LABEL[tc.阶段] || ''}）`;
        }).join('、');
        const paceNote = cheatD().unlockAllMenu
          ? ''
          : (B || R)
            ? '（请按揭晓对象的真实好感与防线阶段演绎，超出其防线的要求她会羞耻抗拒或委婉降级，严禁无铺垫白给。）'
            : '（请严格贴合她当前好感与防线阶段演绎心理拉扯与礼教反差，严禁无铺垫白给。）';
        const wxNowOrder = E.getWeather(st.calendarDate, st.天气, st.时刻);
        const wxOrderCue = E.getWeatherHintForOrder ? E.getWeatherHintForOrder(wxNowOrder, finalPlace, outfitDesc) : '';
        const chosenForms = {};
        if (!B && !R) {
          tgtNames.forEach(n => {
            const cf = charFormObj(n, UI.bForms && UI.bForms[n]);
            if (cf) chosenForms[n] = `${cf.name}（${cf.height}）`;
          });
        }
        const formEntries = Object.entries(chosenForms);
        const matchedBonds = (!B && !R && E.matchBonds) ? E.matchBonds(tgtNames) : [];
        const lines = [
          headLine,
          `对象：${tgtLine}`,
          ...(formEntries.length ? [`指定形态：${formEntries.map(([k, v]) => `${k}→${v}`).join('、')}（请严格按该形态的体型、外观与语感演绎）`] : []),
          ...(matchedBonds.length ? [`羁绊共鸣：${matchedBonds.map(b => `【${b.name}】${b.cue}`).join('；')}`] : []),
          ...(hiddenRoll ? [hiddenRoll] : []),
          `时长：${UI.bHours}小时${UI.rec ? `（今日推荐·${REC_TIER[UI.rec.tier].nm}）` : ''}`,
          `地点：${finalPlace}${UI.pmOn || hasPremCp || isBizRoom() ? '（💎全程高级包场，绝不撞见熟人，结算保底A评且好感额外加成）' : ''}`,
          ...(pmAddNames.length ? [`包场加项：${pmAddNames.join('、')}`] : []),
          ...(UI.bCar ? [`迎送载具：${UI.bCar}${isMirrorCar && UI.bMirSpot ? '｜魔镜停靠点：' + UI.bMirSpot : ''}`] : []),
          `对我的称呼：${callGate.ok && UI.bCall.trim() ? UI.bCall.trim() : '按她当前性格与阶位自然称呼'}`,
          `指定服装：${outfitDesc}`,
          `希望她做的事（侍奉/玩法）：${actNames.length ? actNames.join('、') : '自然亲密相处'}`,
          ...(wxOrderCue ? [`气象氛围：${wxOrderCue}`] : []),
          ...(UI.cpSel ? [`使用优惠券：${UI.cpSel}`] : []),
          ...(UI.rec ? [`推荐条件：${UI.rec.cond}`] : []),
          allVow
            ? `（我通过龙脉手机直接向已立下终极誓约的她发出约会邀约，我们按约会面。这是满好感恋人之间不含金钱雇佣关系的甜蜜独处，面对这次邀约与期待的装扮，她赴约现身时会是怎样的神态、衣着细节与开场反应？）`
            : `（我在龙脉手机按下了【立即预约】，我们按约会面。面对这次邀约、指定装扮与当前心防阶段，她赴约现身时会是怎样的神态、衣着细节与开场反应？）${paceNote}`
        ];
        return { txt: lines.join('\n'), tgtNames, finalPlace, actNames, twist: rolledTwist, forms: chosenForms, bonds: matchedBonds };
      };
      previewReceipt(st, buildReceipt, { total, isCel, allVow, B, R, prem: !!(UI.pmOn || hasPremCp || isBizRoom()) });
    };
  }

  function previewReceipt(st, buildFn, meta) {
    UI.view = 'preview';
    let cur = buildFn(), peek = false;
    const oid = 'ZM-' + String(Date.now()).slice(-6);
    const hasSealed = () => /<抽取>[\s\S]*?<\/抽取>/.test(cur.txt);
    const showTxt = () => peek ? cur.txt : cur.txt.replace(/<抽取>[\s\S]*?<\/抽取>/, cur.twist && !meta.B && !meta.R ? '🎲 本场已埋入 1 条随机暗骰插曲，剧情中揭晓' : '🎲 随机/暗骰结果已封存，见面揭晓');

    const renderPv = () => {
      const sealed = hasSealed();
      const pvHead = meta.allVow ? '💍 恋人私约邀请函' : '🎫 龙脉电子回执';
      const pvTitle = meta.allVow ? '💍 恋人约会邀约' : '电子预约回执';
      const pvSub = meta.total > 0 && st.钱包 !== '∞'
        ? (meta.allVow ? '确认后将扣除外部包场/加项费并同步至酒馆对话' : '确认后将自动扣费并同步至酒馆对话')
        : '本次免单直约，确认后将同步至酒馆对话';
      const body = `<div class="receipt"><div class="receipt-hd"><strong>${pvHead}</strong><span>单号 ${oid}</span></div>
        <pre id="pvPre" style="margin:0;border:none;padding:0;background:transparent">${esc(showTxt())}</pre></div>
        ${(meta.B || meta.R || sealed) ? `<div class="qf"><button class="btn sub" id="pvPeek">${peek ? '🙈 收起偷看' : (cur.twist && !meta.B && !meta.R ? '👀 偷看暗骰插曲' : '👀 偷看暗箱结果')}</button><button class="btn sub" id="pvReroll">🎲 重新抽取</button></div>` : ''}
        <div class="actions"><button class="btn sub" id="pvFill">✍️ 放进输入框</button><button class="btn main" id="pvSend">${meta.allVow ? '💍 发送甜蜜邀约' : '💘 发送订单'}</button></div>`;
      page(pvTitle, pvSub, body, { back: () => { UI.view = 'book'; render(); } });
      if (meta.B || meta.R || sealed) {
        document.getElementById('pvPeek').onclick = () => { peek = !peek; renderPv(); };
        document.getElementById('pvReroll').onclick = () => { cur = buildFn(); renderPv(); toast('🎲 已重新抽取'); };
      }
      const commitOrder = (fill) => {
        const ord = {
          who: cur.tgtNames, hours: UI.bHours, place: cur.finalPlace,
          outfit: UI.oMode === 'mix' ? '6部位自由混搭' : UI.oSel,
          acts: cur.actNames, prem: meta.prem, stealth: UI.cpSel.includes('隐匿'), invite: meta.isCel, vow: !!meta.allVow,
          ...(cur.forms && Object.keys(cur.forms).length ? { forms: cur.forms } : {}),
          ...(cur.bonds && cur.bonds.length ? { bonds: cur.bonds.map(b => `【${b.name}】${b.cue}`) } : {}),
          ...(cur.twist ? { twist: `${cur.twist.icon} ${cur.twist.title}：${cur.twist.desc.slice(0, 72)}` } : {})
        };
        const lns = [`订单：${JSON.stringify(ord)}`, `地点：${cur.finalPlace}`];
        if (cur.forms) {
          Object.entries(cur.forms).forEach(([nm, fv]) => lns.push(`${nm}：形态→${fv}`));
        }
        if (!meta.R) lns.push(`同行：${cur.tgtNames.join('、')}`);
        if (meta.total > 0 && st.钱包 !== '∞') lns.push(`钱包：-${meta.total}（${meta.allVow ? '终极誓约约会·外部包场' : meta.isCel ? '天朝私宴筹备' : '龙脉密约下单'}）`);
        if (UI.cpSel) lns.push(`优惠券-：${UI.cpSel}`);
        if (UI.rec) {
          const rk = UI.rec.k;
          patchExt(vv => { if (vv.zm_daily_rec && vv.zm_daily_rec.items[rk]) vv.zm_daily_rec.items[rk].used = true; });
          const tr = REC_TIER[UI.rec.tier];
          if (tr && tr.bounty) lns.push(`钱包：+${tr.bounty}（${tr.nm}预付赏金）`);
          if (tr && tr.xp) lns.push(`经验：${tr.xp}`);
        }
        window.zmLedger(lns);
        checkAchieve(st, 'first_order');
        showStamp(UI.rec && UI.rec.tier === '高' ? '🎯 高危赏金单 · LOCKED' : meta.allVow ? '💍 甜蜜邀约 · LOCKED' : '💗 订单成立 · DISPATCHED', !!(UI.rec && UI.rec.tier === '高'));
        UI.view = 'home'; UI.nav = 'home';
        window.zmSendChat(cur.txt, !fill);
      };
      document.getElementById('pvFill').onclick = () => commitOrder(true);
      document.getElementById('pvSend').onclick = () => commitOrder(false);
    };
    renderPv();
  }

  /* ==================== 4. 💬 聊天（私聊 / 群聊 / 朋友圈 / 匿名论坛） ==================== */
  function smsListView(st) {
    const sms = window.zmSmsData();
    const gd = window.zmGrpData ? window.zmGrpData() : { msgs: {}, unread: {} };
    const mom = window.zmMomData ? window.zmMomData() : { posts: [], unread: 0, busyRefresh: false, busyPostId: '' };
    const forum = window.zmForumData ? window.zmForumData() : { posts: [], unread: 0, busyRefresh: false, busyPostId: '' };
    const dmUn = Object.values(sms.unread || {}).reduce((a, x) => a + (+x || 0), 0);
    const grpUn = Object.values(gd.unread || {}).reduce((a, x) => a + (+x || 0), 0);
    const momUn = +mom.unread || 0;
    const forumUn = +forum.unread || 0;
    if (UI.smsTab === 'mom' && momUn && window.zmPhoneIsOpen()) window.zmMomRead();
    if (UI.smsTab === 'forum' && forumUn && window.zmPhoneIsOpen() && window.zmForumRead) window.zmForumRead();
    const bd = n => n ? `<span class="bd">${n > 9 ? '9+' : n}</span>` : '';
    const tabs = `<div class="tabs tabs-4">
      <button class="btn ${UI.smsTab === 'dm' ? 'main' : 'sub'}" data-smst="dm">💬 私聊${bd(dmUn)}</button>
      <button class="btn ${UI.smsTab === 'grp' ? 'main' : 'sub'}" data-smst="grp">📡 群聊${bd(grpUn)}</button>
      <button class="btn ${UI.smsTab === 'mom' ? 'main' : 'sub'}" data-smst="mom">🌸 朋友圈${bd(UI.smsTab === 'mom' ? 0 : momUn)}</button>
      <button class="btn ${UI.smsTab === 'forum' ? 'main' : 'sub'}" data-smst="forum">📰 论坛${bd(UI.smsTab === 'forum' ? 0 : forumUn)}</button>
    </div>`;
    let body = '';
    if (UI.smsTab === 'grp') {
      const grpActive = g => g.members.filter(n => !!st.角色[n]);
      const grpKnown = g => g.members.filter(n => st.角色[n] && st.角色[n].已认识);
      const activeGrps = E.GROUPS_DEF.filter(g => grpActive(g).length > 0);
      const unlockedGrps = activeGrps.filter(g => grpKnown(g).length > 0);
      const lockedGrps = activeGrps.filter(g => grpKnown(g).length === 0);
      const renderOpenGrp = g => {
        const km = grpKnown(g), am = grpActive(g);
        const last = (gd.msgs[g.id] || []).slice(-1)[0];
        const gun = (gd.unread && gd.unread[g.id]) || 0;
        const gm = (gd.memos && gd.memos[g.id]) || {};
        const pinTag = gm.pin ? '📌 ' : (gm.text ? '📝 ' : '');
        return `<div class="th" data-gid="${esc(g.id)}"><div class="av" style="background:linear-gradient(135deg,#ff5f8f,#b08fe9)">📡</div>
          <div class="tx"><b>${pinTag}${esc(g.name)}</b><div>${last ? esc(last.from + ': ' + last.text) : `已结识 ${km.slice(0, 3).join('、')}${km.length > 3 ? '等' : ''} · 点击进入群聊`}</div></div>
          ${gun ? `<span class="bd">${gun > 9 ? '9+' : gun}</span>` : `<span class="tag">已识${km.length}/${am.length}</span>`}</div>`;
      };
      const renderLockedGrp = g => `<div class="th locked" data-glock="${esc(g.id)}"><div class="av" style="background:#b99ca8">🔒</div>
        <div class="tx"><b>${esc(g.name)}</b><div>结识该区至少 1 位成员后自动拉群（${esc(g.desc.slice(0, 22))}…）</div></div>
        <span class="tag">未解锁</span></div>`;
      body = (unlockedGrps.length
        ? unlockedGrps.map(renderOpenGrp).join('')
        : '<div class="empty">暂未加入任何城区群，在剧情中结识某区角色后将自动解锁对应城区群。</div>')
        + (lockedGrps.length ? `<div class="grp-div">🔒 待解锁城区群（结识该区成员自动入群）</div>${lockedGrps.map(renderLockedGrp).join('')}` : '');
    } else if (UI.smsTab === 'mom') {
      const meName = (window.zmUser ? window.zmUser() : '我') || '我';
      const cfg = window.zmSmsCfg ? window.zmSmsCfg() : { source: 'follow', model: '' };
      const apiTag = cfg.source === 'follow' ? '跟随主API' : (cfg.model ? `副API·${cfg.model}` : '独立副API');
      const knownCnt = Object.keys(st.角色 || {}).filter(n => st.角色[n].已认识).length;
      const posts = (mom.posts || []).filter(p => {
        if (UI.momFilt === 'mine') return !!p.isMe;
        if (UI.momFilt === 'known') return !p.isMe && st.角色[p.author] && st.角色[p.author].已认识;
        return !!p.isMe || (st.角色[p.author] && st.角色[p.author].已认识);
      });
      const composeHtml = UI.momCompose ? `<div class="mom-compose">
        <textarea id="momText" placeholder="分享此刻的东京见闻、约会心情或日常…发布后已结识的好友们会自动来点赞评论"></textarea>
        <input id="momLoc" placeholder="📍 定位（留空默认：${esc(st.地点 || '东京2077')}）">
        <input id="momPhoto" placeholder="📷 配图画面文字描述（选填，例如：雨夜落地窗外的浮空神州霓虹）">
        <div class="ops" style="display:flex;gap:6px">
          <button class="btn sub sm" id="momCancel" style="flex:1">取消</button>
          <button class="btn main sm" id="momSubmit" style="flex:2" ${mom.busyPostId ? 'disabled' : ''}>🚀 发布动态</button>
        </div>
      </div>` : '';
      const cardsHtml = posts.length ? posts.map(p => {
        const isMe = !!p.isMe;
        const c = !isMe ? (st.角色[p.author] || null) : null;
        const d = !isMe ? (E.CHAR_MAP[p.author] || {}) : {};
        const liked = Array.isArray(p.likes) && p.likes.includes('__ME__');
        const lkNames = (p.likes || []).map(x => x === '__ME__' ? meName : x);
        const cmts = p.comments || [];
        const isBusy = mom.busyPostId === p.id;
        const av = isMe
          ? `<div class="av" style="background:linear-gradient(135deg,#f5b942,#ff5f8f)">🐉</div>`
          : avHtml(p.author, `data-mgirl="${esc(p.author)}"`);
        const metaTag = isMe
          ? '<span class="tag">真龙序列</span>'
          : (c ? `<span class="tag">${esc(c.阶位 || '')}</span>${c.已认识 ? `<span class="tag">♥${c.好感}</span>` : ''}` : '');
        const subTxt = isMe ? esc(p.time || '') : `${d.series ? esc(d.series) + ' · ' : ''}${esc(p.time || '')}`;
        const boxShow = lkNames.length || cmts.length || isBusy;
        return `<div class="mom-post ${isMe ? 'me' : ''}">
          <div class="mom-hd">${av}
            <div class="mmeta">
              <div class="mnm" ${!isMe && c ? `data-mgirl="${esc(p.author)}"` : ''}>${esc(isMe ? meName : p.author)} ${metaTag}</div>
              <div class="msub">${subTxt}</div>
            </div>
            <button class="mom-del" data-mdel="${esc(p.id)}" title="删除动态">✕</button>
          </div>
          <div class="mom-txt">${esc(p.text)}</div>
          ${p.photo ? `<div class="mom-photo"><i>📷</i><span>${esc(p.photo)}</span></div>` : ''}
          ${p.loc ? `<div class="mom-loc">📍 ${esc(p.loc)}</div>` : ''}
          <div class="mom-ops">
            <button class="btn sub sm ${liked ? 'liked' : ''}" data-mlike="${esc(p.id)}">${liked ? '❤️ 已赞' : '🤍 赞'}${lkNames.length ? ' ' + lkNames.length : ''}</button>
            <button class="btn sub sm" data-mcmt="${esc(p.id)}">💬 评论${cmts.length ? ' ' + cmts.length : ''}</button>
            ${!isMe && c && c.已认识 ? `<button class="btn sub sm" data-mchat="${esc(p.author)}">✉️ 私聊</button>` : ''}
          </div>
          ${boxShow ? `<div class="mom-box">
            ${lkNames.length ? `<div class="mom-likes">❤️ ${esc(lkNames.join('、'))}</div>` : ''}
            ${cmts.map(cm => {
              const w = cm.isMe || cm.who === '__ME__' ? meName : cm.who;
              const rto = cm.replyTo ? (cm.replyTo === '__ME__' ? meName : cm.replyTo) : '';
              return `<div class="mom-cmt"><b>${esc(w)}</b>${rto ? `<span class="rto">回复</span><b>${esc(rto)}</b>` : ''}：${esc(cm.text)}</div>`;
            }).join('')}
            ${isBusy ? `<div class="mom-busy">💬 好友们正在输入回复……</div>` : ''}
          </div>` : ''}
          ${UI.momReplyId === p.id ? `<div class="mom-inp">
            <input id="momCmtInp" placeholder="写一句评论，发送后她会回复你…">
            <button class="btn main sm" id="momCmtSend" data-mpid="${esc(p.id)}" ${isBusy ? 'disabled' : ''}>发送</button>
          </div>` : ''}
        </div>`;
      }).join('') : `<div class="empty">${UI.momFilt === 'mine' ? '你还没有发过朋友圈，点上方「✍️ 发朋友圈」晒一条！' : (knownCnt ? '好友圈还是空的～点上方「✨ 刷新好友动态」看看已结识的她今天发了什么！' : '暂无已结识好友，在剧情中结识她后即可互刷朋友圈。')}</div>`;

      body = `<div class="mom-bar">
        <button class="btn main sm" id="momRefBtn" style="flex:1.4" ${mom.busyRefresh ? 'disabled' : ''}>${mom.busyRefresh ? '⏳ 刷新动态中…' : '✨ 刷新好友动态'}</button>
        <button class="btn sub sm" id="momNewBtn" style="flex:1">${UI.momCompose ? '✕ 收起编辑' : '✍️ 发朋友圈'}</button>
      </div>
      <div class="chips" style="align-items:center;margin-bottom:8px">
        ${[['all', '✨ 好友圈'], ['known', '💛 仅看她们'], ['mine', '📝 我的']].map(([k, l]) => `<button class="chip ${UI.momFilt === k ? 'on' : ''}" data-mfilt="${k}" style="min-height:28px;font-size:12px;padding:2px 10px">${l}</button>`).join('')}
        <button class="btn sub sm" id="momApiBtn" style="margin-left:auto;min-height:26px;font-size:11px;padding:0 8px">⚙️ ${esc(apiTag)}</button>
      </div>
      ${composeHtml}${cardsHtml}`;
    } else if (UI.smsTab === 'forum') {
      const cfg = window.zmSmsCfg ? window.zmSmsCfg() : { source: 'follow', model: '' };
      const apiTag = cfg.source === 'follow' ? '跟随主API' : (cfg.model ? `副API·${cfg.model}` : '独立副API');
      const boards = Array.isArray(E.FORUM_BOARDS) ? E.FORUM_BOARDS : [];
      const bMap = Object.fromEntries(boards.map(b => [b.id, b]));
      const allPosts = Array.isArray(forum.posts) ? forum.posts : [];
      const posts = allPosts.filter(p => {
        if (UI.forumBoard === 'mine') return !!p.isMe;
        if (UI.forumBoard === 'all') return true;
        return p.board === UI.forumBoard;
      });
      const composeHtml = UI.forumCompose ? `<div class="bbs-compose">
        <select id="bbsBoardSel">
          ${boards.map(b => `<option value="${esc(b.id)}" ${UI.forumPostBoard === b.id ? 'selected' : ''}>${b.icon} ${esc(b.name)}（${esc(b.tag)}）</option>`).join('')}
        </select>
        <input id="bbsTitle" placeholder="帖子标题（例如：【求问】刚才星汉不夜城上空那道光是实景拍摄吗？）">
        <textarea id="bbsText" placeholder="以匿名路人视角发帖吃瓜、吐槽或爆料…发布后路人网友会赶来盖楼，且会微弱回传为东京街头传闻（绝不暴露你的真实身份）"></textarea>
        <input id="bbsPhoto" placeholder="📷 配图画面文字简述（选填）">
        <input id="bbsHandle" value="${esc(UI.forumHandle || '')}" placeholder="🎭 匿名马甲（留空自动随机，如：涩谷夜班店员 #4092）">
        <div class="ops" style="display:flex;gap:6px">
          <button class="btn sub sm" id="bbsCancel" style="flex:1">取消</button>
          <button class="btn main sm" id="bbsSubmit" style="flex:2" ${forum.busyPostId ? 'disabled' : ''}>🚀 匿名发帖</button>
        </div>
      </div>` : '';
      const cardsHtml = posts.length ? posts.map(p => {
        const bm = bMap[p.board] || { icon: '🌆', name: '东京街谈' };
        const replies = Array.isArray(p.replies) ? p.replies : [];
        const isBusy = forum.busyPostId === p.id;
        const expanded = !!UI.forumExp[p.id] || replies.length <= 2 || isBusy;
        const shownReplies = expanded ? replies : replies.slice(0, 2);
        return `<div class="bbs-post ${p.isMe ? 'me' : ''} ${p.isRumor ? 'rumor' : ''}">
          <div class="bbs-top">
            <span class="bbs-board ${esc(p.board || 'city')}">${bm.icon} ${esc(bm.name)}</span>
            ${p.isRumor ? '<span class="bbs-rumor">👀 侧面传闻</span>' : ''}
            ${p.isMe ? '<span class="bbs-self">📝 我的匿名帖</span>' : ''}
            <button class="bbs-del" data-fdel="${esc(p.id)}" title="删除帖子">✕</button>
          </div>
          <div class="bbs-ttl">${esc(p.title)}</div>
          <div class="bbs-meta">
            <span class="bbs-hnd">🎭 ${esc(p.handle || '匿名市民')}</span>
            ${p.loc ? `<span>📍 ${esc(p.loc)}</span>` : ''}
            <span>${esc(p.time || '')}</span>
          </div>
          <div class="bbs-txt">${esc(p.text)}</div>
          ${p.photo ? `<div class="mom-photo"><i>📷</i><span>${esc(p.photo)}</span></div>` : ''}
          <div class="bbs-ops">
            <button class="btn sub sm ${p.upvoted ? 'upvoted' : ''}" data-fup="${esc(p.id)}">${p.upvoted ? '🔥 已顶' : '🔥 顶贴'} ${+p.upvotes || 0}</button>
            <button class="btn sub sm" data-frep="${esc(p.id)}">💬 盖楼${replies.length ? ' ' + replies.length : ''}</button>
            ${replies.length > 2 ? `<button class="btn sub sm" data-fexp="${esc(p.id)}">${expanded ? '▴ 收起楼层' : `▾ 展开全部 ${replies.length} 楼`}</button>` : ''}
          </div>
          ${(shownReplies.length || isBusy) ? `<div class="bbs-floors">
            ${shownReplies.map((r, idx) => `<div class="bbs-fl">
              <div class="bbs-fl-hd">
                <span class="bbs-fl-no">${idx + 2}L</span>
                <span class="bbs-fl-nm ${r.isMe ? 'me' : ''}">${esc(r.handle || '匿名路人')}</span>
                ${r.quote ? `<span class="bbs-fl-q">回复 ${esc(r.quote)}</span>` : ''}
              </div>
              <div>${esc(r.text)}</div>
            </div>`).join('')}
            ${(!expanded && replies.length > 2) ? `<button class="bbs-more" data-fexp="${esc(p.id)}">还有 ${replies.length - 2} 条路人跟帖，点击展开 ›</button>` : ''}
            ${isBusy ? `<div class="mom-busy">💬 吃瓜路人正在赶来盖楼……</div>` : ''}
          </div>` : ''}
          ${UI.forumReplyId === p.id ? `<div class="bbs-inp">
            <input id="bbsRepInp" placeholder="匿名回一楼，发送后路人网友会接话…">
            <button class="btn main sm" id="bbsRepSend" data-fpid="${esc(p.id)}" ${isBusy ? 'disabled' : ''}>发送</button>
          </div>` : ''}
        </div>`;
      }).join('') : `<div class="empty">${UI.forumBoard === 'mine' ? '你还没有发过匿名帖，点上方「✍️ 匿名发帖」去带一波节奏吧！' : '该板块暂时空空如也，点上方「✨ 刷一批新帖」看看东京路人都在聊什么！'}</div>`;

      body = `<div class="bbs-hero">
        <div><b>📰 东京公网 · 匿名讨论版</b><small>纯路人市民百态 + 侧面目击传闻 · 0好感副作用 · 匿名发帖微弱回传城市舆论</small></div>
      </div>
      <div class="mom-bar">
        <button class="btn main sm" id="bbsRefBtn" style="flex:1.4" ${forum.busyRefresh ? 'disabled' : ''}>${forum.busyRefresh ? '⏳ 刷帖中…' : '✨ 刷一批新帖'}</button>
        <button class="btn sub sm" id="bbsNewBtn" style="flex:1">${UI.forumCompose ? '✕ 收起发帖' : '✍️ 匿名发帖'}</button>
      </div>
      <div class="chips" style="align-items:center;margin-bottom:8px">
        ${[['all', '🔥 全部'], ...boards.map(b => [b.id, `${b.icon} ${b.name}`]), ['mine', '📝 我的帖']].map(([k, l]) => `<button class="chip ${UI.forumBoard === k ? 'on' : ''}" data-fboard="${esc(k)}" style="min-height:28px;font-size:12px;padding:2px 9px">${l}</button>`).join('')}
        <button class="btn sub sm" id="bbsApiBtn" style="margin-left:auto;min-height:26px;font-size:11px;padding:0 8px">⚙️ ${esc(apiTag)}</button>
      </div>
      ${composeHtml}${cardsHtml}`;
    } else {
      const ppl = Object.keys(st.角色).filter(n => {
        const hasHist = !!(sms.threads[n] && sms.threads[n].length);
        if (!st.角色[n].已认识 && !hasHist) return false;
        const d = E.CHAR_MAP[n] || {};
        if (UI.smsQ) return n.includes(UI.smsQ) || (d.series || '').includes(UI.smsQ);
        return true;
      }).sort((a, b) => {
        const ua = sms.unread[a] || 0, ub = sms.unread[b] || 0;
        if (ub !== ua) return ub - ua;
        const la = (sms.threads[a] || []).slice(-1)[0], lb = (sms.threads[b] || []).slice(-1)[0];
        const sa = (la && la.seq) || 0, sb = (lb && lb.seq) || 0;
        if (sb !== sa) return sb - sa;
        return (st.角色[b].好感 || 0) - (st.角色[a].好感 || 0);
      });
      body = `<div class="searchbar"><input id="smsQ" value="${esc(UI.smsQ)}" placeholder="🔍 搜索已结识好友…"><button class="btn main sm" id="smsRandBtn">✨ 来信</button></div>`
        + (ppl.length ? ppl.map(n => {
          const c = st.角色[n] || {}, last = (sms.threads[n] || []).slice(-1)[0], un = sms.unread[n] || 0;
          const dmM = (sms.memos && sms.memos[n]) || {};
          const pinTag = dmM.pin ? '📌 ' : (dmM.text ? '📝 ' : '');
          const shortT = last && last.t ? String(last.t).split(/\s+/).slice(-1)[0] : '';
          return `<div class="th" data-chat="${esc(n)}">${avHtml(n)}<div class="tx"><b>${pinTag}${esc(n)} <small style="font-weight:400;color:#b48a9b">${esc(c.关系 || '')}</small></b>
            <div>${last ? esc((last.from === 'me' ? '我: ' : '') + last.text) : '已结识 · 点击发起加密私聊'}</div></div>
            <div class="dm-r">${shortT ? `<span class="dm-t">${esc(shortT)}</span>` : ''}${un ? `<span class="bd">${un}</span>` : `<span class="dm-t">${last ? '已读' : '在线'}</span>`}</div></div>`;
        }).join('') : '<div class="empty">暂无已结识好友。请先在剧情中相遇，或去「👥 她们 → 🗺️ 寻访」查看各区偶遇线索。</div>');
    }
    page('💬 聊天', '已结识好友 · 群聊 · 朋友圈 · 匿名论坛', tabs + body, { right: '<button class="icon-btn" id="goSmsSet" title="AI接口设置">⚙️</button>' });
    document.getElementById('goSmsSet').onclick = () => { UI.view = 'smsset'; render(); };
    $v.querySelectorAll('[data-smst]').forEach(b => b.onclick = () => {
      UI.smsTab = b.dataset.smst;
      if (UI.smsTab === 'mom' && window.zmMomRead) window.zmMomRead();
      if (UI.smsTab === 'forum' && window.zmForumRead) window.zmForumRead();
      render();
    });
    const sq = document.getElementById('smsQ'); if (sq) sq.oninput = e => { UI.smsQ = e.target.value.trim(); UI._wantScroll = $v.scrollTop || 0; render(); const i = document.getElementById('smsQ'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } };
    const sr = document.getElementById('smsRandBtn'); if (sr) sr.onclick = async () => { toast('📡 正在接通好友来信…'); const r = await window.zmSmsAuto(); if (!r.ok) toast(r.err || '暂无已结识好友'); };
    $v.querySelectorAll('[data-chat]').forEach(el => el.onclick = () => { UI.chatWith = el.dataset.chat; window.zmSmsRead(UI.chatWith); UI.view = 'chat'; render(); });
    $v.querySelectorAll('[data-gid]').forEach(el => el.onclick = () => { UI.grpWith = el.dataset.gid; if (window.zmGrpRead) window.zmGrpRead(UI.grpWith); UI.view = 'grp'; render(); });
    $v.querySelectorAll('[data-glock]').forEach(el => el.onclick = () => {
      const g = E.GROUPS_DEF.find(x => x.id === el.dataset.glock);
      toast(`🔒 尚未结识「${g ? g.name : '该城区'}」成员，去「她们 → 🗺️ 寻访」偶遇该区角色后自动入群`);
    });

    // 朋友圈事件绑定
    const mr = document.getElementById('momRefBtn');
    if (mr) mr.onclick = async () => {
      if (UI.momFilt === 'mine') UI.momFilt = 'all';
      toast('🌸 正在用 AI 刷新已结识好友的朋友圈…');
      const r = await window.zmMomRefresh('known');
      if (r && r.ok) toast(`🌸 刷出 ${r.count} 条好友新动态！`);
      else toast('⚠️ 刷新失败：' + ((r && r.err) || '请检查 AI 接口设置'));
      render();
    };
    const mn = document.getElementById('momNewBtn');
    if (mn) mn.onclick = () => { UI.momCompose = !UI.momCompose; render(); };
    const mc = document.getElementById('momCancel');
    if (mc) mc.onclick = () => { UI.momCompose = false; render(); };
    const msub = document.getElementById('momSubmit');
    if (msub) msub.onclick = async () => {
      const txt = (document.getElementById('momText').value || '').trim();
      if (!txt) return toast('先写点内容再发布吧');
      const loc = (document.getElementById('momLoc').value || '').trim();
      const photo = (document.getElementById('momPhoto').value || '').trim();
      UI.momCompose = false;
      toast('🚀 动态已发布，正在等已结识的好友们来围观…');
      const r = await window.zmMomPost(txt, loc, photo);
      if (r && r.ok) toast(r.noFriends ? '📝 动态已发布（结识好友后她们就会来点赞留言啦）' : '🌸 好友们已点赞并留言！');
      else toast('动态已保存，但 AI 评论暂未返回：' + ((r && r.err) || ''));
      render();
    };
    const mapi = document.getElementById('momApiBtn');
    if (mapi) mapi.onclick = () => { UI.view = 'smsset'; render(); };
    $v.querySelectorAll('[data-mfilt]').forEach(b => b.onclick = () => { UI.momFilt = b.dataset.mfilt; render(); });
    $v.querySelectorAll('[data-mlike]').forEach(b => b.onclick = () => { window.zmMomLike(b.dataset.mlike); render(); });
    $v.querySelectorAll('[data-mdel]').forEach(b => b.onclick = () => { window.zmMomDel(b.dataset.mdel); toast('已删除该动态'); render(); });
    $v.querySelectorAll('[data-mcmt]').forEach(b => b.onclick = () => {
      const pid = b.dataset.mcmt;
      UI.momReplyId = UI.momReplyId === pid ? '' : pid;
      render();
      const inp = document.getElementById('momCmtInp'); if (inp) inp.focus();
    });
    $v.querySelectorAll('[data-mchat]').forEach(b => b.onclick = () => {
      const nm = b.dataset.mchat;
      UI.chatWith = nm; window.zmSmsRead(nm); UI.view = 'chat'; render();
    });
    $v.querySelectorAll('[data-mgirl]').forEach(el => el.onclick = () => {
      const nm = el.dataset.mgirl;
      if (st.角色[nm]) { UI.girl = nm; UI.gOpen = ''; UI.view = 'girl'; render(); }
    });
    const mcs = document.getElementById('momCmtSend');
    if (mcs) mcs.onclick = async () => {
      const inp = document.getElementById('momCmtInp');
      const txt = ((inp && inp.value) || '').trim();
      if (!txt) return toast('请先输入评论内容');
      const pid = mcs.dataset.mpid || UI.momReplyId;
      UI.momReplyId = '';
      toast('💬 评论已发送，等待对方回复…');
      const r = await window.zmMomComment(pid, txt);
      if (r && r.ok) toast('🌸 收到新回复！');
      else toast('评论已发送，但 AI 回复失败：' + ((r && r.err) || ''));
      render();
    };
    const mci = document.getElementById('momCmtInp');
    if (mci) mci.onkeydown = e => { if (e.key === 'Enter' && mcs) mcs.click(); };

    // 东京匿名论坛事件绑定
    const br = document.getElementById('bbsRefBtn');
    if (br) br.onclick = async () => {
      const reqBoard = UI.forumBoard === 'mine' ? 'all' : UI.forumBoard;
      if (UI.forumBoard === 'mine') UI.forumBoard = 'all';
      toast('📰 正在用 AI 刷新东京匿名版热帖…');
      const r = await window.zmForumRefresh(reqBoard);
      if (r && r.ok) toast(`📰 刷出 ${r.count} 条东京匿名热帖！`);
      else toast('⚠️ 刷帖失败：' + ((r && r.err) || '请检查 AI 接口设置'));
      render();
    };
    const bn = document.getElementById('bbsNewBtn');
    if (bn) bn.onclick = () => {
      if (!UI.forumCompose && ['campus', 'city', 'under'].includes(UI.forumBoard)) UI.forumPostBoard = UI.forumBoard;
      UI.forumCompose = !UI.forumCompose;
      render();
    };
    const bc = document.getElementById('bbsCancel');
    if (bc) bc.onclick = () => { UI.forumCompose = false; render(); };
    const bbsSel = document.getElementById('bbsBoardSel');
    if (bbsSel) bbsSel.onchange = e => { UI.forumPostBoard = e.target.value; };
    const bsub = document.getElementById('bbsSubmit');
    if (bsub) bsub.onclick = async () => {
      const bdVal = (document.getElementById('bbsBoardSel') || {}).value || UI.forumPostBoard || 'city';
      const ttl = (document.getElementById('bbsTitle').value || '').trim();
      const txt = (document.getElementById('bbsText').value || '').trim();
      if (!ttl && !txt) return toast('标题或正文先写点内容吧');
      const photo = (document.getElementById('bbsPhoto').value || '').trim();
      const handle = (document.getElementById('bbsHandle').value || '').trim();
      UI.forumHandle = handle;
      UI.forumPostBoard = bdVal;
      UI.forumCompose = false;
      toast('🚀 匿名帖已发出，等待东京吃瓜路人前来盖楼…');
      const r = await window.zmForumPost(bdVal, ttl, txt, photo, handle);
      if (r && r.id) UI.forumExp[r.id] = true;
      if (r && r.ok) toast('📰 路人网友已前来盖楼，并微弱同步为城市传闻！');
      else toast('帖子已保存，但 AI 盖楼暂未返回：' + ((r && r.err) || ''));
      render();
    };
    const bapi = document.getElementById('bbsApiBtn');
    if (bapi) bapi.onclick = () => { UI.view = 'smsset'; render(); };
    $v.querySelectorAll('[data-fboard]').forEach(b => b.onclick = () => { UI.forumBoard = b.dataset.fboard; render(); });
    $v.querySelectorAll('[data-fup]').forEach(b => b.onclick = () => { window.zmForumUpvote(b.dataset.fup); render(); });
    $v.querySelectorAll('[data-fdel]').forEach(b => b.onclick = () => { window.zmForumDel(b.dataset.fdel); toast('已删除该帖子'); render(); });
    $v.querySelectorAll('[data-fexp]').forEach(b => b.onclick = () => {
      const pid = b.dataset.fexp;
      UI.forumExp[pid] = !UI.forumExp[pid];
      render();
    });
    $v.querySelectorAll('[data-frep]').forEach(b => b.onclick = () => {
      const pid = b.dataset.frep;
      UI.forumReplyId = UI.forumReplyId === pid ? '' : pid;
      if (UI.forumReplyId) UI.forumExp[pid] = true;
      render();
      const inp = document.getElementById('bbsRepInp'); if (inp) inp.focus();
    });
    const brs = document.getElementById('bbsRepSend');
    if (brs) brs.onclick = async () => {
      const inp = document.getElementById('bbsRepInp');
      const txt = ((inp && inp.value) || '').trim();
      if (!txt) return toast('请先输入回帖内容');
      const pid = brs.dataset.fpid || UI.forumReplyId;
      UI.forumReplyId = '';
      UI.forumExp[pid] = true;
      toast('💬 回帖已发送，等待路人网友接楼…');
      const r = await window.zmForumReply(pid, txt, UI.forumHandle || '');
      if (r && r.ok) toast('📰 收到新路人跟帖！');
      else toast('回帖已保存，但 AI 接楼失败：' + ((r && r.err) || ''));
      render();
    };
    const bri = document.getElementById('bbsRepInp');
    if (bri) bri.onkeydown = e => { if (e.key === 'Enter' && brs) brs.click(); };
  }

  function renderMemoPanel(prefix, info, label) {
    const stat = info.every > 0
      ? `已归档 ${info.archived} 条 · 待归档 ${info.pending}/${info.every} 条${info.updatedAt ? ' · ' + esc(info.updatedAt) : ''}`
      : `手动模式 · 已归档 ${info.archived} 条 · 未归档 ${info.pending} 条`;
    return `<div class="memo-box">
      <div class="memo-h">
        <div><b>📌 ${esc(label)} · 聊天记忆摘要</b><small>${stat}</small></div>
        <button class="linkbtn" id="${prefix}MemoClose" type="button" style="margin:0;padding:0 4px;font-size:11.5px">收起</button>
      </div>
      <textarea id="${prefix}MemoTxt" rows="3" placeholder="这里会存放压缩后的长期记忆摘要（同时用于小手机续聊与注入正文）；你也可以随时手动修改、补充约定或删减水话…">${esc(info.text || '')}</textarea>
      <div class="memo-ops">
        <button class="btn main sm" id="${prefix}MemoSave" type="button">💾 保存</button>
        <button class="btn sub sm" id="${prefix}MemoRun" type="button" ${info.busy ? 'disabled' : ''}>${info.busy ? '⏳ 总结中…' : '✨ 立即总结'}</button>
        <button class="chip ${info.pin ? 'on' : ''}" id="${prefix}MemoPin" type="button" title="开启后无论正文中是否出场，都强制注入正文">${info.pin ? '📌 已锁定进正文' : '📌 强制同步正文'}</button>
        <button class="btn sub sm" id="${prefix}MemoClr" type="button" title="清空记忆摘要并重置归档进度">🗑️</button>
      </div>
    </div>`;
  }

  function bindMemoPanel(prefix, kind, key, closeFn) {
    const cl = document.getElementById(prefix + 'MemoClose');
    if (cl) cl.onclick = () => { closeFn(); render(); };
    const sv = document.getElementById(prefix + 'MemoSave');
    if (sv) sv.onclick = () => {
      const ta = document.getElementById(prefix + 'MemoTxt');
      window.zmMemoSave(kind, key, { text: ta ? ta.value : '' });
      toast('💾 聊天记忆摘要已保存并同步正文');
      render();
    };
    const rn = document.getElementById(prefix + 'MemoRun');
    if (rn) rn.onclick = async () => {
      toast('✨ 正在提炼聊天记忆摘要…');
      const r = await window.zmMemoSummarize(kind, key, { auto: false });
      if (r && r.ok) toast(`✅ 已归档 ${r.archivedNow} 条消息并更新摘要`);
      else toast('⚠️ ' + ((r && r.err) || '总结失败'));
      render();
    };
    const pn = document.getElementById(prefix + 'MemoPin');
    if (pn) pn.onclick = () => {
      const cur = window.zmMemoInfo(kind, key);
      window.zmMemoSave(kind, key, { pin: !cur.pin });
      toast(!cur.pin ? '📌 已锁定：本会话记忆将强制注入正文' : '已取消强制注入（恢复按相关性自动筛选）');
      render();
    };
    const clr = document.getElementById(prefix + 'MemoClr');
    if (clr) clr.onclick = () => {
      window.zmMemoSave(kind, key, { reset: true });
      toast('🗑️ 已清空记忆摘要并重置归档计数');
      render();
    };
  }

  function messageActions(index, reroll, busy) {
    return `<div class="msg-actions"><button type="button" data-msgedit="${index}">编辑</button>${reroll ? `<button type="button" data-msgreroll="${index}" ${busy ? 'disabled' : ''}>${busy ? '重 roll 中…' : '重 roll'}</button>` : ''}</div>`;
  }

  function openMessageEditor(kind, key, ref) {
    const dlg = document.createElement('dialog');
    dlg.className = 'msg-editor';
    dlg.setAttribute('aria-labelledby', 'msgEditTitle');
    const archived = ref.seq && ref.seq <= window.zmMemoInfo(kind, key).uptoSeq;
    dlg.innerHTML = `<form><label id="msgEditTitle" for="msgEditText">编辑消息</label>
      <textarea id="msgEditText" rows="4" required></textarea>
      ${archived ? '<small>这条消息已归档。如需修改已有摘要，可打开「记忆」编辑。</small>' : ''}
      <div class="msg-error" role="alert"></div>
      <div class="msg-editor-ops"><button class="btn sub sm" type="button">取消</button><button class="btn main sm" type="submit">保存</button></div></form>`;
    document.body.appendChild(dlg);
    const input = dlg.querySelector('textarea');
    input.value = ref.text;
    dlg.querySelector('button[type=button]').onclick = () => dlg.close();
    dlg.querySelector('form').onsubmit = e => {
      e.preventDefault();
      const r = window.zmEditChatMessage(kind, key, ref, input.value);
      if (!r.ok) { dlg.querySelector('[role=alert]').textContent = r.err; return; }
      dlg.close();
      toast('消息已保存');
      render();
    };
    dlg.onclose = () => dlg.remove();
    dlg.showModal();
    input.focus();
  }

  function bindMessageActions(kind, key, list) {
    const chatId = window.zmPhoneChatId();
    function reference(index) {
      const { seq, from, t, text } = list[index];
      return { index, seq, from, t, text, chatId };
    }
    $v.querySelectorAll('[data-msgedit]').forEach(b => {
      b.onclick = () => openMessageEditor(kind, key, reference(+b.dataset.msgedit));
    });
    $v.querySelectorAll('[data-msgreroll]').forEach(b => {
      b.onclick = async () => {
        const r = await window.zmSmsReroll(key, reference(+b.dataset.msgreroll));
        if (UI.view === 'chat' && UI.chatWith === key && window.zmPhoneChatId() === chatId) {
          toast(r.ok ? '回复已更新' : r.err);
        }
      };
    });
  }

  function threadScrollTop(id, key) {
    const box = document.getElementById(id);
    if (box?.dataset?.thread === key && box.scrollHeight - box.clientHeight - box.scrollTop > 24) return box.scrollTop;
    return null;
  }

  function chatThreadView(st) {
    const n = UI.chatWith, c = st.角色[n] || {}, sms = window.zmSmsData(), list = sms.threads[n] || [], pend = sms.pending === n;
    const fInfo = typeof window.zmSmsFavInfo === 'function' ? window.zmSmsFavInfo(n) : { cap: 3, used: 0, remain: 3 };
    const mInfo = typeof window.zmMemoInfo === 'function' ? window.zmMemoInfo('dm', n) : { text: '', archived: 0, pending: list.length, every: 20, pin: false, busy: false, updatedAt: '' };
    const renderFx = fx => {
      if (!fx) return '';
      const chips = [];
      if (fx.fav > 0) chips.push(`<span>♥ 好感+${fx.fav}</span>`);
      else if (fx.fav < 0) chips.push(`<span class="neg">💔 好感${fx.fav}</span>`);
      if (fx.jea > 0) chips.push(`<span class="neg">💢 醋意+${fx.jea}</span>`);
      else if (fx.jea < 0) chips.push(`<span>💞 醋意${fx.jea}</span>`);
      if (fx.gated) chips.push(`<span class="warn">🔒 触发${fx.gated}破防卡点·请回正文突破</span>`);
      else if (fx.capped) chips.push(`<span class="warn">🔒 今日私聊好感已达上限</span>`);
      return chips.length ? `<div class="sms-fx">${chips.join('')}</div>` : '';
    };
    const renderInv = (m) => {
      const inv = m && m.invite;
      if (!inv) return '';
      let foot = '';
      if (inv.status === 'pending') {
        foot = `<div class="ops"><button class="btn main sm" data-invacc="${m.seq}">✅ 答应入日程</button><button class="btn sub sm" data-invdec="${m.seq}">🙅 改天再约</button></div>`;
      } else if (inv.status === 'accepted') {
        foot = `<div class="inv-st">✅ 已写入密约日程表并同步正文</div><div class="ops"><button class="btn main sm" data-invgo="${m.seq}">🚀 立刻赴约进正文</button></div>`;
      } else {
        foot = `<div class="inv-st dim">🙅 已委婉改期</div>`;
      }
      return `<div class="inv-wrap"><div class="inv"><div class="inv-h">📅 ${esc(n)} 的见面邀约</div><div class="inv-m">🕒 ${esc(inv.day)} ${esc(inv.slot)} ｜ 📍 ${esc(inv.place)}<br>✨ ${esc(inv.what)}</div>${foot}</div></div>`;
    };
    const latest = window.zmSmsLatestReplyIndex(list);
    const busy = window.zmSmsRerollBusy(n);
    const msgs = list.map((m, i) => {
      const actions = messageActions(i, i === latest, busy);
      if (m.from === 'me') return `<div class="smrow me"><div class="msg-col"><div class="bb me tail">${esc(m.text)}<small>${esc(m.t || '')}</small></div>${actions}</div></div>`;
      return `<div class="smrow her">${avHtml(n)}<div class="msg-col"><div class="bb her tail">${esc(m.text)}<small>${esc(m.t || '')}</small></div>${renderFx(m.fx)}${actions}</div></div>${renderInv(m)}`;
    }).join('') || `<div class="empty">已接通 ${esc(n)} 的龙脉加密频段</div>`;

    const capTag = fInfo.cap === 0 ? '' : (fInfo.cap < 0 ? ' · 私聊好感不限' : ` · 今日私聊♥${fInfo.used}/${fInfo.cap}`);
    const memoPanel = UI.chatMemoOpen ? renderMemoPanel('c', mInfo, n) : '';
    const memoBtnCls = (UI.chatMemoOpen || mInfo.pin || mInfo.text) ? 'btn main sm' : 'btn sub sm';
    const memoBtnTxt = mInfo.busy ? '⏳ 整理中' : (mInfo.pin ? '📌 记忆' : (mInfo.text ? '📝 记忆' : '📌 记忆'));
    const scrollTop = threadScrollTop('msgBox', n);
    const body = `${memoPanel}<div class="msgs" id="msgBox" data-thread="${esc(n)}">${msgs}${pend ? `<div class="typing">${esc(n)} 正在输入……</div>` : ''}</div>
      <div style="padding:6px 10px;display:flex;gap:5px;flex-wrap:wrap;border-top:1px dashed rgba(255,150,180,.25)">
        <button class="btn sub sm" id="cRed">🧧 红包</button>
        <button class="btn sub sm" id="cAskDate">📅 约她见面</button>
        <button class="btn sub sm" id="cBook">💘 点单</button>
        <button class="btn sub sm" id="cHer">✨ 让她发一条</button>
        <button class="btn sub sm" id="cProf">档案</button>
      </div>
      <div class="sendrow"><input id="cInp" value="${esc(UI.chatDraft[n] || '')}" placeholder="输入加密私信…"><button class="btn main sm" id="cSend" ${pend ? 'disabled' : ''}>发送</button></div>`;
    page(esc(n), `${esc(c.关系)} · ${esc(c.阶位)} · ♥${c.好感}${capTag}`, body, { smsBody: true, back: () => { UI.chatMemoOpen = false; goBack(); }, right: `<button class="${memoBtnCls}" id="cMemoBtn" type="button" title="查看/编辑聊天记忆摘要与正文同步">${memoBtnTxt}</button>` });
    const mb = document.getElementById('msgBox'); if (mb) mb.scrollTop = scrollTop ?? mb.scrollHeight;
    bindMessageActions('dm', n, list);
    const cmBtn = document.getElementById('cMemoBtn');
    if (cmBtn) cmBtn.onclick = () => { UI.chatMemoOpen = !UI.chatMemoOpen; render(); };
    if (UI.chatMemoOpen) bindMemoPanel('c', 'dm', n, () => { UI.chatMemoOpen = false; });
    document.getElementById('cSend').onclick = async () => {
      const i = document.getElementById('cInp'), v = (i.value || '').trim();
      if (!v) return;
      i.value = '';
      delete UI.chatDraft[n];
      const r = await window.zmSmsReply(n, v);
      if (r && !r.ok) toast('⚠️ ' + (r.err || '发送失败'));
      else if (r && r.invite) toast(`📅 ${n} 向你发出了见面邀约！`);
    };
    document.getElementById('cInp').onkeydown = e => { if (e.key === 'Enter') document.getElementById('cSend').click(); };
    document.getElementById('cInp').oninput = e => { UI.chatDraft[n] = e.target.value; };
    document.getElementById('cAskDate').onclick = () => {
      const i = document.getElementById('cInp');
      if (!i) return;
      i.value = `${n}，今天晚点或明天有空吗？想约你出来一起逛逛。`;
      UI.chatDraft[n] = i.value;
      i.focus();
    };
    document.getElementById('cHer').onclick = async () => { const r = await window.zmSmsAuto(n); if (!r.ok) toast(r.err || '生成失败'); };
    document.getElementById('cProf').onclick = () => { UI.girl = n; UI.view = 'girl'; render(); };
    document.getElementById('cRed').onclick = () => {
      if (st.钱包 !== '∞' && (+st.钱包 || 0) < 500) return toast('余额不足¥500');
      window.zmLedger([`钱包：-500（龙脉红包发给${n}）`, `${n}：好感+2`]);
      window.zmSmsReply(n, '🧧（给你转了 ¥500 龙脉红包）拿去买点喜欢的。');
    };
    document.getElementById('cBook').onclick = () => {
      if (!lvOk(st, c.需求等级 || 1)) return toast(`🔒 需 Lv${c.需求等级} 才能预约 ${n}`);
      resetBookDraft(); UI.sel = [n]; UI.view = 'book'; render();
    };
    $v.querySelectorAll('[data-invacc]').forEach(b => b.onclick = () => {
      const r = window.zmSmsAcceptInvite(n, +b.dataset.invacc);
      if (r && r.ok) toast(`📅 已答应 ${n} 的邀约并写入日程表与正文！`);
      else toast('⚠️ ' + ((r && r.err) || '处理失败'));
      render();
    });
    $v.querySelectorAll('[data-invdec]').forEach(b => b.onclick = () => {
      const r = window.zmSmsDeclineInvite(n, +b.dataset.invdec);
      if (r && r.ok) toast(`🙅 已委婉改期`);
      render();
    });
    $v.querySelectorAll('[data-invgo]').forEach(b => b.onclick = () => {
      window.zmSmsGoInvite(n, +b.dataset.invgo);
    });
  }

  function grpThreadView(st) {
    const g = E.GROUPS_DEF.find(x => x.id === UI.grpWith);
    if (!g) { UI.view = 'sms'; return render(); }
    const activeMems = g.members.filter(n => !!st.角色[n]);
    const knownMems = g.members.filter(n => st.角色[n] && st.角色[n].已认识);
    if (!knownMems.length) {
      UI.view = 'sms'; UI.smsTab = 'grp';
      toast(`🔒 需先结识「${g.name}」至少 1 位成员后才能进入群聊`);
      return render();
    }
    const list = (window.zmGrpData().msgs[g.id] || []);
    const mInfo = typeof window.zmMemoInfo === 'function' ? window.zmMemoInfo('grp', g.id) : { text: '', archived: 0, pending: list.length, every: 20, pin: false, busy: false, updatedAt: '' };
    const fmtAt = s => esc(s).replace(/([@＠][^\s@＠，,。！？!?:：；;、()（）]{1,14})/g, '<span class="at-tag">$1</span>');
    const msgs = list.map((m, i) => m.from === 'me'
      ? `<div class="smrow me"><div class="msg-col"><div class="bb me tail">${fmtAt(m.text)}<small>${esc(m.t || '')}</small></div>${messageActions(i)}</div></div>`
      : `<div class="gm"><span class="g-av-hit" data-gdm="${esc(m.from)}" title="点击私聊 ${esc(m.from)}">${avHtml(m.from)}</span><div><div class="gn"><span class="gn-nm" data-gdm="${esc(m.from)}" title="点击私聊">${esc(m.from)}</span><button class="gn-at" type="button" data-gat="${esc(m.from)}" title="在群里 @ 她">@</button></div><div class="bb her">${fmtAt(m.text)}<small>${esc(m.t || '')}</small></div>${messageActions(i)}</div></div>`
    ).join('') || `<div class="empty">点击右上角「✨ 刷群聊」看看 ${esc(g.name)} 里已结识的她们正在聊什么！<br><small>当前群内熟人：${esc(knownMems.join('、'))}</small></div>`;
    const sortedMems = knownMems.slice().sort((a, b) => ((st.角色[b] && st.角色[b].好感) || 0) - ((st.角色[a] && st.角色[a].好感) || 0));
    const atTray = UI.grpAtOpen ? `<div class="at-tray">
      <div class="at-tray-h"><span>选择要 @ 的群内熟人（被 @ 者本轮必回话）</span><button class="linkbtn" id="gAtClose" type="button" style="margin:0;padding:0 4px;font-size:11px">收起</button></div>
      <div class="chips">${sortedMems.map(nm => {
        const c = st.角色[nm] || {};
        return `<button class="chip" type="button" data-gat="${esc(nm)}">@${esc(nm)} ♥${c.好感 || 0}</button>`;
      }).join('')}</div>
    </div>` : '';
    const memoPanel = UI.grpMemoOpen ? renderMemoPanel('g', mInfo, g.name) : '';
    const gMemoCls = (UI.grpMemoOpen || mInfo.pin || mInfo.text) ? 'btn main sm' : 'btn sub sm';
    const scrollTop = threadScrollTop('gBox', g.id);
    const body = `${memoPanel}<div class="msgs" id="gBox" data-thread="${esc(g.id)}">${msgs}</div>
      ${atTray}
      <div class="sendrow">
        <button class="btn sub sm ${UI.grpAtOpen ? 'on' : ''}" id="gAtBtn" type="button" title="@ 群内熟人">@</button>
        <input id="gInp" value="${esc(UI.grpDraft || '')}" placeholder="在地方频道发言（点 @ 可点名熟人）…">
        <button class="btn main sm" id="gSend">发送</button>
      </div>`;
    page(esc(g.name), `群内已识 ${knownMems.length} 人（本区启用 ${activeMems.length} 人） · 点头像私聊`, body, { smsBody: true, back: () => { UI.grpAtOpen = false; UI.grpMemoOpen = false; UI.grpDraft = ''; goBack(); }, right: `<div class="bar-acts"><button class="${gMemoCls}" id="gMemoBtn" type="button" title="群聊记忆摘要与正文同步">${mInfo.busy ? '⏳' : (mInfo.pin ? '📌' : '📝')}</button><button class="btn main sm" id="gGen">✨ 刷群聊</button></div>` });
    const gb = document.getElementById('gBox'); if (gb) gb.scrollTop = scrollTop ?? gb.scrollHeight;
    bindMessageActions('grp', g.id, list);
    const gmBtn = document.getElementById('gMemoBtn');
    if (gmBtn) gmBtn.onclick = () => { UI.grpMemoOpen = !UI.grpMemoOpen; render(); };
    if (UI.grpMemoOpen) bindMemoPanel('g', 'grp', g.id, () => { UI.grpMemoOpen = false; });
    const gInp = document.getElementById('gInp');
    const insertAt = nm => {
      const cur = (gInp && gInp.value) || UI.grpDraft || '';
      const cleaned = cur.replace(/[@＠]$/, '');
      const sep = cleaned && !/\s$/.test(cleaned) ? ' ' : '';
      const next = `${cleaned}${sep}@${nm} `;
      UI.grpDraft = next;
      UI.grpAtOpen = false;
      render();
      const inp2 = document.getElementById('gInp');
      if (inp2) { inp2.focus(); inp2.setSelectionRange(inp2.value.length, inp2.value.length); }
    };
    if (gInp) {
      gInp.oninput = e => {
        UI.grpDraft = e.target.value;
        if (/[@＠]$/.test(e.target.value) && !UI.grpAtOpen) {
          UI.grpAtOpen = true;
          render();
          const inp2 = document.getElementById('gInp');
          if (inp2) { inp2.focus(); inp2.setSelectionRange(inp2.value.length, inp2.value.length); }
        }
      };
      gInp.onkeydown = e => { if (e.key === 'Enter') document.getElementById('gSend').click(); };
    }
    const atBtn = document.getElementById('gAtBtn');
    if (atBtn) atBtn.onclick = () => { UI.grpDraft = (gInp && gInp.value) || ''; UI.grpAtOpen = !UI.grpAtOpen; render(); };
    const atClose = document.getElementById('gAtClose');
    if (atClose) atClose.onclick = () => { UI.grpDraft = (gInp && gInp.value) || ''; UI.grpAtOpen = false; render(); };
    $v.querySelectorAll('[data-gat]').forEach(b => b.onclick = () => insertAt(b.dataset.gat));
    $v.querySelectorAll('[data-gdm]').forEach(el => el.onclick = () => {
      const nm = el.dataset.gdm;
      if (!nm) return;
      if (!(st.角色[nm] && st.角色[nm].已认识)) return toast(`🔒 尚未结识 ${nm}，请先在剧情中相遇`);
      UI.grpAtOpen = false;
      UI.grpDraft = '';
      UI.chatWith = nm;
      window.zmSmsRead(nm);
      UI.view = 'chat';
      render();
    });
    document.getElementById('gGen').onclick = async () => { toast('📡 群成员打字中…'); const r = await window.zmGrpGen(g.id); if (!r.ok) toast(r.err || '刷新失败'); };
    document.getElementById('gSend').onclick = async () => {
      const i = document.getElementById('gInp'), v = (i.value || '').trim();
      if (!v) return;
      i.value = ''; UI.grpDraft = ''; UI.grpAtOpen = false;
      toast('📡 群成员接话中…');
      const r = await window.zmGrpGen(g.id, v);
      if (r && !r.ok) toast('⚠️ ' + (r.err || '发送失败'));
    };
  }

  /* ==================== 5. 👥 她们（立绘羁绊卡片墙 & 养成档案） ==================== */
  function charAreaInfo(n, c) {
    for (const a of (E.MAP_DEF || [])) {
      if ((a.subs || []).some(s => (s.chars || []).includes(n))) return a;
    }
    const loc = String((c && c.位置) || '');
    for (const a of (E.MAP_DEF || [])) {
      if (loc && (loc.includes(a.name.slice(0, 2)) || (a.id === 'port' && loc.includes('港区')))) return a;
    }
    return (E.MAP_DEF || [])[0] || { id: 'academy', name: '东京', icon: '📍' };
  }

  function herView(st) {
    const names = Object.keys(st.角色);
    const knownCnt = names.filter(n => st.角色[n].已认识).length;
    const gateCnt = names.filter(n => st.角色[n].已认识 && E.pendingGate(st, n)).length;
    const attCnt = names.filter(n => st.角色[n].学伴).length;
    const jCnt = names.filter(n => (st.角色[n].醋意 || 0) > 0).length;
    const maxJ = names.reduce((a, n) => Math.max(a, +(st.角色[n].醋意 || 0)), 0);
    const isExplore = UI.herFilt === 'explore' || UI.herFilt === 'all';
    const q = UI.herQ || '';

    const list = names.filter(n => {
      const c = st.角色[n], d = E.CHAR_MAP[n] || {};
      if (q && !n.includes(q) && !(d.series || '').includes(q) && !(c.位置 || '').includes(q) && !(c.阶位 || '').includes(q)) return false;
      if (UI.herFilt === 'known') return !!c.已认识;
      if (UI.herFilt === 'gate') return !!c.已认识 && !!E.pendingGate(st, n);
      if (UI.herFilt === 'att') return !!c.学伴;
      if (UI.herFilt === 'j') return (c.醋意 || 0) > 0;
      if (isExplore && UI.herArea && UI.herArea !== 'all') {
        return charAreaInfo(n, c).id === UI.herArea;
      }
      return true;
    }).sort((a, b) => {
      const ca = st.角色[a], cb = st.角色[b];
      if (isExplore && !!cb.已认识 !== !!ca.已认识) return cb.已认识 ? 1 : -1;
      const ga = ca.已认识 && E.pendingGate(st, a) ? 1 : 0;
      const gb = cb.已认识 && E.pendingGate(st, b) ? 1 : 0;
      if (gb !== ga) return gb - ga;
      if ((cb.好感 || 0) !== (ca.好感 || 0)) return (cb.好感 || 0) - (ca.好感 || 0);
      return (cb.醋意 || 0) - (ca.醋意 || 0);
    });

    const activeCnt = activeRosterCount(st);
    const dash = `<div class="bond-dash">
      <button class="bd-kpi ${UI.herFilt === 'known' ? 'on' : ''}" data-hf="known"><b>${knownCnt}<small style="font-size:10px;font-weight:600">/${activeCnt}</small></b><span>💞 已结识</span></button>
      <button class="bd-kpi ${UI.herFilt === 'gate' ? 'on' : ''} ${gateCnt ? 'hot' : ''}" data-hf="gate"><b>${gateCnt}</b><span>💌 待突破</span></button>
      <button class="bd-kpi ${UI.herFilt === 'att' ? 'on' : ''}" data-hf="att"><b>${attCnt}/5</b><span>📚 专属学伴</span></button>
      <button class="bd-kpi ${UI.herFilt === 'j' ? 'on' : ''} ${maxJ >= 3 ? 'hot' : ''}" data-hf="j"><b>${jCnt}</b><span>⚡ 吃醋中</span></button>
    </div>`;

    const areaChips = isExplore ? `<div class="her-areas">
      <button class="chip ${UI.herArea === 'all' ? 'on' : ''}" data-ha="all">🗺️ 全部城区</button>
      ${(E.MAP_DEF || []).map(a => `<button class="chip ${UI.herArea === a.id ? 'on' : ''}" data-ha="${esc(a.id)}">${a.icon} ${esc(a.name.replace(/联合|东京总部|与鸣神大社|与联合研究所|东京湾重樱/, ''))}</button>`).join('')}
    </div>` : '';

    const cards = list.map(n => {
      const c = st.角色[n], d = E.CHAR_MAP[n] || {};
      const known = !!c.已认识;
      const pg = known ? E.pendingGate(st, n) : null;
      const area = charAreaInfo(n, c);
      const shortLoc = String(c.位置 || area.name).split('·')[0];
      const pic = characterImgTag(n, true) || `<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800;color:#fff;background:${d.color || '#ff8fb1'}">${esc(n[0] || '?')}</div>`;
      const cf = charFormObj(n);
      if (!known) {
        return `<div class="hcard locked" data-girl="${esc(n)}">
          <div class="hcard-pic">${pic}<div class="hcard-scrim"></div>
            <div class="hcard-top"><span class="hcard-pill lock">🔒 未结识</span><span class="hcard-pill">${esc(cf ? (cf.short || '双形态') : (c.阶位 || ''))}</span></div>
            <div class="hcard-ov"><div class="hcard-nm">${esc(n)}</div><div class="hcard-sub">${esc(d.series || '综漫')} · ${esc(cf ? (cf.name || c.关系) : (c.关系 || ''))}</div></div>
          </div>
          <div class="hcard-ft"><div class="hcard-clue"><span>${area.icon} ${esc(shortLoc)}</span><b>偶遇线索 ›</b></div></div>
        </div>`;
      }
      const flags = [];
      if (cf) flags.push(`<span>✦${esc(cf.short || '双形态')}</span>`);
      if (c.学伴) flags.push('<span>📚学伴</span>');
      if (c.签证 && c.阶位 !== '纯血天朝') flags.push('<span>🛸签证</span>');
      if (c.醋意) flags.push(`<span class="jea">⚡${'★'.repeat(c.醋意)}</span>`);
      return `<div class="hcard ${pg ? 'hot-gate' : ''}" data-girl="${esc(n)}">
        <div class="hcard-pic">${pic}<div class="hcard-scrim"></div>
          <div class="hcard-top">
            <span class="hcard-pill">防线${esc(c.阶段)}</span>
            <span class="hcard-pill ${pg ? 'gate' : 'fav'}">${pg ? `💌破${pg.at}` : `♥ ${c.好感}`}</span>
          </div>
          <div class="hcard-ov">
            ${flags.length ? `<div class="hcard-flags">${flags.join('')}</div>` : ''}
            <div class="hcard-nm">${esc(n)}</div>
            <div class="hcard-sub">${esc(c.阶位)} · ${esc(d.series || '')}</div>
          </div>
        </div>
        <div class="hcard-ft">
          <div class="hcard-fmeta"><span>${area.icon} ${esc(shortLoc)}</span><span>${esc(E.STAGE_LABEL[c.阶段] || '')}</span></div>
          <div class="gauge"><i style="width:${Math.min(100, c.好感)}%"></i></div>
        </div>
      </div>`;
    }).join('');

    const emptyTxt = UI.herFilt === 'known'
      ? '暂无符合条件的已结识角色，可切换到「🗺️ 全' + activeCnt + '人寻访」查看各城区偶遇线索。'
      : (UI.herFilt === 'gate' ? '当前没有待突破里程碑的角色（好感满 25/50/75/100 时会出现在这里）。' : '暂无符合条件的角色');

    const body = `${dash}
      <div class="dgl ${maxJ >= 4 ? 'danger-hot' : ''}"><span>⚡ 醋意修罗场</span><div class="gauge d"><i style="width:${maxJ * 20}%"></i></div><b>${maxJ >= 4 ? '暗流汹涌' : maxJ >= 2 ? '略有吃醋' : '风平浪静'}</b></div>
      <div class="searchbar"><input id="herQ" value="${esc(UI.herQ)}" placeholder="${isExplore ? `🔍 搜索已启用 ${activeCnt} 位角色/出处/地点…` : '🔍 搜索已结识角色…'}"></div>
      <div class="fbar">${[
        ['known', `💞 已结识(${knownCnt})`],
        ['gate', `💌 待突破(${gateCnt})`],
        ['att', `📚 学伴(${attCnt})`],
        ['j', `⚡ 吃醋(${jCnt})`],
        ['explore', `🗺️ 全${activeCnt}人寻访`]
      ].map(([k, l]) => `<button class="fchip ${(UI.herFilt === k || (k === 'explore' && UI.herFilt === 'all')) ? 'on' : ''}" data-hf="${k}">${l}</button>`).join('')}</div>
      ${areaChips}
      ${cards ? `<div class="her-grid">${cards}</div>` : `<div class="empty">${emptyTxt}</div>`}`;
    page('👥 她们', `立绘羁绊墙 · 已启用 ${activeCnt}/${rosterCount} 人`, body, { right: '<button class="icon-btn" id="goRosterMgr" title="角色池与世界书开关">🎭</button>' });
    const grm = document.getElementById('goRosterMgr');
    if (grm) grm.onclick = () => { UI.rosterDraft = null; UI.view = 'roster'; render(); };

    const hq = document.getElementById('herQ'); if (hq) hq.oninput = e => { UI.herQ = e.target.value.trim(); UI._wantScroll = $v.scrollTop || 0; render(); const i = document.getElementById('herQ'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } };
    $v.querySelectorAll('[data-hf]').forEach(b => b.onclick = () => { UI.herFilt = b.dataset.hf; render(); });
    $v.querySelectorAll('[data-ha]').forEach(b => b.onclick = () => { UI.herArea = b.dataset.ha; render(); });
    $v.querySelectorAll('[data-girl]').forEach(el => el.onclick = () => { UI.girl = el.dataset.girl; UI.gOpen = ''; UI.view = 'girl'; render(); });
  }

  function girlView(st) {
    const n = UI.girl, c = st.角色[n] || {}, d = E.CHAR_MAP[n] || { series: '综漫', role: '', voice: '' };
    const known = !!c.已认识;
    const area = charAreaInfo(n, c);
    const girlBack = goBack;
    const bindGirlMap = () => bindClick('gaMap', () => {
      const p = hasMap() ? mapCharPos(n, c) : null;
      UI.zmpSel = p ? p.area : ''; UI.zmpFocus = n; UI.zmpView = p ? ZmMap.areaView(p.area) : null; UI.view = 'map'; render();
    });
    const cf = charFormObj(n);
    const fSw = formSwitchHtml(n, cf ? cf.id : '', 'girl');
    const bindGirlForms = () => {
      $v.querySelectorAll('[data-cform]').forEach(b => b.onclick = () => {
        const [nm, fid] = String(b.dataset.cform || '').split('|');
        if (nm && fid) setCharForm(nm, fid);
      });
    };
    const portThumb = `<div class="gh-port">${characterImgTag(n, true, cf ? cf.id : '') || `<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;color:#fff;background:${d.color || '#ff8fb1'}">${esc(n[0] || '?')}</div>`}</div>`;

    if (!known) {
      const body = `<div class="gh locked">${portThumb}
          <div class="tx"><div class="nm">${esc(n)} <span class="tag">${esc(d.series)}</span></div>
            <div class="meta"><span class="tag">🔒 尚未结识</span><span>${esc(c.阶位)}</span><span>${esc(cf ? (cf.role || c.关系) : c.关系)}</span></div>
            <div class="note" style="margin:6px 0 0">${area.icon} 常驻：<b>${esc(c.位置 || area.name)}</b></div>
          </div>
        </div>
        ${fSw}
        <div class="gact">
          <button class="btn main" id="gaMeet">🗺️ 前往「${esc(area.name)}」偶遇她</button>
        </div>
        <div class="gsec"><h4>🔒 结识后解锁完整羁绊</h4>
          <div class="note" style="margin:0">尚未与 <b>${esc(n)}</b> 正式结识，暂时无法隔空私聊、送礼、解锁好感里程碑或委任专属学伴。点击上方前往该城区偶遇，在正文相遇后即自动点亮立绘档案并开放全部互动！</div>
        </div>
        <div class="gsec"><h4>📖 人物传闻与线索</h4>
          <div class="ln"><b>常驻地点：</b>${esc(c.位置 || area.name)} <button class="linkbtn" id="gaMap">🗺️ 在地图上看</button></div>
          <div class="ln"><b>身份阶位：</b>${esc(cf ? (cf.role || c.关系) : c.关系)} · ${esc(c.阶位)}</div>
          <div class="ln"><b>外界印象：</b>${esc(cf && cf.voice ? cf.voice : d.voice)}</div>
        </div>`;
      page(esc(n), `🔒 未结识 · ${esc(c.位置 || area.name)}`, body, { back: girlBack });
      bindGirlMap();
      bindGirlForms();
      document.getElementById('gaMeet').onclick = () => {
        askSheet(meetPrompt(n), `🗺️ 前往偶遇 ${n}`);
      };
      return;
    }

    const okLv = lvOk(st, c.需求等级 || 1);
    const calm = st.优惠券.filter(cp => cpInfo(cp).act === 'calm');
    const calmButton = c.醋意 > 0 ? `<div class="ops" style="margin:0 0 10px">
      <button class="btn sub sm" style="width:100%" id="gaCalm" ${calm.length ? '' : 'disabled'}>🛡 ${calm.length
        ? `使用${esc(calm[0])}（余${calm.length}张） · 醋意 ${c.醋意} → ${Math.max(0, c.醋意 - 2)}`
        : '未持有平息醋意券'}</button></div>` : '';
    const pg = E.pendingGate(st, n);
    const brkCnt = c.突破 || 0;
    const dayUsed = (st.每日好感 && st.每日好感[n]) || 0;
    const ovFav = Math.max(0, c.溢出好感 || 0);
    const capTxt = st.好感上限 > 0 ? `今日正文好感 +${dayUsed}/${st.好感上限}（私聊/送礼/保底免限）` : '今日好感：无限制模式';
    const gateCard = pg ? `<div class="gsec" style="border:1.5px solid rgba(255,95,143,.55);background:linear-gradient(135deg,rgba(255,95,143,.10),rgba(176,143,233,.08))">
      <h4>💌 里程碑突破就绪：${pg.at} · ${esc(pg.title)}</h4>
      <div class="note" style="margin:0 0 8px">${esc(pg.desc)}${pg.at < 100 ? ` · 当前好感已锁定在 ${pg.at}，完成突破剧情后晋升防线 ${pg.to}、解锁上限至 ${E.GATES[brkCnt + 1]}，并获得 +${E.BREAKTHROUGH_XP || 30}XP 与 +${E.BREAKTHROUGH_FAV || 3} 心动好感${ovFav > 0 ? `（含暂存溢出 +${ovFav} 一并释放）` : ''}` : ` · 触发满好感终极专属誓约剧情（+${E.BREAKTHROUGH_XP || 30}XP，完成后解锁终身免料金直约）`}！</div>
      <div class="ops" style="display:flex;gap:6px">
        <button class="btn main sm" style="flex:1" id="gaGateGo">💌 触发 ${pg.at} 专属突破剧情</button>
        <button class="btn sub sm" id="gaGateDone" title="剧情已演完但AI漏写标记时点此手动确认">✅ 确认突破</button>
      </div>
    </div>` : '';
    const mileBar = `<div class="gsec"><h4>💗 好感里程碑（25 / 50 / 75 / 100）<small class="mu" style="margin-left:6px;font-weight:400">${capTxt}</small></h4>
      <div class="dxr"><span class="dxn">已突破 ${brkCnt}/4</span>
        ${E.GATE_INFO.map((g, idx) => `<span class="dx ${idx < brkCnt ? 'on' : (pg && pg.idx === idx ? 'H on' : '')}" title="${esc(g.title)}">${g.at}${idx < brkCnt ? '✓' : (pg && pg.idx === idx ? '!' : '')}</span>`).join('')}
      </div>
      <div class="note" style="margin-top:4px">${brkCnt >= 4 ? '✨ 已完成全部 4 阶段里程碑，彼此彻底交心！（💍 满好感约会免时薪·服装·侍奉费）' : `下一节点：<b>${E.GATE_INFO[brkCnt].at} · ${esc(E.GATE_INFO[brkCnt].title)}</b>（${esc(E.GATE_INFO[brkCnt].desc)}）`}</div>
    </div>`;

    let giftBox = '';
    if (UI.gOpen === 'gift') {
      const TIERS = [{ n: '日常小心意', p: 150 }, { n: '用心挑的礼物', p: 800 }, { n: '奢华重礼', p: 3500 }];
      const birthday = window.zmBirthdayGiftInfo(n);
      const privilege = birthday.isBirthday ? '<p class="cal-gift-note">🎂 ' + (birthday.claimed
        ? '今日生日好感加成已领取'
        : '今日寿星特权：送礼可额外突破当日好感上限 +3（今日限1次）') + '</p>' : '';
      giftBox = `<div class="gsec gp">${privilege}<div class="chips">
        <button class="chip ${UI.gSrc === 'bag' ? 'on' : ''}" data-gsrc="bag">从背包选（${st.背包.length}）</button>
        <button class="chip ${UI.gSrc === 'custom' ? 'on' : ''}" data-gsrc="custom">自己写一件</button></div>
        ${UI.gSrc === 'bag'
          ? (st.背包.length ? `<div class="chips">${E.itemStacks(st.背包).map(({ index, label }) => `<button class="chip ${UI.gBag === index ? 'on' : ''}" data-gbag="${index}">${esc(label)}</button>`).join('')}</div>` : '<div class="note">背包暂无礼物，可去「行囊 → 🛍交易 → 🎁心动盲盒」抽取或切到“自己写一件”。</div>')
          : `<div class="chips">${TIERS.map((t, i) => `<button class="chip ${UI.gTier === i ? 'on' : ''}" data-gtier="${i}">${t.n} ¥${t.p}</button>`).join('')}</div>
             <textarea id="gTxt" rows="2" placeholder="描述你送给她的礼物…">${esc(UI.gText)}</textarea>`}
        <input id="gSay" value="${esc(UI.gSay)}" placeholder="想对她说的话（可选）" style="margin-top:6px">
        <div class="actions"><button class="btn sub" id="gFill">✍️ 放进输入框</button><button class="btn main" id="gSend">💝 送给${esc(n)}</button></div></div>`;
    }

    const isCel = c.阶位 === '纯血天朝';
    const isVow = isVowFree(st, c);
    const cTier = charStageTier(st, c);
    const ATT_MAX = 5;
    const attCntAll = Object.keys(st.角色).filter(k => st.角色[k].学伴).length;
    const canAttGrant = !isCel && !c.学伴 && !!c.已认识 && (c.好感 || 0) >= 25 && cTier >= 2 && attCntAll < ATT_MAX;
    const attLockMsg = !c.已认识 ? '🔒 学伴需先结识并破25'
      : ((c.好感 || 0) < 25 || cTier < 2) ? '🔒 学伴需破25(防线②)'
      : attCntAll >= ATT_MAX ? `🔒 学伴已满(${attCntAll}/${ATT_MAX})`
      : '';
    const canVisaGrant = !isCel && !c.签证 && !!c.已认识 && lvOk(st, 4) && (c.好感 || 0) >= 75 && cTier >= 4;
    const visaLockMsg = !c.已认识 ? '🔒 签证需先结识并破75'
      : !lvOk(st, 4) ? '🔒 签证需Lv4且破75(防线④)'
      : ((c.好感 || 0) < 75 || cTier < 4) ? '🔒 签证需破75(防线④)'
      : '';

    const privSection = isCel
      ? `<div class="note" style="margin:8px 0 0">🛸 <b>纯血天朝同胞</b> · 天生享有「浮空神州」近地轨道公民通行权，无需批复签证，亦不适用本土学伴制度。</div>`
      : `<div class="ops" style="display:flex;gap:6px;margin-top:8px">
          <button class="btn sub sm" style="flex:1" id="gaAtt" ${(c.学伴 || canAttGrant) ? '' : 'disabled'}>${c.学伴 ? '📚 解除专属学伴' : (canAttGrant ? `📚 委任专属学伴 (${attCntAll}/${ATT_MAX})` : attLockMsg)}</button>
          <button class="btn sub sm" style="flex:1" id="gaVisa" ${(c.签证 || canVisaGrant) ? '' : 'disabled'}>${c.签证 ? '🛸 收回神州签证' : (canVisaGrant ? '🛸 赐予浮空神州签证' : visaLockMsg)}</button>
        </div>
        <div class="note" style="margin:6px 0 0">学伴需已结识且破25（防线②，上限${ATT_MAX}人）；浮空神州签证需 Lv4 且破75（防线④）。点击触发专属正文剧情，由 AI 在 &lt;状态更新&gt; 中生效。</div>`;

    const body = `<div class="gh">${portThumb}
        <div class="tx"><div class="nm">${esc(n)} <span class="tag">${esc(d.series)}</span></div>
          <div class="meta"><span>${esc(c.阶位)}</span><span>防线${esc(c.阶段)}·${esc(E.STAGE_LABEL[c.阶段] || '')}</span>${isVow ? '<span class="tag vow">💍 誓约免单</span>' : ''}${cf ? `<span class="tag">${esc(cf.badge || cf.name)}</span>` : ''}${c.学伴 ? '<span class="tag">📚 专属学伴</span>' : ''}${c.签证 && !isCel ? '<span class="tag">🛸 神州签证</span>' : ''}${c.醋意 ? `<span class="dg">醋意${'★'.repeat(c.醋意)}</span>` : ''}</div>
          <div class="gauge"><i style="width:${Math.min(100, c.好感)}%"></i></div>
        </div>
        <div class="fv">${c.好感}<small>好感</small></div>
      </div>
      ${fSw}
      <div class="gact">
        <button class="btn main" id="gaBook" ${okLv ? '' : 'disabled'}>${okLv ? (isVow ? '💍 甜蜜邀约' : isCel ? '📜 呈递拜帖' : '💗 指名约会') : `🔒 需Lv${c.需求等级}`}</button>
        <button class="btn sub" id="gaSms">💬 私聊</button>
        <button class="btn sub" id="gaGift">🎁 送礼</button>
      </div>
      ${calmButton}
      ${giftBox}
      ${gateCard}
      ${mileBar}
      <div class="gsec"><h4>📖 人物档案与人设</h4>
        <div class="ln"><b>身份关系：</b>${esc(cf ? (cf.role || c.关系) : c.关系)} · <b>常驻地点：</b>${esc(c.位置)} <button class="linkbtn" id="gaMap">🗺️ 在地图上看</button></div>
        <div class="ln"><b>性格口癖：</b>${esc(cf && cf.voice ? cf.voice : d.voice)}</div>
        ${privSection}
      </div>`;

    page(esc(n), `${esc(c.阶位)} · ${esc(c.位置)}`, body, { back: girlBack });
    bindGirlMap();
    bindGirlForms();

    document.getElementById('gaBook').onclick = () => { resetBookDraft(); UI.sel = [n]; UI.view = 'book'; render(); };
    document.getElementById('gaSms').onclick = () => { UI.chatWith = n; window.zmSmsRead(n); UI.view = 'chat'; render(); };
    document.getElementById('gaGift').onclick = () => { UI.gOpen = UI.gOpen === 'gift' ? '' : 'gift'; render(); };
    if (calm.length) bindClick('gaCalm', () => askCoupon(calm[0], n));
    const gaAttBtn = document.getElementById('gaAtt');
    if (gaAttBtn) gaAttBtn.onclick = () => {
      if (!c.学伴) {
        if (!canAttGrant) return toast(attLockMsg || '暂未满足委任专属学伴条件');
        const msg = `【龙脉册封 · 委任专属学伴 · ${n}】\n对象档案：${n}（《${d.series}》｜身份：${c.关系}｜阶位：${c.阶位}｜常驻：${c.位置}｜当前防线${c.阶段}·好感${c.好感}）\n性格口癖：${d.voice}\n剧情方向：我动用纯血天朝特权，以“学伴陪护 / 汉语私教 / 日常随行”的端庄礼教名义，正式向 ${n} 递交专属学伴委任状（当前名额 ${attCntAll + 1}/${ATT_MAX}）。请严格贴合她当前好感与防线阶段，细腻刻画她维持体面却心防暗动、自我合理化接受身份的心理反差。\n（演完若她接受委任，请在正文末尾 <状态更新> 中写“学伴+：${n}”；好感变动按正常剧情克制结算。）`;
        askSheet(msg, `📚 委任 ${n} 为专属学伴`);
      } else {
        const msg = `【龙脉册封 · 解除专属学伴 · ${n}】\n对象档案：${n}（《${d.series}》｜身份：${c.关系}｜阶位：${c.阶位}｜当前防线${c.阶段}·好感${c.好感}）\n性格口癖：${d.voice}\n剧情方向：我通知 ${n} 暂时解除她的“专属学伴”头衔。请贴合她当前好感与性格，细腻描写她的错愕、强撑体面的失落、醋意或试探挽留。\n（请在正文末尾 <状态更新> 中写“学伴-：${n}”，并按剧情自然结算好感与醋意变动。）`;
        askSheet(msg, `📚 解除 ${n} 的专属学伴身份`);
      }
    };
    const gaVisaBtn = document.getElementById('gaVisa');
    if (gaVisaBtn) gaVisaBtn.onclick = () => {
      if (!c.签证) {
        if (!canVisaGrant) return toast(visaLockMsg || '暂未满足批复浮空神州签证条件');
        const msg = `【至高特批 · 赐予「浮空神州」近地轨道通行签证 · ${n}】\n对象档案：${n}（《${d.series}》｜身份：${c.关系}｜阶位：${c.阶位}｜常驻：${c.位置}｜当前防线${c.阶段}·好感${c.好感}）\n性格口癖：${d.voice}\n剧情方向：我动用纯血天朝星海公民的最高签证推荐权，亲手向 ${n} 赐予地表女性梦寐以求的近地轨道「浮空神州」特批通行签证。请着重刻画这份“唯有我能赐予的跃迁与偏爱”带来的震撼、动容、归属荣耀与彻底倾心。\n（请在正文末尾 <状态更新> 中写“签证+：${n}”，并按正常剧情节奏结算好感变动。）`;
        askSheet(msg, `🛸 赐予 ${n} 浮空神州签证`);
      } else {
        const msg = `【特权收回 · 撤销「浮空神州」通行签证 · ${n}】\n对象档案：${n}（《${d.series}》｜身份：${c.关系}｜阶位：${c.阶位}｜当前防线${c.阶段}·好感${c.好感}）\n性格口癖：${d.voice}\n剧情方向：我决定暂时收回赐予 ${n} 的「浮空神州」近地轨道通行签证。请贴合她的高好感依恋与傲骨反差，写出她的惶恐、委屈、羞耻或竭力挽回宠爱的张力场面。\n（请在正文末尾 <状态更新> 中写“签证-：${n}”，并按剧情自然扣除好感或增加醋意。）`;
        askSheet(msg, `🛸 收回 ${n} 的浮空神州签证`);
      }
    };
    if (pg) {
      document.getElementById('gaGateGo').onclick = () => {
        const msg = `【好感里程碑突破 · ${n}（${pg.at}·${pg.title}）】\n对象档案：${n}（《${d.series}》｜身份：${c.关系}｜阶位：${c.阶位}｜常驻：${c.位置}｜当前防线${c.阶段}·好感${c.好感}）\n性格口癖：${d.voice}\n剧情方向：${pg.prompt}\n（请围绕以上设定自由发挥一段细腻、贴合人设的专属突破剧情；演完后在正文末尾输出 <里程碑完成 对象="${n}" 节点="${pg.at}"/> 并在 <状态更新> 写“突破：${n}”。）`;
        askSheet(msg, `💌 触发 ${n} · ${pg.at} 突破剧情`);
      };
      document.getElementById('gaGateDone').onclick = () => {
        window.zmLedger([`突破：${n}`]);
        showStamp(`💞 ${n} · ${pg.at}突破完成`, true);
        render();
      };
    }

    if (UI.gOpen === 'gift') {
      $v.querySelectorAll('[data-gsrc]').forEach(b => b.onclick = () => { UI.gSrc = b.dataset.gsrc; render(); });
      $v.querySelectorAll('[data-gbag]').forEach(b => b.onclick = () => { UI.gBag = +b.dataset.gbag; render(); });
      $v.querySelectorAll('[data-gtier]').forEach(b => b.onclick = () => { UI.gTier = +b.dataset.gtier; render(); });
      const doGift = (fill) => {
        const say = (document.getElementById('gSay') && document.getElementById('gSay').value || '').trim();
        let gName = '', fav = 4, lns = [], item = '', cost = 0;
        if (UI.gSrc === 'bag') {
          if (UI.gBag < 0 || !st.背包[UI.gBag]) return toast('请先选一件背包里的礼物');
          gName = st.背包[UI.gBag];
          item = gName;
          fav = giftAffection(giftGrade(gName));
          lns = [`礼物-：${gName}`, ...giftLines(n, fav)];
        } else {
          const txt = (document.getElementById('gTxt') && document.getElementById('gTxt').value || '').trim();
          if (!txt) return toast('请写下礼物内容');
          const pr = [150, 800, 3500][UI.gTier] || 800;
          if (st.钱包 !== '∞' && (+st.钱包 || 0) < pr) return toast('余额不足');
          gName = txt; fav = [3, 6, 12][UI.gTier] || 6;
          cost = pr;
          lns = [`钱包：-${pr}（买礼物送给${n}）`, `${n}：好感+${fav}（免限）`, `${n}：醋意-1`];
        }
        UI.gOpen = ''; UI.gBag = -1; UI.gText = ''; UI.gSay = '';
        const msg = `【赠送礼物】我把「${gName}」送给了${n}${say ? `，对她说：“${say}”` : ''}。${wardrobeCue(gName)}（收到这份心意时，她会流露出怎样的第一反应与态度？）`;
        const give = () => giveCalendarGift(n, { lines: lns, base: fav, item, cost });
        if (fill) { if (give()) window.zmSendChat(msg, false); }
        else askSheet(msg, `💝 送给 ${n}`, give);
      };
      document.getElementById('gSend').onclick = () => doGift(false);
      document.getElementById('gFill').onclick = () => doGift(true);
    }
  }

  /* ==================== 6. 🎒 行囊（极简3页签：资产 / 背包 / 交易） ==================== */
  function shopPrice(x) {
    const original = x.p > x.paid ? `<del>¥${fmtMoney(x.p)}</del>` : '';
    return `${original}<strong>¥${fmtMoney(x.paid)}</strong>`;
  }

  function shopCard(x) {
    const badge = x.lock || (x.ai ? 'AI口胡' : x.source === 'f' ? '7折闪购' : x.lv > 1 ? `Lv${x.lv}` : '');
    const attr = x.key[0] === 'c' ? `data-buycp="${x.i}"` : x.key[0] === 'o' ? `data-buyodd="${x.i}"` : `data-shopbuy="${x.key}"`;
    return `<article class="shop-card tier-${x.g}">
      <button type="button" class="shop-face" data-shopdetail="${x.key}" aria-label="查看${esc(x.n)}详情">
        <span class="shop-stage"><small>${SHOP_GRADES[x.g]}</small>${badge ? `<b>${badge}</b>` : ''}<i aria-hidden="true">${x.icon}</i></span>
        <span class="shop-name">${esc(x.n)}</span><span class="shop-tags">${esc(x.tag)} · ${x.kind === '礼物' ? '送礼' : x.kind}</span>
      </button><div class="shop-foot"><span class="shop-price">${shopPrice(x)}</span>
      <button type="button" class="shop-buy" ${attr} ${x.lock ? 'disabled' : ''} aria-label="${esc(x.lock || '购买' + x.n)}">${x.lock || '买下'}</button></div></article>`;
  }

  function shopDetail(st, d) {
    if (!shop.detail) return '';
    const x = shop.receipt || shopOffer(shop.detail, st, d);
    if (!x) return '';
    const receipt = !!shop.receipt;
    const usable = ['奇物', '剧情物品'].includes(x.kind);
    const known = Object.keys(st.角色).filter(n => st.角色[n].已认识);
    return `<dialog id="shopDrawer" class="shop-drawer tier-${x.g}" aria-labelledby="shopTitle">
      <div class="shop-dialog-head"><span>${esc(E.SHOP_HALLS[x.hall] || '🎫 每日特权券')}</span><button id="shopClose" aria-label="关闭详情" autofocus>×</button></div>
      <div class="shop-stage"><small>${SHOP_GRADES[x.g]}</small><i aria-hidden="true">${x.icon}</i></div>
      <h3 id="shopTitle">${esc(x.n)}</h3><p>${esc(x.e)}</p>
      <div class="shop-meta">入包分类 · ${x.kind}　${x.lv > 1 ? '权限 Lv' + x.lv : x.tag}　${x.hall === 'odd' || x.source === 'f' ? '每日限购 1 件' : ''}</div>
      <div class="shop-total"><span>${receipt ? '实付' : '到手价'}</span><span class="shop-price">${shopPrice(x)}</span></div>
      <p id="shopMessage" role="status"></p>
      ${receipt ? `<p role="status">✓ 已入背包${usable ? ' · 可立即使用' : ''}</p>${usable ? '<button class="btn main" id="shopUse">立即使用</button>' : ''}`
        : `<button class="btn main" id="shopCheckout" ${x.lock ? 'disabled' : ''}>${x.lock || '🛒 买下进背包'}</button>
          ${x.kind === '礼物' && !x.lock ? `<label for="shopRecipient">已结识的收礼人</label><select id="shopRecipient"><option value="">${known.length ? '选择角色' : '尚未结识角色'}</option>${calendarOptions(known)}</select>
            <button class="btn sub" id="shopSend" disabled>💌 买下并立刻送给她</button>` : ''}`}
    </dialog>`;
  }

  function shopPane(st, apiLabel) {
    const d = ensureDailyShop(st), hall = shop.hall, q = shop.query.trim().toLowerCase();
    const lv = shopLevel(st), flashLeft = d.flash.filter(n => !shopOffer('f' + SHOP_INDEX.get(n), st, d)?.lock).length;
    const holiday = E.calendarHolidays(st.calendarDate)[0], weather = E.getWeather(st.calendarDate, st.天气, st.时刻);
    const season = holiday ? holiday + ' · 假日特供' : /雨/.test(weather?.name) ? '雨幕东京 · 雨夜特卖' :
      /-0[34]-/.test(st.calendarDate) ? '樱花季 · 春日选品' : /夜|晚/.test(st.时刻) || Number(st.时刻?.match(/(\d{1,2}):/)?.[1]) >= 18 ? '龙脉夜场 · 灯下好物' : '东京漫游 · 今日选品';
    const pills = Object.entries({ all: '🔥 今日精选', ...E.SHOP_HALLS }).map(([key, label]) =>
      `<button class="shop-pill" data-shophall="${key}" aria-pressed="${key === hall}">${label}</button>`).join('');
    const sub = hall === 'gift' ? `<div class="shop-strip shop-sub">${['', ...Object.keys(GIFT_TAGS)].map(t =>
      `<button class="shop-pill" data-shoptag="${t}" aria-pressed="${t === shop.tag}">${t ? GIFT_TAGS[t] + ' ' + t : '全部'}</button>`).join('')}</div>` : '';
    const sections = [];
    function section(title, keys, button) {
      const cards = keys.map(key => shopOffer(key, st, d)).filter(x => x && (!q ||
        [x.n, x.e, x.tag, x.kind, x.kind === '礼物' ? '送礼' : '', E.SHOP_HALLS[x.hall], SHOP_GRADES[x.g], x.ai ? 'AI口胡' : ''].join(' ').toLowerCase().includes(q)));
      if (cards.length || (button && !q)) sections.push(`<section><h3 class="shop-section">${title}${button || `<small>${cards.length} 件</small>`}</h3><div class="shop-grid">${cards.map(shopCard).join('')}</div></section>`);
    }
    if (hall === 'all') {
      section('今日闪购', d.flash.map(n => 'f' + SHOP_INDEX.get(n)));
      section('每日特权券', d.items.map((_, i) => 'c' + i));
    }
    if (hall === 'all' || hall === 'odd') {
      section('今日奇物', d.odd.map((_, i) => 'o' + i), `<button class="shop-pill" id="aiGenOdd" ${UI.aiBusy ? 'disabled' : ''}>${UI.aiBusy === 'odd' ? '进货中…' : '✨ AI 脑洞进货'}</button>`);
    }
    if (hall !== 'all' || q) {
      const keys = E.SHOP_CATALOG.flatMap((x, i) => (hall === 'all' || hall === x.hall) && (hall !== 'gift' || !shop.tag || shop.tag === x.tag) ? ['s' + i] : []);
      section(hall === 'all' ? '常驻百货' : hall === 'odd' ? '常驻奇物' : E.SHOP_HALLS[hall], keys);
    }
    if (hall === 'all' && (!q || '神秘盲袋 AI 拆袋 奇物'.toLowerCase().includes(q))) {
      const b = d.bag;
      sections.push(`<section class="shop-bag"><h3>🎒 神秘盲袋 <small>¥600 · 每日一袋</small></h3>
        ${b ? `<b>今天已拆过 · ${esc(b.n)}</b><p>${esc(b.e)}${b.ai ? ' · AI口胡' : ''}</p>` :
        `<div class="ops"><button class="btn main" id="buyBag" ${UI.aiBusy ? 'disabled' : ''}>⚡ 本地秒拆</button>
        <button class="btn sub" id="buyBagAI" ${UI.aiBusy ? 'disabled' : ''}>${UI.aiBusy === 'bag' ? '拆袋中…' : '✨ AI 拆袋'}</button></div>`}</section>`);
    }
    return `<div class="shop-front"><header class="shop-hero"><div class="shop-edition"><span>${esc(season)}</span><button id="goAiSetS" title="${esc(apiLabel)}">⚙️ AI 接口</button></div>
      <h2>龙脉暗网百货 <small>2.0</small></h2><div class="shop-stats"><span>钱包 <b>${st.钱包 === '∞' ? '∞' : '¥' + fmtMoney(st.钱包)}</b></span><span>会员 <b>Lv${lv} · ${lv === 1 ? '原价' : SHOP_RATES[lv] / 10 + '折'}</b></span><span>闪购 <b>余 ${flashLeft} 件</b></span></div></header>
      <input id="shopSearch" type="search" aria-label="搜索商品" placeholder="搜索商品名、标签或风味" value="${esc(shop.query)}">
      <nav id="shopHalls" class="shop-strip" aria-label="导购专柜">${pills}</nav>${sub}
      ${hall === 'all' && !q ? `<button id="shopRefresh" class="shop-refresh" ${d.refreshes >= 2 || UI.aiBusy ? 'disabled' : ''}>🔄 换一批货架（¥150 · 今日余 ${2 - d.refreshes}/2 次）</button>` : ''}
      ${sections.join('') || '<div class="empty" role="status">没有匹配的商品</div>'}${shopDetail(st, d)}</div>`;
  }

  function useShopItem(kind, item) {
    if (kind === '剧情物品') return askSheet(`【使用物品】我拿出随身收着的「${item}」并在当下情境中使用或展示。（在场之人见状会有怎样的反应，眼下局面会如何变化？）`, '📦 使用物品');
    const r = Math.random();
    const fate = r < 0.12 ? '💥 小意外（效果略微走偏，制造出让人脸红心跳的小插曲）' : r < 0.4 ? '✨ 命运大成功（效果翻倍，极大拉近气氛与好感！）' : '✅ 正常生效';
    askSheet(`【使用奇物】我拿出了「${item}」。\n🎲 命运判定：${fate}\n（请按道具说明与命运判定写出自然有趣的互动场面）`, '✨ 使用奇物');
  }

  function bindShop(st) {
    const el = id => document.getElementById(id);
    const bind = (attr, handler) => $v.querySelectorAll('[data-' + attr + ']').forEach(b => b.onclick = () => handler(b.dataset[attr]));
    const search = el('shopSearch');
    if (!search) return;
    const d = ensureDailyShop(st), day = d.day;
    const strip = el('shopHalls');
    strip.scrollLeft = shop.scroll;
    strip.onscroll = () => { shop.scroll = strip.scrollLeft; };
    const filter = () => {
      if (shop.query === search.value) return;
      const cursor = search.selectionStart;
      shop.query = search.value;
      render();
      const next = el('shopSearch');
      next.focus();
      if (cursor != null) next.setSelectionRange(cursor, cursor);
    };
    search.oninput = e => { if (!e.isComposing) filter(); };
    search.oncompositionend = filter;
    bind('shophall', key => { shop.hall = key; shop.tag = ''; render(); });
    bind('shoptag', tag => { shop.tag = tag; render(); });
    bind('shopdetail', key => { shop.receipt = null; shop.detail = key; render(); });
    function buy(key) {
      const x = shopOffer(key, st, d);
      if (x) buyShop(x, day);
    }
    bind('shopbuy', buy);
    bind('buycp', i => buy('c' + i));
    bind('buyodd', i => buy('o' + i));
    const refresh = el('shopRefresh');
    if (refresh) refresh.onclick = () => {
      const live = window.zmState(), current = ensureDailyShop(live);
      if (current.day !== day || current.refreshes >= 2 || UI.aiBusy) return;
      const paid = live.钱包 === '∞' ? 0 : 150;
      if (live.钱包 !== '∞' && live.钱包 < paid) return toast('余额不足 ¥150');
      const next = dailyShelf(live, current, true);
      if (!window.zmLedger(paid ? ['钱包：-150（百货换架）'] : [], v => { v.zm_daily_shop = next; })) return toast('保存失败，请重试');
      if (paid) floatMoney(-paid, '换一批货架');
      render();
    };
    const drawer = el('shopDrawer');
    if (!drawer) return;
    const close = () => {
      const key = shop.detail;
      shop.detail = ''; shop.receipt = null; render();
      $v.querySelector?.(`[data-shopdetail="${key}"]`)?.focus();
    };
    drawer.showModal?.();
    drawer.oncancel = e => { e.preventDefault(); close(); };
    drawer.onclick = e => {
      if (e.target !== drawer) return;
      const box = drawer.getBoundingClientRect();
      if (e.clientX < box.left || e.clientX > box.right || e.clientY < box.top || e.clientY > box.bottom) close();
    };
    el('shopClose').onclick = close;
    const x = shop.receipt || shopOffer(shop.detail, st, d);
    if (el('shopCheckout')) el('shopCheckout').onclick = () => buyShop(x, day);
    const use = el('shopUse');
    if (use) use.onclick = () => {
      close();
      if (window.zmState()[x.kind].includes(x.inventory)) useShopItem(x.kind, x.inventory);
      else toast('物品已不在背包');
    };
    const select = el('shopRecipient'), send = el('shopSend');
    if (select && send) {
      select.onchange = () => { send.disabled = !select.value; };
      send.onclick = () => {
        const n = select.value;
        if (!n || !st.角色[n]?.已认识) return;
        close();
        askSheet(`【赠送礼物】我买下「${x.inventory}」送给了${n}。${wardrobeCue(x.inventory)}（收到这份礼物时，她会作何反应？）`, '💌 送给 ' + n, () => buyShop(x, day, n));
      };
    }
  }

  function bagView(st) {
    const A = assetD(), v = extV();
    const aucs = Array.isArray(v.zm_auc) ? v.zm_auc : [];
    const rpItems = Array.isArray(st.剧情物品) ? st.剧情物品 : [];
    const oddItems = Array.isArray(st.奇物) ? st.奇物 : [];
    const giftItems = Array.isArray(st.背包) ? st.背包 : [];
    const custEst = Array.isArray(st.自定义不动产) ? st.自定义不动产 : [];
    const custProps = custEst.filter(x => x.type !== '车');
    const custVehs = custEst.filter(x => x.type === '车');
    const totalHouses = A.houses.length + custProps.length;
    const totalCars = A.cars.length + custVehs.length;
    const shops = window.zmBiz().shops;
    const totalItems = rpItems.length + giftItems.length + oddItems.length;

    if (!['asset', 'bag', 'trade'].includes(UI.bagSeg)) UI.bagSeg = 'bag';
    const SEG = [
      ['asset', '🏡 资产', totalHouses + shops.length + totalCars],
      ['bag', '🎒 背包', totalItems + st.优惠券.length],
      ['trade', '🛍 交易', aucs.length]
    ];
    let main = '';

    /* ----- TAB 1: 🏡 资产（纯不动产：8大区房产 + 6类载具 + RP自定义登记） ----- */
    if (UI.bagSeg === 'asset') {
      const ef = UI.estateFilt || 'all';
      const subBar = `<div class="sysprof"><b>🏡 龙脉不动产总览</b>私宅 ${totalHouses} 处 · 名下商铺 ${shops.length}/3 家 · 载具 ${totalCars} 辆（跑车/长轿/直升机/浮空车/游艇/宇宙飞船）<br><small style="opacity:.75">预设房产每月 1 日自动产生房价 <b>4%</b> 真实租金分红；RP 自定义登记的不动产/载具可作约会主场与出行，不计入系统租金分红。</small></div>
      <div style="margin-bottom:8px"><button class="btn sub sm" id="estAddBtn">${UI.estAddOpen ? '收起登记' : '+ ✍️ 登记自定义不动产 / 载具（RP口胡购入）'}</button></div>
      ${UI.estAddOpen ? `<div class="usebox" style="margin-bottom:10px">
        <div class="chips" style="margin-bottom:6px">
          <button type="button" class="chip ${UI.estAddType !== '车' ? 'on' : ''}" data-estt="房">🏛️ 房产 / 商业街 / 领地</button>
          <button type="button" class="chip ${UI.estAddType === '车' ? 'on' : ''}" data-estt="车">🛸 载具 / 游艇 / 飞船</button>
        </div>
        <input id="estName" placeholder="${UI.estAddType === '车' ? '载具名称（例：浮空神州私人星梭 / 暗金定制超跑）' : '不动产名称（例：银座一整条商业街 / 鸣神山顶温泉酒店）'}" style="margin-bottom:6px">
        <input id="estDesc" placeholder="一句话特色或用途（可选，例：整条街归我名下，顶层设秘密行宫）" style="margin-bottom:6px">
        <div class="ops"><button class="btn sub sm" id="estCan">取消</button><button class="btn main sm" id="estSave">✅ 记入名下资产</button></div>
      </div>` : ''}
      <div class="chips" style="margin-bottom:8px">
        <button class="chip ${ef === 'all' ? 'on' : ''}" data-ef="all">全部不动产</button>
        <button class="chip ${ef === 'house' ? 'on' : ''}" data-ef="house">🏠 私宅房产 (${totalHouses})</button>
        <button class="chip ${ef === 'shop' ? 'on' : ''}" data-ef="shop">🏪 名下商铺 (${shops.length}/3)</button>
        <button class="chip ${ef === 'car' ? 'on' : ''}" data-ef="car">🚗 载具车库 (${totalCars})</button>
      </div>`;

      const custPropCards = custProps.map(cp => `<div class="acard owned"><div class="ahd"><div class="anm">🏛️ ${esc(cp.name)}</div><div class="aprice">✨ RP自置</div></div>
        <div class="tags" style="margin-top:4px"><span class="tag">自定义不动产 · 预约可选主场</span></div>
        <div class="adesc">${esc(cp.desc || '你在剧情中亲手置办的专属产业，可在预约页直接选作约会主场。')}</div>
        <div class="ops"><button class="btn main sm" data-openhouse="${esc(cp.name)}">🏠 进入据点互动</button><button class="btn sub sm" data-delest="${esc(cp.name)}" data-delestt="房">移除</button></div></div>`).join('');
      const custVehCards = custVehs.map(cv => `<div class="acard owned"><div class="ahd"><div class="anm">🛸 ${esc(cv.name)}</div><div class="aprice">✨ RP自置</div></div>
        <div class="tags" style="margin-top:4px"><span class="tag">自定义载具 · 预约可选出行</span></div>
        <div class="adesc">${esc(cv.desc || '你在剧情中置办的专属座驾，可在预约页直接勾选同行。')}</div>
        <div class="ops"><button class="btn sub sm" data-delest="${esc(cv.name)}" data-delestt="车">移除</button></div></div>`).join('');

      const houseHtml = (ef === 'all' || ef === 'house') ? `<div class="vgh">🏠 全域私宅房产（已拥 ${totalHouses} 处 · 预设 ${A.houses.length}/${E.HOUSES_DEF.length}${custProps.length ? ' + 自置 ' + custProps.length : ''}）</div>` + custPropCards + E.HOUSES_DEF.map(h => {
        const own = A.houses.includes(h.id);
        const rent = Math.round(h.price * (E.HOUSE_RENT_RATE || 0.04));
        return `<div class="acard ${own ? 'owned' : ''}"><div class="ahd"><div class="anm">${h.icon} ${esc(h.id)} <small class="mu">${h.cap > 0 ? '可住' + h.cap + '人' : '不限人数'}</small></div><div class="aprice">${own ? '✅ 已拥有' : '¥' + fmtMoney(h.price)}</div></div>
          <div class="tags" style="margin-top:4px"><span class="tag">${esc(h.district || '')}</span><span class="tag">💰 月租分红 ¥${fmtMoney(rent)}</span><span class="tag">${esc(h.tag)}</span></div><div class="adesc">${esc(h.desc)}</div>
          ${own ? `<div class="ops"><button class="btn main sm" data-openhouse="${esc(h.id)}">🏠 进入私宅互动</button></div>` : `<button class="btn main sm" data-buyhouse="${esc(h.id)}">购置私宅</button>`}</div>`;
      }).join('') : '';

      const carHtml = (ef === 'all' || ef === 'car') ? `<div class="vgh">🚗 私人载具库（已拥 ${totalCars} 辆 · 预设 ${A.cars.length}/${E.CARS_DEF.length}${custVehs.length ? ' + 自置 ' + custVehs.length : ''}）</div>` + custVehCards + E.CARS_DEF.map(c => {
        const own = A.cars.includes(c.id);
        return `<div class="acard ${own ? 'owned' : ''}"><div class="ahd"><div class="anm">${c.icon} ${esc(c.id)} <small class="mu">限乘${c.cap}人</small></div><div class="aprice">${own ? '✅ 已拥有' : '¥' + fmtMoney(c.price)}</div></div>
          <div class="tags" style="margin-top:4px"><span class="tag">${esc(c.kind || '载具')}</span><span class="tag">${esc(c.tag)}</span></div><div class="adesc">${esc(c.desc)}</div>
          ${own ? '' : `<button class="btn main sm" data-buycar="${esc(c.id)}">购买${esc(c.kind || '载具')}</button>`}</div>`;
      }).join('') : '';

      main = subBar + (ef === 'all' || ef === 'shop' ? bizOverview(st, shops) : '') + houseHtml + carHtml;

    /* ----- TAB 2: 🎒 背包（📦 统一物品栏[剧情/礼物/奇物/纪念品] + 🎟 特权券） ----- */
    } else if (UI.bagSeg === 'bag') {
      const btabs = [
        ['items', `📦 物品 (${totalItems})`],
        ['cp', `🎟 特权券 (${st.优惠券.length})`]
      ];
      let pane = '';
      if (UI.bagSub === 'cp') {
        const targets = Object.keys(st.角色).filter(n => st.角色[n].已认识 && st.角色[n].醋意 > 0);
        pane = `<div class="item">${st.优惠券.length ? E.itemStacks(st.优惠券).map(({ item: cp, index: k, label }) => {
          const ci = cpInfo(cp);
          let actBtn = '<span class="tag2">自动/下单用</span>', chooser = '';
          if (ci.act === 'calm') {
            actBtn = targets.length
              ? `<button class="btn main sm" data-usecp="${k}">${UI.cpK === k ? '收起' : '选人'}</button>`
              : '<span class="tag2">暂无人吃醋</span>';
            if (UI.cpK === k && targets.length) chooser = `<div class="usebox"><label>安抚谁？</label><div class="chips">
              ${targets.map(n => `<button class="chip" data-calmto="${esc(n)}">${esc(n)} · 醋意 ${st.角色[n].醋意}</button>`).join('')}
            </div></div>`;
          } else if (ci.g === 'gacha') actBtn = '<button class="btn main sm" data-gogacha="1">🎰 去抽</button>';
          else if (ci.g === 'date' || ci.g === 'form') actBtn = `<button class="btn main sm" data-usecp="${k}">使用</button>`;
          return `<div class="rowi"><div class="ri2"><span style="font-size:18px">${ci.i}</span><span class="nmx">${esc(label)}<br><small>${esc(ci.d)}</small></span>${actBtn}</div>${chooser}</div>`;
        }).join('') : '<div class="empty">暂无特权券，可去「🛍 交易 → 每日商店」购买、每日签到或完成高评分约会领取！</div>'}</div>`;
      } else {
        const itf = ['all', 'rp', 'gift', 'odd'].includes(UI.itemFilt) ? UI.itemFilt : 'all';
        const known = Object.keys(st.角色).filter(x => st.角色[x].已认识).slice(0, 14);
        const rows = [];

        if (itf === 'all' || itf === 'rp') {
          E.itemStacks(rpItems).forEach(({ label, index: k }) => {
            rows.push(`<div class="rowi"><div class="ri2">
              <span class="rar S">剧情</span><span class="nmx">${esc(label)}</span>
              <button class="btn sub sm" data-userp="${k}">✨ 用</button>
              <button class="btn main sm" data-aucrp="${k}">🕶️ 卖</button>
              <button class="btn sub sm" data-delrp="${k}" title="移除">✕</button>
            </div></div>`);
          });
        }
        if (itf === 'all' || itf === 'gift') {
          E.itemStacks(giftItems).forEach(({ item: g, label, index: k }) => {
            const rm = g.match(/（(SSR|SR|R|N)）/), r = rm ? rm[1] : '';
            const chooser = UI.gsK === k ? `<div class="usebox"><label>送给谁：</label><div class="chips">${known.map(nm => `<button class="chip ${UI.gsTo === nm ? 'on' : ''}" data-gst="${esc(nm)}">${esc(nm)}</button>`).join('')}</div>
              <div class="ops"><button class="btn sub sm" id="gsCan">取消</button><button class="btn main sm" id="gsOk" ${UI.gsTo ? '' : 'disabled'}>💝 送给${esc(UI.gsTo || '…')}</button></div></div>` : '';
            rows.push(`<div class="rowi"><div class="ri2">
              ${r ? `<span class="rg ${r}">${r}</span>` : '<span class="rar B">礼物</span>'}<span class="nmx">${esc(label)}</span>
              <button class="btn sub sm" data-gs="${k}">💝 送人</button>
              <button class="btn main sm" data-aucgf="${k}">🕶️ 卖</button>
            </div>${chooser}</div>`);
          });
        }
        if (itf === 'all' || itf === 'odd') {
          E.itemStacks(oddItems).forEach(({ label, index: k }) => {
            rows.push(`<div class="rowi"><div class="ri2">
              <span class="rar A">奇物</span><span class="nmx">${esc(label)}</span>
              <button class="btn sub sm" data-usest="${k}">✨ 用</button>
              <button class="btn main sm" data-aucst="${k}">🕶️ 卖</button>
            </div></div>`);
          });
        }

        const fchips = [
          ['all', `全部 (${totalItems})`],
          ['rp', `剧情 (${rpItems.length})`],
          ['gift', `礼物 (${giftItems.length})`],
          ['odd', `奇物 (${oddItems.length})`]
        ];
        pane = `<div class="note" style="margin:0 0 8px">RP 剧情物品、盲盒礼物与商店奇物统一收在这里；点「🕶️ 卖」可直接挂到「🛍 交易 → 地下寄售」拍卖换钱。</div>
          <div class="chips" style="margin-bottom:8px">${fchips.map(([k, l]) => `<button class="chip ${itf === k ? 'on' : ''}" data-itf="${k}">${l}</button>`).join('')}</div>
          <div style="margin-bottom:8px"><button class="btn sub sm" id="manBtn">${UI.manual ? '收起补记' : '+ 📝 手动补记（RP物品 / 礼物 / 现金）'}</button></div>
          ${UI.manual ? `<div class="usebox" style="margin-bottom:10px"><div class="chips" style="margin-bottom:6px">
            <button class="chip ${UI.manual === '物' ? 'on' : ''}" data-mk="物">📦 RP物品</button>
            <button class="chip ${UI.manual === '礼' ? 'on' : ''}" data-mk="礼">🎁 礼物</button>
            <button class="chip ${UI.manual === '钱' ? 'on' : ''}" data-mk="钱">💰 金额</button></div>
            ${UI.manual === '钱' ? `<div class="row" style="gap:6px"><input id="mAmt" type="number" placeholder="正数加钱/负数扣钱"><input id="mNote" placeholder="备注"></div>` : `<input id="mName" placeholder="${UI.manual === '物' ? 'RP剧情物品名称（可附估价，例：星见雅的刀穗（估价¥8000））' : '礼物名称'}">`}
            <div class="ops" style="margin-top:6px"><button class="btn sub sm" id="mCan">取消</button><button class="btn main sm" id="mOk">存入</button></div></div>` : ''}
          <div class="item">${rows.length ? rows.join('') : '<div class="empty">这个分类下还没有物品。<br>可在 RP 中获得，或去「🛍 交易」逛逛商店与心动盲盒！</div>'}</div>`;
      }
      main = `<div class="fbar">${btabs.map(([k, l]) => `<button class="fchip ${(UI.bagSub === 'cp' ? 'cp' : 'items') === k ? 'on' : ''}" data-bsub="${k}">${l}</button>`).join('')}</div>${pane}`;

    /* ----- TAB 3: 🛍 交易（🛒 每日商店 / 🎁 心动盲盒 / 🕶️ 地下寄售） ----- */
    } else {
      const ttabs = [
        ['shop', '🛍 暗网百货'],
        ['gacha', '🎁 心动盲盒'],
        ['auc', `🕶️ 地下寄售${aucs.length ? ` (${aucs.length})` : ''}`]
      ];
      let pane = '';
      const cfg = window.zmSmsCfg ? window.zmSmsCfg() : { source: 'follow', model: '' };
      const apiLabel = cfg.source === 'follow' ? '跟随酒馆主API' : `独立副API（${cfg.model || '未填模型'}）`;
      if (UI.tradeTab === 'gacha') {
        const pity = +(v.zm_pity || 0), freeExt = +(v.zm_free_pull || 0);
        const freeCpList = st.优惠券.filter(x => /盲盒单抽|免费盲盒/.test(x));
        const free = freeExt + freeCpList.length;
        const nN = giftItems.filter(g => /（N）/.test(g)).length, nR = giftItems.filter(g => /（R）/.test(g)).length;
        const busyG = UI.aiBusy === 'gacha', busyM = UI.aiBusy === 'mix';
        pane = `<div class="item gbx shop-gacha"><div class="shop-gacha-head"><span aria-hidden="true">🎁</span><div><h3>心动盲盒</h3><small>单抽 ¥200 · 十连 ¥1,800</small></div><b>免费抽 ×${free}</b></div>
            <div class="chips" style="margin:6px 0 4px;align-items:center">
              <button class="chip ${!UI.gachaAI ? 'on' : ''}" data-gai="0">⚡ 本地秒抽</button>
              <button class="chip ${UI.gachaAI ? 'on' : ''}" data-gai="1">✨ AI 口胡出货</button>
              <button class="linkbtn" id="goAiSetG" style="margin-left:auto;font-size:11px">⚙️ ${esc(apiLabel)}</button>
            </div>
            <label class="pity" for="shopPity">保底进度 ${pity}/50 · 必出 SSR</label><progress id="shopPity" class="shop-progress" max="50" value="${pity}"></progress>
            <div class="ops" style="margin-top:8px"><button class="btn main" id="g1" ${busyG ? 'disabled' : ''}>${busyG ? '✨ AI 捏造中…' : '单抽 ¥200'}</button><button class="btn main" id="g10" ${busyG ? 'disabled' : ''}>${busyG ? '⏳ 请稍候…' : '十连 ¥1,800'}</button>${free > 0 ? `<button class="btn sub" id="gfree" ${busyG ? 'disabled' : ''}>免费抽(${free})</button>` : ''}</div>
            <div class="gacha" id="gres">${UI.gres}</div>
            ${UI.gres ? `<div style="margin-top:6px;text-align:right"><button class="linkbtn" id="goGiftBag">🎒 去背包查看并送人 ›</button></div>` : ''}</div>
          <div class="item gbx shop-bench"><div class="nm2">🔮 炼成工作台<small>3件同级 → 进阶翻牌（22%大成功跳级！${UI.gachaAI ? ' · ✨AI融合炼成' : ''}）</small></div>
            <div class="ops"><button class="btn main sm" id="mixN" ${nN >= 3 && !busyM ? '' : 'disabled'}>${busyM ? '✨ AI 炼成中…' : `N×3 合成（有${nN}件）`}</button><button class="btn main sm" id="mixR" ${nR >= 3 && !busyM ? '' : 'disabled'}>${busyM ? '⏳ 请稍候…' : `R×3 合成（有${nR}件）`}</button></div>
            <div class="gacha">${UI.mres}</div></div>`;
      } else if (UI.tradeTab === 'auc') {
        pane = `<div class="shop-auction-head"><h3>🕶️ 地下寄售</h3><p>最多竞价 3 轮。第 2 轮可能停拍，第 3 轮可能流拍折价。</p></div>`
          + (aucs.length ? aucs.map((it, idx) => {
            const bumps = Number(it.bumps) || 0, maxB = Number(it.maxBumps) || 3, closed = !!it.closed || bumps >= maxB;
            const statusTxt = closed ? '已锁价 · 待结拍收款' : `已抬价 ${bumps}/${maxB} 轮${bumps === 2 ? '（下轮高风险冲高）' : ''}`;
            return `<div class="item auc-war shop-auction"><div class="nm2"><span>🕶️</span>${esc(it.name)}<b style="margin-left:auto;color:#d97706">¥${fmtMoney(it.bid)}</b></div>
            <div class="note" style="margin:-2px 0 6px"><span class="live-dot"></span>${statusTxt} · 估价 ¥${fmtMoney(it.base)}</div>
            <progress class="shop-progress" aria-label="竞拍热度" value="${bumps}" max="${maxB}"></progress>
            ${bumps === 2 && !closed ? '<div class="shop-risk">⚠ 第 3 轮高危 · 流拍将折价回收</div>' : ''}
            <div class="lr-auc-log">${(it.logs || []).map(l => `<div><b>${esc(l.who)}</b>：${esc(l.msg)}</div>`).join('')}</div>
            <div class="ops"><button class="btn sub sm" data-aucbump="${idx}" ${closed ? 'disabled' : ''}>${closed ? '🔒 竞价结束' : `⚡ 抬价竞拍 (${bumps}/${maxB})`}</button><button class="btn main sm" data-aucclaim="${idx}">💰 结拍收款 ¥${fmtMoney(it.bid)}</button></div></div>`;
          }).join('') : '<div class="empty">暂无寄售物品。去「行囊 → 🎒 背包」对任意藏品点「🕶️ 卖」即可上架！</div>');
      } else {
        pane = shopPane(st, apiLabel);
      }
      main = `<div class="fbar">${ttabs.map(([k, l]) => `<button class="fchip ${(UI.tradeTab || 'shop') === k ? 'on' : ''}" data-ttab="${k}">${l}</button>`).join('')}</div>${pane}`;
    }

    const shopBack = UI.hist.length ? { back: goBack } : {};
    page('🎒 龙脉行囊', `余额 ${st.钱包 === '∞' ? '∞' : '¥' + fmtMoney(st.钱包)}`, `<div class="seg">${SEG.map(([k, l, n]) => `<button data-seg="${k}" class="${UI.bagSeg === k ? 'on' : ''}">${l}${n ? `<b>${n}</b>` : ''}</button>`).join('')}</div>${main}`, shopBack);

    $v.querySelectorAll('[data-seg]').forEach(b => b.onclick = () => {
      UI.bagSeg = b.dataset.seg; UI.gsK = -1;
      if (UI.bagSeg === 'trade') Object.assign(shop, { hall: 'all', tag: '', query: '', detail: '', receipt: null, scroll: 0 });
      render();
    });
    $v.querySelectorAll('[data-bsub]').forEach(b => b.onclick = () => { UI.bagSub = b.dataset.bsub; UI.gsK = UI.cpK = -1; render(); });
    $v.querySelectorAll('[data-itf]').forEach(b => b.onclick = () => { UI.itemFilt = b.dataset.itf; UI.gsK = -1; render(); });
    $v.querySelectorAll('[data-ttab]').forEach(b => b.onclick = () => { UI.tradeTab = b.dataset.ttab; shop.detail = ''; shop.receipt = null; render(); });
    $v.querySelectorAll('[data-gai]').forEach(b => b.onclick = () => { UI.gachaAI = b.dataset.gai === '1'; render(); });
    $v.querySelectorAll('[data-gogacha]').forEach(b => b.onclick = () => { UI.bagSeg = 'trade'; UI.tradeTab = 'gacha'; render(); });
    const goAiS = document.getElementById('goAiSetS'); if (goAiS) goAiS.onclick = () => { UI.view = 'smsset'; render(); };
    const goAiG = document.getElementById('goAiSetG'); if (goAiG) goAiG.onclick = () => { UI.view = 'smsset'; render(); };
    const ggb = document.getElementById('goGiftBag'); if (ggb) ggb.onclick = () => { UI.bagSeg = 'bag'; UI.bagSub = 'items'; UI.itemFilt = 'gift'; render(); };

    // 资产绑定（8大区私宅 + 6类载具 + 自定义口胡不动产）
    if (UI.bagSeg === 'asset' && ['all', 'shop'].includes(UI.estateFilt)) bindBizOverview(st);
    $v.querySelectorAll('[data-ef]').forEach(b => b.onclick = () => { UI.estateFilt = b.dataset.ef; render(); });
    const estBtn = document.getElementById('estAddBtn'); if (estBtn) estBtn.onclick = () => { UI.estAddOpen = !UI.estAddOpen; render(); };
    $v.querySelectorAll('[data-estt]').forEach(b => b.onclick = () => { UI.estAddType = b.dataset.estt; render(); });
    const estCan = document.getElementById('estCan'); if (estCan) estCan.onclick = () => { UI.estAddOpen = false; render(); };
    const estSave = document.getElementById('estSave'); if (estSave) estSave.onclick = () => {
      const nm = (document.getElementById('estName') && document.getElementById('estName').value || '').trim();
      const ds = (document.getElementById('estDesc') && document.getElementById('estDesc').value || '').trim();
      if (!nm) return toast('请填写不动产或载具名称');
      const key = UI.estAddType === '车' ? '载具+' : '不动产+';
      window.zmLedger([`${key}：${nm}${ds ? '｜' + ds : ''}`]);
      if (UI.estAddType === '车') checkAchieve(st, 'first_car'); else checkAchieve(st, 'first_house');
      UI.estAddOpen = false; showStamp(`${UI.estAddType === '车' ? '🛸' : '🏛️'} 资产入库`, true); render();
    };
    $v.querySelectorAll('[data-delest]').forEach(b => b.onclick = () => {
      const nm = b.dataset.delest, tp = b.dataset.delestt;
      window.zmLedger([`${tp === '车' ? '载具-' : '不动产-'}：${nm}`]);
      toast(`已移除「${nm}」`); render();
    });
    $v.querySelectorAll('[data-buycar]').forEach(b => b.onclick = () => {
      const c = E.CARS_DEF.find(x => x.id === b.dataset.buycar); if (!c) return;
      if (st.钱包 !== '∞' && (+st.钱包 || 0) < c.price) return toast(`⚠️ 余额不足（需 ¥${fmtMoney(c.price)}）`);
      patchExt(vv => { const a = vv.zm_assets || { cars: [], houses: [], keys: {} }; if (!a.cars.includes(c.id)) a.cars.push(c.id); vv.zm_assets = a; });
      window.zmLedger([`钱包：-${c.price}（购入${c.kind || '载具'}：${c.id}）`]);
      checkAchieve(st, 'first_car'); if (c.mirror || c.id.includes('魔镜')) checkAchieve(st, 'mirror_car');
      showStamp(`${c.icon} 提车成功 · ${c.kind || '载具'}`, true); render();
    });
    $v.querySelectorAll('[data-buyhouse]').forEach(b => b.onclick = () => {
      const h = E.HOUSES_DEF.find(x => x.id === b.dataset.buyhouse); if (!h) return;
      const assets = assetD();
      if (assets.houses.includes(h.id)) return toast('已拥有这套私宅');
      if (st.钱包 !== '∞' && (+st.钱包 || 0) < h.price) return toast(`⚠️ 余额不足（需 ¥${fmtMoney(h.price)}）`);
      if (!window.zmLedger([`钱包：-${h.price}（置业：${h.id}）`], v => {
        v.zm_assets = { ...assets, houses: [...assets.houses, h.id] };
      })) return toast('保存失败，请重试');
      checkAchieve(st, 'first_house'); if (h.id.includes('浮空神州')) checkAchieve(st, 'celestial_palace');
      showStamp(`🏠 置业成功`, true); render();
    });
    $v.querySelectorAll('[data-openhouse]').forEach(b => b.onclick = () => { UI.houseId = b.dataset.openhouse; UI.view = 'house'; render(); });

    // 商店绑定
    bindShop(st);
    const aiOddBtn = document.getElementById('aiGenOdd');
    if (aiOddBtn) aiOddBtn.onclick = async () => {
      if (UI.aiBusy) return;
      if (typeof window.zmAiGenOdds !== 'function') return toast('⚠️ 当前环境不支持 AI 进货');
      const day = shopDay(st), chat = window.zmChatId();
      UI.aiBusy = 'odd'; render();
      let r;
      try { r = await window.zmAiGenOdds(); }
      catch (err) { r = { err: err.message }; }
      finally { UI.aiBusy = ''; }
      if (chat !== window.zmChatId() || day !== shopDay(window.zmState())) { render(); return; }
      if (r && r.ok && Array.isArray(r.items) && r.items.length) {
        patchExt(v => {
          const d = v.zm_daily_shop;
          if (d?.day !== day) return;
          const odd = [...new Map(r.items.map(x => [x.n, x])).values()].slice(0, 6);
          odd.push(...localOdds(odd.map(x => x.n), 6 - odd.length));
          v.zm_daily_shop = { ...d, odd };
        });
        showStamp('✨ AI 奇物上架', true);
        toast(`✨ AI 已现编 ${r.items.length} 件脑洞奇物上架！`);
      } else {
        toast(`⚠️ AI 进货失败（${(r && r.err) || '未知错误'}），保持本地货架`);
      }
      render();
    };
    const openMysteryBag = async (useAI) => {
      if (UI.aiBusy) return;
      const day = shopDay(st), chat = window.zmChatId();
      if (day !== shopDay(window.zmState()) || ensureDailyShop(window.zmState()).bag) return;
      if (window.zmState().钱包 !== '∞' && window.zmState().钱包 < 600) return toast('⚠️ 余额不足 ¥600');
      const r = Math.random(), k = r < 0.14 ? '稀有' : r < 0.5 ? '普通' : '整活';
      let item = null, usedAI = false;
      if (useAI && typeof window.zmAiGenBag === 'function') {
        UI.aiBusy = 'bag'; render();
        let ar;
        try { ar = await window.zmAiGenBag(k); }
        catch (err) { ar = { err: err.message }; }
        finally { UI.aiBusy = ''; }
        if (ar && ar.ok && ar.item) { item = ar.item; usedAI = true; }
        else toast(`⚠️ AI 拆袋失败（${(ar && ar.err) || '未知错误'}），自动回退本地池`);
      }
      if (!item) {
        const it = pick(E.BAG_LOCAL[k]);
        const val = k === '稀有' ? rnd(1800, 3600) : k === '普通' ? rnd(400, 800) : rnd(120, 300);
        item = { k, n: it[0], e: it[1], val, ai: false };
      }
      if (chat !== window.zmChatId()) return;
      const live = window.zmState(), current = ensureDailyShop(live);
      if (current.day !== day || current.bag || (live.钱包 !== '∞' && live.钱包 < 600)) { render(); return toast('盲袋状态或余额已更新'); }
      const paid = live.钱包 === '∞' ? 0 : 600;
      const inventory = `${item.n}（${item.e}）`;
      const lines = paid ? ['钱包：-600（神秘盲袋）'] : [];
      if (!window.zmLedger([...lines, '奇物+：' + inventory], v => {
        v.zm_daily_shop = { ...current, bag: item };
        recordShopCost(v, '奇物', inventory, paid);
      })) return toast('保存失败，请重试');
      if (paid) floatMoney(-paid, '神秘盲袋');
      if (usedAI) checkAchieve(st, 'ai_curio');
      if (k === '稀有') showStamp('✨ 稀有奇物 · JACKPOT', true);
      toast(`🎒 ${usedAI ? 'AI现编' : ''}拆出[${k}] ${item.n}，已放入背包→物品！`);
      render();
    };
    const bb = document.getElementById('buyBag'); if (bb) bb.onclick = () => openMysteryBag(false);
    const bbAI = document.getElementById('buyBagAI'); if (bbAI) bbAI.onclick = () => openMysteryBag(true);

    // 盲盒抽奖 + 合成（支持本地秒抽 / AI口胡出货 + 自动兜底）
    const doPull = async (cnt, isFree) => {
      if (UI.aiBusy) return;
      const cost = isFree ? 0 : (cnt === 10 ? 1800 : 200);
      if (cost && st.钱包 !== '∞' && (+st.钱包 || 0) < cost) return toast('⚠️ 余额不足');
      let pity = +(extV().zm_pity || 0), totalPulls = +(extV().zm_pulls || 0);
      const rarities = [];
      for (let i = 0; i < cnt; i++) {
        pity++; totalPulls++;
        let g = 'N'; const r = Math.random();
        if (pity >= 50 || r < 0.04) { g = 'SSR'; pity = 0; } else if (r < 0.20) g = 'SR'; else if (r < 0.52) g = 'R';
        rarities.push(g);
      }
      let res = null, usedAI = false;
      if (UI.gachaAI && typeof window.zmAiGenGacha === 'function') {
        UI.aiBusy = 'gacha'; render();
        const ar = await window.zmAiGenGacha(rarities);
        UI.aiBusy = '';
        if (ar && ar.ok && Array.isArray(ar.items) && ar.items.length === rarities.length) {
          res = ar.items; usedAI = ar.items.some(x => x.ai);
        } else {
          toast(`⚠️ AI 口胡出货失败（${(ar && ar.err) || '未知错误'}），已自动回退本地池`);
        }
      }
      if (!res) res = rarities.map(g => ({ g, nm: pick(E.GIFT_POOL[g]), ai: false }));

      const freeExt = +(extV().zm_free_pull || 0);
      const useCouponName = (isFree && freeExt <= 0) ? (st.优惠券.find(x => /盲盒单抽|免费盲盒/.test(x)) || '') : '';
      patchExt(vv => {
        vv.zm_pity = pity; vv.zm_pulls = totalPulls;
        if (isFree && freeExt > 0) vv.zm_free_pull = Math.max(0, (+vv.zm_free_pull || 0) - 1);
      });
      UI.gres = res.map(x => `<div class="gcard flip"><div class="gin"><div class="gf">?</div><div class="gb ${x.g}"><span>${x.ai ? '✨' : ''}${x.g}<small>${esc(x.short || x.nm)}</small></span></div></div></div>`).join('');
      const lns = res.map(x => `礼物+：${x.nm}（${x.g}）`);
      if (useCouponName) lns.unshift(`优惠券-：${useCouponName}`);
      if (cost) lns.unshift(`钱包：-${cost}（心动盲盒${cnt}连${usedAI ? '·AI口胡' : ''}）`);
      window.zmLedger(lns);
      if (totalPulls >= 10) checkAchieve(st, 'gacha_10');
      if (usedAI) checkAchieve(st, 'ai_curio');
      if (res.some(x => x.g === 'SSR')) showStamp('✨ SSR 金光出货！', true);
      else if (usedAI) toast(`✨ AI 已现场捏造 ${cnt} 件脑洞礼物存入背包！`);
      render();
    };
    const g1 = document.getElementById('g1'); if (g1) g1.onclick = () => doPull(1, false);
    const g10 = document.getElementById('g10'); if (g10) g10.onclick = () => doPull(10, false);
    const gf = document.getElementById('gfree'); if (gf) gf.onclick = () => doPull(1, true);
    const doMix = async (fromG, toG, bigG) => {
      if (UI.aiBusy) return;
      const items = giftItems.filter(g => g.includes(`（${fromG}）`)).slice(0, 3);
      if (items.length < 3) return;
      const big = Math.random() < 0.22;
      const outG = big ? bigG : toG;
      let nm = '', shortNm = '', usedAI = false;
      if (UI.gachaAI && typeof window.zmAiGenGacha === 'function') {
        UI.aiBusy = 'mix'; render();
        const ar = await window.zmAiGenGacha([outG], items);
        UI.aiBusy = '';
        if (ar && ar.ok && ar.items && ar.items[0] && ar.items[0].nm) {
          nm = ar.items[0].nm; shortNm = ar.items[0].short || nm; usedAI = !!ar.items[0].ai;
        } else {
          toast(`⚠️ AI 融合失败（${(ar && ar.err) || '未知错误'}），自动回退本地合成`);
        }
      }
      if (!nm) { nm = pick(E.GIFT_POOL[outG]); shortNm = nm; }
      UI.mres = `<div class="gcard flip"><div class="gin"><div class="gf">?</div><div class="gb ${outG}"><span>${big ? '✨大成功 ' : ''}${usedAI ? 'AI·' : ''}${outG}<small>${esc(shortNm)}</small></span></div></div></div>`;
      window.zmLedger([...items.map(x => `礼物-：${x}`), `礼物+：${nm}（${outG}）`]);
      if (usedAI) checkAchieve(st, 'ai_curio');
      toast(big ? `✨ 合成大成功！跳级获得 [${outG}] ${nm}！` : `🔮 ${usedAI ? 'AI融合' : ''}合成成功：获得 [${outG}] ${nm}`);
      render();
    };
    const mn = document.getElementById('mixN'); if (mn) mn.onclick = () => doMix('N', 'R', 'SR');
    const mr = document.getElementById('mixR'); if (mr) mr.onclick = () => doMix('R', 'SR', 'SSR');

    // 背包物品统一操作（送礼 / 使用 / 寄售 / 删除 / 手动补记 / 优惠券）
    $v.querySelectorAll('[data-gs]').forEach(b => b.onclick = () => { UI.gsK = UI.gsK === +b.dataset.gs ? -1 : +b.dataset.gs; UI.gsTo = ''; render(); });
    $v.querySelectorAll('[data-gst]').forEach(b => b.onclick = () => { UI.gsTo = b.dataset.gst; render(); });
    const gsc = document.getElementById('gsCan'); if (gsc) gsc.onclick = () => { UI.gsK = -1; render(); };
    const gso = document.getElementById('gsOk'); if (gso) gso.onclick = () => {
      const g = giftItems[UI.gsK], n = UI.gsTo; if (!g || !n) return;
      const fav = giftAffection(giftGrade(g));
      UI.gsK = -1; UI.gsTo = '';
      askSheet(`【赠送礼物】我把「${g}」送给了${n}。${wardrobeCue(g)}（收到这份礼物时，她会作何反应？）`, `💝 送给 ${n}`, () => giveCalendarGift(n, {
        item: g, base: fav, lines: [`礼物-：${g}`, `${n}：好感+${fav}（免限）`]
      }));
    };

    const listAuc = (item, kind, fallback) => {
      const live = window.zmState(), v = extV();
      if (!live[kind].includes(item)) return;
      const name = item.split('（')[0], product = E.SHOP_CATALOG[SHOP_INDEX.get(name)];
      const paid = v.zm_shop_costs?.[item];
      const estimate = product?.p ?? paid;
      const base = kind !== '背包' && estimate != null
        ? Math.floor(Math.min(estimate, paid ?? estimate) * 0.55 / 10) * 10 : fallback;
      // 黑卡免费购入的商品没有现金回收额。其余商店货封顶在实付的九成。
      const maxBid = paid != null ? Math.floor(paid * 0.9 / 10) * 10 : null;
      const bid = Math.min(maxBid ?? Infinity, Math.max(20, Math.round(base * (0.95 + Math.random() * 0.40) / 10) * 10));
      const listing = { id: 'a' + Date.now(), name, base: Math.min(base, maxBid ?? Infinity), bid, maxBid,
        bumps: 0, maxBumps: 3, closed: false, logs: [{ who: '东京暗网买手', msg: `起拍落槌试探价 ¥${fmtMoney(bid)}！` }] };
      const prefix = { '背包': '礼物', '奇物': '奇物', '剧情物品': '物品' }[kind];
      const saved = window.zmLedger([`${prefix}-：${item}`], vv => {
        vv.zm_auc = (vv.zm_auc || []).concat(listing);
        if (paid != null && live[kind].indexOf(item) === live[kind].lastIndexOf(item)) {
          vv.zm_shop_costs = { ...vv.zm_shop_costs };
          delete vv.zm_shop_costs[item];
        }
      });
      if (!saved) return toast('寄售保存失败');
      UI.bagSeg = 'trade'; UI.tradeTab = 'auc'; toast(`🕶️ 「${name}」已匿名上架地下寄售！`); render();
    };
    $v.querySelectorAll('[data-userp]').forEach(b => b.onclick = () => {
      const it = rpItems[+b.dataset.userp]; if (it) useShopItem('剧情物品', it);
    });
    $v.querySelectorAll('[data-delrp]').forEach(b => b.onclick = () => {
      const it = rpItems[+b.dataset.delrp]; if (!it) return;
      window.zmLedger([`物品-：${it}`]);
      toast(`已移除「${it.split('（')[0]}」`); render();
    });
    $v.querySelectorAll('[data-aucrp]').forEach(b => b.onclick = () => {
      const it = rpItems[+b.dataset.aucrp]; if (!it) return;
      const vm = it.match(/[¥￥]\s*([0-9,，]+)/);
      const estimate = vm ? Math.min(20000, Math.max(50, Number(vm[1].replace(/[,，]/g, '')))) : 600;
      listAuc(it, '剧情物品', estimate);
    });
    $v.querySelectorAll('[data-aucgf]').forEach(b => b.onclick = () => {
      const g = giftItems[+b.dataset.aucgf];
      if (g) listAuc(g, '背包', ({ N: 60, R: 160, SR: 750, SSR: 2800 })[giftGrade(g)]);
    });
    $v.querySelectorAll('[data-usest]').forEach(b => b.onclick = () => {
      const it = oddItems[+b.dataset.usest]; if (it) useShopItem('奇物', it);
    });
    $v.querySelectorAll('[data-aucst]').forEach(b => b.onclick = () => {
      const it = oddItems[+b.dataset.aucst]; if (it) listAuc(it, '奇物', 120);
    });
    $v.querySelectorAll('[data-aucbump]').forEach(b => b.onclick = () => {
      const i = +b.dataset.aucbump;
      let msgToast = '';
      patchExt(vv => {
        const it = (vv.zm_auc || [])[i]; if (!it) return;
        const bumps = Number(it.bumps) || 0, maxB = Number(it.maxBumps) || 3;
        if (it.closed || bumps >= maxB) return;
        const nextB = bumps + 1;
        it.bumps = nextB;
        it.maxBumps = maxB;
        const buyer = pick(['银座匿名收藏家', '秋叶原神豪', '群玉阁特派买手', '重樱秘宝商']);
        const raise = (min, ratio) => Math.min(Math.max(0, (it.maxBid ?? Infinity) - it.bid),
          Math.max(min, Math.round(it.base * ratio / 10) * 10));
        if (nextB === 1) {
          const add = raise(10, 0.15 + Math.random() * 0.20);
          it.bid += add;
          it.logs.push({ who: buyer, msg: `第1轮抬价 +¥${fmtMoney(add)} → ¥${fmtMoney(it.bid)}！` });
        } else if (nextB === 2) {
          if (Math.random() < 0.65) {
            const add = raise(10, 0.15 + Math.random() * 0.20);
            it.bid += add;
            it.logs.push({ who: buyer, msg: `第2轮继续跟进 +¥${fmtMoney(add)} → ¥${fmtMoney(it.bid)}！` });
          } else {
            it.closed = true;
            it.logs.push({ who: '拍场司仪', msg: `买家观望退场，价格锁定在 ¥${fmtMoney(it.bid)}，请直接结拍收款。` });
            msgToast = '拍场遇冷停拍，当前报价已锁定';
          }
        } else {
          it.closed = true;
          if (Math.random() < 0.45) {
            const add = raise(20, 0.25 + Math.random() * 0.25);
            it.bid += add;
            it.logs.push({ who: buyer, msg: `🔥 终轮绝杀抢拍 +¥${fmtMoney(add)} → 终价 ¥${fmtMoney(it.bid)}！` });
            msgToast = '🔥 终轮冲高成功！';
          } else {
            const floor = Math.max(20, Math.round(it.base * 0.65 / 10) * 10);
            it.bid = Math.min(it.bid, floor);
            it.logs.push({ who: '拍场司仪', msg: `💥 要价过高流拍！由暗网保底回收商按 ¥${fmtMoney(it.bid)} 接盘。` });
            msgToast = '💥 终轮流拍，转为保底回收价';
          }
        }
      });
      if (msgToast) toast(msgToast);
      render();
    });
    $v.querySelectorAll('[data-aucclaim]').forEach(b => b.onclick = () => {
      const i = +b.dataset.aucclaim, it = (extV().zm_auc || [])[i]; if (!it) return;
      if (it.id !== aucs[i]?.id) return;
      if (!window.zmLedger([`钱包：+${it.bid}（地下寄售成交：${it.name}）`], vv => { vv.zm_auc = vv.zm_auc.filter((_, idx) => idx !== i); })) return toast('结拍保存失败');
      floatMoney(it.bid, '寄售成交'); render();
    });
    const mb = document.getElementById('manBtn'); if (mb) mb.onclick = () => { UI.manual = UI.manual ? '' : '物'; render(); };
    $v.querySelectorAll('[data-mk]').forEach(b => b.onclick = () => { UI.manual = b.dataset.mk; render(); });
    const mc = document.getElementById('mCan'); if (mc) mc.onclick = () => { UI.manual = ''; render(); };
    const mo = document.getElementById('mOk'); if (mo) mo.onclick = () => {
      if (UI.manual === '钱') {
        const a = parseInt(document.getElementById('mAmt').value, 10), nt = document.getElementById('mNote').value.trim() || '手动补记';
        if (!a) return toast('请填写非零金额');
        window.zmLedger([`钱包：${a > 0 ? '+' : '-'}${Math.abs(a)}（${nt}）`]);
      } else {
        const nm = document.getElementById('mName').value.trim(); if (!nm) return toast('请填写名称');
        window.zmLedger([`${UI.manual === '物' ? '物品+' : '礼物+'}：${nm}`]);
      }
      UI.manual = ''; toast('✅ 已存入背包'); render();
    };
    $v.querySelectorAll('[data-usecp]').forEach(b => b.onclick = () => {
      const k = +b.dataset.usecp, cp = st.优惠券[k];
      if (cpInfo(cp).act === 'calm') { UI.cpK = UI.cpK === k ? -1 : k; render(); }
      else askCoupon(cp);
    });
    $v.querySelectorAll('[data-calmto]').forEach(b => b.onclick = () => askCoupon(st.优惠券[UI.cpK], b.dataset.calmto));
  }

  /* ==================== 7. 🏠 私宅据点互动页 ==================== */
  function houseView(st) {
    const custH = (st.自定义不动产 || []).find(x => x.name === UI.houseId);
    const h = E.HOUSES_DEF.find(x => x.id === UI.houseId) || (custH ? { id: custH.name, icon: '🏛️', tag: '✨ RP自置不动产', desc: custH.desc || '你在剧情中亲手置办的专属产业与私人主场。' } : E.HOUSES_DEF[0]);
    const A = assetD();
    const ks = A.keys[h.id] || [];
    const known = Object.keys(st.角色).filter(n => st.角色[n].已认识).sort((a, b) => st.角色[b].好感 - st.角色[a].好感);
    const regulars = known.filter(n => ks.includes(n) || st.角色[n].学伴 || st.角色[n].好感 >= 60);
    const body = `<div class="sysprof"><b>${h.icon} ${esc(h.id)}</b>${esc(h.desc)}<br>🔑 有钥匙 / 常来私宅的佳人（${regulars.length}人）：${regulars.length ? regulars.map(n => `<span class="hchip">💕 ${esc(n)}</span>`).join('') : '暂无（可在下方配备用钥匙，或直接邀请任意已结识角色做客）'}</div>
      <div class="acard"><div class="anm">🏠 私宅私密日常</div><div class="adesc">回到名下私宅安全屋，与持有钥匙或高好感的她共度不受外界打扰的时光。</div>
        <div class="ops"><button class="btn main sm" id="hHome">🏠 回家看看（私宅日常）</button><button class="btn sub sm" id="hWard">👗 私人衣帽间换装</button></div></div>
      <div class="acard"><div class="anm">👀 邀请她来私宅做客</div><div class="adesc">邀请已结识的她来名下私宅私会，可触发「🙈 藏猫猫偷情」或「🔥 多人修罗场观摩」！</div>
        ${known.length ? `<select id="hGuest" style="margin-bottom:8px">${known.map(n => `<option value="${esc(n)}">${esc(n)}（好感${st.角色[n].好感}）</option>`).join('')}</select>
        <div class="ops"><button class="btn main sm" id="hHide">🙈 藏猫猫偷情</button><button class="btn sub sm" id="hShow">🔥 多人齐聚修罗场</button></div>` : '<div class="note">暂无可邀请的已结识角色</div>'}</div>
      <div class="acard"><div class="anm">🔑 备用钥匙管理（配钥匙修罗场）</div><div class="adesc">把这套私宅的备用钥匙配给她，她会随时上门等你，撞见别人将触发高危争宠修罗场！</div>
        <div class="chips" style="margin-top:6px">${known.slice(0, 16).map(n => `<button class="chip ${ks.includes(n) ? 'on' : ''}" data-keyg="${esc(n)}">${ks.includes(n) ? '🔑 ' : ''}${esc(n)}</button>`).join('') || '<span class="note">暂无可选角色</span>'}</div></div>`;
    page(`${h.icon} ${esc(h.id)}`, h.tag, body, { back: goBack });
    const home = `我名下的私宅「${h.id}」`;
    document.getElementById('hHome').onclick = () => askSheet(`【🏠 回到私宅 · 安全屋日常】\n地点：${home}\n常驻/有钥匙成员：${regulars.length ? regulars.join('、') : '独自回家（或偶遇恰好来访的佳人）'}\n（请写出回到私宅后的私密互动与温馨/旖旎氛围）`, '🏠 回家看看');
    document.getElementById('hWard').onclick = () => askSheet(`【👗 私宅衣帽间 · 专属换装秀】\n地点：${home}私人衣帽间\n在场对象：${regulars.length ? regulars.join('、') : '今日同行的她'}\n（我挑选收藏的高定穿搭让她当面一件件试穿给我看；换装与展示时她会流露出怎样的羞意或风情互动？）`, '👗 私宅换装');
    const gVal = () => document.getElementById('hGuest') && document.getElementById('hGuest').value;
    const hh = document.getElementById('hHide'); if (hh) hh.onclick = () => { const g = gVal(); if (g) askSheet(`【🙈 私宅做客 · 藏猫猫偷情】地点：${home}｜受邀客人：${g}｜屋里另有藏在衣帽间/门后偷听的佳人：${regulars.filter(x => x !== g).join('、') || '持有备用钥匙的她'}\n（请写出极致紧张感与暗处成员按性格做出的大胆小动作）`, '🙈 藏猫猫偷情'); };
    const hs = document.getElementById('hShow'); if (hs) hs.onclick = () => { const g = gVal(); if (g) askSheet(`【🔥 私宅做客 · 多人齐聚修罗场】地点：${home}｜受邀客人：${g}｜在场其他佳人：${regulars.filter(x => x !== g).join('、') || '恰好拿着钥匙推门而入的她'}\n（请按各自人设写出争宠、暗中较劲与贴身拉扯的张力）`, '🔥 多人修罗场'); };
    $v.querySelectorAll('[data-keyg]').forEach(b => b.onclick = () => {
      const g = b.dataset.keyg;
      patchExt(vv => { const a = vv.zm_assets || { cars: [], houses: [], keys: {} }; const arr = a.keys[h.id] || []; const ix = arr.indexOf(g); if (ix >= 0) arr.splice(ix, 1); else arr.push(g); a.keys[h.id] = arr; vv.zm_assets = a; });
      render();
    });
  }

  /* ==================== 8. ⚙️ 更多中心 & 子页面（地图/娱乐城/日程/成就/钱包/资料/金手指/更新） ==================== */
  const bizTabs = [['ops', '📊 营业'], ['staff', '👩‍💼 排班'], ['menu', '🍽️ 招牌'], ['upgrade', '⬆️ 升级']];
  const bizMoney = n => '¥' + n.toLocaleString('en-US');
  const bizPct = n => Math.round(n * 100) + '%';
  const bizType = s => E.BIZ_TYPES.find(t => t.id === s.typeId);
  const bizLevel = s => E.BIZ_LEVELS[s.lv - 1];
  const bizArea = slot => E.MAP_DEF.find(a => a.id === slot.area).name;
  const bizButton = (key, value, label, disabled = false, primary = false) =>
    `<button type="button" class="btn ${primary ? 'main' : 'sub'} sm" data-${key}="${esc(value)}"${disabled ? ' disabled' : ''}>${esc(label)}</button>`;
  const bizBind = (key, fn) => $v.querySelectorAll('[data-' + key + ']').forEach(el => {
    el.onclick = () => { if (!el.disabled) fn(el.dataset[key]); };
  });
  function bizResult(result, message) {
    if (result.ok) render();
    const awards = (result.earned || []).map(id => E.ACHIEVEMENTS_DEF.find(a => a.id === id).name);
    toast(result.err || [message, ...awards.map(a => '🏆 ' + a)].filter(Boolean).join(' · '));
    return result.ok;
  }
  function gotoShops(keepBack) {
    Object.assign(UI, { nav: 'bag', view: 'bag', bagSeg: 'asset', estateFilt: 'shop', _keepHist: !!keepBack });
    render();
  }
  function gotoBiz(id) {
    Object.assign(UI, { view: 'biz', bizId: id, bizTab: 'ops', bizRenaming: false });
    render();
  }
  function bizOverview(st, shops) {
    const free = window.zmBizCanFreeStarter(st);
    const owned = shops.map(s => {
      const t = bizType(s), today = s.settledDays[st.calendarDate], p = window.zmBizCalcPreview(s, st);
      return `<article class="biz-card"><div class="biz-kicker">${t.icon} ${esc(t.name)} · Lv${s.lv}</div>
        <h3>${esc(s.name)}</h3><p>口碑 ${s.reputation} · ${today ? '✅ 今日已结' : '今日待营业'} · ${bizMoney(today || p.net)}${today ? ' 已入日报' : ' 预计净利'}</p>
        <div class="biz-crew">${s.staff.map(n => avHtml(n)).join('')}${esc(s.staff.join(' / ') || '尚未排班')}</div>
        ${bizButton('bizdetail', s.id, '🏪 进入经营台', false, true)}</article>`;
    }).join('');
    const available = shops.length >= E.BIZ_MAX_SHOPS ? [] : E.BIZ_SLOTS.filter(slot => !shops.some(s => s.slotId === slot.id));
    const tiles = available.map(slot => {
      const starter = free && slot.id === 'xinghan_main', waived = starter || st.钱包 === '∞';
      const locked = !cheatD().unlockAll && st.等级 < slot.reqLv;
      const poor = !waived && st.钱包 < slot.cost;
      const selected = slot.typeIds.includes(UI.bizTypeChoice) ? UI.bizTypeChoice :
        (starter && slot.typeIds.includes(st.开局商铺.typeId) ? st.开局商铺.typeId : slot.typeIds[0]);
      const choices = slot.typeIds.map(id => {
        const type = E.BIZ_TYPES.find(t => t.id === id);
        return `<button type="button" class="biz-choice" aria-pressed="${id === selected}" data-biztype="${id}"><b>${type.icon} ${esc(type.shortName)}</b><small>${esc(type.tagline)}</small></button>`;
      }).join('');
      return `<article class="biz-card ${starter ? 'biz-gift' : ''}"><div class="biz-kicker">${esc(bizArea(slot))} · 龙脉 Lv${slot.reqLv}</div>
        <h3>${starter ? '🎉 星汉街首店开张礼遇' : esc(slot.name)}</h3>
        ${slot.typeIds.length > 1 ? `<div class="biz-choices">${choices}</div>` : ''}
        <p>${esc(E.BIZ_TYPES.find(t => t.id === selected).desc)}</p>
        <label class="biz-name">自定义店名<input id="bizname-${slot.id}" value="${esc(UI.bizNames?.[slot.id] || '')}" placeholder="${esc(E.BIZ_TYPES.find(t => t.id === selected).name)}" maxlength="36"></label>
        ${bizButton('bizopen', slot.id, locked ? '🔒 龙脉 Lv' + slot.reqLv + ' · ' + bizMoney(slot.cost) :
          poor ? '余额不足 · ' + bizMoney(slot.cost) : waived ? '¥0 免费挂牌开业' : bizMoney(slot.cost) + ' 盘店开业', locked || poor, starter)}</article>`;
    });
    return '<section class="biz"><div class="vgh">🏪 名下商铺与商业版图</div>' +
      (free ? tiles.shift() || '' : '') + owned + tiles.join('') + '</section>';
  }
  function bindBizOverview(st) {
    UI.bizNames = UI.bizNames || {};
    for (const slot of E.BIZ_SLOTS) {
      const input = document.getElementById('bizname-' + slot.id);
      if (input) input.oninput = () => { UI.bizNames[slot.id] = input.value; };
    }
    bizBind('biztype', id => { UI.bizTypeChoice = id; render(); });
    bizBind('bizdetail', gotoBiz);
    bizBind('bizopen', id => {
      const slot = E.BIZ_SLOTS.find(x => x.id === id);
      const typeId = [UI.bizTypeChoice, st.开局商铺?.typeId, ...slot.typeIds].find(t => slot.typeIds.includes(t));
      const customName = document.getElementById('bizname-' + id)?.value || '';
      const r = window.zmBizOpenShop({ slotId: id, typeId, customName });
      if (r.ok) {
        delete UI.bizNames[id];
        Object.assign(UI, { view: 'biz', bizId: id, bizTab: 'ops', bizRenaming: false });
      }
      bizResult(r, '已挂牌开业');
    });
  }
  function bizTraitText(name, st, type) {
    const t = window.zmBizStaffTrait(name, st), parts = [];
    if (t.flowBonus) parts.push('客流 +' + bizPct(t.flowBonus));
    if (t.priceBonus) parts.push('客单 +' + bizPct(t.priceBonus));
    if (t.costCut) parts.push('成本率 −' + bizPct(t.costCut));
    if (t.repBonus) parts.push('口碑 +' + t.repBonus);
    if (t.tag === 'tech') parts.push('电玩 / 疗愈客流 +18%');
    if (t.isGuard) parts.push('镇场赏金');
    if (type.favTags.includes(t.tag)) parts.push('契合 +6%');
    return t.icon + ' ' + t.label + ' · ' + parts.join(' / ');
  }
  function bizDetailView(st) {
    const f = window.zmBizDailyFeed(UI.bizId), b = window.zmBiz();
    const s = b.shops.find(shop => shop.id === UI.bizId);
    if (!s || !f) return gotoShops();
    const t = bizType(s), lv = bizLevel(s), p = window.zmBizCalcPreview(s, st), day = st.calendarDate;
    const settled = s.settledDays[day], slot = E.BIZ_SLOTS.find(x => x.id === s.slotId);
    const heading = `<div class="biz-hero"><div class="biz-kicker">${t.icon} ${esc(t.name)} · ${esc(bizArea(slot))}</div>
      <div class="biz-title"><h2>${esc(s.name)}</h2>${bizButton('bizedit', '', '✏️ 改名')}</div>
      ${UI.bizRenaming ? `<label>新店名<input id="bizRename" maxlength="36" value="${esc(s.name)}"></label>${bizButton('bizrename', '', '保存店名')}` : ''}
      <p>Lv${s.lv} · ${lv.title}　口碑 ${s.reputation}/100</p><progress value="${s.reputation}" max="100" aria-label="商铺口碑"></progress>
      <p>累计营业 ${s.daysOpen} 天 · 累计净利 ${bizMoney(s.totalProfit)}</p>
      <div class="biz-weather">${p.wx.icon} ${esc(p.wx.name)} · 客流 ${p.wxMul >= 1 ? '+' : '−'}${bizPct(Math.abs(p.wxMul - 1))}</div>
      <div class="biz-actions">${bizButton('bizsettle', '', settled ? '✅ 今日已结（+' + bizMoney(settled) + '）' : '⚡ 快速营业结算（+' + bizMoney(p.net) + '）', !!settled, true)}
        ${bizButton('bizrp', 'scene', '🎬 进店实景营业')}</div></div>`;
    const tabs = `<div class="biz-tabs">${bizTabs.map(([key, label]) => `<button data-biztab="${key}" aria-pressed="${key === UI.bizTab}">${label}</button>`).join('')}</div>`;
    let content = '';
    const stock = [];
    if (UI.bizTab === 'staff') {
      const known = E.CHARS_DEF.map(c => c[0]).filter(n => st.角色[n]?.已认识 && !s.staff.includes(n));
      const affinity = n => Number(t.favTags.includes(window.zmBizStaffTrait(n, st).tag));
      known.sort((a, b) => affinity(b) - affinity(a));
      const row = (name, sub, action) => `<div class="biz-person">${avHtml(name)}<div><b>${esc(name)}</b><small>${esc(sub)}</small></div>${action}</div>`;
      content = `<section class="biz-card"><h3>当班工位 ${s.staff.length}/${lv.staffCap}</h3><p>营业结算时，每人每日首次当班好感 +1。</p>
        ${s.staff.map(n => row(n, bizTraitText(n, st, t), bizButton('bizstaff', n, '撤班'))).join('')}
        <details><summary>选择已认识的伙伴（${known.length}）</summary>
        ${known.length ? '<label>按名字筛选<input id="bizStaffSearch" type="search" autocomplete="off"></label>' : '<p>结识新的伙伴后，可以在这里邀请她当班。</p>'}
        <div id="bizStaffChoices">${known.map(n => {
          const other = b.shops.find(x => x.staff.includes(n));
          return row(n, bizTraitText(n, st, t), bizButton('bizstaff', n, other ? other.name + '当班' : '排班', !!other || s.staff.length >= lv.staffCap));
        }).join('')}</div></details></section>
        <section class="biz-card"><h3>今日顾客雷达</h3>${f.visitors.map((n, i) => row(n,
          (st.角色[n]?.已认识 ? '熟人常客' : '✨ 惊喜偶遇·未结识') + ' · ' + (i ? '看见橱窗里的招牌，推门来问今天还有没有位置。' : '在街口收好伞和手袋，想找个地方歇脚。'),
          bizButton('bizhost', n, f.hosted.includes(n) ? '今日已接待' : '☕ 亲自接待（进正文）', f.hosted.includes(n)))).join('')}</section>`;
    } else if (UI.bizTab === 'menu') {
      content = `<section class="biz-card"><h3>招牌项目 ${s.menus.length}/${lv.menuCap}</h3>${E.BIZ_MENUS.filter(m => m.typeId === s.typeId).map(m => {
        const own = s.menus.includes(m.id);
        return `<div class="biz-line"><b>${esc(m.name)}</b><p>${esc(m.desc)} · 营收 +${bizMoney(m.grossBonus)} · 口碑 +${m.repBonus}</p>
          ${bizButton('bizmenu', m.id, own ? '✓ 已推出' : 'Lv' + m.reqLv + ' 研发 · ' + bizMoney(m.cost), own || s.lv < m.reqLv)}</div>`;
      }).join('')}</section><section class="biz-card"><h3>镇店之宝展示柜 ${s.showcase.length}/${lv.showCap}</h3>
        ${s.showcase.map((item, i) => `<div class="biz-line">${esc(item.name)} · +${bizPct(window.zmBizShowBonus(item))} ${bizButton('bizremove', i, '撤下归囊')}</div>`).join('')}`;
      if (s.showcase.length < lv.showCap) {
        for (const [src, field] of [['gift', '背包'], ['odd', '奇物'], ['rp', '剧情物品']])
          for (const { item, label } of E.itemStacks(st[field])) stock.push({ name: item, label, src, field });
        content += stock.length ? `<label>从行囊陈列<select id="bizStock">${stock.map((it, i) => `<option value="${i}">${it.field} · ${esc(it.label)}</option>`).join('')}</select></label>
          ${bizButton('bizplace', '', '摆上柜台')}` : '<p>行囊里暂时没有可陈列的物品。</p>';
      }
      content += '</section>';
    } else if (UI.bizTab === 'upgrade') {
      content = `<section class="biz-card"><h3>装修与升级</h3>${E.BIZ_LEVELS.map(l => `<div class="biz-line"><b>Lv${l.lv} · ${l.title} ${s.lv === l.lv ? '（当前）' : ''}</b>
        <p>工位 ${l.staffCap} · 招牌 ${l.menuCap} · 陈列 ${l.showCap} · 净利上限 ${bizMoney(l.netCap)}</p>
        ${l.lv === 3 ? '<strong>💎 VIP 私密包厢 · 免费约会主场</strong>' : ''}${l.lv > 1 ? `<small>装修费 ${bizMoney(l.upCost)}</small>` : ''}</div>`).join('')}
        ${s.lv < 5 ? bizButton('bizupgrade', '', '装修至 Lv' + (s.lv + 1) + ' · ' + bizMoney(E.BIZ_LEVELS[s.lv].upCost), false, true) : '已完成全部装修'}</section>`;
    } else {
      const rows = [['基础 + 招牌', bizMoney(lv.baseGross) + ' + ' + bizMoney(p.menuBonus)], ['口碑系数', p.repMul.toFixed(3)],
        ['当班客流 / 客单', '+' + bizPct(p.staffFlow) + ' / +' + bizPct(p.staffPrice)], ['镇店陈列', '+' + bizPct(p.showBonus)],
        ['天气系数', p.wxMul.toFixed(2)], ['营业额', bizMoney(p.gross)], ['运营成本（' + bizPct(p.costRate) + '）', '−' + bizMoney(p.cost)],
        ['店务修正', (p.eventCash >= 0 ? '+' : '−') + bizMoney(Math.abs(p.eventCash))], ['预计净利', bizMoney(p.net)], ['单日封顶', bizMoney(p.netCap)], ['预计口碑变化', '+' + p.repDelta]];
      content = `<section class="biz-card"><h3>营业拆解</h3><dl>${rows.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl></section>
        <section class="biz-card"><div class="biz-kicker">今日店务</div><h3>${f.event.icon} ${esc(f.event.title)}</h3><p>${esc(f.event.desc)}</p>
        ${p.guardWin ? '<strong>🛡️ 镇场护卫压场加成 +¥600 · 口碑 +2</strong>' : ''}
        ${bizButton('bizrp', 'event', f.eventResolved ? '今日已处理' : '🎬 演这场店务事件', f.eventResolved)}</section>
        <section class="biz-card"><h3>近期营业日报</h3>${b.logs.filter(l => l.shopId === s.id).slice(0, 5).map(l =>
          `<p>${esc(l.day)} · ${esc(l.event)} · <b>+${bizMoney(l.net)}</b></p>`).join('') || '<p>首次营业后将在这里留下日报。</p>'}</section>`;
    }
    page('🏪 商铺经营台', esc(slot.name), '<div class="biz">' + heading + tabs + content + '</div>', { back: goBack });
    const search = document.getElementById('bizStaffSearch');
    if (search) search.oninput = () => {
      const query = search.value.trim().toLocaleLowerCase();
      document.getElementById('bizStaffChoices').querySelectorAll('.biz-person').forEach(row => {
        row.hidden = !row.querySelector('b').textContent.toLocaleLowerCase().includes(query);
      });
    };
    bizBind('biztab', key => { UI.bizTab = key; render(); });
    bizBind('bizedit', () => { UI.bizRenaming = !UI.bizRenaming; render(); });
    bizBind('bizrename', () => { const r = window.zmBizRename(s.id, document.getElementById('bizRename').value); if (r.ok) UI.bizRenaming = false; bizResult(r, '店名已更新'); });
    bizBind('bizsettle', () => bizResult(window.zmBizSettleDay(s.id), '今日营业已入账'));
    bizBind('bizupgrade', () => bizResult(window.zmBizUpgrade(s.id), '装修完成'));
    bizBind('bizstaff', n => bizResult(window.zmBizToggleStaff(s.id, n), '排班已更新'));
    bizBind('bizmenu', id => bizResult(window.zmBizUnlockMenu(s.id, id), '新招牌已推出'));
    bizBind('bizplace', () => { const it = stock[Number(document.getElementById('bizStock').value)]; if (it) bizResult(window.zmBizPlaceShowcase(s.id, it.name, it.src), '已陈列'); });
    bizBind('bizremove', i => bizResult(window.zmBizRemoveShowcase(s.id, Number(i), s.showcase[i]), '已归还行囊'));
    const scene = `我推开自己经营的「${s.name}」（${t.name}）的门。今天是${p.wx.name}，${s.staff.length ? s.staff.join('、') + '在店里帮忙' : '由我亲自看店'}。${f.visitors.join('和')}先后到访。`;
    const policy = '店内只接待守礼客人，遇到刁难由我或特勤当场处理。营业收支交由手机结算，正文勿重复记账。';
    bizBind('bizrp', mode => {
      const isEvent = mode === 'event';
      const eventCue = f.eventResolved ? '今天已经处理过「' + f.event.title + '」，从店里恢复日常后接着写。' : f.event.desc + f.event.rpHook;
      askSheet(scene + eventCue + policy, isEvent ? '🎬 今日店务' : '🎬 进店实景营业',
        isEvent ? () => bizResult(window.zmBizMarkEventResolved(s.id, day, f.event.id), '店务已记录') : null, true);
    });
    bizBind('bizhost', n => askSheet(scene + `我给${n}留出一个靠窗的位置，亲自过去招待她。` +
      (st.角色[n]?.已认识 ? '从我们上次聊天里的一件小事谈起。' : '从她进门的缘由写起，自然交换名字，初识后记录认识。') +
      (s.staff.length ? '当班的熟人若与她照面，可以有一点玩笑般的醋意。' : '') + policy,
      '☕ 亲自接待', () => bizResult(window.zmBizMarkHosted(s.id, n, day), '今日已接待'), true));
  }
  function moreView(st) {
    const shops = window.zmBiz().shops;
    const tm = window.__zmThemeMode ? window.__zmThemeMode() : 'auto';
    const clOn = (window.zmSmsCfg ? window.zmSmsCfg().charLink : true) !== false;
    const up = window.zmUpdateInfo ? window.zmUpdateInfo() : { ver: '3.9.1', build: '', hasPending: false, cachedVer: '' };
    const updSub = up.hasPending
      ? `✨ 新版 v${up.cachedVer || up.ver} 已下载 · 点此免刷新热应用`
      : `当前 v${up.ver}${up.build ? ' (' + up.build + ')' : ''} · 手动拉取最新版`;
    const activeCnt = activeRosterCount(st);
    const disCnt = Math.max(0, rosterCount - activeCnt);
    const rows = [
      ['roster', '角色池与世界书', disCnt ? `已启用 ${activeCnt}/${rosterCount} 位 · 已关闭 ${disCnt} 位（点此半路开关并同步世界书）` : `全部 ${rosterCount} 位角色已开启 · 按作品分组随时开关并同步世界书`],
      ['biz', '我的商铺', shops.length ? `已拥 ${shops.length}/3 家店 · ${shops.filter(s => !s.settledDays[st.calendarDate]).length} 家今日待营业` : (window.zmBizCanFreeStarter(st) ? '🎉 星汉首店待免费挂牌开业！' : '盘下星汉街铺面 · 排班经营与客流互动')],
      ['ach', '成就中心', E.ACHIEVEMENTS_DEF.length + '项隐藏成就与人民币赏金'],
      ['wallet', '钱包明细', '查看近期每一笔人民币收支流水'],
      ['me', '我的龙脉资料', 'Lv1～Lv5 完整权限阶梯与战绩统计'],
      ['smsset', 'AI 接口设置', '私聊 / 群聊 / 朋友圈 / 匿名论坛 / 商店与盲盒共用'],
      ['theme', '显示模式', '当前：' + ({ auto: '跟随系统', dark: '暗夜黑金', light: '樱粉浅色' }[tm] || tm)],
      ['charlink', '正文人名直达档案', clOn ? '已开启 · 轻点AI正文已结识角色名直达档案' : '已关闭 · 不给正文角色名加交互下划线'],
      ['backup', '存档备份与迁移', '好感自动备份 · 恢复进度 · 导出和导入手机数据'],
      ['update', '检查更新', updSub],
      ['cheat', '龙傲天金手指', '无限黑卡∞ · 一键满级Lv5 · 全员/全玩法解锁']
    ];
    const body = rows.map(([k, l, s]) => {
      const tc = MICO_TINT[k] || ['#fff0f5', '#ff5f8f', 'rgba(255,95,143,.16)', '#ff9ec0'];
      return `<button class="mrow" data-m="${k}"><i class="mico" style="--mc:${tc[0]};--mcf:${tc[1]};--mcd:${tc[2]};--mcfd:${tc[3]}">${SVG_IC[k] || '✨'}</i><span>${l}<small>${s}</small></span><b class="go">›</b></button>`;
    }).join('');
    page('⚙️ 更多功能', `综漫东京2077 · 龙脉终端 OS v${up.ver}`, body, { back: goBack });
    $v.querySelectorAll('[data-m]').forEach(b => b.onclick = () => {
      const k = b.dataset.m;
      if (k === 'theme') {
        const order = ['auto', 'dark', 'light'];
        const nx = order[(order.indexOf(tm) + 1) % 3];
        if (window.__zmSetTheme) window.__zmSetTheme(nx);
        return render();
      }
      if (k === 'charlink') {
        const next = !clOn;
        if (window.zmSmsSaveCfg) window.zmSmsSaveCfg({ charLink: next });
        if (window.zmDecorateLinks) window.zmDecorateLinks();
        toast(next ? '✨ 已开启正文人名轻点直达档案' : '已关闭正文人名交互标注');
        return render();
      }
      if (k === 'biz') return gotoShops(true);
      if (k === 'roster') { UI.rosterDraft = null; UI.view = 'roster'; return render(); }
      if (k === 'cal') return openCalendar();
      UI.view = k; render();
    });
  }

  /* ==================== 8.0 🎲 意外与战情中心（模块 C + 全局开关） ==================== */
  function twistView(st) {
    const cfg = getTwistCfg();
    const wx = E.getWeather(st.calendarDate, st.天气, st.时刻);
    const comps = (st.同行 && st.同行.length) ? st.同行 : [];
    const activeBounty = st.当前悬赏 && !st.当前悬赏.done ? st.当前悬赏 : null;
    const draft = UI.twistDraft;

    const drawOne = mode => {
      UI.twistDraft = E.rollTwist(st, {
        mode,
        targets: comps,
        place: st.地点,
        prem: !!(st.订单 && st.订单.prem),
        strictVenue: false,
        includeCombat: mode !== 'date',
        unlockAll: !!cheatD().unlockAllMenu,
        withDice: cfg.combatDice !== false,
        excludeId: draft ? draft.id : ''
      });
      UI.twistDraft._mode = mode;
      render();
    };

    const ctxBar = `<div class="tw-ctx">
      <span>📍 <b>${esc(st.地点 || '东京都心')}</b></span>
      <span>· ${wx ? `${wx.icon} ${esc(wx.name)}${wx.tempStr ? ' ' + esc(wx.tempStr) : ''}` : '🌤️ 晴'}</span>
      <span>· 👥 ${comps.length ? esc(comps.join('、')) : '独行'}</span>
      <button class="btn sub sm" id="twWxBtn" style="margin-left:auto">🎛️ 切天气</button>
    </div>`;

    const flavGrid = `<div class="gsec" style="margin-top:0">
      <h4>🎲 剧情加料器 · 随时来点意外 / 战斗 / 正经事</h4>
      <div class="note" style="margin:0 0 6px">自动结合当前地点、天气、同行女伴与防线阶段抽选突发事件，绝不涉及 NTR。</div>
      <div class="tw-grid">
        <button type="button" class="tw-btn act" data-tw="combat"><i>⚔️</i><div><b>突发遭遇战</b><small>空洞魔物 / 机兵 / 雇佣兵</small></div></button>
        <button type="button" class="tw-btn duty" data-tw="duty"><i>📋</i><div><b>紧急公干</b><small>稽查 / 护卫 / 仲裁 / 捉怪盗</small></div></button>
        <button type="button" class="tw-btn" data-tw="weather"><i>🌧️</i><div><b>变天 / 困住</b><small>骤雨共伞 / 停电 / 末班停运</small></div></button>
        <button type="button" class="tw-btn" data-tw="outfit"><i>👗</i><div><b>衣装小状况</b><small>断跟 / 拉链 / 洒饮（按防线）</small></div></button>
        <button type="button" class="tw-btn" data-tw="shuraba"><i>⚡</i><div><b>熟人修罗场</b><small>通讯录熟人撞见吃醋争宠</small></div></button>
        <button type="button" class="tw-btn" data-tw="aether"><i>🌌</i><div><b>龙脉奇遇</b><small>以太微潮 / 灵压 / 街头赌约</small></div></button>
      </div>
      <div class="chips" style="margin-top:6px">
        ${[['mix', '全类型混抽'], ['action', '仅战斗与公干'], ['date', '仅恋爱日常']].map(([k, lb]) => `<button type="button" class="chip ${UI.twistFilter === k ? 'on' : ''}" data-twf="${k}">${lb}</button>`).join('')}
      </div>
      <button class="btn main" id="twBlindBtn" style="width:100%;margin-top:4px">🎲 全随机命运盲抽</button>
    </div>`;

    const isActionDraft = draft && (draft.cat === 'combat' || draft.cat === 'duty');
    const draftCard = draft ? `<div class="tw-res ${isActionDraft ? 'action' : ''}">
      <div class="bn-hd">
        <span class="bn-tag ${draft.cat === 'combat' ? 'combat' : draft.cat === 'duty' ? 'duty' : 'daily'}">${draft.icon} ${esc(draft.catLabel)}</span>
        ${draft.rank ? `<span class="bn-loc">${esc(draft.rank)}级 · 建议赏金 ¥${fmtMoney(draft.reward)}</span>` : ''}
      </div>
      <div class="bn-ttl">${esc(draft.title)}</div>
      <div class="bn-desc" style="margin-bottom:6px">${esc(draft.desc)}</div>
      ${draft.dice ? `<div class="tw-dice"><b>🎲 行动命运骰 · ${esc(draft.dice.badge)}</b><br>${esc(draft.dice.desc)}</div>` : ''}
      ${isActionDraft && !activeBounty ? `<div class="chips" style="margin-top:8px">
        <button type="button" class="chip ${UI.twistBindBounty ? 'on' : ''}" id="twBindToggle">${UI.twistBindBounty ? '✅ 同时挂入进行中悬赏（打完领赏金）' : '⬜ 仅写入正文剧情（不挂悬赏）'}</button>
      </div>` : ''}
      <div class="ops" style="display:flex;gap:6px;margin-top:8px">
        <button class="btn sub" id="twReroll">🔄 换一条</button>
        ${isActionDraft && draft.dice ? '<button class="btn sub" id="twRedice">🎲 重掷骰子</button>' : ''}
        <button class="btn main" id="twSend" style="flex:1.4">${draft.cat === 'combat' ? '⚔️ 立刻开打进正文' : draft.cat === 'duty' ? '📋 立刻接手进正文' : '🚀 写入正文触发'}</button>
      </div>
    </div>` : '';

    const settingsCard = `<div class="gsec">
      <h4>⚙️ 意外与速报全局设置</h4>
      <div class="sec" style="margin-top:4px"><label>约会暗骰意外触发概率（STEP 8 默认值）</label>
        <div class="chips">${[[0, '关闭'], [25, '轻度 25%'], [50, '活跃 50%'], [100, '必出']].map(([r, lb]) => `<button type="button" class="chip ${cfg.dateRate === r ? 'on' : ''}" data-twrate="${r}">${lb}</button>`).join('')}</div>
      </div>
      <div class="sec" style="margin-top:6px"><label>约会暗骰风味倾向</label>
        <div class="chips">${[['mix', '🎭 综合（含偶发险情）'], ['date', '💞 纯约会日常'], ['action', '⚔️ 偏遇敌/特勤']].map(([fv, lb]) => `<button type="button" class="chip ${cfg.dateFlavor === fv ? 'on' : ''}" data-twflav="${fv}">${lb}</button>`).join('')}</div>
      </div>
      <div class="sec" style="margin-top:6px"><label>全城「东京突发速报」与战斗命运骰</label>
        <div class="chips">
          <button type="button" class="chip ${cfg.newsOn ? 'on' : ''}" id="twNewsOn">${cfg.newsOn ? '📡 首页速报：已开启' : '📡 首页速报：已关闭'}</button>
          <button type="button" class="chip ${cfg.combatDice ? 'on' : ''}" id="twDiceOn">${cfg.combatDice ? '🎲 战斗/公干命运骰：开' : '🎲 战斗/公干命运骰：关'}</button>
        </div>
        ${cfg.newsOn ? `<div class="chips" style="margin-top:4px">${[[2, '每2楼刷新'], [4, '每4楼刷新（推荐）'], [6, '每6楼刷新'], [10, '每10楼刷新']].map(([n, lb]) => `<button type="button" class="chip ${cfg.newsEvery === n ? 'on' : ''}" data-twev="${n}">${lb}</button>`).join('')}</div>` : ''}
      </div>
    </div>`;

    page('🎲 意外与战情中心', '动态天气 · 突发遭遇战 · 紧急公干 · 剧情加料', ctxBar + flavGrid + draftCard + settingsCard, {
      back: goBack
    });

    bindClick('twWxBtn', () => openWeatherSheet(st));
    $v.querySelectorAll('[data-tw]').forEach(b => b.onclick = () => drawOne(b.dataset.tw));
    $v.querySelectorAll('[data-twf]').forEach(b => b.onclick = () => { UI.twistFilter = b.dataset.twf; render(); });
    bindClick('twBlindBtn', () => drawOne(UI.twistFilter || 'mix'));
    bindClick('twReroll', () => drawOne((draft && draft._mode) || UI.twistFilter || 'mix'));
    bindClick('twRedice', () => {
      if (!UI.twistDraft) return;
      UI.twistDraft.dice = E.rollFateDice();
      render();
      toast('🎲 已重掷行动命运骰');
    });
    bindClick('twBindToggle', () => { UI.twistBindBounty = !UI.twistBindBounty; render(); });
    bindClick('twSend', () => {
      if (!draft) return;
      const head = draft.cat === 'combat'
        ? `【突发遭遇战·${draft.title}】`
        : draft.cat === 'duty'
          ? `【紧急公干·${draft.title}】`
          : `【突发插曲·${draft.title}】`;
      const wxLine = wx ? `当前环境：${st.地点 || '东京都心'}｜${wx.icon} ${wx.name}${wx.tempStr ? '（' + wx.tempStr + '）' : ''}` : `当前地点：${st.地点 || '东京都心'}`;
      const bindNow = isActionDraft && !activeBounty && UI.twistBindBounty;
      const lines = [
        head,
        wxLine,
        ...(comps.length ? [`在场同伴：${comps.join('、')}`] : []),
        `事件详情：${draft.desc}`,
        ...(draft.dice ? [`🎲 行动命运判定：${draft.dice.badge}（${draft.dice.desc}）`] : []),
        isActionDraft
          ? `（请围绕务实特勤与硬核实战节奏展开交锋、破局与同伴配合${bindNow ? `；已同步挂入进行中悬赏「${draft.title}」，解决并交差后请在<状态更新>写“悬赏完成：${draft.title}”` : ''}。绝不涉及NTR。）`
          : `（请严格贴合当前人物性格、好感与防线阶段自然演绎这场突发意外，绝不涉及NTR。）`
      ];
      askSheet(lines.join('\n'), `${draft.icon} 触发${draft.catLabel}`, () => {
        if (bindNow) {
          const clean = s => String(s == null ? '' : s).replace(/[｜|\r\n]+/g, '·').trim();
          const rk = draft.rank || (draft.cat === 'combat' ? 'A' : 'B');
          const rew = Number(draft.reward) || 3800;
          const xp = Number(draft.xp) || 32;
          const line = `悬赏接取：${clean(draft.title)}｜${rew}｜${clean(draft.desc)}｜${clean(st.地点 || '东京都心')}｜${clean(draft.client || '龙脉应急频道')}｜${rk}｜${clean(draft.catLabel)}｜${xp}｜twist`;
          window.zmLedger([line]);
          showStamp(draft.cat === 'combat' ? '⚔️ 突发迎战' : '📋 紧急出勤', true);
        } else {
          showStamp(`${draft.icon} 意外触发`, false);
        }
        UI.twistDraft = null;
      });
    });

    $v.querySelectorAll('[data-twrate]').forEach(b => b.onclick = () => { saveTwistCfg({ dateRate: +b.dataset.twrate }); render(); });
    $v.querySelectorAll('[data-twflav]').forEach(b => b.onclick = () => { saveTwistCfg({ dateFlavor: b.dataset.twflav }); render(); });
    $v.querySelectorAll('[data-twev]').forEach(b => b.onclick = () => { saveTwistCfg({ newsEvery: +b.dataset.twev }); render(); });
    bindClick('twNewsOn', () => { saveTwistCfg({ newsOn: !cfg.newsOn }); render(); });
    bindClick('twDiceOn', () => { saveTwistCfg({ combatDice: !cfg.combatDice }); render(); });
  }

  /* ===== 🗺️ 交互式东京地图（ZmMap 几何 + 头像 + 路线车程 + 打点） ===== */
  function meetPrompt(n) {
    const st = window.zmState(), c = st.角色[n] || {}, d = E.CHAR_MAP[n] || { series: '综漫', voice: '' };
    const area = charAreaInfo(n, c);
    return `【🗺️ 寻访偶遇 · ${n}】\n目的地：${c.位置 || area.name}\n寻访对象：${n}（《${d.series}》｜身份：${c.关系}｜阶位：${c.阶位}）\n性格印象：${d.voice}\n剧情方向：我今日动身前往「${c.位置 || area.name}」一带漫步巡访，机缘巧合下与 ${n} 初次相遇。请自然细腻地写出两人初见的氛围、她的第一反应与对纯血天朝来客的印象。\n（若两人正式搭话结识，请在正文末尾 <状态更新> 中写“认识+：${n}”，并更新当前地点。）`;
  }
  const hasMap = () => typeof ZmMap !== 'undefined';
  // 只在地图页请求图片，按资源记住本次会话里可用的镜像。切图或重绘不写 localStorage。
  const mapMirror = new Map();
  function loadMapImage(el) {
    const key = el.dataset.paint, svg = el.localName === 'image';
    const first = mapMirror.get(key) || 0;
    let attempts = 0;
    function loadNext() {
      if (!el.isConnected) return;
      if (attempts === ZM_MAP_ART.length) {
        if (!svg) el.hidden = true;
        return;
      }
      const idx = (first + attempts++) % ZM_MAP_ART.length;
      el.onload = () => {
        if (!el.isConnected) return;
        mapMirror.set(key, idx);
        el.classList.add('loaded');
        if (key === 'day' || key === 'night') syncMapDetails(el.ownerSVGElement);
      };
      el.onerror = loadNext;
      el.setAttribute(svg ? 'href' : 'src', ZM_MAP_ART[idx] + encodeURIComponent(key) + '.webp');
    }
    loadNext();
  }
  // 底图加载成功才叠加近景，离线时始终保留原来的矢量回退。
  function syncMapDetails(svg) {
    if (!svg || !svg.isConnected || UI.view !== 'map') return;
    const mode = UI.zmpLight || 'auto';
    const light = mode === 'auto' ? (document.documentElement.classList.contains('dk') ? 'night' : 'day') : mode;
    const base = svg.querySelector('[data-paint="' + light + '"]');
    const wanted = base && base.classList.contains('loaded') ? ZmMap.detailLayers(UI.zmpView) : [];
    const current = new Map();
    svg.querySelectorAll('[data-detail]').forEach(el => current.set(el.dataset.paint, el));
    for (const tile of wanted) {
      const key = tile.id + '-' + light;
      let el = current.get(key);
      if (!el) {
        el = document.createElementNS('http://www.w3.org/2000/svg', 'image');
        el.setAttribute('class', 'zmp-art ' + light);
        el.setAttribute('preserveAspectRatio', 'none');
        for (const attr of ['x','y','width','height']) el.setAttribute(attr, tile[attr]);
        el.dataset.detail = tile.id;
        el.dataset.paint = key;
        base.after(el);
        loadMapImage(el);
      }
      el.setAttribute('opacity', tile.opacity);
      current.delete(key);
    }
    current.forEach(el => el.remove());
  }
  if (typeof MutationObserver === 'function') {
    new MutationObserver(() => {
      if (UI.view === 'map' && (!UI.zmpLight || UI.zmpLight === 'auto')) syncMapDetails(document.getElementById('zmpSvg'));
    }).observe(document.documentElement, { attributes:true, attributeFilter:['class'] });
  }
  const mapTierCls = t => { t = String(t || ''); return t.includes('纯血') ? 'pure' : t.includes('四阶') ? 'four' : t.includes('金') ? 'gold' : t.includes('银') ? 'silver' : t.includes('灰') ? 'gray' : 'none'; };
  function mapCharPos(n, c) {
    const d = E.CHAR_MAP[n] || {};
    const loc = (c && c.位置) || d.loc || '';
    if (loc === d.loc) {
      for (const a of E.MAP_DEF) for (const s of a.subs) if ((s.chars || []).includes(n) && ZmMap.SUBS[s.id]) {
        const p = ZmMap.SUBS[s.id].p; return { area: a.id, sub: s.id, x: p[0], y: p[1], label: loc };
      }
    }
    return ZmMap.locate(loc);
  }
  function mapPlayerPos(st) {
    const s = String(st.地点 || '');
    const h = (E.HOUSES_DEF || []).find(x => x.id === s || (s && s.includes(x.id)));
    if (h && ZmMap.AREAS[h.area]) { const c = ZmMap.AREAS[h.area].c; return { area: h.area, sub: '', x: c[0], y: c[1] + 26, label: s }; }
    return ZmMap.locate(s);
  }
  function mapOwnedCars() {
    return assetD().cars.map(id => (E.CARS_DEF || []).find(c => c.id === id)).filter(Boolean);
  }
  function mapMarkers(st) {
    const L = UI.zmpLayers, out = [];
    const put = (loc, m) => { if (loc) out.push(Object.assign({ x: loc.x, y: loc.y, area: loc.area }, m)); };
    if (L.sched) (st.日程 || []).forEach((x, i) => { if (!x.done && x.place) put(ZmMap.locate(x.place), { key: 'sched:' + i, icon: '📅', cls: 'sched', title: `${x.day || ''} ${x.slot || ''} · ${x.who || ''}${x.what ? ' · ' + x.what : ''}`, place: x.place }); });
    if (L.bounty) {
      const cur = st.当前悬赏 && !st.当前悬赏.done ? st.当前悬赏 : null;
      if (cur) put(ZmMap.locate(cur.place), { key: 'bounty:cur', icon: '🎯', cls: 'bounty on', title: '进行中 · ' + cur.title, place: cur.place });
      (st.悬赏 || []).forEach((q, i) => { if (!q.done && q.status === 'open' && (!cur || q.title !== cur.title)) put(ZmMap.locate(q.place), { key: 'bounty:s' + i, icon: '📜', cls: 'bounty', title: '剧情悬赏 · ' + q.title, place: q.place }); });
      (ensureDailyBounties(st, false).items || []).forEach((q, i) => { if (!q.used && (!cur || q.title !== cur.title)) put(ZmMap.locate(q.place), { key: 'bounty:b' + i, icon: '🎯', cls: 'bounty', title: '悬赏板 · ' + q.title, place: q.place }); });
    }
    if (L.house) {
      const own = assetD().houses;
      (E.HOUSES_DEF || []).forEach(h => {
        const A = ZmMap.AREAS[h.area]; if (!A) return;
        const mine = own.includes(h.id);
        out.push({ x: A.c[0], y: A.c[1] + 26, area: h.area, key: (mine ? 'house:' : 'sale:') + h.id, icon: h.icon || '🏠', cls: mine ? 'house' : 'sale', title: (mine ? '我的私宅 · ' : '在售 · ') + h.id, place: h.id });
      });
    }
    const groups = {};
    out.forEach(m => { const k = m.x + ',' + m.y; (groups[k] = groups[k] || []).push(m); });
    Object.values(groups).forEach(g => { const off = ZmMap.spread(g.length + 1, 24); g.forEach((m, i) => { m.dx = off[i + 1][0]; m.dy = off[i + 1][1]; }); });
    return out;
  }
  function mapDepartText(st, dest, mode) {
    const who = (st.同行 || []).length ? st.同行.join('、') : '独自一人';
    if (!mode) return `我动身前往「${dest}」。\n同行：${who}\n（请在正文末尾 <状态更新> 中更新当前地点。）`;
    const fare = mode.fare > 0 ? `（¥${mode.fare}）` : '';
    const pay = mode.fare > 0 ? `，并在 <状态更新> 中写“钱包：-${mode.fare}”结算车费` : '';
    return `【🚗 前往 · ${dest}】\n出发：${st.地点 || '当前位置'}\n方式：${mode.label}约 ${mode.min} 分钟${fare}｜路程约 ${mode.km} km\n同行：${who}\n请描写沿途的东京街景与抵达「${dest}」后的场景，并在正文末尾 <状态更新> 中把当前地点更新为「${dest}」${pay}。`;
  }

  function mapView(st) {
    const back = { back: goBack };
    if (!hasMap()) { UI.view = 'home'; UI.nav = 'home'; render(); return; }
    if (!UI.zmpView) UI.zmpView = { x: 0, y: 0, w: 1000 };
    const me = mapPlayerPos(st);
    const sel = ZmMap.AREAS[UI.zmpSel] ? UI.zmpSel : '';
    const areaDef = id => E.MAP_DEF.find(a => a.id === id);
    const filt = UI.zmpFilt;
    const roster = E.CHARS_DEF.map(x => x[0]).filter(n => !!st.角色[n]).map(n => ({ n, c: st.角色[n] || {} })).map(o => Object.assign(o, { pos: mapCharPos(o.n, o.c) }));
    const shown = roster.filter(o => o.pos && (filt !== 'known' || o.c.已认识) && (filt !== 'near' || !me || o.pos.area === me.area));
    const companions = st.同行 || [];
    const avatars = [], counts = {};
    const focusArea = UI.zmpView.w < 610 ? sel : '';
    shown.forEach(o => {
      counts[o.pos.area] = (counts[o.pos.area] || 0) + 1;
      if (!UI.zmpLayers.char || o.pos.area !== focusArea) return;
      avatars.push({ n: o.n, x: o.pos.x, y: o.pos.y, sub: o.pos.sub ? o.pos.area + '|' + o.pos.sub : '', known: !!o.c.已认识, tier: mapTierCls(o.c.阶位), color: colOf(o.n), img: o.c.已认识 ? characterImageUrl(o.n, 0, false) : '', focus: companions.includes(o.n) || UI.zmpFocus === o.n });
    });
    const bubbles = UI.zmpLayers.char ? Object.keys(counts).filter(id => id !== focusArea).map(id => ({ area: id, n: counts[id], x: ZmMap.AREAS[id].c[0], y: ZmMap.AREAS[id].c[1] + 4 })) : [];
    const markers = mapMarkers(st);
    const dest = UI.zmpDest ? ZmMap.locate(UI.zmpDest) : null;
    const route = me && dest ? ZmMap.routePts(me, dest) : null;
    if (UI._zmpAsp) UI.zmpView = ZmMap.clampView(UI.zmpView, UI._zmpAsp);
    const landmark = a => '<img class="zmp-stamp" data-paint="' + esc(a.id) + '" alt="">';
    const svgHtml = ZmMap.svg({ view: UI.zmpView, aspect: UI._zmpAsp || 1.2, px: UI.zmpView.w / (UI._zmpWpx || 360), mapDef: E.MAP_DEF, sel, showSubs: sel || (UI.zmpView.w <= 520), me, avatars, bubbles, markers, route });

    const chip = (attr, k, label, on) => `<button aria-pressed="${!!on}" class="chip ${on ? 'on' : ''}" data-${attr}="${k}">${label}</button>`;
    const filters = `<div class="zmp-bar"><div role="group" aria-label="角色筛选">${[['all','全部'],['known','已认识'],['near','同区']].map(([k,l]) => chip('zf',k,l,filt===k)).join('')}</div><div role="group" aria-label="地图图层">${[['char','人物'],['sched','日程'],['bounty','悬赏'],['house','房产']].map(([k,l]) => chip('zl',k,l,UI.zmpLayers[k])).join('')}</div></div>`;
    const wrap = `<div class="zmp-wrap${UI.zmpScenic ? ' scenic' : ''}" id="zmpWrap">${svgHtml}
      <div class="zmp-legend">${sel ? landmark(areaDef(sel)) + esc(ZmMap.AREAS[sel].short) : '<span class="zmp-tokyo">東京</span> <span class="zmp-year">2077</span>'}</div>
      <button id="zmpScenic" type="button" aria-pressed="${!!UI.zmpScenic}">${UI.zmpScenic ? '显示标注' : '赏景'}</button>
      <svg class="zmp-compass" viewBox="-20 -20 40 40" aria-hidden="true"><circle r="17"/><path class="cn" d="M0,-14 L5,0 L0,3 L-5,0Z"/><path class="cs" d="M0,14 L5,0 L0,3 L-5,0Z"/></svg>
      <div class="zmp-zoom"><button data-zz="in" title="放大">＋</button><button data-zz="out" title="缩小">－</button><button data-zz="reset" title="全图">⤢</button></div></div>`;

    let panel = '';
    if (UI.zmpDest) {
      const opts = me && dest ? ZmMap.eta(me, dest, mapOwnedCars()) : [];
      let mode = opts.find(o => o.key === UI.zmpMode && o.ok) || ZmMap.fastest(opts);
      if (mode) UI.zmpMode = mode.key;
      panel += `<div class="gsec zmp-panel"><div class="zmp-hd"><span>🧭</span><b>前往「${esc(UI.zmpDest)}」</b><button class="icon-btn" id="zmpCancel">✕</button></div>
        <div class="note" style="margin:0">出发：${esc(st.地点 || '未知')}${!me ? '（当前位置不明，按默认路线估算不可用）' : ''}${!dest ? '<br>目的地未能在地图上定位，将直接发送前往指令。' : ''}</div>
        ${opts.length ? `<div class="zmp-eta">${opts.map(o => `<button data-zeta="${esc(o.key)}" class="${mode && mode.key === o.key ? 'on' : ''}" ${o.ok ? '' : 'disabled'}><span>${esc(o.icon)}</span><b>${esc(o.label)}</b><small>${o.ok ? `约 ${o.min} 分钟${o.fare ? ' · ¥' + o.fare : (o.own ? ' · 自有' : ' · 免费')}` : esc(o.why)}</small></button>`).join('')}</div>` : ''}
        <button class="btn main" id="zmpGo">🚀 出发${mode ? ` · ${esc(mode.label)} ${mode.min} 分钟` : ''}</button></div>`;
    }
    if (sel) {
      const a = areaDef(sel);
      const inArea = shown.filter(o => o.pos.area === sel).sort((x, y) => (y.c.已认识 ? 1 : 0) - (x.c.已认识 ? 1 : 0) || (y.c.好感 || 0) - (x.c.好感 || 0));
      panel += `<div class="gsec zmp-panel"><div class="zmp-hd">${landmark(a)}<b>${esc(a.name)}</b><button class="btn sub sm" data-zarea="">全图</button></div>
        <div class="note" style="margin:0 0 6px">${esc(a.desc)}</div>
        ${a.subs.map(s => { const here = inArea.filter(o => o.pos.sub === s.id); return `<div class="pl"><div class="t"><span>${esc(s.name)}${here.length ? ` <small>👥${here.length}</small>` : ''}</span><button class="btn main sm" data-zgo="${esc(a.name)}·${esc(s.name)}">🧭 前往</button></div><div class="dd">${esc(s.desc)}</div></div>`; }).join('')}
        <h4 style="margin-top:8px">👥 在这一带的她们（${inArea.length}）</h4>
        <div class="zmp-avs">${inArea.map(o => `<button data-zchar="${esc(o.n)}" class="${o.c.已认识 ? '' : 'unk'}">${avHtml(o.n)}<span>${o.c.已认识 ? esc(o.n) : '？' + esc(o.n)}</span></button>`).join('') || '<div class="empty">当前筛选下没有人在这里</div>'}</div></div>`;
    } else {
      panel += `<div class="gsec zmp-panel"><h4>七大城区</h4><div class="zmp-list">${E.MAP_DEF.map(a => `<div class="rowi">${landmark(a)}<span><b>${esc(a.name)}</b> <small> · ${counts[a.id] || 0}人${me && me.area === a.id ? ' · 你在这里' : ''}</small></span><button class="btn sub sm" data-zarea="${a.id}">查看</button></div>`).join('')}</div></div>`;
    }
    const pins = markers.filter(m => !m.key.startsWith('sale:'));
    if (pins.length) panel += `<div class="gsec zmp-panel"><h4>📌 地图打点</h4><div class="zmp-list">${pins.map(m => `<div class="rowi"><span>${esc(m.icon)} ${esc(m.title)}<br><small>${esc(m.place)}</small></span><button class="btn sub sm" data-zmk="${esc(m.key)}">查看</button></div>`).join('')}</div></div>`;

    const lighting = UI.zmpLight || 'auto';
    const lightingText = { auto: '随主题', day: '白昼', night: '夜景' };
    const lightButton = '<button id="zmpLight" class="btn sub sm" aria-label="切换地图昼夜">' + lightingText[lighting] + '</button>';
    page('东京全图', '当前位置 · ' + esc(st.地点 || '未知'), filters + wrap + panel, { ...back, right:lightButton });
    const mapBox = document.getElementById('zmpWrap');
    if (mapBox) mapBox.dataset.light = lighting;
    bindClick('zmpLight', () => {
      const dark = document.documentElement.classList.contains('dk');
      const sequence = dark ? ['auto','day','night'] : ['auto','night','day'];
      UI.zmpLight = sequence[(sequence.indexOf(lighting)+1)%3];
      render();
    });
    $v.querySelectorAll('[data-paint]').forEach(loadMapImage);
    bindClick('zmpScenic', () => { UI.zmpScenic = !UI.zmpScenic; render(); });

    const swallow = () => Date.now() - (UI._zmpSwallow || 0) < 350;
    const selArea = id => { UI.zmpScenic = false; UI.zmpSel = ZmMap.AREAS[id] ? id : ''; UI.zmpView = UI.zmpSel ? ZmMap.areaView(id) : { x: 0, y: 0, w: 1000 }; render(); };
    $v.querySelectorAll('[data-zf]').forEach(b => b.onclick = () => { UI.zmpScenic = false; UI.zmpFilt = b.dataset.zf; render(); });
    $v.querySelectorAll('[data-zl]').forEach(b => b.onclick = () => { UI.zmpScenic = false; UI.zmpLayers[b.dataset.zl] = !UI.zmpLayers[b.dataset.zl]; render(); });
    $v.querySelectorAll('[data-zarea]').forEach(b => b.onclick = () => { if (!swallow()) selArea(b.dataset.zarea); });
    $v.querySelectorAll('[data-zbub]').forEach(b => b.onclick = e => { e.stopPropagation(); if (!swallow()) selArea(b.dataset.zbub); });
    $v.querySelectorAll('[data-zsub]').forEach(b => b.onclick = () => {
      if (swallow()) return;
      const [aid, sid] = b.dataset.zsub.split('|'); const a = areaDef(aid), s = a && a.subs.find(x => x.id === sid);
      if (!s) return;
      UI.zmpSel = aid; UI.zmpDest = a.name + '·' + s.name; UI.zmpMode = ''; render();
    });
    $v.querySelectorAll('[data-zgo]').forEach(b => b.onclick = () => { UI.zmpScenic = false; UI.zmpDest = b.dataset.zgo; UI.zmpMode = ''; render(); try { $v.scrollTop = 0; } catch (e) { } });
    $v.querySelectorAll('[data-zeta]').forEach(b => b.onclick = () => { UI.zmpMode = b.dataset.zeta; render(); });
    $v.querySelectorAll('[data-zchar]').forEach(b => b.onclick = () => {
      if (swallow()) return;
      const n = b.dataset.zchar, c = st.角色[n];
      if (!c) return;
      if (c.已认识) { UI.girl = n; UI.view = 'girl'; render(); }
      else askSheet(meetPrompt(n), `🗺️ 前往偶遇 ${n}`);
    });
    $v.querySelectorAll('[data-zmk]').forEach(b => b.onclick = () => {
      if (swallow()) return;
      const k = b.dataset.zmk, id = k.slice(k.indexOf(':') + 1);
      if (k.startsWith('sched:')) openCalendar();
      else if (k.startsWith('bounty:')) { UI.view = 'home'; UI.nav = 'home'; render(); }
      else if (k.startsWith('house:')) { UI.houseId = id; UI.view = 'house'; render(); }
      else if (k.startsWith('sale:')) { UI._keepHist = true; UI.nav = 'bag'; UI.view = 'bag'; UI.bagSeg = 'asset'; UI.estateFilt = 'house'; render(); }
    });
    $v.querySelectorAll('[data-zz]').forEach(b => b.onclick = () => {
      const v = UI.zmpView, z = b.dataset.zz;
      if (z === 'reset') { UI.zmpScenic = false; UI.zmpSel = ''; UI.zmpView = { x: 0, y: 0, w: 1000 }; }
      else { const f = z === 'in' ? 1 / 1.4 : 1.4, nw = ZmMap.clampView({ x: 0, y: 0, w: v.w * f }, UI._zmpAsp).w; UI.zmpView = ZmMap.clampView({ x: v.x + (v.w - nw) / 2, y: v.y + (v.w - nw) / 2, w: nw }, UI._zmpAsp); }
      render();
    });
    bindClick('zmpCancel', () => { UI.zmpDest = ''; UI.zmpMode = ''; render(); });
    bindClick('zmpGo', () => {
      const opts = me && dest ? ZmMap.eta(me, dest, mapOwnedCars()) : [];
      const mode = opts.find(o => o.key === UI.zmpMode && o.ok) || ZmMap.fastest(opts);
      const target = UI.zmpDest;
      askSheet(mapDepartText(st, target, mode), '🚀 前往地点', () => { UI.zmpDest = ''; UI.zmpMode = ''; render(); });
    });
    bindMapGestures();
  }

  // 拖动 / 双指 / 滚轮缩放：直接改 viewBox，手势结束且缩放改变时才重渲染一次。
  function bindMapGestures() {
    const wrap = document.getElementById('zmpWrap'), svgEl = document.getElementById('zmpSvg');
    if (!wrap || !svgEl || typeof wrap.addEventListener !== 'function' || typeof svgEl.setAttribute !== 'function') return;
    const W = wrap.clientWidth || 360, H = wrap.clientHeight || 400;
    const asp = H / W, first = !UI._zmpWpx || Math.abs((UI._zmpAsp || 0) - asp) > 0.01 || Math.abs(UI._zmpWpx - W) > 2;
    UI._zmpWpx = W; UI._zmpAsp = asp;
    if (first) { setTimeout(() => { if (UI.view === 'map') render(); }, 0); return; }
    let detailTimer;
    const apply = () => {
      svgEl.setAttribute('viewBox', ZmMap.viewBox(UI.zmpView, asp));
      clearTimeout(detailTimer);
      detailTimer = setTimeout(() => syncMapDetails(svgEl), 90);
    };
    const renderedW = UI.zmpView.w;
    const rect = () => (wrap.getBoundingClientRect ? wrap.getBoundingClientRect() : { left: 0, top: 0, width: W, height: H });
    const zoomAt = (f, cx, cy) => {
      const r = rect(), v = UI.zmpView, fx = (cx - r.left) / r.width, fy = (cy - r.top) / r.height;
      const mx = v.x + fx * v.w, my = v.y + v.w * (0.5 - asp / 2 + fy * asp);
      const nw = ZmMap.clampView({ x: 0, y: 0, w: v.w * f }, asp).w;
      UI.zmpView = ZmMap.clampView({ x: mx - fx * nw, y: my - nw * (0.5 - asp / 2 + fy * asp), w: nw }, asp);
      apply();
    };
    const pan = (dx, dy) => { const r = rect(), k = UI.zmpView.w / r.width; UI.zmpView = ZmMap.clampView({ x: UI.zmpView.x - dx * k, y: UI.zmpView.y - dy * k, w: UI.zmpView.w }, asp); apply(); };
    const pts = new Map(); let moved = 0, last = null, lastDist = 0;
    const centroid = () => { const a = [...pts.values()]; return { x: a.reduce((s, p) => s + p.x, 0) / a.length, y: a.reduce((s, p) => s + p.y, 0) / a.length }; };
    const spanOf = () => { const a = [...pts.values()]; return a.length > 1 ? Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y) : 0; };
    const down = (id, x, y) => { pts.set(id, { x, y }); last = centroid(); lastDist = spanOf(); if (pts.size === 1) moved = 0; };
    const move = (id, x, y) => {
      if (!pts.has(id)) return;
      pts.set(id, { x, y });
      const c = centroid();
      moved += Math.hypot(c.x - last.x, c.y - last.y);
      if (moved > 6) wrap.classList.add('drag');
      pan(c.x - last.x, c.y - last.y);
      const d = spanOf();
      if (pts.size > 1 && lastDist > 0 && d > 0) { zoomAt(lastDist / d, c.x, c.y); moved += 7; }
      last = c; lastDist = d;
    };
    const up = id => {
      if (!pts.delete(id)) return;
      if (pts.size) { last = centroid(); lastDist = spanOf(); return; }
      wrap.classList.remove('drag');
      if (moved > 6) UI._zmpSwallow = Date.now();
      if (Math.abs(UI.zmpView.w - renderedW) > 1) setTimeout(() => { if (UI.view === 'map') render(); }, 0);
    };
    if (typeof window.PointerEvent === 'function') {
      wrap.addEventListener('pointerdown', e => down(e.pointerId, e.clientX, e.clientY));
      wrap.addEventListener('pointermove', e => { if (pts.has(e.pointerId)) { e.preventDefault(); move(e.pointerId, e.clientX, e.clientY); } });
      ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => wrap.addEventListener(t, e => up(e.pointerId)));
    } else {
      const each = (e, fn) => { for (const t of Array.from(e.changedTouches || [])) fn(t.identifier, t.clientX, t.clientY); };
      wrap.addEventListener('touchstart', e => each(e, down), { passive: true });
      wrap.addEventListener('touchmove', e => { e.preventDefault(); each(e, move); }, { passive: false });
      wrap.addEventListener('touchend', e => each(e, id => up(id)));
      wrap.addEventListener('touchcancel', e => each(e, id => up(id)));
      wrap.addEventListener('mousedown', e => down('m', e.clientX, e.clientY));
      wrap.addEventListener('mousemove', e => move('m', e.clientX, e.clientY));
      ['mouseup', 'mouseleave'].forEach(t => wrap.addEventListener(t, () => up('m')));
    }
    let wheelT = 0;
    wrap.addEventListener('wheel', e => {
      e.preventDefault(); zoomAt(e.deltaY > 0 ? 1.15 : 1 / 1.15, e.clientX, e.clientY);
      clearTimeout(wheelT); wheelT = setTimeout(() => { if (UI.view === 'map') render(); }, 260);
    }, { passive: false });
  }

  /* 🎰 娱乐城 & 鸣神大社抽签（斗地主/21点独立牌桌 + 4款带完整物理/动效小游戏，兼容 no-anim 极简模式） */
  const salonBets = [50, 200, 500, 1500];
  const ddzBets = [10, 30, 100, 300];
  let activeTable = null, activeTableKey = '';
  function salonAreaOf(loc) {
    const s = String(loc || '');
    if (!s) return '';
    const house = (E.HOUSES_DEF || []).find(h => h.id === s);
    const t = house ? house.district : s;
    if (/学园|校园|研讨会|学生会|三一|高中部/.test(t)) return '天枢联合学园';
    if (/星汉|不夜城|沙龙|歌剧院|大剧院|秋叶原|绯月|暗巷/.test(t)) return '星汉不夜城';
    if (/镇抚司|对空六课|六分街|治安局|云岿山/.test(t)) return '镇抚司';
    if (/灵山|鸣神|神社|圣域|白鹭|静竹/.test(t)) return '灵山圣域';
    if (/港区|重樱|东京湾|海港|军港|督察馆|天守/.test(t)) return '港区';
    if (/罗德岛|研究所|实验室|制药/.test(t)) return '罗德岛';
    if (/天朝特区|群玉阁|月海亭|瑝珑|令尹/.test(t)) return '天朝特区';
    return t.split(/[·\/]/)[0];
  }
  function salonSlotBucket(moment) {
    const b = E.slotBucket ? E.slotBucket(moment) : '';
    if (b) return b;
    const m = String(moment || '').match(/(\d{1,2})\s*[:：]/);
    if (!m) return '下午';
    const h = Number(m[1]);
    if (h < 6 || h >= 23) return '深夜';
    if (h < 12) return '上午';
    if (h < 14) return '中午';
    if (h < 17) return '下午';
    if (h < 19) return '傍晚';
    return '晚上';
  }
  function salonBusyForArea(area, bucket) {
    const map = {
      天枢联合学园: { 上午: '上午课程中', 深夜: '深夜宵禁休息' },
      星汉不夜城: { 上午: '上午补觉休整' },
      镇抚司: { 上午: '上午执勤巡检', 下午: '下午处理公干' },
      天朝特区: { 上午: '上午处理政务', 下午: '下午公务会议', 深夜: '深夜休息中' },
      港区: { 上午: '上午港区巡防', 深夜: '深夜歇息中' },
      罗德岛: { 上午: '上午实验排班', 下午: '下午科研值守' },
      灵山圣域: { 上午: '上午晨课修行', 深夜: '深夜清修休息' }
    };
    return (map[area] && map[area][bucket]) || '';
  }
  function salonContext() {
    const st = window.zmState();
    const ch = cheatD();
    const place = st.地点 || '天枢联合学园·天朝国际部';
    const moment = st.时刻 || '下午 15:30';
    return {
      place,
      area: salonAreaOf(place),
      moment,
      bucket: salonSlotBucket(moment),
      companions: Array.isArray(st.同行) ? st.同行.slice() : [],
      bypass: !!ch.unlockAll
    };
  }
  function salonRoster() {
    const st = window.zmState();
    const ctx = salonContext();
    const chars = st.角色 || {};
    const compSet = new Set(ctx.companions);
    const today = st.calendarDate || '';
    const busySched = new Set();
    (st.日程 || []).forEach(x => {
      if (!x || x.done || !x.who) return;
      if (today && x.day !== today) return;
      const xb = E.slotBucket ? E.slotBucket(x.slot) : '';
      if (xb && ctx.bucket && xb !== ctx.bucket) return;
      if (x.place && salonAreaOf(x.place) === ctx.area) return;
      busySched.add(x.who);
    });
    return Object.values(E.CHARS).map(c => {
      const cs = chars[c.name] || {};
      const location = cs.位置 || c.loc || '';
      const area = salonAreaOf(location);
      const known = !!cs.已认识;
      const favor = Number(cs.好感 || 0);
      const attendant = !!cs.学伴;
      const companion = compSet.has(c.name);
      const sameArea = !!ctx.area && area === ctx.area;
      const busyReason = busySched.has(c.name) ? '另有日程安排' : salonBusyForArea(area, ctx.bucket);
      let available = false, mode = 'locked', badge = '未结识', reason = '尚未结识，请先在剧情中相遇', priority = 90;
      if (companion) {
        available = true; mode = 'companion'; badge = '同行中'; reason = '正在你身边同行'; priority = 0;
      } else if (known && sameArea) {
        if (!busyReason) {
          available = true; mode = 'nearby'; badge = '同区空闲'; reason = '就在附近且空闲'; priority = 10;
        } else if (favor >= 50 || attendant) {
          available = true; mode = 'sneak'; badge = attendant ? '学伴抽空' : '抽空赴约'; reason = '为你从' + busyReason + '抽空赶来'; priority = 15;
        } else if (ctx.bypass) {
          available = true; mode = 'cheat'; badge = '金手指放行'; reason = '金手指已放行'; priority = 35;
        } else {
          badge = '忙碌'; reason = busyReason + '（好感≥50或学伴可抽空）'; priority = 60;
        }
      } else if (known) {
        if (attendant) {
          available = true; mode = busyReason ? 'sneak' : 'invite'; badge = busyReason ? '学伴抽空' : '学伴随约';
          reason = busyReason ? ('专属学伴为你从' + busyReason + '抽空赶来') : '专属学伴随时可约'; priority = 20;
        } else if (favor >= 50) {
          available = true; mode = busyReason ? 'sneak' : 'invite'; badge = busyReason ? '抽空赴约' : '跨区邀约';
          reason = busyReason ? ('为你从' + busyReason + '抽空赶来') : '可电话约来同桌'; priority = 22;
        } else if (favor >= 20) {
          if (!busyReason) {
            available = true; mode = 'invite'; badge = '跨区邀约'; reason = '已结识且空闲，可电话约来'; priority = 25;
          } else if (ctx.bypass) {
            available = true; mode = 'cheat'; badge = '金手指放行'; reason = '金手指已放行'; priority = 35;
          } else {
            badge = '忙碌'; reason = busyReason + '（好感≥50可抽空）'; priority = 65;
          }
        } else if (ctx.bypass) {
          available = true; mode = 'cheat'; badge = '金手指放行'; reason = '金手指已放行'; priority = 35;
        } else {
          badge = '好感不足'; reason = '跨区邀约需好感≥20（当前' + favor + '）'; priority = 70;
        }
      } else if (ctx.bypass) {
        available = true; mode = 'cheat'; badge = '金手指放行'; reason = '金手指已放行'; priority = 40;
      }
      return {
        name: c.name, series: c.series, location, area, voice: c.voice,
        known, favor, attendant, companion, sameArea, busyReason,
        available, mode, badge, reason, priority
      };
    });
  }
  function openTable(mount, key, save, tableStakes) {
    if (activeTable) return activeTable.resume();
    activeTableKey = UI.view;
    const host = document.createElement('div');
    $v.replaceChildren(host);
    $v.scrollTop = 0;
    activeTable = mount(host, {
      portrait: n => characterImgTag(n, true),
      escape: esc,
      stakes: tableStakes || salonBets,
      load: () => extV()[key] || '',
      save,
      capInfo: () => (window.zmSalonCapInfo ? window.zmSalonCapInfo() : null),
      roster: salonRoster,
      context: salonContext,
      storyTrigger: (text, title) => askSheet(text, title),
      back: goBack
    });
  }
  function ddzView() {
    openTable(mountDdz, 'zm_ddz', window.zmSaveDdz, ddzBets);
  }
  function bjView() {
    openTable(mountBj, 'zm_bj', window.zmSaveBj, salonBets);
  }
  function gomokuView() { openTable(mountGomoku, 'zm_gomoku', window.zmSaveGomoku, [0,50,200,500,1000]); }
  function holdemView() { openTable(mountHoldem, 'zm_holdem', window.zmSaveHoldem, [20,50,150,500]); }
  function oldmaidView() { openTable(mountOldmaid, 'zm_oldmaid', window.zmSaveOldmaid, [50,150,400,1000]); }

  const SG_SYMS = ['🍒', '🍋', '🔔', '💎', '🐉'];
  const SG_PIP_MAP = { 1: [4], 2: [2, 6], 3: [2, 4, 6], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8] };
  const SG_ROU_STEP = 360 / 37;
  const SG_ROU_BG = 'conic-gradient(' + Array.from({ length: 37 }, (_, i) => {
    const c = i === 0 ? '#16a34a' : (i % 2 === 1 ? '#cf2935' : '#1b1d23');
    return `${c} ${(i * SG_ROU_STEP).toFixed(3)}deg ${((i + 1) * SG_ROU_STEP).toFixed(3)}deg`;
  }).join(',') + ')';
  let sgTimers = [], sgIntervals = [], sgPending = null, sgSeq = 0, sgFlushing = false, sgDidRender = false;

  function sgClearTimers() {
    sgTimers.forEach(t => clearTimeout(t));
    sgIntervals.forEach(t => clearInterval(t));
    sgTimers = []; sgIntervals = [];
  }
  function sgLater(fn, ms) { const id = setTimeout(fn, ms); sgTimers.push(id); return id; }
  function sgEvery(fn, ms) { const id = setInterval(fn, ms); sgIntervals.push(id); return id; }
  function sgConfetti(n) {
    if (!animOn() || typeof document === 'undefined' || !document.body) return;
    const layer = document.createElement('div');
    layer.className = 'sg-confetti-layer';
    const cols = ['#ffd66b', '#ff5f8f', '#48ecd2', '#a855f7', '#fb923c', '#ffffff'];
    for (let i = 0; i < (n || 16); i++) {
      const p = document.createElement('i');
      p.className = 'sg-cf';
      const ang = (Math.PI * 2 * i) / (n || 16) + (Math.random() - 0.5) * 0.45;
      const dist = 68 + Math.random() * 96;
      const tx = Math.round(Math.cos(ang) * dist);
      const ty = Math.round(Math.sin(ang) * dist - 28);
      const rot = Math.round((Math.random() > 0.5 ? 1 : -1) * (240 + Math.random() * 360));
      p.style.background = cols[i % cols.length];
      if (p.style.setProperty) {
        p.style.setProperty('--tx', tx + 'px');
        p.style.setProperty('--ty', ty + 'px');
        p.style.setProperty('--rot', rot + 'deg');
        p.style.setProperty('--dur', (0.78 + Math.random() * 0.38).toFixed(2) + 's');
      }
      layer.appendChild(p);
    }
    document.body.appendChild(layer);
    setTimeout(() => layer.remove(), 1250);
  }
  function sgDiePipsHtml(val) {
    const on = SG_PIP_MAP[val] || SG_PIP_MAP[1];
    const red = val === 1 || val === 4;
    let out = '';
    for (let i = 0; i < 9; i++) {
      out += `<span class="sg-pip${on.includes(i) ? (red ? ' on red' : ' on') : ''}"></span>`;
    }
    return out;
  }
  function sgDieHtml(val, idx, extraCls) {
    return `<div class="sg-die-slot"><div class="sg-die v${val}${extraCls ? ' ' + extraCls : ''}" id="sgDie${idx}" data-die="${idx}">${sgDiePipsHtml(val)}</div><div class="sg-die-sh"></div></div>`;
  }
  function sgCommitOutcome(p, showEffects) {
    if (!p) return;
    sgPending = null;
    sgClearTimers();
    UI.sgBusy = false;
    let finalMsg = p.msg;
    let finalFloat = p.floatAmt || 0;
    if (p.applyFx) p.applyFx();
    if (p.salonTitle && typeof p.salonDelta === 'number' && typeof window.zmSalonSettle === 'function') {
      sgFlushing = true; sgDidRender = false;
      let r = null;
      try { r = window.zmSalonSettle(p.salonTitle, p.salonDelta); } finally { sgFlushing = false; }
      if (r && r.capped) {
        finalFloat = r.actual;
        finalMsg = r.actual > 0
          ? `${p.msg}（受今日 VIP 兑付上限实收 +¥${fmtMoney(r.actual)}）`
          : `${p.msg}（今日 VIP 兑付额度已满，记为名誉彩头）`;
      }
      UI.sgMsg = finalMsg;
      UI.sgResCls = p.resCls || '';
      if (p.log) UI.sgLog.unshift(finalMsg);
      if (!sgDidRender) render();
    } else {
      UI.sgMsg = finalMsg;
      UI.sgResCls = p.resCls || '';
      if (p.log) UI.sgLog.unshift(p.log);
      if (p.omiDay) patchExt(vv => { vv.zm_omi_day = p.omiDay; });
      if (p.ledger && p.ledger.length) {
        sgFlushing = true; sgDidRender = false;
        try { window.zmLedger(p.ledger); } finally { sgFlushing = false; }
        if (!sgDidRender) render();
      } else {
        render();
      }
    }
    if (showEffects && animOn()) {
      if (finalFloat) floatMoney(finalFloat, p.floatTag || '娱乐城');
      if (p.stamp) showStamp(p.stamp, !!p.stampHot);
      if (p.confetti) sgConfetti(p.confetti);
    }
  }
  function sgFlushPending() {
    if (!sgPending || sgFlushing) return;
    const p = sgPending;
    sgSeq++;
    sgCommitOutcome(p, false);
  }

  function sgView(st) {
    const vipTables = [
      ['ddz', '♠', '斗地主', '三人牌桌 · 邀约同玩'],
      ['bj', '🃏', '21点', '庄闲对决 · 荷官发牌'],
      ['gomoku', '⚫', '五子棋', '1v1 对弈 · 三档棋力'],
      ['holdem', '♠️', '德州扑克', '心理博弈 · 全下摊牌'],
      ['oldmaid', '🃏', '抽鬼牌', '读心破绽 · 赌约惩罚']
    ];
    const quickTabs = [
      ['slot', '🍒 拉霸'],
      ['rou', '🎡 轮盘'],
      ['dice', '🎲 骰子'],
      ['omi', '⛩️ 求签']
    ];
    const vipKeys = new Set(vipTables.map(t => t[0]));
    const bets = salonBets;
    if (!bets.includes(UI.sgBet)) UI.sgBet = bets[0];
    const isOmi = UI.sgTab === 'omi';
    const fx = UI.sgFx;
    const stageCls = (UI.sgResCls === 'win-big' ? ' win-big' : UI.sgResCls === 'win' ? ' win-glow' : '');
    const resCls = UI.sgResCls === 'win-big' || UI.sgResCls === 'win' ? ' win' : UI.sgResCls === 'lose' ? ' lose' : '';
    const dis = UI.sgBusy ? ' disabled' : '';

    let stageHtml = '';
    if (UI.sgTab === 'slot') {
      const sl = fx.slot;
      const lights = '<i></i>'.repeat(9);
      stageHtml = `<div class="sg-stage${stageCls}" id="sgStage">
        <div class="sg-slot-wrap${sl.win ? ' win' : ''}" id="sgSlotWrap">
          <div class="sg-lights">${lights}</div>
          <div class="sg-reels" id="sgReels">
            ${sl.reels.map((s, i) => `<div class="sg-reel${sl.hi && sl.hi[i] ? ' hit' : ''}" id="sgReel${i}" data-reel="${i}"><div class="sg-strip" id="sgStrip${i}"><div class="sg-cell">${s}</div></div></div>`).join('')}
          </div>
        </div>
        <div class="sg-payline">🐉×10 ｜ 💎×6 ｜ 🍒🍋🔔×4 ｜ 双连×1.5</div>
      </div>`;
    } else if (UI.sgTab === 'rou') {
      const r = fx.rou;
      const colTxt = r.col === 'grn' ? '🟢 零号' : r.col === 'red' ? '🔴 红' : r.col === 'blk' ? '⚫ 黑' : '待开奖';
      stageHtml = `<div class="sg-stage${stageCls}" id="sgStage">
        <div class="sg-rou-wrap">
          <div class="sg-rou-ptr" id="sgRouPtr"></div>
          <div class="sg-rou-bezel">
            <div class="sg-rou-wheel" id="sgRouWheel" style="background:${SG_ROU_BG};transform:rotate(${r.deg.toFixed(2)}deg)"></div>
          </div>
          <div class="sg-rou-hub${r.col ? ' ' + r.col : ''}" id="sgRouHub">
            <span class="sg-rou-num" id="sgRouNum">${r.num === null ? '🎡' : r.num}</span>
            <span class="sg-rou-col" id="sgRouCol">${colTxt}</span>
          </div>
        </div>
        <div class="sg-rou-hint">0号绿(×12) ｜ 奇数红(×2) ｜ 偶数黑(×2)</div>
      </div>`;
    } else if (UI.sgTab === 'dice') {
      const d = fx.dice;
      const sumCls = d.rolled ? (d.sum >= 11 ? ' big' : ' sml') : '';
      const sumTxt = d.rolled ? `总点数 ${d.sum} · ${d.sum >= 11 ? '大 (11-18)' : '小 (3-10)'}` : '选筹码并押大小开始摇骰';
      stageHtml = `<div class="sg-stage${stageCls}" id="sgStage">
        <div class="sg-dice-row" id="sgDiceRow">${d.vals.map((v, i) => sgDieHtml(v, i, '')).join('')}</div>
        <div class="sg-dice-sum${sumCls}" id="sgDiceSum">${sumTxt}</div>
      </div>`;
    } else {
      const o = fx.omi;
      const slipCls = o.rank === '大吉' ? ' daji' : o.rank === '凶' ? ' xiong' : '';
      const rightHtml = o.state === 'reveal' && o.rank
        ? `<div class="sg-omi-slip unfurl${slipCls}" id="sgOmiSlip"><div class="sg-omi-hd"><span class="sg-omi-rank">${esc(o.rank)}</span><span class="sg-omi-seal">鸣神灵脉</span></div><div class="sg-omi-txt">${esc(o.desc)}</div></div>`
        : `<div class="sg-omi-idle" id="sgOmiIdle"><b>⛩️ 鸣神大社 · 御神签</b>每日限求 1 签（香油钱 ¥20），大吉可获灵脉福缘 ¥200。</div>`;
      stageHtml = `<div class="sg-stage${stageCls}" id="sgStage">
        <div class="sg-omi-box">
          <div class="sg-shaker-wrap">
            <div class="sg-stick${o.state === 'reveal' ? ' out' : ''}" id="sgStick">${o.rank ? esc(o.rank.slice(0, 1)) : '吉'}</div>
            <div class="sg-shaker" id="sgShaker"><span class="sg-shaker-lbl">御神籤</span></div>
          </div>
          ${rightHtml}
        </div>
      </div>`;
    }
    const omiDay = st.calendarDate || E.dayKey(st.日期) || 'd0';
    const omiDone = extV().zm_omi_day === omiDay;
    const salonCap = window.zmSalonCapInfo ? window.zmSalonCapInfo() : { lv: st.等级 || 1, net: 0, cap: 20000, left: 20000, reached: false };
    const capLine = st.钱包 === '∞'
      ? '💎 无限黑卡 VIP 贵宾厅 · 自由娱乐'
      : (salonCap.reached
        ? `💎 翡翠沙龙今日兑付已达上限（Lv${salonCap.lv} ¥${fmtMoney(salonCap.cap)}）· 当前为名誉彩头切磋`
        : `💎 今日 VIP 兑付额度（Lv${salonCap.lv}）：已净赢 ¥${fmtMoney(Math.max(0, salonCap.net))} / ¥${fmtMoney(salonCap.cap)}（余 ¥${fmtMoney(salonCap.left)}）`);
    let gameHtml = '';
    if (isOmi) {
      gameHtml = `<div class="casino omi-theme">
        <div class="bal"><span>⛩️ 鸣神大社 · 灵脉御神签</span><b>${st.钱包 === '∞' ? '∞ 黑卡' : '¥' + fmtMoney(st.钱包)}</b></div>
        ${stageHtml}
        <div class="res${resCls}" id="sgRes">${esc(UI.sgMsg)}</div>
        <div class="ops"><button class="btn main" id="sgPlay"${(UI.sgBusy || omiDone) ? ' disabled' : ''}>${omiDone ? '⛩️ 今日已求过御神签（明日刷新）' : '🎋 摇一支御神签（¥20 · 每日限1次）'}</button></div>
      </div>`;
    } else {
      gameHtml = `<div class="casino">
        <div class="bal"><span>🎰 当前筹码余额</span><b>${st.钱包 === '∞' ? '∞ 黑卡' : '¥' + fmtMoney(st.钱包)}</b></div>
        <div class="note" style="margin:-2px 0 8px;font-size:11px;text-align:center">${esc(capLine)}</div>
        ${stageHtml}
        <div class="res${resCls}" id="sgRes">${esc(UI.sgMsg)}</div>
        <div class="chips">${bets.map(bt => `<button class="chip ${UI.sgBet === bt ? 'on' : ''}" data-bet="${bt}"${dis}>¥${bt}</button>`).join('')}</div>
        <div class="ops" style="margin-top:8px">
          ${UI.sgTab === 'slot' ? `<button class="btn main" id="sgPlay"${dis}>🎰 拉动摇杆！</button>` :
            UI.sgTab === 'rou' ? `<button class="btn main" data-pick="red"${dis}>🔴 押红 (×2)</button><button class="btn sub" data-pick="blk"${dis}>⚫ 押黑 (×2)</button><button class="btn main" data-pick="grn"${dis}>🟢 押0 (×12)</button>` :
            `<button class="btn main" data-pick="big"${dis}>🎲 押大 11-18 (×2)</button><button class="btn sub" data-pick="sml"${dis}>🎲 押小 3-10 (×2)</button>`}
        </div>
        <div class="log" style="margin-top:8px">${UI.sgLog.slice(0, 6).map(l => `<div>${esc(l)}</div>`).join('')}</div>
      </div>`;
    }

    const vipHtml = `<div class="sg-sec-hd"><span>💎 VIP 桌面厅</span><small>邀约角色同桌 · 赌约直通剧情</small></div>
      <div class="sg-vip-grid">${vipTables.map(([k, ic, title, sub]) => `<button class="sg-vip-card" data-sgt="${k}"><span class="sg-vip-ic">${ic}</span><span class="sg-vip-txt"><b>${esc(title)}</b><small>${esc(sub)}</small></span><span class="sg-vip-go">›</span></button>`).join('')}</div>`;
    const quickHtml = `<div class="sg-sec-hd"><span>🎰 快捷消遣 · 鸣神求签</span><small>即点即玩</small></div>
      <div class="sg-quick-tabs">${quickTabs.map(([k, l]) => `<button class="btn ${UI.sgTab === k ? 'main' : 'sub'}" data-sgt="${k}">${l}</button>`).join('')}</div>`;

    page('🎰 翡翠沙龙娱乐城', 'VIP 棋牌对弈 · 快捷消遣 & 御神签', `${vipHtml}${quickHtml}${gameHtml}`, {
      back: () => { sgFlushPending(); goBack(); }
    });

    $v.querySelectorAll('[data-sgt]').forEach(b => b.onclick = () => {
      if (vipKeys.has(b.dataset.sgt)) {
        sgFlushPending();
        UI.view = b.dataset.sgt;
        render();
        return;
      }
      if (b.dataset.sgt === UI.sgTab) return;
      sgFlushPending();
      UI.sgTab = b.dataset.sgt;
      UI.sgResCls = '';
      UI.sgMsg = b.dataset.sgt === 'omi' ? '诚心默念心愿，摇一支鸣神御神签吧！' : '祝华夏大人好运连连！';
      render();
    });
    $v.querySelectorAll('[data-bet]').forEach(b => b.onclick = () => {
      if (UI.sgBusy) return;
      UI.sgBet = +b.dataset.bet; render();
    });

    const lockBtns = (busy) => {
      $v.querySelectorAll('#sgPlay,[data-pick],[data-bet]').forEach(el => { el.disabled = busy; });
    };

    const runPlay = (choice) => {
      if (UI.sgBusy) return;
      const curSt = window.zmState();
      const seq = ++sgSeq;

      /* --- 4. 鸣神大社求签（每日限1次，杜绝刷钱） --- */
      if (UI.sgTab === 'omi') {
        const curDay = curSt.calendarDate || E.dayKey(curSt.日期) || 'd0';
        if (extV().zm_omi_day === curDay) return toast('⛩️ 今日已求过御神签，明天再来祈福吧');
        if (curSt.钱包 !== '∞' && (+curSt.钱包 || 0) < 20) return toast('余额不足 ¥20');
        const list = [
          ['大吉', '🐉 龙脉大吉！气运爆棚，今日遇佳人必得欢心（附赠 ¥200 福缘）', 180],
          ['中吉', '🌸 鸣神中吉：微风拂面，适合带少女逛街吃甜品', -20],
          ['小吉', '🍡 小吉：平淡温馨，记得买一份油豆腐或蜜瓜', -20],
          ['凶', '⚡ 凶签：小心修罗场撞见熟人，不过大吉大利化解即可', -20]
        ];
        const r = pick(list);
        const isDaji = r[0] === '大吉';
        const outcome = {
          msg: `【${r[0]}】${r[1]}`,
          resCls: isDaji ? 'win-big' : (r[0] === '凶' ? 'lose' : ''),
          ledger: [`钱包：${r[2] >= 0 ? '+' : ''}${r[2]}（鸣神大社求签：${r[0]}）`],
          omiDay: curDay,
          floatAmt: r[2] > 0 ? r[2] : 0,
          floatTag: '鸣神福缘',
          stamp: isDaji ? '🐉 龙脉大吉' : '',
          stampHot: isDaji,
          confetti: isDaji ? 18 : 0,
          applyFx: () => { UI.sgFx.omi = { state: 'reveal', rank: r[0], desc: r[1], delta: r[2] }; }
        };
        if (!animOn()) { sgCommitOutcome(outcome, false); return; }

        UI.sgBusy = true; sgPending = outcome; lockBtns(true);
        const shaker = document.getElementById('sgShaker');
        const stick = document.getElementById('sgStick');
        const resEl = document.getElementById('sgRes');
        const slipEl = document.getElementById('sgOmiSlip');
        const stageEl = document.getElementById('sgStage');
        if (stageEl) stageEl.className = 'sg-stage';
        if (slipEl) slipEl.style.opacity = '0.28';
        if (stick) { stick.classList.remove('out'); stick.textContent = r[0].slice(0, 1); }
        if (shaker) shaker.classList.add('shaking');
        if (resEl) { resEl.className = 'res'; resEl.textContent = '🎋 晃动签筒，祈求灵脉指引…'; }

        sgLater(() => {
          if (sgSeq !== seq) return;
          if (shaker) shaker.classList.remove('shaking');
          if (stick) stick.classList.add('out');
          if (resEl) resEl.textContent = '✨ 灵签已出，正在展开签文…';
        }, 680);
        sgLater(() => {
          if (sgSeq !== seq) return;
          sgCommitOutcome(outcome, true);
        }, 1160);
        return;
      }

      const bet = UI.sgBet;
      if (curSt.钱包 !== '∞' && (+curSt.钱包 || 0) < bet) return toast('余额不足！');

      /* --- 1. 老虎机拉霸 --- */
      if (UI.sgTab === 'slot') {
        const a = pick(SG_SYMS), b = pick(SG_SYMS), c = pick(SG_SYMS);
        let delta = -bet, msg = '', winKind = '', hi = [0, 0, 0], stamp = '';
        if (a === b && b === c) {
          const m = a === '🐉' ? 10 : a === '💎' ? 6 : 4;
          delta = bet * (m - 1);
          msg = `${a}${b}${c} 🎉 大奖 ×${m}！净赚 ¥${fmtMoney(delta)}`;
          winKind = 'big'; hi = [1, 1, 1];
          stamp = `🎰 JACKPOT ×${m}`;
        } else if (a === b || b === c || a === c) {
          delta = Math.round(bet * 0.5);
          msg = `${a}${b}${c} ✨ 小奖！净赚 ¥${fmtMoney(delta)}`;
          winKind = 'sm';
          hi = [a === b || a === c ? 1 : 0, a === b || b === c ? 1 : 0, a === c || b === c ? 1 : 0];
        } else {
          msg = `${a}${b}${c} 差一点，损失 ¥${bet}`;
        }
        const outcome = {
          msg, log: msg,
          resCls: winKind === 'big' ? 'win-big' : (winKind === 'sm' ? 'win' : 'lose'),
          salonTitle: '拉霸', salonDelta: delta,
          floatAmt: delta > 0 ? delta : 0,
          floatTag: winKind === 'big' ? '拉霸大奖' : '娱乐城',
          stamp, stampHot: winKind === 'big',
          confetti: winKind === 'big' ? 22 : (winKind === 'sm' ? 10 : 0),
          applyFx: () => { UI.sgFx.slot = { reels: [a, b, c], win: winKind, hi }; }
        };
        if (!animOn()) { sgCommitOutcome(outcome, false); return; }

        UI.sgBusy = true; sgPending = outcome; lockBtns(true);
        const near = a === b;
        const targets = [a, b, c];
        const prev = UI.sgFx.slot.reels || ['🍒', '💎', '🐉'];
        const counts = [11, 16, near ? 24 : 20];
        const durs = [920, 1340, near ? 2020 : 1680];
        const wrap = document.getElementById('sgSlotWrap');
        const stageEl = document.getElementById('sgStage');
        const resEl = document.getElementById('sgRes');
        if (stageEl) stageEl.className = 'sg-stage';
        if (wrap) { wrap.classList.remove('win'); wrap.classList.add('spinning'); }
        if (resEl) { resEl.className = 'res'; resEl.textContent = '🎰 滚轮疾转中，祝您好运…'; }

        targets.forEach((tgt, idx) => {
          const reel = document.getElementById('sgReel' + idx);
          const strip = document.getElementById('sgStrip' + idx);
          if (reel && strip) {
            reel.classList.remove('hit', 'near', 'pop');
            const items = [prev[idx] || SG_SYMS[0]];
            for (let k = 0; k < counts[idx] - 1; k++) items.push(pick(SG_SYMS));
            items.push(tgt);
            strip.style.transition = 'none';
            strip.style.transform = 'translateY(0px)';
            strip.innerHTML = items.map(s => `<div class="sg-cell">${s}</div>`).join('');
            void strip.offsetHeight;
            strip.style.transition = `transform ${durs[idx]}ms cubic-bezier(.12,.86,.22,1)`;
            strip.style.transform = `translateY(-${(items.length - 1) * 66}px)`;
          }

          sgLater(() => {
            if (sgSeq !== seq) return;
            if (reel) reel.classList.add('pop');
            if (idx === 1 && near) {
              const r3 = document.getElementById('sgReel2');
              if (r3) r3.classList.add('near');
              if (resEl) resEl.textContent = `🔥 听牌！前两轮都是 ${a}，就差最后一轮！`;
            }
          }, durs[idx]);
        });

        sgLater(() => {
          if (sgSeq !== seq) return;
          sgCommitOutcome(outcome, true);
        }, durs[2] + 140);
        return;
      }

      /* --- 2. 欧式轮盘 --- */
      if (UI.sgTab === 'rou') {
        const n = rnd(0, 36);
        const col = n === 0 ? 'grn' : (n % 2 === 1 ? 'red' : 'blk');
        const won = col === choice;
        const m = col === 'grn' ? 12 : 2;
        const delta = won ? bet * (m - 1) : -bet;
        const icon = col === 'grn' ? '🟢' : col === 'red' ? '🔴' : '⚫';
        const msg = won
          ? `开出 ${n}号(${icon}) 🎉 押中！净赚 ¥${fmtMoney(delta)}`
          : `开出 ${n}号(${icon})，未中 -¥${bet}`;

        const curDeg = UI.sgFx.rou.deg || 0;
        // Slice n spans [n*step, (n+1)*step], center at (n+0.5)*step clockwise from 12 o'clock.
        // Rotating wheel clockwise by targetMod aligns slice n's center directly under the 12 o'clock pointer.
        const jitter = (Math.random() - 0.5) * SG_ROU_STEP * 0.42;
        const targetMod = (360 - ((n + 0.5) * SG_ROU_STEP + jitter) % 360 + 360) % 360;
        const curMod = ((curDeg % 360) + 360) % 360;
        const extra = (targetMod - curMod + 360) % 360;
        const finalDeg = curDeg + 360 * 5 + extra;

        const outcome = {
          msg, log: msg,
          resCls: won ? (col === 'grn' ? 'win-big' : 'win') : 'lose',
          salonTitle: '轮盘', salonDelta: delta,
          floatAmt: won ? delta : 0,
          floatTag: col === 'grn' ? '轮盘零号×12' : '娱乐城',
          stamp: won && col === 'grn' ? '🟢 零号奇迹 ×12' : '',
          stampHot: won && col === 'grn',
          confetti: won ? (col === 'grn' ? 24 : 14) : 0,
          applyFx: () => { UI.sgFx.rou = { deg: finalDeg, num: n, col, win: won }; }
        };
        if (!animOn()) { sgCommitOutcome(outcome, false); return; }

        UI.sgBusy = true; sgPending = outcome; lockBtns(true);
        const wheel = document.getElementById('sgRouWheel');
        const hub = document.getElementById('sgRouHub');
        const numEl = document.getElementById('sgRouNum');
        const colEl = document.getElementById('sgRouCol');
        const ptr = document.getElementById('sgRouPtr');
        const resEl = document.getElementById('sgRes');
        const stageEl = document.getElementById('sgStage');
        if (stageEl) stageEl.className = 'sg-stage';
        if (hub) hub.className = 'sg-rou-hub';
        if (numEl) numEl.textContent = '?';
        if (colEl) colEl.textContent = '旋转中…';
        if (resEl) { resEl.className = 'res'; resEl.textContent = '🎡 轮盘飞转，悬念揭晓中…'; }
        if (wheel) {
          wheel.style.transition = 'none';
          wheel.style.transform = `rotate(${curDeg.toFixed(2)}deg)`;
          void wheel.offsetHeight;
          wheel.style.transition = 'transform 2.55s cubic-bezier(.11,.84,.18,1)';
          wheel.style.transform = `rotate(${finalDeg.toFixed(2)}deg)`;
        }
        [450, 950, 1500, 2000, 2320].forEach(ms => {
          sgLater(() => {
            if (sgSeq !== seq || !ptr) return;
            ptr.classList.remove('tick'); void ptr.offsetWidth; ptr.classList.add('tick');
          }, ms);
        });
        sgLater(() => {
          if (sgSeq !== seq) return;
          if (hub) hub.className = `sg-rou-hub ${col} pop`;
          if (numEl) numEl.textContent = String(n);
          if (colEl) colEl.textContent = col === 'grn' ? '🟢 零号' : col === 'red' ? '🔴 红' : '⚫ 黑';
        }, 2560);
        sgLater(() => {
          if (sgSeq !== seq) return;
          sgCommitOutcome(outcome, true);
        }, 2720);
        return;
      }

      /* --- 3. 立体投骰子 --- */
      const d1 = rnd(1, 6), d2 = rnd(1, 6), d3 = rnd(1, 6);
      const sum = d1 + d2 + d3;
      const res = sum >= 11 ? 'big' : 'sml';
      const won = res === choice;
      const delta = won ? bet : -bet;
      const isTriple = d1 === d2 && d2 === d3;
      const msg = won
        ? `🎲 ${d1}+${d2}+${d3}=${sum}（${sum >= 11 ? '大' : '小'}）🎉 赢 +¥${fmtMoney(bet)}`
        : `🎲 ${d1}+${d2}+${d3}=${sum}（${sum >= 11 ? '大' : '小'}）未中 -¥${bet}`;
      const outcome = {
        msg, log: msg,
        resCls: won ? (isTriple ? 'win-big' : 'win') : 'lose',
        salonTitle: '骰子', salonDelta: delta,
        floatAmt: won ? delta : 0,
        floatTag: '娱乐城',
        stamp: won && isTriple ? `🎲 豹子 ${d1}-${d2}-${d3}!` : '',
        stampHot: won && isTriple,
        confetti: won ? 14 : 0,
        applyFx: () => { UI.sgFx.dice = { vals: [d1, d2, d3], sum, win: won, rolled: true }; }
      };
      if (!animOn()) { sgCommitOutcome(outcome, false); return; }

      UI.sgBusy = true; sgPending = outcome; lockBtns(true);
      const finals = [d1, d2, d3];
      const landed = [false, false, false];
      const diceEls = [0, 1, 2].map(i => document.getElementById('sgDie' + i));
      const sumEl = document.getElementById('sgDiceSum');
      const resEl = document.getElementById('sgRes');
      const stageEl = document.getElementById('sgStage');
      if (stageEl) stageEl.className = 'sg-stage';
      if (sumEl) { sumEl.className = 'sg-dice-sum'; sumEl.textContent = '🎲 骰子翻滚中…'; }
      if (resEl) { resEl.className = 'res'; resEl.textContent = '🎲 哗啦哗啦——买定离手！'; }
      diceEls.forEach(el => { if (el) { el.classList.remove('land'); el.classList.add('rolling'); } });

      sgEvery(() => {
        if (sgSeq !== seq) return;
        diceEls.forEach((el, i) => {
          if (!el || landed[i]) return;
          const v = rnd(1, 6);
          el.className = `sg-die v${v} rolling`;
          el.innerHTML = sgDiePipsHtml(v);
        });
      }, 80);

      [680, 880, 1080].forEach((ms, i) => {
        sgLater(() => {
          if (sgSeq !== seq) return;
          landed[i] = true;
          const el = diceEls[i];
          if (el) {
            el.className = `sg-die v${finals[i]} land`;
            el.innerHTML = sgDiePipsHtml(finals[i]);
          }
          if (i === 2 && sumEl) {
            sumEl.className = `sg-dice-sum ${sum >= 11 ? 'big' : 'sml'}`;
            sumEl.textContent = `总点数 ${sum} · ${sum >= 11 ? '大 (11-18)' : '小 (3-10)'}`;
          }
        }, ms);
      });
      sgLater(() => {
        if (sgSeq !== seq) return;
        sgCommitOutcome(outcome, true);
      }, 1260);
    };

    const sp = document.getElementById('sgPlay'); if (sp) sp.onclick = () => runPlay('');
    $v.querySelectorAll('[data-pick]').forEach(b => b.onclick = () => runPlay(b.dataset.pick));
  }

  const CAL_SLOTS = ['上午', '中午', '下午', '傍晚', '晚上', '深夜'];
  const CAL_PARTY_THEMES = ['私宅派对', '私人换装夜', '留宿过夜', '温泉私汤'];
  const DATE_HOLIDAYS = new Set(['情人节', '白色情人节', '七夕节', '日本七夕', '圣诞节', '平安夜', '春节', '中秋节', '万圣夜']);
  const calEl = id => document.getElementById(id);
  const calendarInput = id => (calEl(id)?.value || '').trim().replace(/[｜|\r\n]+/g, '·');

  function bindClick(id, action) {
    const button = calEl(id);
    if (button) button.onclick = action;
  }

  function closeCalendarForms() {
    UI.calAdd = false; UI.calEdit = ''; UI.calParty = false;
  }

  function openCalendar() {
    UI.view = 'cal'; UI.calDay = ''; UI.calAll = false; closeCalendarForms(); render();
  }

  function chooseCalendarDay(key, focusId) {
    UI.calDay = key; closeCalendarForms(); render();
    calEl(focusId)?.focus?.();
  }

  function paydayButton(info, id) {
    return info.canClaim ? `<button class="btn sub cal-payday" id="${id}">💰 领取本月津贴与房产分红（+¥${fmtMoney(info.total)}）</button>` : '';
  }

  function claimCalendarPayday() {
    const r = window.zmClaimPayday();
    if (!r.ok) return toast(r.err);
    if (r.cash) floatMoney(r.cash, '月度津贴与产业分红');
    toast(r.message || '已领取本月津贴与房产分红');
  }

  function calendarSignIn(st) {
    const r = window.zmSignIn();
    if (!r.ok) return toast(r.err);
    if (st.钱包 !== '∞') floatMoney(r.cash, '每日签到');
    toast(`📅 签到成功！+¥${fmtMoney(r.cash)} +${r.xp}XP` + (r.extra ? ' · ' + r.extra : ''));
    checkAchieve(st, 'first_sign');
  }

  function giveCalendarGift(name, gift) {
    const r = window.zmGiftBirthdayBonus(name, gift);
    if (!r.ok) { toast(r.err); return false; }
    if (r.bonus) toast(`🎂 生日礼物好感 +${r.bonus}`);
    return true;
  }

  function appointmentBadges({ x, days, conflict, overdue }) {
    const badges = x.done ? ['已赴约'] : overdue ? [`⚠️ 已爽约（过期${-days}天）`] :
      [days === 0 ? '今天' : E.countdown(days), conflict ? '🔥撞车' : ''];
    return badges.filter(Boolean).map(label => `<span class="cal-badge">${label}</span>`).join('');
  }

  function goToAppointment(x) {
    askSheet(`【日程·赴约】我按约前往${x.place || '约定地点'}赴${x.who}的约（${x.what}）。（早已等候或刚抵达的她见到我时会是怎样的神情与开场互动？）`, '📅 赴约',
      () => window.zmLedger([`赴约：${E.appointmentKey(x)}`]), true);
  }

  function makeUpAppointment(st, x) {
    const gift = st.背包.length || (E.GIFT_POOL && Object.keys(E.GIFT_POOL).length) ?
      '如果合适，我也愿意当面送她一件礼物。' : '';
    askSheet(`【日程·爽约补约】我为错过与${x.who}原定${x.day}的约定（${x.what}）诚恳道歉，想弥补这次失约。${gift}请贴合她的性格与好感，让她自然表达不满或醋意，描写我如何哄她并重新商量约见。绝不涉及NTR。`, '🎁 补约哄她',
      () => window.zmLedger(['日程-：' + E.appointmentKey(x)]), true);
  }

  function fastForwardAppointment(item) {
    const { x, key } = item;
    const date = E.calendarLabel(key);
    askSheet(`【日程·快进赴约】时间流逝至 ${date} ${x.slot}，我按约前往${x.place || '约定地点'}赴${x.who}的约（${x.what}）。（请简笔带过中间几日日常后直接切入本次约会开场，并在<状态更新>中将时间更新为 ${date}｜${x.slot}）`, '⏭ 快进赴约',
      () => window.zmLedger(['日期：' + date, '赴约：' + E.appointmentKey(x)]), true);
  }

  function calendarOwnedHomes(st) {
    const ids = new Set(E.HOUSES_DEF.map(house => house.id));
    return [...new Set([
      ...assetD().houses.filter(id => ids.has(id)),
      ...(st.自定义不动产 || []).filter(x => x.type === '房').map(x => x.name)
    ])];
  }

  function calendarOptions(values) {
    return values.map(value => `<option value="${esc(value)}">${esc(value)}</option>`).join('');
  }

  function renderCalendarForm(selected, homes) {
    const chips = (values, attr) => values.map(v => `<button type="button" class="chip" data-${attr}="${esc(v)}">${esc(v)}</button>`).join('');
    const places = [...new Set([...E.MAP_DEF.map(area => area.name), ...homes])];
    return `<div class="usebox cal-form">
      <label>角色名<input id="cWho" autocomplete="off" aria-controls="cWhoSuggest"></label>
      <div id="cWhoSuggest" class="cal-suggest" aria-label="角色候选" hidden></div>
      <label>日期<input type="date" id="cDay" value="${selected}"></label>
      <label>时段<input id="cSlot" placeholder="晚上"></label>
      <div class="cal-chips">${chips(CAL_SLOTS, 'cal-slot')}</div>
      <label>地点<input id="cPlc" placeholder="星汉不夜城"></label>
      <div class="cal-chips">${chips(places, 'cal-place')}</div>
      <label>约定内容<input id="cWhat" placeholder="私会"></label>
      <div class="ops cal-wrap"><button class="btn sub sm" id="cCan">取消</button>
        <button class="btn sub sm" id="cInvite">💬 发私信约她</button><button class="btn main sm" id="cSave">保存约定</button></div>
      </div>`;
  }

  function bindCalendarForm(st, selected) {
    const whoInput = calEl('cWho'), placeInput = calEl('cPlc'), suggestions = calEl('cWhoSuggest');
    const normalized = text => text.toLowerCase().trim();
    const showSuggestions = () => {
      const query = normalized(whoInput.value || '');
      const aliases = new Set(Object.entries(E.NAME_ALIAS).filter(([alias]) => normalized(alias).includes(query)).map(([, name]) => name));
      const candidates = Object.values(E.CHAR_MAP).filter(d => st.角色[d.name] && (normalized(d.name).includes(query) || aliases.has(d.name)));
      candidates.sort((a, b) => {
        const ca = st.角色[a.name], cb = st.角色[b.name];
        return Number(cb.已认识) - Number(ca.已认识) || cb.好感 - ca.好感 ||
          E.TIERS.indexOf(cb.阶位) - E.TIERS.indexOf(ca.阶位);
      });
      suggestions.innerHTML = candidates.slice(0, 8).map(d => `<button type="button" class="cal-suggest-row" data-cal-suggest="${esc(d.name)}">
        <span class="cal-avatar">${avHtml(d.name)}</span><span><b>${esc(d.name)}</b><small>${esc(st.角色[d.name].阶位)} · ${esc(d.loc)}</small></span></button>`).join('');
      suggestions.hidden = !candidates.length;
    };
    whoInput.onfocus = whoInput.oninput = showSuggestions;
    suggestions.onclick = event => {
      const name = event.target.closest('[data-cal-suggest]')?.dataset.calSuggest;
      if (!E.CHAR_MAP[name]) return;
      whoInput.value = name;
      if (!placeInput.value?.trim()) placeInput.value = E.CHAR_MAP[name].loc;
      suggestions.hidden = true;
    };
    $v.querySelectorAll('[data-cal-slot]').forEach(b => b.onclick = () => { calEl('cSlot').value = b.dataset.calSlot; });
    $v.querySelectorAll('[data-cal-place]').forEach(b => b.onclick = () => { placeInput.value = b.dataset.calPlace; });
    function formData() {
      const name = E.canonName(st, calendarInput('cWho'));
      if (!name || !st.角色[name]) { toast('请填写或选择已收录的角色名'); return null; }
      const date = E.calendarDateKey(calendarInput('cDay'));
      if (!date) { toast('请选择有效日期'); return null; }
      return { who: name, day: date, slot: calendarInput('cSlot') || '晚上',
        place: calendarInput('cPlc') || '星汉不夜城', what: calendarInput('cWhat') || '私会' };
    }
    bindClick('cCan', () => chooseCalendarDay(selected, 'calAddBtn'));
    bindClick('cSave', () => {
      const data = formData();
      if (!data) return;
      UI.calDay = data.day; closeCalendarForms();
      window.zmLedger(['日程+：' + E.appointmentKey(data)]);
      toast('📅 约定已记录');
      calEl('calAddBtn')?.focus?.();
    });
    bindClick('cInvite', () => {
      const data = formData();
      if (!data) return;
      UI.chatWith = data.who; UI.view = 'chat'; UI.nav = 'sms'; UI.smsTab = 'dm'; UI.chatMemoOpen = false;
      UI.chatDraft[data.who] = `${E.calendarLabel(data.day)} ${data.slot}有空吗？想约你去${data.place}，一起${data.what}。`;
      window.zmSmsRead(data.who);
      closeCalendarForms(); render();
      calEl('cInp')?.focus?.();
    });
  }

  function renderCalendarParty(st, homes) {
    const known = Object.keys(st.角色).filter(n => st.角色[n].已认识);
    return `<div class="usebox cal-form">
      <label>私宅<select id="calPartyHome">${calendarOptions(homes)}</select></label>
      <label>时段<select id="calPartySlot">${calendarOptions(CAL_SLOTS)}</select></label>
      <label>主题<select id="calPartyTheme">${calendarOptions(CAL_PARTY_THEMES)}</select></label>
      <fieldset class="cal-guests"><legend>邀请 2～4 位已认识的角色</legend>
        ${known.map(n => `<label><input type="checkbox" data-party-guest="${esc(n)}">${esc(n)}</label>`).join('')}
      </fieldset><div class="ops"><button class="btn sub sm" id="calPartyCancel">取消</button><button class="btn main sm" id="calPartySave">保存私宅局</button></div></div>`;
  }

  function renderCalendarAppointment(item, showDate) {
    const { x, key, days, index, overdue } = item;
    const token = index + ':' + (showDate ? 'all' : 'day');
    const controls = x.done ? '' : overdue
      ? `<button class="btn main sm" data-cmakeup="${index}">🎁 补约哄她</button><button class="btn sub sm" data-cdel="${index}">🗑️ 放弃</button>`
      : `<button class="btn main sm" data-cgo="${index}">赴约</button>
         ${days > 0 ? `<button class="btn sub sm" data-cfast="${index}">⏭ 快进赴约</button>` : ''}
         <button class="btn sub sm" data-cedit="${token}">改期</button><button class="btn sub sm" data-cdel="${index}">取消</button>`;
    const edit = UI.calEdit === token && !x.done && !overdue ? `<div class="cal-form cal-edit">
      <label>新日期<input type="date" id="calEditDay" value="${key || UI.calDay || ''}"></label>
      <label>新时段<input id="calEditSlot" list="calEditSlots" value="${esc(x.slot)}"></label>
      <datalist id="calEditSlots">${calendarOptions(CAL_SLOTS)}</datalist>
      <div class="ops"><button class="btn sub sm" id="calEditCancel">取消改期</button><button class="btn main sm" id="calEditSave">保存改期</button></div></div>` : '';
    return `<div class="calit${overdue ? ' cal-overdue' : ''}">
      <div class="cal-person"><span class="cal-avatar">${avHtml(x.who)}</span><div><b>${esc(x.who)}</b> ${appointmentBadges(item)}
      <small>${showDate ? esc(key ? E.calendarLabel(key) : x.day) + ' · ' : ''}${esc(x.slot)} · ${esc(x.place || '待定')} · ${esc(x.what)}</small></div></div>
      ${controls ? `<div class="cal-actions">${controls}</div>` : ''}${edit}</div>`;
  }

  function renderCalendarConflict(group, index, hasCoupon) {
    return `<section class="cal-panel cal-warning"><h4>🔥 修罗场撞车预警 · ${esc(group.bucket)}</h4>
      <div class="cal-people">${group.items.map(({ x }) => `<div class="cal-person"><span class="cal-avatar">${avHtml(x.who)}</span>
        <div><b>${esc(x.who)}</b><small>${esc(x.place || '待定')} · ${esc(x.what)}</small></div></div>`).join('')}</div>
      <div class="ops cal-wrap"><button class="btn main sm" data-cal-conflict="${index}">😈 同时赴约（开修罗场）</button>
      <button class="btn sub sm" data-cal-stagger="${index}" ${hasCoupon ? '' : 'disabled'}>🫥 隐匿错峰</button>
      ${hasCoupon ? '' : '<small>需持有龙脉隐匿令</small>'}</div></section>`;
  }

  function renderCalendarBirthdays(st, birthdays) {
    const known = birthdays.known.map(name => {
      const c = st.角色[name];
      return `<div class="cal-person"><span class="cal-avatar">${avHtml(name)}</span>
        <div><b>${esc(name)}</b><small>${esc(c.阶位)} · 好感 ${c.好感}</small></div>
        <div class="cal-actions"><button class="btn main sm" data-cal-birth="${esc(name)}">🎂 为她庆生</button>
        <button class="btn sub sm" data-cal-bgift="${esc(name)}">🎁 去送生日礼</button></div></div>`;
    }).join('');
    return known ? `<section class="cal-panel cal-bday"><h4>🎂 今日寿星</h4>${known}</section>` : '';
  }

  function renderCalendarMemories(memories, chronicle) {
    if (!memories.length) return '';
    const rows = memories.map(x => `<div class="cal-person"><span class="cal-avatar">${avHtml(x.who)}</span>
      <div><b>${esc(x.who)}</b><small>${x.icon} ${esc(x.title)}${chronicle ? ' · ' + E.calendarLabel(x.day) : ''}</small></div>
      ${chronicle ? `<button class="btn sub sm" data-cal-memory="${x.day}">查看日期</button>` : ''}</div>`).join('');
    return chronicle ? `<details class="gsec cal-chronicle"><summary>💞 恋爱编年史 · 共 ${memories.length} 项纪念</summary>${rows}</details>`
      : `<section class="cal-panel cal-memory"><h4>💞 当日回忆</h4>${rows}</section>`;
  }

  function calView(st) {
    const today = st.calendarDate, selected = UI.calDay || today || E.START_DATE_KEY;
    const monthKey = selected.slice(0, 7);
    const monthStart = new Date(monthKey + '-01T00:00:00Z');
    const year = monthStart.getUTCFullYear(), month = monthStart.getUTCMonth() + 1;
    const monthEnd = new Date(+monthStart);
    monthEnd.setUTCMonth(monthEnd.getUTCMonth() + 1, 0);
    const leading = (monthStart.getUTCDay() + 6) % 7;
    const { entries: list, conflicts, parties, due, overdue } = E.analyzeAppointments(st);
    const sign = window.zmSignMeta(), signed = new Set(sign.days), payday = window.zmPaydayInfo();
    const memories = (st.纪念日 || []).slice().sort((a, b) => b.day.localeCompare(a.day));
    const city = st.大事件 || [];
    const dayConflicts = conflicts.filter(group => group.key === selected);
    const dayParties = parties.filter(items => items[0].key === selected);
    const dayCity = city.filter(event => event.day === selected);
    const selectedEntries = list.filter(item => item.key === selected);
    const homes = calendarOwnedHomes(st);
    const week = E.CAL_WEEK.slice(1).concat(E.CAL_WEEK[0]).map(label => `<span>周${label}</span>`).join('');
    const monthEntries = new Map();
    for (const item of list) {
      if (!item.key.startsWith(monthKey)) continue;
      if (!monthEntries.has(item.key)) monthEntries.set(item.key, []);
      monthEntries.get(item.key).push(item);
    }
    const cells = Array.from({ length: monthEnd.getUTCDate() }, (_, i) => {
      const key = monthKey + '-' + String(i + 1).padStart(2, '0');
      const holidays = E.calendarHolidays(key), events = E.getWorldEvents(key), people = E.getBirthdaysOn(st, key).known;
      const days = E.diffDays(key, today), wx = days >= 0 && days < 7 ? E.getWeather(key, days === 0 ? st.天气 : '') : null;
      const appointments = monthEntries.get(key) || [], count = appointments.length;
      const clash = appointments.some(item => item.conflict);
      const memory = memories.some(x => x.day === key), cityEvent = city.some(x => x.day === key);
      const label = [E.calendarLabel(key), ...holidays, ...events.map(e => e.title), wx?.name, signed.has(key) && '已签到',
        clash && '撞车预警', people.length && '寿星 ' + people.join('、'), memory && '纪念日', cityEvent && '城中大事件', count && count + ' 项约定']
        .filter(Boolean).join('，');
      const dot = count ? `<i class="cal-dot" style="--cal-dot-color:${colOf(appointments[0].x.who)}"></i>` : '';
      const markers = [clash && '🔥', people.length && '🎂', memory && '💞', cityEvent && '📢', dot]
        .filter(Boolean).slice(0, 3).join('');
      const short = holidays[0] || events[0]?.short || '';
      return `<button type="button" class="cal-day${clash ? ' cal-conflict' : ''}" id="calDay-${key}" data-cal-day="${key}"
        aria-pressed="${key === selected}" tabindex="${key === selected ? '0' : '-1'}" ${key === today ? 'aria-current="date"' : ''}
        aria-label="${esc(label)}"><span class="cal-num">${i + 1}</span>
        <span class="cal-corner" aria-hidden="true">${signed.has(key) ? '🐉' : wx?.icon || ''}</span>
        <span class="cal-holiday" aria-hidden="true">${esc(short.length > 4 ? short.slice(0, 3) + '…' : short)}</span>
        <span class="cal-markers" aria-hidden="true">${markers}</span></button>`;
    }).join('');

    const selectedHolidays = E.calendarHolidays(selected), selectedWorld = E.getWorldEvents(selected);
    const selectedBirthdays = E.getBirthdaysOn(st, selected);
    const unknownBirthdays = selectedBirthdays.unknown;
    const selectedWx = E.getWeather(selected, selected === today ? st.天气 : '', selected === today ? st.时刻 : '');
    const festival = selected === today ? window.zmFestBonusInfo() : null;
    const dateHoliday = selectedHolidays.find(label => DATE_HOLIDAYS.has(label));
    const activeCoupon = st.优惠券.includes('龙脉隐匿令');
    const undated = list.filter(item => !item.key).length;
    const details = list.length ? `<details class="gsec cal-all" id="calAll" ${UI.calAll ? 'open' : ''}>
      <summary>全部约定 · ${due.length + overdue.length} 项待赴${overdue.length ? ' · ' + overdue.length + ' 项已爽约' : ''}${undated ? ' · ' + undated + ' 项日期待定' : ''}</summary>
      ${list.map(item => renderCalendarAppointment(item, true)).join('')}</details>` : '';

    const signLine = sign.nextMilestone ? `连签 ${sign.streak}/${sign.nextMilestone.days} 天 · 下档赠${sign.nextMilestone.label}` :
      `连续签到 ${sign.streak} 天`;
    const body = `<section class="gsec cal-month" aria-label="剧情月历">
      <div class="cal-sign"><span>🐉 ${esc(signLine)}</span><button class="btn sub sm" id="calSign" ${sign.signedToday || !today ? 'disabled' : ''}>${sign.signedToday ? '✓ 今日已盖章' : '签到'}</button></div>
      ${paydayButton(payday, 'calPayday')}
      <div class="cal-toolbar">
        <button class="btn sub sm" id="calPrev" aria-label="上个月" ${year === 1 && month === 1 ? 'disabled' : ''}>‹</button>
        <h4 aria-live="polite">${year}年${month}月</h4>
        <button class="btn sub sm" id="calNext" aria-label="下个月" ${year === 9999 && month === 12 ? 'disabled' : ''}>›</button>
        <button class="btn sub sm" id="calToday" ${today ? '' : 'disabled'}>回到当天</button>
      </div>
      <div class="cal-grid cal-week">${week}</div><div class="cal-grid" id="calGrid">${'<span></span>'.repeat(leading)}${cells}</div>
      </section>
      <section class="gsec cal-appointments">
        <div class="cal-toolbar cal-wrap"><h4 aria-live="polite">${E.calendarLabel(selected)}</h4>
          ${homes.length ? '<button class="btn sub sm" id="calPartyBtn">🏠 私宅局</button>' : ''}
          <button class="btn main sm" id="calAddBtn">添加约定</button></div>
        ${dayConflicts.map((group, idx) => renderCalendarConflict(group, idx, activeCoupon)).join('')}
        ${selectedHolidays.length ? `<p class="cal-festivals">${selectedHolidays.map(esc).join(' · ')}</p>` : ''}
        ${festival?.holiday || dateHoliday ? `<div class="cal-fest-ops cal-wrap">
          ${festival?.canClaim ? '<button class="btn sub sm" id="calFestClaim">🧧 领取天朝节庆津贴</button>' : ''}
          ${festival?.claimed ? '<span class="cal-badge">✓ 节庆津贴已领</span>' : ''}
          ${dateHoliday ? '<button class="btn sub sm" id="calFestDate">✨ 发起节日特约</button>' : ''}</div>` : ''}
        <section class="cal-panel cal-weather">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:6px">
            <h4>${selectedWx.icon} ${esc(selectedWx.name)}${selectedWx.tempStr ? ' · ' + esc(selectedWx.tempStr) : ''}</h4>
            ${selected === today ? '<button class="btn sub sm" id="calWxEdit">🎛️ 变天/指定</button>' : ''}
          </div>
          <small>${esc(selectedWx.tip)}</small><p>${esc(selectedWx.vibe)}</p>
        </section>
        ${selectedWorld.length ? `<section class="cal-panel cal-world"><h4>东京周期活动</h4>${selectedWorld.map((e, i) => `<div>
          <b>${e.icon} ${esc(e.title)}</b><p>${esc(e.desc)}</p>
          ${e.prompt ? `<button class="btn sub sm" data-cal-world="${i}">前往参与</button>` : ''}</div>`).join('')}</section>` : ''}
        ${dayCity.length ? `<section class="cal-panel cal-city"><h4>📢 城中大事件</h4>${dayCity.map((e, i) => `<div>
          <b>${esc(e.title)}</b><p>${esc([e.place, e.desc].filter(Boolean).join(' · '))}</p>
          <div class="ops"><button class="btn sub sm" data-cal-city="${i}">前往现场</button>
          <button class="btn sub sm" data-cal-city-del="${i}">删除</button></div></div>`).join('')}</section>` : ''}
        ${renderCalendarBirthdays(st, selectedBirthdays)}
        ${renderCalendarMemories(memories.filter(x => x.day === selected), false)}
        ${UI.calAdd ? renderCalendarForm(selected, homes) : ''}
        ${UI.calParty ? renderCalendarParty(st, homes) : ''}
        ${dayParties.map((items, i) => {
          const pNames = items.map(({ x }) => x.who);
          const pBonds = E.matchBonds ? E.matchBonds(pNames) : [];
          return `<section class="cal-panel"><h4>🏠 ${esc(items[0].x.what.slice(4))}</h4>
          <p>${esc(items[0].x.place)} · ${pNames.map(esc).join('、')}</p>
          ${pBonds.length ? `<div>${pBonds.map(b => `<span class="bond-mini">✨ 羁绊 · ${esc(b.name)}</span>`).join('')}</div>` : ''}
          <button class="btn sub sm" data-cal-party="${i}">🏠 一键开启私宅多人局</button></section>`;
        }).join('')}
        ${selectedEntries.map(item => renderCalendarAppointment(item, false)).join('') || (UI.calAdd || UI.calParty ? '' : '<div class="empty">当天暂无约定</div>')}
        ${unknownBirthdays.length ? `<details class="cal-bday-unk"><summary>同日还有 ${unknownBirthdays.length} 位未结识角色过生日</summary>
          <p>${unknownBirthdays.map(esc).join('、')}</p></details>` : ''}
      </section>${details}${renderCalendarMemories(memories, true)}`;
    page('📅 密约日程表', '剧情月历与约定', body, { back: goBack });

    const moveMonth = (offset, focusId) => {
      const date = new Date(+monthStart);
      date.setUTCMonth(date.getUTCMonth() + offset + 1, 0);
      date.setUTCDate(Math.min(date.getUTCDate(), Number(selected.slice(8))));
      chooseCalendarDay(date.toISOString().slice(0, 10), focusId);
    };
    bindClick('calPrev', () => moveMonth(-1, 'calPrev'));
    bindClick('calNext', () => moveMonth(1, 'calNext'));
    bindClick('calToday', () => { if (today) chooseCalendarDay(today, 'calToday'); });
    bindClick('calPayday', claimCalendarPayday);
    bindClick('calSign', () => calendarSignIn(st));
    bindClick('calWxEdit', () => openWeatherSheet(st));
    $v.querySelectorAll('[data-cal-day]').forEach(b => b.onclick = () => chooseCalendarDay(b.dataset.calDay, b.id));
    calEl('calGrid').onkeydown = event => {
      const offset = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[event.key];
      const key = event.target.dataset.calDay;
      if (!key || !offset) return;
      event.preventDefault();
      const next = E.addDays(key, offset);
      if (next) chooseCalendarDay(next, 'calDay-' + next);
    };
    const all = calEl('calAll');
    if (all) all.ontoggle = () => { if (all.isConnected) UI.calAll = all.open; };
    bindClick('calAddBtn', () => {
      const active = UI.calAdd; closeCalendarForms(); UI.calAdd = !active; render();
      calEl(UI.calAdd ? 'cWho' : 'calAddBtn')?.focus?.();
    });
    if (UI.calAdd) bindCalendarForm(st, selected);
    bindClick('calPartyBtn', () => { const active = UI.calParty; closeCalendarForms(); UI.calParty = !active; render(); });
    bindClick('calPartyCancel', () => chooseCalendarDay(selected, 'calPartyBtn'));
    if (UI.calParty) {
      const guests = $v.querySelectorAll('[data-party-guest]');
      bindClick('calPartySave', () => {
        const people = [...guests].filter(b => b.checked && st.角色[b.dataset.partyGuest]?.已认识).map(b => b.dataset.partyGuest);
        if (people.length < 2 || people.length > 4) return toast('请选择 2～4 位已认识的角色');
        const place = calendarInput('calPartyHome'), slot = calendarInput('calPartySlot'), theme = calendarInput('calPartyTheme');
        if (!homes.includes(place) || !CAL_SLOTS.includes(slot) || !CAL_PARTY_THEMES.includes(theme)) return toast('请选择私宅、时段和主题');
        const what = '私宅局·' + theme;
        const booked = new Set(window.zmState().日程.filter(x =>
          x.day === selected && x.place === place && x.slot === slot && x.what === what).map(x => x.who));
        if (new Set([...booked, ...people]).size > 4) return toast('这一场私宅局最多安排 4 位角色');
        const added = people.filter(who => !booked.has(who));
        if (!added.length) return toast('这几位角色已在本场私宅局');
        closeCalendarForms();
        window.zmLedger(added.map(who => '日程+：' + E.appointmentKey({ who, day: selected, place, slot, what })));
        toast('🏠 私宅多人局已排期');
      });
    }

    $v.querySelectorAll('[data-cgo]').forEach(b => b.onclick = () => goToAppointment(list[+b.dataset.cgo].x));
    $v.querySelectorAll('[data-cmakeup]').forEach(b => b.onclick = () => makeUpAppointment(st, list[+b.dataset.cmakeup].x));
    $v.querySelectorAll('[data-cfast]').forEach(b => b.onclick = () => fastForwardAppointment(list[+b.dataset.cfast]));
    $v.querySelectorAll('[data-cdel]').forEach(b => b.onclick = () => {
      window.zmLedger(['日程-：' + E.appointmentKey(list[+b.dataset.cdel].x)]);
      toast('已取消该约定');
    });
    $v.querySelectorAll('[data-cedit]').forEach(b => b.onclick = () => {
      const token = b.dataset.cedit === UI.calEdit ? '' : b.dataset.cedit;
      closeCalendarForms(); UI.calEdit = token; render();
      calEl('calEditDay')?.focus?.();
    });
    bindClick('calEditCancel', () => { UI.calEdit = ''; render(); });
    bindClick('calEditSave', () => {
      const x = list[parseInt(UI.calEdit, 10)]?.x;
      const day = E.calendarDateKey(calendarInput('calEditDay')), slot = calendarInput('calEditSlot');
      if (!x || !day || !slot) return toast('请选择有效日期并填写时段');
      UI.calDay = day; closeCalendarForms();
      window.zmLedger(['日程-：' + E.appointmentKey(x), '日程+：' + E.appointmentKey({ ...x, day, slot })]);
      toast('📅 约定已改期');
    });
    $v.querySelectorAll('[data-cal-conflict]').forEach(b => b.onclick = () => {
      const g = dayConflicts[+b.dataset.calConflict], people = g.items.map(({ x }) => `${x.who}（${x.place || '待定'}·${x.what}）`).join('、');
      const prompt = `【日程·修罗场撞车赴约】你在${E.calendarLabel(g.key)}${g.bucket}同时与${people}有约却决定一并赴约！请严格贴合各自人设、阶位与当前好感，写出她们现场撞见后的醋意、暗中较劲与争宠修罗场（绝不NTR玩家），并在<状态更新>中记录醋意变化与撞见记录。`;
      askSheet(prompt, '😈 同时赴约', () => window.zmLedger(g.items.map(({ x }) => '赴约：' + E.appointmentKey(x))), true);
    });
    $v.querySelectorAll('[data-cal-stagger]').forEach(b => b.onclick = () => {
      const g = dayConflicts[+b.dataset.calStagger], result = window.zmStaggerAppointments(g.key, g.bucket);
      toast(result.ok ? '已动用龙脉隐匿令暗中错开行程' : result.err);
    });
    $v.querySelectorAll('[data-cal-party]').forEach(b => b.onclick = () => {
      const items = dayParties[+b.dataset.calParty], first = items[0].x;
      const pNames = items.map(({ x }) => x.who);
      const people = pNames.join('、');
      const pBonds = E.matchBonds ? E.matchBonds(pNames) : [];
      const bondCue = pBonds.length ? `\n羁绊共鸣：${pBonds.map(x => `【${x.name}】${x.cue}`).join('；')}` : '';
      askSheet(`【私宅多人局】${E.calendarLabel(selected)}${first.slot}，我邀请${people}在${first.place}参加${first.what.slice(4)}。${bondCue}\n请按各自人设描写相聚与互动，所有争宠都围绕我展开，绝不NTR玩家。`, '🏠 开启私宅多人局',
        () => window.zmLedger(items.map(({ x }) => '赴约：' + E.appointmentKey(x))), true);
    });
    $v.querySelectorAll('[data-cal-birth]').forEach(b => b.onclick = () =>
      askSheet(`【生日特约】今天是${b.dataset.calBirth}的生日（${E.calendarLabel(selected)}），我特意腾出时间来为她庆生。（得知我专程空出今天陪她过生日，她会流露出怎样的惊喜或嘴硬反应，这场庆生会如何展开？）`, '🎂 为她庆生'));
    $v.querySelectorAll('[data-cal-bgift]').forEach(b => b.onclick = () => {
      UI.girl = b.dataset.calBgift; UI.gOpen = 'gift'; UI.gBag = -1; UI.view = 'girl'; render();
    });
    $v.querySelectorAll('[data-cal-memory]').forEach(b => b.onclick = () => chooseCalendarDay(b.dataset.calMemory, 'calDay-' + b.dataset.calMemory));
    $v.querySelectorAll('[data-cal-world]').forEach(b => b.onclick = () => {
      const e = selectedWorld[+b.dataset.calWorld];
      askSheet(e.prompt, e.title);
    });
    $v.querySelectorAll('[data-cal-city]').forEach(b => b.onclick = () => {
      const e = dayCity[+b.dataset.calCity];
      askSheet(`【城中大事件】${E.calendarLabel(e.day)}，我前往${e.place || '现场'}参加「${e.title}」。${e.desc}（踏入现场后会遇到哪些熟人或风波，局势将如何展开？）`, '📢 前往现场');
    });
    $v.querySelectorAll('[data-cal-city-del]').forEach(b => b.onclick = () =>
      window.zmLedger(['大事件-：' + dayCity[+b.dataset.calCityDel].title]));
    bindClick('calFestClaim', () => {
      const r = window.zmClaimFestBonus();
      if (!r.ok) return toast(r.err);
      if (r.cash) floatMoney(r.cash, '天朝节庆津贴');
      toast('🧧 已领取天朝节庆津贴与免费盲盒抽');
    });
    bindClick('calFestDate', () => askSheet(
      `【节日特约】${E.calendarLabel(selected)}是${dateHoliday}，我想与她共度节日。请贴合彼此关系与东京当地氛围，安排适合这个节日的约会开场。`, '✨ 发起节日特约'));
  }

  function achView(st) {
    const got = Array.isArray(extV().zm_ach) ? extV().zm_ach : [];
    const cards = E.ACHIEVEMENTS_DEF.map(a => {
      const ok = got.includes(a.id);
      return `<div class="ach-card t-${a.tier} ${ok ? '' : 'lk'}"><span class="ach-tag t-${a.tier}">${a.tier} · ¥${fmtMoney(a.reward)} · +${a.xp || 15}XP</span>
        <b style="font-size:13px">${ok ? '🏆 ' : '🔒 '}${esc(a.name)}</b><small style="font-size:11px;color:#8a6a78">${esc(a.desc)}</small></div>`;
    }).join('');
    page('🏆 成就中心', `已解锁 ${got.length}/${E.ACHIEVEMENTS_DEF.length} 项`, `<div class="ach-grid">${cards}</div>`, { back: goBack });
  }

  function walletView(st) {
    const logs = (st.收支 || []).slice().reverse();
    const A = assetD();
    const houseVal = E.HOUSES_DEF.reduce((s, h) => s + (A.houses.includes(h.id) ? h.price : 0), 0);
    const carVal = E.CARS_DEF.reduce((s, c) => s + (A.cars.includes(c.id) ? c.price : 0), 0);
    const shops = window.zmBiz().shops, bizVal = window.zmBizValuation();
    const netWorth = st.钱包 === '∞' ? '∞ 无限资产' : ('¥' + fmtMoney((+st.钱包 || 0) + houseVal + carVal + bizVal));
    const pay = window.zmPaydayInfo ? window.zmPaydayInfo() : { stipend: (st.等级 || 1) * 3000, homes: 0, total: (st.等级 || 1) * 3000 };
    const cap = window.zmSalonCapInfo ? window.zmSalonCapInfo() : { lv: st.等级 || 1, net: 0, cap: 20000, left: 20000, reached: false };
    const body = `<div class="hero"><div class="mv">${st.钱包 === '∞' ? '∞ 无限黑卡' : '¥' + fmtMoney(st.钱包)}</div><div class="ml">2077 人民币实时现金 · 总资产估值 ${netWorth}</div></div>
      <div class="gsec"><h4>📊 资产与额度概览</h4>
        <div class="note" style="margin:0 0 4px">🏠 预设房产估值：¥${fmtMoney(houseVal)}（${A.houses.length} 处）｜ 🚗 载具估值：¥${fmtMoney(carVal)}（${A.cars.length} 辆）</div>
        <div class="note" style="margin:0 0 4px">🏪 名下商铺估值：¥${fmtMoney(bizVal)}（${shops.length} 家店 · 累计营业净利 ¥${fmtMoney(shops.reduce((sum, s) => sum + s.totalProfit, 0))}）</div>
        <div class="note" style="margin:0 0 4px">🐉 每月 1 日预计入账：¥${fmtMoney(pay.total)}（Lv${st.等级} 津贴 ¥${fmtMoney(pay.stipend || 0)} ＋ 房产租金 ¥${fmtMoney(pay.homes || 0)}）</div>
        <div class="note" style="margin:0">🎰 今日翡翠沙龙 VIP 兑付（Lv${cap.lv}）：已净赢 ¥${fmtMoney(Math.max(0, cap.net))} / ¥${fmtMoney(cap.cap)}（剩余 ¥${fmtMoney(cap.left)}）</div>
      </div>
      <div class="item">${logs.length ? logs.map(x => `<div class="rowi"><div class="ri2"><b class="${x.d >= 0 ? 'plus' : 'minus'}">${x.d >= 0 ? '+' : '-'}¥${fmtMoney(Math.abs(x.d))}</b><span class="nmx">${esc(x.why || '收支记录')}</span></div></div>`).join('') : '<div class="empty">暂无收支记录</div>'}</div>`;
    page('💰 钱包明细', '每一笔人民币进出流水与资产估值', body, { back: goBack });
  }

  function meView(st) {
    const body = `<div class="hero"><div class="mv">Lv${st.等级} · ${esc(st.称号)}</div>
        <div class="ml">累计龙脉经验：${st.经验}${st.下一级 ? `（距 Lv${st.等级 + 1} 还差 ${Math.max(0, st.下一级 - st.经验)} XP）` : '（已登顶九天真龙）'}</div></div>
      <div class="gsec"><h4>👑 Lv1 ～ Lv5 权限阶梯与解锁总览</h4>
        ${E.LV_NAME.map((nm, i) => `<div class="perk ${st.等级 >= i + 1 ? 'ok' : ''}"><b>Lv${i + 1}</b> ${esc(nm)}（需 ${E.LV_XP[i]} XP）${st.等级 >= i + 1 ? ' ✅' : ''}<div class="note" style="margin:2px 0 6px">${esc(E.LV_DESC[i])}</div></div>`).join('')}
      </div>
      <div class="gsec"><h4>✨ 龙脉经验获取途径（自由 RP 与玩法全覆盖）</h4>
        <div class="note" style="margin:0">正文有效推进 +${E.TURN_XP || 2}XP/轮（开场0楼免计） ｜ 首次结识新角色 +${E.KNOWN_XP || 3}XP ｜ 每日签到 +${E.SIGN_XP || 5}XP ｜ 商铺营业 +${E.BIZ_SHOP_XP || 3}XP/店（日上限${E.BIZ_DAILY_XP_CAP || 6}XP） ｜ 日程赴约 +${E.APPT_XP || 15}XP ｜ 里程碑突破 +${E.BREAKTHROUGH_XP || 30}XP ｜ 约会结算 +10~50XP（隐藏任务 +15XP）｜ 悬赏与突发战情 +20~85XP ｜ 解锁成就 +15~60XP</div>
      </div>`;
    page('👤 我的龙脉资料', '成长路线与已解锁特权', body, { back: goBack });
  }

  function smsSetView() {
    const cfg = window.zmSmsCfg();
    const useBuiltin = cfg.useBuiltin !== false;
    const defPrompt = (typeof window.zmDefaultPrompt === 'function' ? window.zmDefaultPrompt() : '') || '';
    const curBuiltin = String(cfg.builtinPrompt || '').trim() || defPrompt;
    const curMt = (+cfg.maxTokens > 0) ? +cfg.maxTokens : 0;
    const smsFavCap = typeof cfg.smsFavCap === 'number' ? cfg.smsFavCap : (E.DEFAULT_SMS_FAV_CAP || 5);
    const memoEvery = (cfg.memoEvery === 0 || cfg.memoEvery === '0') ? 0 : (parseInt(cfg.memoEvery, 10) || 20);
    const useWbLore = cfg.useWbLore !== false;
    const syncSocial = cfg.syncSocial !== false;
    const autoOn = cfg.autoOn !== false;
    const autoStatus = n => autoOn ? `已开启 · 每 ${n} 楼自动推送 1 条动态` : '已暂停 · 仅手动点击时触发';
    const autoDm = cfg.autoDm !== false;
    const autoMom = cfg.autoMom !== false;
    const autoGrp = cfg.autoGrp !== false;
    const autoForum = cfg.autoForum !== false;
    const autoCtx = cfg.autoCtx !== false;
    const autoToast = cfg.autoToast !== false;
    const body = `<div class="gsec"><h4>⚙️ 手机全功能 AI 接口（私聊 / 群聊 / 朋友圈 / 匿名论坛 / 商店奇物 / 盲盒口胡）</h4>
      <select id="cfgSrc" style="margin-bottom:8px">
        <option value="follow" ${cfg.source === 'follow' ? 'selected' : ''}>跟随酒馆当前主对话 API</option>
        <option value="deepseek" ${cfg.source === 'deepseek' ? 'selected' : ''}>独立 DeepSeek API</option>
        <option value="custom" ${cfg.source === 'custom' ? 'selected' : ''}>自定义 OpenAI 兼容接口</option>
      </select>
      <div id="cfgBox" style="display:${cfg.source === 'follow' ? 'none' : 'block'}">
        <input id="cfgUrl" value="${esc(cfg.apiUrl)}" placeholder="${cfg.source === 'deepseek' ? 'API Base URL（留空默认 https://api.deepseek.com/v1）' : 'API Base URL（如 https://xxx/v1）'}" style="margin-bottom:6px">
        <input id="cfgKey" type="password" value="${esc(cfg.apiKey)}" placeholder="API Key" style="margin-bottom:6px">
        <div style="display:flex;gap:6px;align-items:center;margin-bottom:6px">
          <input id="cfgMdl" value="${esc(cfg.model)}" placeholder="模型名（可直接拉取选择或手填）" style="flex:1;margin:0">
          <button class="btn sub sm" id="cfgFetchMdl" type="button" style="white-space:nowrap" ${UI.fetchingModels ? 'disabled' : ''}>${UI.fetchingModels ? '⏳ 拉取中…' : '🔄 拉取模型'}</button>
        </div>
        ${UI.fetchedModels.length ? `<select id="cfgMdlSel" style="margin-bottom:6px">
          <option value="">—— 已拉取 ${UI.fetchedModels.length} 个模型，点此选择 ——</option>
          ${UI.fetchedModels.map(m => `<option value="${esc(m)}" ${cfg.model === m ? 'selected' : ''}>${esc(m)}</option>`).join('')}
        </select>` : ''}
        <div class="sec" style="margin:6px 0 8px"><label>最大输出长度（Max Tokens · 选「不限制」则交由模型默认上限，防思考截断与超限报错）</label>
          <div class="chips" style="margin-bottom:6px">${[[0, '不限制（推荐）'], [8192, '8192'], [16384, '16384'], [32768, '32768'], [65536, '65536']].map(([n, lb]) => `<button class="chip ${curMt === n ? 'on' : ''}" type="button" data-mt="${n}">${lb}</button>`).join('')}</div>
          <input id="cfgMtInp" type="number" min="0" max="200000" step="1024" value="${curMt || ''}" placeholder="留空或填 0 = 不限制（不传 max_tokens），或手动输入如 32768">
        </div>
      </div>
      <div class="sdrow" style="margin:6px 0">
        <div><b>🛡️ 内置手机通用提示词</b><small>${useBuiltin ? '已开启 · 防无谓拒答 / 防OOC / 强制纯JSON协议' : '已关闭 · 仅发送各频道任务指令'}</small></div>
        <div style="display:flex;gap:4px">
          <button class="chip" id="cfgBpToggleEdit" type="button">${UI.editBuiltin ? '收起' : '查看/编辑'}</button>
          <button class="chip ${useBuiltin ? 'on' : ''}" id="cfgUseBp" type="button">${useBuiltin ? '已开启' : '开启'}</button>
        </div>
      </div>
      ${UI.editBuiltin ? `<div style="margin-bottom:8px">
        <textarea id="cfgBpText" rows="6" placeholder="内置系统提示词（留空则自动使用默认内置协议）" style="margin-bottom:4px;font-size:12px">${esc(curBuiltin)}</textarea>
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span class="mu" style="font-size:11px">对私聊 / 群聊 / 朋友圈 / 匿名论坛 / 商店与盲盒统一生效</span>
          <button class="linkbtn" id="cfgBpReset" type="button" style="font-size:11px">↺ 恢复默认内置提示词</button>
        </div>
      </div>` : ''}
      <textarea id="cfgExt" rows="2" placeholder="附加提示词（可选，追加在内置提示词之后）" style="margin-bottom:8px">${esc(cfg.extra)}</textarea>
      <button class="btn main" id="cfgSave" style="width:100%">保存接口配置</button>
    </div>
    <div class="gsec"><h4>🔗 小手机 ↔ 正文深度耦合设置</h4>
      <div class="note" style="margin:0 0 8px">私聊/群聊（最多4位出场角色）/朋友圈实时读取「媚华国际 + 社会全景 + 演绎要求」背景与涉事角色<b>全量世界书人设</b> + 近 3 层总结与最新 1 楼正文；聊天支持<b>滚动记忆摘要</b>与<b>按正文相关性智能筛选注入</b>（常规最多 4 位私聊 + 2 个活跃群 + 手动钉选必进）！</div>
      <div class="sec" style="margin-top:4px"><label>私聊每日好感上限（每角色每天 · 独立于正文额度，仍守 25/50/75 破防卡点）</label>
        <div class="chips">${[[0, '关闭(0)'], [3, '+3'], [5, '+5（推荐）'], [8, '+8'], [-1, '不限']].map(([n, lb]) => `<button class="chip ${smsFavCap === n ? 'on' : ''}" type="button" data-sfc="${n}">${lb}</button>`).join('')}</div>
      </div>
      <div class="sec" style="margin-top:6px"><label>私聊 / 群聊自动滚动总结周期（1M 大上下文可调大或选手动，滑窗自动同步放宽）</label>
        <div class="chips" style="margin-bottom:6px">${[[20, '20条（推荐）'], [40, '40条'], [60, '60条'], [100, '100条'], [0, '仅手动(0)']].map(([n, lb]) => `<button class="chip ${memoEvery === n ? 'on' : ''}" type="button" data-mev="${n}">${lb}</button>`).join('')}</div>
        <div style="display:flex;gap:6px;align-items:center">
          <input id="cfgMemoInp" type="number" min="0" max="500" step="10" value="${memoEvery}" placeholder="填 6～500（0 表示仅手动总结）" style="flex:1;margin:0">
          <button class="btn sub sm" id="cfgMemoSave" type="button" style="white-space:nowrap">应用周期</button>
        </div>
      </div>
      <div class="sec" style="margin-top:6px"><label>双向记忆与设定同步</label>
        <div class="chips">
          <button class="chip ${useWbLore ? 'on' : ''}" type="button" data-atog="useWbLore">📚 读取世界书人设</button>
          <button class="chip ${autoCtx ? 'on' : ''}" type="button" data-atog="autoCtx">📖 同步近期正文</button>
          <button class="chip ${syncSocial ? 'on' : ''}" type="button" data-atog="syncSocial">🔄 朋友圈/群聊/论坛发帖回传正文</button>
        </div>
      </div>
    </div>
    <div class="gsec"><h4>🔔 小手机后台自动活跃（默认开启 · 方案A单抽省流）</h4>
      <div class="note" style="margin:0 0 8px">每推进指定 AI 楼层，自动发起 <b>1 次</b>后台请求，从已开启的频道中智能随机挑 1 项活跃（已结识角色主动私信 / 朋友圈新动态 / 城区群聊八卦 / 东京匿名论坛热帖），并显示红点与轻提示。</div>
      <div class="sdrow"><div><b>后台自动活跃总开关</b><small id="autoStatus">${autoStatus(cfg.autoEvery)}</small></div><button class="chip ${autoOn ? 'on' : ''}" id="autoOnBtn">${autoOn ? '已开启' : '开启'}</button></div>
      <form class="sec" id="autoEveryForm" style="margin-top:8px"><label for="autoEveryInput">触发间隔（AI 回复楼数，默认 5 楼）</label>
        <div style="display:flex;align-items:center;gap:8px">
          <input id="autoEveryInput" type="number" inputmode="numeric" min="1" step="1" required value="${cfg.autoEvery}" style="flex:1;min-width:0;margin:0">
          <button class="btn sub sm" type="submit" style="white-space:nowrap">应用间隔</button>
        </div>
      </form>
      <div class="sec" style="margin-top:6px"><label>自动活跃频道与行为</label>
        <div class="chips">
          <button class="chip ${autoDm ? 'on' : ''}" data-atog="autoDm">💬 主动私信</button>
          <button class="chip ${autoMom ? 'on' : ''}" data-atog="autoMom">🌸 朋友圈</button>
          <button class="chip ${autoGrp ? 'on' : ''}" data-atog="autoGrp">📡 城区群聊</button>
          <button class="chip ${autoForum ? 'on' : ''}" data-atog="autoForum">📰 匿名论坛</button>
          <button class="chip ${autoCtx ? 'on' : ''}" data-atog="autoCtx">📖 带近期主线剧情</button>
          <button class="chip ${autoToast ? 'on' : ''}" data-atog="autoToast">🔔 弹窗轻提示</button>
        </div>
      </div>
      <div class="sec" style="margin-top:6px"><label>预设小总结标签名（选填，留空全自动兼容）</label>
        <input id="cfgSumTag" value="${esc(cfg.sumTag || '')}" placeholder="留空自动识别 <summary>/<小总结>/<摘要>，无标签则自动截取近2楼干净正文" style="margin-bottom:6px">
      </div>
      <div class="actions" style="margin-top:8px">
        <button class="btn sub" id="cfgSumSave" style="flex:1">保存标签设置</button>
        <button class="btn main" id="autoTestBtn" style="flex:1.2">⚡ 立即试触发一次</button>
      </div>
    </div>`;
    page('💬 AI 接口设置', '控制私聊、群聊、朋友圈、匿名论坛、后台自动活跃与商店/盲盒 AI 脑洞', body, { back: goBack });
    document.getElementById('cfgSrc').onchange = e => {
      const v = e.target.value;
      document.getElementById('cfgBox').style.display = v === 'follow' ? 'none' : 'block';
      const urlEl = document.getElementById('cfgUrl');
      if (urlEl) urlEl.placeholder = v === 'deepseek' ? 'API Base URL（留空默认 https://api.deepseek.com/v1）' : 'API Base URL（如 https://xxx/v1）';
    };
    const selEl = document.getElementById('cfgMdlSel');
    if (selEl) selEl.onchange = e => {
      if (e.target.value) {
        const mEl = document.getElementById('cfgMdl');
        if (mEl) mEl.value = e.target.value;
        window.zmSmsSaveCfg({ model: e.target.value });
        toast('✅ 已选用并保存模型：' + e.target.value);
      }
    };
    const fetchBtn = document.getElementById('cfgFetchMdl');
    if (fetchBtn) fetchBtn.onclick = async () => {
      const src = document.getElementById('cfgSrc').value;
      const apiUrl = (document.getElementById('cfgUrl').value || '').trim();
      const apiKey = (document.getElementById('cfgKey').value || '').trim();
      const curMdl = (document.getElementById('cfgMdl').value || '').trim();
      // 先暂存当前输入的 URL/Key 防止刷新视图丢失
      window.zmSmsSaveCfg({ source: src, apiUrl, apiKey, model: curMdl, extra: (document.getElementById('cfgExt').value || '').trim() });
      UI.fetchingModels = true; render();
      const r = await window.zmFetchModels({ source: src, apiUrl, apiKey });
      UI.fetchingModels = false;
      if (r && r.ok && r.models && r.models.length) {
        UI.fetchedModels = r.models;
        if (!curMdl) {
          const best = r.models.find(m => /chat|gpt-4o-mini|gemini.*flash|deepseek-chat|claude.*haiku/i.test(m)) || r.models[0];
          window.zmSmsSaveCfg({ model: best });
        }
        toast(`✅ 成功拉取 ${r.models.length} 个模型，可在下方下拉框选择`);
      } else {
        toast('⚠️ 拉取模型失败：' + ((r && r.err) || '请检查地址、Key 或接口跨域权限'));
      }
      render();
    };
    $v.querySelectorAll('[data-mt]').forEach(b => b.onclick = () => {
      const mt = +b.dataset.mt || 0;
      window.zmSmsSaveCfg({ maxTokens: mt });
      toast(mt ? `✅ 已将最大输出长度设为 ${mt}` : '✅ 已设为不限制（由接口默认上限决定）');
      render();
    });
    const bpEditBtn = document.getElementById('cfgBpToggleEdit');
    if (bpEditBtn) bpEditBtn.onclick = () => { UI.editBuiltin = !UI.editBuiltin; render(); };
    const bpUseBtn = document.getElementById('cfgUseBp');
    if (bpUseBtn) bpUseBtn.onclick = () => {
      window.zmSmsSaveCfg({ useBuiltin: !useBuiltin });
      toast(!useBuiltin ? '🛡️ 已开启内置手机通用提示词' : '已关闭内置手机通用提示词');
      render();
    };
    const bpResetBtn = document.getElementById('cfgBpReset');
    if (bpResetBtn) bpResetBtn.onclick = () => {
      window.zmSmsSaveCfg({ builtinPrompt: '' });
      toast('↺ 已恢复默认内置提示词');
      render();
    };
    document.getElementById('cfgSave').onclick = () => {
      const patch = {
        source: document.getElementById('cfgSrc').value,
        apiUrl: document.getElementById('cfgUrl').value.trim(),
        apiKey: document.getElementById('cfgKey').value.trim(),
        model: document.getElementById('cfgMdl').value.trim(),
        extra: document.getElementById('cfgExt').value.trim(),
        sumTag: (document.getElementById('cfgSumTag').value || '').trim()
      };
      const mtEl = document.getElementById('cfgMtInp');
      if (mtEl) {
        const mv = parseInt(mtEl.value, 10);
        patch.maxTokens = (isFinite(mv) && mv > 0) ? Math.min(200000, Math.max(256, mv)) : 0;
      }
      const bpEl = document.getElementById('cfgBpText');
      if (bpEl) {
        const bpVal = bpEl.value.trim();
        patch.builtinPrompt = (bpVal === defPrompt.trim()) ? '' : bpVal;
      }
      const memoEl = document.getElementById('cfgMemoInp');
      if (memoEl) {
        const mv2 = parseInt(memoEl.value, 10);
        patch.memoEvery = (!isFinite(mv2) || mv2 <= 0) ? 0 : Math.min(500, Math.max(6, mv2));
      }
      window.zmSmsSaveCfg(patch);
      toast('✅ 接口设置已保存');
    };
    $v.querySelectorAll('[data-sfc]').forEach(b => b.onclick = () => {
      const n = +b.dataset.sfc;
      window.zmSmsSaveCfg({ smsFavCap: n });
      toast(n === 0 ? '已关闭私聊自动好感变动' : (n < 0 ? '已设为私聊好感不限（仍受破防卡点保护）' : `已设为每角色每日私聊好感上限 +${n}`));
      render();
    });
    $v.querySelectorAll('[data-mev]').forEach(b => b.onclick = () => {
      const n = +b.dataset.mev;
      window.zmSmsSaveCfg({ memoEvery: n });
      toast(n === 0 ? '✅ 已设为仅手动总结（小手机保留超长原文滑窗）' : `✅ 已设为每 ${n} 条自动滚动总结`);
      render();
    });
    const mevSaveBtn = document.getElementById('cfgMemoSave');
    if (mevSaveBtn) mevSaveBtn.onclick = () => {
      const el = document.getElementById('cfgMemoInp');
      const v = parseInt(el ? el.value : '', 10);
      const next = (!isFinite(v) || v <= 0) ? 0 : Math.min(500, Math.max(6, v));
      window.zmSmsSaveCfg({ memoEvery: next });
      toast(next === 0 ? '✅ 已设为仅手动总结' : `✅ 已将自动滚动总结周期设为每 ${next} 条`);
      render();
    };
    document.getElementById('autoOnBtn').onclick = () => { window.zmSmsSaveCfg({ autoOn: !autoOn }); render(); toast(!autoOn ? '🔔 已开启后台自动活跃' : '已暂停后台自动活跃'); };
    document.getElementById('autoEveryForm').onsubmit = e => {
      e.preventDefault();
      const input = document.getElementById('autoEveryInput');
      const n = Number(input.value);
      if (!Number.isSafeInteger(n) || n < 1) { toast('请输入大于 0 的有效整数楼数'); return; }
      window.zmSmsSaveCfg({ autoEvery: n });
      input.value = String(n);
      document.getElementById('autoStatus').textContent = autoStatus(n);
      toast(`已设为每 ${n} 楼触发`);
    };
    $v.querySelectorAll('[data-atog]').forEach(b => b.onclick = () => { const k = b.dataset.atog; window.zmSmsSaveCfg({ [k]: !(cfg[k] !== false) }); render(); });
    document.getElementById('cfgSumSave').onclick = () => {
      window.zmSmsSaveCfg({ sumTag: (document.getElementById('cfgSumTag').value || '').trim() });
      toast('✅ 小总结标签设置已保存');
    };
    document.getElementById('autoTestBtn').onclick = async () => {
      toast('⚡ 正在模拟后台活跃推送…');
      const r = await window.zmAutoTick(true);
      if (r && r.ok) {
        const lb = r.action === 'dm' ? `💬 ${r.who || '角色'} 发来私信` : (r.action === 'mom' ? `🌸 朋友圈更新了 ${r.count || 1} 条动态` : (r.action === 'forum' ? `📰 匿名论坛刷出 ${r.count || 1} 条热帖` : `📡 ${r.name || '群聊'} 有新消息`));
        toast('✅ 触发成功：' + lb);
      } else {
        toast('⚠️ 未触发：' + ((r && (r.err || r.skipped)) || '请检查 AI 接口配置'));
      }
      render();
    };
  }

  function rosterView(st) {
    const groups = E.charRosterGroups ? E.charRosterGroups() : { games: [], anime: { id: 'anime_all', name: '番剧角色', members: [] } };
    const savedList = window.zmDisabledChars ? window.zmDisabledChars() : (st.disabledChars || []);
    const savedSet = new Set(savedList);
    if (!UI.rosterDraft) {
      UI.rosterDraft = {};
      savedList.forEach(n => { UI.rosterDraft[n] = true; });
    }
    const draft = UI.rosterDraft;
    const allNames = E.CHARS_DEF.map(x => x[0]);
    const q = (UI.rosterQ || '').trim().toLowerCase();
    const curOff = allNames.filter(n => !!draft[n]);
    const curOn = allNames.length - curOff.length;
    let addedOn = 0, addedOff = 0;
    allNames.forEach(n => {
      const wasOff = savedSet.has(n), nowOff = !!draft[n];
      if (wasOff && !nowOff) addedOn++;
      if (!wasOff && nowOff) addedOff++;
    });
    const dirty = addedOn > 0 || addedOff > 0;

    const renderGrp = (gid, title, members, isAnime) => {
      const matched = !q ? members : members.filter(m =>
        m.name.toLowerCase().includes(q) || (m.series || title).toLowerCase().includes(q));
      if (q && !matched.length) return '';
      const onCnt = members.filter(m => !draft[m.name]).length;
      const isOpen = !!UI.rosterOpen[gid] || !!q;
      const chkCls = onCnt === members.length ? 'all' : (onCnt > 0 ? 'part' : '');
      const chkTxt = onCnt === members.length ? '✓' : (onCnt > 0 ? '−' : '');
      const bodyHtml = isOpen
        ? `<div class="rst-bd">${matched.map(m => {
          const on = !draft[m.name];
          return `<button type="button" class="rst-c ${on ? 'on' : 'off'}" data-rc="${esc(m.name)}">${esc(m.name)}${isAnime ? ` <small>${esc(m.series)}</small>` : ''}</button>`;
        }).join('')}</div>`
        : '';
      return `<div class="rst-grp ${onCnt === 0 ? 'off' : ''}">
        <div class="rst-hd" data-rexp="${esc(gid)}">
          <span class="rst-chk ${chkCls}" data-rgrp="${esc(gid)}" title="${onCnt === members.length ? '点击关闭整组' : '点击开启整组'}">${chkTxt}</span>
          <span class="rst-nm">${esc(title)}</span>
          <span class="rst-cnt">${onCnt}/${members.length}</span>
          <span class="rst-exp">${isOpen ? '▾' : '▸'}</span>
        </div>${bodyHtml}</div>`;
    };

    const gamesHtml = groups.games.map(g => renderGrp('g_' + g.id, g.name, g.members, false)).join('');
    const animeHtml = renderGrp('anime_all', '番剧角色（含全部番剧与客串）', groups.anime.members, true);
    const prof = window.zmProfile ? window.zmProfile() : (st.profile || null);
    const profHtml = `<details class="gsec" style="margin-top:8px"><summary style="cursor:pointer;font-weight:700;font-size:13px;color:#d4547f">📜 主角开局档案（选填微调）</summary>
      <div style="margin-top:8px;display:grid;gap:7px">
        <input id="rpId" value="${esc((prof && prof.identity) || '')}" placeholder="表层身份（如：浮空神州空降交流生）">
        <input id="rpAge" value="${esc((prof && prof.age) || '')}" placeholder="年龄（如：21岁）">
        <input id="rpAura" value="${esc((prof && prof.aura) || '')}" placeholder="气质与风格（如：温润从容、慵懒腹黑）">
        <input id="rpCall" value="${esc((prof && prof.callPref) || '')}" placeholder="私下称呼偏好（如：先生 / 公子 / 大人）">
        <button type="button" class="btn sub sm" id="rpSave">💾 保存主角档案</button>
      </div>
    </details>`;

    const stickTxt = dirty
      ? `待应用变更：${addedOn ? `<b>+${addedOn} 重新开启</b>` : ''}${addedOn && addedOff ? ' · ' : ''}${addedOff ? `<b>-${addedOff} 关闭隐藏</b>` : ''}<br>将同步开关对应世界书条目`
      : `当前已启用 <b>${curOn}/${allNames.length}</b> 位角色 · 世界书已同步`;

    const body = `<div class="gsec" style="margin-top:0">
        <h4>🎭 启用池与世界书双向同步</h4>
        <div class="note" style="margin:0">关闭的角色会同步关闭其世界书条目并在预约、地图、群聊、商铺与盲盒中隐藏；半路重新开启将立即恢复对应世界书条目与原有好感进度。每个聊天存档独立生效，互不串台。</div>
        <div class="searchbar" style="margin-top:8px"><input id="rstSearch" value="${esc(UI.rosterQ)}" placeholder="🔍 搜索角色名或作品名…"></div>
        <div class="rst-bar">
          <button type="button" class="btn sub sm" id="rstAllOn">✨ 全开 (${allNames.length})</button>
          <button type="button" class="btn sub sm" id="rstGames">🎮 仅二游</button>
          <button type="button" class="btn sub sm" id="rstAnime">📺 仅番剧</button>
          <button type="button" class="btn sub sm" id="rstReset">↩ 撤销改动</button>
        </div>
      </div>
      <div class="rst-ttl">🎮 二游作品（按作品分类）</div>
      ${gamesHtml || '<div class="empty">无匹配二游角色</div>'}
      <div class="rst-ttl">📺 番剧角色（统一大类）</div>
      ${animeHtml || '<div class="empty">无匹配番剧角色</div>'}
      ${profHtml}
      <div class="rst-stick">
        <div class="tx">${stickTxt}</div>
        <button type="button" class="btn main sm" id="rstApply" ${UI.rosterBusy ? 'disabled' : ''}>${UI.rosterBusy ? '⏳ 同步中…' : (dirty ? '✨ 应用并同步世界书' : '🔄 立即同步世界书')}</button>
      </div>`;

    page('🎭 角色池与世界书', `已启用 ${curOn}/${allNames.length} 位 · 随时半路开关`, body, { back: () => { UI.rosterDraft = null; goBack(); } });

    const gsMap = {};
    groups.games.forEach(g => { gsMap['g_' + g.id] = g.members.map(m => m.name); });
    gsMap['anime_all'] = groups.anime.members.map(m => m.name);

    const sq = document.getElementById('rstSearch');
    if (sq) sq.oninput = e => {
      UI.rosterQ = e.target.value;
      UI._wantScroll = $v.scrollTop || 0;
      render();
      const i = document.getElementById('rstSearch');
      if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); }
    };
    const keepScrollRender = () => { UI._wantScroll = $v.scrollTop || 0; render(); };
    document.getElementById('rstAllOn').onclick = () => { UI.rosterDraft = {}; keepScrollRender(); };
    document.getElementById('rstGames').onclick = () => {
      const next = {};
      groups.anime.members.forEach(m => { next[m.name] = true; });
      UI.rosterDraft = next; keepScrollRender();
    };
    document.getElementById('rstAnime').onclick = () => {
      const next = {};
      groups.games.forEach(g => g.members.forEach(m => { next[m.name] = true; }));
      UI.rosterDraft = next; keepScrollRender();
    };
    document.getElementById('rstReset').onclick = () => { UI.rosterDraft = null; keepScrollRender(); };
    $v.querySelectorAll('[data-rgrp]').forEach(el => el.onclick = ev => {
      ev.stopPropagation();
      const names = gsMap[el.dataset.rgrp] || [];
      const onCnt = names.filter(n => !draft[n]).length;
      const turnOn = onCnt < names.length;
      names.forEach(n => { if (turnOn) delete draft[n]; else draft[n] = true; });
      keepScrollRender();
    });
    $v.querySelectorAll('[data-rexp]').forEach(el => el.onclick = () => {
      const gid = el.dataset.rexp;
      UI.rosterOpen[gid] = !UI.rosterOpen[gid];
      keepScrollRender();
    });
    $v.querySelectorAll('[data-rc]').forEach(el => el.onclick = () => {
      const n = el.dataset.rc;
      if (draft[n]) delete draft[n]; else draft[n] = true;
      keepScrollRender();
    });
    const rps = document.getElementById('rpSave');
    if (rps) rps.onclick = () => {
      if (!window.zmSaveProfile) return;
      const ok = window.zmSaveProfile({
        identity: (document.getElementById('rpId').value || '').trim(),
        age: (document.getElementById('rpAge').value || '').trim(),
        aura: (document.getElementById('rpAura').value || '').trim(),
        callPref: (document.getElementById('rpCall').value || '').trim()
      });
      toast(ok ? '✅ 主角档案已保存并同步至状态栏' : '⚠️ 保存失败，请重试');
    };
    document.getElementById('rstApply').onclick = async () => {
      if (UI.rosterBusy || !window.zmSetDisabledChars) return;
      UI.rosterBusy = true; keepScrollRender();
      try {
        const nextDis = allNames.filter(n => !!draft[n]);
        const res = await window.zmSetDisabledChars(nextDis);
        UI.rosterBusy = false;
        UI.rosterDraft = null;
        if (res && res.ok) {
          toast(`✅ 已启用 ${res.enabledCount}/${allNames.length} 位角色${res.wbTouched ? '，并同步更新世界书条目！' : '（世界书已是最新状态）'}`);
        } else {
          toast('⚠️ ' + ((res && res.err) || '同步失败'));
        }
        render();
      } catch (e) {
        UI.rosterBusy = false;
        toast('⚠️ 同步异常：' + ((e && e.message) || e));
        render();
      }
    };
  }

  function cheatView(st) {
    const activeCnt = activeRosterCount(st);
    const ch = cheatD();
    const curCap = typeof ch.favCap === 'number' ? ch.favCap : (E.DEFAULT_FAV_CAP || 20);
    const row = (id, title, sub, on) => `<div class="sdrow"><div><b>${title}</b><small>${sub}</small></div><button class="chip ${on ? 'on' : ''}" id="${id}">${on ? '已开启' : '开启'}</button></div>`;
    const body = `<div class="gsec"><h4>🔒 好感度限制器 & 破防卡点</h4>
      <div class="note" style="margin:0 0 8px">防止单回合直接攻略，同时兼顾 ${activeCnt} 人多线爽感：每名角色每天通过正文剧情最多上涨以下上限（私聊、送礼、约会保底与签证不占正文额度）；到 25 / 50 / 75 节点触发突破剧情升阶，撞线溢出最多暂存 +${E.FAV_OVERFLOW_MAX || 10} 并在突破时随 +${E.BREAKTHROUGH_FAV || 3} 心动好感一并释放。</div>
      <div class="chips" style="margin-bottom:8px">
        ${[[10, '10（慢热）'], [20, '20（标准·推荐）'], [35, '35（爽快）'], [0, '无限制']].map(([v, l]) => `<button class="chip ${curCap === v ? 'on' : ''}" data-fcap="${v}">${l}</button>`).join('')}
      </div>
      ${row('cSkipGate', '无视 25/50/75 破防卡点', '开启后好感不会卡在 25/50/75，可直接一路冲满', !!ch.skipGate)}
    </div>
    <div class="gsec"><h4>🔑 龙傲天模式（原版金手指开关）</h4>
      ${row('cMoney', '无限真龙黑卡（余额 ∞）', '约会、包场、买房买车、盲盒全部免单', ch.infMoney)}
      ${row('cLv', '一键直通满级 Lv5', '立即解锁纯血拜帖、四阶主母与多人同场（约会尺度仍按各角色防线解锁）', ch.maxLv)}
      ${row('cMenu', '全服装 / 全侍奉无视等级与防线', `Lv1 或 0 好感也能立即解锁全部称呼、${OUTFIT_TOTAL} 套整装、${MIX_TOTAL} 款混搭与 ${ACT_TOTAL} 项侍奉`, ch.unlockAllMenu)}
      ${row('cAll', `当前已启用 ${activeCnt} 名角色立即结识`, '全部已启用角色加入可私信与档案列表', ch.unlockAll)}
    </div>
    <div class="gsec"><h4>⚡ 一键快捷发放</h4>
      <div class="cgrid">
        <button class="ccard" id="cAdd1w"><b>💰 +¥10,000</b><small>发一笔小钱</small></button>
        <button class="ccard" id="cAdd10w"><b>💎 +¥100,000</b><small>买车买房启动金</small></button>
        <button class="ccard" id="cAddXp"><b>✨ +300 经验</b><small>快速提升龙脉等级</small></button>
        <button class="ccard" id="cFree10"><b>🎰 +10次免费抽</b><small>心动盲盒十连畅抽</small></button>
        <button class="ccard" id="cClearJ"><b>🕊️ 清全员醋意</b><small>平息所有修罗场</small></button>
        <button class="ccard" id="cRepair"><b>🛠️ 补写最新楼层</b><small>AI漏写状态更新时点此</small></button>
      </div>
    </div>`;
    page('🔑 金手指与节奏设置', '随时调整好感节奏，体验慢热养成或无双爽玩', body, { back: goBack });
    $v.querySelectorAll('[data-fcap]').forEach(b => b.onclick = () => {
      const v = +b.dataset.fcap;
      window.zmCheatSave({ favCap: v });
      toast(`🔒 每日好感上限已设为：${v === 0 ? '无限制' : '+' + v + '/天'}`);
    });
    document.getElementById('cSkipGate').onclick = () => window.zmCheatSave({ skipGate: !ch.skipGate });
    document.getElementById('cMoney').onclick = () => window.zmCheatSave({ infMoney: !ch.infMoney });
    document.getElementById('cLv').onclick = () => window.zmCheatSave({ maxLv: !ch.maxLv });
    document.getElementById('cMenu').onclick = () => window.zmCheatSave({ unlockAllMenu: !ch.unlockAllMenu });
    document.getElementById('cAll').onclick = () => window.zmCheatSave({ unlockAll: !ch.unlockAll });
    document.getElementById('cAdd1w').onclick = () => { window.zmLedger(['钱包：+10000（龙傲天特拨）']); floatMoney(10000, '特拨'); };
    document.getElementById('cAdd10w').onclick = () => { window.zmLedger(['钱包：+100000（天朝御赐经费）']); floatMoney(100000, '御赐'); };
    document.getElementById('cAddXp').onclick = () => { window.zmLedger(['经验：300']); toast('✨ 经验 +300'); };
    document.getElementById('cFree10').onclick = () => { patchExt(vv => { vv.zm_free_pull = (+vv.zm_free_pull || 0) + 10; }); toast('🎰 已发放 10 次免费盲盒抽！'); render(); };
    document.getElementById('cClearJ').onclick = () => { window.zmLedger(['清醋意：1']); toast('🕊️ 全员醋意已清空'); };
    document.getElementById('cRepair').onclick = () => window.zmRepairLast();
  }

  function fmtTs(ts) {
    if (!ts) return '尚未检查';
    try {
      const d = new Date(ts);
      if (!isFinite(d.getTime())) return '尚未检查';
      const pad = n => String(n).padStart(2, '0');
      return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
    } catch (e) { return '尚未检查'; }
  }

  function backupView(st) {
    const m = window.zmBackupMeta ? window.zmBackupMeta() : { knownCount: 0, ledgerCount: 0, dmCount: 0, grpCount: 0, momCount: 0, forumCount: 0, shopCount: 0, varKeys: 0 };
    const expTxt = UI.bkpOut || '';
    const backups = window.zmFavBackups();
    const backupTime = s => new Date(s.t).toLocaleString('zh-CN', { hour12: false });
    const body = `<div class="bkp-stats">
      <div class="bkp-stat"><b>${m.knownCount}</b><small>已结识佳人</small></div>
      <div class="bkp-stat"><b>${m.ledgerCount}</b><small>终端账本条</small></div>
      <div class="bkp-stat"><b>${m.dmCount}</b><small>私聊消息数</small></div>
      <div class="bkp-stat"><b>${m.grpCount}</b><small>群聊消息数</small></div>
      <div class="bkp-stat"><b>${m.momCount}/${m.forumCount || 0}</b><small>朋友圈/论坛</small></div>
      <div class="bkp-stat"><b>${m.shopCount}</b><small>名下商铺数</small></div>
    </div>
    <div class="bkp-box">
      <h4>💗 好感自动备份</h4>
      <div class="note" style="margin-bottom:8px">本聊天保留最近 3 份不同的有效进度。好感异常时，先等原聊天加载完毕，点击「重算同步状态」。仍有缺失再选择备份。</div>
      ${backups.map((s, i) => `<button class="mrow" id="bkpFav${i}" ${s.missing.length ? '' : 'disabled'}>
        <span>${backupTime(s)}<small>${s.at == null ? '升级前' : '共 ' + esc(s.at) + ' 楼'} · ${Object.keys(s.bonds).length} 人 · ${s.missing.length ? '可补回 ' + s.missing.length + ' 人 ›' : '无需补回'}</small></span>
      </button>`).join('') || '<div class="note">获得好感后会在这里自动备份。</div>'}
      <button class="btn sub" id="bkpRecomputeBtn">🔧 重算同步状态</button>
    </div>
    <div class="bkp-box">
      <h4>📤 导出完整龙脉存档（含私聊 / 群聊 / 商铺 / 资产 / 签到）</h4>
      <div class="note" style="margin:0 0 8px">打包 ${m.varKeys} 项手机变量，包含账本与好感备份。存档码不含酒馆正文，换设备时请一并迁移原聊天。</div>
      <div class="actions" style="margin:0 0 8px">
        <button class="btn main" id="bkpExportBtn">📋 生成并复制存档码</button>
      </div>
      ${expTxt ? `<textarea id="bkpOutTa" class="bkp-ta" readonly>${esc(expTxt)}</textarea>` : ''}
    </div>
    <div class="bkp-box">
      <h4>📥 导入龙脉存档码</h4>
      <textarea id="bkpInTa" class="bkp-ta" placeholder="将导出的 ZM_TOKYO_SAVE JSON 存档码完整粘贴到此处…">${esc(UI.bkpIn || '')}</textarea>
      <div class="actions" style="margin-top:8px">
        <button class="btn main" id="bkpImportBtn">📥 校验并导入存档</button>
      </div>
      <div class="note" style="margin-top:6px">⚠️ 导入会用存档码中的龙脉手机数据覆盖当前聊天的手机变量，但不会改动正文楼层与其他插件变量。</div>
    </div>`;

    page('💾 存档备份与迁移', '完整备份账本、聊天记录、商铺与资产', body, { back: goBack });

    backups.forEach((s, i) => {
      if (!s.missing.length) return;
      document.getElementById('bkpFav' + i).onclick = () => {
        const preview = s.missing.slice(0, 5).join('、') + (s.missing.length > 5 ? '等' : '');
        confirmSheet('补回好感进度', `${backupTime(s)}\n将为${preview}共 ${s.missing.length} 人补回好感、溢出、阶段和突破。保留当前更高进度，不重复发放经验。恢复记录会记在当前楼层。`, '确认补回', () => {
          const res = window.zmRestoreFav(s.t);
          if (!res.ok) return toast(res.err);
          toast(res.pending ? '已写入账本，等待聊天重新同步' : `已补回 ${res.count} 人的好感进度`);
          render();
        });
      };
    });
    const expBtn = document.getElementById('bkpExportBtn');
    if (expBtn) expBtn.onclick = () => {
      if (!window.zmExportSave) return toast('当前宿主页不支持导出');
      const code = window.zmExportSave();
      if (!code) return toast('暂时无法读取手机数据，请稍后重试');
      UI.bkpOut = code;
      render();
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(code).then(() => toast('✅ 存档码已生成并复制到剪贴板')).catch(() => toast('✅ 存档码已生成，请全选复制下方文本'));
        } else {
          toast('✅ 存档码已生成，请全选复制下方文本');
        }
      } catch (e) { toast('✅ 存档码已生成，请全选复制下方文本'); }
    };
    const recBtn = document.getElementById('bkpRecomputeBtn');
    if (recBtn) recBtn.onclick = () => {
      if (window.zmRecompute() === false) return toast('聊天暂时无法同步，已保留原进度，稍后自动重试');
      toast('🔧 已强制重算状态并同步至世界书变量');
      render();
    };
    const inTa = document.getElementById('bkpInTa');
    if (inTa) inTa.oninput = e => { UI.bkpIn = e.target.value; };
    const impBtn = document.getElementById('bkpImportBtn');
    if (impBtn) impBtn.onclick = () => {
      const raw = (inTa ? inTa.value : UI.bkpIn || '').trim();
      if (!raw) return toast('请先粘贴 ZM_TOKYO_SAVE 存档码');
      if (!window.zmImportSave) return toast('当前宿主页不支持导入');
      const res = window.zmImportSave(raw);
      if (!res || !res.ok) return toast('❌ ' + ((res && res.err) || '导入失败'));
      UI.bkpIn = '';
      toast(res.pending ? '存档已导入，等待聊天重新同步' : `✅ 存档导入成功！已恢复 ${res.keyCount} 项终端数据（结识 ${res.knownCount} 人）`);
      render();
    };
  }

  function updateView() {
    const info = window.zmUpdateInfo ? window.zmUpdateInfo() : {
      ver: '3.9.1', build: '', hasCache: false, cachedVer: '', cachedBuild: '', cachedSize: 0,
      hasPending: false, forcePending: false, lastCheckAt: 0, lastSource: '', lastStatus: '', lastCommit: null
    };
    const busy = UI.updBusy;
    const res = UI.updRes;
    const statusLabel = {
      updated: '已下载新版（待刷新生效）',
      pending: '新版已在缓存中（待刷新生效）',
      forced: '已强制重拉最新整包（待刷新生效）',
      latest: '已是最新版本',
      error: '检查失败'
    };
    const engBadge = info.cacheEngine === 'IndexedDB' ? 'IndexedDB 大容量缓存' : 'localStorage 本地缓存';
    const cacheText = !info.hasCache
      ? '暂未检测到在线缓存（点下方按钮可立即拉取）'
      : info.hasPending
        ? `✨ 已写入 v${info.cachedVer || info.ver}${info.cachedBuild ? ' (' + info.cachedBuild + ')' : ''} · ${Math.round(info.cachedSize / 1024)} KB · ${engBadge}（待生效）`
        : `v${info.cachedVer || info.ver}${info.cachedBuild ? ' (' + info.cachedBuild + ')' : ''} · ${Math.round(info.cachedSize / 1024)} KB · ${engBadge}（与当前一致）`;

    const reloadBanner = info.hasPending ? `
      <div class="gsec" id="updPendingBox" style="border:1px solid rgba(16,185,129,.45)">
        <h4>🎉 新版本已写入本地缓存</h4>
        <div class="note" style="margin:0 0 8px">
          ${info.forcePending
            ? `已强制重新拉取 v${esc(info.cachedVer || info.ver)}${info.cachedBuild ? ' (' + esc(info.cachedBuild) + ')' : ''} 并覆盖本地缓存，点击下方按钮可免刷新热应用。`
            : `检测到新版本 v${esc(info.cachedVer || info.ver)}${info.cachedBuild ? ' (' + esc(info.cachedBuild) + ')' : ''}（当前运行 v${esc(info.ver)}${info.build ? ' (' + esc(info.build) + ')' : ''}），推荐优先点击免刷新热应用。`}
        </div>
        <div class="actions" style="margin:0">
          <button class="btn main" id="updHotApply" style="flex:1.2">⚡ 免刷新立即热应用</button>
          <button class="btn sub" id="updReload" style="flex:1">🔄 刷新整页</button>
        </div>
        <div class="note" style="margin:6px 0 0;opacity:.85">热应用会直接平滑替换手机实例，不会中断酒馆聊天或刷新页面。</div>
      </div>` : '';

    let resHtml = '';
    if (res) {
      const headline = !res.ok
        ? `⚠️ ${esc(res.err || '检查更新失败')}`
        : res.status === 'forced'
          ? `✅ 已强制重拉最新整包：v${esc(res.remoteVer || info.ver)}${res.remoteBuild ? ' (' + esc(res.remoteBuild) + ')' : ''}（${Math.round((res.size || 0) / 1024)} KB）`
          : (res.status === 'updated' || res.status === 'pending')
            ? `🎉 发现新版本：v${esc(res.remoteVer || info.ver)}${res.remoteBuild ? ' (' + esc(res.remoteBuild) + ')' : ''}，已写入缓存！请点击上方刷新按钮生效。`
            : `✨ 当前已是最新版本：v${esc(res.remoteVer || info.ver)}${res.remoteBuild ? ' (' + esc(res.remoteBuild) + ')' : ''}`;
      const commitLine = res.commit
        ? `<div class="note" style="margin:6px 0 0">最新提交：<b>${esc(res.commit.sha)}</b>${res.commit.msg ? ' · ' + esc(res.commit.msg) : ''}</div>`
        : '';
      const attRows = (res.attempts || []).map(a => `
        <div class="sdrow" style="padding:5px 0">
          <div><b>${a.ok ? '✅' : '❌'} ${esc(a.label)}</b><small>${esc(a.note || '')}</small></div>
          <span style="font-size:11px;opacity:.75;white-space:nowrap">${a.ms || 0}ms</span>
        </div>`).join('');
      resHtml = `<div class="gsec" id="updResultBox">
        <h4>📡 本次检测结果</h4>
        <div class="note" style="margin:0">${headline}</div>
        ${commitLine}
        ${attRows ? `<div style="margin-top:8px">${attRows}</div>` : ''}
      </div>`;
    }

    const body = `${reloadBanner}
    <div class="gsec">
      <h4>📱 当前终端版本与缓存</h4>
      <div class="sdrow"><div><b>当前运行版本</b><small>渠道：${esc(info.channel || '正式版')}（${esc(info.branch || 'main')}）</small></div><span class="chip on">v${esc(info.ver)}${info.build ? ' · ' + esc(info.build) : ''}</span></div>
      <div class="sdrow"><div><b>本地缓存状态</b><small>${esc(cacheText)}</small></div></div>
      <div class="sdrow"><div><b>上次检查记录</b><small>${esc(fmtTs(info.lastCheckAt))}${info.lastSource ? ' · ' + esc(info.lastSource) : ''}${info.lastStatus ? ' · ' + esc(statusLabel[info.lastStatus] || info.lastStatus) : ''}</small></div></div>
    </div>
    <div class="gsec">
      <h4>🔄 手动拉取更新</h4>
      <div class="note" style="margin:0 0 10px">酒馆自动更新偶尔受 CDN 缓存或网络波动影响时，可在此手动核对 GitHub 最新提交并直接覆盖本地缓存。</div>
      <div class="actions" style="gap:8px">
        <button class="btn main" id="updCheck" style="flex:1" ${busy ? 'disabled' : ''}>${busy === 'check' ? '⏳ 正在检查更新…' : '🔍 检查并更新'}</button>
        <button class="btn sub" id="updForce" style="flex:1" ${busy ? 'disabled' : ''}>${busy === 'force' ? '⏳ 正在强制重拉…' : '🧹 强制重拉并清缓存'}</button>
      </div>
      <div class="note" style="margin:8px 0 0;opacity:.85">「强制重拉」会绕过缓存重新下载最新整包覆盖本地；若网络失败会自动保留现有缓存，不会导致白屏。</div>
    </div>
    ${resHtml}`;

    page('🔄 检查更新', '手动拉取最新版 · 绕过酒馆与 CDN 缓存滞后', body, { back: goBack });

    const hotBtn = document.getElementById('updHotApply');
    if (hotBtn) hotBtn.onclick = async () => {
      if (!window.zmHotApplyUpdate) return;
      const r = await window.zmHotApplyUpdate();
      if (!r || !r.ok) toast('⚠️ ' + ((r && r.err) || '热应用失败，请改点刷新整页'));
    };
    const reloadBtn = document.getElementById('updReload');
    if (reloadBtn) reloadBtn.onclick = () => {
      toast('🔄 正在刷新酒馆页面…');
      if (window.zmReloadHost) window.zmReloadHost();
    };
    const runCheck = async force => {
      if (UI.updBusy || !window.zmCheckUpdate) return;
      UI.updBusy = force ? 'force' : 'check';
      render();
      try {
        const r = await window.zmCheckUpdate({ force });
        UI.updRes = r;
        if (!r || !r.ok) toast('⚠️ ' + ((r && r.err) || '检查更新失败'));
        else if (r.status === 'forced') toast('✅ 已强制拉取最新整包，点击刷新酒馆生效');
        else if (r.status === 'updated' || r.status === 'pending') toast(`🎉 发现新版 v${r.remoteVer || ''}，点击刷新酒馆生效`);
        else toast('✨ 当前已是最新版本');
      } catch (e) {
        UI.updRes = { ok: false, status: 'error', err: (e && e.message) || '检查更新异常', attempts: [] };
        toast('⚠️ 检查更新异常');
      } finally {
        UI.updBusy = '';
        render();
      }
    };
    const chkBtn = document.getElementById('updCheck');
    if (chkBtn) chkBtn.onclick = () => runCheck(false);
    const frcBtn = document.getElementById('updForce');
    if (frcBtn) frcBtn.onclick = () => runCheck(true);
  }

  /* ===== 顶栏状态按钮绑定（主题/动效/收起） ===== */
  function bindNotch() {
    const xb = document.getElementById('xbtn');
    if (xb && !xb._b) { xb._b = 1; xb.onclick = () => window.__ZM_close && window.__ZM_close(); }
    const tb = document.getElementById('thbtn');
    if (tb && !tb._b) {
      tb._b = 1;
      tb.onclick = () => {
        const cur = window.__zmThemeMode ? window.__zmThemeMode() : 'auto';
        const nx = ['auto', 'dark', 'light'][(['auto', 'dark', 'light'].indexOf(cur) + 1) % 3];
        if (window.__zmSetTheme) window.__zmSetTheme(nx);
        tb.innerHTML = SVG_IC['th_' + nx] || SVG_IC.th_auto;
        toast('显示模式：' + ({ auto: '跟随系统', dark: '暗夜黑金', light: '樱粉浅色' }[nx]));
      };
    }
    const ab = document.getElementById('animbtn');
    if (ab && !ab._b) {
      ab._b = 1;
      ab.onclick = () => {
        const off = document.documentElement.classList.toggle('no-anim');
        ab.textContent = off ? '⚡' : '✨';
        toast(off ? '⚡ 极简流畅模式' : '✨ 完整动效模式');
      };
    }
  }

  /* ===== 主渲染入口 ===== */
  function render() {
    if (sgPending && !sgFlushing) { sgFlushPending(); return; }
    sgDidRender = true;
    if (activeTable && UI.view !== activeTableKey) {
      activeTable.pause();
      activeTable = null;
    }
    bindNotch();
    if (!E) { $v.innerHTML = '<div class="empty">龙脉引擎加载中……</div>'; return; }
    const st = window.zmState();
    autoAchieves(st);
    const tb = document.getElementById('thbtn');
    if (tb && window.__zmThemeMode) tb.innerHTML = SVG_IC['th_' + window.__zmThemeMode()] || SVG_IC.th_auto;
    navTrack();

    if (UI.view === 'home') homeView(st);
    else if (UI.view === 'date') dateView(st);
    else if (UI.view === 'book') bookView(st);
    else if (UI.view === 'sms') smsListView(st);
    else if (UI.view === 'chat') chatThreadView(st);
    else if (UI.view === 'grp') grpThreadView(st);
    else if (UI.view === 'her') herView(st);
    else if (UI.view === 'girl') { if (UI.girl && st.角色[UI.girl]) girlView(st); else { UI.view = 'her'; herView(st); } }
    else if (UI.view === 'bag') bagView(st);
    else if (UI.view === 'biz') bizDetailView(st);
    else if (UI.view === 'house') houseView(st);
    else if (UI.view === 'more') moreView(st);
    else if (UI.view === 'twist') twistView(st);
    else if (UI.view === 'map') mapView(st);
    else if (UI.view === 'sg') sgView(st);
    else if (UI.view === 'ddz') ddzView();
    else if (UI.view === 'bj') bjView();
    else if (UI.view === 'gomoku') gomokuView();
    else if (UI.view === 'holdem') holdemView();
    else if (UI.view === 'oldmaid') oldmaidView();
    else if (UI.view === 'cal') calView(st);
    else if (UI.view === 'ach') achView(st);
    else if (UI.view === 'wallet') walletView(st);
    else if (UI.view === 'me') meView(st);
    else if (UI.view === 'smsset') smsSetView();
    else if (UI.view === 'backup') backupView(st);
    else if (UI.view === 'update') updateView();
    else if (UI.view === 'roster') rosterView(st);
    else if (UI.view === 'cheat') cheatView(st);
    else homeView(st);

    updNav(st);
    UI._rv = UI.view; UI._rvId = navId(UI.view); UI._rvNav = UI.nav; UI._navDir = '';
    if (UI._wantScroll != null) { const y = UI._wantScroll; UI._wantScroll = null; try { $v.scrollTop = y; } catch (e) { } }
  }

  function openGirlDirect(name) {
    const st = window.zmState ? window.zmState() : null;
    const canon = (st && E && E.canonName) ? (E.canonName(st, name) || name) : name;
    if (!canon || !st || !st.角色 || !st.角色[canon]) return false;
    // 正文直达不继承手机内的返回记录。清空 _rv，避免 navTrack 把旧页面重新入栈。
    Object.assign(UI, {
      nav: 'home', hist: [], _rv: '', _keepHist: false, _wantScroll: 0,
      view: 'girl', girl: canon, gOpen: '', gBag: -1
    });
    render();
    return true;
  }
  window.__ZM_openGirl = openGirlDirect;
  window.__ZM_pause = () => {
    activeTable?.pause();
    // 只有正文直达的档案没有上一级页面，收起时退出，下次打开再渲染首页。
    if (UI.view === 'girl' && !UI.hist.length) UI.view = 'home';
  };
  window.__ZM_refresh = render;
  try {
    const pending = window.parent && window.parent.__ZM_PENDING_GIRL;
    if (pending) {
      window.parent.__ZM_PENDING_GIRL = '';
      if (!openGirlDirect(pending)) render();
    } else {
      render();
    }
  } catch (e) { render(); }
})();
"""
