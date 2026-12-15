const OldmaidRules=((shuffle)=>{
  "use strict";
  const joker=52, rank=c=>Math.floor(c/4);
  function discardPairs(cards){
    const hand=[],pairs=[];
    for(const c of cards){
      const match=c===joker?-1:hand.findIndex(o=>rank(o)===rank(c));
      if(match<0) hand.push(c);
      else pairs.push([hand.splice(match,1)[0],c]);
    }
    return {hand,pairs};
  }
  function loser(hands){
    const remaining=hands.flat();
    return remaining.length===1 && remaining[0]===joker?hands.findIndex(h=>h.includes(joker)):-1;
  }
  function next(g,seat){
    for(let j=1;j<=g.hands.length;j++){
      const i=(seat+j)%g.hands.length;
      if(g.hands[i].length) return i;
    }
    return -1;
  }
  function start(cfg,round,wallet,random=Math.random){
    const deck=Array.from({length:cfg.deck-1},(_,i)=>i);
    deck.push(joker);shuffle(deck,random);
    const dealt=Array.from({length:cfg.seats},()=>[]);
    deck.forEach((c,i)=>dealt[i%cfg.seats].push(c));
    const cleared=dealt.map(discardPairs),hands=cleared.map(r=>r.hand);
    const g={hands,discard:cleared.flatMap(r=>r.pairs.flat()),opening:cleared.map(r=>r.pairs.length),turn:0,
      steps:0,loser:loser(hands),last:null,offered:false,seed:Math.floor(random()*0x100000000)};
    g.turn=next(g,(round-2+cfg.seats)%cfg.seats);
    return g;
  }
  function draw(g,index,random=Math.random){
    if(g.loser>=0) return false;
    const actor=g.turn,from=next(g,actor),hand=g.hands[actor],source=g.hands[from];
    if(!Number.isInteger(index) || index<0 || index>=source.length) return false;
    const c=source.splice(index,1)[0],match=c===joker?-1:hand.findIndex(o=>rank(o)===rank(c));
    const pair=match>=0?[hand.splice(match,1)[0],c]:[];
    if(pair.length) g.discard.push(...pair);
    else hand.splice(Math.floor(random()*(hand.length+1)),0,c);
    g.steps++;g.last={actor,from,c,pair};g.loser=loser(g.hands);
    g.turn=next(g,actor);g.offered=false;g.seed=Math.floor(random()*0x100000000);
    return true;
  }
  // Each concealed card has one tell per turn, stable across probing and remounts.
  function tell(g,index,style){
    const card=g.hands[next(g,g.turn)][index];
    let bits=Math.imul(g.seed^(card+1),0x45d9f3b);
    bits=Math.imul(bits^(bits>>>16),0x45d9f3b);
    const roll=((bits^(bits>>>16))>>>0)/0x100000000;
    const truthful={gentle:.76,tsundere:.72,analyst:.58,gambler:.53,schemer:.39}[style]??.5;
    return ((card===joker)===(roll<truthful))?"wary":"calm";
  }
  function moveJoker(hand,index){
    const old=hand.indexOf(joker);
    if(old<0 || old===index || !Number.isInteger(index) || index<0 || index>=hand.length) return false;
    hand.splice(old,1);hand.splice(index,0,joker);return true;
  }
  function chooseIndex(count,style,random=Math.random){
    if(count>2 && style==="tsundere" && random()<.3) return count-1;
    if(count>2 && style==="gentle" && random()<.3) return Math.floor(count/2);
    return Math.floor(random()*count);
  }
  return {joker,discardPairs,loser,next,start,draw,tell,moveJoker,chooseIndex};
})(typeof window==="undefined"?require("./phone_salon_fx.js").shuffle:window.__ZM_SALON.shuffle);

function mountOldmaid(host,options){
  const R=OldmaidRules, fx=window.__ZM_SALON;
  const mustOffer=g=>g.turn!==0 && R.next(g,g.turn)===0 && !g.offered && g.hands[0].length>1;
  const botSeat=s=>s.game.turn && !mustOffer(s.game)?s.game.turn:0;
  const spec={
    title:"抽鬼牌",event:"calm",wager:"请让最后握着鬼牌的人兑现一个轻松的小惩罚，由赢家提议，留给我回应",
    fields:[["seats","牌桌",[2,3],["1v1 读心对决","3 人桌"]],["deck","牌堆",[25,53],["快速 · 25 张","标准 · 53 张"]]],
    rules:"发牌后自动弃掉同点数的对子。点牌背试探对手的表情，可以换牌，再确认抽走。空手即离场，最后握着鬼牌的人输。三人桌输家各付一份底注给两位赢家。",
    stakeLabel:"每位赢家彩头",start:R.start,botSeat,
    valid(g,cfg){
      if(!Array.isArray(g.hands) || g.hands.length!==cfg.seats || !Array.isArray(g.discard) ||
        !Array.isArray(g.opening) || g.opening.length!==cfg.seats || !g.opening.every(n=>Number.isInteger(n) && n>=0) ||
        !Number.isSafeInteger(g.steps) || g.steps<0 || !Number.isSafeInteger(g.seed) || typeof g.offered!=="boolean" ||
        !Number.isInteger(g.turn) || !g.hands[g.turn]?.length) return false;
      if(!g.hands.every(h=>Array.isArray(h) && new Set(h.map(c=>Math.floor(c/4))).size===h.length)) return false;
      const last=g.last;
      if(last!==null && (!last || !g.hands[last.actor] || !g.hands[last.from] || !Array.isArray(last.pair) ||
        ![0,2].includes(last.pair.length) || !last.pair.every(c=>g.discard.includes(c)))) return false;
      if(g.discard.length%2 || g.discard.some((c,i)=>i%2 && Math.floor(c/4)!==Math.floor(g.discard[i-1]/4))) return false;
      const cards=[...g.hands.flat(),...g.discard];
      return cards.length===cfg.deck && new Set(cards).size===cfg.deck && g.hands.some(h=>h.includes(R.joker)) &&
        cards.every(c=>c===R.joker || Number.isInteger(c) && c>=0 && c<cfg.deck-1) && g.loser===R.loser(g.hands);
    },
    exposure:cfg=>cfg.stake*(cfg.seats-1),
    bot(s,ui,style){
      const g=s.game,source=g.hands[R.next(g,g.turn)];
      return R.draw(g,R.chooseIndex(source.length,style.key));
    },
    result(s){
      const g=s.game;
      if(g.loser<0) return null;
      const loss=g.loser===0,who=loss?"我":s.names[g.loser-1];
      return {net:loss?-s.cfg.stake*(s.cfg.seats-1):s.cfg.stake,outcome:loss?"lose":"win",
        summary:`${s.cfg.deck} 张牌，${g.steps} 次抽牌，${who}最后握着鬼牌，领下小惩罚`};
    },
    action(s,action,value,ui){
      const g=s.game,hand=g.hands[0],i=Number(value);
      if(action==="offer" && mustOffer(g)){g.offered=true;return true;}
      if((g.turn===0 || mustOffer(g)) && hand.length>1){
        if(action==="shuffle"){fx.shuffle(hand);return true;}
        if(action==="jokerPos") return R.moveJoker(hand,i);
      }
      if(g.turn!==0) return false;
      const from=R.next(g,0);
      if(action==="probe" && Number.isInteger(i) && i>=0 && i<g.hands[from].length){
        ui.local.probe=i;ui.paint();
        ui.speak(from,R.tell(g,i,fx.styleOf(ui.name(from)).key));return false;
      }
      if(action==="take"){
        const selected=ui.local.probe;
        delete ui.local.probe;return R.draw(g,selected);
      }
      return false;
    },
    css:`#surface{display:grid;gap:8px}.fan{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:3px;padding:10px 1px}.fan button{flex:0 1 43px;min-width:38px;height:58px;color:#f8ddad;background:repeating-linear-gradient(45deg,#41415c 0 5px,#514c6a 5px 7px);border:2px double #d3b682;transform:rotate(var(--tilt));font:bold 15px Georgia}.fan button[aria-pressed=true]{outline:3px solid #ffd17c;transform:translateY(-5px)}.pair-flash{animation:clear-pair .32s ease-out}@keyframes clear-pair{from{opacity:.3;transform:translateY(-3px)}}.felt small{color:#dae9de}.hand-slot{padding:2px;min-height:44px}`,
    view(s,ui){
      const g=s.game, own=g.hands[0], actor=g.turn,from=R.next(g,actor),selected=ui.local.probe;
      const name=i=>ui.esc(ui.name(i));
      let last="发牌配对 · "+g.opening.map((n,i)=>name(i)+" "+n+" 对").join(" / ");
      if(g.last){
        const t=g.last;
        last=name(t.actor)+"从"+name(t.from)+"抽走一张"+(t.pair.length?"，弃对 "+t.pair.map(c=>ui.cardFace(c)).join(""):"，未成对");
      }
      let interaction="";
      if(!s.result && actor===0){
        const source=g.hands[from];
        const fan=source.map((c,i)=>`<button data-action="probe" data-value="${i}" aria-label="试探第 ${i+1} 张" aria-pressed="${selected===i}" style="--tilt:${(i-(source.length-1)/2)*1.5}deg">◆ ${i+1}</button>`).join("");
        const tell=selected===undefined?"点一张牌背，看看对手的反应。":name(from)+fx.line(ui.name(from),R.tell(g,selected,fx.styleOf(ui.name(from)).key));
        interaction=`<section class="felt"><b>从${name(from)}手中抽牌</b><div class="fan">${fan}</div><p>${tell}</p>${ui.button("take",selected===undefined?"确认抽牌":`抽走第 ${selected+1} 张`,selected===undefined,true)}</section>`;
      }else if(!s.result){
        interaction=`<section class="felt"><b>${name(actor)}${mustOffer(g)?"等你出示手牌":"正在抽牌"}</b></section>`;
      }
      const canArrange=!s.result && (actor===0 || mustOffer(g)) && own.length>1;
      const moving=canArrange && own.includes(R.joker);
      const faces=own.map((c,i)=>moving?`<button class="hand-slot" data-action="jokerPos" data-value="${i}" aria-label="把鬼牌移到第 ${i+1} 位">${ui.cardFace(c)}</button>`:ui.cardFace(c)).join("");
      return `<section class="panel"><small>${g.hands.map((h,i)=>name(i)+" "+(h.length?h.length+" 张":"已脱手")).join(" / ")}</small>
        <p class="${!fx.reduced() && (!g.last || g.last.pair.length)?"pair-flash":""}">${last}</p></section>${interaction}
        <section class="panel"><b>我的手牌</b><div class="faces">${faces||"已全部脱手"}</div>${moving?"<small>点自己的牌位，可将鬼牌移到那里。</small>":""}<div class="row">${canArrange?ui.button("shuffle","洗乱手牌"):""}${!s.result && mustOffer(g)?ui.button("offer","出示手牌",false,true):""}</div></section>`;
    }
  };
  return fx.mountTable(host,options,spec);
}
if(typeof window==="undefined" && typeof module!=="undefined") module.exports={OldmaidRules,mountOldmaid};
