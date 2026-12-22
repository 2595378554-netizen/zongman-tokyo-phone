# -*- coding: utf-8 -*-
PHONE_SHOP_CSS = """
/* 星汉商馆 */
.biz{--biz-ink:#402c20;--biz-muted:#745a45;--biz-line:#ddc39a;--biz-paper:#fffaf0;--biz-gold:#8a5111;color:var(--biz-ink);overflow-wrap:anywhere}
html.dk .biz{--biz-ink:#f9ecd5;--biz-muted:#d0bda0;--biz-line:#71563a;--biz-paper:#282018;--biz-gold:#ffcf83}
.biz-card,.biz-hero{margin:8px 0;padding:14px;border:1px solid var(--biz-line);border-radius:12px;background:var(--biz-paper);color:var(--biz-ink)}
.biz-hero,.biz-gift{border-top:3px solid var(--biz-gold);background:linear-gradient(135deg,#b6862820,transparent 75%),var(--biz-paper)}
.biz h2,.biz h3{color:var(--biz-ink);line-height:1.35;margin:3px 0 7px}.biz h2{font-size:22px}.biz h3{font-size:16px}
.biz p,.biz small,.biz label,.biz summary{font-size:12px;line-height:1.55;color:var(--biz-muted)}.biz small,.biz label{display:block}
.biz label,.biz .btn{margin-top:6px}.biz :is(button,select,input,summary):focus-visible{outline:2px solid var(--biz-gold);outline-offset:2px}
.biz button:disabled{opacity:.63;cursor:default}.biz button,.biz summary{min-height:40px}.biz summary{padding:9px 0;cursor:pointer}
.biz .biz-kicker,.biz strong{color:var(--biz-gold);font-size:12px;font-weight:750}.biz .biz-kicker{letter-spacing:.06em}
.biz-title,.biz-person,.biz-crew{display:flex;gap:8px;align-items:center}.biz-title{justify-content:space-between}.biz-title h2{flex:1}.biz-title .btn,.biz-person .btn{width:auto;flex:none}
.biz-person[hidden]{display:none}.biz .btn.main{background:linear-gradient(110deg,#885015,#724012);color:#fff7e5}html.dk .biz .btn.main{background:linear-gradient(110deg,#f1c77e,#dca65a);color:#312110}
.biz .biz-crew{min-height:28px;margin:6px 0;font-size:12px;flex-wrap:wrap}.biz .av{width:32px;height:32px;font-size:14px;flex:none}
.biz .biz-weather{margin:9px 0;padding:6px 0;border-block:1px solid var(--biz-line);font-size:13px}
.biz-actions,.biz-choices,.biz-tabs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
.biz-actions .btn{margin:0;white-space:normal}.biz-tabs{grid-template-columns:repeat(4,minmax(0,1fr));gap:3px}
.biz-tabs button,.biz-choice{border:1px solid var(--biz-line);border-radius:8px;background:var(--biz-paper);color:var(--biz-ink);padding:6px 4px;cursor:pointer}
.biz-tabs button{font-size:12px}.biz button[aria-pressed=true]{border-color:var(--biz-gold);box-shadow:inset 0 -2px var(--biz-gold);font-weight:750}
.biz progress{width:100%;height:6px;accent-color:var(--biz-gold)}.biz dl{display:grid;grid-template-columns:1fr auto;gap:4px;font-size:13px}.biz dd{text-align:right;font-variant-numeric:tabular-nums}
.biz-person,.biz-line{border-top:1px solid var(--biz-line);padding:8px 0}.biz-person>div:nth-child(2){flex:1;min-width:0}.biz-person .btn{max-width:45%;white-space:normal}
.biz select,.biz input{width:100%;min-width:0;margin:4px 0;padding:8px;border-radius:7px;border:1px solid var(--biz-line);background:var(--biz-paper);color:var(--biz-ink)}
/* 龙脉暗网百货 · 黑曜橱窗、玫金铭牌与分级展台 */
.shop-front,.shop-drawer{--shop-ink:#352332;--shop-muted:#705869;--shop-paper:#fffaf8;--shop-line:#d9c3cd;color:var(--shop-ink)}
html.dk .shop-front,html.dk .shop-drawer{--shop-ink:#fff2ed;--shop-muted:#dbc1cd;--shop-paper:#30232e;--shop-line:#745663}
.shop-front{min-width:0;text-align:left}
.shop-hero,.shop-auction-head,.item.shop-gacha{position:relative;isolation:isolate;overflow:hidden;border:1px solid #965c73;border-radius:16px;padding:15px;color:#fff1eb;background:radial-gradient(ellipse at 94% -12%,#b6637a 0,transparent 44%),linear-gradient(113deg,#251826,#4e243d 67%,#221222)}
.shop-hero:after,.shop-auction-head:after,.shop-gacha-head:after{content:"";position:absolute;z-index:-1;pointer-events:none;width:122px;height:122px;right:-54px;top:-52px;transform:rotate(35deg);border:1px solid #ffc8a68a;box-shadow:0 0 0 9px #ffffff0a,0 0 0 10px #ffc8a648,0 0 0 22px #ffffff08,0 0 0 23px #ffc8a62b}
.shop-edition,.shop-dialog-head,.shop-total,.shop-section,.shop-bag h3,.shop-gacha-head{display:flex;align-items:center;justify-content:space-between;gap:6px}
.shop-edition{color:#ffd8c4;font-size:12px;letter-spacing:.07em}
.shop-edition button,.shop-dialog-head button{background:transparent;border:1px solid #dca9ae;color:inherit;border-radius:20px;padding:4px 9px;min-height:32px;font:inherit;cursor:pointer}
.shop-hero h2{margin:8px 0 12px;font-family:Georgia,"Songti SC","SimSun",serif;font-size:clamp(22px,6vw,29px);font-weight:700;letter-spacing:.04em;color:#fff2e1}
.shop-hero h2 small{font-size:.55em;font-style:italic;color:#ffc6aa}
.shop-stats{display:grid;grid-template-columns:1.12fr 1.22fr 1fr;border-top:1px solid #e9b7a744;padding-top:8px}
.shop-stats span{font-size:11px;color:#e8bdc9;min-width:0}.shop-stats b{display:block;font-size:14px;color:#fff0d9;line-height:1.5;font-variant-numeric:tabular-nums}
.shop-front #shopSearch,.shop-drawer select{width:100%;min-height:42px;padding:7px 12px;border-radius:10px;border:1px solid var(--shop-line);color:var(--shop-ink);background:var(--shop-paper);font:inherit;font-size:14px}
.shop-front #shopSearch{margin:10px 0 6px}.shop-front #shopSearch::placeholder{color:var(--shop-muted)}
.shop-strip{display:flex;gap:6px;overflow-x:auto;padding:3px 2px 6px;scrollbar-width:thin;scrollbar-color:#ad7388 transparent}
.shop-pill,.shop-refresh,.shop-buy{font:inherit;cursor:pointer;line-height:1.25}
.shop-pill{flex:none;color:var(--shop-muted);background:var(--shop-paper);border:1px solid var(--shop-line);padding:6px 10px;border-radius:22px;font-size:12px;min-height:36px}
.shop-pill[aria-pressed=true],html.dk .shop-pill[aria-pressed=true]{background:#6b2945;color:#fff2e9;border-color:#c87b97}
.shop-sub{padding-top:0}.shop-sub .shop-pill{border-radius:8px}.shop-refresh{display:block;width:100%;text-align:left;margin:2px 0;background:transparent;color:var(--shop-muted);border:0;padding:6px 2px;font-size:12px;min-height:36px}
.shop-section{font:700 16px/1.3 Georgia,"Songti SC","SimSun",serif;color:var(--shop-ink);margin:14px 0 7px;padding-left:8px;border-left:3px solid #ba7b83;min-height:22px}
.shop-section small,.shop-bag small{font-family:inherit;font-size:12px;font-weight:500;line-height:1.4;color:var(--shop-muted)}
.shop-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.tier-N{--trim:#ceb3bb;--stage1:#fff0e8;--stage2:#d7b5bf}
.tier-R{--trim:#84b6c8;--stage1:#effbff;--stage2:#9fcbd5}
.tier-SR{--trim:#b292c8;--stage1:#faeaff;--stage2:#bc9bca}
.tier-SSR{--trim:#bc9146;--stage1:#fff0bb;--stage2:#c29a57}
.shop-card{display:flex;flex-direction:column;min-width:0;overflow:hidden;border:1px solid var(--trim);border-radius:12px;background:var(--shop-paper);box-shadow:0 2px 6px #2f15210d}
.shop-face{display:block;flex:1 0 auto;width:100%;text-align:left;overflow:hidden;color:var(--shop-ink);background:none;border:0;font:inherit;cursor:pointer}
.shop-stage{position:relative;isolation:isolate;overflow:hidden;display:grid;place-items:center;height:76px;background:radial-gradient(ellipse at 52% 78%,#fff9,transparent 41%),repeating-linear-gradient(118deg,transparent 0 14px,#fff3 14px 15px,transparent 15px 31px),linear-gradient(135deg,var(--stage1),var(--stage2));color:#432d33}
.shop-stage:before{content:"";position:absolute;z-index:-1;bottom:8px;width:54px;height:10px;border-radius:50%;background:#ffffff96;box-shadow:0 3px 0 #ffffff66,0 6px 8px #46233225}
.shop-stage i{margin-top:9px;font:normal 30px/1.25 "Segoe UI Emoji",sans-serif;filter:drop-shadow(0 3px 2px #412b3330)}
.shop-stage small,.shop-stage b{position:absolute;top:3px;border-radius:4px;padding:2px 4px;font:600 10px/1.2 sans-serif}
.shop-stage small{left:4px;background:#ffffffb8}.shop-stage b{right:4px;background:#4b293bee;color:#fff4e7}
.shop-name{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;overflow-wrap:anywhere;font-size:14px;line-height:1.3;font-weight:700;margin:7px 8px 2px;min-height:2.6em}
.shop-tags{display:block;font-size:11px;color:var(--shop-muted);margin:0 8px 3px;white-space:nowrap;text-overflow:ellipsis;overflow:hidden}
.shop-foot{display:flex;align-items:flex-end;justify-content:space-between;gap:3px;flex-wrap:wrap;padding:3px 7px 7px}
.shop-price{display:inline-flex;flex-direction:column;font-variant-numeric:tabular-nums;line-height:1.15}
.shop-price strong{font-size:15px;color:#862c50}.shop-price del{font-size:10px;color:var(--shop-muted)}
html.dk .shop-price strong{color:#ffb6cc}
.shop-buy{min-height:35px;border:0;background:#682740;color:#fff6f1;font-weight:650;font-size:12px;border-radius:8px;padding:3px 9px}
.shop-front :disabled,.shop-drawer :disabled{cursor:default;opacity:.66}
.shop-front :focus-visible,.shop-drawer :focus-visible{outline:2px solid #c25a86;outline-offset:-2px}
.shop-bag,.shop-bench{border:1px solid var(--shop-line,#d9bdce);border-radius:13px;padding:12px;margin:12px 0;background:var(--shop-paper,#fff9f6)}
.shop-bag h3{font-size:16px;margin:0 0 8px}.shop-bag p,.shop-drawer p{font-size:14px;line-height:1.6}
.shop-bag .ops{display:flex;gap:7px}.shop-bag .btn{flex:1}
.shop-drawer{position:fixed;inset:auto 0 max(8px,env(safe-area-inset-bottom));margin:0 auto;max-width:400px;width:calc(100% - 16px);max-height:85vh;overflow:auto;border:1px solid var(--trim);border-radius:18px;padding:14px;background:var(--shop-paper);box-shadow:0 10px 40px #1d0e2c59}
.shop-drawer::backdrop{background:#170f22a8}.shop-dialog-head{margin-bottom:8px;color:var(--shop-muted);font-size:13px}
.shop-dialog-head button{font-size:20px;min-width:38px}.shop-drawer .shop-stage{border-radius:10px;height:92px}
.shop-drawer h3{margin:10px 0 4px;font-size:20px}.shop-meta,.shop-drawer label{display:block;font-size:12px;color:var(--shop-muted);margin:8px 0}
.shop-total{border-block:1px solid var(--shop-line);padding:8px 0;margin:8px 0;font-size:13px}
.shop-drawer .btn{width:100%;min-height:40px;margin-top:5px}
.item.shop-gacha{background:radial-gradient(ellipse at 95% 0,#775079,transparent 52%),linear-gradient(130deg,#271b36,#3f2849);color:#fff4f4}
.shop-gacha-head{color:#ffe9ce;justify-content:flex-start}.shop-gacha-head>span{font-size:32px}.shop-gacha-head h3,.shop-auction-head h3{font-size:20px;margin:0}.shop-gacha-head small,.shop-gacha-head b{font-size:12px}.shop-gacha-head b{margin-left:auto;border:1px solid #e4bca277;border-radius:12px;padding:4px 6px}
.item.shop-gacha .pity,.item.shop-gacha .linkbtn{color:#ffe0ec}.shop-progress{display:block;appearance:none;width:100%;height:6px;margin:5px 0 8px;overflow:hidden;border:0;border-radius:8px;background:#705970}
.shop-progress::-webkit-progress-bar{background:#705970}.shop-progress::-webkit-progress-value{background:linear-gradient(90deg,#c9739b,#ffcf88)}.shop-progress::-moz-progress-bar{background:#efb897}
.item.shop-bench{border-left:4px solid #aa80b6}.shop-auction-head{background:linear-gradient(120deg,#292026,#513b2a);border-color:#967042;margin-bottom:10px;color:#ffe7c6}
.shop-auction-head p{margin-top:5px;font-size:12px}.item.shop-auction{border-color:#bc9860}.shop-risk{font-size:12px;font-weight:650;color:#7a3219;background:#ffead6;border-radius:6px;padding:6px 8px;margin:6px 0}
.shop-auction .lr-auc-log{border-left:2px solid #b68d54;padding-left:8px}.shop-auction .lr-auc-log div{padding:4px 0}
@media(prefers-reduced-motion:no-preference){html:not(.no-anim) .tier-SSR .shop-stage:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(110deg,transparent 35%,#fff7 50%,transparent 65%);animation:shopGleam 6s ease-in-out infinite}}
@keyframes shopGleam{0%,65%{transform:translateX(-115%)}100%{transform:translateX(115%)}}
"""

PHONE_MAP_CSS = """
/* 东京交互地图 · 樱粉手绘（亮）/ 霓虹夜景（暗） */
.zmp-bar{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.zmp-bar .chip{min-height:32px}
.zmp-wrap{--sea1:#ffe6ee;--sea2:#ffcfdd;--land:#fffaf6;--land2:#fff1ee;--coast:#f2a9bf;--shoal:#ffeaf1;--ink:#4a2c3a;--muted:#a0768a;--road:#fff;--roadc:#f4cdd9;--rail:#ff5f8f;--pk:#ff5f8f;--gold:#e0a84a;--park:#dff1e2;--block:#fbe4e9;--chip:rgba(255,255,255,.93);--icA:#ff6f98;--icB:#ffd0dc;--icW:#fff;
position:relative;height:min(62vh,520px);touch-action:none;overflow:hidden;border-radius:18px;border:1px solid #ffd2df;background:var(--sea2);user-select:none;-webkit-user-select:none;box-shadow:inset 0 0 0 1px rgba(255,255,255,.6),0 6px 18px rgba(255,95,143,.14)}
.zmp-svg{width:100%;height:100%;display:block;cursor:grab}
.zmp-wrap.drag .zmp-svg{cursor:grabbing}
.zmp-svg text{font-family:inherit}
.zmp-sea{fill:url(#zmpSeaL)}
.zmp-seatex{opacity:.55}
.zmp-wpat{fill:none;stroke:#fff;stroke-width:1.2;stroke-opacity:.7}
.zmp-wave{fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;opacity:.85}
.zmp-boat .ic-a{fill:#fff}.zmp-boat .ic-b{fill:#ffb3c8}
.zmp-shoal{fill:none;stroke:var(--shoal);stroke-width:26;stroke-linejoin:round}
.zmp-land{fill:var(--land);stroke:var(--coast);stroke-width:2.5;stroke-linejoin:round;filter:url(#zmpShadow)}
.zmp-park{fill:var(--park);opacity:.9}
.zmp-river{fill:none;stroke:var(--sea2);stroke-width:7;stroke-linecap:round}
.zmp-contour{fill:none;stroke:#8fcaa2;stroke-width:1.4;stroke-opacity:.75}
.zmp-road-c{fill:none;stroke:var(--roadc);stroke-width:9;stroke-linecap:round}
.zmp-road{fill:none;stroke:var(--road);stroke-width:5;stroke-linecap:round}
.zmp-rail-c{fill:none;stroke:#fff;stroke-width:5;opacity:.8}
.zmp-rail{fill:none;stroke:var(--rail);stroke-width:2.2;stroke-dasharray:9 6;stroke-opacity:.7;stroke-linecap:round}
.zmp-train rect{fill:var(--pk);stroke:#fff;stroke-width:1.6}
.zmp-bridge-c{stroke:var(--coast);stroke-width:11;stroke-linecap:round}
.zmp-bridge{stroke:#fff;stroke-width:5;stroke-linecap:round;stroke-dasharray:2 3}
.zmp-elev-glow{stroke:var(--gold);stroke-width:8;opacity:.18}
.zmp-elev{stroke:var(--gold);stroke-width:2.4;stroke-dasharray:4 4}
.zmp-vig{pointer-events:none;opacity:.35}
.zmp-ic .ic-a{fill:var(--icA)}.zmp-ic .ic-b{fill:var(--icB)}.zmp-ic .ic-w{fill:var(--icW);stroke:var(--icW);stroke-linecap:round;stroke-linejoin:round}.zmp-ic path.ic-w{fill:none}
.zmp-ic .ic-glow{fill:var(--gold);opacity:.55}
.zmp-ic{pointer-events:none;filter:url(#zmpShadow)}
.zmp-ic.mini .ic-a{fill:#ff8a5c}
.zmp-area{cursor:pointer}
.zmp-area .zmp-afill{fill:var(--ac);fill-opacity:.16;stroke:var(--ac);stroke-width:2;stroke-opacity:.75;stroke-dasharray:6 4;transition:fill-opacity .2s}
.zmp-area .zmp-aglow{fill:none;stroke:var(--ac);stroke-width:10;stroke-opacity:0;transition:stroke-opacity .2s}
.zmp-area.on .zmp-afill{fill-opacity:.28;stroke-dasharray:none;stroke-width:2.6}
.zmp-area.on .zmp-aglow{stroke-opacity:.22}
.zmp-area .ic-a{fill:var(--ac)}
.zmp-alabel{pointer-events:none}
.zmp-alabel rect{fill:var(--chip);stroke:var(--ac);stroke-width:1.2;filter:url(#zmpShadow)}
.zmp-alabel .zmp-adot{fill:var(--ac)}
.zmp-alabel text{font-size:11.5px;font-weight:800;fill:var(--ink);letter-spacing:.5px}
.zmp-lm{font-size:10px;font-weight:700;fill:var(--muted);paint-order:stroke;stroke:var(--land);stroke-width:3px;pointer-events:none}
.zmp-lmdot{fill:var(--muted)}
.zmp-sub{cursor:pointer}
.zmp-hit{fill:transparent}
.zmp-sdot{fill:#fff;stroke:var(--pk);stroke-width:2.2}
.zmp-slabel{font-size:10px;font-weight:700;fill:var(--ink);paint-order:stroke;stroke:var(--land);stroke-width:3px}
.zmp-av{cursor:pointer}
.zmp-av .zmp-halo{fill:#fff;filter:url(#zmpShadow)}
.zmp-av .zmp-ring{fill:none;stroke:#fff;stroke-width:1.6}
.zmp-av.t-gray .zmp-halo{fill:#b9b3b6}.zmp-av.t-silver .zmp-halo{fill:#cfd8e3}.zmp-av.t-gold .zmp-halo{fill:#f0c35a}.zmp-av.t-four .zmp-halo{fill:#c08bf0}.zmp-av.t-pure .zmp-halo{fill:#e85a4f}
.zmp-av.focus .zmp-halo{fill:var(--pk)}
.zmp-av .zmp-init{font-size:11px;font-weight:800;fill:#fff;pointer-events:none}
.zmp-ghost{fill:#c8b4bd}
.zmp-av.unk .zmp-halo{fill:#efe4e8}
.zmp-ntag rect{fill:var(--chip);stroke:var(--coast);stroke-width:.8}
.zmp-ntag text{font-size:8.5px;font-weight:700;fill:var(--ink)}
.zmp-bub{cursor:pointer;filter:url(#zmpShadow)}
.zmp-bub rect{fill:var(--pk);stroke:#fff;stroke-width:2}
.zmp-bub text{font-size:11px;font-weight:800;fill:#fff}
.zmp-bubic{fill:#fff}
.zmp-mk{cursor:pointer}
.zmp-pin{fill:var(--pk);stroke:#fff;stroke-width:1.8;filter:url(#zmpShadow)}
.zmp-pinin{fill:#fff}
.zmp-pinsh{fill:#5a1a33;opacity:.2}
.zmp-mk.sched .zmp-pin{fill:#6c8cff}.zmp-mk.bounty .zmp-pin{fill:#ff8a3d}.zmp-mk.house .zmp-pin{fill:#3dbd7d}
.zmp-mk.sale .zmp-pin{fill:#fff;stroke:#3dbd7d;stroke-dasharray:3 2}.zmp-mk.sale .zmp-pinin{fill:#f1fbf5}.zmp-mk.sale text{opacity:.75}
.zmp-emo{font-size:11px}
.zmp-route-c{fill:none;stroke:#fff;stroke-width:8;stroke-linecap:round;opacity:.9}
.zmp-route{fill:none;stroke:var(--pk);stroke-width:4;stroke-dasharray:10 7;stroke-linecap:round;animation:zmpDash 1.2s linear infinite}
.zmp-dest{fill:none;stroke:var(--pk);stroke-width:3}
.zmp-medot{fill:#ff3d7f;stroke:#fff;stroke-width:2.5}
.zmp-mehalo{fill:#fff;opacity:.8}
.zmp-pulse{fill:#ff5f8f;opacity:.35;transform-box:fill-box;transform-origin:center;animation:zmpPulse 2s ease-out infinite}
.zmp-pulse.p2{animation-delay:1s}
.zmp-metag rect,.zmp-metag path{fill:#ff3d7f}
.zmp-metag text{font-size:9.5px;font-weight:800;fill:#fff}
.zmp-zoom{position:absolute;right:8px;bottom:8px;display:flex;flex-direction:column;gap:6px}
.zmp-zoom button{width:34px;height:34px;border-radius:12px;border:1px solid #ffd2df;background:rgba(255,255,255,.92);color:#ff5f8f;font-size:17px;font-weight:800;cursor:pointer;box-shadow:0 2px 8px rgba(255,95,143,.18)}
.zmp-legend{position:absolute;left:8px;top:8px;font-size:10.5px;font-weight:700;background:rgba(255,255,255,.9);border:1px solid #ffd2df;border-radius:12px;padding:4px 10px;color:#7a4a5e;pointer-events:none;box-shadow:0 2px 8px rgba(255,95,143,.12)}
.zmp-compass{position:absolute;right:10px;top:8px;width:34px;height:34px;pointer-events:none;opacity:.92}
.zmp-compass circle{fill:rgba(255,255,255,.88);stroke:#f2a9bf}.zmp-compass .cn{fill:#ff5f8f}.zmp-compass .cs{fill:#d8c3cb}
.zmp-panel{margin-top:10px}
.zmp-panel .zmp-hd{display:flex;align-items:center;gap:8px;margin-bottom:6px}
.zmp-panel .zmp-hd b{font-size:15px;color:#3a2a33;flex:1}
.zmp-avs{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0}
.zmp-avs button{display:flex;flex-direction:column;align-items:center;gap:2px;width:56px;border:0;background:none;font:inherit;font-size:10.5px;color:#7a4a5e;cursor:pointer;padding:0}
.zmp-avs .av{width:40px;height:40px;font-size:16px}
.zmp-avs button.unk .av{filter:grayscale(1) brightness(.85)}
.zmp-avs button span{max-width:56px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.zmp-eta{display:grid;gap:6px;margin:6px 0}
.zmp-eta button{display:flex;align-items:center;gap:8px;border:1px solid #ffd2df;background:#fff;border-radius:12px;padding:8px 10px;font:inherit;font-size:12.5px;color:#3a2a33;cursor:pointer;min-height:40px;text-align:left}
.zmp-eta button b{flex:1}
.zmp-eta button small{color:#9b6a7e}
.zmp-eta button.on{border-color:#ff5f8f;background:#fff0f5}
.zmp-eta button:disabled{opacity:.5;cursor:not-allowed}
.zmp-list .rowi{display:flex;align-items:center;gap:8px;padding:6px 0;font-size:12.5px}
.zmp-list .rowi span{flex:1;min-width:0}
@keyframes zmpPulse{0%{transform:scale(.5);opacity:.5}100%{transform:scale(1.7);opacity:0}}
@keyframes zmpDash{to{stroke-dashoffset:-34}}
@keyframes zmpFlow{to{stroke-dashoffset:-60}}
@keyframes zmpTwinkle{0%,100%{opacity:.25}50%{opacity:.9}}
html.no-anim .zmp-pulse,html.no-anim .zmp-route,html.no-anim .zmp-rail{animation:none}
html.no-anim .zmp-train,html.no-anim .zmp-boat{display:none}
html.dk .zmp-wrap{--sea1:#171226;--sea2:#0d0a18;--land:#2a2024;--land2:#2b2124;--coast:#d9b36a;--shoal:#2a1d22;--ink:#f6e7ee;--muted:#c9a7b5;--road:#3a2c31;--roadc:#16100f;--rail:#ef8eab;--pk:#ef8eab;--gold:#e8c27a;--park:#1f2a22;--block:#ef8eab;--chip:rgba(30,22,26,.92);--icA:#ef8eab;--icB:#4a3038;--icW:#ffe9f1;background:#0d0a18;border-color:#693f4d;box-shadow:inset 0 0 0 1px rgba(217,179,106,.18),0 6px 18px rgba(0,0,0,.4)}
html.dk .zmp-sea{fill:url(#zmpSeaD)}
html.dk .zmp-seatex{opacity:.18}
html.dk .zmp-wave{stroke:#d9b36a;opacity:.25}
html.dk .zmp-boat .ic-a{fill:#3b2e36}html.dk .zmp-boat .ic-b{fill:#e8c27a}
html.dk .zmp-land{stroke-opacity:.7;filter:none}
html.dk .zmp-contour{stroke:#5f8a6c}
html.dk .zmp-river{stroke:#3a5fa8;stroke-opacity:.55;filter:url(#zmpNeon)}
html.dk .zmp-compass circle{fill:rgba(30,22,26,.85);stroke:#d9b36a}html.dk .zmp-compass .cn{fill:#d9b36a}html.dk .zmp-compass .cs{fill:#5a4650}
html.dk .zmp-rail{filter:url(#zmpNeon);stroke-opacity:.9;animation:zmpFlow 3s linear infinite}
html.dk .zmp-rail-c{stroke:#000;opacity:.4}
html.dk .zmp-train rect{fill:#ffe9f1;stroke:#ef8eab;filter:url(#zmpNeon)}
html.dk .zmp-bridge{stroke:#e8c27a}
html.dk .zmp-elev-glow{opacity:.35}html.dk .zmp-elev{filter:url(#zmpNeon)}
html.dk .zmp-vig{opacity:.8}
html.dk .zmp-area .zmp-afill{fill-opacity:.12;stroke-dasharray:none;filter:url(#zmpNeon)}
html.dk .zmp-area.on .zmp-afill{fill-opacity:.24}
html.dk .zmp-area.on .zmp-aglow{stroke-opacity:.35}
html.dk .zmp-ic{filter:url(#zmpNeon)}
html.dk .zmp-alabel rect{filter:none}
html.dk .zmp-sdot{fill:#2b2224;stroke:#ef8eab}
html.dk .zmp-av .zmp-halo{filter:url(#zmpNeon)}
html.dk .zmp-av.unk .zmp-halo{fill:#3b2e36}
html.dk .zmp-ghost{fill:#5a4650}
html.dk .zmp-bub{filter:url(#zmpNeon)}
html.dk .zmp-bub rect{fill:#c94f78;stroke:#ffd9e6}
html.dk .zmp-pinin{fill:#2b2224}html.dk .zmp-pin{stroke:#1d1619}
html.dk .zmp-mk.sale .zmp-pin{fill:#2b2224}html.dk .zmp-mk.sale .zmp-pinin{fill:#2b2224}
html.dk .zmp-route-c{stroke:#000;opacity:.5}
html.dk .zmp-route{filter:url(#zmpNeon)}
html.dk .zmp-medot{stroke:#1d1619}html.dk .zmp-mehalo{fill:#1d1619}
html.dk .zmp-zoom button{background:rgba(43,34,36,.92);border-color:#693f4d;color:#ef8eab;box-shadow:0 2px 8px rgba(0,0,0,.4)}
html.dk .zmp-legend{background:rgba(30,22,26,.9);border-color:#693f4d;color:#e6cfd9}
html.dk .zmp-panel .zmp-hd b{color:#f3e5ec}
html.dk .zmp-avs button{color:#c4a3b0}
html.dk .zmp-eta button{background:#3b2e36;border-color:#693f4d;color:#eee7eb}
html.dk .zmp-eta button small{color:#c4a3b0}
html.dk .zmp-eta button.on{border-color:#ef8eab;background:#50303a}

/* 东京湾插画版 */
.body:has(.zmp-wrap){container-type:inline-size}
.zmp-wrap{height:clamp(106cqw,min(62vh,520px),148cqw);isolation:isolate;background:#acd4dc;--plaque:#fffaf1f5;--edge:#fff;--text:#223a50;--pop:#da485e;--badge:#21384e;--btext:#fffcf4}
html.dk .zmp-wrap:not([data-light=day]),.zmp-wrap[data-light=night]{--plaque:#101e39f5;--edge:#dab788;--text:#fff1d6;--pop:#ee7389;--badge:#e6c088;--btext:#202642}
.zmp-art,.zmp-express,.zmp-ferry,.zmp-route,.zmp-route-c,.zmp-dest,.zmp-me,.zmp-lead{pointer-events:none}
.zmp-art.night,html.dk .zmp-art.day,html.no-anim :is(.zmp-express,.zmp-ferry),.zmp-metag{display:none}
html.dk .zmp-art.night{display:inline}
#zmpWrap[data-light=day] .zmp-art.day,#zmpWrap[data-light=night] .zmp-art.night{display:inline}
#zmpWrap[data-light=day] .zmp-art.night,#zmpWrap[data-light=night] .zmp-art.day{display:none}
.zmp-wrap.scenic .zmp-svg > :not(.zmp-art,.zmp-sketch,defs),.zmp-wrap.scenic :is(.zmp-legend,.zmp-compass){display:none}
.zmp-sketch{pointer-events:none}
.zmp-art:not(.loaded),.zmp-stamp:not(.loaded){opacity:0}
.zmp-art[data-detail]{transition:opacity .18s ease-out}
html.no-anim .zmp-art[data-detail]{transition:none}
.zmp-svg:has(.zmp-art.day.loaded):has(.zmp-art.night.loaded) .zmp-sketch{display:none}
.zmp-stamp{width:42px;height:42px;object-fit:contain;vertical-align:middle}
.zmp-region{fill:transparent;cursor:pointer}
.zmp-plaque,.zmp-spot{cursor:pointer;filter:drop-shadow(0 1.5px 2px #0a173a80)}
.zmp-plaque text,.zmp-spot text{font-weight:800;font-size:12px;fill:var(--text);letter-spacing:.3px;pointer-events:none}
.zmp-tag-bg,.zmp-home rect{fill:var(--plaque);stroke:var(--edge);stroke-width:1}
.zmp-plaque.here .zmp-tag-bg,.zmp-plaque:hover .zmp-tag-bg,.zmp-spot:hover .zmp-tag-bg{stroke:var(--pop);stroke-width:2}
.zmp-home path{fill:none;stroke:var(--text);stroke-linecap:round;stroke-linejoin:round;stroke-width:1.6}
.zmp-home.house rect{fill:#0c826e}.zmp-home.house path{stroke:white}
.zmp-count{fill:var(--badge)}.zmp-plaque text.zmp-count-t{fill:var(--btext);font-size:10.5px;letter-spacing:0}
.zmp-spot text{font-size:11.5px}
.zmp-place{fill:var(--text);font-size:11px;font-weight:800;stroke:var(--plaque);stroke-width:3.5px;paint-order:stroke;pointer-events:none}
.zmp-lead{stroke:#fff;stroke-width:1.3;filter:drop-shadow(0 1px 1px #15293d);vector-effect:non-scaling-stroke}
.zmp-pearl{fill:var(--pop);stroke:white;stroke-width:1.7}
.zmp-route-c,.zmp-route{vector-effect:non-scaling-stroke}
.zmp-route-c{stroke-width:6}.zmp-route{stroke-width:3;stroke-dasharray:7 5;stroke:#f12d63}
html.dk .zmp-route{stroke:#ffe38c;filter:none}
.zmp-mk .zmp-emo{font-size:12px}
.zmp-me .zmp-medot,html.dk .zmp-me .zmp-medot{fill:#f3335e;stroke:#fff;stroke-width:3}
.zmp-me .zmp-mehalo{fill:#c91f58;opacity:.5}
.zmp-svg .zmp-av.unk .zmp-ghost{fill:var(--badge)}.zmp-av.unk .zmp-init{fill:var(--btext)}
.zmp-symbol{filter:drop-shadow(0 1px 2px #15325577)}
.zmp-token{fill:#155b68;stroke:white;stroke-width:1.5}
.sched .zmp-token{fill:#4a58be}.bounty .zmp-token{fill:#d5531b}.sale .zmp-token{fill:#516480}
.zmp-bar{flex-wrap:nowrap;justify-content:space-between;gap:6px}
.zmp-bar [role=group]{display:flex;align-items:center;padding:2px;border-radius:10px;background:#8a718418;gap:1px}
.zmp-bar .chip,html.dk .zmp-bar .chip{border:0;min-width:0;min-height:31px;border-radius:8px;padding:0 clamp(4px,1.9cqw,8px);font-size:12px;font-weight:600;color:#655467;background:transparent;box-shadow:none;white-space:nowrap}
html.dk .zmp-bar .chip{color:#edd8dc}
.zmp-bar [data-zf].on{background:#30465e;color:#fff}
html.dk .zmp-bar [data-zf].on{background:#f6e5c6;color:#26304a}
.zmp-bar [data-zl].on,html.dk .zmp-bar [data-zl].on{background:#fff;color:#30465e;box-shadow:0 1px 3px #34223118}
html.dk .zmp-bar [data-zl].on{color:#fae7cc;background:#414158}
.zmp-bar [data-zl]:not(.on){opacity:.65;text-decoration:line-through}
@container (max-width:312px){.zmp-bar .chip,html.dk .zmp-bar .chip{font-size:11px;padding:0 4px}}
@container (max-width:252px){.zmp-bar{flex-wrap:wrap}}
.zmp-wrap .zmp-legend,html.dk .zmp-wrap .zmp-legend,#zmpScenic,.zmp-wrap .zmp-zoom button,html.dk .zmp-wrap .zmp-zoom button{background:var(--plaque);color:var(--text);border:1px solid var(--edge);box-shadow:0 2px 10px #10234538;font-weight:700;border-radius:10px}
.zmp-wrap .zmp-legend{display:flex;align-items:center;gap:7px;height:36px;font-size:13px}
.zmp-legend .zmp-stamp{width:32px;height:32px;margin-left:-6px}
.zmp-tokyo{font:900 17px/1 'Yu Mincho','SimSun',serif;letter-spacing:.12em}
.zmp-year{font:700 11px/1.2 Georgia,serif;letter-spacing:.12em;border-left:1px solid;padding-left:7px}
#zmpScenic{position:absolute;bottom:10px;left:10px;min-height:36px;padding:0 12px;font-size:12px;cursor:pointer}
.zmp-wrap .zmp-zoom{bottom:10px;right:10px;gap:5px}
.zmp-wrap .zmp-zoom button{height:36px;width:36px}
.zmp-compass circle{stroke:var(--edge);fill:var(--plaque)}.zmp-compass .cs{fill:var(--text)}
@media(prefers-reduced-motion:reduce){.zmp-ferry,.zmp-express,.zmp-pulse{display:none}.zmp-route{animation:none}}
"""

PHONE_CHAT_CSS = """
.msg-col { min-width: 0; max-width: 82%; }
.msg-col .bb { max-width: none; width: fit-content; }
.smrow.me .bb { margin-left: auto; }
.msgs .bb { white-space: pre-line; }
.msg-actions, .msg-editor-ops { display: flex; align-items: center; gap: 8px; }
.smrow.me .msg-actions, .msg-editor-ops { justify-content: flex-end; }
.msg-actions button {
  min-width: 44px; min-height: 30px; padding: 2px 6px; border: 0;
  background: transparent; color: #843654; font: inherit; font-size: 12px; cursor: pointer;
}
.dk .msg-actions button { color: #ffb7d0; }
.msg-actions button:disabled { opacity: .7; cursor: wait; }
@media (pointer: coarse) { .msg-actions button, .msg-editor button { min-height: 44px; } }
.msg-editor {
  margin: auto; width: min(340px, calc(100% - 28px)); max-height: 90%;
  padding: 16px; border: 1px solid #e5b8ca; border-radius: 16px; background: #fff8fb; color: #442532;
}
.msg-editor::backdrop { background: rgba(24, 12, 19, .52); }
.msg-editor label { display: block; margin-bottom: 8px; font-weight: 700; }
.msg-editor textarea {
  width: 100%; padding: 8px; border: 1px solid #ac7e90; border-radius: 8px;
  font: inherit; font-size: 16px; color: inherit; background: transparent; resize: vertical;
}
.msg-error { color: #98243f; font-size: 13px; }
.msg-editor-ops { margin-top: 8px; }
.dk .msg-editor { background: #32272d; color: #fff1f6; border-color: #79586b; }
.dk .msg-error { color: #ffb8c8; }
"""

PHONE_CALENDAR_CSS = """
.cal-month, .cal-appointments, .cal-all, .cal-chronicle, .home-cal {
  --cal-text: #422531;
  --cal-muted: #764052;
  --cal-accent: #aa2e59;
  --cal-cell: #fff7fa;
  --cal-selected: #fce0eb;
  --cal-border: #f1cbd8;
  --cal-warn: #9f2826;
  --cal-warn-bg: #fff1ed;
  --cal-gold: #835000;
  --cal-btn-bg: #fae5ee;
  --cal-primary: #a82956;
  --cal-primary-text: #fff;
}
.dk .cal-month, .dk .cal-appointments, .dk .cal-all, .dk .cal-chronicle, .dk .home-cal {
  --cal-text: #fff1de;
  --cal-muted: #e4c7a0;
  --cal-accent: #ffcf82;
  --cal-cell: #2b2228;
  --cal-selected: #493526;
  --cal-border: #6b4555;
  --cal-warn: #ffc1ac;
  --cal-warn-bg: #3d2425;
  --cal-gold: #ffda98;
  --cal-btn-bg: #4a2f3b;
  --cal-primary: #f7a9c1;
  --cal-primary-text: #351224;
}
:is(.cal-month, .cal-appointments, .cal-all, .cal-chronicle, .home-cal) .btn.sub {
  color: var(--cal-text); background: var(--cal-btn-bg); border: 1px solid var(--cal-border);
}
:is(.cal-month, .cal-appointments, .cal-all, .cal-chronicle) .btn.main {
  color: var(--cal-primary-text); background: var(--cal-primary);
}
.cal-toolbar { display: flex; align-items: center; gap: 6px; margin-bottom: 8px; }
.cal-toolbar h4 { flex: 1; margin: 0; color: var(--cal-text); }
.cal-month .cal-toolbar h4 { text-align: center; font-size: 15px; }
.cal-toolbar .btn { min-height: 38px; white-space: nowrap; }
.cal-month .cal-toolbar .btn[aria-label] { min-width: 36px; padding: 0 6px; font-size: 22px; line-height: 1; }
.cal-toolbar .btn:disabled { opacity: .5; cursor: default; }
.cal-grid { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 3px; }
.cal-week { margin-bottom: 4px; color: var(--cal-muted); text-align: center; font-size: 11px; }
.cal-day {
  position: relative; display: grid; grid-template-rows: 22px 12px 12px; align-items: center; justify-items: center;
  min-height: 54px; min-width: 0; padding: 3px 1px; border: 1px solid transparent; border-radius: 9px;
  background: var(--cal-cell); color: var(--cal-text); font: inherit; cursor: pointer;
}
.cal-day[aria-pressed="true"] { background: var(--cal-selected); border-color: var(--cal-accent); }
.cal-day:focus-visible, .cal-toolbar .btn:focus-visible, .cal-all summary:focus-visible {
  outline: 2px solid var(--cal-accent); outline-offset: 2px;
}
.cal-num { min-width: 22px; line-height: 22px; border-radius: 50%; font-size: 13px; font-weight: 700; }
.cal-day[aria-current="date"] .cal-num { background: var(--cal-accent); color: #fff; }
.dk .cal-day[aria-current="date"] .cal-num { color: #26170d; }
.cal-holiday {
  display: block; width: 100%; height: 12px; overflow: hidden; text-overflow: ellipsis;
  white-space: nowrap; color: var(--cal-accent); font-size: 10px; line-height: 12px;
}
.cal-day.cal-conflict { border-color: var(--cal-warn); background: var(--cal-warn-bg); }
.cal-corner { position: absolute; right: 2px; top: 1px; font-size: 8px; line-height: 1; }
.cal-markers { display: flex; align-items: center; justify-content: center; gap: 1px; font-size: 9px; line-height: 12px; min-width: 0; }
.cal-dot { display: inline-block; width: 5px; height: 5px; border-radius: 50%; background: var(--cal-dot-color, var(--cal-accent)); }
.cal-festivals { margin: 0 0 8px; color: var(--cal-accent); font-size: 13px; font-weight: 700; }
.cal-form { display: grid; gap: 8px; margin-bottom: 8px; }
.cal-form label { display: grid; gap: 4px; color: var(--cal-text); font-size: 12px; }
.cal-form input, .cal-form select { width: 100%; min-width: 0; min-height: 36px; color-scheme: light; }
.dk .cal-form input, .dk .cal-form select { color-scheme: dark; }
.cal-form select { color: var(--cal-text); background: var(--cal-cell); padding: 4px 8px; border: 1px solid var(--cal-border); border-radius: 8px; }
.cal-wrap, .cal-actions, .cal-chips, .cal-fest-ops { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.cal-actions .btn, .cal-panel .btn, .cal-chips .chip { min-height: 32px; }
.cal-all summary, .cal-chronicle summary, .cal-bday-unk summary { color: var(--cal-text); font-size: 13px; font-weight: 700; cursor: pointer; }
.cal-chronicle summary:focus-visible, .cal-bday-unk summary:focus-visible, .cal-suggest-row:focus-visible {
  outline: 2px solid var(--cal-accent); outline-offset: 2px;
}
.cal-panel, .cal-sign, .home-cal { border-radius: 12px; padding: 8px; margin-bottom: 8px; }
.cal-panel, .cal-sign { border: 1px solid var(--cal-border); color: var(--cal-text); background: var(--cal-cell); }
.cal-panel h4 { margin: 0 0 5px; color: var(--cal-text); }
.cal-panel p, .cal-panel small, .cal-person small, .cal-bday-unk p { color: var(--cal-muted); line-height: 1.4; font-size: 12px; overflow-wrap: anywhere; }
.cal-panel p { margin: 4px 0 6px; }
.cal-panel > div + div { margin-top: 6px; }
.cal-panel.cal-warning, .calit.cal-overdue { border: 1px solid var(--cal-warn); background: var(--cal-warn-bg); color: var(--cal-warn); }
.cal-warning h4 { color: var(--cal-warn); }
.cal-panel .cal-person, .cal-chronicle .cal-person { margin: 6px 0; }
.cal-bday { border-color: var(--cal-gold); }
.cal-gift-note { color: #835000; font-size: 12px; font-weight: 700; margin-bottom: 8px; }
.dk .cal-gift-note { color: #ffda98; }
.cal-bday-unk, .cal-fest-ops { margin: 6px 0 8px; }
.cal-person { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; min-width: 0; overflow-wrap: anywhere; }
.cal-person .cal-actions { margin-inline-start: auto; }
.cal-person small { display: block; }
.calit { display: grid; grid-template-columns: minmax(0, 1fr); gap: 6px; padding: 8px 4px; }
.calit.cal-overdue { border-radius: 9px; margin: 5px 0; padding: 8px; }
.calit .cal-actions { justify-content: flex-end; }
.cal-avatar { display: inline-flex; flex-shrink: 0; }
.cal-avatar .av { width: 32px; height: 32px; font-size: 12px; }
.cal-suggest-row .cal-avatar .av { width: 24px; height: 24px; font-size: 10px; }
.cal-edit { padding: 8px; border: 1px dashed var(--cal-border); border-radius: 9px; }
.cal-badge { display: inline-block; padding: 2px 5px; border-radius: 8px; color: #89304d; background: #fce5ee; font-size: 10px; font-weight: 700; }
.dk .cal-badge { color: #ffd5d9; background: #563142; }
.cal-overdue .cal-badge { color: #992d27; background: #ffe2d8; }
.dk .cal-overdue .cal-badge { color: #ffd2be; background: #5b3031; }
.cal-suggest { display: grid; border: 1px solid var(--cal-border); border-radius: 9px; background: var(--cal-cell); }
.cal-suggest[hidden] { display: none; }
.cal-suggest-row { display: flex; gap: 8px; align-items: center; width: 100%; min-height: 40px; padding: 5px 8px; border: 0; background: transparent; color: var(--cal-text); text-align: left; cursor: pointer; }
.cal-suggest-row + .cal-suggest-row { border-top: 1px solid var(--cal-border); }
.cal-suggest-row small { display: block; color: var(--cal-muted); font-size: 11px; }
.cal-guests { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 3px 8px; max-height: 165px; overflow: auto; border: 1px solid var(--cal-border); padding: 5px 8px; border-radius: 9px; color: var(--cal-text); font-size: 12px; }
.cal-form .cal-guests label { display: flex; align-items: center; min-height: 33px; }
.cal-form .cal-guests input { width: 15px; min-height: 0; flex-shrink: 0; accent-color: var(--cal-accent); }
.cal-sign { display: flex; align-items: center; justify-content: space-between; gap: 6px; font-size: 12px; color: var(--cal-gold); }
.cal-sign .btn { min-height: 32px; flex-shrink: 0; }
.cal-payday { width: 100%; margin-bottom: 6px; white-space: normal; }
.home-cal { display: grid; gap: 4px; padding: 0; }
.home-cal .btn { min-width: 0; }
.home-cal #homeCalOutlook { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

/* ===== 龙脉悬赏委托（正经赚钱任务板） ===== */
.bops { margin-left: auto; display: flex; gap: 5px; align-items: center; }
.bops .btn.sm { min-height: 28px; padding: 0 9px; font-size: 11.5px; }
.bactive {
  background: linear-gradient(135deg, #f5f9ff, #fffaf0);
  border: 1.5px solid #4a78c2;
  border-radius: 16px; padding: 11px 12px; margin-bottom: 10px;
  box-shadow: 0 4px 12px rgba(42, 82, 152, .10);
}
.dk .bactive {
  background: linear-gradient(135deg, #222b3a, #322b22);
  border-color: #6b9be2;
  box-shadow: 0 4px 14px rgba(0, 0, 0, .28);
}
.bcard {
  background: #fff; border: 1px solid #d9e4f2; border-left: 3.5px solid #4a78c2;
  border-radius: 14px; padding: 10px 11px; margin-bottom: 8px;
}
.bcard.rk-S { border-left-color: #d4941e; background: linear-gradient(135deg, #fff, #fffaf0); }
.bcard.rk-A { border-left-color: #8a4fd0; }
.bcard.rk-B { border-left-color: #3a7ac8; }
.bcard.rk-C { border-left-color: #3b9972; }
.dk .bcard { background: #2d2b35; border-color: #495266; }
.dk .bcard.rk-S { background: linear-gradient(135deg, #332e27, #2b2732); border-left-color: #f0b94b; }
.bhd { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; margin-bottom: 5px; }
.brank {
  font-size: 10.5px; font-weight: 800; border-radius: 6px; padding: 1px 6px; color: #fff; letter-spacing: .3px;
}
.brank.C { background: #3b9972; }
.brank.B { background: #3a7ac8; }
.brank.A { background: #8a4fd0; }
.brank.S { background: linear-gradient(135deg, #d4941e, #b85d19); }
.bcat {
  font-size: 10.5px; font-weight: 600; border-radius: 6px; padding: 1px 6px;
  background: #edf3fc; color: #2f5b9e;
}
.dk .bcat { background: #2c3b52; color: #a7ccf8; }
.bsrc {
  font-size: 10px; font-weight: 700; border-radius: 6px; padding: 1px 6px;
  background: #fff3da; color: #9c6508;
}
.dk .bsrc { background: #4a3a1e; color: #ffd98a; }
.bpay {
  margin-left: auto; font-size: 12px; font-weight: 800; color: #1d7f55; white-space: nowrap;
}
.bpay small { font-weight: 600; color: #5b789c; font-size: 10.5px; margin-left: 4px; }
.dk .bpay { color: #5de0a4; }
.dk .bpay small { color: #9fb8d8; }
.bttl { font-size: 14px; font-weight: 700; color: #243247; line-height: 1.35; }
.dk .bttl { color: #f2f5fa; }
.bmeta {
  display: flex; flex-wrap: wrap; gap: 4px 10px; font-size: 11.5px; color: #5b6e87; margin-top: 3px;
}
.dk .bmeta { color: #b2c2d9; }
.bdesc {
  font-size: 12px; color: #465468; background: #f5f8fc; border-radius: 9px;
  padding: 6px 8px; margin-top: 6px; line-height: 1.5;
}
.dk .bdesc { background: rgba(255, 255, 255, .05); color: #d6dfec; }
.bft { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
.bft .btn { min-height: 33px; font-size: 12px; padding: 0 10px; }
.bft .btn.bmain {
  flex: 1; background: linear-gradient(135deg, #3a7ac8, #27589c); color: #fff;
}
.dk .bft .btn.bmain { background: linear-gradient(135deg, #4b8ce0, #3468b0); color: #fff; }
.bft .btn.bmain:disabled { opacity: .55; cursor: not-allowed; }
.bft .btn.bwarn { background: #fff0ec; color: #c0392b; border: 1px solid #f5c6be; }
.dk .bft .btn.bwarn { background: #4a2626; color: #ffaba2; border-color: #7d3c3a; }

/* ===== 聊天 · 群聊锁态 & 私聊时间戳 ===== */
.grp-div {
  font-size: 11.5px; font-weight: 700; color: #a07a8a;
  margin: 12px 2px 6px; padding-top: 8px;
  border-top: 1px dashed #f0cad7; display: flex; align-items: center; gap: 5px;
}
.dk .grp-div { color: #c4a3b0; border-top-color: #693f4d; }
.th.locked {
  opacity: .62; border-style: dashed; background: #fff9fb;
}
.dk .th.locked { background: #31262d; border-color: #5c3a47; }
.th .dm-r {
  flex: none; display: flex; flex-direction: column; align-items: flex-end; gap: 3px;
}
.th .dm-t { font-size: 10px; color: #b48a9b; white-space: nowrap; }
.dk .th .dm-t { color: #bea4af; }

/* ===== 她们 · 羁绊养成看板 & 2列立绘卡片墙 ===== */
.bond-dash {
  display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px;
  margin-bottom: 8px;
}
.bd-kpi {
  border: 1px solid #ffe0ea; background: #fff; border-radius: 12px;
  padding: 7px 4px; text-align: center; cursor: pointer; font: inherit;
  display: flex; flex-direction: column; align-items: center; gap: 1px;
  transition: transform .1s, border-color .15s;
}
.bd-kpi:active { transform: scale(.96); }
.bd-kpi b { font-size: 14.5px; font-weight: 800; color: #d4547f; line-height: 1.2; }
.bd-kpi span { font-size: 10px; color: #9a7a88; white-space: nowrap; }
.bd-kpi.on { border-color: #ff5f8f; background: #fff0f5; }
.bd-kpi.hot {
  border-color: #ff5f8f;
  background: linear-gradient(135deg, #fff0f6, #fff8e6);
  box-shadow: 0 2px 8px rgba(255, 95, 143, .16);
}
.bd-kpi.hot b { color: #e0245e; }
.dk .bd-kpi { background: #3b2e36; border-color: #693f4d; }
.dk .bd-kpi b { color: #ef8eab; }
.dk .bd-kpi span { color: #c4a3b0; }
.dk .bd-kpi.on { border-color: #ff8fb1; background: #50303a; }
.dk .bd-kpi.hot {
  border-color: #ff8fb1;
  background: linear-gradient(135deg, #52293b, #4a3a24);
}
.dk .bd-kpi.hot b { color: #ffd480; }

.her-areas {
  display: flex; flex-wrap: wrap; gap: 5px; margin: 0 0 9px;
}
.her-areas .chip {
  min-height: 27px; font-size: 11.5px; padding: 2px 9px; border-radius: 12px;
}

.her-grid {
  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9px;
}
.hcard {
  position: relative; background: #fff; border: 1.5px solid #ffe0ea;
  border-radius: 16px; overflow: hidden; cursor: pointer;
  display: flex; flex-direction: column;
  box-shadow: 0 3px 10px rgba(212, 84, 127, .07);
  transition: transform .12s, box-shadow .12s;
}
.hcard:active { transform: scale(.97); }
.hcard.hot-gate {
  border-color: #ff5f8f;
  box-shadow: 0 4px 14px rgba(255, 95, 143, .24);
}
.hcard.locked {
  border-color: #e6d5dc; border-style: dashed; opacity: .9;
}
.dk .hcard {
  background: #3b2e36; border-color: #693f4d;
  box-shadow: 0 3px 12px rgba(0, 0, 0, .24);
}
.dk .hcard.hot-gate {
  border-color: #ff8fb1;
  box-shadow: 0 4px 14px rgba(255, 95, 143, .32);
}
.dk .hcard.locked { border-color: #5b434e; background: #31262d; }

.hcard-pic {
  position: relative; aspect-ratio: 4 / 4.4;
  background: linear-gradient(155deg, #ffeaf2, #f1e6ff);
  overflow: hidden;
}
.dk .hcard-pic { background: linear-gradient(155deg, #4b3341, #382c4a); }
.hcard-pic img {
  width: 100%; height: 100%; object-fit: cover; object-position: top center;
  display: block;
}
.hcard.locked .hcard-pic img {
  filter: grayscale(.6) brightness(.66) contrast(.96);
}
.hcard-scrim {
  position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(180deg, rgba(22, 12, 18, .28) 0%, transparent 32%, transparent 50%, rgba(24, 12, 20, .86) 100%);
}
.hcard-top {
  position: absolute; top: 6px; left: 6px; right: 6px;
  display: flex; align-items: center; justify-content: space-between; gap: 4px;
  pointer-events: none;
}
.hcard-pill {
  font-size: 10px; font-weight: 700; padding: 2px 6px; border-radius: 8px;
  background: rgba(28, 16, 24, .68); color: #fff;
  backdrop-filter: blur(4px); white-space: nowrap;
}
.hcard-pill.fav {
  background: rgba(255, 95, 143, .9); color: #fff;
}
.hcard-pill.gate {
  background: linear-gradient(135deg, #f5b942, #ff5f8f); color: #fff;
}
.hcard-pill.lock {
  background: rgba(34, 24, 30, .78); color: #f1dce4;
}
.hcard-ov {
  position: absolute; left: 8px; right: 8px; bottom: 7px;
  color: #fff; pointer-events: none;
}
.hcard-flags {
  display: flex; flex-wrap: wrap; gap: 3px; margin-bottom: 3px;
}
.hcard-flags span {
  font-size: 9.5px; font-weight: 700; padding: 1px 5px; border-radius: 6px;
  background: rgba(255, 255, 255, .2); color: #fff;
  backdrop-filter: blur(4px);
}
.hcard-flags span.jea { background: rgba(224, 36, 94, .85); }
.hcard-nm {
  font-size: 14.5px; font-weight: 800; line-height: 1.2;
  text-shadow: 0 1px 4px rgba(0, 0, 0, .55);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.hcard-sub {
  font-size: 10.5px; color: rgba(255, 236, 243, .9);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.hcard-ft {
  padding: 7px 8px 8px; display: flex; flex-direction: column; gap: 5px;
}
.hcard-fmeta {
  display: flex; align-items: center; justify-content: space-between; gap: 4px;
  font-size: 10.5px; color: #8a6a78;
}
.hcard-fmeta span {
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.dk .hcard-fmeta { color: #c4a3b0; }
.hcard-ft .gauge { margin: 0; height: 5px; }
.hcard-clue {
  font-size: 10.5px; color: #b48a9b; font-weight: 600;
  display: flex; align-items: center; justify-content: space-between; gap: 4px;
}
.hcard-clue b { color: #d4547f; font-weight: 700; }
.dk .hcard-clue b { color: #ef8eab; }

/* 人物档案页头部立绘缩略框与未结识寻访卡 */
.gh-port {
  width: 62px; height: 78px; border-radius: 12px; overflow: hidden; flex: none;
  background: linear-gradient(155deg, #ffeaf2, #f1e6ff);
  border: 1.5px solid #ffd2df;
}
.gh-port img { width: 100%; height: 100%; object-fit: cover; object-position: top center; display: block; }
.gh.locked .gh-port img { filter: grayscale(.6) brightness(.72); }
.dk .gh-port { border-color: #693f4d; background: #4b3341; }
.gh.locked { border-style: dashed; background: #fff9fb; }
.dk .gh.locked { background: #31262d; border-color: #5b434e; }

/* ===== 首页快捷6键 3x2 + 动态天气 2.0 + 东京突发速报 + 意外/战情中心 ===== */
.qa { grid-template-columns: repeat(3, 1fr); gap: 6px; }
.qa button { min-height: 54px; padding: 5px 4px; }
.qa button i { font-size: 18px; }
.home-wx {
  background: rgba(255, 95, 143, .08) !important;
  border-radius: 10px !important; padding: 1px 7px !important;
  text-decoration: none !important; font-weight: 700; color: #b83d6a !important;
}
.dk .home-wx { background: rgba(255, 143, 177, .16) !important; color: #ffb9d2 !important; }

.wx-sheet {
  width: min(390px, 100%); max-height: 84vh; overflow-y: auto;
  border-radius: 18px; padding: 14px; margin: 0;
}
.wx-hero {
  display: flex; align-items: center; gap: 10px;
  background: linear-gradient(135deg, #fff5f9, #f3efff);
  border: 1px solid #ffd5e3; border-radius: 14px; padding: 10px 12px; margin-bottom: 10px;
}
.dk .wx-hero { background: linear-gradient(135deg, #3c2937, #2b2740); border-color: #6b455a; }
.wx-hero .wx-ic { font-size: 32px; line-height: 1; flex: none; }
.wx-hero .wx-info { flex: 1; min-width: 0; }
.wx-hero .wx-nm { font-size: 16px; font-weight: 800; color: #3a2230; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.dk .wx-hero .wx-nm { color: #fff0f6; }
.wx-temp { font-size: 13px; font-weight: 800; color: #d4547f; background: #fff; border: 1px solid #ffd0df; border-radius: 8px; padding: 0 6px; }
.dk .wx-temp { background: #2b2128; color: #ffadc9; border-color: #6b455a; }
.wx-badge { font-size: 10.5px; font-weight: 700; padding: 1px 6px; border-radius: 7px; background: #ffe9f0; color: #c44270; }
.wx-badge.aether { background: #efe6ff; color: #7a4fd0; }
.wx-badge.extreme { background: #ffe4e0; color: #c62828; }
.wx-badge.rain { background: #e3f2fd; color: #1976d2; }
.dk .wx-badge { background: #50303a; color: #ffb7d0; }
.dk .wx-badge.aether { background: #3b2d59; color: #d3b8ff; }
.dk .wx-badge.extreme { background: #4d2525; color: #ffaba2; }
.dk .wx-badge.rain { background: #21374d; color: #90caf9; }
.wx-desc { font-size: 12px; color: #6a4c5b; line-height: 1.5; margin-top: 4px; }
.dk .wx-desc { color: #d5bdc8; }
.wx-alert {
  font-size: 11.5px; font-weight: 700; color: #b71c1c; background: #fff0ee;
  border: 1px solid #ffc9c2; border-radius: 10px; padding: 6px 9px; margin-bottom: 8px;
}
.dk .wx-alert { background: #422226; color: #ffb2aa; border-color: #7a3c3c; }
.wx-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; margin: 6px 0 8px; }
.wx-opt {
  border: 1px solid #ffd4e1; background: #fff; color: #4a2a3a; border-radius: 11px;
  padding: 6px 8px; font: inherit; font-size: 12px; text-align: left; cursor: pointer;
  display: flex; align-items: center; gap: 5px;
}
.wx-opt.on { border-color: #ff5f8f; background: #fff0f5; font-weight: 700; color: #d43f72; }
.wx-opt.aether { border-color: #d6c2ff; background: #faf6ff; }
.wx-opt.extreme { border-color: #ffc7bd; background: #fff8f6; }
.dk .wx-opt { background: #362932; border-color: #634252; color: #f2e4eb; }
.dk .wx-opt.on { border-color: #ff8fb1; background: #523040; color: #ffc1d7; }
.dk .wx-opt.aether { border-color: #6b5299; background: #322845; }
.dk .wx-opt.extreme { border-color: #7d423e; background: #3e2829; }
.wx-order-hint {
  font-size: 11.5px; line-height: 1.5; color: #7a425b; background: #fff6fa;
  border: 1px dashed #ffb7ce; border-radius: 10px; padding: 6px 9px; margin-bottom: 8px;
}
.dk .wx-order-hint { background: #3a2a33; color: #f0c6d8; border-color: #824d63; }

/* 东京突发速报卡片（模块 B） */
.bn-wrap { margin-bottom: 10px; }
.bn-card {
  background: #fff; border: 1px solid #ffe0ea; border-left: 4px solid #ff5f8f;
  border-radius: 14px; padding: 9px 11px; margin-bottom: 7px;
}
.bn-card.combat { border-left-color: #d63031; background: linear-gradient(135deg, #fff, #fff5f5); }
.bn-card.duty { border-left-color: #3a7ac8; background: linear-gradient(135deg, #fff, #f4f8ff); }
.bn-card.daily { border-left-color: #a35ad8; background: linear-gradient(135deg, #fff, #faf5ff); }
.dk .bn-card { background: #342930; border-color: #5d404f; }
.dk .bn-card.combat { background: linear-gradient(135deg, #3a2429, #2f232a); border-left-color: #ff6b6b; }
.dk .bn-card.duty { background: linear-gradient(135deg, #252e3d, #2b2735); border-left-color: #63a4ff; }
.dk .bn-card.daily { background: linear-gradient(135deg, #332740, #2c2433); border-left-color: #c394ff; }
.bn-hd { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; margin-bottom: 4px; }
.bn-tag { font-size: 10.5px; font-weight: 800; border-radius: 6px; padding: 1px 6px; color: #fff; }
.bn-tag.combat { background: #d63031; }
.bn-tag.duty { background: #2f6db8; }
.bn-tag.daily { background: #8e54c7; }
.bn-loc { font-size: 11px; color: #8c6e7d; }
.dk .bn-loc { color: #c7aeb9; }
.bn-pay { margin-left: auto; font-size: 11px; font-weight: 800; color: #c97a00; }
.dk .bn-pay { color: #ffd06b; }
.bn-ttl { font-size: 13.5px; font-weight: 800; color: #3a2230; margin-bottom: 3px; }
.dk .bn-ttl { color: #fff1f6; }
.bn-desc { font-size: 12px; color: #674d5a; line-height: 1.5; margin-bottom: 7px; }
.dk .bn-desc { color: #d6c0ca; }
.bn-ops { display: flex; gap: 6px; }
.bn-ops .btn { min-height: 32px; font-size: 12px; padding: 0 10px; }
.bn-ops .btn.combat-go { background: linear-gradient(135deg, #e74c3c, #c0392b); color: #fff; flex: 1; }
.bn-ops .btn.duty-go { background: linear-gradient(135deg, #4a8fd8, #2d62a8); color: #fff; flex: 1; }
.bn-ops .btn.daily-go { background: linear-gradient(135deg, #b07ce8, #ff6b9d); color: #fff; flex: 1; }

/* 意外与战情中心（模块 C） */
.tw-ctx {
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px;
  background: #fff; border: 1px solid #ffe0ea; border-radius: 14px;
  padding: 9px 11px; margin-bottom: 10px; font-size: 12px; color: #6d4f5d;
}
.dk .tw-ctx { background: #362932; border-color: #634252; color: #d5bdc8; }
.tw-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 7px; margin: 8px 0; }
.tw-btn {
  border: 1px solid #ffd2df; background: #fff; color: #4a2a3a; border-radius: 13px;
  padding: 10px 9px; font: inherit; text-align: left; cursor: pointer;
  display: flex; align-items: center; gap: 8px; transition: transform .1s, border-color .15s;
}
.tw-btn:active { transform: scale(.97); }
.tw-btn i { font-style: normal; font-size: 20px; flex: none; }
.tw-btn b { display: block; font-size: 13px; }
.tw-btn small { display: block; font-size: 10.5px; color: #9a7a88; }
.tw-btn.act { border-color: #f3b5b5; background: linear-gradient(135deg, #fff, #fff5f5); }
.tw-btn.duty { border-color: #bfd6f6; background: linear-gradient(135deg, #fff, #f4f8ff); }
.dk .tw-btn { background: #362932; border-color: #634252; color: #f5e6ec; }
.dk .tw-btn small { color: #bda5b0; }
.dk .tw-btn.act { border-color: #8a4343; background: linear-gradient(135deg, #3c262a, #32242c); }
.dk .tw-btn.duty { border-color: #425c82; background: linear-gradient(135deg, #273040, #2d2736); }
.tw-res {
  background: #fff; border: 1.5px solid #ff8fb1; border-radius: 15px; padding: 12px; margin: 10px 0;
}
.tw-res.action { border-color: #e05252; background: linear-gradient(135deg, #fff, #fff7f7); }
.dk .tw-res { background: #372933; border-color: #d46d91; }
.dk .tw-res.action { border-color: #e06b6b; background: linear-gradient(135deg, #3b2429, #2f232b); }
.tw-dice {
  margin-top: 8px; padding: 7px 9px; border-radius: 10px;
  background: #fff8e6; border: 1px dashed #e6b85c; font-size: 12px; color: #6e4a00; line-height: 1.5;
}
.dk .tw-dice { background: #3b301c; border-color: #9e772a; color: #ffe09a; }
.sg-sec-hd {
  display: flex; align-items: center; justify-content: space-between;
  font-size: 11.5px; font-weight: 700; color: #8c6576;
  margin: 2px 2px 6px; letter-spacing: .3px;
}
.sg-sec-hd small { font-weight: 400; font-size: 10.5px; opacity: .82; }
.dk .sg-sec-hd { color: #d5b4c2; }
.sg-vip-grid {
  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px; margin-bottom: 12px;
}
.sg-vip-card {
  display: flex; align-items: center; gap: 9px; text-align: left;
  padding: 10px 11px; min-height: 58px; border-radius: 14px; cursor: pointer;
  border: 1px solid rgba(245, 185, 66, .42);
  background: linear-gradient(135deg, #244a3a 0%, #173127 100%);
  color: #fff6de; font: inherit;
  box-shadow: 0 4px 12px rgba(18, 42, 32, .18), inset 0 1px 0 rgba(255, 255, 255, .1);
  transition: transform .12s ease, border-color .15s ease;
}
.sg-vip-card:active { transform: scale(.97); }
.sg-vip-card:last-child:nth-child(odd) { grid-column: span 2; }
.sg-vip-ic {
  width: 34px; height: 34px; border-radius: 10px; flex: none;
  display: flex; align-items: center; justify-content: center; font-size: 19px;
  background: rgba(245, 185, 66, .16); border: 1px solid rgba(245, 185, 66, .34);
}
.sg-vip-txt { flex: 1; min-width: 0; }
.sg-vip-txt b {
  display: block; font-size: 14px; font-weight: 800; color: #ffe7a8;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.sg-vip-txt small {
  display: block; font-size: 10.5px; color: #c7dfd3; margin-top: 1px;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.sg-vip-go { flex: none; font-size: 15px; color: #f5b942; opacity: .85; }
.sg-quick-tabs {
  display: grid; grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 5px; margin-bottom: 8px;
}
.sg-quick-tabs .btn {
  min-width: 0; min-height: 36px; padding: 0 4px;
  font-size: 12.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
@media (max-width: 340px) { .sg-quick-tabs .btn { font-size: 11.5px; } }

/* ===== 首页：待办区 + 可折叠分区 ===== */
.home-todo {
  background: linear-gradient(135deg, #fff, #fff4f8);
  border: 1.5px solid #ffb3c8; border-radius: 16px;
  padding: 8px 10px 2px; margin-bottom: 10px;
}
.home-todo > .ibh { margin: 0 0 6px; }
.home-todo .todo-hint { margin-left: auto; font-size: 11px; font-weight: 400; color: #b48a9b; }
.home-todo .ordercard, .home-todo .bactive { margin-bottom: 8px; }
.dk .home-todo { background: linear-gradient(135deg, #3b2e36, #45303a); border-color: #8a4a5e; }
.hfold:not(.open) > .hfb { display: none; }
.hfold > .hfb { padding-top: 8px; }
.hf-ops { display: flex; justify-content: flex-end; gap: 6px; margin-bottom: 8px; }

/* ===== 预约页：底部常驻合计与提交栏 ===== */
.bk-dock {
  position: sticky; bottom: 0; z-index: 30;
  display: flex; align-items: center; gap: 10px;
  margin: 14px -12px -12px; padding: 10px 12px calc(10px + env(safe-area-inset-bottom));
  background: rgba(255, 255, 255, .96); border-top: 1px solid #ffe0ea;
  box-shadow: 0 -6px 16px rgba(255, 95, 143, .10);
}
.bk-dock .bk-sum { flex: 1; min-width: 0; font-size: 12px; color: #b48a9b; line-height: 1.35; }
.bk-dock .bk-sum b { display: block; font-size: 15px; color: #ff5f8f; }
.bk-dock .btn.main { flex: none; min-width: 46%; }
.dk .bk-dock { background: rgba(43, 34, 36, .96); border-top-color: #693f4d; }
.dk .bk-dock .bk-sum b { color: #ef8eab; }

/* ===== 双形态角色切换控件 ===== */
.form-sw {
  margin-top: 8px; padding: 9px 10px; border-radius: 14px;
  background: linear-gradient(135deg, #fff, #fff4f9);
  border: 1px solid #ffd2e2;
}
.form-sw-hd {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
  font-size: 12px; font-weight: 700; color: #c94679; margin-bottom: 6px;
}
.form-sw-hd small { font-weight: 500; color: #a87b8e; font-size: 11px; }
.form-sw-row { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }
.form-btn {
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px;
  min-height: 44px; padding: 6px 8px; border-radius: 12px; cursor: pointer;
  border: 1px solid #ffc8da; background: #fff; color: #5b3a4a; font: inherit;
  transition: transform .12s, background .15s, border-color .15s;
}
.form-btn:active { transform: scale(.97); }
.form-btn b { font-size: 12.5px; line-height: 1.25; }
.form-btn small { font-size: 10.5px; color: #a47b8c; }
.form-btn.on {
  background: linear-gradient(135deg, #ff85ae, #ff588b);
  border-color: transparent; color: #fff;
  box-shadow: 0 4px 12px rgba(255, 95, 143, .28);
}
.form-btn.on small { color: rgba(255, 255, 255, .92); }
.form-note { margin-top: 6px; font-size: 11px; color: #9c7284; line-height: 1.45; }
.form-note code {
  font-family: Consolas, Monaco, monospace; font-size: 10.5px;
  background: rgba(255, 95, 143, .10); color: #b93d6d; padding: 1px 4px; border-radius: 5px;
}
.form-pill {
  position: absolute; top: 8px; right: 8px; z-index: 3;
  font-size: 10px; font-weight: 700; padding: 2px 6px; border-radius: 8px;
  background: rgba(30, 18, 36, .72); color: #ffd9e8; backdrop-filter: blur(4px);
}
.dk .form-sw { background: linear-gradient(135deg, #3b2e36, #47323f); border-color: #774659; }
.dk .form-sw-hd { color: #f39ab6; }
.dk .form-sw-hd small, .dk .form-note { color: #c7a6b4; }
.dk .form-btn { background: #2f232b; border-color: #6d4152; color: #f0e3ea; }
.dk .form-btn small { color: #bfa0ae; }
.dk .form-btn.on { background: linear-gradient(135deg, #ff85ae, #ff588b); border-color: transparent; color: #fff; }
.dk .form-note code { background: rgba(255, 143, 177, .16); color: #ffbdd2; }
.bond-card {
  margin: 8px 0 4px; padding: 10px 12px; border-radius: 14px;
  background: linear-gradient(135deg, #fff8eb 0%, #fff0f6 100%);
  border: 1.5px solid #f0c27b; box-shadow: 0 3px 10px rgba(235, 168, 72, .14);
}
.bond-hd { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 4px; }
.bond-hd strong { font-size: 13px; color: #b5601a; }
.bond-tag {
  font-size: 10px; font-weight: 800; padding: 1px 7px; border-radius: 999px;
  background: linear-gradient(135deg, #f2b749, #ff6b98); color: #fff;
}
.bond-cue { font-size: 12px; color: #6a4450; line-height: 1.5; }
.bond-mini {
  display: inline-flex; align-items: center; gap: 4px; margin: 4px 4px 0 0;
  font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 999px;
  background: rgba(242, 183, 73, .16); color: #b5601a; border: 1px solid rgba(242, 183, 73, .45);
}
.dk .bond-card { background: linear-gradient(135deg, #3c2e22 0%, #3a2331 100%); border-color: #c28e42; }
.dk .bond-hd strong, .dk .bond-mini { color: #ffd78a; }
.dk .bond-cue { color: #e8ccd6; }
.bkp-stats {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin: 8px 0 12px;
}
.bkp-stat {
  background: #fff; border: 1px solid #ffe0ea; border-radius: 12px;
  padding: 8px 6px; text-align: center;
}
.bkp-stat b { display: block; font-size: 16px; color: #ff5f8f; }
.bkp-stat small { font-size: 11px; color: #9c7284; }
.bkp-box {
  background: #fff; border: 1px solid #ffe0ea; border-radius: 14px;
  padding: 12px; margin-bottom: 10px;
}
.bkp-box h4 { font-size: 13.5px; color: #4a2538; margin-bottom: 6px; }
.bkp-ta {
  width: 100%; min-height: 86px; font-family: Consolas, Monaco, monospace;
  font-size: 11.5px; line-height: 1.4; border-radius: 10px; padding: 8px;
}
.dk .bkp-stat, .dk .bkp-box { background: #2c2129; border-color: #5a3c4c; }
.dk .bkp-box h4 { color: #ffe6f0; }
.dk .bkp-stat small { color: #c7a6b4; }
/* ===== 东京匿名论坛（BBS / 2ch 纯路人舆论场） ===== */
.tabs.tabs-4 { gap: 3px; }
.tabs.tabs-4 .btn { font-size: 12px; padding: 0 3px; min-height: 36px; }
@media (max-width: 360px) { .tabs.tabs-4 .btn { font-size: 11px; padding: 0 2px; } }
.bbs-hero {
  background: linear-gradient(135deg, #fff7fb 0%, #f3f6ff 100%);
  border: 1px solid #e4d6ee; border-radius: 13px; padding: 9px 11px; margin-bottom: 8px;
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
}
.bbs-hero b { display: block; font-size: 13px; color: #4a2a44; }
.bbs-hero small { display: block; font-size: 11px; color: #8c6d84; line-height: 1.4; margin-top: 1px; }
.bbs-compose {
  background: #fff; border: 1.5px solid #e6c6df; border-radius: 14px; padding: 10px;
  margin-bottom: 10px; display: flex; flex-direction: column; gap: 6px;
}
.bbs-compose textarea { min-height: 74px; font-size: 13.5px; }
.bbs-compose input, .bbs-compose select { font-size: 13px; padding: 7px 10px; }
.bbs-post {
  background: #fff; border: 1px solid #ebd7e6; border-radius: 14px;
  padding: 11px 12px; margin-bottom: 9px; box-shadow: 0 2px 8px rgba(74, 42, 68, .04);
}
.bbs-post.me { border-color: #f0a8c5; background: linear-gradient(180deg, #fffafd 0%, #fff 100%); }
.bbs-post.rumor { border-left: 3.5px solid #9d76e8; }
.bbs-top { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; margin-bottom: 5px; }
.bbs-board {
  font-size: 10.5px; font-weight: 700; padding: 1px 7px; border-radius: 8px;
  background: #f0ebff; color: #6743b8;
}
.bbs-board.campus { background: #e8f4ff; color: #2468b2; }
.bbs-board.city { background: #fff1e6; color: #c45d1a; }
.bbs-board.under { background: #f2e9ff; color: #6b3eb8; }
.bbs-rumor {
  font-size: 10px; font-weight: 700; padding: 1px 6px; border-radius: 8px;
  background: linear-gradient(135deg, #8b68e8, #e0619a); color: #fff;
}
.bbs-self {
  font-size: 10px; font-weight: 700; padding: 1px 6px; border-radius: 8px;
  background: #ffe9f1; color: #d44377;
}
.bbs-del {
  margin-left: auto; border: 0; background: transparent; color: #bda0ae;
  font-size: 13px; cursor: pointer; padding: 2px 5px; border-radius: 6px;
}
.bbs-ttl { font-size: 14.5px; font-weight: 800; color: #352130; line-height: 1.4; margin-bottom: 4px; }
.bbs-meta {
  display: flex; flex-wrap: wrap; gap: 4px 10px; font-size: 11px; color: #9a7a8d; margin-bottom: 6px;
}
.bbs-meta .bbs-hnd { color: #6a4d64; font-weight: 600; }
.bbs-txt { font-size: 13px; color: #473241; line-height: 1.6; white-space: pre-wrap; word-break: break-word; }
.bbs-ops { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px; }
.bbs-ops .btn { min-height: 30px; font-size: 11.5px; padding: 0 9px; }
.bbs-ops .btn.upvoted { background: #ffe4ee; color: #d4376d; border: 1px solid #ff9dbe; }
.bbs-floors {
  margin-top: 8px; background: #faf5f9; border: 1px solid #f0e2ec;
  border-radius: 11px; padding: 7px 9px; display: flex; flex-direction: column; gap: 6px;
}
.bbs-fl { font-size: 12px; color: #4a3545; line-height: 1.5; border-bottom: 1px dashed #eddbe7; padding-bottom: 5px; }
.bbs-fl:last-child { border-bottom: 0; padding-bottom: 0; }
.bbs-fl-hd { display: flex; align-items: center; gap: 5px; margin-bottom: 2px; font-size: 11px; }
.bbs-fl-no {
  font-family: Consolas, Monaco, monospace; font-size: 10px; font-weight: 700;
  background: #eadce6; color: #6d4d63; border-radius: 5px; padding: 0 5px;
}
.bbs-fl-nm { font-weight: 700; color: #6a4460; }
.bbs-fl-nm.me { color: #d44377; }
.bbs-fl-q { font-size: 10.5px; color: #9a7c90; }
.bbs-more {
  border: 0; background: transparent; color: #8c5cc4; font-size: 11.5px; font-weight: 700;
  cursor: pointer; text-align: left; padding: 2px 0;
}
.bbs-inp { display: flex; gap: 6px; margin-top: 8px; }
.bbs-inp input { flex: 1; font-size: 13px; padding: 6px 10px; }
.dk .bbs-hero { background: linear-gradient(135deg, #352834 0%, #2a2c3d 100%); border-color: #5b4560; }
.dk .bbs-hero b { color: #f6e4ef; }
.dk .bbs-hero small { color: #bfa6b8; }
.dk .bbs-compose, .dk .bbs-post { background: #332730; border-color: #5d3f52; }
.dk .bbs-post.me { background: linear-gradient(180deg, #3c2936 0%, #332730 100%); border-color: #9e5676; }
.dk .bbs-post.rumor { border-left-color: #a784f5; }
.dk .bbs-board.campus { background: rgba(59, 130, 246, .22); color: #93c5fd; }
.dk .bbs-board.city { background: rgba(245, 158, 11, .20); color: #fcd34d; }
.dk .bbs-board.under { background: rgba(168, 85, 247, .22); color: #d8b4fe; }
.dk .bbs-self { background: rgba(255, 95, 143, .22); color: #ffa6c4; }
.dk .bbs-ttl { color: #f8eaf2; }
.dk .bbs-meta { color: #bfa0b2; }
.dk .bbs-meta .bbs-hnd { color: #e8c7da; }
.dk .bbs-txt { color: #ebdce5; }
.dk .bbs-ops .btn.upvoted { background: #5a2b40; color: #ffb5ce; border-color: #c86389; }
.dk .bbs-floors { background: #291f27; border-color: #513747; }
.dk .bbs-fl { color: #e8d8e2; border-bottom-color: #4a3342; }
.dk .bbs-fl-no { background: #4a3444; color: #d8b8cc; }
.dk .bbs-fl-nm { color: #e5b8d1; }
.dk .bbs-fl-nm.me { color: #ff9ec0; }
.dk .bbs-fl-q { color: #aa8c9e; }
.dk .bbs-more { color: #c7a6ff; }

/* ===== 角色池与世界书开关管理页 ===== */
.rst-bar {
  display: flex; flex-wrap: wrap; gap: 6px; margin: 8px 0;
}
.rst-bar .btn { min-height: 30px; font-size: 11.5px; padding: 0 9px; flex: 1; min-width: 72px; }
.rst-ttl {
  font-size: 11.5px; font-weight: 800; color: #9c677d; margin: 10px 2px 6px; letter-spacing: .5px;
}
.dk .rst-ttl { color: #cca4b6; }
.rst-grp {
  background: #fff; border: 1px solid #ffe0ea; border-radius: 13px; margin-bottom: 7px; overflow: hidden;
}
.rst-grp.off { opacity: .72; border-style: dashed; background: #fcf7f9; }
.dk .rst-grp { background: #3b2e36; border-color: #693f4d; }
.dk .rst-grp.off { background: #2c2128; border-color: #533340; }
.rst-hd {
  display: flex; align-items: center; gap: 8px; padding: 9px 11px; cursor: pointer; user-select: none;
}
.rst-chk {
  width: 19px; height: 19px; border-radius: 6px; border: 1.5px solid #df9cb5; background: #fff;
  display: inline-flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 900; color: #fff; flex: none;
}
.rst-chk.all { background: #ff5f8f; border-color: #ff5f8f; }
.rst-chk.part { background: #f0a341; border-color: #f0a341; }
.dk .rst-chk { background: #2b2027; border-color: #845066; }
.dk .rst-chk.all { background: #ff5f8f; border-color: #ff5f8f; }
.dk .rst-chk.part { background: #f0a341; border-color: #f0a341; }
.rst-nm { flex: 1; min-width: 0; font-size: 13.5px; font-weight: 700; color: #3a2a33; }
.dk .rst-nm { color: #f5e6ec; }
.rst-cnt {
  font-size: 11px; font-weight: 700; color: #c94c7a; background: #fff0f5; padding: 2px 8px; border-radius: 99px;
}
.dk .rst-cnt { background: #50303a; color: #ffadc9; }
.rst-exp { font-size: 12px; color: #b48a9b; padding: 0 2px; }
.rst-bd {
  padding: 8px 10px 10px; border-top: 1px dashed #ffe0ea; display: flex; flex-wrap: wrap; gap: 6px; background: #fffafd;
}
.dk .rst-bd { border-top-color: #5a3846; background: #2f232b; }
.rst-c {
  border: 1px solid #f0bfd2; background: #fff; color: #4a2a39; border-radius: 99px;
  padding: 4px 10px; font-size: 12px; cursor: pointer; font-family: inherit;
  display: inline-flex; align-items: center; gap: 4px;
}
.rst-c.on { background: #fff0f6; border-color: #ff5f8f; color: #c72e66; font-weight: 700; }
.rst-c.off { background: #f3ecee; border-color: #ddd0d6; color: #9c8690; text-decoration: line-through; }
.rst-c small { font-size: 10px; opacity: .75; }
.dk .rst-c { background: #362831; border-color: #694053; color: #ebd5df; }
.dk .rst-c.on { background: #57293e; border-color: #ff7ba5; color: #ffd4e4; }
.dk .rst-c.off { background: #261c22; border-color: #49313d; color: #8c707d; }
.rst-stick {
  position: sticky; bottom: 0; margin-top: 10px; padding: 10px 12px;
  background: rgba(255, 248, 251, .96); border: 1.5px solid #ff8fb1; border-radius: 14px;
  display: flex; align-items: center; gap: 8px; box-shadow: 0 -4px 18px rgba(255, 95, 143, .18);
  z-index: 15;
}
.dk .rst-stick { background: rgba(45, 32, 41, .96); border-color: #a95272; box-shadow: 0 -4px 18px rgba(0, 0, 0, .4); }
.rst-stick .tx { flex: 1; min-width: 0; font-size: 12px; color: #6e4558; line-height: 1.35; }
.rst-stick .tx b { color: #d93d78; }
.dk .rst-stick .tx { color: #e2c5d3; }
.dk .rst-stick .tx b { color: #ff9ec3; }
"""
PHONE_CSS = '*{box-sizing:border-box;margin:0;padding:0}\nbody{background:transparent;font-family:-apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;color:#3a2a33;font-size:14px;line-height:1.5}\n.wrap{width:100%;max-width:420px;margin:6px auto}\n.pill{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:44px;border:none;border-radius:22px;background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff;font-size:15px;font-weight:600;cursor:pointer;box-shadow:0 4px 14px rgba(255,95,143,.35)}\n.phone{display:none;margin-top:8px;background:#1d1a1f;border-radius:30px;padding:10px;box-shadow:0 10px 30px rgba(0,0,0,.35)}\n.phone.open{display:block}\n.screen{background:#fff5f8;border-radius:22px;overflow:hidden}\n.notch{height:22px;display:flex;justify-content:space-between;align-items:center;padding:0 16px;font-size:11px;color:#a07a8a;background:#fff}\n.bar{display:flex;align-items:center;gap:8px;padding:12px 14px;background:#fff;border-bottom:1px solid #ffe0ea;position:sticky;top:0;z-index:40}\n.bar h1{font-size:17px;color:#ff5f8f;flex:1}\n.bar small{display:block;font-size:11px;color:#b48a9b;font-weight:400}\n.icon-btn{border:none;background:#ffe9f0;color:#ff5f8f;border-radius:14px;min-width:36px;min-height:36px;font-size:16px;cursor:pointer}\n.body{padding:12px}\n.list{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}\n.card{background:#fff;border-radius:16px;padding:12px;border:1px solid #ffe0ea;cursor:pointer;transition:transform .1s}\n.card:active{transform:scale(.97)}\n.av{width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:20px;font-weight:700;flex-shrink:0}\n.row{display:flex;align-items:center;gap:10px}\n.nm{font-size:16px;font-weight:700}\n.rl{font-size:11px;color:#b48a9b}\n.tags{margin-top:8px;display:flex;flex-wrap:wrap;gap:4px}\n.tag{font-size:11px;background:#fff0f5;color:#d4547f;border-radius:8px;padding:1px 7px}\n.rate{margin-top:6px;font-size:12px;color:#ff5f8f;font-weight:600}\n.orderbox{background:#fff;border:1px dashed #ffb3c8;border-radius:14px;padding:10px;margin-bottom:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}\n.orderbox span{flex:1 1 100%;font-size:12px;color:#b48a9b}\nbutton,.btn,.chip,.card,.pill{touch-action:manipulation;-webkit-tap-highlight-color:transparent}\n.btn{border:none;border-radius:12px;min-height:40px;padding:0 14px;font-size:14px;font-weight:600;cursor:pointer}\n.btn.main{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff;flex:1}\n.btn.sub{background:#ffe9f0;color:#d4547f}\n.sec{margin-top:14px}\n.sec label{display:block;font-size:13px;font-weight:700;margin-bottom:6px}\n.chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px}\n.chip{border:1px solid #ffc6d6;background:#fff;color:#d4547f;border-radius:14px;padding:4px 12px;font-size:13px;cursor:pointer;min-height:34px}\n.chip.on{background:#ff5f8f;color:#fff;border-color:#ff5f8f}\ninput,textarea,select{width:100%;border:1px solid #ffd2df;border-radius:12px;padding:9px 11px;font-size:16px;background:#fff;color:#3a2a33;font-family:inherit}\ntextarea{min-height:70px;resize:vertical}\n.outfit{background:#fff;border-radius:14px;padding:10px;border:1px solid #ffe0ea;font-size:13px;margin-top:10px}\n.note{font-size:11px;color:#b48a9b;margin-top:10px;line-height:1.6}\n.total{margin-top:12px;font-size:14px;font-weight:700;color:#ff5f8f;text-align:right}\n.actions{display:flex;gap:8px;margin-top:14px}\n.card{position:relative}\n.card.sel{border:2px solid #ff5f8f;background:#fff0f5}\n.ck{position:absolute;top:8px;right:8px;width:22px;height:22px;border-radius:50%;border:2px solid #ffc6d6;background:#fff;display:none;align-items:center;justify-content:center;font-size:13px;color:#fff}\n.multi .ck{display:flex}\n.card.sel .ck{background:#ff5f8f;border-color:#ff5f8f}\n.mode{display:flex;gap:8px;margin-bottom:10px}\n.mode .btn{flex:1}\n.btn.on{background:#ff5f8f;color:#fff}\n.btn:disabled{opacity:.45}\n.avs{display:flex;flex-wrap:wrap;gap:6px}\n.avs .av{width:38px;height:38px;font-size:16px}\n.stat{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-bottom:10px;font-size:13px}\n.stat .line{display:flex;justify-content:space-between;gap:8px;padding:3px 0}\n.stat .line>:first-child{flex-shrink:0;white-space:nowrap}\n.stat .line>:last-child{min-width:0;text-align:left;flex:1;word-break:break-all}\n.stat b{color:#ff5f8f}\n.stat .ops{display:flex;gap:8px;margin-top:8px}\n.stat .ops .btn{flex:1;min-height:36px;font-size:13px;padding:0 4px;min-width:0;white-space:nowrap}\n.btn .bd,.th .bd{display:inline-block;min-width:16px;height:16px;line-height:16px;border-radius:8px;background:#e0245e;color:#fff;font-size:10px;padding:0 4px;margin-left:3px;vertical-align:1px}\n.rec{background:linear-gradient(135deg,#fff,#fff0f5);border:1px solid #ffd0df;border-radius:14px;padding:10px 12px;margin-bottom:10px}\n.rec h3{margin:0 0 6px;font-size:14px;color:#ff5f8f}\n.rec .ri{display:flex;gap:8px;align-items:center;padding:6px 0;border-top:1px dashed #ffd9e5}\n.rec .ri:first-of-type{border-top:0}\n.rec .ri .tx{flex:1;min-width:0;font-size:13px}.rec .ri .tx small{display:block;color:#a07a8a;font-size:12px}\n.rec .ri .btn{flex:none;min-height:32px;font-size:12px;padding:0 10px}\n.avs.sm .av{width:30px;height:30px;font-size:13px}\n.th{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px;margin-bottom:8px;cursor:pointer}\n.th .tx{flex:1;min-width:0}.th .tx div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:13px;color:#8a6a78}\n.th .tx b{font-size:14px;color:#4a2a3a}\n.msgs{display:flex;flex-direction:column;gap:8px;padding-bottom:8px}\n.bb{max-width:78%;padding:8px 11px;border-radius:16px;font-size:14px;line-height:1.45;word-break:break-word}\n.bb.her{align-self:flex-start;background:#fff;border:1px solid #ffe0ea;border-bottom-left-radius:4px}\n.bb.me{align-self:flex-end;background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff;border-bottom-right-radius:4px}\n.bb small{display:block;font-size:10px;opacity:.6;margin-top:2px}\n.inv{align-self:flex-start;background:#fff7e6;border:1px solid #ffd58a;border-radius:12px;padding:8px 10px;font-size:13px;max-width:85%}\n.inv .ops{display:flex;gap:6px;margin-top:6px}.inv .btn{min-height:32px;font-size:12px}\n.typing{align-self:flex-start;color:#a07a8a;font-size:12px;padding:4px 8px}\n.sendrow{display:flex;gap:6px;position:sticky;bottom:0;background:#fff5f8;padding:8px 0}\n.sendrow input{flex:1;font-size:16px}\n.sendrow .btn{flex:none}\n.tabs{display:flex;gap:4px;margin-bottom:10px}\n.tabs .btn{flex:1 1 0;min-width:0;min-height:38px;font-size:13px;padding:0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n@media (max-width:340px){.tabs .btn{font-size:12px}}\n.item{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-bottom:8px}\n.item .nm2{font-size:14px;font-weight:700;margin-bottom:8px;display:flex;align-items:center;gap:6px;flex-wrap:wrap}\n.rar{font-size:11px;border-radius:8px;padding:1px 7px;color:#fff;font-weight:700}\n.rar.B{background:#9aa3ad}.rar.H{background:linear-gradient(135deg,#ff5f8f,#f5b942,#5fd0ff,#b08fe9)}\n.map{display:grid;grid-template-columns:repeat(3,1fr);grid-template-areas:"x1 北 x2" "西 中 东" "市中心 南 x3" "远方 远方 远方";grid-auto-flow:row;gap:6px;margin:4px 0 12px}\n.map .d{border:1px solid #ffd2df;background:#fff;border-radius:14px;min-height:64px;padding:6px 4px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:12px;font-weight:700;color:#8a5a6e;cursor:pointer;line-height:1.25;text-align:center}\n.map .d i{font-style:normal;font-size:20px}.map .d small{font-weight:400;font-size:10px;color:#b48a9b}\n.map .d.on{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff;border-color:transparent}.map .d.on small{color:#ffe6ee}\n.map .home{outline:2px dashed #ff8fb1;outline-offset:-5px}\n.map .deco{display:flex;align-items:center;justify-content:center;font-size:22px;opacity:.45}\n.map .far{flex-direction:row;gap:8px;min-height:48px;border-style:dashed}\n.pl{border:1px solid #ffe0ea;background:#fff;border-radius:12px;padding:9px 11px;margin-bottom:6px;cursor:pointer}\n.pl .t{display:flex;align-items:center;gap:6px;font-weight:700;font-size:14px}.pl .t span:first-child{flex:1;min-width:0}\n.spots{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.spots .chip{min-height:32px;font-size:12.5px;padding:3px 10px}\n.pl .dd{font-size:12.5px;color:#7a5a68;margin-top:6px;line-height:1.55}.pl .ops{display:flex;gap:6px;margin-top:8px}.pl .ops .btn{flex:1;min-height:36px;font-size:13px}\n.pltab .chip{font-weight:700}.plist{display:flex;flex-direction:column;gap:5px;margin:2px 0 8px}.pli{display:flex;flex-wrap:wrap;align-items:center;gap:6px;text-align:left;border:1px solid #ffd0df;background:#fff;border-radius:10px;padding:7px 10px;font-size:13px;color:#4a3340;cursor:pointer}.pli .pn{flex:1;min-width:0}.pli small{flex-basis:100%;color:#a07a8a;font-size:11.5px}.pli.on{border-color:#ff5f8f;background:#fff0f5}\n.dxr{display:flex;align-items:center;gap:6px;padding:5px 0;border-bottom:1px dashed #f3d6e0}.dxn{flex:1;font-size:13px;color:#4a3340}.dx{width:26px;height:26px;border-radius:8px;border:1px dashed #e7c2d0;color:#d9b3c2;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700}.dx.on{border:1px solid #ff8fb1;background:#fff0f5;color:#ff5f8f}.dx.H.on{background:linear-gradient(135deg,#f5b942,#ff5f8f);color:#fff;border-color:#f5b942}\n.rk{font-size:10.5px;border-radius:8px;padding:1px 7px;color:#fff;font-weight:700;white-space:nowrap}.rk.高{background:#ff5f8f}.rk.中{background:#f5a742}.rk.低{background:#5fb58f}\n.mine{font-size:10.5px;border-radius:8px;padding:1px 6px;background:#efe6ff;color:#8a5ad8;white-space:nowrap}\n.usebox{margin-top:8px;padding-top:8px;border-top:1px dashed #ffd2df}.usebox label{display:block;font-size:12px;color:#b48a9b;margin-bottom:4px}.usebox textarea{margin-top:4px;min-height:64px}.item .usebox .ops{margin-top:8px}.rar.A{background:#4a8fd8}.rar.S{background:linear-gradient(135deg,#f5b942,#ff5f8f)}\n.item .ops{display:flex;gap:8px}\n.item .ops .btn{flex:1;min-height:36px;font-size:13px}\n.fold{background:#fff;border:1px solid #ffe0ea;border-radius:14px;margin-bottom:8px;overflow:hidden}\n.fold .fh{width:100%;display:flex;align-items:center;gap:8px;padding:12px;border:0;background:transparent;font:inherit;text-align:left;cursor:pointer;min-height:48px}\n.fold .tri{display:inline-block;font-size:11px;color:#ff5f8f;transition:transform .15s}.fold.open .tri{transform:rotate(90deg)}\n.fold .ft{font-weight:700;font-size:14px;flex:none}.fold .fn{flex:none;font-size:11px;font-weight:700;color:#fff;background:#ff8fb1;border-radius:9px;padding:1px 7px;min-width:18px;text-align:center}\n.fold .fs{flex:1;min-width:0;font-size:12px;color:#b48a9b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.fold .fb{padding:0 12px 10px;border-top:1px dashed #ffe0ea}\n.rowi{padding:8px 0;border-bottom:1px solid #fff0f5}.rowi:last-child{border-bottom:0}\n.ri2{display:flex;align-items:center;gap:6px}.ri2 .nmx{flex:1;min-width:0;font-size:13.5px;line-height:1.4;word-break:break-all}\n.btn.sm{flex:none;min-height:32px;padding:0 10px;font-size:12px;border-radius:10px}\n.tag2{flex:none;font-size:11px;color:#ff5f8f;background:#fff0f5;border-radius:8px;padding:3px 8px}\n.gchip{display:inline-block;font-size:12.5px;background:#fff7fa;border:1px solid #ffe0ea;border-radius:10px;padding:5px 9px;margin:6px 6px 0 0}.gchip b{color:#ff5f8f}\n.gchip.SSR{border-color:#f5b942;background:#fff8e8}.gchip.SR{border-color:#b08fe9}\n.linkbtn{display:block;margin:10px auto 2px;border:0;background:transparent;color:#ff5f8f;font:inherit;font-size:12.5px;cursor:pointer;padding:6px}\n.empty{text-align:center;color:#b48a9b;font-size:13px;padding:24px 0}\npre{white-space:pre-wrap;word-break:break-all;background:#fff;border:1px solid #ffe0ea;border-radius:12px;padding:10px;font-size:13px;font-family:inherit}\n.toast{margin-top:10px;font-size:12px;color:#2e9c6a;text-align:center;min-height:16px}\n\n.qf{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}\n.qf .btn{flex:1;min-height:32px;font-size:12px;padding:0 6px}\n.gacha{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:10px}\n.gcard{aspect-ratio:3/4;border-radius:10px;perspective:600px}\n.gin{position:relative;width:100%;height:100%;transition:transform .5s;transform-style:preserve-3d}\n.gcard.flip .gin{transform:rotateY(180deg)}\n.gf,.gb{position:absolute;inset:0;border-radius:10px;display:flex;align-items:center;justify-content:center;backface-visibility:hidden;font-weight:800;font-size:13px}\n.gf{background:linear-gradient(135deg,#3a2a33,#6b4a5a);color:#ffb3c8;font-size:18px}\n.gb{transform:rotateY(180deg);color:#fff;text-align:center;padding:4px}\n.gb small{display:block;font-size:9.5px;font-weight:600;line-height:1.25;margin-top:3px;opacity:.95}\n.gb.N{background:#9aa3ad}.gb.R{background:#4a8fd8}.gb.SR{background:#a35ad8}.gb.SSR{background:linear-gradient(135deg,#f5b942,#ff5f8f);box-shadow:0 0 14px #f5b942}\n.pity{font-size:12px;color:#b48a9b;margin-top:6px}\n.rand{border:2px dashed #ff8fb1}\n\n/* ===== 首页（整理版） ===== */\n.hero{background:linear-gradient(135deg,#fff,#fff0f5);border:1px solid #ffe0ea;border-radius:16px;padding:12px;margin-bottom:10px}\n.hero .when{display:flex;flex-wrap:wrap;gap:2px 12px;font-size:12.5px;color:#7a5a68}\n.hero .when b{color:#3a2a33}\n.hero .money{display:flex;align-items:baseline;gap:8px;margin:6px 0 8px}\n.hero .money{border:0;background:transparent;font:inherit;cursor:pointer;padding:0;text-align:left;width:100%}\n.hero .mv{font-size:26px;font-weight:800;color:#ff5f8f;letter-spacing:.5px}.hero .mv.neg{color:#d0342c}\n.rowi.dim{opacity:.5}.ri2 b.plus{color:#2e9c6a;flex:none;min-width:78px}.ri2 b.minus{color:#d0342c;flex:none;min-width:78px}.ri2 small{color:#b48a9b;font-size:11px}.hero .ml{font-size:12px;color:#b48a9b}\n.lvline{display:flex;align-items:center;gap:6px;width:100%;border:0;background:rgba(255,255,255,.7);border-radius:10px;padding:6px 8px;font:inherit;font-size:12px;color:#8a5a78;cursor:pointer;text-align:left}\n.lvline b{color:#ff5f8f}.lvline .gauge{flex:1;margin:0;height:6px}.lvline small{font-size:10.5px;color:#b48a9b}.lvline .go{color:#ff8fb1;font-size:16px;line-height:1}\n.ordercard{background:#fff;border:1.5px solid #ff8fb1;border-radius:16px;padding:10px 12px;margin-bottom:10px}\n.ordercard .ol{font-size:13px;word-break:break-all}.ordercard .ol b{color:#3a2a33}\n.ordercard .rem{font-size:12.5px;color:#ff5f8f;font-weight:700;margin-top:2px}\n.ordercard .oops{display:flex;gap:6px;margin-top:8px}.ordercard .oops .btn{flex:1;min-height:34px;font-size:12px;padding:0 4px;white-space:nowrap}\n.qa{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-bottom:8px}\n.rel.gone,.rel.shell{background:#2a1a20;border-color:#3a2530}.rel.gone .nm,.rel.shell .nm{color:#f3dbe3}.rel.gone .meta,.rel.shell .meta{color:#b8949f}.rel.gone .av,.rel.shell .av{background:#1a1014!important;font-size:18px}.rel .fx{font-size:12px;color:#cfb3bc;line-height:1.6;margin-top:6px;border-top:1px dashed #4a3540;padding-top:6px}.rel .fx b{display:block;color:#f3dbe3;font-size:11px;margin-bottom:2px}.rel .dth{font-size:12px;color:#e8c9d2;line-height:1.6;margin-top:6px;font-style:italic}\n.nk .vh{font-weight:700;color:#7a5a1e}.nk .vh small{font-weight:400;color:#b08a99;font-size:11px}.nk .vs{font-size:13px;color:#5a4450;margin:4px 0;line-height:1.55}.nk .vm{font-size:12px;color:#7a5a68;line-height:1.6}.nk .ops{display:flex;gap:6px;margin-top:6px;flex-wrap:wrap}.vmk span.gd{background:#2a2216;color:#f1d48a}.rel.fallen{background:linear-gradient(135deg,#2a2216,#3a2c18);border-color:#5a4520}.rel.fallen .nm{color:#f6e2b0}.rel.fallen .meta{color:#c9b083}.rel.fallen .av{background:#1a140c!important;font-size:18px}.rel.fallen .stg{background:#e6c26b;color:#2a2216}\n.jk .vh{font-weight:700;color:#3a2230}.jk .vh small{font-weight:400;color:#b08a99;font-size:11px}.jk .vs{font-size:13px;color:#5a4450;margin:4px 0;line-height:1.55}.jk .vm{font-size:12px;color:#7a5a68;line-height:1.6}.jk .vw{font-size:12px;color:#d0342c;margin-top:4px}.jk .ops{display:flex;gap:6px;margin-top:6px;flex-wrap:wrap}\n.vk .vh{font-weight:700;color:#8b1a2b}.vk .vh small{font-weight:400;color:#b08a99;font-size:11px}.vk .vs{font-size:13px;color:#5a4450;margin:4px 0;line-height:1.55}.vk .vm{font-size:12px;color:#7a5a68;line-height:1.6}.vk .vw{font-size:12px;color:#d0342c;margin-top:4px}.vk .ops{display:flex;gap:6px;margin-top:6px}.vmk{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.vmk span{font-size:12px;background:#fff0f3;border-radius:10px;padding:2px 8px;color:#8b1a2b}.vmk span.sh{background:#2a1a20;color:#ffb3c4}.vl{font-size:12px;color:#5a4450;border-top:1px dashed #ffd6e2;padding:6px 0}.vl small{color:#b08a99}\n.rc .rch{display:flex;justify-content:space-between;align-items:baseline;gap:6px}.rc .rch small{color:#b08a99;font-size:11px}.rc .rcw{font-size:12px;color:#c0507a;margin:3px 0}.rc .rct{white-space:pre-wrap;font-size:13px;line-height:1.55;color:#5a4450}.rc .rcm{display:flex;flex-direction:column;gap:2px;margin-top:6px;font-size:12px;color:#7a5a68;background:#fff5f8;border-radius:10px;padding:6px 8px}.rc .rcm b{color:#c0507a}.rc textarea{width:100%;min-height:120px;font:inherit;font-size:13px}.rc .ops{display:flex;gap:6px;margin-top:6px}.rc.chap{border-left:3px solid #ff8fb1}.rcst{font-size:13px;color:#5a4450;line-height:1.6}\n.qa button{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;border:1px solid #ffe0ea;background:#fff;border-radius:14px;min-height:62px;font:inherit;font-size:12px;color:#7a5a68;cursor:pointer}\n.qa button i{font-style:normal;font-size:20px;line-height:1.1}\n.qa button:active{transform:scale(.96)}.qa button:disabled{opacity:.55}\n.qa em{position:absolute;top:4px;right:8px;font-style:normal;min-width:16px;height:16px;line-height:16px;border-radius:8px;background:#e0245e;color:#fff;font-size:10px;font-weight:700;padding:0 4px}\n.qa em.n{background:#ff8fb1}\n.ffrow{display:flex;align-items:center;gap:6px;margin-bottom:10px;font-size:12px;color:#b48a9b}\n.ffrow span{flex:1}\n.ffrow button{border:1px solid #ffd2df;background:#fff;color:#d4547f;border-radius:12px;min-height:30px;padding:0 12px;font:inherit;font-size:12px;cursor:pointer}\n.fold.hf .fh{min-height:44px;padding:10px 12px}\n.fold.hf .recent{margin:8px 0 2px}\n.rec{background:transparent;border:0;padding:0;margin:0}\n.tabs{position:sticky;top:0;z-index:5;background:#fff5f8;padding:8px 0 6px;margin:0 -2px 8px}\n\n/* 今日 / 评价 */\n.rec .rh{font-size:12.5px;font-weight:700;color:#d4547f;margin:10px 0 2px}.rec .rh small{font-weight:400;color:#b48a9b;margin-left:4px}\n.risk{display:inline-block;font-size:10.5px;border-radius:6px;padding:0 5px;margin-right:4px}.risk.低{background:#e6f7ee;color:#2e9c6a}.risk.中{background:#fff6dd;color:#b8860b}.risk.高{background:#ffe3e3;color:#d0342c;font-weight:700}\n.ri.task .tt{flex:none;font-size:11px;border-radius:8px;padding:2px 6px;background:#fff0f5;color:#d4547f}.ri.task .tt.hot{background:#ffe3e3;color:#d0342c}.ri.task.done{opacity:.6}\n.rvh{display:flex;align-items:center;gap:8px;font-size:13px}.rvh small{margin-left:auto;color:#b48a9b;font-size:11px}.stars{color:#f5a623;letter-spacing:1px}.stars i{font-style:normal;color:#e6d5dc}\n.rvt{font-size:13px;color:#5a4450;margin-top:3px;line-height:1.5}\n.lvline .newrv{font-style:normal;font-size:10.5px;background:#f5a623;color:#fff;border-radius:8px;padding:0 6px}\n\n/* 全屏手机（酒馆助手脚本打开） */\nhtml.ov,html.ov body{height:100%;overflow:hidden}\nhtml.ov .wrap{max-width:none;margin:0;height:100%}\nhtml.ov #toggle{display:none}\nhtml.ov .phone{display:block;margin:0;height:100%;padding:0;border-radius:0;background:transparent;box-shadow:none}\nhtml.ov .screen{height:100%;display:flex;flex-direction:column;border-radius:0}\nhtml.ov #view{flex:1;min-height:0;display:flex;flex-direction:column;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n.xbtn{display:none;border:none;background:#ffe9f0;color:#ff5f8f;border-radius:10px;min-width:30px;height:20px;font-size:12px;font-weight:700;cursor:pointer}\nhtml.ov .xbtn{display:inline-block;height:28px;min-width:64px;font-size:13px;border-radius:14px}\nhtml.ov .xbtn.thb{min-width:36px;padding:0 8px}\nhtml.ov .notch{height:40px;padding:0 10px 0 16px}\n.notch{gap:8px}\n/* 状态卡 */\n.stat .when{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:12.5px;color:#7a5a68;margin-bottom:6px}\n.stat .when b{color:#3a2a33}\n.lvrow{display:flex;align-items:center;gap:6px;width:100%;border:none;background:linear-gradient(135deg,#fff0f5,#f3ecff);border-radius:12px;padding:6px 10px;margin-bottom:8px;font-size:12px;color:#8a5a78;cursor:pointer;text-align:left}\n.lvrow b{color:#ff5f8f;font-size:14px}.lvrow .gauge{flex:1;margin:0;height:7px}.lvrow small{font-size:10.5px;color:#b48a9b}.lvrow em{font-style:normal;background:#ff5f8f;color:#fff;border-radius:8px;padding:0 6px;font-size:10.5px;font-weight:700}\n.gauge.lv i{background:linear-gradient(90deg,#b08fe9,#ff5f8f)}\n.attr{background:#fff;border:1px solid #ffe0ea;border-radius:12px;padding:9px 11px;margin-bottom:6px}\n.attr .t{display:flex;align-items:center;gap:6px;font-weight:700}.attr .t span:nth-child(2){flex:1}\n.attr .rk2{font-size:12px;background:#3a2a33;color:#fff;border-radius:7px;padding:0 7px}\n.attr .pm{display:flex;gap:4px}.attr .pm button{border:none;border-radius:9px;min-width:30px;height:28px;font-weight:800;cursor:pointer;background:#ffe9f0;color:#ff5f8f}.attr .pm button.p{background:#ff5f8f;color:#fff}\n.perk{font-size:12.5px;padding:3px 0;color:#8a6a78}.perk.ok{color:#3a2a33}.perk b{display:inline-block;min-width:38px;color:#ff5f8f}\n.casino{background:#1f3a2e;color:#e8f5ee;border-radius:14px;padding:12px;margin-bottom:10px}\n.casino .bal{font-size:13px;opacity:.85}.casino .res{font-size:22px;text-align:center;min-height:40px;margin:8px 0;font-weight:800}\n.casino .chips .chip{background:#2c5241;color:#e8f5ee;border-color:#3d6b55}.casino .chips .chip.on{background:#f5b942;color:#3a2a33}\n.casino .btn{flex:1;min-height:40px}.casino .log{font-size:12px;opacity:.85;max-height:120px;overflow:auto}\n.sgp .chip[disabled]{opacity:.4}.sgp select{background:#2c5241;color:#e8f5ee;border:1px solid #3d6b55;border-radius:10px;padding:4px 8px;font-size:14px}\n.sgw{display:flex;align-items:center;gap:8px;background:#17302a;border-radius:12px;padding:8px;margin-bottom:8px}.sgw.pick{display:block}.sgw small{font-size:11px;opacity:.75}\n.sga{flex:none;width:36px;height:36px;border-radius:50%;background:#f5b942;color:#3a2a33;font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center}\n.sgt{flex:1;min-width:0}.sgs{background:#fff;color:#3a2a33;border-radius:10px 10px 10px 2px;padding:6px 9px;font-size:13px;line-height:1.4;display:inline-block;margin-top:2px}\n.sgs.pop{animation:sgpop .35s ease}@keyframes sgpop{0%{transform:scale(.85);opacity:.3}100%{transform:scale(1);opacity:1}}\n.stage{display:flex;justify-content:center;align-items:center;min-height:86px;margin:6px 0}\n.reels{display:flex;gap:8px}.reel{width:62px;height:70px;border-radius:12px;background:#0f2019;border:2px solid #f5b942;font-size:36px;display:flex;align-items:center;justify-content:center}.reel.stop{animation:sgpop .25s ease}\n.reels.near .reel:last-child{animation:sgshake .12s linear 6}@keyframes sgshake{0%,100%{transform:translateX(0)}25%{transform:translateX(-3px)}75%{transform:translateX(3px)}}\n.rl{display:flex;align-items:center;gap:14px}.wheel{font-size:54px;display:inline-block}.wheel.spin{animation:sgspin .5s linear infinite}@keyframes sgspin{to{transform:rotate(360deg)}}\n.rn{min-width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;background:#333;color:#fff;border:2px solid #f5b942}.rn.r{background:#c0392b}.rn.b{background:#1b1b1b}.rn.g{background:#1e8449}.rn.stop{animation:sgpop .3s ease}\n.dice{display:flex;gap:10px;font-size:52px}.dice span{display:inline-block}.dice .roll{animation:sgspin .25s linear infinite}.dice .stop{animation:sgpop .25s ease}\n.bj{width:100%}.bjr{display:flex;align-items:center;gap:6px;margin:4px 0;flex-wrap:wrap}.bjr small{width:64px;font-size:12px;opacity:.85}\n.kbx{margin:8px 0}.kbe{background:#17302a;border-radius:10px;padding:8px 10px;font-size:13.5px;line-height:1.5;margin:6px 0}.kbl{font-size:13px;line-height:1.5;opacity:.9;margin:4px 0;padding-left:8px;border-left:2px solid #f5b942}\n.kbo{display:flex;flex-direction:column;gap:6px;margin:6px 0}.kbo .btn{min-height:38px}\n.kbo.gprow{flex-direction:row;flex-wrap:wrap}.kbo.gprow .btn{flex:1 1 30%;width:auto;min-width:0;padding:8px 6px}.kbcol{display:flex;flex-direction:column;gap:6px}.kbm{font-size:13px;line-height:1.6;margin:6px 0}.kbm b{display:block;margin-bottom:2px}\n.kbdeep{border-top:1px dashed rgba(255,255,255,.18);padding-top:6px;margin-top:2px;align-items:center}.kbdeep small{opacity:.75;margin-right:4px;font-size:12px}\n.kbbar{margin:8px 0}.kbtrack{position:relative;height:22px;border-radius:11px;overflow:hidden;display:flex}.kbtrack .z1{flex:35;background:#4a6b8a}.kbtrack .z2{flex:30;background:#3fa36b}.kbtrack .z3{flex:35;background:#b5503c}.kbtrack i{position:absolute;top:-2px;width:6px;height:26px;margin-left:-3px;background:#fff;border-radius:3px;box-shadow:0 0 6px rgba(0,0,0,.5)}\n.cd{display:inline-flex;align-items:center;justify-content:center;width:38px;height:52px;border-radius:7px;background:#fff;color:#222;font-weight:800;font-size:15px;animation:sgpop .25s ease}.cd.red{color:#c0392b}.cd.back{background:#7a1f3d;color:#f5b942;font-size:26px}\n.recent{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0 2px}\n.recent span{font-size:11px;background:#fff0f5;color:#c2457a;border-radius:8px;padding:1px 7px}\n/* 秘密页 */\n.gauge{height:10px;border-radius:6px;background:#ffe0ea;overflow:hidden;margin:6px 0 2px}\n.gauge i{display:block;height:100%;border-radius:6px;background:linear-gradient(90deg,#ffb3c8,#ff5f8f)}\n.gauge.d i{background:linear-gradient(90deg,#f5c842,#ff7a3d,#e0245e)}\n.rel{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-bottom:8px}\n.rel .top{display:flex;align-items:center;gap:10px}\n.rel .av{width:38px;height:38px;font-size:16px}\n.rel .nm{font-size:15px}\n.rel .meta{font-size:12px;color:#8a6a78;display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center}\n.stg{font-size:11px;background:#ff5f8f;color:#fff;border-radius:8px;padding:0 7px;font-weight:700}\n.dg{color:#e0245e;letter-spacing:1px;font-size:12px}\n.sec2{background:#fff;border:1px solid #ffe0ea;border-left:4px solid #ff8fb1;border-radius:12px;padding:9px 11px;margin-bottom:6px;font-size:13px;line-height:1.55}\n.sec2 .th{display:inline-block;margin-top:4px;font-size:11px;background:#fff3e6;color:#c26a1a;border-radius:8px;padding:1px 7px}\n.sec2.q{border-left-color:#b08fe9;color:#7a5a98}\n/* 地图上的人 */\n.map .d .who{display:flex;flex-wrap:wrap;justify-content:center;gap:2px;margin-top:2px}\n.map .d .who b{font-size:9.5px;font-weight:700;color:#fff;border-radius:6px;padding:0 4px;line-height:1.5}\n.map .d.here{box-shadow:0 0 0 2px #ff5f8f inset}\n.pl .who2{font-size:11.5px;color:#c2457a;margin-top:4px}\n.pl.here{border-color:#ff8fb1;box-shadow:0 0 0 1px #ff8fb1 inset}\n/* ===== 改版：底部导航 / 待处理 / 她们 / 人物页 / 背包 / 更多 ===== */\n#nav{display:none;grid-template-columns:repeat(5,1fr);background:#fff;border-top:1px solid #ffe0ea;padding:2px 2px calc(2px + env(safe-area-inset-bottom))}\n#nav.on{display:grid}\nhtml.ov #nav{flex:none}\n#nav button{position:relative;border:0;background:transparent;font:inherit;color:#a8879a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;padding:4px 0;min-height:52px;cursor:pointer;font-size:11px}\n#nav button i{font-style:normal;font-size:21px;line-height:1.25;filter:grayscale(.7);opacity:.7}\n#nav button.on{color:#ff5f8f;font-weight:700}#nav button.on i{filter:none;opacity:1}\n#nav em{position:absolute;top:3px;left:calc(50% + 7px);font-style:normal;min-width:16px;height:16px;line-height:16px;border-radius:8px;background:#e0245e;color:#fff;font-size:10px;font-weight:700;padding:0 4px}\n.hero .when{align-items:center}\n.hero .when .plc{border:0;background:transparent;font:inherit;font-size:12.5px;color:#7a5a68;padding:0;cursor:pointer;text-decoration:underline dotted #ffb3c8;text-underline-offset:3px}\n.hero .when .ffb{margin-left:auto;border:1px solid #ffd2df;background:#fff;color:#d4547f;border-radius:10px;min-width:34px;min-height:28px;font-size:13px;cursor:pointer}\n.hero .when .ffb.on{background:#ff5f8f;color:#fff;border-color:#ff5f8f}\n.ffpop{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:6px 0 2px}\n.ffpop button{flex:1;border:1px solid #ffd2df;background:#fff;color:#d4547f;border-radius:12px;min-height:34px;font:inherit;font-size:12.5px;cursor:pointer}\n.ibh{display:flex;align-items:center;gap:6px;font-size:13.5px;font-weight:700;margin:14px 2px 8px;color:#3a2a33}\n.ibh .fn{font-size:11px;font-weight:700;color:#fff;background:#ff5f8f;border-radius:9px;padding:1px 7px}\n.ib{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-bottom:8px}\n.ib .ih{display:flex;align-items:center;gap:8px}\n.ib .ic{flex:none;font-size:18px;line-height:1.3;align-self:flex-start}\n.ib.row .ic{align-self:center}\n.vtop{text-align:center;font-size:13px;margin:4px 0 8px}.vg{margin:6px 0}.vgh{font-size:12px;color:#a36;margin:6px 0 4px}.vgh small{color:#999;font-weight:400}.vrow{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:6px 0;border-bottom:1px dashed #f3d6e0}.vrow small{display:block;color:#999;font-size:11px}\n.sec.pm{border:1px solid #f5d98a;background:#fffaf0;border-radius:12px;padding:8px 10px}\n.gm{display:flex;gap:6px;align-items:flex-start;margin:4px 0}.gm .av{width:28px;height:28px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font-size:12px}.gm .gn{font-size:11px;color:#a36;margin:0 0 2px 2px}.gm>div{min-width:0;max-width:82%}.gm .bb{margin:0;max-width:none;display:inline-block}\n.bigok{text-align:center;font-weight:800;color:#d4a017;font-size:16px;margin-top:6px;opacity:0;transform:scale(.6);transition:all .35s}.bigok.go{opacity:1;transform:scale(1.15);text-shadow:0 0 10px #ffe08a}\n.ib.rare{border-color:#c9a7ff;background:linear-gradient(135deg,#fff,#f6efff)}\n.risk.稀{background:#efe6ff;color:#7a4fd0}\n.ib .it{flex:1;min-width:0;font-size:13.5px;font-weight:700;line-height:1.4;color:#3a2a33}\n.ib .it small{display:block;font-weight:400;font-size:12px;color:#9a7a88;margin-top:2px;line-height:1.45}\n.ib .it small .risk{margin-right:4px}\n.ib .iq{font-size:12.5px;color:#6a4a58;margin-top:6px;line-height:1.55;background:#fff5f8;border-radius:10px;padding:6px 9px}\n.ib .isub{font-size:12px;color:#7a5a68;margin-top:4px;line-height:1.5}\n.ib .iw{font-size:12px;color:#d0342c;margin-top:4px}\n.ib .ops{display:flex;gap:6px;margin-top:8px}.ib .ops .btn{flex:1;min-height:36px;font-size:13px}\n.ib .btn.sm{min-height:32px}.ib .btn.x{min-width:32px;padding:0 8px}\n.ib .tt{flex:none;font-size:11px;border-radius:8px;padding:2px 6px;background:#fff0f5;color:#d4547f;font-weight:700}.ib .tt.hot{background:#ffe3e3;color:#d0342c}\n.ib.ev{border-color:#ffb3c8}\n.ib.dl{border-color:#e2c7d0;background:#fffafb}\n.ibempty{text-align:center;color:#b48a9b;font-size:12.5px;padding:10px 0 6px}\n.rline{display:flex;align-items:center;gap:8px;width:100%;border:1px solid #ffe0ea;background:#fff;border-radius:14px;padding:12px;margin-bottom:8px;font:inherit;font-size:12.5px;color:#7a5a68;cursor:pointer;text-align:left;min-height:46px}\n.rline b{flex:none;color:#3a2a33;font-size:14px}.rline span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.rline .go{flex:none;color:#ff8fb1;font-style:normal;font-size:16px}\n.rline .bd{font-style:normal;flex:none;min-width:16px;height:16px;line-height:16px;border-radius:8px;background:#e0245e;color:#fff;font-size:10px;padding:0 4px;text-align:center}\n.rline.dkl{background:#2a1a20;border-color:#3a2530;color:#cfb3bc}.rline.dkl b{color:#f3dbe3}\n.fold .fh{color:inherit}\n.fold.flat .fh0{display:flex;align-items:center;gap:8px;padding:12px 12px 4px;font-weight:700;font-size:14.5px}\n.fold.flat .fh0 .fn{font-size:11px;font-weight:700;color:#fff;background:#ff8fb1;border-radius:9px;padding:1px 7px}\n.fold.flat .fb{border-top:0}\n.dgl{display:flex;align-items:center;gap:8px;font-size:12.5px;color:#7a5a68;margin:2px 2px 10px}.dgl span{flex:none}.dgl .gauge{flex:1;margin:0}.dgl b{flex:none;font-size:12px;color:#d4547f}\n.pp{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-bottom:8px;cursor:pointer}\n.pp:active{transform:scale(.98)}\n.pp .av{width:42px;height:42px;font-size:18px}\n.pp .tx{flex:1;min-width:0}.pp .nm{font-size:15px}\n.pp .meta{font-size:11.5px;color:#9a7a88;display:flex;gap:6px;flex-wrap:wrap;margin-top:1px}.pp .meta .dg{color:#d0342c}\n.pp .gauge{margin-top:5px;height:4px}\n.pp .fv{flex:none;text-align:center;font-weight:800;color:#ff5f8f;font-size:16px;min-width:34px}.pp .fv small{display:block;font-size:10px;color:#b48a9b;font-weight:400}\n.pp .go{flex:none;font-style:normal;color:#b8949f;font-size:16px}\n.pp.gone,.pp.shell{background:#2a1a20;border-color:#3a2530}.pp.gone .nm,.pp.shell .nm{color:#f3dbe3}.pp.gone .meta,.pp.shell .meta{color:#b8949f}.pp.gone .av,.pp.shell .av{background:#1a1014}\n.pp.fallen{background:#2e2618;border-color:#5a4a28}.pp.fallen .nm{color:#f1d48a}.pp.fallen .meta{color:#c9b68a}.pp.fallen .av{background:#1e1810}.pp.fallen .fv{color:#e6c26b}\n.pp .stg,.gh .stg{vertical-align:2px}\n.gh{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #ffe0ea;border-radius:16px;padding:12px}\n.gh .av{width:54px;height:54px;font-size:22px}\n.gh .nm{font-size:18px;font-weight:700}\n.gh .meta{font-size:12px;color:#9a7a88;display:flex;gap:8px;flex-wrap:wrap;margin-top:2px}.gh .meta .dg{color:#d0342c}\n.gh .gauge{margin-top:6px;height:6px}\n.gh .fv{flex:none;text-align:center;font-weight:800;color:#ff5f8f;font-size:22px}.gh .fv small{display:block;font-size:10.5px;color:#b48a9b;font-weight:400}\n.gh.fallen{background:#2e2618;border-color:#5a4a28}.gh.fallen .nm{color:#f1d48a}.gh.fallen .meta{color:#c9b68a}.gh.fallen .av{background:#1e1810}.gh.fallen .stg{color:#e6c26b}\n.dth.fl{margin-top:8px;font-size:12.5px;color:#7a6a4a;line-height:1.6}\n.gact{display:flex;gap:6px;margin:10px 0 2px}.gact .btn{flex:1;min-height:42px}\n.gsec{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-top:10px}\n.gsec h4{font-size:13px;margin:0 0 6px;color:#d4547f}\n.gsec .ln{font-size:12.5px;color:#5a4450;line-height:1.75}.gsec .ln b{font-weight:700}.gsec .mu,.mu{color:#b48a9b}\n.gsec .thr{color:#d0342c;font-size:11.5px}\n.gsec.gp textarea{margin-top:6px}\n.evr{display:flex;gap:10px;align-items:flex-start;padding:7px 0;border-top:1px dashed #ffe0ea;font-size:13.5px;color:#3a2a33}.evr:first-of-type{border-top:0}\n.evr .n{flex:none;width:24px;height:24px;border-radius:50%;background:#ffe9f0;color:#d4547f;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center}\n.evr.done .n{background:#ff5f8f;color:#fff}.evr.cur .n{background:#ffd58a;color:#7a5a1e}\n.evr.lock{color:#b48a9b}.evr.brk{color:#9a8a90}\n.evr small{display:block;font-size:11.5px;color:#9a7a88;margin-top:1px}\n.mgrp{margin-top:6px;border:1px solid #f3d3df;border-radius:12px;overflow:hidden}.mgh{display:flex;justify-content:space-between;align-items:center;width:100%;border:0;background:#fff6f9;color:#c04a78;font:inherit;font-size:13px;font-weight:600;padding:9px 12px;cursor:pointer;text-align:left}.mgh small{font-weight:400;color:#a07a8a;font-size:11px}.mgh.on{background:#ffe9f1}.mgrp.lk .mgh{color:#b8a0aa}.mgb{padding:8px 10px}.msum{margin-top:8px;font-size:12px;color:#c04a78}\n.tilt{display:flex;align-items:center;gap:8px;font-size:12px;margin-top:4px}.tilt .tb{flex:1;height:8px;border-radius:4px;background:linear-gradient(90deg,#4a5a8a,#e9e3ea,#ff8fb8);position:relative}.tilt .tb i{position:absolute;top:-4px;width:16px;height:16px;border-radius:50%;background:#fff;border:2px solid #d4547f;transform:translateX(-50%)}\n.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:0 0 10px}\n.seg::-webkit-scrollbar{display:none}\n.seg button{min-width:0;border:1px solid #ffc6d6;background:#fff;color:#d4547f;border-radius:16px;padding:6px 4px;font:inherit;font-size:13px;cursor:pointer;min-height:36px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.seg button.on{background:#ff5f8f;color:#fff;border-color:#ff5f8f}\n.seg button b{font-size:11px;margin-left:4px;opacity:.85}\n.gbx .nm2 small{font-weight:400;font-size:11.5px;color:#b48a9b;margin-left:auto}\n.rg{flex:none;font-size:11px;font-weight:700;border-radius:8px;padding:1px 6px;border:1px solid #e0d0d8;color:#8a6a78;background:#fff}.rg.SSR{color:#b8860b;border-color:#f5b942;background:#fff8e8}.rg.SR{color:#8a5ad8;border-color:#b08fe9}.rg.R{color:#3a7ac8;border-color:#9cc3ee}\n.kp{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:10px 12px;margin-bottom:8px}\n.kp .t{font-weight:700;font-size:14px;color:#3a2a33}.kp .s{font-size:11.5px;color:#9a7a88;margin-top:2px}.kp .f{font-size:12.5px;color:#6a4a58;margin-top:6px;line-height:1.6;font-style:italic}\n.item.prem{border-color:#f5b942;background:#fffaf0}.lockd label{color:#b48a9b}\n.mrow{display:flex;align-items:center;gap:12px;width:100%;border:1px solid #ffe0ea;background:#fff;border-radius:14px;padding:12px;margin-bottom:8px;font:inherit;font-size:14.5px;color:#3a2a33;cursor:pointer;text-align:left;min-height:56px}\n.mrow i{font-style:normal;font-size:22px;flex:none}.mrow span{flex:1;min-width:0;font-weight:700}.mrow small{display:block;font-weight:400;color:#b48a9b;font-size:12px;margin-top:1px}.mrow .go{flex:none;color:#ff8fb1;font-weight:400}\n\n/* ===== 夜间（build 自动生成） ===== */\nhtml.dk body{color:#eee7eb}\nhtml.dk .pill{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff}\nhtml.dk .phone{background:#1d1a1f}\nhtml.dk .screen{background:#2b2224}\nhtml.dk .notch{color:#bea4af;background:#3b2e36}\nhtml.dk .bar{background:#3b2e36;border-bottom:1px solid #693f4d}\nhtml.dk .bar h1{color:#ef8eab}\nhtml.dk .bar small{color:#c4a3b0}\nhtml.dk .icon-btn{background:#50303a;color:#ef8eab}\nhtml.dk .card{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .av{color:#fff}\nhtml.dk .rl{color:#c4a3b0}\nhtml.dk .tag{background:#50303a;color:#e495b0}\nhtml.dk .rate{color:#ef8eab}\nhtml.dk .orderbox{background:#3b2e36;border:1px dashed #ffb3c8}\nhtml.dk .orderbox span{color:#c4a3b0}\nhtml.dk .btn.main{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff}\nhtml.dk .btn.sub{background:#50303a;color:#e495b0}\nhtml.dk .chip{border:1px solid #693f4b;background:#3b2e36;color:#e495b0}\nhtml.dk .chip.on{background:#ff5f8f;color:#fff;border-color:#ff5f8f}\nhtml.dk input,html.dk textarea,html.dk select{border:1px solid #693f4b;background:#3b2e36;color:#eee7eb}\nhtml.dk .outfit{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .note{color:#c4a3b0}\nhtml.dk .total{color:#ef8eab}\nhtml.dk .card.sel{border:2px solid #ff5f8f;background:#50303a}\nhtml.dk .ck{border:2px solid #693f4b;background:#3b2e36;color:#fff}\nhtml.dk .card.sel .ck{background:#ff5f8f;border-color:#ff5f8f}\nhtml.dk .btn.on{background:#ff5f8f;color:#fff}\nhtml.dk .stat{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .stat b{color:#ef8eab}\nhtml.dk .btn .bd,html.dk .th .bd{background:#e0245e;color:#fff}\nhtml.dk .rec{background:linear-gradient(135deg,#3b2e36,#50303a);border:1px solid #693f4d}\nhtml.dk .rec h3{color:#ef8eab}\nhtml.dk .rec .ri{border-top:1px dashed #693f4c}\nhtml.dk .rec .ri .tx small{color:#bea4af}\nhtml.dk .th{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .th .tx div{color:#b8a2ac}\nhtml.dk .th .tx b{color:#f0e5eb}\nhtml.dk .bb.her{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .bb.me{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff}\nhtml.dk .inv{background:#504530;border:1px solid #ffd58a}\nhtml.dk .typing{color:#bea4af}\nhtml.dk .sendrow{background:#2b2224}\nhtml.dk .item{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .rar{color:#fff}\nhtml.dk .rar.B{background:#9aa3ad}\nhtml.dk .rar.H{background:linear-gradient(135deg,#ff5f8f,#f5b942,#5fd0ff,#b08fe9)}\nhtml.dk .map .d{border:1px solid #693f4b;background:#3b2e36;color:#c09eac}\nhtml.dk .map .d small{color:#c4a3b0}\nhtml.dk .map .d.on{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff}\nhtml.dk .map .d.on small{color:#ffe6ee}\nhtml.dk .map .home{outline:2px dashed #ff8fb1}\nhtml.dk .pl{border:1px solid #693f4d;background:#3b2e36}\nhtml.dk .pl .dd{color:#bda6b0}\nhtml.dk .pli{border:1px solid #693f4d;background:#3b2e36;color:#eee7eb}\nhtml.dk .pli small{color:#bea4af}\nhtml.dk .pli.on{border-color:#ff5f8f;background:#50303a}\nhtml.dk .dxr{border-bottom:1px dashed #693f4e}\nhtml.dk .dxn{color:#eee7eb}\nhtml.dk .dx{border:1px dashed #e7c2d0;color:#d9b3c2}\nhtml.dk .dx.on{border:1px solid #ff8fb1;background:#50303a;color:#ef8eab}\nhtml.dk .dx.H.on{background:linear-gradient(135deg,#f5b942,#ff5f8f);color:#fff;border-color:#f5b942}\nhtml.dk .rk{color:#fff}\nhtml.dk .rk.高{background:#ff5f8f}\nhtml.dk .rk.中{background:#f5a742}\nhtml.dk .rk.低{background:#5fb58f}\nhtml.dk .mine{background:#3b3050;color:#b99ce8}\nhtml.dk .usebox{border-top:1px dashed #693f4b}\nhtml.dk .usebox label{color:#c4a3b0}\nhtml.dk .rar.A{background:#4a8fd8}\nhtml.dk .rar.S{background:linear-gradient(135deg,#f5b942,#ff5f8f)}\nhtml.dk .fold{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .fold .tri{color:#ef8eab}\nhtml.dk .fold .fn{color:#fff;background:#ff8fb1}\nhtml.dk .fold .fs{color:#c4a3b0}\nhtml.dk .fold .fb{border-top:1px dashed #693f4d}\nhtml.dk .rowi{border-bottom:1px solid #693f4d}\nhtml.dk .tag2{color:#ef8eab;background:#50303a}\nhtml.dk .gchip{background:#2b2225;border:1px solid #693f4d}\nhtml.dk .gchip b{color:#ef8eab}\nhtml.dk .gchip.SSR{border-color:#f5b942;background:#504630}\nhtml.dk .gchip.SR{border-color:#b08fe9}\nhtml.dk .linkbtn{color:#ef8eab}\nhtml.dk .empty{color:#c4a3b0}\nhtml.dk pre{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .toast{color:#3ac385}\nhtml.dk .gf{background:linear-gradient(135deg,#3a2a33,#6b4a5a);color:#ffb3c8}\nhtml.dk .gb{color:#fff}\nhtml.dk .gb.N{background:#9aa3ad}\nhtml.dk .gb.R{background:#4a8fd8}\nhtml.dk .gb.SR{background:#a35ad8}\nhtml.dk .gb.SSR{background:linear-gradient(135deg,#f5b942,#ff5f8f)}\nhtml.dk .pity{color:#c4a3b0}\nhtml.dk .rand{border:2px dashed #ff8fb1}\nhtml.dk .hero{background:linear-gradient(135deg,#3b2e36,#50303a);border:1px solid #693f4d}\nhtml.dk .hero .when{color:#bda6b0}\nhtml.dk .hero .when b{color:#eee7eb}\nhtml.dk .hero .mv{color:#ef8eab}\nhtml.dk .hero .mv.neg{color:#e7938f}\nhtml.dk .ri2 b.plus{color:#3ac385}\nhtml.dk .ri2 b.minus{color:#e7938f}\nhtml.dk .ri2 small{color:#c4a3b0}\nhtml.dk .hero .ml{color:#c4a3b0}\nhtml.dk .lvline{background:rgba(59,46,54,0.7);color:#c09eb3}\nhtml.dk .lvline b{color:#ef8eab}\nhtml.dk .lvline small{color:#c4a3b0}\nhtml.dk .lvline .go{color:#ff8fb1}\nhtml.dk .ordercard{background:#3b2e36;border:1.5px solid #ff8fb1}\nhtml.dk .ordercard .ol b{color:#eee7eb}\nhtml.dk .ordercard .rem{color:#ef8eab}\nhtml.dk .rel.gone,html.dk .rel.shell{background:#2a1a20;border-color:#3a2530}\nhtml.dk .rel.gone .nm,html.dk .rel.shell .nm{color:#f3dbe3}\nhtml.dk .rel.gone .meta,html.dk .rel.shell .meta{color:#c0a0aa}\nhtml.dk .rel.gone .av,html.dk .rel.shell .av{background:#1a1014!important}\nhtml.dk .rel .fx{color:#cfb3bc;border-top:1px dashed #4a3540}\nhtml.dk .rel .fx b{color:#f3dbe3}\nhtml.dk .rel .dth{color:#e8c9d2}\nhtml.dk .nk .vh{color:#f4ede1}\nhtml.dk .nk .vh small{color:#c0a2ae}\nhtml.dk .nk .vs{color:#ede8eb}\nhtml.dk .nk .vm{color:#bda6b0}\nhtml.dk .vmk span.gd{background:#2a2216;color:#f1d48a}\nhtml.dk .rel.fallen{background:linear-gradient(135deg,#2a2216,#3a2c18);border-color:#5a4520}\nhtml.dk .rel.fallen .nm{color:#f6e2b0}\nhtml.dk .rel.fallen .meta{color:#c9b083}\nhtml.dk .rel.fallen .av{background:#1a140c!important}\nhtml.dk .rel.fallen .stg{background:#e6c26b;color:#2a2216}\nhtml.dk .jk .vh{color:#f0e5eb}\nhtml.dk .jk .vh small{color:#c0a2ae}\nhtml.dk .jk .vs{color:#ede8eb}\nhtml.dk .jk .vm{color:#bda6b0}\nhtml.dk .jk .vw{color:#e7938f}\nhtml.dk .vk .vh{color:#f4e1e4}\nhtml.dk .vk .vh small{color:#c0a2ae}\nhtml.dk .vk .vs{color:#ede8eb}\nhtml.dk .vk .vm{color:#bda6b0}\nhtml.dk .vk .vw{color:#e7938f}\nhtml.dk .vmk span{background:#503036;color:#f4e1e4}\nhtml.dk .vmk span.sh{background:#2a1a20;color:#ffb3c4}\nhtml.dk .vl{color:#ede8eb;border-top:1px dashed #693f4b}\nhtml.dk .vl small{color:#c0a2ae}\nhtml.dk .rc .rch small{color:#c0a2ae}\nhtml.dk .rc .rcw{color:#db9bb3}\nhtml.dk .rc .rct{color:#ede8eb}\nhtml.dk .rc .rcm{color:#bda6b0;background:#2b2224}\nhtml.dk .rc .rcm b{color:#db9bb3}\nhtml.dk .rc.chap{border-left:3px solid #ff8fb1}\nhtml.dk .rcst{color:#ede8eb}\nhtml.dk .qa button{border:1px solid #693f4d;background:#3b2e36;color:#bda6b0}\nhtml.dk .qa em{background:#e0245e;color:#fff}\nhtml.dk .qa em.n{background:#ff8fb1}\nhtml.dk .ffrow{color:#c4a3b0}\nhtml.dk .ffrow button{border:1px solid #693f4b;background:#3b2e36;color:#e495b0}\nhtml.dk .tabs{background:#2b2224}\nhtml.dk .rec .rh{color:#e495b0}\nhtml.dk .rec .rh small{color:#c4a3b0}\nhtml.dk .risk.低{background:#30503f;color:#3ac385}\nhtml.dk .risk.中{background:#504730;color:#d7a21f}\nhtml.dk .risk.高{background:#503030;color:#e7938f}\nhtml.dk .ri.task .tt{background:#50303a;color:#e495b0}\nhtml.dk .ri.task .tt.hot{background:#503030;color:#e7938f}\nhtml.dk .rvh small{color:#c4a3b0}\nhtml.dk .stars{color:#f5a623}\nhtml.dk .stars i{color:#e6d5dc}\nhtml.dk .rvt{color:#ede8eb}\nhtml.dk .lvline .newrv{background:#f5a623;color:#fff}\nhtml.dk .xbtn{background:#50303a;color:#ef8eab}\nhtml.dk .stat .when{color:#bda6b0}\nhtml.dk .stat .when b{color:#eee7eb}\nhtml.dk .lvrow{background:linear-gradient(135deg,#50303a,#3c3050);color:#c09eb3}\nhtml.dk .lvrow b{color:#ef8eab}\nhtml.dk .lvrow small{color:#c4a3b0}\nhtml.dk .lvrow em{background:#ff5f8f;color:#fff}\nhtml.dk .gauge.lv i{background:linear-gradient(90deg,#b08fe9,#ff5f8f)}\nhtml.dk .attr{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .attr .rk2{background:#3a2a33;color:#fff}\nhtml.dk .attr .pm button{background:#50303a;color:#ef8eab}\nhtml.dk .attr .pm button.p{background:#ff5f8f;color:#fff}\nhtml.dk .perk{color:#b8a2ac}\nhtml.dk .perk.ok{color:#eee7eb}\nhtml.dk .perk b{color:#ef8eab}\nhtml.dk .casino{background:#1f3a2e;color:#e8f5ee}\nhtml.dk .casino .chips .chip{background:#2c5241;color:#e8f5ee;border-color:#3d6b55}\nhtml.dk .casino .chips .chip.on{background:#f5b942;color:#3a2a33}\nhtml.dk .sgp select{background:#2c5241;color:#e8f5ee;border:1px solid #3d6b55}\nhtml.dk .sgw{background:#17302a}\nhtml.dk .sga{background:#f5b942;color:#3a2a33}\nhtml.dk .sgs{background:#3b2e36;color:#eee7eb}\nhtml.dk .reel{background:#0f2019;border:2px solid #f5b942}\nhtml.dk .rn{background:#333;color:#fff;border:2px solid #f5b942}\nhtml.dk .rn.r{background:#c0392b}\nhtml.dk .rn.b{background:#1b1b1b}\nhtml.dk .rn.g{background:#1e8449}\nhtml.dk .kbe{background:#17302a}\nhtml.dk .kbl{border-left:2px solid #f5b942}\nhtml.dk .kbdeep{border-top:1px dashed rgba(84,84,84,0.18)}\nhtml.dk .kbtrack .z1{background:#4a6b8a}\nhtml.dk .kbtrack .z2{background:#3fa36b}\nhtml.dk .kbtrack .z3{background:#b5503c}\nhtml.dk .kbtrack i{background:#3b2e36}\nhtml.dk .cd{background:#3b2e36;color:#ebebeb}\nhtml.dk .cd.red{color:#e5938b}\nhtml.dk .cd.back{background:#7a1f3d;color:#f5b942}\nhtml.dk .recent span{background:#50303a;color:#de99b6}\nhtml.dk .gauge{background:#50303a}\nhtml.dk .gauge i{background:linear-gradient(90deg,#503039,#ff5f8f)}\nhtml.dk .gauge.d i{background:linear-gradient(90deg,#f5c842,#ff7a3d,#e0245e)}\nhtml.dk .rel{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .rel .meta{color:#b8a2ac}\nhtml.dk .stg{background:#ff5f8f;color:#fff}\nhtml.dk .dg{color:#ef8fad}\nhtml.dk .sec2{background:#3b2e36;border:1px solid #693f4d;border-left:4px solid #ff8fb1}\nhtml.dk .sec2 .th{background:#504030;color:#e69852}\nhtml.dk .sec2.q{border-left-color:#b08fe9;color:#b7a4c9}\nhtml.dk .map .d .who b{color:#fff}\nhtml.dk .pl .who2{color:#de99b6}\nhtml.dk .pl.here{border-color:#ff8fb1}\nhtml.dk #nav{background:#3b2e36;border-top:1px solid #693f4d}\nhtml.dk #nav button{color:#bda5b3}\nhtml.dk #nav button.on{color:#ef8eab}\nhtml.dk #nav em{background:#e0245e;color:#fff}\nhtml.dk .hero .when .plc{color:#bda6b0}\nhtml.dk .hero .when .ffb{border:1px solid #693f4b;background:#3b2e36;color:#e495b0}\nhtml.dk .hero .when .ffb.on{background:#ff5f8f;color:#fff;border-color:#ff5f8f}\nhtml.dk .ffpop button{border:1px solid #693f4b;background:#3b2e36;color:#e495b0}\nhtml.dk .ibh{color:#eee7eb}\nhtml.dk .ibh .fn{color:#fff;background:#ff5f8f}\nhtml.dk .ib{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .vgh{color:#e096b6}\nhtml.dk .vgh small{color:#a8a8a8}\nhtml.dk .vrow{border-bottom:1px dashed #693f4e}\nhtml.dk .vrow small{color:#a8a8a8}\nhtml.dk .sec.pm{border:1px solid #f5d98a;background:#504530}\nhtml.dk .gm .av{color:#fff}\nhtml.dk .gm .gn{color:#e096b6}\nhtml.dk .bigok{color:#d4a017}\nhtml.dk .ib.rare{border-color:#c9a7ff;background:linear-gradient(135deg,#3b2e36,#3e3050)}\nhtml.dk .risk.稀{background:#3b3050;color:#b7a0e5}\nhtml.dk .ib .it{color:#eee7eb}\nhtml.dk .ib .it small{color:#b9a3ac}\nhtml.dk .ib .iq{color:#bfa3af;background:#2b2224}\nhtml.dk .ib .isub{color:#bda6b0}\nhtml.dk .ib .iw{color:#e7938f}\nhtml.dk .ib .tt{background:#50303a;color:#e495b0}\nhtml.dk .ib .tt.hot{background:#503030;color:#e7938f}\nhtml.dk .ib.ev{border-color:#ffb3c8}\nhtml.dk .ib.dl{border-color:#e2c7d0;background:#3b2e31}\nhtml.dk .ibempty{color:#c4a3b0}\nhtml.dk .rline{border:1px solid #693f4d;background:#3b2e36;color:#bda6b0}\nhtml.dk .rline b{color:#eee7eb}\nhtml.dk .rline .go{color:#ff8fb1}\nhtml.dk .rline .bd{background:#e0245e;color:#fff}\nhtml.dk .rline.dkl{background:#2a1a20;border-color:#3a2530;color:#cfb3bc}\nhtml.dk .rline.dkl b{color:#f3dbe3}\nhtml.dk .fold.flat .fh0 .fn{color:#fff;background:#ff8fb1}\nhtml.dk .dgl{color:#bda6b0}\nhtml.dk .dgl b{color:#e495b0}\nhtml.dk .pp{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .pp .meta{color:#b9a3ac}\nhtml.dk .pp .meta .dg{color:#e7938f}\nhtml.dk .pp .fv{color:#ef8eab}\nhtml.dk .pp .fv small{color:#c4a3b0}\nhtml.dk .pp .go{color:#c0a0aa}\nhtml.dk .pp.gone,html.dk .pp.shell{background:#2a1a20;border-color:#3a2530}\nhtml.dk .pp.gone .nm,html.dk .pp.shell .nm{color:#f3dbe3}\nhtml.dk .pp.gone .meta,html.dk .pp.shell .meta{color:#c0a0aa}\nhtml.dk .pp.gone .av,html.dk .pp.shell .av{background:#1a1014}\nhtml.dk .pp.fallen{background:#2e2618;border-color:#5a4a28}\nhtml.dk .pp.fallen .nm{color:#f1d48a}\nhtml.dk .pp.fallen .meta{color:#c9b68a}\nhtml.dk .pp.fallen .av{background:#1e1810}\nhtml.dk .pp.fallen .fv{color:#e6c26b}\nhtml.dk .gh{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .gh .meta{color:#b9a3ac}\nhtml.dk .gh .meta .dg{color:#e7938f}\nhtml.dk .gh .fv{color:#ef8eab}\nhtml.dk .gh .fv small{color:#c4a3b0}\nhtml.dk .gh.fallen{background:#2e2618;border-color:#5a4a28}\nhtml.dk .gh.fallen .nm{color:#f1d48a}\nhtml.dk .gh.fallen .meta{color:#c9b68a}\nhtml.dk .gh.fallen .av{background:#1e1810}\nhtml.dk .gh.fallen .stg{color:#e6c26b}\nhtml.dk .dth.fl{color:#b7a788}\nhtml.dk .gsec{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .gsec h4{color:#e495b0}\nhtml.dk .gsec .ln{color:#ede8eb}\nhtml.dk .gsec .mu,html.dk .mu{color:#c4a3b0}\nhtml.dk .gsec .thr{color:#e7938f}\nhtml.dk .evr{border-top:1px dashed #693f4d;color:#eee7eb}\nhtml.dk .evr .n{background:#50303a;color:#e495b0}\nhtml.dk .evr.done .n{background:#ff5f8f;color:#fff}\nhtml.dk .evr.cur .n{background:#ffd58a;color:#7a5a1e}\nhtml.dk .evr.lock{color:#c4a3b0}\nhtml.dk .evr.brk{color:#b2a5aa}\nhtml.dk .evr small{color:#b9a3ac}\nhtml.dk .mgrp{border:1px solid #693f4f}\nhtml.dk .mgh{background:#2b2225;color:#da96b0}\nhtml.dk .mgh small{color:#bea4af}\nhtml.dk .mgh.on{background:#50303b}\nhtml.dk .mgrp.lk .mgh{color:#b8a0aa}\nhtml.dk .msum{color:#da96b0}\nhtml.dk .tilt .tb{background:linear-gradient(90deg,#4a5a8a,#473649,#ff8fb8)}\nhtml.dk .tilt .tb i{background:#3b2e36;border:2px solid #d4547f}\nhtml.dk .seg button{border:1px solid #693f4b;background:#3b2e36;color:#e495b0}\nhtml.dk .seg button.on{background:#ff5f8f;color:#fff;border-color:#ff5f8f}\nhtml.dk .gbx .nm2 small{color:#c4a3b0}\nhtml.dk .rg{border:1px solid #e0d0d8;color:#b8a2ac;background:#3b2e36}\nhtml.dk .rg.SSR{color:#d7a21f;border-color:#f5b942;background:#504630}\nhtml.dk .rg.SR{color:#b99ce8;border-color:#b08fe9}\nhtml.dk .rg.R{color:#82aadc;border-color:#9cc3ee}\nhtml.dk .kp{background:#3b2e36;border:1px solid #693f4d}\nhtml.dk .kp .t{color:#eee7eb}\nhtml.dk .kp .s{color:#b9a3ac}\nhtml.dk .kp .f{color:#bfa3af}\nhtml.dk .item.prem{border-color:#f5b942;background:#504530}\nhtml.dk .lockd label{color:#c4a3b0}\nhtml.dk .mrow{border:1px solid #693f4d;background:#3b2e36;color:#eee7eb}\nhtml.dk .mrow small{color:#c4a3b0}\nhtml.dk .mrow .go{color:#ff8fb1}\nhtml{color-scheme:light}html.dk{color-scheme:dark}\nhtml.dk input::placeholder,html.dk textarea::placeholder{color:#9c8590}\nhtml.dk .stars i{color:#5a4450}\n\n\n/* === v2.0 独占日式预约站 + SVG地图 + 资产与后宫样式 === */\n.fbar{display:flex;flex-wrap:wrap;gap:6px;padding:2px 0 8px}\n.fbar::-webkit-scrollbar{display:none}\n.fchip{flex:none;padding:5px 11px;border-radius:999px;border:1px solid #ffd6e5;background:#fff;color:#9b657a;font-size:12px;font-weight:600;cursor:pointer}\n.fchip.on{background:linear-gradient(135deg,#ff5f8f,#ff8fb1);color:#fff;border-color:transparent}\n.jwall{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}\n.jcard{position:relative;background:#fff;border-radius:16px;padding:10px;border:1px solid #ffe0ea;cursor:pointer;display:flex;flex-direction:column;gap:6px;transition:transform .12s,box-shadow .12s}\n.jcard:active{transform:scale(.98)}\n.jcard.sel{border-color:#ff5f8f;box-shadow:0 0 0 2px rgba(255,95,143,.22)}\n.jbadge{position:absolute;top:8px;right:8px;font-size:10px;padding:2px 6px;border-radius:999px;font-weight:700;background:#fff0f5;color:#e04879;border:1px solid #ffd2e2}\n.jbadge.hm{background:linear-gradient(135deg,#f5b942,#ff7aa2);color:#fff;border:none}\n.jbadge.hot{background:#ff5f8f;color:#fff;border:none}\n.multi .jbadge{display:none}\n.jfav{height:4px;background:#ffeaf1;border-radius:99px;overflow:hidden;margin-top:2px}\n.jfav i{display:block;height:100%;background:linear-gradient(90deg,#ff8fb1,#ff4f86);border-radius:99px}\n.sysprof{background:linear-gradient(135deg,#fff5f9,#faf3ff);border:1px solid #f2d8eb;border-radius:14px;padding:10px 12px;margin:8px 0;font-size:12px;line-height:1.55;color:#5d3b4d}\n.sysprof b{color:#c93d74;display:block;margin-bottom:3px;font-size:12px}\n.fbar-stick{position:sticky;bottom:0;z-index:30;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);border-top:1px solid #ffe0ea;margin:12px -12px -12px;padding:10px 12px;display:flex;align-items:center;justify-content:space-between;gap:10px}\n.fbar-stick .fsum{font-size:12px;color:#8c5e72}\n.fbar-stick .fsum strong{display:block;font-size:16px;color:#ff4f86}\n.receipt{background:#fff;border:1.5px dashed #ffb4cd;border-radius:16px;padding:14px;margin-bottom:10px;box-shadow:0 4px 16px rgba(255,95,143,.08)}\n.receipt-hd{display:flex;justify-content:space-between;align-items:center;border-bottom:1px dashed #ffd6e5;padding-bottom:8px;margin-bottom:8px;font-size:12px;color:#b4748f}\n.receipt-hd strong{font-size:14px;color:#ff4f86}\n.svgmap-wrap{background:linear-gradient(180deg,#1d192b,#2a2138);border-radius:16px;padding:8px;margin-bottom:10px;border:1px solid #483a5e;overflow:hidden}\n.svgmap-wrap svg{width:100%;height:auto;display:block;border-radius:10px}\n.mnode{cursor:pointer;transition:opacity .15s}\n.mnode:hover{opacity:.9}\n.acard{background:#fff;border:1px solid #ffe0ea;border-radius:14px;padding:11px;margin-bottom:9px}\n.acard.owned{border-color:#ff8fb1;background:#fffafd}\n.acard .ahd{display:flex;justify-content:space-between;align-items:flex-start;gap:8px}\n.acard .anm{font-weight:700;font-size:14px;color:#3d2432}\n.acard .aprice{font-size:12px;font-weight:700;color:#e04879;white-space:nowrap}\n.acard .adesc{font-size:12px;color:#7a5668;margin:5px 0 8px;line-height:1.5}\n.hchip{display:inline-flex;align-items:center;gap:4px;padding:3px 8px;border-radius:999px;font-size:11px;background:#fff0f6;color:#c93d74;border:1px solid #ffd2e2;margin:2px 4px 2px 0}\nhtml.dk .fchip{background:#261f30;border-color:#453654;color:#d6b8cc}\nhtml.dk .jcard,html.dk .acard,html.dk .receipt{background:#231c2b;border-color:#40324f}\nhtml.dk .acard.owned{background:#2b2136;border-color:#ff7aa2}\nhtml.dk .acard .anm{color:#f6e8f2}\nhtml.dk .acard .adesc{color:#bda5b8}\nhtml.dk .sysprof{background:linear-gradient(135deg,#2a2034,#241c30);border-color:#4b395c;color:#dfd0e4}\nhtml.dk .fbar-stick{background:rgba(30,23,38,.96);border-top-color:#40324f}\n\n/* === 日式预约详情页（Hero写真 + STEP流程 + 套餐卡） === */\n.bhero{display:flex;gap:11px;background:linear-gradient(135deg,#fff5f9,#faf0ff);border:1.5px solid #ffd2e2;border-radius:16px;padding:10px;margin-bottom:10px}\n.bhero-img{width:96px;height:128px;flex:none;border-radius:12px;overflow:hidden;background:#241c30;border:1px solid rgba(255,143,177,.5)}\n.bhero-img img{width:100%;height:100%;object-fit:cover;object-position:50% 15%;display:block}\n.bhero-info{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:space-between}\n.bhero-nm{font-size:17px;font-weight:800;color:#d63e76;display:flex;align-items:center;gap:6px}\n.bhero-sub{font-size:11px;color:#8c5e72;margin-top:2px}\n.bhero-rate{font-size:12px;font-weight:700;color:#e03e74;margin-top:4px}\n.stephd{display:flex;align-items:center;gap:6px;margin-bottom:7px;font-weight:800;font-size:13px;color:#4a2b3b}\n.stephd .stp{font-size:10px;padding:2px 7px;border-radius:6px;background:linear-gradient(135deg,#ff5f8f,#d63e76);color:#fff;letter-spacing:.5px}\n.cgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px;margin-bottom:8px}\n.ccard{border:1.5px solid #ffd6e5;background:#fff;border-radius:12px;padding:8px 10px;text-align:left;cursor:pointer;transition:all .12s}\n.ccard b{display:block;font-size:13px;color:#3d2432}\n.ccard small{display:block;font-size:11px;color:#b46b89;margin-top:2px}\n.ccard.on{border-color:#ff4f86;background:linear-gradient(135deg,#fff0f6,#ffe3ee);box-shadow:0 0 0 2px rgba(255,79,134,.2)}\n.ccard.on b{color:#d63e76}\nhtml.dk .bhero{background:linear-gradient(135deg,#2c2136,#211829);border-color:#533c66}\nhtml.dk .bhero-nm{color:#ff8fb1}\nhtml.dk .bhero-sub{color:#bfa8ba}\nhtml.dk .stephd{color:#f2dce8}\nhtml.dk .ccard{background:#261e2e;border-color:#4b375e}\nhtml.dk .ccard b{color:#f5e6f0}\nhtml.dk .ccard small{color:#c9a6bc}\nhtml.dk .ccard.on{background:linear-gradient(135deg,#47233a,#351c33);border-color:#ff6b98}\nhtml.dk .ccard.on b{color:#ff9ebb}\nhtml.dk .bar{background:#2d222b;border-bottom-color:#543647}\n\n\n\n/* === 短信头像+气泡箭头 & 今日推荐重构样式 === */\n.smrow{display:flex;align-items:flex-start;gap:8px;width:100%}\n.smrow.me{justify-content:flex-end}\n.smrow.her .av{width:34px;height:34px;min-width:34px;font-size:14px;margin-top:2px}\n.bb.tail{position:relative}\n.bb.her.tail::before{content:\'\';position:absolute;left:-6px;top:11px;width:0;height:0;border-top:5px solid transparent;border-bottom:5px solid transparent;border-right:6px solid #fff}\n.bb.me.tail::after{content:\'\';position:absolute;right:-6px;top:11px;width:0;height:0;border-top:5px solid transparent;border-bottom:5px solid transparent;border-left:6px solid #ff6b98}\nhtml.dk .bb.her.tail::before{border-right-color:#322638}\n.rcard{background:#fff;border:1px solid #ffe0ea;border-radius:16px;padding:11px 12px;margin-bottom:9px;display:flex;flex-direction:column;gap:8px}\n.rcard.rare{border-color:#e5a93c;box-shadow:0 3px 12px rgba(229,169,60,.16)}\n.rcard-hd{display:flex;align-items:center;gap:10px}\n.rcard-hd .avs.sm .av,.rcard-hd .av{width:44px!important;height:44px!important;min-width:44px!important;flex-shrink:0;border-radius:50%}\n.rcard-ttl{flex:1;min-width:0}\n.rcard-ttl b{display:block;font-size:14px;color:#3d2432;margin-bottom:3px}\n.rcard-badges{display:flex;flex-wrap:wrap;gap:5px;align-items:center}\n.rcard-bd{font-size:12.5px;line-height:1.55;color:#664657}\n.rcard-ln{margin-top:4px;color:#7a5268}\n.rcard-ft{display:flex;gap:8px;padding-top:4px;border-top:1px dashed #ffe0ea}\nhtml.dk .rcard{background:#261e2e;border-color:#4b375e}\nhtml.dk .rcard.rare{border-color:#c9953c}\nhtml.dk .rcard-ttl b{color:#f5e6f0}\nhtml.dk .rcard-bd{color:#d3bccb}\nhtml.dk .rcard-ln{color:#bfa5b8}\nhtml.dk .rcard-ft{border-top-color:#3f2e4f}\n\n\n/* === v2.0 角色头像与个人立绘样式 === */\n.av-img{padding:0!important;overflow:hidden;background:#261f30!important;border:1.5px solid rgba(255,143,177,.45)}\n.av-img img{width:100%;height:100%;object-fit:cover;display:block}\n.pcard{position:relative;background:#1c1626;border-radius:16px;overflow:hidden;margin:8px 0 10px;border:1px solid #ffd2e2;box-shadow:0 6px 18px rgba(255,95,143,.12)}\n.pcard-img{width:100%;max-height:360px;object-fit:contain;background:radial-gradient(circle at center,#2c223b,#16111f);display:block;cursor:zoom-in}\n.pcard-bar{display:flex;align-items:center;justify-content:space-between;gap:6px;padding:7px 10px;background:rgba(255,255,255,.94);border-top:1px solid #ffe0ea;font-size:12px;color:#6d4558}\n.pcard-bar .ptag{font-weight:700;color:#d63e76}\n.pcard-bar .pbtns{display:flex;gap:6px;align-items:center}\n.pcard-btn{border:1px solid #ffc6da;background:#fff0f6;color:#d63e76;border-radius:999px;padding:3px 9px;font-size:11px;font-weight:700;cursor:pointer}\n.pcard-btn:active{transform:scale(.95)}\n.plightbox{position:fixed;inset:0;z-index:9999;background:rgba(12,8,18,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:16px;cursor:zoom-out}\n.plightbox img{max-width:100%;max-height:86vh;border-radius:12px;box-shadow:0 10px 32px rgba(0,0,0,.6)}\n.plightbox small{color:#e6d4e0;margin-top:10px;font-size:12px}\nhtml.dk .pcard{border-color:#453654}\nhtml.dk .pcard-bar{background:#231c2b;border-top-color:#3a2c47;color:#d8c4d4}\nhtml.dk .pcard-btn{background:#322640;border-color:#5b4372;color:#ff9ebb}\n\n/* === 日式风俗预约站大写真卡片墙样式 === */\n.fbanner{background:linear-gradient(135deg,#2a1d35,#1b1424);border:1px solid #4e3660;border-radius:14px;padding:10px;margin-bottom:8px;color:#ffe6f0}\n.fbanner-t{display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#d6a6bf}\n.fbanner-t b{color:#ff8fb1;font-size:12px}\n.fquick{display:flex;flex-direction:column;gap:6px;margin-bottom:10px}\n.fqcard{display:flex;align-items:center;gap:10px;padding:9px 12px!important;border-radius:14px!important;background:linear-gradient(135deg,#2c2038,#1f1729)!important;border:1px solid #593e70!important;color:#fff!important}\n.fqcard.gold{background:linear-gradient(135deg,#3b2919,#241926)!important;border-color:#c9953c!important}\n.fqcard i{font-style:normal;font-size:20px}\n.fqcard div{flex:1;min-width:0}\n.fqcard b{display:block;font-size:13px;color:#ffeaf3}\n.fqcard small{display:block;font-size:11px;color:#bfa6be;margin-top:1px}\n.fqcard span{font-size:18px;color:#ff8fb1}\n.fwall{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}\n.fcard{padding:0!important;overflow:hidden;border-radius:16px!important;border:1.5px solid #ffd4e4!important;display:flex;flex-direction:column;position:relative;box-shadow:0 4px 14px rgba(255,95,143,.09)}\n.fcard.sel{border-color:#ff4f86!important;box-shadow:0 0 0 2.5px rgba(255,79,134,.35)!important}\n.fphoto{position:relative;width:100%;aspect-ratio:3/4;overflow:hidden;background:#1f1829}\n.fphoto img{width:100%;height:100%;object-fit:cover;object-position:50% 15%;display:block}\n.fphoto-txt{display:flex;align-items:center;justify-content:center}\n.finit{font-size:44px;font-weight:800;color:rgba(255,255,255,.85)}\n.fbadge{position:absolute;top:7px;left:7px;font-size:10px;padding:2px 7px;border-radius:999px;font-weight:700;background:rgba(24,16,32,.78);color:#ff9ebb;border:1px solid rgba(255,158,187,.5);backdrop-filter:blur(4px)}\n.fbadge.hot{background:linear-gradient(135deg,#ff4f86,#ff85a8);color:#fff;border:none}\n.fbadge.hm{background:linear-gradient(135deg,#e5a93c,#ff6b98);color:#fff;border:none}\n.fbadge.new{background:#5d3fd3;color:#fff;border:none}\n.multi .fbadge{display:none}\n.fgrad{position:absolute;left:0;right:0;bottom:0;padding:22px 8px 7px;background:linear-gradient(180deg,transparent,rgba(16,10,22,.88) 78%)}\n.fname{font-size:14px;font-weight:800;color:#fff;line-height:1.2}\n.fsub{font-size:10px;color:#e8cfe0;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.finfo{padding:8px 8px 9px;display:flex;flex-direction:column;gap:5px;background:#fff}\n.ftags{display:flex;flex-wrap:wrap;gap:3px}\n.ftag{font-size:10px;padding:1px 6px;border-radius:6px;background:#fff0f6;color:#b84874;border:1px solid #ffd8e6}\n.fprice{display:flex;justify-content:space-between;align-items:baseline;font-size:11px;color:#7a4f63}\n.fprice b{font-size:13px;color:#e03e74}\n.fprice small{color:#c96890;font-weight:700}\n.fcta{text-align:center;font-size:11px;font-weight:700;padding:5px 0;border-radius:9px;background:linear-gradient(135deg,#ff5f8f,#ff86ab);color:#fff;margin-top:2px}\n.fcard.sel .fcta{background:linear-gradient(135deg,#d9386b,#ff5f8f)}\nhtml.dk .fcard{border-color:#4b375e!important;background:#231c2b!important}\nhtml.dk .finfo{background:#231c2b}\nhtml.dk .ftag{background:#322640;color:#e6b8cf;border-color:#4f3c66}\nhtml.dk .fprice{color:#c7aec0}\nhtml.dk .fprice b{color:#ff8fb1}\n.body.sms-body{flex:1;min-height:0;display:flex;flex-direction:column;padding:0;overflow:hidden;box-sizing:border-box}.body.sms-body .msgs{flex:1;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:12px}.body.sms-body .sendrow{flex-shrink:0;margin:0;padding:8px 12px 10px;border-top:1px solid rgba(180,140,160,.22);background:inherit}.body.sms-body .toast{margin:0 12px 6px}.hb-card{margin-top:6px;background:linear-gradient(135deg,#e84a43,#c92a2a);color:#fff5e0;border-radius:12px;padding:10px 12px;cursor:pointer;box-shadow:0 3px 10px rgba(201,42,42,.28);border:1px solid rgba(255,220,150,.4)}.hb-card.done{opacity:.65;filter:grayscale(.35);cursor:default}.hb-hd{display:flex;align-items:center;gap:8px;font-weight:700;font-size:13.5px}.hb-sub{font-size:11px;opacity:.9;margin-top:4px;border-top:1px dashed rgba(255,230,170,.3);padding-top:4px}.ach-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:6px}.ach-card{background:#fff;border:1px solid #ffe0ea;border-radius:12px;padding:9px;display:flex;flex-direction:column;gap:4px}.ach-card.lk{opacity:.52;filter:grayscale(.4)}.ach-card.t-银{border-color:#9fb6cc}.ach-card.t-金{border-color:#e5a93c;box-shadow:0 2px 8px rgba(229,169,60,.15)}.ach-card.t-传说{border-color:#c86bfa;box-shadow:0 2px 10px rgba(200,107,250,.2)}html.dk .ach-card{background:#2a1f28;border-color:#4b3544}.ach-tag{display:inline-block;font-size:10px;padding:1px 6px;border-radius:99px;font-weight:700;width:fit-content}.ach-tag.t-铜{background:#f5e1d3;color:#8c4a1c}.ach-tag.t-银{background:#e2ecf5;color:#355675}.ach-tag.t-金{background:#fff1cc;color:#996500}.ach-tag.t-传说{background:#f1dcff;color:#7a1fa2}\n/* === v1.2 手机质感动画与微交互套件（全GPU加速，支持 .no-anim 极简模式） === */\n@keyframes lrPageIn{0%{opacity:0;transform:translateY(8px)}100%{opacity:1;transform:translateY(0)}}\n@keyframes lrGaugeIn{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}\n@keyframes lrShimmer{0%{transform:translateX(-120%)}100%{transform:translateX(220%)}}\n@keyframes lrMsgIn{0%{opacity:0;transform:translateY(10px) scale(.97)}100%{opacity:1;transform:translateY(0) scale(1)}}\n@keyframes lrImgFade{0%{opacity:0;transform:scale(1.02)}100%{opacity:1;transform:scale(1)}}\n@keyframes lrFloatUp{0%{opacity:0;transform:translate(-50%,10px) scale(.85)}18%{opacity:1;transform:translate(-50%,-6px) scale(1.06)}80%{opacity:1;transform:translate(-50%,-34px) scale(1)}100%{opacity:0;transform:translate(-50%,-48px) scale(.96)}}\n@keyframes lrStampIn{0%{opacity:0;transform:translate(-50%,-50%) scale(2.1) rotate(-14deg)}35%{opacity:1;transform:translate(-50%,-50%) scale(.94) rotate(-6deg)}55%{opacity:1;transform:translate(-50%,-50%) scale(1.02) rotate(-7deg)}82%{opacity:1;transform:translate(-50%,-50%) scale(1) rotate(-7deg)}100%{opacity:0;transform:translate(-50%,-50%) scale(1.08) rotate(-7deg)}}\n@keyframes lrLiveDot{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.75)}}\n@keyframes lrHeartHot{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.86;transform:scale(1.015)}}\n@keyframes lrEveHot{0%,100%{opacity:1}50%{opacity:.88}}\n@keyframes lrGlitch{0%,100%{text-shadow:none;transform:translate(0)}25%{text-shadow:-1.5px 0 #48ecd2,1.5px 0 #ff5f8f;transform:translate(.5px,-.5px)}55%{text-shadow:1.5px 0 #48ecd2,-1.5px 0 #a855f7;transform:translate(-.5px,.5px)}}\n@keyframes lrShake{0%,100%{transform:translateX(0)}20%{transform:translateX(-5px)}45%{transform:translateX(5px)}70%{transform:translateX(-3px)}90%{transform:translateX(2px)}}\n@keyframes lrWarGlow{0%,100%{opacity:1}50%{opacity:.88}}\n\n.body.lr-enter{animation:lrPageIn .18s cubic-bezier(.22,1,.36,1)}\n.btn,.chip,.card,.rcard,.rline,.hb-card,.acard{transition:transform .14s cubic-bezier(.2,.8,.2,1),box-shadow .18s ease,border-color .18s ease}\n.btn:active,.chip:active,.rline:active,.hb-card:not(.done):active{transform:scale(.965)}\n.gauge i{transform-origin:left center;animation:lrGaugeIn .34s cubic-bezier(.22,1,.36,1);position:relative;overflow:hidden}\n.smrow:last-child{animation:lrMsgIn .2s cubic-bezier(.22,1,.36,1)}\n.bhero-img img,.gpic img{animation:lrImgFade .24s ease-out}\n.lr-tip-pink{margin:4px 0 0;padding:10px 12px;background:#fff4f8;border:1px solid #ffc7d9;border-radius:10px;color:#8a3554}\n.lr-tip-pink .subnote{font-size:11px;color:#7a5666}\n.lr-card-eve{border-color:#c3afff!important;background:linear-gradient(180deg,#fff,#f9f5ff)!important}\n.lr-card-fam{margin-bottom:8px;border-color:#ff9ebb!important;background:linear-gradient(135deg,#fff5f8,#fff)!important}\n.lr-chip-got{background:#fff0f6;color:#c93d74;border-color:#ff9ebb}\n.lr-chip-lock{opacity:.45;background:#f4f0f3;color:#888;border-color:#ddd}\nhtml.dk .lr-tip-pink{background:#2d1a26;border-color:#6e3250;color:#ffc4d8}\nhtml.dk .lr-tip-pink .subnote{color:#cca3b5}\nhtml.dk .lr-card-eve{border-color:#5b4699!important;background:linear-gradient(180deg,#231c36,#1b152a)!important}\nhtml.dk .lr-card-fam{border-color:#783c56!important;background:linear-gradient(135deg,#2a1b26,#201622)!important}\nhtml.dk .lr-chip-got{background:#3a1d2d;color:#ff9ec0;border-color:#7a3855}\nhtml.dk .lr-chip-lock{background:#241e29;color:#8b7b8e;border-color:#3a3042}\nhtml.dk .sysprof.eve-hot{background:linear-gradient(135deg,#351822,#28141c)!important}\n.lr-auc-log{background:#faf4f7;border-radius:8px;padding:6px 8px;font-size:11px;color:#6b5260;margin-bottom:8px}\nhtml.dk .lr-auc-log{background:#231b28;color:#c9b3c2}\n.lr-card-gold{border-color:#f2b94b!important;background:linear-gradient(180deg,#fffef8,#fff8e6)!important}\nhtml.dk .lr-card-gold{border-color:#9e7726!important;background:linear-gradient(180deg,#2b2416,#211b10)!important}\n.gb.SSR{position:relative;overflow:hidden}\n.gb.SSR::after{content:\'\';position:absolute;inset:-20%;background:linear-gradient(115deg,transparent 30%,rgba(255,244,196,.55) 50%,transparent 70%);animation:lrShimmer 2.4s ease-in-out infinite;pointer-events:none}\n.hb-card:not(.done){position:relative;overflow:hidden}\n.hb-card:not(.done)::after{content:\'\';position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,rgba(255,235,165,.28) 50%,transparent 65%);animation:lrShimmer 3.2s ease-in-out infinite;pointer-events:none}\n.dgl.danger-hot{border-color:rgba(235,58,92,.55);animation:lrHeartHot 1.8s ease-in-out infinite}\n.sysprof.eve-hot{border:1px solid rgba(255,107,107,.55);background:linear-gradient(135deg,#fff0f0,#ffe4e8);animation:lrEveHot 2.2s ease-in-out infinite}\nhtml.dk .sysprof.eve-hot{background:linear-gradient(135deg,#3b1d24,#4a2029)}\n.sysprof.nico-glitch b{display:inline-block;animation:lrGlitch .45s ease-in-out 2}\n.lr-shake{animation:lrShake .32s ease-in-out}\n.live-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#ef4444;margin-right:4px;vertical-align:middle;animation:lrLiveDot 1.3s ease-in-out infinite}\n.item.auc-war{animation:lrWarGlow 2s ease-in-out infinite}\n.lr-float-money{position:fixed;left:50%;top:18%;z-index:9999;pointer-events:none;padding:6px 14px;border-radius:20px;background:linear-gradient(135deg,#f59e0b,#ec4899);color:#fff;font-weight:800;font-size:15px;box-shadow:0 6px 18px rgba(236,72,153,.35);animation:lrFloatUp 1.15s cubic-bezier(.22,1,.36,1) forwards}\n.lr-stamp{position:fixed;left:50%;top:44%;z-index:9999;pointer-events:none;padding:10px 22px;border-radius:14px;border:3px solid #ff5f8f;background:rgba(255,245,248,.92);color:#d82b68;font-weight:900;font-size:18px;letter-spacing:1.5px;box-shadow:0 10px 28px rgba(255,95,143,.32);animation:lrStampIn .85s cubic-bezier(.22,1,.36,1) forwards}\n.lr-stamp.hot{border-color:#d97706;background:rgba(255,251,235,.94);color:#b45309;box-shadow:0 10px 28px rgba(217,119,6,.34)}\nhtml.no-anim *,html.no-anim *::before,html.no-anim *::after{animation:none!important;transition:none!important}\n@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}\n\n\n.ask{max-width:380px;width:100%;margin:0;box-shadow:0 10px 30px rgba(0,0,0,.3)}\n.ask h4{display:flex;align-items:center;justify-content:space-between}\n.ask-pv{white-space:pre-wrap;font-size:12.5px;line-height:1.55;max-height:38vh;overflow:auto;background:#fff5f8;border:1px solid #ffe0ea;border-radius:10px;padding:8px 10px;margin:6px 0}\n.ask textarea{width:100%;box-sizing:border-box;border:1px solid #ffc6d6;border-radius:10px;padding:8px;font-size:13px;resize:vertical;font-family:inherit}\n.ask .ops{display:flex;gap:8px;margin-top:8px}.ask .ops .btn{flex:1}\n.sdrow{display:flex;align-items:center;justify-content:space-between;gap:6px;padding:6px 0;border-top:1px dashed #ffe0ea}\n.sdrow small{display:block;font-size:11px;color:#b48a9b}.sdrow .chip{min-height:30px;padding:2px 10px;margin-left:4px}\n.schoff{font-size:12px;background:#fff7e6;border:1px solid #ffd58a;border-radius:10px;padding:6px 8px;margin:4px 8px;display:flex;align-items:center;justify-content:space-between;gap:6px}\n.schpk{margin-top:6px;padding-top:6px;border-top:1px dashed #ffd58a}.schpk .row{display:flex;align-items:center;gap:4px;flex-wrap:wrap}\n.schpk .row select{width:auto;flex:1;min-width:0;border:1px solid #ffc6d6;border-radius:8px;padding:4px;font-size:13px;background:#fff;color:inherit;margin:0}\n.note.warn{color:#d4547f}\n.calg{display:grid;grid-template-columns:58px repeat(6,1fr);gap:3px;margin:4px 0}\n.calh{font-size:11px;text-align:center;color:#b48a9b}.cald{font-size:11px;display:flex;align-items:center;color:#7a5a68}\n.calc{min-height:34px;border:1.5px solid #ffe0ea;border-radius:7px;background:#fff;font-size:10.5px;padding:0;color:#3a2a33;cursor:pointer;overflow:hidden;white-space:nowrap}\n.calc.past{opacity:.45}.calc.clash{border-color:#ff3b6b!important;background:#ffeef3}.calc.sel{box-shadow:0 0 0 2px #ff5f8f}.calc.done{color:#b48a9b}\n.calit{display:flex;align-items:center;justify-content:space-between;gap:6px;padding:6px 0;border-top:1px dashed #ffe0ea}.calit small{display:block;font-size:11px;color:#b48a9b}\n.calit span{display:flex;gap:4px;flex:none}\n.calhis{display:flex;align-items:center;gap:6px;font-size:12px;padding:4px 0;border-top:1px dashed #ffe0ea}.calhis span{flex:1}\n.calhis b{font-size:11px}.calhis .st-鸽{color:#d4547f}.calhis .st-去{color:#3a9a6a}.calhis .st-迟{color:#c98a1a}\nhtml.dk .ask-pv{background:#2e242a;border-color:#693f4d}html.dk .ask textarea,html.dk .schpk .row select{background:#2e242a;border-color:#693f4b;color:#eee7eb}\nhtml.dk .schoff{background:#504530}html.dk .calc{background:#3b2e36;border-color:#693f4d;color:#eee7eb}html.dk .calc.clash{background:#5a2a3a}\nhtml.dk .sdrow,html.dk .calit,html.dk .calhis{border-color:#693f4d}\n\n/* === v1.2.2 原生级 SVG 图标与微交互套件 === */\n.lric{width:22px;height:22px;display:block;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}\n.lric .du{fill:currentColor;fill-opacity:0;stroke:none;transition:fill-opacity .2s}\n#nav button.on .lric .du{fill-opacity:.2}\n#nav button{transition:color .18s ease,transform .12s cubic-bezier(.22,1,.36,1)}\n#nav button:active{transform:scale(.92)}\n#nav button i{display:flex;align-items:center;justify-content:center;height:24px;filter:none!important;opacity:.78;transition:opacity .18s,transform .18s}\n#nav button.on i{opacity:1}\n#nav button.on.pop i{animation:lrNavPop .3s cubic-bezier(.34,1.56,.64,1)}\n#nav button.on::before{content:\'\';position:absolute;top:0;left:50%;width:24px;height:3px;border-radius:0 0 4px 4px;background:linear-gradient(90deg,#ff7aa8,#ff4f8b);transform:translateX(-50%);animation:lrPillIn .2s ease-out}\n.mrow i.mico{width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:var(--mc,#fff0f5);color:var(--mcf,#ff5f8f);font-size:18px;flex:none}\n.mrow i.mico .lric{width:19px;height:19px}\nhtml.dk .mrow i.mico{background:var(--mcd,rgba(255,95,143,.16));color:var(--mcfd,#ff9ec0)}\n.xbtn svg{width:13px;height:13px;vertical-align:-2px;stroke:currentColor;fill:none;stroke-width:2.1;stroke-linecap:round;stroke-linejoin:round}\n@keyframes lrNavPop{0%{transform:scale(.82)}55%{transform:scale(1.12)}100%{transform:scale(1)}}\n@keyframes lrPillIn{0%{opacity:0;transform:translateX(-50%) scaleX(.3)}100%{opacity:1;transform:translateX(-50%) scaleX(1)}}\n@keyframes lrFwdIn{0%{opacity:0;transform:translateX(14px)}100%{opacity:1;transform:translateX(0)}}\n@keyframes lrBackIn{0%{opacity:.35;transform:translateX(-10px)}100%{opacity:1;transform:translateX(0)}}\n@keyframes lrFadeIn{0%{opacity:0}100%{opacity:1}}\n@keyframes lrSheetUp{0%{opacity:0;transform:translateY(26px) scale(.98)}100%{opacity:1;transform:translateY(0) scale(1)}}\n.body.lr-fwd{animation:lrFwdIn .2s cubic-bezier(.22,1,.36,1)}\n.body.lr-back{animation:lrBackIn .18s cubic-bezier(.22,1,.36,1)}\n#lr-ask{animation:lrFadeIn .16s ease-out}\n#lr-ask .ask{animation:lrSheetUp .24s cubic-bezier(.22,1,.36,1)}\n.fcard,.mrow,.rline,.btn,.chip,.ccard{transition:transform .12s cubic-bezier(.22,1,.36,1),opacity .14s ease,border-color .16s ease,background-color .16s ease}\n.fcard:active,.mrow:active,.rline:active,.ccard:active{transform:scale(.975)}\n.btn:active:not(:disabled),.chip:active:not(:disabled){transform:scale(.96)}\n.fold .fh:active{opacity:.72}\n.fold .tri{transition:transform .2s cubic-bezier(.34,1.56,.64,1)}\n/* === 综漫东京2077 定制增强样式 === */\n.tokyo-map-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:4px 0 12px}\n.tokyo-map-grid .d{border:1px solid #ffd2df;background:#fff;border-radius:14px;min-height:74px;padding:8px 6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:12.5px;font-weight:700;color:#8a5a6e;cursor:pointer;line-height:1.25;text-align:center;transition:transform .12s,border-color .15s}\n.tokyo-map-grid .d:active{transform:scale(.97)}\n.tokyo-map-grid .d i{font-style:normal;font-size:22px}\n.tokyo-map-grid .d small{font-weight:400;font-size:10.5px;color:#b48a9b}\n.tokyo-map-grid .d.on{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff;border-color:transparent}\n.tokyo-map-grid .d.on small{color:#ffe6ee}\n.tokyo-map-grid .d.wide{grid-column:1 / -1;min-height:60px;flex-direction:row;gap:10px}\nhtml.dk .tokyo-map-grid .d{border-color:#693f4b;background:#3b2e36;color:#d6b8cc}\nhtml.dk .tokyo-map-grid .d small{color:#bea4af}\nhtml.dk .tokyo-map-grid .d.on{background:linear-gradient(135deg,#ff8fb1,#ff5f8f);color:#fff;border-color:transparent}\n.fcard.lk{opacity:.68}\n.fcard.lk .fcta{background:linear-gradient(135deg,#998a94,#7d6e78)}\n.fbadge.cel{background:linear-gradient(135deg,#d97706,#f5b942);color:#fff;border:none}\n.fbadge.vow{background:linear-gradient(135deg,#ff4f86,#f5b942);color:#fff;border:none;box-shadow:0 2px 8px rgba(255,79,134,.35)}\n.tag.vow{background:linear-gradient(135deg,#fff0f6,#fff7e0);color:#c93d74;border:1px solid rgba(245,185,66,.55);font-weight:700}\nhtml.dk .tag.vow{background:linear-gradient(135deg,rgba(255,79,134,.22),rgba(245,185,66,.2));color:#ffd6e5;border-color:rgba(245,185,66,.45)}\n.fbadge.lk{background:rgba(30,22,36,.82);color:#d0bec8;border:1px solid rgba(255,255,255,.25)}\n.searchbar{display:flex;gap:6px;margin-bottom:8px;align-items:center}\n.searchbar input{flex:1;padding:7px 12px;font-size:13.5px;border-radius:14px}\n/* === 朋友圈 / 动态样式 === */\n.mom-bar{display:flex;gap:6px;align-items:center;margin-bottom:8px}\n.mom-bar .btn{min-height:36px;font-size:12.5px}\n.mom-compose{background:#fff;border:1.5px solid #ffb3c8;border-radius:14px;padding:10px 12px;margin-bottom:10px}\n.mom-compose textarea{min-height:66px;font-size:13.5px;margin-bottom:6px}\n.mom-compose input{font-size:13px;padding:7px 10px;margin-bottom:6px}\n.mom-post{background:#fff;border:1px solid #ffe0ea;border-radius:16px;padding:12px;margin-bottom:10px}\n.mom-post.me{border-color:#ffb3c8;background:linear-gradient(180deg,#fff,#fff9fb)}\n.mom-hd{display:flex;align-items:center;gap:10px;margin-bottom:8px}\n.mom-hd .av{width:40px;height:40px;font-size:17px;cursor:pointer}\n.mom-hd .mmeta{flex:1;min-width:0}\n.mom-hd .mnm{font-size:14.5px;font-weight:700;color:#3a2a33;display:flex;align-items:center;gap:5px;flex-wrap:wrap;cursor:pointer}\n.mom-hd .msub{font-size:11px;color:#a07a8a;margin-top:1px}\n.mom-del{border:0;background:transparent;color:#c7a4b2;font-size:13px;cursor:pointer;padding:4px 6px;border-radius:8px}\n.mom-del:active{background:#ffe9f0;color:#e0245e}\n.mom-txt{font-size:13.5px;color:#3a2a33;line-height:1.6;white-space:pre-wrap;word-break:break-word;margin-bottom:8px}\n.mom-photo{display:flex;align-items:flex-start;gap:8px;background:linear-gradient(135deg,#fff0f5,#f5ecff);border:1px dashed #ffc6d6;border-radius:12px;padding:9px 11px;margin-bottom:8px;font-size:12.5px;color:#6a4a5e;line-height:1.5}\n.mom-photo i{font-style:normal;font-size:16px;flex:none;line-height:1.3}\n.mom-loc{font-size:11.5px;color:#9a7a88;margin-bottom:8px}\n.mom-ops{display:flex;gap:6px;padding-top:6px;border-top:1px dashed #ffe0ea}\n.mom-ops .btn{flex:1;min-height:32px;font-size:12px;padding:0 6px}\n.mom-ops .btn.liked{background:#ff5f8f;color:#fff}\n.mom-box{background:#fff6f9;border-radius:12px;padding:8px 10px;margin-top:8px;font-size:12.5px;line-height:1.55}\n.mom-likes{color:#c04a78;padding-bottom:5px;margin-bottom:5px;border-bottom:1px dashed #ffd6e2;word-break:break-word}\n.mom-likes:last-child{padding-bottom:0;margin-bottom:0;border-bottom:0}\n.mom-cmt{color:#4a3340;padding:2px 0;word-break:break-word}\n.mom-cmt b{color:#c04a78;font-weight:700}\n.mom-cmt .rto{color:#9a7a88;font-size:11.5px;margin:0 2px}\n.mom-busy{font-size:12px;color:#c04a78;margin-top:6px;display:flex;align-items:center;gap:5px}\n.mom-inp{display:flex;gap:6px;margin-top:8px}\n.mom-inp input{flex:1;font-size:13.5px;padding:7px 10px;border-radius:10px}\n.mom-inp .btn{flex:none;min-height:34px;font-size:12.5px;padding:0 12px}\nhtml.dk .mom-compose{background:#3b2e36;border-color:#ff8fb1}\nhtml.dk .mom-post{background:#3b2e36;border-color:#693f4d}\nhtml.dk .mom-post.me{border-color:#ff8fb1;background:linear-gradient(180deg,#3b2e36,#472c38)}\nhtml.dk .mom-hd .mnm{color:#f3e5ec}\nhtml.dk .mom-hd .msub,html.dk .mom-loc{color:#bfa3b0}\nhtml.dk .mom-txt{color:#eee7eb}\nhtml.dk .mom-photo{background:linear-gradient(135deg,#4b3140,#3c314e);border-color:#7d4d60;color:#dfd0da}\nhtml.dk .mom-ops{border-top-color:#693f4d}\nhtml.dk .mom-box{background:#2d2228}\nhtml.dk .mom-likes{color:#ef8eab;border-bottom-color:#5a3745}\nhtml.dk .mom-cmt{color:#e6dce2}\nhtml.dk .mom-cmt b{color:#ef8eab}\nhtml.dk .mom-cmt .rto{color:#b094a2}\nhtml.dk .mom-busy{color:#ef8eab}\n/* === 角色头像/立绘自动适配与兜底 === */\n.av{position:relative;overflow:hidden}\n.av img{width:100%;height:100%;object-fit:cover;object-position:50% 18%;display:block}\n.av .av-fb{display:none}\n.av.img-fail img{display:none}\n.av.img-fail .av-fb{display:inline}\n.fphoto.img-fail{display:flex;align-items:center;justify-content:center}\n.fphoto.img-fail img{display:none}\n.fphoto.img-fail .finit{display:block!important}\n.bhero-img{position:relative;display:flex;align-items:center;justify-content:center;color:#fff;font-size:40px;font-weight:800}\n.bhero-img .av-fb{display:none}\n.bhero-img.img-fail img{display:none}\n.bhero-img.img-fail .av-fb{display:inline}\n.sms-fx{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}\n.sms-fx span{font-size:10.5px;border-radius:8px;padding:1px 7px;font-weight:700;background:#fff0f5;color:#d4547f;border:1px solid #ffd2df}\n.sms-fx span.neg{background:#ffe6e6;color:#d0342c;border-color:#ffb3b3}\n.sms-fx span.warn{background:#fff6dd;color:#b8760b;border-color:#ffd58a}\nhtml.dk .sms-fx span{background:#50303a;color:#ef8eab;border-color:#693f4d}\nhtml.dk .sms-fx span.neg{background:#503030;color:#f3a3a0;border-color:#7a4444}\nhtml.dk .sms-fx span.warn{background:#504530;color:#f1d48a;border-color:#7a6538}\n.inv-wrap{margin:2px 0 6px 46px}\n.inv .inv-h{font-weight:700;color:#b86b00;margin-bottom:3px;font-size:13px}\n.inv .inv-m{font-size:12px;color:#6a4a38;line-height:1.5}\n.inv .inv-st{font-size:11.5px;color:#2e9c6a;font-weight:700;margin-top:5px}\n.inv .inv-st.dim{color:#9a857a}\nhtml.dk .inv .inv-h{color:#f6d48a}\nhtml.dk .inv .inv-m{color:#dfd0bd}\nhtml.dk .inv .inv-st{color:#49d494}\nhtml.dk .inv .inv-st.dim{color:#b6a298}\n.g-av-hit{cursor:pointer;display:inline-flex;flex:none;transition:transform .12s}\n.g-av-hit:active{transform:scale(.92)}\n.gm .gn{display:flex;align-items:center;gap:5px}\n.gm .gn-nm{cursor:pointer}\n.gm .gn-at{border:0;background:transparent;color:#d4547f;font-size:11px;font-weight:700;padding:0 4px;cursor:pointer;opacity:.75}\n.gm .gn-at:hover{opacity:1}\n.at-tray{background:#fff;border:1px solid #ffd2df;border-radius:12px;padding:8px;margin:0 0 6px;max-height:142px;overflow-y:auto}\n.at-tray-h{display:flex;justify-content:space-between;align-items:center;font-size:11.5px;color:#a07a8a;margin-bottom:6px}\n.at-tray .chips{margin:0;gap:5px}\n.at-tray .chip{min-height:28px;font-size:12px;padding:2px 9px}\n.at-tag{font-weight:700;color:#ff4d88}\n.bb.me .at-tag{color:#fff3a6}\nhtml.dk .at-tray{background:#3b2e36;border-color:#693f4d}\nhtml.dk .at-tray-h{color:#c4a3b0}\nhtml.dk .gm .gn-at{color:#ef8eab}\nhtml.dk .at-tag{color:#ff94b8}\n.bar-acts{display:flex;align-items:center;gap:5px;flex:none}\n.memo-box{background:#fff9fb;border:1px solid #ffd2df;border-radius:12px;padding:9px 10px;margin:0 0 8px;flex:none}\n.memo-h{display:flex;justify-content:space-between;align-items:flex-start;gap:8px;margin-bottom:6px}\n.memo-h b{display:block;font-size:12.5px;color:#c04a78}\n.memo-h small{display:block;font-size:10.5px;color:#9a7a88;margin-top:1px}\n.memo-box textarea{font-size:12.5px;min-height:60px;padding:7px 9px;margin-bottom:6px;line-height:1.5}\n.memo-ops{display:flex;gap:5px;flex-wrap:wrap;align-items:center}\n.memo-ops .btn{min-height:30px;font-size:11.5px;padding:0 9px}\n.memo-ops .chip{min-height:30px;font-size:11.5px;padding:2px 9px}\nhtml.dk .memo-box{background:#34262e;border-color:#693f4d}\nhtml.dk .memo-h b{color:#ef8eab}\nhtml.dk .memo-h small{color:#bea4af}\n/* === 🎰 娱乐城与鸣神大社小游戏动画特效套件 === */\n.casino{position:relative;overflow:hidden;background:radial-gradient(circle at 50% 0%,#2b5241 0%,#193127 72%,#13251e 100%);border:1px solid rgba(245,185,66,.26);box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 8px 22px rgba(0,0,0,.22)}\n.casino.omi-theme{background:radial-gradient(circle at 50% 0%,#63202a 0%,#3e131b 70%,#2a0c12 100%);border-color:rgba(255,205,120,.34)}\n.casino .bal{display:flex;justify-content:space-between;align-items:center;gap:6px;font-size:12.5px;opacity:.92;margin-bottom:8px}\n.casino .bal b{color:#ffd66b;font-size:14px}\n.casino .res{font-size:14px;line-height:1.45;text-align:center;min-height:42px;margin:8px 0 10px;padding:7px 10px;border-radius:10px;background:rgba(0,0,0,.22);border:1px solid rgba(255,255,255,.08);font-weight:700;display:flex;align-items:center;justify-content:center;transition:border-color .25s,box-shadow .25s}\n.casino .res.win{border-color:rgba(245,185,66,.75);color:#ffe48f;box-shadow:0 0 14px rgba(245,185,66,.22)}\n.casino .res.lose{border-color:rgba(255,120,140,.4);color:#ffd0d8}\n.casino .res.shake{animation:lrShake .42s ease}\n.sg-stage{position:relative;min-height:164px;border-radius:14px;padding:12px 10px;margin:6px 0 10px;background:rgba(7,16,12,.38);border:1px solid rgba(255,255,255,.08);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;overflow:hidden}\n.casino.omi-theme .sg-stage{background:rgba(24,5,9,.36);border-color:rgba(255,214,140,.18)}\n.sg-stage.win-glow{box-shadow:inset 0 0 26px rgba(245,185,66,.28),0 0 18px rgba(245,185,66,.32);border-color:rgba(255,214,107,.7)}\n.sg-stage.win-big{animation:sgWinPulse .65s ease 2;box-shadow:inset 0 0 36px rgba(255,210,75,.42),0 0 24px rgba(255,196,54,.55);border-color:#ffd66b}\n@keyframes sgWinPulse{0%,100%{transform:scale(1)}50%{transform:scale(1.018)}}\n/* 彩屑粒子 */\n.sg-confetti-layer{position:fixed;inset:0;pointer-events:none;z-index:9998;overflow:hidden}\n.sg-cf{position:absolute;left:50%;top:42%;width:8px;height:12px;border-radius:2px;opacity:0;animation:sgConfetti var(--dur,.95s) cubic-bezier(.15,.8,.32,1) forwards}\n@keyframes sgConfetti{0%{opacity:1;transform:translate(-50%,-50%) translate(0,0) rotate(0deg) scale(.8)}75%{opacity:1}100%{opacity:0;transform:translate(-50%,-50%) translate(var(--tx,0px),var(--ty,-80px)) rotate(var(--rot,360deg)) scale(.9)}}\n/* 1. 老虎机滚轮 */\n.sg-slot-wrap{width:100%;max-width:286px;background:linear-gradient(180deg,#2d1c12,#1b100b);border:2px solid #c9922c;border-radius:14px;padding:8px 10px 10px;box-shadow:inset 0 2px 10px rgba(0,0,0,.65),0 6px 16px rgba(0,0,0,.35)}\n.sg-lights{display:flex;justify-content:space-between;margin-bottom:7px;padding:0 4px}\n.sg-lights i{width:7px;height:7px;border-radius:50%;background:#ffe17d;box-shadow:0 0 6px #ffbe2e;opacity:.45;animation:sgBlink 1.2s infinite}\n.sg-lights i:nth-child(even){animation-delay:.6s;background:#ff8fb1;box-shadow:0 0 6px #ff5f8f}\n.sg-slot-wrap.spinning .sg-lights i{animation-duration:.28s}\n.sg-slot-wrap.win .sg-lights i{animation-duration:.18s;opacity:1}\n@keyframes sgBlink{0%,100%{opacity:.35;transform:scale(.85)}50%{opacity:1;transform:scale(1.18)}}\n.sg-reels{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:7px}\n.sg-reels::before{content:"";position:absolute;left:-4px;right:-4px;top:50%;height:2px;margin-top:-1px;background:linear-gradient(90deg,transparent,rgba(255,214,107,.55),transparent);pointer-events:none;z-index:3}\n.sg-reel{position:relative;height:66px;border-radius:10px;overflow:hidden;background:linear-gradient(180deg,#d8ccb6 0%,#fffdf7 24%,#ffffff 50%,#fffdf7 76%,#cbbda3 100%);border:2px solid #8a6423;box-shadow:inset 0 8px 10px rgba(0,0,0,.22),inset 0 -8px 10px rgba(0,0,0,.22)}\n.sg-reel.near{border-color:#ff5f8f;box-shadow:inset 0 8px 10px rgba(0,0,0,.2),0 0 14px rgba(255,95,143,.85);animation:sgNearPulse .26s ease-in-out infinite}\n@keyframes sgNearPulse{0%,100%{transform:scale(1)}50%{transform:scale(1.04)}}\n.sg-reel.hit{border-color:#ffd66b;box-shadow:0 0 14px rgba(255,214,107,.8)}\n.sg-strip{display:flex;flex-direction:column;will-change:transform}\n.sg-cell{height:66px;display:flex;align-items:center;justify-content:center;font-size:34px;line-height:1;user-select:none;filter:drop-shadow(0 2px 2px rgba(0,0,0,.18))}\n.sg-reel.pop .sg-cell{animation:sgReelPop .26s cubic-bezier(.22,1.35,.36,1)}\n@keyframes sgReelPop{0%{transform:scale(.82)}60%{transform:scale(1.12)}100%{transform:scale(1)}}\n.sg-payline{font-size:11px;color:#e7c986;opacity:.85;letter-spacing:.3px}\n/* 2. 欧式轮盘 */\n.sg-rou-wrap{position:relative;width:166px;height:166px;display:flex;align-items:center;justify-content:center;margin:4px 0}\n.sg-rou-ptr{position:absolute;top:-5px;left:50%;transform:translateX(-50%);width:0;height:0;border-left:8px solid transparent;border-right:8px solid transparent;border-top:15px solid #ffd66b;filter:drop-shadow(0 2px 4px rgba(0,0,0,.6));z-index:6}\n.sg-rou-ptr.tick{animation:sgPtrTick .16s ease}\n@keyframes sgPtrTick{0%,100%{transform:translateX(-50%) rotate(0)}50%{transform:translateX(-50%) rotate(-14deg)}}\n.sg-rou-bezel{width:158px;height:158px;border-radius:50%;padding:7px;background:conic-gradient(#d8a33a,#f7dd88,#9e6e1d,#f5d276,#d8a33a);box-shadow:0 8px 20px rgba(0,0,0,.5),inset 0 1px 4px rgba(255,255,255,.5);display:flex;align-items:center;justify-content:center}\n.sg-rou-wheel{position:relative;width:100%;height:100%;border-radius:50%;box-shadow:inset 0 0 0 2px rgba(255,220,120,.65);will-change:transform}\n.sg-rou-wheel::after{content:"";position:absolute;inset:12px;border-radius:50%;border:1px dashed rgba(255,235,170,.42);pointer-events:none}\n.sg-rou-hub{position:absolute;width:62px;height:62px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#3d2b1f,#17100c);border:3px solid #e4b54b;box-shadow:0 3px 10px rgba(0,0,0,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:5;color:#fff;transition:transform .25s,background .25s}\n.sg-rou-hub.red{background:radial-gradient(circle at 35% 30%,#e63946,#8f141e)}\n.sg-rou-hub.blk{background:radial-gradient(circle at 35% 30%,#3a3d45,#121316)}\n.sg-rou-hub.grn{background:radial-gradient(circle at 35% 30%,#22c55e,#0f6b32)}\n.sg-rou-hub.pop{animation:sgHubPop .38s cubic-bezier(.22,1.35,.36,1)}\n@keyframes sgHubPop{0%{transform:scale(.7)}65%{transform:scale(1.16)}100%{transform:scale(1)}}\n.sg-rou-num{font-size:21px;font-weight:900;line-height:1}\n.sg-rou-col{font-size:10px;opacity:.9;margin-top:2px}\n.sg-rou-hint{font-size:11px;color:#cde4d7;opacity:.82}\n/* 3. 立体投骰子 */\n.sg-dice-row{display:flex;align-items:center;justify-content:center;gap:14px;padding:8px 0 4px}\n.sg-die-slot{display:flex;flex-direction:column;align-items:center;gap:6px}\n.sg-die{width:54px;height:54px;border-radius:12px;padding:7px;background:linear-gradient(145deg,#ffffff 0%,#f5efe3 62%,#dfd4c0 100%);border:1.5px solid rgba(160,136,104,.55);box-shadow:0 6px 12px rgba(0,0,0,.38),inset 0 2px 2px rgba(255,255,255,.9),inset 0 -3px 5px rgba(120,98,70,.22);display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);place-items:center;will-change:transform}\n.sg-die-sh{width:38px;height:7px;border-radius:50%;background:rgba(0,0,0,.35);filter:blur(2px);transition:transform .2s,opacity .2s}\n.sg-pip{width:9px;height:9px;border-radius:50%;background:#1e2430;box-shadow:inset 0 1px 2px rgba(0,0,0,.55);opacity:0}\n.sg-pip.on{opacity:1}\n.sg-pip.red{background:#d92d3a}\n.sg-die.v1 .sg-pip.on{width:13px;height:13px}\n.sg-die.rolling{animation:sgDieRoll .34s linear infinite}\n.sg-die-slot:nth-child(2) .sg-die.rolling{animation-delay:.06s}\n.sg-die-slot:nth-child(3) .sg-die.rolling{animation-delay:.12s}\n.sg-die.rolling + .sg-die-sh{animation:sgDieShadow .34s ease-in-out infinite}\n@keyframes sgDieRoll{0%{transform:translateY(0) rotate(0deg) scale(1)}25%{transform:translateY(-14px) rotate(95deg) scale(1.06)}50%{transform:translateY(-3px) rotate(185deg) scale(.96)}75%{transform:translateY(-10px) rotate(275deg) scale(1.04)}100%{transform:translateY(0) rotate(360deg) scale(1)}}\n@keyframes sgDieShadow{0%,100%{transform:scale(1);opacity:.38}50%{transform:scale(.62);opacity:.16}}\n.sg-die.land{animation:sgDieLand .34s cubic-bezier(.2,1.4,.4,1)}\n@keyframes sgDieLand{0%{transform:translateY(-14px) scale(1.08)}55%{transform:translateY(2px) scale(1.1,.86)}80%{transform:translateY(-3px) scale(.96,1.04)}100%{transform:translateY(0) scale(1)}}\n.sg-dice-sum{font-size:12.5px;font-weight:800;padding:3px 12px;border-radius:999px;background:rgba(255,255,255,.12);color:#eef8f2;border:1px solid rgba(255,255,255,.16)}\n.sg-dice-sum.big{background:rgba(245,185,66,.22);color:#ffe082;border-color:rgba(245,185,66,.5)}\n.sg-dice-sum.sml{background:rgba(72,216,196,.18);color:#9df7ea;border-color:rgba(72,216,196,.45)}\n/* 4. 鸣神大社摇签筒与御神签 */\n.sg-omi-box{position:relative;width:100%;min-height:152px;display:flex;align-items:center;justify-content:center;gap:14px;padding:4px 0}\n.sg-shaker-wrap{position:relative;width:72px;height:126px;display:flex;align-items:flex-end;justify-content:center;flex:none}\n.sg-stick{position:absolute;bottom:68px;left:50%;width:14px;height:66px;margin-left:-7px;border-radius:4px 4px 2px 2px;background:linear-gradient(90deg,#f2d399,#ffe8b8,#d8b06c);border:1px solid #9d6f2e;color:#8e1b24;font-size:10px;font-weight:900;display:flex;align-items:flex-start;justify-content:center;padding-top:6px;opacity:0;transform:translateY(28px);z-index:1}\n.sg-stick.out{opacity:1;animation:sgStickOut .46s cubic-bezier(.18,1.25,.35,1) forwards}\n@keyframes sgStickOut{0%{opacity:0;transform:translateY(34px) rotate(-4deg)}40%{opacity:1}100%{opacity:1;transform:translateY(-22px) rotate(6deg)}}\n.sg-shaker{position:relative;width:58px;height:96px;border-radius:8px 8px 12px 12px;background:linear-gradient(90deg,#6e131b 0%,#b82430 34%,#cf2f3c 55%,#7b151e 100%);border:2px solid #e6b85c;box-shadow:0 8px 16px rgba(0,0,0,.45),inset 0 6px 0 rgba(255,222,140,.25);display:flex;align-items:center;justify-content:center;z-index:2;transform-origin:50% 82%}\n.sg-shaker::before{content:"";position:absolute;top:-5px;left:4px;right:4px;height:8px;border-radius:50%;background:#2b0a0e;border:1.5px solid #e6b85c}\n.sg-shaker-lbl{writing-mode:vertical-rl;background:#fff7e4;color:#8d1822;border:1px solid #d49b3e;border-radius:3px;padding:4px 2px;font-size:11px;font-weight:900;letter-spacing:2px;box-shadow:0 1px 3px rgba(0,0,0,.3)}\n.sg-shaker.shaking{animation:sgOmiShake .24s ease-in-out infinite}\n@keyframes sgOmiShake{0%,100%{transform:rotate(0) translateY(0)}25%{transform:rotate(-15deg) translateY(-6px)}50%{transform:rotate(3deg) translateY(2px)}75%{transform:rotate(15deg) translateY(-5px)}}\n.sg-omi-slip{flex:1;min-width:0;max-width:210px;background:linear-gradient(180deg,#fffaf0,#f9ecd4);color:#3f1b1f;border:2px solid #d69c3f;border-radius:10px;padding:10px 11px;box-shadow:0 8px 18px rgba(0,0,0,.35);position:relative;text-align:left;transform-origin:top center}\n.sg-omi-slip::before{content:"";position:absolute;inset:3px;border:1px solid rgba(190,42,56,.28);border-radius:6px;pointer-events:none}\n.sg-omi-slip.unfurl{animation:sgSlipUnfurl .42s cubic-bezier(.22,1.15,.36,1) both}\n@keyframes sgSlipUnfurl{0%{opacity:0;transform:scaleY(.2) translateY(-10px)}100%{opacity:1;transform:scaleY(1) translateY(0)}}\n.sg-omi-slip.daji{border-color:#ffca4b;box-shadow:0 0 20px rgba(255,204,76,.5),0 8px 18px rgba(0,0,0,.35)}\n.sg-omi-slip.xiong{animation:sgSlipUnfurl .32s ease both,lrShake .42s ease .32s}\n.sg-omi-hd{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-bottom:5px;padding-bottom:4px;border-bottom:1px dashed rgba(180,45,58,.32)}\n.sg-omi-rank{font-size:19px;font-weight:900;color:#b81d2a;letter-spacing:2px}\n.sg-omi-slip.daji .sg-omi-rank{color:#c97a00}\n.sg-omi-slip.xiong .sg-omi-rank{color:#5c2432}\n.sg-omi-seal{font-size:10px;font-weight:800;padding:1px 6px;border-radius:4px;background:#b81d2a;color:#fff6e5}\n.sg-omi-txt{font-size:12px;line-height:1.5;color:#4a262a;font-weight:600}\n.sg-omi-idle{flex:1;font-size:12px;line-height:1.6;color:#f6d9d0;opacity:.9;text-align:left;padding:4px 2px}\n.sg-omi-idle b{display:block;font-size:13.5px;color:#ffd980;margin-bottom:3px}\nhtml.dk .casino.omi-theme{background:radial-gradient(circle at 50% 0%,#63202a 0%,#3e131b 70%,#2a0c12 100%)}\n'
