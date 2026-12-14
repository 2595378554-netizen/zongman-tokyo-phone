// 一靴 6 副，实体牌编号 0..311。花色、点数按单副的编号读取。
const BjRules = (() => {
  "use strict";
  const value=id=>Math.min(10,Math.floor((id%52)/4)+1);
  function shoe(){
    const cards=Array.from({length:312},(_,i)=>i);
    for(let i=cards.length-1;i>0;i--){
      const j=Math.floor(Math.random()*(i+1));
      [cards[i],cards[j]]=[cards[j],cards[i]];
    }
    return cards;
  }
  function score(cards){
    let points=cards.reduce((sum,id)=>sum+value(id),0);
    const soft=points<=11 && cards.some(id=>value(id)===1);
    if(soft) points+=10;
    return {points,soft,natural:cards.length===2 && points===21,dragon:cards.length===5 && points<=21};
  }
  function initial(){
    return {dealerName:"霞之丘诗羽",shoe:shoe(),stake:200,streak:0,records:[],round:0,handState:null};
  }
  const hand=(cards,bet)=>({cards,bet,doubled:false});
  const exposure=h=>h.hands.reduce((sum,p)=>sum+p.bet,h.insurance);
  const enough=(wallet,total)=>wallet==="∞" || wallet>=total;
  function actions(s,wallet){
    const h=s.handState;
    if(!h || h.phase==="end") return [];
    if(h.phase==="insurance") return enough(wallet,exposure(h)+s.stake/2)?["decline","insure"]:["decline"];
    if(h.phase==="dealer") return ["step","skip"];
    const p=h.hands[h.active], result=["hit","stand"];
    if(p.cards.length===2){
      const first=h.hands.length===1;
      if(first && !h.insurance) result.push("surrender");
      if(enough(wallet,exposure(h)+p.bet)){
        result.push("double");
        if(first && value(p.cards[0])===value(p.cards[1])) result.push("split");
      }
    }
    return result;
  }
  function checkNatural(h){
    h.phase=score(h.dealer).natural || score(h.hands[0].cards).natural ? "dealer":"play";
  }
  function deal(s,wallet){
    if((s.handState && s.handState.phase!=="end") || !enough(wallet,s.stake)) return false;
    const draw=()=>s.shoe.pop();
    const player=[draw()],dealer=[draw()];
    player.push(draw());
    dealer.push(draw());
    s.round++;
    const h=s.handState={phase:"play",dealer,hands:[hand(player,s.stake)],active:0,insurance:0};
    if(value(dealer[0])===1 && !score(player).natural && enough(wallet,s.stake*1.5)) h.phase="insurance";
    else checkNatural(h);
    return true;
  }
  function advanceHand(h){
    while(h.active<h.hands.length){
      const p=h.hands[h.active];
      if(!p.stood && p.cards.length<5 && score(p.cards).points<21) return;
      h.active++;
    }
    h.phase="dealer";
  }
  function needsCard(h){
    if(score(h.dealer).points>=17) return false;
    return h.hands.some(p=>{
      const total=score(p.cards);
      return total.points<=21 && !total.dragon && !(h.hands.length===1 && total.natural);
    });
  }
  function outcome(h,p){
    const player=score(p.cards),dealer=score(h.dealer);
    const natural=h.hands.length===1 && player.natural;
    if(h.fold==="surrender") return ["投降",-Math.ceil(p.bet/2)];
    if(h.fold==="forfeit") return ["认输",-p.bet];
    if(dealer.natural) return natural?["双方天生，和局",0]:["庄家天生",-p.bet];
    if(natural) return ["天生 21 点",p.bet*1.5];
    if(player.points>21) return ["爆牌",-p.bet];
    if(player.dragon) return ["五小龙",2*p.bet];
    if(dealer.points>21) return ["庄家爆牌",p.bet];
    if(player.points===dealer.points) return ["和局",0];
    return player.points>dealer.points?["胜",p.bet]:["负",-p.bet];
  }
  function settle(s,wallet,capLeft){
    const h=s.handState;
    if(h.phase==="end") return;
    const dealer=score(h.dealer);
    const insuranceNet=h.insurance ? (dealer.natural?2:-1)*h.insurance : 0;
    const hands=h.hands.map(p=>{
      const [title,profit]=outcome(h,p);
      return {title,profit,points:score(p.cards).points,doubled:p.doubled,bet:p.bet};
    });
    const net=hands.reduce((sum,p)=>sum+p.profit,insuranceNet);
    if(net>0) s.streak++;
    if(net<0) s.streak=0;
    const blackCard=wallet==="∞";
    const bonus=!blackCard && net>0 && s.streak>=3 ? Math.min(500,Math.ceil(net/100)*10) : 0;
    const rawTotal=net+bonus;
    const hasCap=typeof capLeft==="number" && Number.isFinite(capLeft);
    const cashDelta=blackCard?0:(rawTotal>0 ? (hasCap?Math.min(rawTotal,Math.max(0,capLeft)):rawTotal) : Math.max(-wallet,rawTotal));
    const salonCapped=!blackCard && rawTotal>0 && cashDelta<rawTotal;
    const highlights=[];
    if(hands.some(p=>p.title==="天生 21 点")) highlights.push("起手就是天生 21 点");
    if(hands.some(p=>p.title==="五小龙")) highlights.push("凑出了五小龙");
    if(hands.some(p=>p.doubled && p.profit>0)) highlights.push("加倍获胜");
    if(hands.length===2 && hands.every(p=>p.profit>0)) highlights.push("分牌两手全胜");
    if(s.streak>=3 && net>0) highlights.push("拿下 "+s.streak+" 连胜");
    if(net<0 && !h.fold){
      if(dealer.natural) highlights.push("被庄家天生 21 点压制");
      if(hands.some(p=>p.points>21)) highlights.push("贪牌爆牌");
      if(hands.some(p=>p.doubled && p.profit<0)) highlights.push("加倍翻车");
    }
    const reshuffled=s.shoe.length<65;
    if(reshuffled) s.shoe=shoe();
    const result={round:s.round,dealerName:s.dealerName,dealerPoints:dealer.points,hands,insuranceNet,
      net,bonus,cashDelta,salonCapped,blackCard,streak:s.streak,reshuffled,highlights,fold:h.fold||""};
    h.phase="end";
    s.records.unshift(result);
    s.records.length=Math.min(s.records.length,30);
  }
  function act(s,action,wallet,capLeft){
    if(action==="deal") return deal(s,wallet);
    const h=s.handState;
    if(!h || h.phase==="end") return false;
    if(action==="forfeit"){
      if(!["insurance","play"].includes(h.phase)) return false;
    }else if(!actions(s,wallet).includes(action)) return false;
    if(action==="forfeit" || action==="surrender"){
      h.fold=action;
      settle(s,wallet,capLeft);
    }else if(h.phase==="insurance"){
      if(action==="insure") h.insurance=s.stake/2;
      checkNatural(h);
    }else if(h.phase==="dealer"){
      if(action==="skip") while(needsCard(h)) h.dealer.push(s.shoe.pop());
      if(needsCard(h)) h.dealer.push(s.shoe.pop());
      else settle(s,wallet,capLeft);
    }else{
      const p=h.hands[h.active];
      if(action==="split"){
        const aces=value(p.cards[0])===1;
        const second=hand([p.cards.pop()],p.bet);
        h.hands.push(second);
        for(const part of h.hands){
          part.cards.push(s.shoe.pop());
          part.stood=aces;
        }
      }else{
        if(action==="double"){p.doubled=true;p.bet*=2;}
        if(action!=="stand") p.cards.push(s.shoe.pop());
        p.stood=action!=="hit";
      }
      advanceHand(h);
    }
    return true;
  }
  return {value,score,initial,exposure,enough,actions,act,needsCard};
})();

function mountBj(host,options){
  "use strict";
  const {portrait,escape,stakes}=options;
  const R=BjRules, fx=window.__ZM_SALON;
  const {money,signed}=fx;
  const balance=()=>window.zmState().钱包;
  const root=host.attachShadow({mode:"open"});
  root.innerHTML=`<style>
:host{display:flex;flex:1 0 auto;justify-content:center;min-width:0;background:#190e1c;color:#fff1d6;font:15px/1.45 "Microsoft YaHei","PingFang SC",system-ui,sans-serif;color-scheme:dark;--gold:#f6d184;--cream:#fff1d6;--serif:"Songti SC","SimSun",serif}
*{box-sizing:border-box}
button{font:inherit;color:inherit;cursor:pointer;touch-action:manipulation;border:1px solid #e5c88c66;border-radius:11px;background:#ffffff08;min-height:38px;padding:0 12px}
button:focus-visible{outline:3px solid #8cdeff;outline-offset:3px}
button:disabled{opacity:.43;cursor:default}
button:active:enabled{filter:brightness(1.22)}
h1,h2,p{margin:0}
main{container-type:inline-size;width:min(440px,100%);min-height:490px;overflow:hidden;display:flex;flex-direction:column;background:#24141f;box-shadow:0 24px 80px #0008}
header,.line,.seat,.buttons,.chips,.brand{display:flex;align-items:center}
header,.line,.chips{justify-content:space-between}
header{padding:calc(11px + env(safe-area-inset-top)) 5% 11px;border-bottom:1px solid #d6ae6588;background:linear-gradient(110deg,#301623,#1a111b)}
.brand{gap:11px}.spade{font:38px Georgia;color:var(--gold)}
h1{font:700 25px/1.14 var(--serif);letter-spacing:.07em}
small{font-size:10px;letter-spacing:.18em;color:#e3c590}
header button{font-size:13px;padding:0 10px;margin-left:5px}
.felt{position:relative;isolation:isolate;overflow:hidden;flex:1;display:flex;flex-direction:column;background:radial-gradient(ellipse at 50% 48%,#88364a,#591b34 61%,#2b1527)}
.felt:before{content:"";position:absolute;inset:0;z-index:-1;opacity:.2;background:repeating-linear-gradient(45deg,#fff1 0 1px,transparent 1px 3px),repeating-linear-gradient(-45deg,#0002 0 1px,transparent 1px 3px)}
.dealer{position:relative;isolation:isolate;padding:20px 5% 16px;min-height:clamp(170px,46cqw,203px);display:flex;flex-direction:column;justify-content:center}
.dealer:before{content:"";position:absolute;z-index:-2;right:-8%;top:5%;width:54%;aspect-ratio:1;border:1px solid #efc97955;border-radius:50%;outline:1px solid #efc97935;outline-offset:6px;background:radial-gradient(circle,#ce985478 0%,transparent 70%)}
.dealer img{position:absolute;z-index:-1;top:4%;right:-3%;height:103%;width:52%;object-fit:contain;object-position:top center;mask-image:linear-gradient(black 73%,transparent 100%);pointer-events:none}
.seat{gap:9px;margin-bottom:12px;font-weight:700}
.name{font:700 19px var(--serif);text-shadow:0 1px 4px #190514}
.role{color:#f4d398;font-size:12px;border:1px solid #f2ca8180;border-radius:5px;padding:1px 6px;background:#30112199}
.total{display:inline-block;min-width:52px;padding:3px 9px;border-radius:14px;background:#220f1ede;color:#ffda8d;font-size:14px;text-align:center;font-variant-numeric:tabular-nums}
.cards{--width:clamp(62px,19cqw,82px);--height:calc(var(--width)*1.4);display:grid;grid-template-columns:repeat(calc(var(--n) - 1),minmax(0,1fr)) var(--width);width:min(100%,calc(var(--n)*(var(--width) + 8px) - 8px));min-height:var(--height);align-items:center}
.cards:has(>:only-child){grid-template-columns:var(--width)}
.dealer .cards{max-width:58%}
.dealer .cards:has(>:nth-child(4)){max-width:100%}
.card,.empty{position:relative;width:var(--width);height:var(--height);border-radius:8px;overflow:hidden}
.card{font-family:Georgia,"Times New Roman",serif;background:linear-gradient(140deg,#fffef7,#f7ebda);border:1px solid #ead9b3;color:#20202f;box-shadow:0 3px 0 #b9a78f,-1px 5px 9px #17091266;line-height:1}
.red{color:#c02945}
.corner{position:absolute;top:5%;left:2%;width:24%;text-align:center;font:bold calc(var(--width)*.26)/1 Georgia;letter-spacing:-.07em}
.corner span{display:block;font-size:.92em;font-weight:400}
.corner.bottom{transform:rotate(180deg);inset:auto 2% 5% auto}
.center{display:grid;place-items:center;position:absolute;inset:20% 16%;font:calc(var(--width)*.62)/1 Georgia}
.pips{position:absolute;inset:15% 36%;font:calc(var(--width)*.20)/1 Georgia}
.pips span{position:absolute;transform:translate(-50%,-50%)}
.pips .lower{transform:translate(-50%,-50%) rotate(180deg)}
.center.court{font:700 calc(var(--width)*.49)/1 Georgia;border:1px solid #c4a36488;inset:23% 24%;background:#d9b05d13}
.court:before{content:"♛";color:#b58939;font-size:calc(var(--width)*.25)}
.back{border:2px solid #f7dea6;background:repeating-linear-gradient(45deg,transparent 0 7px,#edce843d 7px 8px),repeating-linear-gradient(-45deg,#26243d 0 7px,#8d6b50 7px 8px)}
.back:before{content:"";position:absolute;inset:4px;border:1px solid #d4b275;outline:1px solid #d4b27580;outline-offset:-4px}
.back:after{content:"♠";position:absolute;inset:29% 19%;border:1px solid #dbba76;outline:2px solid #27203b;border-radius:50%;background:#27203b;color:var(--gold);display:grid;place-items:center;font:calc(var(--width)*.4) Georgia}
.empty{border:1px dashed #f9d39370;background:#210e181f;display:grid;place-items:center;font:26px Georgia;color:#edcd8759}
.banner{position:relative;text-align:center;padding:14px 5% 9px;flex:1;display:grid;align-content:center;gap:6px}
.banner:before{content:"";position:absolute;inset:0 -16% -250px;border-radius:50% 50% 0 0 / 36px 36px 0 0;border:1px solid #edcb8380;outline:1px solid #edcb8340;outline-offset:4px;pointer-events:none;box-shadow:inset 0 12px 24px #23091d59}
.banner h2{font:700 22px/1.35 var(--serif);color:#ffe5a9;letter-spacing:.04em;text-shadow:0 1px 4px #240415}
.banner p{font-size:13px;color:#f9dfd6}
.player{padding:7px 5% 22px;display:grid;justify-items:center}
.player .cards{margin:auto}
.panel{background:linear-gradient(155deg,#321c2d,#1c1422);border-top:1px solid #bf945b;padding:15px 5% calc(18px + env(safe-area-inset-bottom))}
.line{font-size:13px;color:#efdbcc}.line b{font:700 21px Georgia;color:var(--gold);margin-left:6px}
.chips{margin:15px 0 19px;justify-content:space-around;gap:5px}
.chip{--ink:#8f3246;position:relative;isolation:isolate;display:grid;place-items:center;width:min(16cqw,65px);aspect-ratio:1;padding:0;border:3px solid var(--ink);border-radius:50%;background:repeating-conic-gradient(#ffebbd 0 13deg,var(--ink) 13deg 45deg);font:bold min(4cqw,17px) Georgia;box-shadow:0 4px 0 #100c15,0 6px 9px #120912ad;color:white}
.chip:before{content:"";position:absolute;inset:10%;border-radius:50%;border:1px solid #fff0ba;background:var(--ink);z-index:-1;box-shadow:0 0 0 2px var(--ink)}
.chip:nth-child(2){--ink:#2a6c66}.chip:nth-child(3){--ink:#3d568e}.chip:nth-child(4){--ink:#714286}
.chip[aria-pressed=true]{outline:2px solid var(--gold);outline-offset:4px;transform:translateY(-2px)}
.buttons{gap:9px;margin-top:15px}
.buttons button{flex:1;min-height:46px;font-weight:700;font-size:16px;background:#523046}
.buttons .primary{background:linear-gradient(#ffe4a1,#eab258);border-color:#ffe3a3;color:#392114;box-shadow:0 3px 0 #8e5528}
dialog{width:min(90%,355px);max-height:85dvh;overflow:auto;background:#321c2c;color:var(--cream);border:1px solid #bc965f;border-radius:18px;padding:22px}
dialog::backdrop{background:#110810c7}
dialog h2{font:700 22px var(--serif);color:var(--gold);margin-bottom:12px}
dialog p{font-size:14px;line-height:1.75;margin:10px 0}
dialog ol{font-size:14px;padding-left:24px}dialog li{margin:9px 0}
[hidden]{display:none!important}
@media(max-height:740px){
  header{padding-block:6px}.dealer{min-height:145px;padding-block:10px}.dealer img{height:103%}
  .cards{--width:clamp(55px,15cqw,66px)}.seat{margin-bottom:8px}
  .banner{padding-block:10px 5px}.banner h2{font-size:19px}
  .player{padding-bottom:12px}.panel{padding-block:10px calc(12px + env(safe-area-inset-bottom))}
  .chip{width:min(14cqw,54px)}.chips{margin-block:11px 14px}.buttons{margin-top:10px}
}
@media(max-width:355px){.name{font-size:16px}.seat{gap:5px}.role{padding-inline:3px}.line b{font-size:18px}.brand{gap:6px}header button{padding:0 8px}}
@media(prefers-reduced-motion:no-preference){.fresh{animation:deal .24s ease-out}@keyframes deal{from{transform:translate(15px,-12px) rotate(5deg);opacity:.2}}}
${fx.css}
header{padding:6px 3%}.brand{gap:4px}header button{margin:0;padding:0 7px}
#return{font:30px Georgia;color:var(--gold);border:0}
h1{font-size:22px;white-space:nowrap}
.progress{height:3px;background:#573544}.progress i{display:block;height:100%;background:#f7d185}
#shoeLine{padding:5px 5%;font-size:12px;color:#efd19a}
#streak{color:#ffd378;font-weight:bold}
main.hot{outline:2px solid #f4c568;outline-offset:-3px;box-shadow:0 0 22px #e7b253;position:relative}
main.hot:after{content:"";position:absolute;inset:1px;border:2px solid #f6cd75;box-shadow:inset 0 0 18px #ffc64c72;pointer-events:none;z-index:4}
#quick{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;padding:6px 3%}
.dealer-chip{min-width:0;padding:5px 1px;font-size:11px;display:grid;justify-items:center;gap:3px}
.dealer-chip[aria-pressed=true]{border-color:var(--gold);background:#754034}
.dealer .speech{top:1px;left:auto;right:2%;transform:none;max-width:44%;font-size:11px;padding:4px 6px}
.dealer img{top:39px;height:calc(100% - 39px);width:35%;right:5%;object-fit:cover;object-position:center 12%;border:1px solid #dfb16e88;border-radius:16px}
.dealer:has(.speech[hidden]) img{top:6%;height:94%}
.dealer .img-fail img{display:none}
.dealer .seat{max-width:61%;flex-wrap:wrap;gap:5px}
.dealer .name{font-size:17px}
.dealer .cards{max-width:57%}
.dealer .cards:has(>:nth-child(5)){max-width:70%}
.dealer .cards:has(>:nth-child(7)){max-width:100%}
#people{display:flex;justify-content:center;gap:7px;width:100%}
.hand{min-width:0;flex:1;padding:7px;border:1px solid transparent;border-radius:13px}
.hand .seat{justify-content:center;flex-wrap:wrap;gap:5px}
.hand.current{border-color:#ffda88;background:#ffd78316;box-shadow:0 0 10px #ffd78344}
.hand .cards{margin:auto}
.hand.split .cards{--width:min(14cqw,56px)}
.hand.split .name{font-size:14px}
.player{padding:4px 3% 10px}
.panel{padding:11px 4% 16px}
.buttons{flex-wrap:wrap;gap:6px}.buttons button{padding:0 7px;white-space:nowrap}
#actions button{min-height:43px;font-size:15px}
#actions .minor{flex-basis:100%;min-height:32px;font-size:13px;background:none}
#rulesText{line-height:1.7}
.banner{padding:12px 4% 7px}
.banner h2{font-size:20px}
.felt.fast{cursor:pointer}
.flip{position:relative;width:var(--width);height:var(--height);transform-style:preserve-3d;animation:turn .35s ease-out both}
.flip .card{position:absolute;inset:0;backface-visibility:hidden}
.flip .back{transform:rotateY(180deg)}
@keyframes turn{from{transform:perspective(360px) rotateY(180deg)}to{transform:perspective(360px) rotateY(0)}}
@media(max-height:810px){
  .cards{--width:clamp(53px,15cqw,64px)}
  .dealer{min-height:136px;padding-block:11px}
  .player{padding-bottom:4px}.seat{margin-bottom:7px}
  .panel{padding-block:9px 13px}.chips{margin:10px 0 14px}.chip{width:min(13cqw,53px)}
  .buttons{margin-top:9px}.banner{gap:3px}.banner h2{font-size:18px}
}
@media(max-height:675px){
  .dealer{min-height:119px;padding-block:5px}.dealer-chip img{height:27px;width:27px}
  .cards{--width:47px}.player .hand{padding:3px}.banner{padding-top:6px}
  #quick{padding-block:3px}.banner p{font-size:12px}
}
@media(max-width:355px){header button{padding:0 5px}.brand{gap:1px}h1{font-size:18px}.line b{font-size:16px}.dealer-chip{font-size:10px}}
</style>
<main>
  <header>
    <div class="brand"><button id="return" data-action="back" aria-label="返回娱乐城">‹</button><h1>21 点</h1></div>
    <div><button data-action="rules">规则</button> <button data-action="history">战绩</button>
      <button id="choose" data-action="choose">全部角色</button><button id="quit" data-action="quit">认输</button> <button id="mute"></button></div>
  </header>
  <div class="line" id="shoeLine"><span id="shoe"></span><span id="streak"></span></div>
  <div class="progress"><i id="bar"></i></div>
  <div id="quick"></div>
  <section class="felt" id="felt" aria-label="牌桌">
    <div class="dealer">
      <div id="portrait"></div><span class="speech" id="speech" hidden></span>
      <div class="seat"><span class="name" id="name"></span><span class="role">庄家</span><span class="total" id="dealerTotal"></span></div>
      <div class="cards" id="dealer" aria-label="庄家的牌"></div>
    </div>
    <div class="banner" aria-live="polite"><h2 id="message"></h2><p id="detail"></p></div>
    <div class="player"><div id="people"></div></div>
  </section>
  <section class="panel">
    <div class="line"><span>钱包<b id="wallet"></b></span><span>本局筹码<b id="bet"></b></span></div>
    <div class="chips" id="chips"></div>
    <div class="buttons" id="actions"></div>
  </section>
</main>
<dialog id="modal" aria-labelledby="heading"></dialog>`;
  const $=id=>root.getElementById(id);
  const modal=$("modal"), clock=fx.clock();
  const journal=fx.journal(options,restore,text=>{$("detail").textContent=text;});
  let state,paused=false;
  fx.attach(root);
  const ranks = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"];
  const suits = ["♠","♥","♣","♦"];
  function pips(count,suit){
    const positions=[];
    const rows=count>=9 ? [0,33,67,100] : count>=6 ? [0,50,100] : [0,100];
    for(const y of rows){
      if(count<=3) positions.push([50,y]);
      else positions.push([0,y],[100,y]);
    }
    if([3,5,9].includes(count)) positions.push([50,50]);
    if(count===7 || count===8) positions.push([50,25]);
    if(count===8) positions.push([50,75]);
    if(count===10) positions.push([50,17],[50,83]);
    return '<div class="pips">'+positions.map(([x,y])=>
      `<span class="${y>50?"lower":""}" style="left:${x}%;top:${y}%">${suit}</span>`
    ).join("")+'</div>';
  }
  function face(id){
    const rank=ranks[Math.floor((id%52)/4)], suit=suits[id%4];
    const corner=rank+"<span>"+suit+"</span>";
    const center=Number(rank) ? pips(Number(rank),suit) :
      rank==="A" ? '<div class="center">'+suit+'</div>' : '<div class="center court">'+rank+'</div>';
    return `<div class="card ${id%2?"red":""}" role="img" aria-label="${suit+rank}"><div class="corner">${corner}</div>${center}<div class="corner bottom">${corner}</div></div>`;
  }
  const back='<div class="card back" role="img" aria-label="暗牌"></div>';
  function button(action,text,primary=false,disabled=false){
    return `<button data-action="${action}" class="${primary?"primary":""}" ${disabled?"disabled":""}>${text}</button>`;
  }
  function speak(event){fx.say($("speech"),state.dealerName,event);}
  function total(cards){
    const score=R.score(cards);
    return (score.soft && score.points<21?"软 ":"")+score.points+" 点";
  }
  function resultTitle(result){
    return result.net>0?"本局胜利":result.net<0?"本局落败":"本局收支持平";
  }
  function resultLine(result){
    return result.blackCard?"黑卡场":signed(result.cashDelta);
  }
  function drawDealer(h,flip){
    const hidden=h && ["insurance","play"].includes(h.phase);
    const cards=h?.dealer || [];
    const visible=hidden?cards.slice(0,1):cards;
    $("dealerTotal").hidden=!h;
    $("dealerTotal").textContent=hidden?"明牌 "+(R.value(visible[0])===1?"A":R.value(visible[0])+" 点"):total(visible);
    $("dealer").style.setProperty("--n",cards.length || 2);
    $("dealer").innerHTML=h ? visible.map((id,i)=>i===1 && flip && !fx.reduced() ?
      '<div class="flip">'+back+face(id)+'</div>':face(id)).join("")+(hidden?back:"") : back+back;
  }
  function drawHands(h){
    const split=h?.hands.length===2;
    const hands=h?.hands || [{cards:[]}];
    $("people").innerHTML=hands.map((p,i)=>{
      const current=split && h.phase==="play" && i===h.active;
      const title=split?"第 "+(i+1)+" 手":"我的手牌";
      const cards=h?p.cards.map(face).join(""):'<div class="empty">♦</div>'.repeat(2);
      const status=h?'<span class="total">'+total(p.cards)+'</span>':"";
      return `<div class="hand ${split?"split":""} ${current?"current":""}">
        <div class="seat"><span class="name">${title}</span>${status}${split?money(p.bet):""}</div>
        <div class="cards" style="--n:${p.cards.length||2}">${cards}</div></div>`;
    }).join("");
  }
  function render(flip=false){
    const h=state.handState, wallet=balance();
    const phase=h?.phase || "lobby";
    const canDeal=R.enough(wallet,state.stake);
    $("wallet").textContent=money(wallet);
    $("bet").textContent=money(h?R.exposure(h):state.stake);
    $("shoe").textContent="第 "+(state.round+(h?0:1))+" 局 · 牌靴 "+state.shoe.length+" / 312";
    $("bar").style.width=(state.shoe.length/312*100)+"%";
    $("streak").textContent=state.streak>=2?"🔥 "+state.streak+" 连胜"+(state.streak>=3?" · 龙脉高热":""):"";
    root.querySelector("main").classList.toggle("hot",state.streak>=2);
    $("choose").hidden=$("quick").hidden=$("chips").hidden=!!h;
    $("quit").hidden=!["play","insurance"].includes(phase);
    $("felt").classList.toggle("fast",phase==="dealer");
    if($("name").textContent!==state.dealerName){
      $("name").textContent=state.dealerName;
      $("portrait").classList.remove("img-fail");
      $("portrait").innerHTML=fx.avatar(options,state.dealerName);
    }
    drawDealer(h,flip);
    drawHands(h);
    let message,detail,actions;
    if(!h){
      $("quick").innerHTML=fx.quickDealers(options,state.dealerName).map(n=>`<button class="dealer-chip" data-dealer="${escape(n)}" aria-pressed="${n===state.dealerName}">${fx.avatar(options,n)}${escape(n)}</button>`).join("");
      $("chips").innerHTML=stakes.map(n=>`<button class="chip" data-stake="${n}" aria-label="${money(n)}" aria-pressed="${n===state.stake}" ${R.enough(wallet,n)?"":"disabled"}>${n}</button>`).join("");
      const capInfo=options.capInfo ? options.capInfo() : null;
      const capTxt=capInfo ? (capInfo.reached ? " · 今日沙龙兑付已满" : " · 今日剩余兑付 "+money(capInfo.left)) : "";
      message=canDeal?"选择筹码":"余额不足";
      detail="天生 21 点赔 3 比 2 · 五小龙赔 2 倍 · 庄家软 17 停牌"+capTxt;
      actions=button("deal","发牌 · "+money(state.stake),true,!canDeal);
    }else if(phase==="insurance"){
      message="庄家明牌 A，买保险吗？";
      detail="庄家若是天生 21 点，保险净赔两倍，否则扣除保险金。";
      actions=button("decline","不买")+button("insure","买保险 "+money(state.stake/2),true,!R.actions(state,wallet).includes("insure"));
    }else if(phase==="play"){
      const legal=R.actions(state,wallet);
      message=h.hands.length===2?"请操作第 "+(h.active+1)+" 手":"轮到你决定";
      detail=h.insurance?"庄家没有天生 21 点，本局将扣除保险金 "+money(h.insurance):
        legal.includes("split")?"可分成两手，各押同额筹码":legal.includes("double")?"加倍追加同额筹码，只补一张":"要牌继续，或停牌交给庄家";
      actions=button("stand","停牌")+button("double","加倍",false,!legal.includes("double"))+
        button("split","分牌",false,!legal.includes("split"))+button("hit","要牌",true);
      if(legal.includes("surrender")) actions+='<button class="minor" data-action="surrender">投降 · 退回一半筹码</button>';
    }else if(phase==="dealer"){
      message="庄家亮牌";
      detail="不足 17 点继续补牌 · 点击牌桌快进";
      actions=button("skip","快进到结算",true);
    }else{
      const r=state.records[0];
      message=resultTitle(r)+" · "+resultLine(r);
      detail=r.hands.map(p=>p.title).join(" / ")+(r.reshuffled?" · 已换新靴":"");
      actions=button("lobby","换桌 / 筹码")+button("result","结算")+button("deal","再来一把",true,!canDeal);
    }
    $("message").textContent=message;
    $("detail").textContent=detail;
    $("actions").innerHTML=actions;
  }
  function schedule(revealing=false){
    clock.cancel();
    const h=state.handState;
    if(h?.phase==="dealer"){
      const delay=revealing ? 350+(R.needsCard(h)?420:0) : 420;
      clock.set(()=>act("step"),delay);
    }
  }
  function restore(saved){
    if(modal.open) modal.close();
    state=saved || R.initial();
    if(!state.handState && !stakes.includes(state.stake)) state.stake=stakes[0];
    if(!state.handState) state.dealerName=fx.resolveDealer(options,saved?.dealerName || "");
    render();
    schedule(true);
    if(!state.handState) speak("welcome");
  }
  function selectDealer(name){
    if(state.dealerName===name) return;
    if(!fx.isNpc(name) && !fx.rosterOf(options).some(c=>c.name===name && c.available)) return;
    state.dealerName=name;
    if(journal.write(state)){render();speak("welcome");}
  }
  function outcomeEvent(r){
    if(r.streak>=3 && r.net>0) return "streak";
    if(r.hands.some(p=>p.title==="五小龙")) return "dragon";
    if(r.hands.some(p=>p.title.includes("天生"))) return "natural";
    if(r.dealerPoints>21) return "dealerBust";
    if(r.hands.some(p=>p.points>21)) return "bust";
    return r.net>0?"lose":r.net<0?"win":null;
  }
  function act(action){
    const previous=state.handState?.phase;
    const active=state.handState?.active || 0;
    const capLeft=options.capInfo ? options.capInfo().left : undefined;
    if(!R.act(state,action,balance(),capLeft)) return;
    const h=state.handState, ended=h.phase==="end";
    const result=ended?state.records[0]:null;
    if(!journal.write(state,result?.cashDelta || 0)) return;
    const flip=h.phase==="dealer" && previous!=="dealer";
    render(flip);
    schedule(flip);
    if(ended){
      fx.sound(result.net>0?"win":result.net<0?"lose":"chip");
      const event=outcomeEvent(result);
      if(event) speak(event);
      show("result");
      fx.flash(root,({streak:"龙脉高热",dragon:"五小龙",natural:"天生 21 点"})[event]);
      return;
    }
    fx.sound(action==="deal"?"deal":action==="insure"?"chip":"play");
    if(action==="deal"){
      const up=R.value(h.dealer[0]);
      speak(up===1?"ace":up===10?"ten":"welcome");
    }
    if(action==="split") speak("split");
    if(action==="double") speak("playerDouble");
    const total=R.score(h.hands[active]?.cards || []);
    if(total.points>21) speak("bust");
    if(total.dragon) speak("dragon");
  }
  function show(kind){
    clock.pause();
    const r=state.records[0];
    let title,body,actions=button("close","回到牌桌",true);
    if(kind==="rules"){
      title="21 点规则";
      body=`<div id="rulesText"><p>每靴 6 副牌，局末剩余不足 65 张就换靴。A 算 1 或 11，花牌算 10。庄家不足 17 点补牌，软 17 停牌。超过 21 点爆牌。</p>
        <p>起手天生 21 点净赢 1.5 倍，双方天生和局。普通胜局净赢一倍。五张未爆为五小龙，净赢两倍。庄家天生优先结算。</p>
        <p>首两张可加倍，只补一张。点值相同可分牌一次，两手各押同额，分出的手可加倍。分 A 每手只补一张。分牌后 21 点算普通牌。</p>
        <p>庄家明牌 A 时可花半注买保险。庄家天生时保险净赢两倍，否则损失保险金。未分牌、未买保险的首两张可投降，损失半注。认输则放弃全部已押筹码。</p>
        <p>本局筹码在结算时统一记账，亏损以钱包余额为限，当日净盈利受翡翠沙龙 VIP 兑付上限约束（达限后仍可继续切磋与触发彩头剧情）。黑卡只记胜负。净赢增加连胜，净输清零，和局保留。从第 3 连胜起，净赢另加 10% 彩金（向上取整到 ¥10，单把上限 ¥500）。</p>
        <p>同行或同区空闲的已结识角色可直接担任荷官，跨区需好感≥20且空闲（好感≥50或学伴可抽空赴约），随时也可由翡翠沙龙驻场荷官发牌。有熟悉的角色担任荷官时，每局结算无论胜负、认输或平局均可写入剧情。</p></div>`;
    }else if(kind==="history"){
      title="最近 30 局";
      body=state.records.length?state.records.map(item=>
        `<p>第 ${Number(item.round)} 局 · ${escape(item.dealerName)} · ${resultLine(item)}<br>${item.hands.map(p=>escape(p.title)).join(" / ")}${item.bonus?" · 含连胜彩金 "+money(item.bonus):""}</p>`).join(""):"<p>打完第一局就能查看战绩。</p>";
    }else if(kind==="quit" || kind==="surrender"){
      const half=kind==="surrender";
      title=half?"确认投降？":"确认认输？";
      const loss=half?Math.ceil(state.stake/2):R.exposure(state.handState);
      body="<p>"+(balance()==="∞"?"黑卡场记录负局。":"本局将扣除 "+money(Math.min(balance(),loss))+"。")+"收起手机可稍后续局。</p>";
      actions=button("close","继续本局")+button(half?"fold":"forfeit",half?"投降":"认输",true);
    }else{
      title=resultTitle(r)+" · "+resultLine(r);
      const event=outcomeEvent(r);
      body="<p>"+escape(r.dealerName)+" · 庄家 "+Number(r.dealerPoints)+" 点</p>";
      if(event) body+="<p>“"+escape(fx.line(r.dealerName,event))+"”</p>";
      body+=r.hands.map((p,i)=>`<p>第 ${i+1} 手 · ${Number(p.points)} 点 · ${p.doubled?"加倍 · ":""}${escape(p.title)}　${signed(p.profit)}</p>`).join("");
      if(r.insuranceNet) body+="<p>保险净额 "+signed(r.insuranceNet)+"</p>";
      if(r.bonus) body+="<p>🔥 含连胜彩金 "+signed(r.bonus)+"</p>";
      if(!r.blackCard && r.cashDelta!==r.net+r.bonus) body+="<p>"+(r.salonCapped?"已按今日翡翠沙龙兑付上限封顶":"已按钱包余额封顶")+"</p>";
      body+="<p>当前钱包 "+money(balance())+"</p>";
      if(r.reshuffled) body+="<p>余牌不足 65 张，已洗入新靴。</p>";
      const outcome=r.net>0?"win":r.net<0?"lose":"push";
      if(!fx.isNpc(r.dealerName)) body+=(outcome!=="push"?fx.wagerBar(pickedWager):"")+`<button class="story" data-action="story">${fx.storyLabel(outcome)}</button>`;
      else body+='<p class="story-hint">邀请熟悉的角色担任荷官即可在结算时触发牌桌彩头剧情</p>';
      actions=button("close","回看牌桌")+button("lobby","换筹码")+button("deal","再来一把",true,!R.enough(balance(),state.stake));
    }
    modal.innerHTML='<h2 id="heading">'+title+'</h2>'+body+'<div class="buttons">'+actions+'</div>';
    modal.showModal();
    modal.scrollTop=0;
  }
  modal.addEventListener("close",()=>{if(!paused && !modal.open) clock.resume();});
  let pickedWager="";
  root.addEventListener("click",event=>{
    const wb=event.target.closest("[data-wager]");
    if(wb && wb.dataset && "wager" in wb.dataset){
      pickedWager=wb.dataset.wager||"";
      modal.querySelectorAll("[data-wager]").forEach(x=>x.setAttribute("aria-pressed",String((x.dataset.wager||"")===pickedWager)));
      return;
    }
    const target=event.target.closest("button");
    if(!target){
      if(state.handState?.phase==="dealer" && event.target.closest("#felt")) act("skip");
      return;
    }
    if(target.disabled || !target.dataset.action && !target.dataset.stake && !target.dataset.dealer) return;
    const action=target.dataset.action;
    if(modal.open) modal.close();
    if(action==="back"){options.back();return;}
    if(["rules","history","quit","surrender","result"].includes(action)){show(action);return;}
    if(action==="story"){
      const r=state.records[0];
      if(r && !fx.isNpc(r.dealerName)){
        const outcome=r.net>0?"win":r.net<0?"lose":"push";
        const summary="庄家 "+Number(r.dealerPoints)+" 点，我打出 "+r.hands.map(p=>Number(p.points)+"点（"+p.title+"）").join(" / ");
        fx.story(options,{
          game:"21 点", names:[r.dealerName], outcome, summary,
          highlights:r.highlights || [],
          cash:r.blackCard?r.net:r.cashDelta,
          blackCard:!!r.blackCard,
          folded:r.fold || "",
          wager:pickedWager
        });
      }
      return;
    }
    if(action==="lobby" && state.handState?.phase==="end"){
      pickedWager="";
      state.handState=null;
      state.dealerName=fx.resolveDealer(options,state.dealerName);
      if(journal.write(state)){render();speak("welcome");}
      return;
    }
    if(!state.handState){
      if(action==="choose"){fx.pick(root,options,[state.dealerName],names=>selectDealer(names[0]));return;}
      if(target.dataset.dealer){selectDealer(target.dataset.dealer);return;}
      if(target.dataset.stake){
        state.stake=Number(target.dataset.stake);
        journal.write(state);render();fx.sound("chip");return;
      }
    }
    if(action!=="close") act(action==="fold"?"surrender":action);
  });
  journal.read();
  return {
    pause(){
      paused=true;
      clock.pause();
      root.querySelector(".flip")?.getAnimations?.().forEach(animation=>animation.pause());
    },
    resume(){
      paused=false;
      if(!journal.refresh() && state.handState?.phase!=="dealer"){
        if(!state.handState) state.dealerName=fx.resolveDealer(options,state.dealerName);
        render();
      }
      root.querySelector(".flip")?.getAnimations?.().forEach(animation=>{
        if(animation.playState==="paused") animation.play();
      });
      if(!modal.open) clock.resume();
    }
  };
}

