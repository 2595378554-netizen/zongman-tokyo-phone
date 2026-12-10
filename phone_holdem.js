const HoldemRules=((shuffle)=>{
  "use strict";
  const descending=(a,b)=>b-a, ranks=["高牌","一对","两对","三条","顺子","同花","葫芦","四条","同花顺","皇家同花顺"];
  const rank=id=>2+Math.floor(id/4), sum=values=>values.reduce((a,b)=>a+b,0);
  function straight(cards){
    const first=new Map(cards.map(c=>[rank(c),c]));
    if(first.has(14)) first.set(1,first.get(14));
    for(let high=14;high>=5;high--){
      const run=Array.from({length:5},(_,i)=>first.get(high-i));
      if(run.every(c=>c!==undefined)) return run;
    }
    return null;
  }
  // The ordered five physical cards supply both the highlight and the kicker vector.
  function evaluate(cards){
    const sorted=cards.slice().sort((a,b)=>rank(b)-rank(a)||a-b);
    const buckets=Array.from({length:15},()=>[]), suits=[[],[],[],[]];
    for(const c of sorted){buckets[rank(c)].push(c);suits[c%4].push(c);}
    const groups=buckets.filter(g=>g.length).sort((a,b)=>b.length-a.length||rank(b[0])-rank(a[0]));
    const flush=suits.find(s=>s.length>=5), sf=flush && straight(flush);
    const group=groups[0], other=groups[1];
    let type=0, best, high;
    if(sf){type=rank(sf[0])===14?9:8;best=sf;high=[rank(sf[0])];}
    else if(group.length===4){type=7;best=[...group,sorted.find(c=>!group.includes(c))];}
    else if(group.length===3 && other?.length>=2){type=6;best=[...group,...other.slice(0,2)];}
    else if(flush){type=5;best=flush.slice(0,5);}
    else if((best=straight(sorted))){type=4;high=[rank(best[0])];}
    else if(group.length===3){type=3;best=[...group,...sorted.filter(c=>!group.includes(c)).slice(0,2)];}
    else if(group.length===2 && other?.length===2){
      type=2;best=[...group,...other];best.push(sorted.find(c=>!best.includes(c)));
    }else if(group.length===2){type=1;best=[...group,...sorted.filter(c=>!group.includes(c)).slice(0,3)];}
    else best=sorted.slice(0,5);
    high=high||best.map(rank);
    let score=type;
    for(let i=0;i<5;i++) score=score*15+(high[i]||0);
    return {type,name:ranks[type],score,best};
  }
  function positions(n,button){
    const sb=n===2?button:(button+1)%n;
    return {sb,bb:(sb+1)%n};
  }
  function splitPots(players,scores,button){
    const payouts=players.map(()=>0), pots=[];
    const levels=[...new Set(players.map(p=>p.paid).filter(Boolean))].sort((a,b)=>a-b);
    let previous=0;
    for(const level of levels){
      const contributors=players.map((p,i)=>p.paid>=level?i:-1).filter(i=>i>=0);
      const amount=(level-previous)*contributors.length;
      let live=contributors.filter(i=>!players[i].folded);
      previous=level;
      // An out-of-turn concession leaves even the uncalled portion in the pot.
      // Merge dead chips before odd-chip division so a tie is split only once.
      if(!live.length && pots.length){pots.at(-1).amount+=amount;continue;}
      if(!live.length) live=players.map((p,i)=>p.folded?-1:i).filter(i=>i>=0);
      const top=Math.max(...live.map(i=>scores[i]));
      const winners=live.filter(i=>scores[i]===top);
      pots.push({amount,winners,refund:contributors.length===1 && !players[contributors[0]].folded});
    }
    for(const {amount,winners} of pots){
      const n=players.length;
      winners.sort((a,b)=>(a-button-1+n)%n-(b-button-1+n)%n);
      winners.forEach((i,j)=>{payouts[i]+=Math.floor(amount/winners.length)+Number(j<amount%winners.length);});
    }
    return {payouts,pots};
  }
  function put(p,amount){p.stack-=amount;p.street+=amount;p.paid+=amount;}
  function start(cfg,round,wallet,random=Math.random){
    const n=cfg.seats, bb=cfg.stake, button=(round-1)%n;
    const deck=shuffle(Array.from({length:52},(_,i)=>i),random);
    const players=Array.from({length:n},(_,i)=>({
      cards:[deck.pop(),deck.pop()],stack:i===0?Math.min(20*bb,wallet==="∞"?Infinity:wallet):(12+Math.floor(random()*9))*bb,
      street:0,paid:0,folded:false,actedAt:null
    }));
    const pos=positions(n,button);
    put(players[pos.sb],bb/2);put(players[pos.bb],bb);
    const g={button,bb,street:0,turn:0,bet:bb,minRaise:bb,players,deck,board:[],pots:null,payouts:null,
      last:"盲注就位",highlight:[],aggressor:-1,turnLeader:null,showdown:false};
    advance(g,pos.bb);
    return g;
  }
  function finish(g){
    const live=g.players.filter(p=>!p.folded);
    g.showdown=live.length>1;
    const scores=g.players.map(p=>g.showdown && !p.folded?evaluate([...p.cards,...g.board]).score:0);
    Object.assign(g,splitPots(g.players,scores,g.button));
    if(!g.showdown && g.aggressor===0 && !g.players[0].folded){
      if(g.bluff) g.highlight.push("成功诈唬");
      else g.highlight.push("下注逼退对手");
    }
    if(g.showdown && g.turnLeader===false && !g.players[0].folded && scores[0]>Math.max(...scores.slice(1))) g.highlight.push("河牌反杀");
    g.turn=-1;
  }
  function advance(g,after){
    for(;;){
      const alive=g.players.filter(p=>!p.folded);
      if(alive.length===1){finish(g);return;}
      const active=alive.filter(p=>p.stack>0);
      for(let j=1;j<=g.players.length;j++){
        const i=(after+j)%g.players.length, p=g.players[i];
        if(!p.folded && p.stack && (p.street<g.bet || (p.actedAt===null && active.length>1))){g.turn=i;return;}
      }
      if(g.street===3){finish(g);return;}
      if(g.street===2 && !g.players[0].folded){
        const strength=p=>evaluate([...p.cards,...g.board]).score;
        g.turnLeader=strength(g.players[0])>=Math.max(...alive.filter(p=>p!==g.players[0]).map(strength));
      }
      g.street++;
      if(g.street===1) g.board.push(g.deck.pop(),g.deck.pop(),g.deck.pop());
      else g.board.push(g.deck.pop());
      g.bet=0;g.minRaise=g.bb;
      g.players.forEach(p=>{p.street=0;p.actedAt=null;});
      after=g.button;
    }
  }
  function legal(g){
    const p=g.players[g.turn];
    if(!p) return null;
    const call=Math.min(p.stack,g.bet-p.street), max=p.street+p.stack;
    const reopen=p.actedAt===null || g.bet-p.actedAt>=g.minRaise;
    const canRaise=max>g.bet && reopen && g.players.some(o=>o!==p && !o.folded && o.stack>0);
    return {call,max,min:Math.min(max,g.bet+g.minRaise),canRaise};
  }
  function target(g,fraction){
    const l=legal(g),pot=sum(g.players.map(p=>p.paid));
    return Math.min(l.max,Math.max(l.min,g.bet+Math.round((pot+l.call)*fraction)));
  }
  function act(g,action,amount){
    if(g.payouts) return false;
    const i=g.turn,p=g.players[i],l=legal(g);
    let note;
    const potBefore=sum(g.players.map(o=>o.paid)), previousBet=g.bet;
    if(action==="fold"){p.folded=true;note="弃牌";}
    else if(action==="call" || action==="check"){
      if(action==="check" && l.call) return false;
      put(p,l.call);note=l.call?"跟注 "+l.call:"过牌";
    }else if(action==="raise"){
      if(!l.canRaise || !Number.isSafeInteger(amount) || amount<l.min || amount>l.max) return false;
      const raise=amount-g.bet;
      put(p,amount-p.street);
      g.minRaise=Math.max(g.minRaise,raise);g.bet=amount;g.aggressor=i;
      if(i===0){
        g.bluff=g.board.length?evaluate([...p.cards,...g.board]).type===0:
          rank(p.cards[0])!==rank(p.cards[1]) && Math.max(...p.cards.map(rank))<=10;
      }
      note="加注至 "+amount;
    }else return false;
    if(!p.stack && !p.folded){
      note+=" · 全下";
      if(i===0) g.highlight.push(action==="raise" && amount-previousBet>=potBefore+l.call?"满池全下":"全下入池");
    }
    p.actedAt=g.bet;g.last=note;g.lastSeat=i;
    advance(g,i);return true;
  }
  function concede(g){
    if(g.payouts || g.players[0].folded || !g.players[0].stack) return false;
    if(g.turn===0) return act(g,"fold");
    g.players[0].folded=true;g.last="认输弃牌";g.lastSeat=0;
    advance(g,(g.turn+g.players.length-1)%g.players.length);
    return true;
  }
  function equity(cards,board,opponents,random=Math.random){
    // Sample only unseen cards. The saved deck order and opponents' hole cards are private.
    const seen=new Set([...cards,...board]), pool=Array.from({length:52},(_,i)=>i).filter(c=>!seen.has(c));
    const trials=36, needed=5-board.length+2*opponents;
    let wins=0;
    for(let t=0;t<trials;t++){
      const sample=pool.slice();
      for(let j=0;j<needed;j++){
        const k=j+Math.floor(random()*(sample.length-j));
        [sample[j],sample[k]]=[sample[k],sample[j]];
      }
      const publicCards=[...board,...sample.slice(0,5-board.length)];
      const own=evaluate([...cards,...publicCards]).score;
      let tied=1,beaten=false;
      for(let j=0;j<opponents;j++){
        const k=5-board.length+2*j, other=evaluate([sample[k],sample[k+1],...publicCards]).score;
        if(other>own){beaten=true;break;}
        if(other===own) tied++;
      }
      if(!beaten) wins+=1/tied;
    }
    return wins/trials;
  }
  function decide(g,style,random=Math.random){
    const p=g.players[g.turn], l=legal(g);
    const odds=l.call/(sum(g.players.map(o=>o.paid))+l.call);
    const strength=equity(p.cards,g.board,g.players.filter(o=>!o.folded && o!==p).length,random);
    const bluff={gambler:.27,schemer:.14,tsundere:g.bet>g.bb?.24:.11,gentle:.025,analyst:.045}[style.key];
    const slow=style.key==="schemer" && strength>.72 && random()<.48;
    if(l.canRaise && !slow && (strength>.67-style.aggression*.06 || random()<bluff)){
      return ["raise",strength>.9 && random()<.35?l.max:target(g,style.key==="gambler"?1:.5)];
    }
    if(l.call && strength<odds+(style.key==="gentle"?.1:.025)-style.aggression*.045) return ["fold"];
    return [l.call?"call":"check"];
  }
  return {ranks,evaluate,positions,splitPots,start,act,concede,legal,target,decide};
})(typeof window==="undefined"?require("./phone_salon_fx.js").shuffle:window.__ZM_SALON.shuffle);

function mountHoldem(host,options){
  const R=HoldemRules, streets=["翻牌前 Pre-Flop","翻牌 Flop","转牌 Turn","河牌 River"];
  const spec={
    title:"德州扑克",event:"poker",stakeLabel:"小盲 / 大盲",stakeLabels:options.stakes.map(n=>n/2+" / "+n),
    fields:[["seats","牌桌",[2,3],["1v1 单挑","3 人桌"]]],
    rules:"每人两张底牌，与五张公共牌选出最佳五张。买入上限 20 个大盲，筹码全下后按投入分池。离桌保留进度，弃牌或主动认输时已投入的筹码全部留在底池。",
    start:R.start,botSeat:s=>s.game.turn>0?s.game.turn:0,
    valid(g,cfg){
      const ps=g.players;
      if(!Array.isArray(ps) || ps.length!==cfg.seats || g.bb!==cfg.stake || ![0,1,2,3].includes(g.street) ||
        !ps.every(p=>Array.isArray(p.cards) && p.cards.length===2 && [p.stack,p.street,p.paid].every(v=>Number.isSafeInteger(v) && v>=0) &&
        p.paid+p.stack<=20*g.bb && p.street<=p.paid) || !Array.isArray(g.highlight)) return false;
      if(!Number.isInteger(g.button) || !ps[g.button] || !Number.isInteger(g.turn) ||
        ![g.bet,g.minRaise].every(v=>Number.isSafeInteger(v) && v>=0) ||
        !Array.isArray(g.deck) || !Array.isArray(g.board)) return false;
      const cards=[...g.deck,...g.board,...ps.flatMap(p=>p.cards)];
      const finished=Array.isArray(g.payouts) && g.turn===-1 && g.payouts.length===ps.length &&
        g.payouts.every(v=>Number.isSafeInteger(v) && v>=0) && Array.isArray(g.pots) &&
        g.pots.every(p=>Number.isSafeInteger(p.amount) && p.amount>0 && Array.isArray(p.winners) &&
          p.winners.length>0 && p.winners.every(i=>Number.isInteger(i) && !!ps[i]));
      return g.board.length===[0,3,4,5][g.street] && cards.length===52 && new Set(cards).size===52 &&
        cards.every(c=>Number.isInteger(c) && c>=0 && c<52) &&
        (finished || (g.pots===null && g.payouts===null && ps[g.turn]?.stack>0 && !ps[g.turn].folded));
    },
    bot:(s,ui,style)=>R.act(s.game,...R.decide(s.game,style)),
    result(s){
      const g=s.game;if(!g.payouts) return null;
      const me=g.players[0], net=g.payouts[0]-me.paid;
      const label=me.folded?"我已弃牌":g.showdown?"我摊出"+R.evaluate([...me.cards,...g.board]).name:"对手弃牌";
      const outcome=me.folded?"lose":net>0?"win":net<0?"lose":"push";
      return {net,outcome,summary:[label,...g.highlight,`投入 ${me.paid}，分得 ${g.payouts[0]}`].join(" · ")};
    },
    action(s,action,value,ui){
      const g=s.game;
      if(action==="concede") return R.concede(g);
      if(g.turn!==0) return false;
      if(action==="half" || action==="pot") return R.act(g,"raise",R.target(g,action==="half"?.5:1));
      if(action==="raiseTo"){
        const ok=R.act(g,"raise",Number(ui.input("raiseSize")));
        if(!ok){const l=R.legal(g);ui.notice(`请输入 ${l.min} 至 ${l.max} 之间的整数筹码。`);}
        return ok;
      }
      if(action==="allin"){const l=R.legal(g);return l.max<=g.bet?R.act(g,"call"):R.act(g,"raise",l.max);}
      return R.act(g,action);
    },
    css:`#surface{display:grid;gap:8px}.pseat{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:3px;align-items:center;margin:7px 0;padding:7px;border:1px solid #ffffff42;border-radius:8px}.pseat.current{border-color:#f1cd7b}.pseat small,.felt small{color:#dbebdc}.pseat .faces{justify-content:flex-end}.pseat small{display:block}.raise-size{width:6em;font:inherit;color:inherit;background:var(--panel);border:1px solid var(--edge);border-radius:6px;padding:7px}`,
    view(s,ui){
      const g=s.game, pos=R.positions(g.players.length,g.button), me=g.players[0], pot=g.players.reduce((v,p)=>v+p.paid,0);
      const label=i=>(i===g.button?"BTN ":"")+(i===pos.sb?"SB":i===pos.bb?"BB":"");
      const showdown=g.showdown, rows=g.players.map((p,i)=>{
        const reveal=i===0 || (showdown && !p.folded);
        const best=showdown && reveal && !p.folded?R.evaluate([...p.cards,...g.board]):null;
        const cards=reveal?p.cards.map(c=>ui.cardFace(c,best?.best.includes(c))).join(""):'<span class="hole">◆</span>'.repeat(2);
        return `<div class="pseat ${g.turn===i?"current":""}"><span>${ui.esc(ui.name(i))} <b>${label(i)}</b><small>${p.folded?"已弃牌":!p.stack?"全下":"余筹 "+p.stack} · 本街 ${p.street}${best?" · "+best.name:""}</small></span><div class="faces">${cards}</div>${best?`<div class="faces" style="grid-column:1/-1"><small>最佳五张</small>${best.best.map(c=>ui.cardFace(c,true)).join("")}</div>`:""}</div>`;
      }).join("");
      const best=showdown && !me.folded?R.evaluate([...me.cards,...g.board]).best:[];
      const community=g.board.map(c=>ui.cardFace(c,best.includes(c))).join("")+'<span class="hole">·</span>'.repeat(5-g.board.length);
      let action="";
      if(g.turn===0){
        const l=R.legal(g);
        action=`<section class="panel"><b>轮到你 · 需跟 ${l.call}</b><div class="row">${ui.button("fold","弃牌")}${ui.button(l.call?"call":"check",l.call?"跟注 "+l.call:"过牌",false,true)}${ui.button("half","半池",!l.canRaise)}${ui.button("pot","满池",!l.canRaise)}${ui.button("allin","全下",!l.canRaise && l.call<me.stack)}</div>
          ${l.canRaise?`<div class="row"><label>加注至 <input class="raise-size" id="raiseSize" type="number" inputmode="numeric" min="${l.min}" max="${l.max}" value="${l.min}"></label>${ui.button("raiseTo","确认加注")}</div>`:""}</section>`;
      }
      if(g.turn>0 && !me.folded && me.stack) action=`<div class="row">${ui.button("concede","认输 · 放弃已投筹码")}</div>`;
      const pots=g.pots?g.pots.map((p,i)=>`${p.refund?"退回未跟注":i?"边池":"主池"} ${p.amount} → ${p.winners.map(j=>ui.esc(ui.name(j))).join("、")}`).join("<br>"):"";
      return `<section class="felt"><b>${streets[g.street]} · 底池 ${pot}</b><div class="faces">${community}</div>${rows}<p>${Number.isInteger(g.lastSeat)?ui.esc(ui.name(g.lastSeat))+" · ":""}${ui.esc(g.last)}</p>${pots}</section>${action}`;
    }
  };
  return window.__ZM_SALON.mountTable(host,options,spec);
}
if(typeof window==="undefined" && typeof module!=="undefined") module.exports={HoldemRules,mountHoldem};
