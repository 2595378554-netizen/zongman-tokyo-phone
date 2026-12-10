const GomokuRules=(()=>{
  "use strict";
  const size=13, area=size*size, directions=[[1,0],[0,1],[1,1],[1,-1]];
  const coord=(x,y)=>x>=0 && x<size && y>=0 && y<size?y*size+x:-1;
  // Precompute rays to keep the move search off the DOM and inside its time budget.
  const rays=Array.from({length:area},(_,i)=>directions.map(([dx,dy])=>
    [-1,1].map(sign=>Array.from({length:5},(_,j)=>coord(i%size+sign*(j+1)*dx,Math.floor(i/size)+sign*(j+1)*dy)))));
  const nearby=rays.map((_,i)=>{
    const cells=[];
    for(let y=-2;y<=2;y++) for(let x=-2;x<=2;x++){
      const j=coord(i%size+x,Math.floor(i/size)+y);
      if(j>=0 && j!==i) cells.push(j);
    }
    return cells;
  });
  function board(moves){
    const cells=Array(area).fill(0);
    moves.forEach((p,i)=>{cells[p]=1+i%2;});
    return cells;
  }
  function winningLine(cells,p){
    if(!cells[p]) return [];
    for(const pair of rays[p]){
      const sides=pair.map(ray=>{
        const seq=[];
        for(const j of ray){if(j<0 || cells[j]!==cells[p]) break;seq.push(j);}
        return seq;
      });
      const line=[...sides[0].reverse(),p,...sides[1]];
      if(line.length>=5) return line;
    }
    return [];
  }
  const FIVE=1000000, OPEN4=28000, FOUR=3200, THREE=1050;
  function shape(cells,p,color){
    let total=0, threats=0;
    for(const [left,right] of rays[p]){
      let a=0,b=0;
      while(a<4 && left[a]>=0 && cells[left[a]]===color) a++;
      while(b<4 && right[b]>=0 && cells[right[b]]===color) b++;
      const run=a+b+1;
      if(run>=5) return FIVE;
      const openA=left[a]>=0 && cells[left[a]]===0, openB=right[b]>=0 && cells[right[b]]===0;
      const ends=Number(openA)+Number(openB);
      let score=run===4?(ends===2?OPEN4:ends?FOUR:0):
        run===3?(ends===2?THREE:ends?75:0):run===2?(ends===2?70:ends?8:0):ends;
      // One internal gap, including shapes such as XX.XX and .X.XX.
      for(let side=0;side<2;side++){
        if(!(side?openB:openA)) continue;
        const ray=side?right:left, gap=side?b:a;
        let end=gap+1;
        while(end<5 && ray[end]>=0 && cells[ray[end]]===color) end++;
        if(end===gap+1) continue;
        const stones=run+end-gap-1;
        const openFar=end<5 && ray[end]>=0 && cells[ray[end]]===0;
        if(stones>=4) score=Math.max(score,FOUR);
        else if(stones===3) score=Math.max(score,openFar && (side?openA:openB)?THREE-120:72);
      }
      if(score>=THREE) threats++;
      total+=score;
    }
    return total+(threats>=2?2800:0);
  }
  function candidates(cells,side,defense){
    const moves=[];
    for(let p=0;p<area;p++){
      if(cells[p] || !nearby[p].some(j=>cells[j])) continue;
      const attack=shape(cells,p,side), block=shape(cells,p,3-side);
      const center=12-Math.abs(p%size-6)-Math.abs(Math.floor(p/size)-6);
      const score=attack===FIVE?4*FIVE:block===FIVE?3*FIVE:attack+block*defense+center*.1;
      moves.push({p,attack,block,score});
    }
    return moves.sort((a,b)=>b.score-a.score);
  }
  function* analysis(cells,side,level=1,aggression=0,random=Math.random){
    const now=()=>typeof performance!=="undefined"?performance.now():Date.now();
    const deadline=now()+85, defense=1.04-Math.max(-1,Math.min(1,aggression))*.045;
    const ranked=candidates(cells,side,defense);
    if(!ranked.length) return cells[84]? -1:84;
    const best=ranked[0];
    if(best.attack===FIVE || best.block===FIVE) return best.p;
    const kill=ranked.find(m=>m.attack>=OPEN4);
    if(kill) return kill.p;
    if(!level) return ranked[random()<.22?Math.floor(random()*Math.min(4,ranked.length)):0].p;
    const danger=ranked.filter(m=>m.block>=OPEN4);
    const roots=(danger.length?danger:ranked).slice(0,level===2?8:5);
    // Iterative deepening retains the best complete iteration on slower phones.
    function* search(color,depth,alpha,beta){
      if(now()>=deadline) return null;
      yield;
      if(now()>=deadline) return null;
      const replies=candidates(cells,color,defense);
      if(!replies.length) return 0;
      const top=replies[0];
      if(top.attack===FIVE) return FIVE+depth;
      const forced=top.block===FIVE;
      if(forced && replies[1]?.block===FIVE) return -FIVE-depth;
      if(!depth) return forced?top.attack-FOUR:top.attack-top.block*.65;
      let value=-Infinity;
      for(const m of replies.slice(0,forced?1:5)){
        cells[m.p]=color;
        const score=yield* search(3-color,depth-1,-beta,-alpha);
        cells[m.p]=0;
        if(score===null) return null;
        value=Math.max(value,-score);alpha=Math.max(alpha,value);
        if(alpha>=beta) break;
      }
      return value;
    }
    let choice=roots[0].p;
    for(let depth=0;depth<=level;depth++){
      let high=-Infinity, pick=choice;
      for(const m of roots){
        cells[m.p]=side;
        const positional=m.score*.18;
        const score=yield* search(3-side,depth,-Infinity,positional-high);
        cells[m.p]=0;
        if(score===null) return choice;
        const value=-score+positional;
        if(value>high){high=value;pick=m.p;}
      }
      choice=pick;
    }
    return choice;
  }
  function choose(...args){
    const search=analysis(...args);
    let step;
    do{step=search.next();}while(!step.done);
    return step.value;
  }
  const fresh=()=>({moves:[],undos:0,winner:null,line:[],resigned:false});
  function place(g,p){
    if(g.winner!==null || !Number.isInteger(p) || p<0 || p>=area || g.moves.includes(p)) return false;
    g.moves.push(p);
    g.line=winningLine(board(g.moves),p);
    if(g.line.length) g.winner=2-g.moves.length%2;
    else if(g.moves.length===area) g.winner=0;
    return true;
  }
  function undo(g,color){
    const last=g.moves.length-1, human=last-(last%2===color-1?0:1);
    if(g.winner!==null || g.undos>=2 || human<0) return false;
    g.moves.splice(human);g.undos++;
    return true;
  }
  return {size,board,winningLine,shape,analysis,choose,fresh,place,undo};
})();

function mountGomoku(host,options){
  const R=GomokuRules, levels=["休闲","棋手","宗师"];
  const point=p=>"ABCDEFGHIJKLM"[p%13]+(13-Math.floor(p/13));
  const botSeat=s=>s.game.moves.length%2+1===s.cfg.color?0:1;
  const spec={
    title:"五子棋",event:"stone",
    rules:"13 路自由五子棋。黑先白后，横、竖、斜先连成五子即胜。每局可撤回自己的最近一手及对手应手，共两次。",
    fields:[["color","执子",[1,2],["执黑 · 先手","执白 · 后手"]],["level","棋力",[0,1,2],levels],
      ["confirm","落子方式",[1,0],["预览后确认","直接落子"]]],
    css:`
      #surface{display:grid;gap:8px}.board-scroll{overflow:auto;max-height:58dvh;overscroll-behavior:contain;border-radius:8px;background:#deb783}
      .board{position:relative;display:grid;grid-template-columns:repeat(13,1fr);aspect-ratio:1;width:100%;padding:0;background:#e7c492}
      .board.zoom{width:165%}.point{position:relative;padding:0;border:0;border-radius:0;min-height:0;background:linear-gradient(90deg,transparent calc(50% - .5px),#8a6846 0 calc(50% + .5px),transparent 0),linear-gradient(transparent calc(50% - .5px),#8a6846 0 calc(50% + .5px),transparent 0)}
      .stone{position:absolute;inset:10%;border-radius:100%;box-shadow:1px 2px 3px #49371c88}.black{background:radial-gradient(at 34% 25%,#676d70,#1b2024 58%,#121416)}.white{background:radial-gradient(at 32% 24%,#fff,#f3efe2 60%,#b6ad99)}
      .preview{opacity:.45}.last:after{content:"";position:absolute;inset:36%;border-radius:50%;background:#df6849;border:1px solid #fff}.won{outline:2px solid #a43f24}.win-line{position:absolute;height:3px;transform-origin:0 50%;background:#db582d;pointer-events:none}
    `,
    start:R.fresh,botSeat,
    valid:g=>Array.isArray(g.moves) && g.moves.length<=169 && new Set(g.moves).size===g.moves.length &&
      g.moves.every(p=>Number.isInteger(p) && p>=0 && p<169) && [null,0,1,2].includes(g.winner) &&
      Array.isArray(g.line) && [0,1,2].includes(g.undos),
    think(s,style){return R.analysis(R.board(s.game.moves),3-s.cfg.color,s.cfg.level,style.aggression);},
    bot:(s,ui,style,point)=>R.place(s.game,point),
    result(s){
      const g=s.game;
      if(g.winner===null) return null;
      const sign=g.winner===0?0:g.winner===s.cfg.color?1:-1;
      const finish=g.resigned?"我认输":!sign?"满盘和棋":(g.moves.length>=45?"拉锯收官":"五连绝杀")+"，"+(sign>0?"我":"对手")+"在 "+point(g.moves.at(-1))+" 连五";
      return {net:sign*s.cfg.stake,outcome:["lose","push","win"][sign+1],summary:`${levels[s.cfg.level]}局共 ${g.moves.length} 手，${finish}`};
    },
    action(s,action,value,ui){
      const g=s.game, local=ui.local;
      if(action==="zoom"){local.zoom=!local.zoom;ui.paint();return false;}
      if(action==="confirmMode"){s.cfg.confirm=1-s.cfg.confirm;delete local.preview;return true;}
      if(action==="resign"){g.resigned=true;g.winner=3-s.cfg.color;return true;}
      if(action==="undo"){delete local.preview;return R.undo(g,s.cfg.color);}
      if(botSeat(s)) return false;
      if(action==="point" || action==="place"){
        const p=action==="place"?local.preview:Number(value);
        if(!Number.isInteger(p) || p<0 || p>=169 || g.moves.includes(p)) return false;
        if(action==="point" && s.cfg.confirm && local.preview!==p){local.preview=p;ui.paint();return false;}
        delete local.preview;return R.place(g,p);
      }
      return false;
    },
    view(s,ui){
      const g=s.game, cells=R.board(g.moves), last=g.moves.at(-1), preview=ui.local.preview;
      const stones=cells.map((c,p)=>{
        const ghost=!c && p===preview, color=ghost?s.cfg.color:c;
        return `<button class="point" data-action="point" data-value="${p}" aria-label="${point(p)} ${c===1?"黑":c===2?"白":"空"}"><i class="${color?"stone":""} ${color===1?"black":color===2?"white":""} ${ghost?"preview":""} ${last===p?"last":""} ${g.line.includes(p)?"won":""}"></i></button>`;
      }).join("");
      let line="";
      if(g.line.length){
        const a=g.line[0], b=g.line.at(-1), dx=b%13-a%13, dy=Math.floor(b/13)-Math.floor(a/13);
        line=`<i class="win-line" style="left:${(a%13+.5)/13*100}%;top:${(Math.floor(a/13)+.5)/13*100}%;width:${Math.hypot(dx,dy)/13*100}%;transform:rotate(${Math.atan2(dy,dx)}rad)"></i>`;
      }
      const controls=s.result?"":`<div class="row">${s.cfg.confirm?ui.button("place",preview===undefined?"确认落子":"落在 "+point(preview),preview===undefined,true):""}${ui.button("zoom",ui.local.zoom?"缩小棋盘":"放大棋盘")}${ui.button("undo",`悔棋 ${2-g.undos}/2`,g.undos>=2 || g.moves.length<s.cfg.color)}${ui.button("confirmMode",s.cfg.confirm?"确认模式 ✓":"一键直落")}${ui.button("resign","认输")}</div>`;
      return `<section class="panel"><small>${levels[s.cfg.level]} · 我执${s.cfg.color===1?"黑":"白"} · ${g.moves.length} 手</small><p>${s.result?"终局":botSeat(s)?"对手思考中":s.cfg.confirm?"轮到你，再点同一交叉点即可落子":"轮到你落子"}</p>
        <div class="board-scroll"><div class="board ${ui.local.zoom?"zoom":""}">${stones}${line}</div></div>${controls}</section>`;
    }
  };
  return window.__ZM_SALON.mountTable(host,options,spec);
}
if(typeof window==="undefined" && typeof module!=="undefined") module.exports={GomokuRules,mountGomoku};
