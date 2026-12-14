// 规则层只接收牌局和公开行动。记牌器只使用自己的牌和已打出的牌。
const DdzRules = (() => {
  "use strict";
  const faces = ["3","4","5","6","7","8","9","10","J","Q","K","A","2","小王","大王"];
  const suits = ["♠","♥","♣","♦"];
  const rank = id => id < 52 ? Math.floor(id / 4) : id - 39;
  const descending = (a,b) => b-a;
  const label = id => id >= 52 ? faces[rank(id)] : suits[id%4] + faces[rank(id)];
  function shuffle(){
    const deck = Array.from({length:54}, (_,i)=>i);
    for(let i=53; i>0; i--){
      const j = Math.floor(Math.random()*(i+1));
      [deck[i],deck[j]] = [deck[j],deck[i]];
    }
    return deck;
  }

  // 每种点数组合只生成一次。花色由实际选中的牌决定。
  function* attachments(available, need, pairs, start=0, picked=[]){
    if(!need){ yield picked; return; }
    for(let i=start; i<available.length; i++){
      const [r,n] = available[i];
      const limit = pairs ? (n>=2 ? 1 : 0) : Math.min(n,need);
      for(let take=1; take<=limit; take++){
        const extra = Array(pairs ? 2 : take).fill(r);
        yield* attachments(available,need-take,pairs,i+1,picked.concat(extra));
      }
    }
  }
  function beats(move, previous){
    if(!previous) return true;
    if(move.type===previous.type) return move.ranks.length===previous.ranks.length && move.high>previous.high;
    return move.type==="王炸" || (move.type==="炸弹" && previous.type!=="王炸");
  }
  function moves(hand, previous=null){
    const groups = Array.from({length:15},()=>[]);
    for(const id of hand) groups[rank(id)].push(id);
    const counts = groups.map((g,r)=>[r,g.length]).filter(([,n])=>n);
    const result = [];
    function add(type,high,ranks){
      const move = {type,high,ranks};
      if(!beats(move,previous)) return;
      const used = Array(15).fill(0);
      move.cards = ranks.map(r=>groups[r][used[r]++]);
      result.push(move);
    }
    function withWings(body,high,number,singleType,pairType){
      const rest = counts.filter(([r])=>!body.includes(r));
      for(const pairs of [false,true]){
        const type = pairs ? pairType : singleType;
        if(previous && previous.type!==type) continue;
        for(const wings of attachments(rest,number,pairs)) add(type,high,body.concat(wings));
      }
    }
    for(const [r,n] of counts){
      add("单张",r,[r]);
      if(n>=2) add("对子",r,[r,r]);
      if(n>=3){
        add("三张",r,[r,r,r]);
        withWings([r,r,r],r,1,"三带一","三带二");
      }
      if(n===4){
        add("炸弹",r,[r,r,r,r]);
        withWings([r,r,r,r],r,2,"四带二","四带两对");
      }
    }
    if(groups[13].length && groups[14].length) add("王炸",14,[14,13]);
    for(let copies=1; copies<=3; copies++){
      const min = [0,5,3,2][copies];
      for(let start=0; start<=12-min; start++){
        const body = [];
        for(let r=start; r<12 && groups[r].length>=copies; r++){
          body.push(...Array(copies).fill(r));
          const length = r-start+1;
          if(length<min) continue;
          add(["","顺子","连对","飞机"][copies],r,body.slice().reverse());
          if(copies===3) withWings(body.slice().reverse(),r,length,"飞机带单","飞机带对");
        }
      }
    }
    return result;
  }
  function key(ranks){return ranks.slice().sort(descending).join(",");}
  const bomb = m => m.type==="炸弹" || m.type==="王炸";
  const defaultNames = ["你","早坂爱","四宫辉夜"];
  function counts(cards){
    const result=Array(15).fill(0);
    for(const id of cards) result[rank(id)]++;
    return result;
  }
  function unknown(own,played){
    return counts(own.concat(played)).map((n,r)=>(r<13?4:1)-n);
  }
  function migrate(g){
    g.mult ??= [1,1,1];
    g.double ??= [true,true,true];
    g.zones ??= [null,null,null];
    if(!g.played){
      // 旧版逐手日志保留了牌面，按花色还原，不能用对手手牌反推。
      const ids=new Map(Array.from({length:54},(_,id)=>[label(id),id]));
      g.played=g.history.filter(t=>t.includes("出了")).flatMap(t=>
        t.split(/\s+/).filter(token=>ids.has(token)).map(token=>ids.get(token)));
      if(g.previous){
        g.zones[g.leader]=g.previous;
        if(g.passes) g.zones[(g.leader+1)%3]="pass";
      }
    }
    return g;
  }

  // 先枚举一次全手能组成的牌型。每次试打后在剩余点数中贪心保留整组，
  // 避免为每个候选反复生成飞机带牌的全部组合。
  function orderedMoves(hand,previous,bombBias=0){
    const all=moves(hand);
    const groups=all.map(move=>{
      const needed=Array.from(new Set(move.ranks),r=>[r,move.ranks.filter(x=>x===r).length]);
      const priority=bomb(move)?100:move.ranks.length+(move.type.startsWith("四带")?-5:0);
      return {move,needed,priority};
    }).sort((a,b)=>b.priority-a.priority);
    const original=counts(hand);
    function turnsLeft(remaining){
      let turns=0;
      for(const {needed,move} of groups){
        if(move.ranks.length===1) continue;
        while(needed.every(([r,n])=>remaining[r]>=n)){
          for(const [r,n] of needed) remaining[r]-=n;
          turns++;
        }
      }
      return turns+remaining.reduce((sum,n)=>sum+n,0);
    }
    function cost({move,needed}){
      if(move.cards.length===hand.length) return -10000;
      const rest=original.slice();
      let penalty=move.high+ (bomb(move)?60-35*bombBias:0);
      for(const [r,n] of needed){
        rest[r]-=n;
        if(rest[r]) penalty+=[0,0,6,12,90][original[r]];
        if(r>=12) penalty+=6;
        if(r>=13 && original[13] && original[14] && !bomb(move)) penalty+=70;
      }
      return turnsLeft(rest)*30+penalty;
    }
    return groups.filter(x=>beats(x.move,previous)).map(x=>({move:x.move,cost:cost(x)}))
      .sort((a,b)=>a.cost-b.cost || a.move.high-b.move.high).map(x=>x.move);
  }
  function deal(deck,first){
    return {
      hands:[0,1,2].map(i=>deck.slice(i*17,i*17+17).sort(descending)),
      kitty:deck.slice(51),turn:first,phase:"bid",landlord:-1,bid:0,bids:0,
      mult:[1,1,1],double:[false,false,false],played:[],zones:[null,null,null],
      factor:1,previous:null,leader:-1,passes:0,plays:[0,0,0],calls:[null,null,null],
      last:"",history:[],winner:-1,spring:"",delta:0
    };
  }
  function note(g,text){g.last=text;g.history.push(text);}
  function bid(g,value,names){
    if(g.phase!=="bid" || !Number.isInteger(value) || value<0 || value>3 || (value && value<=g.bid)) return false;
    note(g,names[g.turn]+(value ? "叫了 "+value+" 分" : "不叫"));
    g.calls[g.turn]=value;
    if(value){g.bid=value;g.landlord=g.turn;}
    g.bids++;
    g.turn=(g.turn+1)%3;
    if(value===3 || g.bids===3){
      if(!g.bid){g.phase="redeal";note(g,"三家都不叫，重新发牌");return true;}
      g.hands[g.landlord].push(...g.kitty);
      g.hands[g.landlord].sort(descending);
      g.phase="double";
      g.turn=0;
      note(g,names[g.landlord]+"是地主，请选择个人倍数");
    }
    return true;
  }
  function double(g,value,names){
    if(g.phase!=="double" || ![1,2,4].includes(value)) return false;
    const seat=g.turn;
    g.mult[seat]=value;
    g.double[seat]=true;
    note(g,names[seat]+({1:"不加倍",2:"加倍",4:"超级加倍"})[value]);
    g.turn++;
    if(g.turn===3){
      g.phase="play";
      g.turn=g.landlord;
    }
    return true;
  }
  // 玩家与每名对手分别结算。农民的队友加倍不会影响玩家输赢。
  function multipliers(g){
    if(g.phase==="bid" || g.landlord<0) return [1];
    const opponents=g.landlord===0?[1,2]:[g.landlord];
    return opponents.map(i=>g.factor*g.mult[0]*g.mult[i]);
  }
  const MAX_UNITS = 80;
  function units(g){
    return Math.min(MAX_UNITS,(g.bid||1)*multipliers(g).reduce((sum,n)=>sum+n,0));
  }
  function highlights(g,stake){
    if(!g.delta) return [];
    const absAmt=Math.abs(g.blackCard ? g.delta*stake : g.cash);
    const best=Math.max(...multipliers(g));
    const result=[];
    if(g.delta>0){
      if(g.spring) result.push("打出了"+g.spring);
      if(best>=4) result.push("单家倍率冲到 "+best+" 倍");
      if(absAmt>=6*stake) result.push("大赢至少六倍底注");
    }else{
      if(g.spring) result.push("惨遭对手打出"+g.spring);
      if(best>=4) result.push("被拉到 "+best+" 倍高倍局");
      if(absAmt>=6*stake) result.push("一口气输掉至少六倍底注");
    }
    return result;
  }
  function finish(g,names){
    g.phase="end";
    g.winner=g.turn;
    const landlordWon=g.winner===g.landlord;
    if(landlordWon && g.plays.every((n,i)=>i===g.landlord || !n)) g.spring="春天";
    if(!landlordWon && g.plays[g.landlord]===1) g.spring="反春";
    if(g.spring) g.factor*=2;
    const won=landlordWon===(g.landlord===0);
    g.delta=(won?1:-1)*units(g);
    note(g,names[g.winner]+"出完了牌，"+(landlordWon?"地主":"农民")+"获胜"+(g.spring?" · "+g.spring:""));
  }
  // 传入已经按本轮桌面校验过的牌型，玩家可以选择同点数的任意花色。
  function play(g,move,names){
    if(g.phase!=="play") return false;
    const seat=g.turn;
    if(!move){
      if(!g.previous) return false;
      g.zones[seat]="pass";
      note(g,names[seat]+"不出");
      if(++g.passes===2){
        g.previous=null;g.passes=0;g.zones=[null,null,null];
        note(g,"两家都不出，"+names[g.leader]+"重新领出");
      }
    }else{
      const ids=new Set(move.cards);
      if(!beats(move,g.previous) || !ids.size || ids.size!==move.cards.length ||
         !move.cards.every(id=>g.hands[seat].includes(id))) return false;
      g.hands[seat]=g.hands[seat].filter(id=>!ids.has(id));
      g.played.push(...move.cards);
      g.zones[seat]=move;
      g.plays[seat]++;
      g.previous=move;g.leader=seat;g.passes=0;
      if(bomb(move)) g.factor*=2;
      note(g,names[seat]+"出了"+move.type+" "+move.cards.map(label).join(" ")+(bomb(move)?" · 翻倍":""));
      if(!g.hands[seat].length){finish(g,names);return true;}
    }
    g.turn=(seat+1)%3;
    if(g.previous) g.zones[g.turn]=null;
    return true;
  }
  function strength(hand){
    const n=counts(hand);
    return n[14]*3+n[13]*2+n[12]*1.2+n[11]*.5+n.filter(x=>x===4).length*3+(n[13]&&n[14]?2:0);
  }
  function computerBid(g,style){
    const score=strength(g.hands[g.turn])+style.aggression;
    const value=score>=7?3:score>=5?2:score>=3?1:0;
    return value>g.bid?value:0;
  }
  function computerDouble(g,style){
    const score=strength(g.hands[g.turn])+style.aggression-(g.turn===g.landlord?1:0);
    return score>=9?4:score>=5.5?2:1;
  }
  function computerMove(g,style){
    const seat=g.turn, hand=g.hands[seat];
    const partner=seat===g.landlord?-1:3-seat-g.landlord;
    const partnerLeads=g.previous && g.leader===partner;
    if(partnerLeads && (g.previous.high>=7 || g.hands[partner].length<=3)) return null;
    const choices=orderedMoves(hand,g.previous,style.bombBias);
    const best=choices[0];
    if(!best) return null;
    if(best.cards.length===hand.length) return best;
    if(!g.previous && partner>=0 && g.hands[partner].length<=2){
      const type=g.hands[partner].length===1?"单张":"对子";
      const feed=choices.filter(m=>m.type===type).sort((a,b)=>a.high-b.high)[0];
      if(feed) return feed;
    }
    if(partnerLeads && (bomb(best) || best.high>=12)) return null;
    const danger=g.hands.some((h,i)=>i!==seat && i!==partner && h.length<=2);
    if(g.previous && bomb(best) && !danger && hand.length>6+style.bombBias*5) return null;
    if(g.previous?.type==="单张" && !partnerLeads){
      const singles=choices.filter(m=>m.type==="单张").sort((a,b)=>a.high-b.high);
      if(danger && singles.length) return singles[singles.length-1];
      if((seat+1)%3===g.landlord && g.leader===g.landlord){
        const n=counts(hand);
        const block=singles.find(m=>m.high>=8 && m.high<=12 && n[m.high]<4);
        if(block) return block;
      }
    }
    return best;
  }
  return {faces,suits,rank,label,key,bomb,shuffle,defaultNames,deal,migrate,unknown,bid,double,
    units,multipliers,highlights,play,note,orderedMoves,computerBid,computerDouble,computerMove};
})();

function mountDdz(host,options){
  "use strict";
  const {portrait,escape,stakes,back}=options;
  const R=DdzRules, fx=window.__ZM_SALON;
  const {rank,faces,suits,key,label}=R;
  const {money,signed}=fx;
  const balance=()=>window.zmState().钱包;
  const clock=fx.clock();
  let names=R.defaultNames.slice(), game=null, round=1, stake=stakes[0];
  let paused=false, autoPass=false, counterOpen=false, choices=[], hintIndex=0, drag=null, tap=null;
  let selected=new Set();
  const root=host.attachShadow({mode:"open"});
  root.innerHTML=`<style>
  :host{display:flex;flex:1 0 auto;min-width:0;justify-content:center;background:#081d1a;font:15px/1.45 "Microsoft YaHei","PingFang SC",system-ui,sans-serif;color:#fff4d9;color-scheme:dark;--ivory:#fff4d9;--gold:#f5cd7e;--muted:#b5c8bf;--serif:"Songti SC","STSong","SimSun",serif}
  *{box-sizing:border-box}
  button{font:inherit;color:inherit;cursor:pointer;border:none;background:none;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
  button:disabled{cursor:default;opacity:.45}
  button:focus-visible{outline:3px solid #8cedff;outline-offset:2px}
  button:active:enabled{filter:brightness(1.16)}
  h1,h2,p{margin:0}
  #room{position:relative;isolation:isolate;width:min(100%,460px);min-height:510px;display:flex;flex-direction:column;overflow:hidden;background:#092b25;box-shadow:0 22px 90px #0009;container-type:inline-size}
  header,.identity,.row,.actions,.stats,.tools,.title,.score{display:flex;align-items:center}
  header{justify-content:space-between;padding:8px 4%;background:linear-gradient(110deg,#09231f,#102e29);border-bottom:1px solid #b49b5a85}
  .title{gap:10px}.back-btn{color:var(--gold);font:34px Georgia;line-height:1;padding:0 8px 4px}
  h1{font:700 23px/1.17 var(--serif);letter-spacing:.13em}
  .brand{font-size:10px;color:#e0c792;letter-spacing:.18em;margin-top:3px}
  .tools{gap:5px}.tool{border:1px solid #f4d79d35;background:#fff1;min-height:36px;padding:0 10px;border-radius:10px;font-size:13px}
  .table{flex:1;display:flex;flex-direction:column;position:relative;isolation:isolate;background:radial-gradient(ellipse at 50% 46%,#22795e,#0d5142 60%,#082b27 99%)}
  .table:before{content:"";position:absolute;inset:0;pointer-events:none;z-index:-1;background:repeating-linear-gradient(55deg,#fff1 0 1px,transparent 1px 3px),repeating-linear-gradient(-55deg,#0002 0 1px,transparent 1px 4px);opacity:.21}
  .stats{justify-content:center;gap:17px;padding:9px 0;font-size:13px;color:#dce6d8;font-variant-numeric:tabular-nums}
  .stats b{color:var(--gold);margin-left:4px}
  .stats i{width:3px;height:3px;background:#d6bc7e;transform:rotate(45deg)}
  .seats{position:relative;display:grid;grid-template-columns:29% 42% 29%;min-height:clamp(152px,45cqw,198px);text-align:center}
  .person{position:relative;isolation:isolate;display:flex;align-items:center;justify-content:flex-end;flex-direction:column;padding-bottom:4px}
  .person:before{content:"";position:absolute;inset:5% 0 15%;border-radius:60px 60px 4px 4px;background:radial-gradient(ellipse at 50% 40%,#d1af614f,transparent 70%);z-index:-1}
  .person img{position:absolute;top:0;height:78%;width:100%;object-fit:cover;object-position:50% 0;mask-image:linear-gradient(black 60%,transparent 100%);z-index:-1;pointer-events:none}
  .person strong{font-size:16px;letter-spacing:.04em;text-shadow:0 2px 5px #000,0 1px 3px #000}
  .seat-info{display:flex;align-items:center;justify-content:center;gap:5px;font-size:12px;margin-top:4px;white-space:nowrap}
  .tag,.count{border-radius:6px;padding:2px 7px;background:#042a24d9;color:#fff3d6}
  .land{background:#f8ce7a;color:#392209;font-weight:bold}
  .farm{background:#bce3d4;color:#0c4338}
  .active strong{color:#ffe19b}
  .active strong:before{content:"◆";font-size:11px;vertical-align:2px;margin-right:4px}
  .bottom{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding-bottom:12px}
  .bottom-label{color:#f0d9a0;font-size:12px;letter-spacing:.2em}
  .bottom-label:before,.bottom-label:after{content:"";display:inline-block;width:14px;height:1px;background:#e3c882aa;vertical-align:middle;margin:0 6px}
  .kitty{display:flex;justify-content:center;gap:3px}
  .back{position:relative;width:12cqw;height:17cqw;max-width:53px;max-height:75px;border-radius:5px;border:2px solid #f7dfab;outline:1px solid #734527;box-shadow:0 4px 7px #001b16aa;background:repeating-linear-gradient(45deg,transparent 0 6px,#efce8055 6px 7px),repeating-linear-gradient(-45deg,#812439 0 6px,#ba7253 6px 7px)}
  .back:before{content:"";position:absolute;inset:3px;border:1px solid #e0b760}
  .back:after{content:"♠";position:absolute;inset:28% 14%;display:grid;place-content:center;background:#711b2c;border:1px solid #ebcb79;border-radius:50%;color:#ffdd8d;font:6cqw Georgia}
  .back:first-child{transform:translate(7px,5px) rotate(-12deg)}
  .back:last-child{transform:translate(-7px,5px) rotate(12deg)}
  .back:nth-child(2){z-index:1;transform:translateY(-3px)}
  .playfield{position:relative;min-height:132px;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;padding:16px 12px 10px;text-align:center}
  .playfield:before{content:"";position:absolute;inset:3px -15% -65px;z-index:-1;border-radius:50% 50% 0 0 / 23% 23% 0 0;border:1px solid #e4c47b88;outline:1px solid #d8c28244;outline-offset:4px;box-shadow:inset 0 8px 22px #011e1738}
  .ornament{display:flex;align-items:center;gap:10px;color:#edce85;font:23px Georgia;line-height:1.1}
  .ornament:before,.ornament:after{content:"";height:1px;width:55px;background:linear-gradient(90deg,transparent,#d3b568)}
  .ornament:after{transform:scaleX(-1)}
  #message{font:700 21px/1.4 var(--serif);letter-spacing:.06em;color:#ffedc3;text-shadow:0 1px 5px #062b23}
  #detail{font-size:13px;color:#e1ede7;min-height:19px}
  .play-label{font-size:13px;color:#f9e3ae;margin-bottom:7px}
  .actions{padding:5px 4.5% 18px;gap:8px;justify-content:center;position:relative}
  .act{flex:1;min-height:45px;white-space:nowrap;border-radius:12px;font-weight:700;font-size:16px;border:1px solid #d4c18891;background:linear-gradient(#165546,#0b3c33);box-shadow:0 3px 0 #051f19;color:#fff2cf}
  .act.primary{background:linear-gradient(#ffdf96,#eab358);color:#372510;border-color:#ffe3a5;box-shadow:0 3px 0 #936126,0 5px 11px #06291f88}
  .act.quiet{background:#092e28;border-color:#75a095;color:#dcf0e9}
  .tray{position:relative;background:linear-gradient(170deg,#143832,#081e1c);border-top:1px solid #c3a568;padding:13px 4.5% 8px;box-shadow:0 -6px 20px #001e1733}
  .row{justify-content:space-between;gap:8px}.identity{gap:8px;font-size:14px}.identity strong{font-size:17px}.identity .tag{font-size:12px}
  .score{gap:6px;font-size:13px;color:#dfd8ba}.score b{color:var(--gold);font:700 20px Georgia}
  .coin{display:inline-grid;place-items:center;border-radius:50%;width:17px;height:17px;border:1px solid #f9d881;background:#db9b37;color:#724915;font:12px Georgia;box-shadow:inset 0 0 0 2px #f8cd6f}
  #hand{margin-top:17px;display:grid;align-content:center;gap:13px;min-height:calc(2 * var(--height) + 13px);touch-action:none;user-select:none;-webkit-user-select:none}
  .tray{--height:clamp(69px,21cqw,94px)}
  .cards{display:grid;grid-template-columns:repeat(calc(var(--n) - 1),minmax(0,1fr)) var(--width);width:min(100%,calc(var(--n) * var(--width)));margin-inline:auto}
  .cards:has(>:only-child){grid-template-columns:var(--width)}
  .card{position:relative;display:block;flex:none;width:var(--width);height:var(--height);background:linear-gradient(145deg,#fffef6,#f7efdd);color:#17212a;border-radius:7px;border:1px solid #d2c7ab;box-shadow:-1px 1px 3px #09141150,0 3px 0 #a8a390;padding:0;font-family:Georgia,"Times New Roman",serif;text-align:left;overflow:hidden;line-height:1}
  .card.red{color:#c53041}
  .corner{display:flex;align-items:center;flex-direction:column;position:absolute;top:5%;left:2%;width:var(--corner);font-size:var(--rank);font-weight:bold;letter-spacing:-.04em}
  .suit{font-size:calc(var(--rank) * .87);font-weight:400;line-height:1.05;letter-spacing:0}
  .pip{position:absolute;right:7%;bottom:1%;font-size:calc(var(--height) * .48);line-height:1}
  .joker .corner{font:700 calc(var(--rank) * .64)/1.17 "Microsoft YaHei",sans-serif;white-space:pre}
  .joker .pip{font-size:calc(var(--height) * .35)}
  #hand .cards{--width:min(16cqw,70px);--corner:min(7.3cqw,32px);--rank:min(6.6cqw,28px)}
  #hand .card{transition:transform .12s;touch-action:none}
  #hand .cards:has(>:nth-child(6)) .card:not(:last-child) .pip{opacity:.09}
  .ten .corner{letter-spacing:-.08em;font-size:calc(var(--rank) * .88);padding-top:2px}
  #hand .card[aria-pressed=true]{transform:translateY(-10px);background:#ffe5a3;border-color:#ffbf43;box-shadow:inset 0 0 0 2px #e99d26,0 3px 0 #c88829}
  #hand .card[aria-pressed=true]:after{content:"✓";position:absolute;bottom:3px;left:7px;color:#704409;font:bold 15px system-ui}
  #hand .card:focus-visible{outline-offset:-4px}
  .kitty,.played{--height:min(15cqw,66px);--width:min(11cqw,48px);--rank:min(4.9cqw,22px);--corner:5.6cqw}
  .played{margin:0 auto 5px;max-width:100%;--height:50px;--width:36px;--rank:18px;--corner:20px}
  .played .card,.kitty .card{border-radius:4px}
  .played .pip{font-size:18px}
  .played .suit{font-size:15px}
  .played:has(>:nth-child(10)){--rank:16px;--corner:18px;--height:43px;--width:30px}
  .played:has(>:nth-child(10)) .pip{display:none}
  .foot{display:flex;align-items:center;justify-content:space-between;gap:4px;color:var(--muted);font-size:12px;margin-top:10px}
  .foot button{color:#efcf8a;padding:7px 0;min-height:34px;font-size:13px}
  dialog{background:#113b33;color:var(--ivory);border:1px solid #c6a364;border-radius:20px;width:min(90%,370px);max-height:85dvh;padding:23px;box-shadow:0 15px 60px #0009}
  dialog::backdrop{background:#01120fc7}
  dialog h2{font:700 23px var(--serif);color:var(--gold);margin-bottom:14px}
  dialog p{font-size:14px;line-height:1.7;margin:8px 0}
  dialog .actions{padding:16px 0 3px}
  dialog .total{font:700 36px Georgia;color:var(--gold)}
  dialog ol{padding-left:24px;max-height:48dvh;overflow:auto;font-size:14px}
  dialog li{margin:8px 0}
  @media(max-height:840px){
    .seats{min-height:clamp(114px,18dvh,154px)}
    .tray{--height:clamp(59px,9.3dvh,78px);padding-top:8px;padding-bottom:3px}
    .playfield{min-height:94px;gap:3px;padding:11px 9px 6px}
    .actions{padding-bottom:10px}
    .stats{padding:4px 0}
    .foot{margin-top:4px}
    #hand{margin-top:14px;gap:11px;min-height:calc(2 * var(--height) + 11px)}
    #message{font-size:18px}
  }
  @media(max-height:700px){
    .brand{display:none}
    .seats{min-height:110px}
    .person img{height:70%}
    .playfield{min-height:78px}
    .ornament{display:none}
    .act{min-height:38px}
    .foot{margin-top:0}
    .bottom{gap:5px}
  }
  .person.img-fail img{display:none}
  .person.img-fail:after{content:"♠";position:absolute;top:5%;font:52px Georgia;color:var(--gold)}
  #room.lobby .tray{display:none}
  .lobby .playfield{gap:10px;padding-bottom:12px}
  .lobby .actions{flex-wrap:wrap;padding-bottom:24px}
  .lobby #detail{max-width:310px;line-height:1.8;white-space:pre-line}
  @media(max-height:650px){.lobby .actions{padding-bottom:25px}}
  .lobby [data-do="deal"]{flex-basis:100%;margin-top:8px}
  .lobby .chosen{outline:2px solid var(--gold);background:#76521d}
  #balance{white-space:nowrap}
  [hidden]{display:none!important}
  @media(max-width:355px){.tool{padding:0 7px}.person strong{font-size:14px}.tag,.count{padding:2px 4px}.actions{gap:5px}.act{font-size:14px}.stats{gap:12px}}
  @media(prefers-reduced-motion:reduce){*{transition:none!important}}
  ${fx.css}
  header{padding:6px 3%}.title{gap:3px}.brand{letter-spacing:.08em}
  .tool{padding:0 7px}.tools{gap:4px}
  #presets{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:5px 5%}
  #presets .chosen{background:#725020;color:#ffedb1}
  .person{padding-top:30px;min-width:0}
  .person img{top:34px;height:calc(100% - 75px);width:min(83%,98px);left:50%;transform:translateX(-50%);object-fit:cover;object-position:center 22%;border-radius:13px;border:1px solid #dabb79aa;mask-image:linear-gradient(black 85%,transparent)}
  .lobby .person img{top:7px;height:calc(100% - 49px)}
  .person strong{font-size:clamp(12px,3.7cqw,16px);max-width:100%;overflow-wrap:anywhere}
  .person .speech{max-width:108%;top:-6px;font-size:11px;padding:4px 6px}
  #seat2 .speech{left:4px;transform:none}
  #seat1 .speech{left:auto;right:4px;transform:none}
  .lobby .person:has(.speech:not([hidden])) img{top:34px;height:calc(100% - 75px)}
  .seats{min-height:clamp(145px,42cqw,185px)}
  .seat-info{gap:3px}.tag,.count{padding:2px 4px}
  .stats{gap:7px;padding:5px 0;font-size:12px}
  .urgent{border-radius:12px;box-shadow:inset 0 0 0 1px #ffad69;animation:pulse 1s ease-in-out infinite alternate}
  .urgent .count{background:#ae2a24;color:#fff4c4;font-weight:bold}
  @keyframes pulse{to{box-shadow:inset 0 0 8px 2px #ff5147,0 0 6px #ffcd69}}
  #counter{display:grid;grid-template-columns:repeat(15,1fr);padding:4px;background:#061e1b;text-align:center;font:700 14px/1.35 Georgia}
  #counter b{display:block;color:#ffd887}.gone{opacity:.38;filter:grayscale(1)}
  .playfield{padding:12px 3% 6px;gap:4px;min-height:100px}
  .zones{display:grid;grid-template-columns:1fr 1fr;width:100%;gap:4px 12px;align-items:start}
  .zone{display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:2px;font-size:12px}
  #zone0{grid-column:1/-1}
  .zone strong{width:100%;color:#f9d68b;font-weight:500}
  .zone i{font:bold 17px Georgia;font-style:normal;background:#fffaeb;color:#162330;padding:2px 4px;border-radius:3px}
  .zone i.red{color:#bd233f}.pass{padding:3px 12px;border-radius:12px;background:#143329;color:#ffe195;border:1px solid #bd9d61}
  .zone.long i{font-size:14px;padding:1px 2px}
  #message{font-size:18px}.actions{padding:6px 3% 12px;gap:5px}.act{font-size:15px}
  .identity{gap:4px}.score b{font-size:16px}.score{gap:3px}
  .foot input{vertical-align:middle;accent-color:#ddae56}
  .foot label{padding:6px 0}
  .outcome{color:#ffdf96}
  @media(max-width:355px){.brand{display:none}.tool{padding:0 5px}.act{font-size:13px}.score{font-size:12px}.identity{font-size:12px}}
  @media(max-height:720px){.seats{min-height:127px}.playfield{min-height:80px}.actions{padding-bottom:8px}.tray{--height:57px}.stats{padding:2px 0}.bottom{padding:0}.bottom-label{font-size:10px}#message{font-size:16px}}
  @media(min-height:721px) and (max-height:900px){
    .tray{--height:clamp(62px,8.8dvh,76px);padding-block:8px 4px}
    #hand{margin-top:13px}
    .seats{min-height:clamp(136px,18dvh,155px)}
    .foot{margin-top:4px}
  }
  @media(max-height:720px){
    .playfield{padding-block:6px 2px;gap:2px}
    .zones{gap:2px 5px}.zone strong{width:auto;font-size:11px}.zone i{font-size:14px;padding:1px 3px}
    #counter{line-height:1.1}.foot{margin-top:0}
    .person .speech{font-size:10px}.seat-info{font-size:11px}
  }
  </style>
  <main id="room" aria-label="翡翠沙龙斗地主">
    <header>
      <div class="title"><button class="back-btn" data-do="back" aria-label="返回娱乐城">‹</button><div><h1>斗地主</h1><div class="brand">翡翠沙龙</div></div></div>
      <div class="tools"><button class="tool" id="change" data-do="change">更换牌友</button><button class="tool" id="countBtn" data-do="count">记牌</button><button class="tool" data-do="rules">规则</button><button class="tool" id="surrender" data-do="surrender">认输</button><button class="tool" id="mute"></button></div>
    </header>
    <div id="counter" hidden></div>
    <section class="table" aria-label="牌桌">
      <div class="stats" id="stats"></div>
      <div class="seats">
        <div class="person" id="seat2"></div>
        <div class="bottom"><div class="kitty" id="kitty"></div><div class="bottom-label">地主底牌</div></div>
        <div class="person" id="seat1"></div>
      </div>
      <div id="presets"></div>
      <div class="playfield" aria-live="polite">
        <div class="zones" id="zones"><div class="zone" id="zone2"></div><div class="zone" id="zone1"></div><div class="zone" id="zone0"></div></div>
        <p id="message"></p><p id="detail"></p>
      </div>
      <div class="actions" id="actions"></div>
    </section>
    <section class="tray" aria-label="我的手牌">
      <div class="row"><div class="identity" id="identity"></div><div class="score">钱包 <b id="balance"></b></div></div>
      <div id="hand"></div>
      <div class="foot"><label><input id="auto" type="checkbox">要不起自动过</label><span>双击出牌</span><button data-do="history">牌局记录 ›</button></div>
    </section>
  </main>
  <dialog id="modal" aria-labelledby="heading"></dialog>`;
  const $=id=>root.getElementById(id);
  const modal=$("modal");
  fx.attach(root);
  const journal=fx.journal(options,restore,text=>{$("detail").textContent=text;});
  function card(id,interactive=false){
    const joker=id>=52;
    const red=joker ? id===53 : id%2===1;
    const suit=joker?"":suits[id%4];
    const face=faces[rank(id)];
    const tag=interactive?"button":"span";
    const attrs=interactive?'data-id="'+id+'" aria-pressed="'+selected.has(id)+'"':'role="img"';
    return `<${tag} class="card${red?" red":""}${joker?" joker":""}${face==="10"?" ten":""}" ${attrs} aria-label="${label(id)}"><span class="corner">${joker?face.split("").join("\n"):face}<span class="suit">${suit}</span></span><span class="pip">${joker?"♛":suit}</span></${tag}>`;
  }
  function row(ids,interactive=false){
    return `<div class="cards${interactive?"":" played"}" style="--n:${ids.length}">${ids.map(id=>card(id,interactive)).join("")}</div>`;
  }
  function handRows(ids){
    if(ids.length<=10) return row(ids,true);
    const mid=Math.ceil(ids.length/2);
    let split=mid;
    for(let d=0;d<=3;d++){
      const found=[mid+d,mid-d].find(i=>i<=10 && ids.length-i<=10 && rank(ids[i-1])!==rank(ids[i]));
      if(found){split=found;break;}
    }
    return row(ids.slice(0,split),true)+row(ids.slice(split),true);
  }
  function role(seat){
    if(game.phase==="bid" || game.phase==="redeal" || game.landlord<0){
      const call=game.calls[seat];
      return '<span class="tag">'+(call===null?"待叫":call===0?"不叫":Number(call)+" 分")+'</span>';
    }
    return game.landlord===seat ? '<span class="tag land">地主</span>' : '<span class="tag farm">农民</span>';
  }
  function button(action,text,style="",disabled=false){
    return `<button class="act ${style}" data-do="${action}" ${disabled?"disabled":""}>${text}</button>`;
  }
  function matchSelection(){
    const wanted=key([...selected].map(rank));
    const found=choices.find(m=>key(m.ranks)===wanted);
    if(!found) return null;
    const pool=[...selected];
    const cards=found.ranks.map(r=>pool.splice(pool.findIndex(id=>rank(id)===r),1)[0]);
    return {...found,cards};
  }
  function updateSelection(){
    for(const el of $("hand").querySelectorAll("button")){
      el.setAttribute("aria-pressed",selected.has(Number(el.dataset.id)));
    }
    if(game.phase!=="play" || game.turn!==0) return;
    const move=matchSelection();
    $("actions").querySelector('[data-do="play"]').disabled=!move;
    $("actions").querySelector('[data-do="clear"]').disabled=!selected.size;
    if(selected.size){
      $("detail").textContent=move ? "已选 "+selected.size+" 张 · "+move.type : "这组牌不能出，可以调整选牌或点提示";
    }else if(!choices.length){
      $("detail").textContent="没有能压住的牌，点「不出」继续";
    }else{
      $("detail").textContent=game.previous ? (game.passes ? game.last+"，请跟牌或不出" : "选牌跟上，或点「不出」") : "自由出牌，点「提示」可以轮换选牌";
    }
  }
  function speak(i,event){
    if(i) fx.say($("speech"+i),names[i],event);
  }
  function seatInfo(i){
    const n=game.hands[i].length;
    const mult=game.double[i] && !["bid","redeal"].includes(game.phase) ? " ×"+game.mult[i] : "";
    return role(i)+'<span class="count">'+(n>0 && n<=2?"剩"+n+"张!":n+" 张")+mult+'</span>';
  }
  function drawSeats(){
    for(const i of [1,2]){
      const seat=$("seat"+i);
      if(seat.dataset.name!==names[i]){
        seat.dataset.name=names[i];
        seat.classList.remove("img-fail");
        seat.innerHTML=fx.avatar(options,names[i])+'<span class="speech" hidden id="speech'+i+'"></span><strong>'+escape(names[i])+'</strong><div class="seat-info"></div>';
      }
      seat.classList.toggle("active",!!game && game.phase!=="end" && game.turn===i);
      seat.classList.toggle("urgent",!!game && [1,2].includes(game.hands[i].length));
      seat.querySelector(".seat-info").innerHTML=game?seatInfo(i):fx.styleOf(names[i]).label;
    }
    const reveal=game && game.landlord>=0 && game.phase!=="bid";
    $("kitty").innerHTML=reveal ? game.kitty.map(id=>card(id)).join("") : '<span class="back"></span>'.repeat(3);
  }
  function drawCounter(){
    $("counter").hidden=!game || !counterOpen;
    $("countBtn").setAttribute("aria-expanded",String(!$("counter").hidden));
    if($("counter").hidden) return;
    $("counter").innerHTML=R.unknown(game.hands[0],game.played).map((n,i)=>
      '<span class="'+(n?"":"gone")+'">'+(i===14?"大":i===13?"小":faces[i])+'<b>'+n+'</b></span>').reverse().join("");
  }
  function drawZone(i){
    const el=$("zone"+i), move=game.zones[i];
    let html="";
    if(move==="pass") html='<span class="pass">不出</span>';
    else if(move){
      const cards=move.cards.map(id=>{
        const red=id===53 || (id<52 && id%2===1);
        return '<i class="'+(red?"red":"")+'" title="'+label(id)+'">'+faces[rank(id)]+'</i>';
      }).join("");
      html="<strong>"+(i===0?"我 · ":"")+escape(move.type)+"</strong>"+cards;
    }
    if(el.innerHTML!==html) el.innerHTML=html;
    el.classList.toggle("long",!!move?.cards && move.cards.length>6);
  }
  function lobby(){
    const wallet=balance();
    const ctx=options.context ? options.context() : null;
    $("stats").textContent="第 "+round+" 局 · 钱包 "+money(wallet)+(ctx?.area?" · "+ctx.area:"");
    const roomBtns=fx.rooms.map((_,i)=>{
      const st=fx.roomStatus(options,i);
      const chosen=st.names[0]===names[2] && st.names[1]===names[1];
      const tip=st.ok ? st.names.join("、") : st.blocked.map(x=>x.name+"："+x.reason).join("；");
      return '<button class="tool '+(chosen?"chosen":"")+'" data-do="room'+i+'" '+(st.ok?"":"disabled")+' title="'+escape(tip)+'">'+(st.ok?"":"🔒 ")+escape(st.title)+'</button>';
    }).join("");
    $("presets").innerHTML='<button class="tool" data-do="rec">✨ 推荐在场</button>'+roomBtns;
    $("message").textContent="选择每分金额";
    const capInfo=options.capInfo ? options.capInfo() : null;
    const capTxt=capInfo ? (capInfo.reached ? " · 今日沙龙兑付已满（名誉彩头）" : " · 今日剩余兑付 "+money(capInfo.left)) : "";
    $("detail").textContent=wallet==="∞"?"无限黑卡场只记胜负":wallet<stakes[0]?"余额不足，至少需要 "+money(stakes[0]) :
      "单局最高 80 倍封顶 · 桌台筹码对等结算"+capTxt+"。\n点「更换牌友」可邀约同行、同区空闲或高好感角色。";
    $("actions").innerHTML=stakes.map(n=>button("stake"+n,money(n),n===stake?"chosen":"",wallet!=="∞" && wallet<n)).join("")+
      button("deal","发牌 · "+money(stake)+" / 分","primary",wallet!=="∞" && wallet<stake);
  }
  function render(){
    $("room").classList.toggle("lobby",!game);
    $("presets").hidden=$("change").hidden=!!game;
    $("countBtn").hidden=$("zones").hidden=!game;
    $("surrender").hidden=!game || ["end","redeal"].includes(game.phase);
    drawSeats();
    drawCounter();
    if(!game){lobby();return;}
    const g=game, own=g.turn===0;
    $("stats").textContent="每分 "+money(stake)+"   ·   叫分 "+(g.bid||"—")+"   ·   公共 ×"+g.factor;
    $("balance").textContent=money(balance());
    $("identity").innerHTML="<strong>我</strong>"+seatInfo(0);
    $("identity").classList.toggle("urgent",[1,2].includes(g.hands[0].length));
    $("hand").innerHTML=handRows(g.hands[0]);
    for(let i=0;i<3;i++) drawZone(i);
    let message="",detail=g.last,actions="";
    if(g.phase==="bid"){
      message=own?"轮到你叫分":names[g.turn]+"正在叫分";
      detail=g.last || "叫 3 分直接当地主";
      actions=button("bid0","不叫","quiet",!own);
      for(let n=1;n<=3;n++) actions+=button("bid"+n,n+" 分",n===3?"primary":"",!own || n<=g.bid);
    }else if(g.phase==="double"){
      message=own?"选择个人倍数":names[g.turn]+"正在选择倍数";
      if(own) detail=names[g.landlord]+"是地主，每位农民与地主分别结算";
      actions=button("mult1","不加倍 ×1","quiet",!own)+button("mult2","加倍 ×2","",!own)+button("mult4","超级加倍 ×4","primary",!own);
    }else if(g.phase==="play"){
      message=own?(g.previous?"轮到你出牌":g.leader===0?"两家不出，请你领牌":"请你先出牌"):names[g.turn]+"正在出牌";
      if(g.previous && !g.passes && !own) detail="等待对手出牌…";
      actions=button("pass","不出","quiet",!own || !g.previous)+button("clear","重选","",!selected.size)+
        button("hint","提示","",!own || !choices.length)+button("play","出牌","primary",true);
    }else if(g.phase==="redeal"){
      message="无人叫分";detail="正在重新发牌…";
    }else{
      message=g.delta>0?"本局胜利":"本局落败";
      actions=button("result","查看结算")+button("next","再来一局","primary");
    }
    $("message").textContent=message;
    $("detail").textContent=detail;
    $("actions").innerHTML=actions;
    updateSelection();
  }
  function schedule(){
    clock.cancel();
    if(!game || game.phase==="end") return;
    if(game.phase==="redeal") clock.set(()=>start((game.turn+1)%3),1100);
    else if(game.turn!==0) clock.set(computer,game.phase==="double"?500:850);
    else if(autoPass && game.phase==="play" && game.previous && !choices.length) clock.set(()=>act(null),700);
  }
  function refresh(){
    drag=null;tap=null;hintIndex=0;
    choices=game?.phase==="play" && game.turn===0 ? R.orderedMoves(game.hands[0],game.previous) : [];
    render();
    schedule();
  }
  function restore(state){
    if(modal.open) modal.close();
    selected.clear();
    round=state?.round || 1;
    stake=stakes.includes(state?.stake)?state.stake:stakes[0];
    game=state?.game ? R.migrate(state.game) : null;
    if(game){
      names=state?.names || state?.game?.names || R.defaultNames.slice();
    }else{
      const savedPair=state?.names ? [state.names[2],state.names[1]] : null;
      const [left,right]=fx.resolvePair(options,savedPair);
      names=["你",right,left];
    }
    autoPass=!!state?.autoPass;
    $("auto").checked=autoPass;
    refresh();
  }
  function persist(delta=0){
    return journal.write({round,stake,names,autoPass,game},delta);
  }
  function changeSeats([left,right]){
    names=["你",right,left];
    if(persist()){render();speak(1,"welcome");speak(2,"welcome");}
  }
  function start(first){
    selected.clear();
    game=R.deal(R.shuffle(),first);
    if(persist()){refresh();fx.sound("deal");}
  }
  function resultEvent(i){
    const ally=(i===game.landlord)===(game.landlord===0);
    const won=game.landlord<0 || (game.delta>0)===ally;
    return won?"win":game.spring?"spring":"lose";
  }
  function commitAction(){
    const ended=game.phase==="end";
    if(ended){
      const wallet=balance();
      game.blackCard=wallet==="∞";
      const raw=game.delta*stake;
      if(game.blackCard){
        game.cash=0; game.capReason="";
      }else if(raw>0){
        const tableCap=Math.max(stake*12,Number(wallet)||0);
        const capInfo=options.capInfo ? options.capInfo() : null;
        const salonLeft=capInfo ? Math.max(0,Number(capInfo.left)||0) : Infinity;
        let winCash=Math.min(raw,tableCap);
        let reason=winCash<raw?"桌台对等封顶":"";
        if(winCash>salonLeft){ winCash=salonLeft; reason="今日翡翠沙龙兑付上限"; }
        game.cash=winCash;
        game.capReason=reason;
      }else{
        game.cash=Math.max(-(Number(wallet)||0),raw);
        game.capReason=game.cash!==raw?"按余额扣款":"";
      }
    }
    if(!persist(ended?game.cash:0)) return false;
    refresh();
    if(ended){
      for(const i of [1,2]) speak(i,resultEvent(i));
      fx.sound(game.delta>0?"win":"lose");
      show("result");
    }
    return true;
  }
  function act(value){
    const {turn,phase}=game;
    if(phase==="bid"){
      if(!R.bid(game,value,names) || !commitAction()) return;
      fx.sound(value===3?"deal":"chip");
      if(value===3){
        if(turn) speak(turn,"bid");
        else speak(1,"rivalBid");
      }
    }else if(phase==="double"){
      if(!R.double(game,value,names) || !commitAction()) return;
      fx.sound("chip");
      if(value>1){
        if(turn) speak(turn,value===4?"super":"double");
        else speak(2,"rivalDouble");
      }
    }else if(phase==="play"){
      if(!R.play(game,value,names)) return;
      if(turn===0) selected.clear();
      if(!commitAction() || !value) return;
      const bomb=R.bomb(value), left=game.hands[turn].length;
      if(game.phase!=="end") fx.sound(bomb?"bomb":"play");
      if(bomb && left){
        if(turn) speak(turn,"bomb");
        else for(const i of [1,2]) speak(i,"hitBomb");
      }
      if(left===1 || left===2){fx.sound("alert");speak(turn,left===1?"one":"two");}
      const effect=bomb || value.type.startsWith("飞机") || value.type==="顺子" ? value.type : "";
      fx.flash(root,[effect,game.spring].filter(Boolean).join(" · "));
    }
  }
  function computer(){
    const style=fx.styleOf(names[game.turn]);
    if(game.phase==="bid") act(R.computerBid(game,style));
    else if(game.phase==="double") act(R.computerDouble(game,style));
    else act(R.computerMove(game,style));
  }
  function show(kind){
    clock.pause();
    let title,body,actions=button("close","回到牌桌","primary");
    if(kind==="rules"){
      title="斗地主规则";
      body=`<p>你、右家、左家依次叫分。最高分当地主，拿三张底牌。叫到 3 分立即确定，全不叫则重发。</p>
        <p>三家各选 ×1、×2 或 ×4。每名农民与地主单独结算，金额为每分金额 × 叫分 × 公共倍数 × 双方个人倍数（地主合计两份）。炸弹、王炸、春天或反春每次让公共倍数翻倍，单局总倍数封顶 80 倍。</p>
        <p>地主先出，跟牌须同型、等长且更大。两家不出就重新领牌。任一农民先出完，两名农民同赢。地主赢且农民都没出过牌为春天，农民赢且地主只出过一次为反春。</p>
        <p>大王 ＞ 小王 ＞ 2 ＞ A … ＞ 3。顺子至少五张，连对至少三对，飞机至少两组三张，连续牌最高到 A。三张和飞机可带单或对，四张可带两单或两对。炸弹压普通牌，王炸最大。</p>
        <p>点选或滑选，双击可直接打出合法选牌。「提示」轮换出法。记牌器显示扣除自己手牌和已出牌后的张数。</p>
        <p>牌桌遵循筹码对等原则：输钱最多扣到余额归零，单局净赢受当前本钱（保底 12 倍底分）与翡翠沙龙每日 VIP 兑付上限约束；达限后仍可继续打牌切磋并触发彩头剧情，黑卡只记胜负。同行或同区空闲的已结识角色可直接入座，跨区需好感≥20且空闲（好感≥50或学伴可抽空赴约），缺人可补沙龙常客。</p>
        <p>只要有熟悉的角色同桌，每局结算无论胜负或认输，均可把这局彩头写入剧情。</p>`;
    }else if(kind==="history"){
      title="第 "+round+" 局 · 牌局记录";
      body=game.history.length?"<ol>"+game.history.map(t=>"<li>"+escape(t)+"</li>").join("")+"</ol>":"刚发好牌，等待叫分。";
    }else if(kind==="surrender"){
      title="确认认输？";
      const wallet=balance();
      body="<p>"+(wallet==="∞"?"黑卡只记录负局":"将扣除 "+money(Math.min(wallet,R.units(game)*stake)))+"。想稍后继续可以直接返回娱乐城。</p>";
      actions=button("close","继续本局")+button("forfeit","认输结算","primary");
    }else{
      title=game.delta>0?"你赢了":"本局落败";
      const capped=!game.blackCard && game.cash!==game.delta*stake;
      const capTag=capped ? ("（"+(game.capReason || (game.delta>0?"已封顶":"按余额扣款"))+"）") : "";
      const quotes=[2,1].map(i=>"<p>"+escape(names[i])+"　"+escape(fx.line(names[i],resultEvent(i)))+"</p>").join("");
      body=`<p>${escape(game.last)}</p><div class="total">${game.blackCard?"黑卡场":signed(game.cash)}</div>
        <p>叫分 ${Number(game.bid)||1} · 对家结算倍数 ${R.multipliers(game).map(n=>"×"+n).join("、")}</p>
        <p>本局 ${Number(game.delta)} 分 × ${money(stake)}${capTag} · 钱包 ${money(balance())}</p>${quotes}`;
      const outcome=game.delta>0?"win":"lose";
      if(names.slice(1).some(n=>!fx.isNpc(n))) body+=fx.wagerBar(pickedWager)+`<button class="story" data-do="story">${fx.storyLabel(outcome)}</button>`;
      else body+='<p class="story-hint">邀请熟悉的角色同桌即可在结算时触发牌桌彩头剧情</p>';
      actions=button("close","回看牌桌")+button("next","再来一局","primary");
    }
    modal.innerHTML='<h2 id="heading">'+title+'</h2>'+body+'<div class="actions">'+actions+'</div>';
    modal.showModal();
    modal.scrollTop=0;
    const log=modal.querySelector("ol");
    if(log) log.scrollTop=log.scrollHeight;
  }
  modal.addEventListener("close",()=>{if(!paused && !modal.open) clock.resume();});
  $("auto").onchange=()=>{
    autoPass=$("auto").checked;
    if(persist()) schedule();
  };
  let pickedWager="";
  root.addEventListener("click",event=>{
    const wb=event.target.closest("[data-wager]");
    if(wb && wb.dataset && "wager" in wb.dataset){
      pickedWager=wb.dataset.wager||"";
      modal.querySelectorAll("[data-wager]").forEach(x=>x.setAttribute("aria-pressed",String((x.dataset.wager||"")===pickedWager)));
      return;
    }
    const target=event.target.closest("[data-do]");
    if(!target || target.disabled) return;
    const action=target.dataset.do;
    if(action==="back"){back();return;}
    if(action==="count"){counterOpen=!counterOpen;drawCounter();return;}
    if(["rules","history","surrender","result"].includes(action)){show(action);return;}
    if(modal.open) modal.close();
    if(!game){
      if(action==="change") fx.pick(root,options,[names[2],names[1]],changeSeats);
      if(action==="rec") changeSeats(fx.recommendPair(options));
      if(action.startsWith("room")){
        const st=fx.roomStatus(options,Number(action.slice(4)));
        if(st.ok) changeSeats(st.names);
        else $("detail").textContent=st.blocked.map(x=>x.name+"："+x.reason).join("；");
      }
      if(action.startsWith("stake")){
        stake=Number(action.slice(5));
        persist();render();fx.sound("chip");
      }
      if(action==="deal" && (balance()==="∞" || balance()>=stake)) start((round-1)%3);
      return;
    }
    if(game.phase==="end"){
      if(action==="story" && names.slice(1).some(n=>!fx.isNpc(n))){
        const outcome=game.delta>0?"win":"lose";
        const summary=game.forfeited ? (game.landlord<0 ? "牌局还在叫分阶段" : game.landlord===0 ? "我坐庄当地主" : "我做农民对阵地主"+names[game.landlord]) :
          (game.landlord===0 ? "我坐庄当地主" : "我做农民对阵地主"+names[game.landlord])+(game.delta>0?"拿下了胜利":"落败收场");
        fx.story(options,{
          game:"斗地主", names:names.slice(1), outcome, summary,
          highlights:R.highlights(game,stake),
          cash:game.blackCard?game.delta*stake:game.cash,
          blackCard:!!game.blackCard,
          folded:game.forfeited?"forfeit":"",
          wager:pickedWager
        });
      }
      if(action==="next"){
        pickedWager="";
        round++;game=null;selected.clear();
        const [left,right]=fx.resolvePair(options,[names[2],names[1]]);
        names=["你",right,left];
        if(persist()) refresh();
      }
      return;
    }
    if(action==="forfeit"){
      game.delta=-R.units(game);
      if(game.phase==="bid") game.landlord=-1;
      game.forfeited=true;
      game.phase="end";
      R.note(game,"你选择了认输");
      commitAction();
      return;
    }
    if(game.turn!==0) return;
    if(action.startsWith("bid")) act(Number(action.slice(3)));
    if(action.startsWith("mult")) act(Number(action.slice(4)));
    if(action==="pass") act(null);
    if(action==="play"){
      const move=matchSelection();
      if(move) act(move);
    }
    if(action==="hint" && choices.length){
      selected=new Set(choices[hintIndex++ % choices.length].cards);
      updateSelection();
    }
    if(action==="clear"){selected.clear();hintIndex=0;updateSelection();}
  });
  const hand=$("hand");
  // 手牌由指针事件处理。拦住滑选后的浏览器手势，避免紧接着的按钮点击被吞掉。
  hand.addEventListener("touchstart",event=>{
    if(event.target.closest("[data-id]") && event.cancelable) event.preventDefault();
  },{passive:false});
  function toggle(id){
    if(selected.has(id)) selected.delete(id);else selected.add(id);
    hintIndex=0;
    updateSelection();
  }
  hand.addEventListener("click",event=>{
    const el=event.target.closest("[data-id]");
    if(el && event.detail===0) toggle(Number(el.dataset.id));
  });
  function dragTo(index){
    if(index===drag.last) return;
    if(index!==drag.first) tap=null;
    drag.last=index;
    selected=new Set(drag.before);
    const lo=Math.min(index,drag.first),hi=Math.max(index,drag.first);
    for(const id of game.hands[0].slice(lo,hi+1)){
      if(drag.add) selected.add(id);else selected.delete(id);
    }
    hintIndex=0;
    updateSelection();
  }
  hand.addEventListener("pointerdown",event=>{
    const el=event.target.closest("[data-id]");
    if(!el || event.button!==0 || !event.isPrimary) return;
    const id=Number(el.dataset.id);
    const now=Date.now();
    if(tap && tap.id===id && now-tap.time<360 && game.phase==="play" && game.turn===0){
      const move=tap.move || matchSelection();
      tap=null;
      if(move){act(move);return;}
    }
    tap={id,time:now,move:selected.has(id)?matchSelection():null};
    // 记录抬牌前的区域，滑选时牌面移动也不会改变落点。
    const boxes=[...hand.querySelectorAll("[data-id]")].map(node=>node.getBoundingClientRect());
    drag={pointer:event.pointerId,first:game.hands[0].indexOf(id),before:new Set(selected),add:!selected.has(id),boxes};
    hand.setPointerCapture(event.pointerId);
    dragTo(drag.first);
  });
  hand.addEventListener("pointermove",event=>{
    if(!drag || drag.pointer!==event.pointerId) return;
    const i=drag.boxes.findLastIndex(b=>event.clientX>=b.left && event.clientX<b.right && event.clientY>=b.top && event.clientY<b.bottom);
    if(i>=0) dragTo(i);
  });
  hand.addEventListener("lostpointercapture",()=>{drag=null;});
  hand.addEventListener("keydown",event=>{
    if(!["ArrowLeft","ArrowRight"].includes(event.key)) return;
    const cards=[...hand.querySelectorAll("button")];
    const next=cards.indexOf(event.target)+(event.key==="ArrowLeft"?-1:1);
    cards[next]?.focus();
    event.preventDefault();
  });
  journal.read();
  return {
    pause(){paused=true;clock.pause();tap=null;},
    resume(){
      paused=false;
      if(!journal.refresh()){
        if(game) $("balance").textContent=money(balance());
        else {
          const [left,right]=fx.resolvePair(options,[names[2],names[1]]);
          names=["你",right,left];
          render();
        }
      }
      if(!modal.open) clock.resume();
    }
  };
}

