// 两张牌桌共用的本地台词、选座、资格校验、声音和演出。
window.__ZM_SALON = (() => {
  "use strict";
  const npcDealer = "翡翠沙龙荷官";
  const npcGuests = ["沙龙常客·左席", "沙龙常客·右席"];
  const isNpc = name => name === npcDealer || npcGuests.includes(name);
  const rooms = [
    ["秀知院主仆", "四宫辉夜", "早坂爱"],
    ["群玉阁商战", "凝光", "长离"],
    ["鸣神大社", "八重神子", "雷电影"],
    ["镇抚司摸鱼", "星见雅", "卡芙卡"]
  ];
  const dealers = ["爱莉希雅", "坎特蕾拉", "凝光", "八重神子", "霞之丘诗羽"];
  const styles = {
    schemer:   {label:"腹黑策士", aggression:0.4, bombBias:-0.25},
    tsundere:  {label:"傲娇大小姐", aggression:0.8, bombBias:0.45},
    gambler:   {label:"狂热赌徒", aggression:1.6, bombBias:1},
    gentle:    {label:"温柔宠溺", aggression:-0.9, bombBias:-0.5},
    analyst:   {label:"冷静精算", aggression:-0.3, bombBias:-0.7}
  };
  // 专属开场、出手、胜局和败局。其他事件仍按角色的牌风接话。
  const signatures = {
    [npcDealer]:["analyst","欢迎入席翡翠沙龙，请下注。","按沙龙规矩出牌。","本局庄家收池，请继续。","精彩的手气，恭喜贵客。"],
    "沙龙常客·左席":["schemer","凑个牌脚，请多指教。","这手我接下了。","承让了，手气不错。","好牌，甘拜下风。"],
    "沙龙常客·右席":["gambler","正愁三缺一，开局吧！","来点大的才够劲！","哈哈，这把归我了！","厉害厉害，下局再战！"],
    四宫辉夜:["schemer","早坂，茶就放在这里。","你以为我在等哪张牌？","这一步，我从发牌时就在等了。","居然看穿了……早坂，再开一局。"],
    早坂爱:["analyst","今天轮到我休假，认真玩哦。","大小姐，这手可不能让。","收工，记得给我算加班费。","失算了。这段请替我保密。"],
    霞之丘诗羽:["schemer","学弟君，想给今晚写个什么结局？","伏笔埋好了，猜到结尾了吗？","这一章就停在这里吧。","反转写得不错，学弟君。"],
    凝光:["schemer","入席吧，今晚只谈牌。","这笔买卖，该收息了。","承惠。下次还做你的生意。","好眼力，这笔我认。"],
    长离:["schemer","茶尚温，正好对弈。","落子之前，可想好了？","这一局，恰好够沏一盏茶。","妙手。可愿再教我一局？"],
    八重神子:["schemer","小家伙，耳朵可别露馅哦。","哎呀，中了我的小把戏。","这段得让八重堂写下来。","竟让小家伙摆了一道。"],
    雷电影:["analyst","茶和团子都备好了，开始吧。","此刻，我已决断。","胜负已分。团子还有吗？","这一手，值得我仔细参悟。"],
    星见雅:["analyst","休息时间，来练练判断。","空隙在这里。","判断无误。下一局呢？","我记住这手了。再练一次。"],
    卡芙卡:["schemer","听我说，慢慢看牌。","嘘，剧本到这里才精彩。","和剧本写的一样呢。","你改了结局。我喜欢。"],
    爱莉希雅:["gentle","嗨，今天也想和我同桌呀♪","可爱的女孩子也会出奇招哦♪","夸夸我，好不好？","真漂亮！这手值得鼓掌♪"],
    胡桃:["gambler","牌一洗，好运起！","小牌让一让，堂主来登场！","嘿嘿，堂主今日开门红！","哎呀呀，风水轮流转！"],
    大凤:["gentle","大凤把最好的位置留给您了。","请好好看着大凤这一手。","您看到了吗？大凤赢了！","能再陪大凤坐一会儿吗？"],
    早濑优香:["analyst","老师，先说好今天的预算。","按期望值，这步最划算。","账目核对完毕，正收益。","等等，我再验算一遍！"],
    坎特蕾拉:["schemer","坐近些，听听潮声。","潮水该转向了。","看来今夜的潮汐偏爱我。","真意外，竟被你引走了潮汐。"],
    芙宁娜:["tsundere","请入座，今晚的好戏要开场了！","看好了，这是压轴戏！","掌声呢？现在该鼓掌了！","咳，这只是第一幕！"]
  };
  function styleOf(name) {
    const engine = window.zmEngine?.();
    const voice = engine?.CHARS?.[name]?.voice || "";
    let key = signatures[name]?.[0];
    if (!key) {
      if (/傲娇|嘴硬|好强|大小姐|炸毛/.test(voice)) key="tsundere";
      else if (/赌|冒险|狂热|豪爽|好战|活泼|古灵精怪|兴奋/.test(voice)) key="gambler";
      else if (/腹黑|试探|谋|狡|心机|算计|狡黠|城府|戏谑|博弈/.test(voice)) key="schemer";
      else if (/温柔|温婉|宠|软|体贴|治愈|亲切|羞怯|温和/.test(voice)) key="gentle";
      else key="analyst";
    }
    return {key, ...styles[key]};
  }

  // 各行依次对应策士、大小姐、赌徒、温柔、精算五种说话方式。
  const lines = {
    welcome:["猜猜我藏了什么？","我可没特意等你。","快洗牌，手气正旺！","坐这儿吧，慢慢玩。","牌已洗好，请入座。"],
    bid:["这三张底牌，归我了。","地主当然得是我！","三分！开大的！","这次让我当地主吧。","牌力够了，叫三分。"],
    rivalBid:["一口叫满，底气很足呀。","哼，地主给你当！","三分！这局有意思！","好呀，你先领牌。","三分，记下了。"],
    rivalDouble:["你在引我跟注？","谁怕你加倍呀！","好！再抬一手！","那我也认真啦。","要重算这一局了。"],
    double:["再添一点变数。","加倍！谁怕谁呀？","翻倍才痛快！","陪你加一倍吧。","加倍，风险可控。"],
    super:["敢跟到最后吗？","四倍，别小看我！","四倍！就是现在！","偶尔也想大胆一次。","四倍，这手值得。"],
    bomb:["等你这张很久了。","看你还怎么接！","炸开！痛快！","抱歉啦，这手得压。","现在出炸，收回牌权。"],
    hitBomb:["原来藏在你手里。","居然还有炸弹？！","好炸！再来！","哎呀，被你压住了。","更新判断，少一组炸弹。"],
    one:["猜最后一张？","就一张了！","报单！快放我走！","只剩一张啦。","报单。"],
    two:["两张，未必是一对。","还剩两张，紧张了吧？","两张！马上收官！","我还剩两张哦。","余牌两张。"],
    win:["收网了。","看吧，我就说能赢。","赢啦！趁热再来！","这次是我赢啦。","结算符合预期。"],
    lose:["这一步倒是出乎意料。","下局我会赢回来！","输得过瘾，再开！","你打得真好呀。","这局要复盘。"],
    spring:["竟没给我留一步。","怎么连机会都没有！","这手太绝了！","好厉害，完全接不住。","牌权一直没回来。"],
    ace:["一张 A，保险买吗？","看清楚，是 A 哦！","A 来了！猜暗牌！","我亮的是 A，小心些。","明牌 A，先看保险。"],
    ten:["暗牌会是 A 吗？","十点开头，怕了吧？","十点！刺激起来了！","我这张值十点哦。","明牌十点，注意风险。"],
    split:["两条路，哪条通向胜局？","两手都想赢？","一拆二，双份刺激！","一手一手来，我等你。","分牌。两手独立计分。"],
    playerDouble:["这么信下一张？","胆子还挺大嘛。","加倍！就看这一张！","祝你摸到想要的牌。","加倍后只补一张。"],
    bust:["多走了一步呢。","我就知道你会贪牌！","哎，冲过头了！","没关系，下手再来。","超过 21 点，爆牌。"],
    dealerBust:["这张倒是我没算到。","偏偏这时候爆牌！","我爆了，你收下！","哎呀，我补多了。","庄家爆牌。"],
    natural:["开局就是绝妙的结尾。","两张就凑齐了？","天生二十一！","这么快就见到天生啦。","首两张，天生 21 点。"],
    dragon:["五张都留住了，漂亮。","居然真让你凑到了！","五小龙！翻倍收下！","五小龙，真替你开心。","五张未爆，双倍净赢。"],
    streak:["今晚的风向很明显了。","还在连胜？再来！","手气烫得发亮！","连胜啦，沾沾你的好运。","连胜达标，计入彩金。"]
  };
  function line(name,event) {
    const special=signatures[name];
    const index={welcome:1,bid:2,bomb:2,super:2,win:3,lose:4}[event];
    if (special && index) return special[index];
    return lines[event]?.[Object.keys(styles).indexOf(styleOf(name).key)] || "";
  }

  let audio, muted=false;
  try { muted=localStorage.getItem("zm-salon-mute")==="1"; } catch {}
  function unlock() {
    if (muted) return;
    try {
      const Audio=window.AudioContext || window.webkitAudioContext;
      if (!Audio) return;
      if (!audio) audio=new Audio();
      if (audio.state==="suspended") audio.resume().catch(()=>{});
    } catch {}
  }
  function sound(event) {
    if (muted || !audio) return;
    const tones={
      deal:[540,720,810], play:[450,300], chip:[1260,1820], bomb:[110,58],
      win:[392,494,587,784], lose:[247,196,147], alert:[740,988]
    }[event];
    const duration={deal:.045,play:.07,chip:.085,bomb:.48,win:.4,lose:.31,alert:.14}[event];
    tones.forEach((hz,i)=>{
      const start=audio.currentTime+i*(event==="win" ? .055 : duration*.52);
      const osc=audio.createOscillator(), gain=audio.createGain();
      osc.type=["bomb","deal","play"].includes(event)?"triangle":"sine";
      osc.frequency.setValueAtTime(hz,start);
      if(event==="bomb") osc.frequency.exponentialRampToValueAtTime(30,start+duration);
      gain.gain.setValueAtTime(.001,start);
      gain.gain.exponentialRampToValueAtTime(event==="bomb" ? .21 : .075,start+.008);
      gain.gain.exponentialRampToValueAtTime(.001,start+duration);
      osc.connect(gain).connect(audio.destination);
      osc.start(start);
      osc.stop(start+duration+.01);
    });
  }
  function reduced() {
    return document.documentElement.classList.contains("no-anim") ||
      !!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
  }
  function flash(root,text) {
    if (!text) return;
    const target=root.querySelector("dialog[open]") || root.querySelector("main");
    const banner=document.createElement("div");
    banner.className="salon-flash";
    banner.textContent=text;
    target.appendChild(banner);
    if (!reduced()) {
      banner.animate?.([{opacity:0,scale:".7"},{opacity:1,scale:"1.06",offset:.18},{opacity:1,scale:"1",offset:.7},{opacity:0}],850);
      target.animate?.([{translate:"0"},{translate:"-2px 1px"},{translate:"2px -1px"},{translate:"0"}],180);
    }
    setTimeout(()=>banner.remove(),850);
  }
  const speechTimers=new WeakMap();
  function say(element,name,event) {
    if(!element) return;
    clearTimeout(speechTimers.get(element));
    element.textContent=line(name,event);
    element.hidden=false;
    element.getAnimations?.().forEach(a=>a.cancel());
    if(!reduced()) element.animate?.([{opacity:1},{opacity:1,offset:.84},{opacity:0}],2600);
    speechTimers.set(element,setTimeout(()=>{element.hidden=true;},2600));
  }
  const money=n=>n==="∞"?"∞ 黑卡":"¥"+Number(n).toLocaleString("zh-CN");
  const signed=n=>(n<0?"−":n>0?"+":"")+money(Math.abs(n));
  function avatar(options,name) {
    if (isNpc(name)) return `<span class="npc-av" aria-hidden="true">${name===npcDealer?"🎩":"🃏"}</span>`;
    return options.portrait(name);
  }

  function rosterOf(options) {
    return options.roster().map(c => ({
      ...c,
      area: c.area || String(c.location || "").split(/[·\/]/)[0],
      available: c.available !== undefined ? !!c.available : true,
      priority: typeof c.priority === "number" ? c.priority : (c.known ? 20 : 90),
      badge: c.badge || (c.known ? "可邀约" : "未结识"),
      reason: c.reason || ""
    })).sort((a,b) =>
      Number(b.available) - Number(a.available) ||
      a.priority - b.priority ||
      b.favor - a.favor ||
      Number(b.known) - Number(a.known) ||
      a.name.localeCompare(b.name,"zh")
    );
  }
  function rosterMap(options) {
    const map = new Map();
    for (const c of rosterOf(options)) map.set(c.name, c);
    return map;
  }
  function recommendPair(options) {
    const avail = rosterOf(options).filter(c => c.available).map(c => c.name);
    const out = avail.slice(0, 2);
    for (const npc of npcGuests) {
      if (out.length < 2 && !out.includes(npc)) out.push(npc);
    }
    return out;
  }
  function recommendDealer(options) {
    const list = rosterOf(options).filter(c => c.available);
    if (!list.length) return npcDealer;
    const priorityTop = list.find(c => c.companion || c.sameArea);
    if (priorityTop) return priorityTop.name;
    const favDealer = dealers.find(n => list.some(c => c.name === n));
    return favDealer || list[0].name;
  }
  function resolvePair(options, currentPair) {
    const map = rosterMap(options);
    const avail = [...map.values()].filter(c => c.available).map(c => c.name);
    const result = [null, null];
    const used = new Set();
    (currentPair || []).slice(0, 2).forEach((name, i) => {
      if (name && !used.has(name) && (isNpc(name) || map.get(name)?.available)) {
        result[i] = name;
        used.add(name);
      }
    });
    for (let i = 0; i < 2; i++) {
      if (result[i]) continue;
      const pickReal = avail.find(n => !used.has(n));
      const fill = pickReal || npcGuests.find(n => !used.has(n));
      result[i] = fill;
      used.add(fill);
    }
    return result;
  }
  function resolveDealer(options, currentDealer) {
    const map = rosterMap(options);
    if (currentDealer && (isNpc(currentDealer) || map.get(currentDealer)?.available)) return currentDealer;
    return recommendDealer(options);
  }
  function roomStatus(options, idx) {
    const [title, left, right] = rooms[idx];
    const map = rosterMap(options);
    const blocked = [left, right].map(name => {
      const c = map.get(name);
      return c?.available ? null : {name, reason: c?.reason || "当前无法入座"};
    }).filter(Boolean);
    return {title, names:[left, right], ok:!blocked.length, blocked};
  }
  function quickDealers(options, currentDealer) {
    const list = rosterOf(options).filter(c => c.available);
    const picked = [npcDealer];
    const add = n => { if (n && !picked.includes(n) && picked.length < 5) picked.push(n); };
    if (currentDealer && !isNpc(currentDealer) && list.some(c => c.name === currentDealer)) add(currentDealer);
    list.filter(c => c.companion).forEach(c => add(c.name));
    list.filter(c => c.sameArea).forEach(c => add(c.name));
    dealers.forEach(n => { if (list.some(c => c.name === n)) add(n); });
    list.forEach(c => add(c.name));
    return picked;
  }

  function storyLabel(outcome) {
    if (outcome === "win") return "🎲 讨要牌桌彩头（写入剧情）";
    if (outcome === "lose") return "🎲 愿赌服输·兑现彩头（写入剧情）";
    return "🎲 顺势聊聊牌局（写入剧情）";
  }
  function story(options, payload) {
    const {
      game, names = [], outcome = "win", summary = "",
      highlights = [], cash = 0, blackCard = false, folded = ""
    } = payload || {};
    const realNames = names.filter(n => n && !isNpc(n));
    if (!realNames.length) return false;
    const hasGuest = names.some(n => isNpc(n));
    const who = realNames.length === 1 ? "你" : "你们";
    const people = realNames.join("、");
    const tableNote = hasGuest ? "（另一席由沙龙常客补位）" : "";
    const details = [summary, ...highlights].filter(Boolean).join("，");
    const detailClause = details ? "，这局" + details : "";
    let text = "", title = "🎲 翡翠沙龙牌桌彩头";
    if (outcome === "win") {
      const payout = blackCard ? "在黑卡局拿下胜利" : "净赢了" + money(Math.abs(cash));
      title = "🎲 牌桌彩头 · 胜局兑现";
      text = "这局" + game + "刚刚结束。我和" + people + "同桌" + tableNote + detailClause + "，" + payout + "。" +
        "我把最后一枚筹码推到桌中央，笑着问：“这局的彩头，" + who + "打算怎么兑现？”" +
        "请接着写" + people + "当下的神态和回应，严格贴合各自性格与当前好感防线，提出一个具体好玩的小约定或补偿，留给我决定。牌款已经结清。";
    } else if (outcome === "lose") {
      const foldTxt = folded === "surrender" ? "我见势不妙主动投降保了半注" : folded === "forfeit" ? "我中途主动认输收场" : "";
      const lossAmt = blackCard ? (foldTxt ? "（黑卡局）" : "在黑卡局惜败收场") :
        (Math.abs(cash) > 0 ? (foldTxt ? "，输掉了" : "输掉了") + money(Math.abs(cash)) : "惜败收场");
      const payout = foldTxt + lossAmt;
      title = "🎲 牌桌彩头 · 输局认罚";
      text = "这局" + game + "刚刚结束。我和" + people + "同桌" + tableNote + detailClause + "，" + payout + "。" +
        "对方赢下了这一局，我把筹码推过去，摊手笑道：“愿赌服输，这局的彩头，" + who + "想让我怎么兑现？”" +
        "请接着写" + people + "赢局后当下的神态和回应，严格贴合各自性格与当前好感防线（得意调侃、温柔打趣或趁机提条件皆可），向我提出一个具体好玩的小要求或小惩罚，留给我决定。牌款已经结清。";
    } else {
      title = "🎲 牌桌互动 · 势均力敌";
      text = "这局" + game + "刚刚结束。我和" + people + "同桌" + tableNote + detailClause + "，最终打成平手、筹码原数退回。" +
        "我笑着晃了晃手里的筹码：“看来今晚咱们棋逢对手啊。”" +
        "请接着写" + people + "当下的神态和回应，严格贴合各自性格与当前好感防线，自然延展牌桌闲聊或下一局的小赌约，留给我接话。牌款已经结清。";
    }
    options.storyTrigger(text, title);
    return true;
  }

  // 收起手机或查看规则时保存剩余等待时间。新动作会替换上一个定时任务。
  function clock(){
    let timer=null, task=null, remaining=0, due=0, held=false;
    function cancel(){ clearTimeout(timer); timer=null; task=null; }
    function resume(){
      held=false;
      if(!task || timer!==null) return;
      due=Date.now()+remaining;
      timer=setTimeout(()=>{const run=task; cancel(); run();},remaining);
    }
    return {
      cancel, resume,
      set(fn,ms){cancel(); task=fn; remaining=ms; if(!held) resume();},
      pause(){
        held=true;
        if(timer!==null){clearTimeout(timer); timer=null; remaining=Math.max(0,due-Date.now());}
      }
    };
  }
  const css=`
    .salon-flash{position:fixed;z-index:90;top:43%;left:50%;transform:translate(-50%,-50%);font:900 clamp(27px,9vw,45px)/1.3 var(--serif);letter-spacing:.1em;color:#ffe393;white-space:nowrap;text-shadow:0 2px 3px #512600,0 0 16px #eb9912,0 0 6px #140901;pointer-events:none}
    .speech{position:absolute;z-index:3;top:0;left:50%;transform:translateX(-50%);width:max-content;max-width:100%;padding:5px 8px;border:1px solid #f5d89485;border-radius:10px;background:#171320e8;color:#fff3ce;font-size:12px;line-height:1.35;text-align:center;pointer-events:none;box-shadow:0 3px 8px #0004}
    .speech:after{content:"";position:absolute;left:48%;bottom:-5px;border:5px solid transparent;border-top-color:#241a26;border-bottom:0}
    .npc-av{display:inline-flex;align-items:center;justify-content:center;width:36px;height:40px;border-radius:7px;background:linear-gradient(145deg,#3b293f,#1e2a38);border:1px solid #d4b06a70;font-size:20px;flex:none}
    .person .npc-av{width:clamp(46px,13vw,60px);height:clamp(54px,15vw,70px);border-radius:11px;font-size:28px;margin-bottom:4px;box-shadow:0 4px 10px #0004}
    .dealer #portrait .npc-av{width:clamp(58px,17cqw,74px);height:clamp(68px,20cqw,86px);border-radius:14px;font-size:32px;border:2px solid #f0c97a88}
    .dealer-chip .npc-av{width:28px;height:28px;border-radius:7px;font-size:16px}
    .salon-picker{padding:14px;width:min(94%,420px);max-height:90dvh;color:#fff3dc;background:#1d2530;border:1px solid #caac68;border-radius:18px}
    .salon-picker h2{font:700 19px var(--serif);margin:0;color:#ffdb8b}
    .salon-picker .pick-ctx{margin:6px 0 8px;padding:6px 9px;border-radius:9px;background:#121923;border:1px solid #ffffff1c;font-size:12px;color:#cddae6;line-height:1.45}
    .salon-picker .pick-ctx strong{color:#ffe09c}
    .salon-picker .pick-row{display:flex;align-items:center;gap:6px;margin:7px 0}
    .salon-picker .pick-tip{font-size:11px;color:#b7c6d4;margin:2px 0 6px}
    .salon-picker button,.salon-picker input,.salon-picker select{border:1px solid #ffffff38;background:#293444;color:inherit;border-radius:8px;min-height:34px;padding:5px 8px;font:13px system-ui}
    .salon-picker input{width:100%;box-sizing:border-box}
    .salon-picker select,.salon-picker .seat-choice{flex:1;min-width:0}
    .salon-picker .seat-choice{text-align:left;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
    .salon-picker .seat-choice.empty{border-style:dashed;color:#b7c6d4}
    .salon-picker .mini-btn{flex:none;padding:5px 8px;font-size:12px}
    .salon-picker button[aria-pressed=true],.salon-picker .confirm{border-color:#edc274;background:#6a4723;color:#fff1bb}
    .salon-picker .pick-list{max-height:37dvh;overflow:auto;overscroll-behavior:contain;padding-right:2px}
    .salon-picker .candidate{display:flex;align-items:center;text-align:left;gap:9px;width:100%;margin:5px 0;padding:7px 9px}
    .salon-picker .candidate.locked{opacity:.48;background:#1b222c;border-color:#ffffff1c}
    .salon-picker .candidate .c-main{flex:1;min-width:0}
    .salon-picker .candidate .c-head{display:flex;align-items:center;gap:5px;flex-wrap:wrap;font-size:13px}
    .salon-picker .candidate small{display:block;font:11px/1.45 system-ui;color:#c4d2dd;letter-spacing:0;margin-top:2px}
    .salon-picker .seat-pill{display:inline-block;padding:1px 6px;border-radius:99px;font-size:11px;font-weight:700;background:#f3c872;color:#271506}
    .salon-picker .avail-tag{display:inline-block;padding:1px 5px;border-radius:6px;font-size:11px;margin-right:4px}
    .salon-picker .avail-tag.ok{background:#184734;color:#8ef2be;border:1px solid #308e64}
    .salon-picker .avail-tag.invite{background:#473517;color:#ffe093;border:1px solid #a87d2e}
    .salon-picker .avail-tag.npc{background:#2c2542;color:#d6c6ff;border:1px solid #6b589d}
    .salon-picker .avail-tag.lock{background:#30232b;color:#e5a7b4;border:1px solid #6f4250}
    .salon-picker .favor{margin-left:auto;white-space:nowrap;color:#ffb6c6;font-size:12px}
    .salon-picker img,.dealer-chip img{width:36px;height:40px;object-fit:cover;object-position:top;border-radius:7px}
    .salon-picker .img-fail img,.dealer-chip.img-fail img{display:none}
    .salon-picker .presets{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0}
    .salon-picker .presets button{font-size:12px;flex:1 1 42%}
    .salon-picker .confirm{width:100%;margin-top:9px;font-weight:600}
    .story{width:100%;margin-top:12px;color:#ffe197;border:1px solid #dcb260;border-radius:10px;padding:10px;background:#674226;font-size:14px}
    .story-hint{margin-top:10px;font-size:12px;color:#b8c7bf;text-align:center}
    :host-context(html.no-anim) *{animation:none!important;transition:none!important}
    @media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
  `;
  function attach(root) {
    const button=root.getElementById("mute");
    function update(){
      button.textContent=muted?"🔇":"🔊";
      button.title=muted?"开启音效":"静音";
      button.setAttribute("aria-label",button.title);
      button.setAttribute("aria-pressed",String(muted));
    }
    update();
    root.addEventListener("pointerdown",unlock);
    root.addEventListener("keydown",unlock);
    button.onclick=()=>{
      muted=!muted;
      try{localStorage.setItem("zm-salon-mute",muted?"1":"0");}catch{}
      if(muted) audio?.suspend().catch(()=>{});
      else {unlock(); sound("chip");}
      update();
    };
  }
  function pick(root,options,current,confirm){
    const {escape}=options;
    const list=rosterOf(options);
    const ctx=options.context ? options.context() : {place:"翡翠沙龙",moment:"",companions:[],bypass:false};
    const choices=values=>[...new Set(values.filter(Boolean))].map(v=>'<option>'+escape(v)+'</option>').join("");
    const pair=current.length===2;
    let seats=current.slice(), active=0, onlyAvail=false;
    const dialog=document.createElement("dialog");
    dialog.className="salon-picker";
    dialog.setAttribute("aria-label",pair?"更换牌友":"选择荷官");
    const compTxt=ctx.companions?.length ? " · 同行："+escape(ctx.companions.join("、")) : "";
    const cheatTxt=ctx.bypass ? ' · <strong>👑 金手指放行</strong>' : "";
    const availCount=list.filter(c=>c.available).length;
    dialog.innerHTML=`<div class="pick-row" style="margin-top:0"><h2 style="flex:1">${pair?"更换牌友":"选择荷官"}</h2><button data-cancel>关闭</button></div>
      <div class="pick-ctx">📍 <strong>${escape(ctx.place||"东京")}</strong>${ctx.moment?" · "+escape(ctx.moment):""}${compTxt}${cheatTxt}<br>当前可邀约角色 ${availCount} 位（同区空闲/同行免好感；跨区需好感≥20且空闲）</div>
      ${pair?'<div class="presets" id="roomPresets"></div><div class="pick-row" id="seats"></div><div class="pick-tip" id="pickTip"></div>':
        '<div class="pick-tip">点击下方任意可邀约角色或驻场荷官，即可立即切换并入座。</div>'}
      <input type="search" placeholder="搜索姓名、出处或城区" aria-label="搜索角色">
      <div class="pick-row"><select aria-label="出处"><option value="">全部出处</option>${choices(list.map(c=>c.series))}</select>
      <select aria-label="城区"><option value="">全部城区</option>${choices(list.map(c=>c.area))}</select>
      <button class="mini-btn" id="availOnly" aria-pressed="false">仅看可约</button></div>
      <div class="pick-list"></div>${pair?'<button class="confirm" id="confirmBtn">确认入座</button>':""}`;
    root.appendChild(dialog);
    const search=dialog.querySelector("input"), [series,city]=dialog.querySelectorAll("select");
    const results=dialog.querySelector(".pick-list");
    const availBtn=dialog.querySelector("#availOnly");
    function tagClass(c){
      if(!c.available) return "lock";
      if(c.mode==="companion" || c.mode==="nearby") return "ok";
      return "invite";
    }
    function renderNpcRows(query){
      const items=pair ? npcGuests.map(n=>({name:n,desc:"牌桌缺人时可随时补位（不触发角色专属剧情）"})) :
        [{name:npcDealer,desc:"沙龙常驻 · 随时发牌（不触发角色专属剧情）"}];
      return items.filter(it=>!query || it.name.includes(query) || "沙龙常客荷官".includes(query)).map(it=>{
        const idx=seats.indexOf(it.name);
        const pill=idx>=0 ? `<span class="seat-pill">${pair?["左家","右家"][idx]:"当前荷官"}</span>` : "";
        return `<button class="candidate" data-person="${escape(it.name)}" aria-pressed="${idx>=0}">${avatar(options,it.name)}
          <span class="c-main"><span class="c-head"><strong>${escape(it.name)}</strong> · ${styleOf(it.name).label}${pill}</span>
          <small><span class="avail-tag npc">沙龙兜底</span>${escape(it.desc)}</small></span>
          <span class="favor">常驻</span></button>`;
      }).join("");
    }
    function render(resetScroll=false){
      const prevScroll=results.scrollTop;
      availBtn.setAttribute("aria-pressed",String(onlyAvail));
      if(pair){
        const presetBox=dialog.querySelector("#roomPresets");
        const roomBtns=rooms.map((_,i)=>{
          const st=roomStatus(options,i);
          const chosen=seats[0]===st.names[0] && seats[1]===st.names[1];
          const tip=st.ok ? st.names.join("、") : st.blocked.map(x=>x.name+"："+x.reason).join("；");
          return `<button data-room="${i}" aria-pressed="${chosen}" ${st.ok?"":"disabled"} title="${escape(tip)}">${st.ok?"":"🔒 "}${escape(st.title)}</button>`;
        }).join("");
        presetBox.innerHTML=`<button data-auto="rec">✨ 推荐在场</button><button data-auto="npc">🃏 补常客</button>`+roomBtns;
        dialog.querySelector("#seats").innerHTML=seats.map((name,i)=>
          `<button class="seat-choice ${name?"":"empty"}" data-seat="${i}" aria-pressed="${i===active}">${["左家","右家"][i]} · ${name?escape(name):"待选"}</button>`).join("")+
          `<button class="mini-btn" data-swap title="互换左右家">⇄</button><button class="mini-btn" data-clear title="清空两席">清空</button>`;
        dialog.querySelector("#pickTip").textContent=`当前指派「${active===0?"左家":"右家"}」· 点已选角色可取消，点未选角色不会乱跳席位`;
        const missing=seats.filter(n=>!n).length;
        const cBtn=dialog.querySelector("#confirmBtn");
        cBtn.disabled=missing>0;
        cBtn.textContent=missing>0 ? `还差 ${missing} 位牌友` : "确认入座";
      }
      const query=search.value.trim().toLowerCase();
      const filtered=list.filter(c=>(!onlyAvail || c.available) && (!series.value||series.value===c.series) &&
        (!city.value||city.value===c.area) && [c.name,c.series,c.location,c.badge].join(" ").toLowerCase().includes(query));
      const npcHtml=(!series.value && !city.value) ? renderNpcRows(query) : "";
      const charHtml=filtered.map(c=>{
        const idx=seats.indexOf(c.name);
        const pill=idx>=0 ? `<span class="seat-pill">${pair?["左家","右家"][idx]:"当前荷官"}</span>` : "";
        const sub=c.available ? `${escape(c.series)} · ${escape(c.area)}${c.reason?" · "+escape(c.reason):""}` :
          `${escape(c.reason)} · ${escape(c.series)} · ${escape(c.area)}`;
        return `<button class="candidate ${c.available?"":"locked"}" data-person="${escape(c.name)}" aria-pressed="${idx>=0}" ${c.available?"":"disabled"}>${avatar(options,c.name)}
          <span class="c-main"><span class="c-head"><strong>${escape(c.name)}</strong> · ${styleOf(c.name).label}${pill}</span>
          <small><span class="avail-tag ${tagClass(c)}">${c.available?"":"🔒 "}${escape(c.badge)}</span>${sub}</small></span>
          <span class="favor">♥ ${c.favor}</span></button>`;
      }).join("");
      const body=pair ? (charHtml + npcHtml) : (npcHtml + charHtml);
      results.innerHTML=body || "<p>没有匹配的角色</p>";
      results.scrollTop=resetScroll ? 0 : prevScroll;
    }
    dialog.oninput=()=>render(true);
    dialog.onclick=e=>{
      const b=e.target.closest("button");
      if(!b || b.disabled) return;
      if(b.hasAttribute("data-cancel")) return dialog.close();
      if(b.id==="availOnly"){onlyAvail=!onlyAvail;render(true);return;}
      if(b.classList.contains("confirm")){
        if(!seats[0] || !seats[1]) return;
        dialog.close();
        confirm(seats);
        return;
      }
      if(b.dataset.auto==="rec"){seats=recommendPair(options);render();return;}
      if(b.dataset.auto==="npc"){
        if(!seats[0] || !seats[1]){
          for(let i=0;i<2;i++) if(!seats[i]) seats[i]=npcGuests.find(n=>!seats.includes(n));
        }else{
          seats=npcGuests.slice();
        }
        render();return;
      }
      if(b.hasAttribute("data-swap")){seats=[seats[1],seats[0]];render();return;}
      if(b.hasAttribute("data-clear")){seats=["",""];active=0;render();return;}
      if(b.dataset.room!==undefined){
        const st=roomStatus(options,Number(b.dataset.room));
        if(st.ok) seats=st.names.slice();
        render();return;
      }
      if(b.dataset.seat!==undefined){active=Number(b.dataset.seat);render();return;}
      if(b.dataset.person){
        const person=b.dataset.person;
        if(!pair){
          dialog.close();
          confirm([person]);
          return;
        }
        const existing=seats.indexOf(person);
        if(existing>=0){
          seats[existing]="";
          active=existing;
        }else if(!seats[active]){
          seats[active]=person;
          if(!seats[1-active]) active=1-active;
        }else if(!seats[1-active]){
          seats[1-active]=person;
        }else{
          seats[active]=person;
        }
        render();
      }
    };
    dialog.onclose=()=>dialog.remove();
    render(true);
    dialog.showModal();
  }
  // 宿主记账时会同步触发手机重绘。写入完成前忽略这次回调，避免恢复旧局。
  function journal(options,restore,notice){
    let previous="", writing=false;
    function read(){
      previous=options.load();
      let parsed=null, corrupted=false;
      if(previous){
        try{parsed=JSON.parse(previous);}
        catch{corrupted=true;}
      }
      restore(parsed);
      if(corrupted) notice("当前牌局存档损坏，重新发牌将覆盖这份存档。");
    }
    function refresh(){
      if(writing || options.load()===previous) return false;
      read();
      return true;
    }
    function write(state,delta=0){
      const next=JSON.stringify(state);
      if(next===previous) return false;
      let saved=false;
      writing=true;
      try{saved=options.save(previous,next,delta);}
      catch(error){console.warn("翡翠沙龙保存失败",error);}
      finally{writing=false;}
      if(saved){previous=next;return true;}
      read();
      notice("牌局未写入，已重新读取当前进度。");
      return false;
    }
    return {read,refresh,write};
  }
  return {
    npcDealer,npcGuests,isNpc,rooms,dealers,styleOf,line,say,flash,sound,reduced,clock,journal,
    money,signed,avatar,rosterOf,recommendPair,recommendDealer,resolvePair,resolveDealer,
    roomStatus,quickDealers,storyLabel,story,css,attach,pick
  };
})();
