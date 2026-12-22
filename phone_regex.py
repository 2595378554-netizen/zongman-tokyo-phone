# -*- coding: utf-8 -*-
"""生成 综漫东京2077·龙脉密约手机 专用 SillyTavern 正则包（12 条标准单文件 JSON）"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import tokyo_data as td


def _safe_json(obj) -> str:
    return (
        json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        .replace("</", "<\\/")
        .replace("<!--", "<\\!--")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )

BASE_CSS = """*{box-sizing:border-box;margin:0;padding:0}
body{background:transparent;font-family:-apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;color:#3a2a33;font-size:14px;line-height:1.55}
.wrap{width:100%;max-width:420px;margin:6px auto}
.box{background:#fff;border:1px solid #ffe0ea;border-radius:18px;padding:14px 16px;box-shadow:0 6px 18px rgba(255,95,143,.12)}
.hd{font-weight:800;font-size:15px;color:#ff5f8f;margin-bottom:8px;display:flex;align-items:center;gap:6px}
.ln{display:flex;gap:8px;padding:4px 0;border-bottom:1px dashed #ffe0ea;font-size:13px}
.ln:last-child{border-bottom:none}
.k{color:#b48a9b;flex:0 0 auto;min-width:4.5em}
.v{flex:1;word-break:break-all}
.ft{margin-top:8px;padding-top:7px;border-top:1px dashed #ffe0ea;font-size:12px;color:#b4748f;text-align:center}
.g{display:inline-block;font-weight:800;border-radius:8px;padding:0 8px;color:#fff}
.g.S{background:linear-gradient(135deg,#f5b942,#ff5f8f)}
.g.A{background:#4a8fd8}
.g.B{background:#8b97a4}
.g.C{background:#7a6a72}"""

FIT_JS = """function fit(){try{var fe=window.frameElement;if(fe){var h=Math.max(document.documentElement.scrollHeight,document.body.scrollHeight);fe.style.height=h+'px';fe.style.minHeight=h+'px';}}catch(e){}}
try{new ResizeObserver(fit).observe(document.body);}catch(e){}
window.addEventListener('load',fit);setTimeout(fit,40);setTimeout(fit,260);
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function parseKV(raw){return String(raw||'').split(/\\r?\\n/).map(function(l){return l.trim();}).filter(Boolean).map(function(l){var m=l.match(/^([^：:]+)[：:]\\s*([\\s\\S]*)$/);return m?[m[1].trim(),m[2].trim()]:['',l];});}"""


def _wrap_html(extra_css: str, body_html: str, script_js: str) -> str:
    return (
        "```html\n"
        "<html><head><meta charset=\"utf-8\"><style>\n"
        f"{BASE_CSS}\n"
        f"{extra_css}\n"
        "</style></head><body>\n"
        f"{body_html}\n"
        "<script>\n"
        f"{FIT_JS}\n"
        f"{script_js}\n"
        "</script></body></html>\n"
        "```"
    )


def build_settlement_html() -> str:
    extra_css = """.hd2{text-align:center;font-weight:900;font-size:16px;color:#ff5f8f;letter-spacing:1.5px;margin-bottom:8px}
.box{border:2px solid #ff8fb1;background:linear-gradient(180deg,#fff,#fff5f8)}
.ft{color:#c05b84;font-weight:600}
@media (prefers-color-scheme: dark){
  body{color:#f5e6ec}
  .box{background:linear-gradient(180deg,#33252f,#2a1e28);border-color:#a85778;box-shadow:0 6px 18px rgba(0,0,0,.35)}
  .ln,.ft{border-color:#5a4150}
  .k{color:#cca6b7}
  .ft{color:#f5a3c2}
}"""
    body = """<div class="wrap"><div class="box">
  <div class="hd2">✨【叮！密约结算完成】</div>
  <div id="rows"></div>
  <div class="ft" id="ft"></div>
</div></div>
<textarea id="raw" hidden>$1</textarea>"""
    js = """(function(){
var kv=parseKV(document.getElementById('raw').value),grade='',taskDone=false;
document.getElementById('rows').innerHTML=kv.map(function(p){
  var k=p[0],rawV=p[1],v=esc(rawV);
  if(/评分/.test(k)){var m=rawV.match(/[SABC]/i);if(m){grade=m[0].toUpperCase();v='<span class="g '+grade+'">'+esc(rawV)+'</span>';}}
  if(/隐藏任务/.test(k)&&/完成/.test(rawV)) taskDone=true;
  return '<div class="ln">'+(k?'<span class="k">'+esc(k)+'</span>':'')+'<span class="v">'+v+'</span></div>';
}).join('');
var R={S:'🏆 自动入账：¥800 · +50 经验 · 保底好感 +6 · 附赠特权券＋盲盒单抽券',A:'✨ 自动入账：¥450 · +30 经验 · 保底好感 +4 · 附赠特权券',B:'💰 自动入账：¥200 · +18 经验 · 保底好感 +2',C:'✨ 自动入账：+10 经验'};
var note=R[grade]||'💰 龙脉终端已自动核算本次密约赏金、好感与经验';
if(taskDone) note+=' ｜ 隐藏任务 +¥500 · +15 经验';
document.getElementById('ft').textContent=note;
setTimeout(fit,30);
})();"""
    return _wrap_html(extra_css, body, js)


def build_hidden_task_html() -> str:
    extra_css = """.box{border:2px solid #b08fe9;background:linear-gradient(180deg,#fff,#f7f2ff);animation:glow 2.2s ease-in-out infinite}
@keyframes glow{0%,100%{box-shadow:0 0 0 rgba(176,143,233,0)}50%{box-shadow:0 0 18px rgba(176,143,233,.55)}}
.hd{color:#8a5ad8}
.ln{border-color:#e8ddfb}
.k{color:#9a85bc}
@media (prefers-color-scheme: dark){
  body{color:#f2ecff}
  .box{background:linear-gradient(180deg,#2d2440,#231c33);border-color:#9b7be0}
  .hd{color:#cdb6ff}
  .ln{border-color:#4b3d66}
  .k{color:#b9a7da}
}"""
    body = """<div class="wrap"><div class="box">
  <div class="hd">🔔 叮！密约隐藏任务发布</div>
  <div id="rows"></div>
</div></div>
<textarea id="raw" hidden>$1</textarea>"""
    js = """(function(){
var kv=parseKV(document.getElementById('raw').value);
document.getElementById('rows').innerHTML=kv.map(function(p){
  return '<div class="ln">'+(p[0]?'<span class="k">'+esc(p[0])+'</span>':'')+'<span class="v">'+esc(p[1])+'</span></div>';
}).join('');
setTimeout(fit,30);
})();"""
    return _wrap_html(extra_css, body, js)


def build_milestone_html() -> str:
    extra_css = """.box{border:2px solid #f5b942;background:linear-gradient(135deg,#fffaf0 0%,#fff2f7 100%);text-align:center;box-shadow:0 6px 20px rgba(245,185,66,.22)}
.tag{display:inline-block;font-size:11px;font-weight:800;letter-spacing:1.2px;padding:2px 10px;border-radius:999px;background:linear-gradient(135deg,#f5b942,#ff5f8f);color:#fff;margin-bottom:6px}
.ttl{font-size:17px;font-weight:900;color:#4a2538;margin:2px 0 4px}
.sub{font-size:13px;color:#b85880;font-weight:700}
.desc{font-size:12px;color:#9a7587;margin-top:6px;padding-top:6px;border-top:1px dashed #f3d5e0}
@media (prefers-color-scheme: dark){
  body{color:#fdf2f7}
  .box{background:linear-gradient(135deg,#3a2a24 0%,#362230 100%);border-color:#e0a83a;box-shadow:0 6px 20px rgba(0,0,0,.4)}
  .ttl{color:#ffeaf2}
  .sub{color:#ffadc9}
  .desc{color:#d0b0be;border-color:#5f4250}
}"""
    body = """<div class="wrap"><div class="box">
  <span id="raw-n1" style="display:none">$1</span><span id="raw-g1" style="display:none">$2</span><span id="raw-g2" style="display:none">$3</span><span id="raw-n2" style="display:none">$4</span>
  <div class="tag" id="tag">💞 里程碑突破达成</div>
  <div class="ttl" id="ttl"></div>
  <div class="sub" id="sub"></div>
  <div class="desc" id="desc"></div>
</div></div>"""
    js = """(function(){
var nm=(document.getElementById('raw-n1').textContent||document.getElementById('raw-n2').textContent||'她').trim();
var nd=(document.getElementById('raw-g1').textContent||document.getElementById('raw-g2').textContent||'').trim();
var M={
  '25':{t:'25 · 心弦微澜',d:'防线 ① → ② 解锁 ｜ 上限→50 ｜ 心动好感 +3（溢出释放）｜ 经验 +30'},
  '50':{t:'50 · 倾心依恋',d:'防线 ② → ③ 解锁 ｜ 上限→75 ｜ 心动好感 +3（溢出释放）｜ 经验 +30'},
  '75':{t:'75 · 彻底认主',d:'防线 ③ → ④ 解锁 ｜ 上限→100 ｜ 心动好感 +3（溢出释放）｜ 经验 +30'},
  '100':{t:'100 · 终极誓约',d:'满好感终极纪念达成 ｜ 经验 +30'}
};
var info=M[nd]||{t:(nd?nd+' · ':'')+'好感瓶颈突破',d:'龙脉终端已自动解锁下一阶段防线与好感上限 ｜ 经验 +30'};
document.getElementById('ttl').textContent=nm+' · 里程碑突破';
document.getElementById('sub').textContent='✦ '+info.t+' ✦';
document.getElementById('desc').textContent=info.d;
setTimeout(fit,30);
})();"""
    return _wrap_html(extra_css, body, js)


def build_command_receipt_html() -> str:
    extra_css = """.box{border:1.5px solid #f2c4d6;background:linear-gradient(155deg,#fffbfd 0%,#fff4f8 100%);padding:12px 15px;box-shadow:0 4px 14px rgba(212,110,152,.11)}
.warn{font-size:12px;color:#b85318;background:#fff4e8;border:1px solid #f7d4b2;border-radius:10px;padding:5px 9px;margin-bottom:8px;font-weight:600}
.hd{margin-bottom:6px;display:flex;align-items:center;justify-content:space-between;gap:8px}
.badge{display:inline-flex;align-items:center;gap:5px;font-size:13px;font-weight:800;color:#c94277;background:rgba(255,95,143,.1);border:1px solid rgba(255,95,143,.24);padding:2px 10px;border-radius:999px}
.chip{font-size:11px;color:#a97a8e;font-weight:600}
.txt{font-size:13px;color:#4a3540;padding:4px 0}
@media (prefers-color-scheme: dark){
  body{color:#f3e6ec}
  .box{background:linear-gradient(155deg,#2d212b 0%,#241a23 100%);border-color:#7d4860;box-shadow:0 4px 14px rgba(0,0,0,.35)}
  .warn{color:#ffd0a6;background:#3d2a1d;border-color:#7a5234}
  .badge{color:#ff9ec3;background:rgba(255,120,165,.14);border-color:rgba(255,140,180,.3)}
  .chip,.k{color:#c9a3b4}
  .ln{border-color:#4d3743}
  .txt{color:#ebd8e1}
}"""
    body = """<div class="wrap"><div class="box">
  <div id="warn" class="warn" style="display:none"></div>
  <div class="hd"><span class="badge" id="ttl"></span><span class="chip">📱 龙脉终端回执</span></div>
  <div id="rows"></div>
</div></div>
<textarea id="raw-hd" hidden>$1</textarea>
<textarea id="raw-bd" hidden>$2</textarea>"""
    js = """(function(){
var rawHd=(document.getElementById('raw-hd').value||'').trim();
var rawBd=(document.getElementById('raw-bd').value||'');
var hdLines=rawHd.split(/\\r?\\n/).map(function(s){return s.trim();}).filter(Boolean);
var warnTxt='',titleTxt='';
hdLines.forEach(function(l){
  if(/^⚠️/.test(l)) warnTxt=l;
  else titleTxt=l.replace(/^【|】$/g,'');
});
if(warnTxt){var wEl=document.getElementById('warn');wEl.style.display='block';wEl.textContent=warnTxt;}
document.getElementById('ttl').textContent='✦ '+(titleTxt||'龙脉终端指令');
var metaRe=/（(?:请严格贴合|请按揭晓对象|请围绕以上设定|演完(?:若她接受委任|后)|请在正文末尾|请在本回合按规则输出|请简笔带过中间几日日常|请按道具说明与命运判定|请写出回到私宅后|请写出极致紧|请按各自人设)[^）]*）/g;
var cleanBd=rawBd.replace(metaRe,'').trim();
var lines=cleanBd.split(/\\r?\\n/).map(function(l){return l.trim();}).filter(Boolean);
document.getElementById('rows').innerHTML=lines.map(function(l){
  var m=l.match(/^([^：:]{1,12})[：:]\\s*([\\s\\S]+)$/);
  if(m && !/^https?$/i.test(m[1])){
    return '<div class="ln"><span class="k">'+esc(m[1].trim())+'</span><span class="v">'+esc(m[2].trim())+'</span></div>';
  }
  return '<div class="txt">'+esc(l)+'</div>';
}).join('');
setTimeout(fit,30);
})();"""
    return _wrap_html(extra_css, body, js)


def build_custom_start_data() -> dict:
    """从 tokyo_data 动态汇总开局面板所需结构（14部二游 + 番剧大类、7大区域、商铺业态）。"""
    game_set = set(td.GAME_SERIES)
    by_series = {}
    anime_members = []
    char_areas = {}
    for area in td.MAP_AREAS:
        aid = area["id"]
        for sub in area.get("subs", []):
            for ch in sub.get("chars", []):
                char_areas.setdefault(ch, aid)
    for c in td.CHARS_RAW:
        name, loc, tier, series = c[0], c[1], c[2], c[3]
        area_id = char_areas.get(name, "")
        if series in game_set:
            by_series.setdefault(series, []).append([name, tier, area_id])
        else:
            anime_members.append([name, series, tier, area_id])
    game_groups = [
        {"id": s, "name": s, "members": by_series.get(s, [])}
        for s in td.GAME_SERIES
        if by_series.get(s)
    ]
    areas = [
        {
            "id": a["id"],
            "icon": a.get("icon", "📍"),
            "name": a["name"],
            "subs": [s["name"] for s in a.get("subs", [])],
        }
        for a in td.MAP_AREAS
    ]
    slot_by_type = {}
    for sl in td.BIZ_SLOTS:
        for tid in sl.get("typeIds", []):
            slot_by_type[tid] = sl["id"]
    biz_types = [
        {
            "id": b["id"],
            "icon": b.get("icon", "🏪"),
            "name": b["name"],
            "slotId": slot_by_type.get(b["id"], "xinghan_main"),
        }
        for b in td.BIZ_TYPES
    ]
    return {
        "total": len(td.CHARS_RAW),
        "games": game_groups,
        "anime": anime_members,
        "areas": areas,
        "bizTypes": biz_types,
    }


def build_custom_start_html() -> str:
    data_json = _safe_json(build_custom_start_data())
    extra_css = """
body{padding:6px;color:#3a2731;background:transparent}
.zm-shell{max-width:780px;margin:0 auto;background:linear-gradient(160deg,#fffdfd 0%,#fff4f8 58%,#fef6fb 100%);border:1.5px solid #f6bfd3;border-radius:20px;padding:18px 16px 20px;box-shadow:0 12px 34px rgba(226,95,143,.16),inset 0 1px 0 rgba(255,255,255,.9)}
.zm-head{text-align:center;padding-bottom:14px;border-bottom:1px dashed #f3c6d7;margin-bottom:14px}
.zm-sub{font-size:11px;letter-spacing:2.6px;color:#c95684;font-weight:700;text-transform:uppercase}
.zm-title{font-size:21px;font-weight:900;letter-spacing:1.2px;margin-top:4px;background:linear-gradient(135deg,#d93d78,#f0983c);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.zm-tip{font-size:12px;color:#8e6879;margin-top:6px;line-height:1.5}
.zm-presets{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 14px;justify-content:center}
.zm-pre{border:1px solid #f0bfd2;background:#fff;color:#8f3a5d;font-size:12px;font-weight:700;padding:5px 10px;border-radius:999px;cursor:pointer;transition:all .15s}
.zm-pre:hover{border-color:#ff5f8f;background:#fff0f5;transform:translateY(-1px)}
.zm-pre.on{background:linear-gradient(135deg,#ff5f8f,#f09a43);border-color:transparent;color:#fff;box-shadow:0 4px 12px rgba(255,95,143,.28)}
.zm-sec{background:rgba(255,255,255,.76);border:1px solid #f6d4e2;border-radius:14px;padding:12px 13px;margin-bottom:11px}
.zm-sttl{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:6px;font-size:13.5px;font-weight:900;color:#b8386d;margin-bottom:9px}
.zm-sttl small{font-size:11.5px;font-weight:600;color:#9f7486}
.zm-grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.zm-field{margin-bottom:8px}
.zm-field:last-child{margin-bottom:0}
.zm-lbl{display:block;font-size:12px;font-weight:700;color:#7c4e63;margin-bottom:5px}
.zm-chips{display:flex;flex-wrap:wrap;gap:5px;margin-bottom:6px}
.zm-chip{font-size:11.8px;padding:4px 10px;border-radius:999px;border:1px solid #ecc4d4;background:#fff;color:#6c4255;cursor:pointer;user-select:none;transition:all .12s;font-weight:600}
.zm-chip:hover{border-color:#ff6b98;color:#c93b72}
.zm-chip.on{background:linear-gradient(135deg,#ff5f8f,#e56b9c);border-color:transparent;color:#fff;font-weight:700;box-shadow:0 3px 9px rgba(255,95,143,.24)}
.zm-chip.gold.on{background:linear-gradient(135deg,#e49a2b,#ff6b98)}
.zm-inp,.zm-ta,.zm-sel{width:100%;background:#fff;border:1px solid #e9c0d1;border-radius:9px;padding:7px 10px;font-size:12.5px;color:#3a2731;outline:none;font-family:inherit}
.zm-inp:focus,.zm-ta:focus,.zm-sel:focus{border-color:#ff5f8f;box-shadow:0 0 0 3px rgba(255,95,143,.14)}
.zm-ta{min-height:62px;resize:vertical;line-height:1.5}
.zm-row{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.zm-row>*{flex:1;min-width:120px}
.zm-mini{border:1px solid #ebc0d2;background:#fff7fa;color:#a6426b;font-size:11.5px;font-weight:700;padding:4px 9px;border-radius:8px;cursor:pointer}
.zm-mini:hover{background:#ffe8f0;border-color:#ff6b98}
.zm-mini.warn{color:#b44b19;background:#fff5eb;border-color:#f4c79d}
.zm-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px}
.zm-search{flex:1;min-width:150px;background:#fff;border:1px solid #e9c0d1;border-radius:8px;padding:5px 10px;font-size:12px;color:#3a2731;outline:none}
.zm-search:focus{border-color:#ff5f8f}
.zm-stat{font-size:12px;padding:7px 10px;border-radius:10px;background:#fff2f7;border:1px dashed #f0b6cc;color:#994366;margin-bottom:8px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px}
.zm-stat b{color:#d93d78}
.zm-rgroup-title{font-size:11.5px;font-weight:800;color:#9f6c82;letter-spacing:1px;margin:8px 0 6px}
.zm-ggrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:7px}
.zm-gcard{border:1px solid #f0ccda;border-radius:11px;background:#fff;overflow:hidden;transition:border-color .15s}
.zm-gcard.off{opacity:.66;border-style:dashed;background:#faf4f7}
.zm-gcard.open{grid-column:1/-1;border-color:#ff89ad}
.zm-ghd{display:flex;align-items:center;gap:7px;padding:7px 9px;cursor:pointer;user-select:none}
.zm-gchk{width:17px;height:17px;border-radius:5px;border:1.5px solid #d99cb4;display:inline-flex;align-items:center;justify-content:center;font-size:11px;font-weight:900;color:#fff;flex:0 0 auto;background:#fff}
.zm-gchk.all{background:#ff5f8f;border-color:#ff5f8f}
.zm-gchk.part{background:#f0a341;border-color:#f0a341}
.zm-gnm{font-size:12.5px;font-weight:800;color:#4a2a39;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.zm-gcnt{font-size:11px;font-weight:700;color:#b06d88;background:#fff0f5;padding:1px 7px;border-radius:99px}
.zm-gexp{font-size:11px;color:#b87590;padding:2px 5px}
.zm-gbody{padding:8px 9px 9px;border-top:1px dashed #f4d3e0;display:flex;flex-wrap:wrap;gap:5px;background:#fffafc}
.zm-cbtn{font-size:11.5px;padding:3px 9px;border-radius:999px;border:1px solid #e9b9cc;background:#fff;color:#4f2e3e;cursor:pointer;display:inline-flex;align-items:center;gap:4px;user-select:none}
.zm-cbtn.on{background:#fff0f6;border-color:#ff6b98;color:#be2d65;font-weight:700}
.zm-cbtn.off{background:#f5eef1;border-color:#dfd0d7;color:#9d8892;text-decoration:line-through}
.zm-cbtn small{font-size:10px;opacity:.78}
.zm-meet-box{max-height:150px;overflow-y:auto;border:1px solid #f0ccda;border-radius:10px;padding:7px;background:#fffafc;display:flex;flex-wrap:wrap;gap:5px}
.zm-mchip{font-size:11.8px;padding:4px 9px;border-radius:999px;border:1px solid #e9bfd0;background:#fff;color:#5b3546;cursor:pointer}
.zm-mchip.sel{background:linear-gradient(135deg,#e49a2b,#ff5f8f);border-color:transparent;color:#fff;font-weight:700}
.zm-note{font-size:11.5px;color:#946b7d;margin-top:5px;line-height:1.45}
.zm-launch{width:100%;margin-top:8px;padding:13px 16px;border:none;border-radius:14px;background:linear-gradient(135deg,#ff5288 0%,#e04c8a 52%,#ec993a 100%);color:#fff;font-size:15.5px;font-weight:900;letter-spacing:1.5px;cursor:pointer;box-shadow:0 8px 22px rgba(235,82,136,.34);transition:transform .12s,opacity .15s}
.zm-launch:hover{opacity:.95;transform:translateY(-1px)}
.zm-launch:disabled{opacity:.65;cursor:wait;transform:none}
.zm-msg{margin-top:8px;font-size:12px;text-align:center;color:#b8386d;font-weight:700;min-height:18px}
.zm-fb{margin-top:10px;border-top:1px dashed #f0c6d7;padding-top:9px}
.zm-fb summary{font-size:11.5px;color:#9c6f82;cursor:pointer;user-select:none}
.zm-fb textarea{width:100%;height:74px;margin-top:6px;background:#fffafc;border:1px solid #ebc2d3;border-radius:8px;padding:7px;font-size:11.5px;color:#5a3748}
@media (prefers-color-scheme: dark){
  body{color:#f5e5ec}
  .zm-shell{background:linear-gradient(160deg,#241923 0%,#1d1420 58%,#251828 100%);border-color:#7d425c;box-shadow:0 12px 34px rgba(0,0,0,.5)}
  .zm-head{border-color:#5a3346}
  .zm-sub{color:#ff9ec3}
  .zm-tip,.zm-sttl small,.zm-note,.zm-fb summary,.zm-rgroup-title{color:#cca4b6}
  .zm-pre{background:#30202e;border-color:#73425a;color:#ffd0e2}
  .zm-pre:hover{background:#40283d;border-color:#ff78a5}
  .zm-sec{background:rgba(39,26,38,.86);border-color:#5b3648}
  .zm-sttl{color:#ff9ec3}
  .zm-lbl{color:#e8c4d4}
  .zm-chip{background:#2d1f2c;border-color:#683d52;color:#ebd3de}
  .zm-chip:hover{border-color:#ff80aa;color:#fff}
  .zm-inp,.zm-ta,.zm-sel,.zm-search,.zm-fb textarea{background:#1b121c;border-color:#663c50;color:#f8eaf0}
  .zm-mini{background:#342232;border-color:#6f4058;color:#ffb3cf}
  .zm-mini.warn{background:#3e271c;border-color:#8a5636;color:#ffd1a6}
  .zm-stat{background:#2f1e2c;border-color:#7c445e;color:#f0c7d8}
  .zm-stat b{color:#ff8fb5}
  .zm-gcard{background:#271a26;border-color:#5f394c}
  .zm-gcard.off{background:#1d141d;border-color:#4b303f}
  .zm-gnm{color:#f7e4ec}
  .zm-gcnt{background:#3a2436;color:#f2a8c6}
  .zm-gbody,.zm-meet-box{background:#1f1420;border-color:#543244}
  .zm-cbtn{background:#2c1e2b;border-color:#633c50;color:#ebd2dd}
  .zm-cbtn.on{background:#472438;border-color:#ff7aa6;color:#ffd2e3}
  .zm-cbtn.off{background:#211721;border-color:#442c39;color:#8c6e7c}
  .zm-mchip{background:#2c1e2b;border-color:#633c50;color:#ebd2dd}
  .zm-msg{color:#ff9ec3}
}
"""
    body = """<div class="zm-shell">
  <div class="zm-head">
    <div class="zm-sub">ZONGMAN TOKYO 2077 · DRAGON VEIN CUSTOM LAUNCHER</div>
    <div class="zm-title">🐉 综漫东京 2077 · 自定义开局终端</div>
    <div class="zm-tip">自由定制主角档案、出场地点、初始资源与启用角色池；禁用角色将同步关闭世界书并在手机隐藏，中途随时可在龙脉手机重新开启</div>
  </div>

  <div class="zm-presets" id="presetBar"></div>

  <div class="zm-sec">
    <div class="zm-sttl"><span>① 主角表层档案</span><small>星海公民位格与真龙共鸣体质为通用底牌</small></div>
    <div class="zm-grid2">
      <div class="zm-field">
        <label class="zm-lbl">表层身份</label>
        <div class="zm-chips" id="idChips"></div>
        <input class="zm-inp" id="idInput" placeholder="可点选预设或自由填写身份..." />
      </div>
      <div class="zm-field">
        <label class="zm-lbl">年龄</label>
        <div class="zm-chips" id="ageChips"></div>
        <input class="zm-inp" id="ageInput" placeholder="如 21岁 / 25岁..." />
      </div>
    </div>
    <div class="zm-grid2" style="margin-top:8px">
      <div class="zm-field">
        <label class="zm-lbl">气质与行事风格（可多选）</label>
        <div class="zm-chips" id="auraChips"></div>
        <input class="zm-inp" id="auraInput" placeholder="选填：外貌特征或性格补充..." />
      </div>
      <div class="zm-field">
        <label class="zm-lbl">私下称呼偏好</label>
        <div class="zm-chips" id="callChips"></div>
        <input class="zm-inp" id="callInput" placeholder="留空则由角色按性格自然称呼..." />
      </div>
    </div>
  </div>

  <div class="zm-sec">
    <div class="zm-sttl"><span>② 出场地点与第一幕氛围</span><small>选定七大主区或自定义舞台</small></div>
    <div class="zm-field">
      <label class="zm-lbl">七大城区</label>
      <div class="zm-chips" id="areaChips"></div>
    </div>
    <div class="zm-field">
      <label class="zm-lbl">具体落脚点 / 场景</label>
      <div class="zm-chips" id="subChips"></div>
      <input class="zm-inp" id="placeInput" placeholder="可点选细分地标或填写任意具体地点..." />
    </div>
    <div class="zm-row" style="margin-top:8px">
      <div>
        <label class="zm-lbl">开局日期（2077年）</label>
        <div class="zm-chips" id="dateChips"></div>
        <input class="zm-inp" id="dateInput" value="2077-04-12" placeholder="YYYY-MM-DD" />
      </div>
      <div>
        <label class="zm-lbl">时段</label>
        <div class="zm-chips" id="slotChips"></div>
      </div>
      <div>
        <label class="zm-lbl">天气氛围</label>
        <div class="zm-chips" id="wxChips"></div>
      </div>
    </div>
    <div class="zm-field" style="margin-top:8px">
      <label class="zm-lbl">第一幕切入戏码</label>
      <div class="zm-chips" id="hookChips"></div>
      <input class="zm-inp" id="hookInput" placeholder="留空则按所选地点自然开演第一幕..." />
    </div>
  </div>

  <div class="zm-sec">
    <div class="zm-sttl"><span>③ 初始资金 · 龙脉等级 · 开局商铺</span><small>开局自动同步至龙脉手机与状态栏</small></div>
    <div class="zm-grid2">
      <div class="zm-field">
        <label class="zm-lbl">初始资金（人民币）</label>
        <div class="zm-chips" id="moneyChips"></div>
        <input class="zm-inp" id="moneyInput" type="number" min="0" step="1000" value="6000" placeholder="自定义金额（选黑卡免单时可忽略）" />
      </div>
      <div class="zm-field">
        <label class="zm-lbl">初始龙脉权限等级</label>
        <div class="zm-chips" id="lvChips"></div>
        <div class="zm-note" id="lvNote"></div>
      </div>
    </div>
    <div class="zm-field" style="margin-top:8px">
      <label class="zm-lbl">开局商铺</label>
      <div class="zm-chips" id="shopChips"></div>
      <div id="shopExtra" style="display:none;margin-top:6px">
        <div class="zm-row">
          <select class="zm-sel" id="shopTypeSel"></select>
          <input class="zm-inp" id="shopNameInput" placeholder="自定义店名（留空使用业态默认招牌）" />
        </div>
      </div>
    </div>
  </div>

  <div class="zm-sec">
    <div class="zm-sttl">
      <span>④ 启用角色池（默认全开 · 禁用同步关世界书）</span>
      <small id="rosterRatio"></small>
    </div>
    <div class="zm-stat" id="rosterStat"></div>
    <div class="zm-bar">
      <input class="zm-search" id="rosterSearch" placeholder="🔍 搜索角色名或作品名（按回车或直接输入）..." />
      <button class="zm-mini" type="button" id="btnAllOn">全开</button>
      <button class="zm-mini" type="button" id="btnGamesOnly">仅开二游</button>
      <button class="zm-mini" type="button" id="btnAnimeOnly">仅开番剧</button>
      <button class="zm-mini warn" type="button" id="btnAllOff">全关</button>
    </div>
    <div class="zm-rgroup-title">🎮 二游作品（按作品分类，点左侧方块整组开关，点名称展开单选）</div>
    <div class="zm-ggrid" id="gameGrid"></div>
    <div class="zm-rgroup-title">📺 番剧角色（统一大类，展开可按单人微调）</div>
    <div class="zm-ggrid" id="animeGrid"></div>
  </div>

  <div class="zm-sec">
    <div class="zm-sttl"><span>⑤ 开局初遇 / 同行安排</span><small>仅从当前已启用角色中选取</small></div>
    <div class="zm-chips" id="meetModeChips"></div>
    <div id="meetManualWrap" style="display:none;margin-top:6px">
      <div class="zm-bar">
        <input class="zm-search" id="meetSearch" placeholder="🔍 搜索想钦点的初遇角色..." />
        <button class="zm-mini" type="button" id="btnMeetArea">只看本区常驻</button>
        <button class="zm-mini" type="button" id="btnMeetRand">🎲 随机2位</button>
        <button class="zm-mini" type="button" id="btnMeetClear">清空</button>
      </div>
      <div class="zm-meet-box" id="meetBox"></div>
      <div class="zm-note" id="meetPicked">当前未钦点（留空将交由 AI 从启用池自然安排）</div>
    </div>
  </div>

  <div class="zm-sec">
    <div class="zm-sttl"><span>⑥ 额外剧情补充（选填）</span><small>可写任何特殊关系、背景细则或想演的开场桥段</small></div>
    <textarea class="zm-ta" id="noteInput" placeholder="例如：刚从浮空神州低调降落，希望第一幕带一点微服私访与反差感..."></textarea>
  </div>

  <button class="zm-launch" type="button" id="btnLaunch">🚀 锁定龙脉配置 · 自动开启第一幕</button>
  <div class="zm-msg" id="launchMsg"></div>

  <details class="zm-fb">
    <summary>📝 若未启用酒馆助手脚本：展开复制纯文字开局指令直接发送</summary>
    <textarea id="fbText" readonly></textarea>
    <button class="zm-mini" type="button" id="btnCopy" style="margin-top:5px">一键复制指令</button>
  </details>
</div>"""
    js = (
        "(function(){\n"
        "var DATA = " + data_json + ";\n"
        "var LV_INFO = [\n"
        "  'Lv1·龙脉初醒：可约未入会与一阶灰印，原汁原味养成起步',\n"
        "  'Lv2·银印之主：解锁二阶银印与轻度侍奉玩法',\n"
        "  'Lv3·金印御使：解锁三阶金印、20处高级包场与盲盒指名',\n"
        "  'Lv4·紫金枢密：解锁四阶主母/大祭司、高位名流与双人同场',\n"
        "  'Lv5·九天真龙：解锁纯血天朝私人拜帖与多人同场（最多5人）'\n"
        "];\n"
        "var IDENTITIES = ['浮空神州空降交流生','神州中枢特派巡阅专员','星汉街临街新铺老板','联合科研院特邀顾问','东煌海权督导','天朝特区同宗贵客','隐姓埋名的自由旅人'];\n"
        "var AGES = ['18岁','20岁','23岁','26岁','30岁'];\n"
        "var AURAS = ['温润从容','慵懒腹黑','冷峻威严','随性享乐','清隽贵气','阳光少年感'];\n"
        "var CALLS = ['自然发挥','先生','公子','大人','哥哥','同学'];\n"
        "var DATES = [['2077-04-12','🌸 春樱 4/12'],['2077-07-18','☀️ 盛夏 7/18'],['2077-10-20','🍁 晚秋 10/20'],['2077-12-24','❄️ 平安夜 12/24']];\n"
        "var SLOTS = ['清晨 08:30','上午 10:20','下午 15:30','傍晚 18:10','晚上 20:45','深夜 23:10'];\n"
        "var WEATHERS = ['自动','晴朗微风','落樱阵风','春雨微凉','突袭雷阵雨','龙脉异象'];\n"
        "var HOOKS = ['正式礼遇接风','街头偶遇/避雨邂逅','突发风波随手压场','私密独处/灵脉调理','临街新铺初开张'];\n"
        "var PRESETS = [\n"
        "  {id:'academy',label:'🏫 学园报到',area:'academy',place:'天枢联合学园·研讨会接待室',identity:'浮空神州空降交流生',age:'20岁',slot:'下午 15:30',hook:'正式礼遇接风',shopMode:'none',meet:['早濑优香','生盐诺亚','神里绫华']},\n"
        "  {id:'bureau',label:'⚔️ 镇抚夜巡',area:'bureau',place:'镇抚司东京总部·高层议事厅',identity:'神州中枢特派巡阅专员',age:'25岁',slot:'傍晚 18:10',hook:'正式礼遇接风',shopMode:'none',meet:['维琳娜','星见雅','赞妮']},\n"
        "  {id:'chinatown',label:'🏪 星汉盘店',area:'chinatown',place:'星汉不夜城·你的临街新店',identity:'星汉街临街新铺老板',age:'23岁',slot:'晚上 20:45',hook:'临街新铺初开张',shopMode:'pending',meet:['耀嘉音','伊芙琳','爱莉希雅']},\n"
        "  {id:'shrine',label:'⛩️ 灵山问社',area:'shrine',place:'灵山圣域·鸣神大社社务所木廊',identity:'灵脉勘察特许特使',age:'24岁',slot:'上午 10:20',hook:'正式礼遇接风',shopMode:'none',meet:['八重神子','雷电影','清宵']},\n"
        "  {id:'rhodes',label:'🔬 罗德岛评估',area:'rhodes',place:'罗德岛·生命科学观测走廊',identity:'联合科研院特邀顾问',age:'24岁',slot:'下午 15:30',hook:'私密独处/灵脉调理',shopMode:'none',meet:['阮梅','凯尔希','纳西妲']},\n"
        "  {id:'special_zone',label:'🐉 群玉阁弈棋',area:'special_zone',place:'天朝特区·群玉阁总督府观景茶厅',identity:'天朝特区同宗贵客',age:'26岁',slot:'下午 15:30',hook:'正式礼遇接风',shopMode:'none',meet:['凝光','刻晴','甘雨']},\n"
        "  {id:'port',label:'⚓ 港区督导',area:'port',place:'东京湾重樱港区·东煌督察馆临海露台',identity:'东煌海权督导',age:'26岁',slot:'傍晚 18:10',hook:'正式礼遇接风',shopMode:'none',meet:['镇海','逸仙','武藏']}\n"
        "];\n"
        "function byId(x){return document.getElementById(x);}\n"
        "var ALL_CHARS = [];\n"
        "var CHAR_AREA = {};\n"
        "var CHAR_SERIES = {};\n"
        "var GAME_SET = {};\n"
        "DATA.games.forEach(function(g){\n"
        "  GAME_SET[g.id] = true;\n"
        "  g.members.forEach(function(m){\n"
        "    ALL_CHARS.push(m[0]); CHAR_SERIES[m[0]] = g.id; CHAR_AREA[m[0]] = m[2] || '';\n"
        "  });\n"
        "});\n"
        "DATA.anime.forEach(function(m){\n"
        "  ALL_CHARS.push(m[0]); CHAR_SERIES[m[0]] = m[1]; CHAR_AREA[m[0]] = m[3] || '';\n"
        "});\n"
        "var ST = {\n"
        "  preset: '',\n"
        "  identity: '浮空神州空降交流生',\n"
        "  age: '20岁',\n"
        "  auras: ['温润从容'],\n"
        "  call: '自然发挥',\n"
        "  area: 'academy',\n"
        "  place: '天枢联合学园·研讨会接待室',\n"
        "  date: '2077-04-12',\n"
        "  slot: '下午 15:30',\n"
        "  weather: '自动',\n"
        "  hook: '正式礼遇接风',\n"
        "  moneyMode: '6000',\n"
        "  moneyVal: 6000,\n"
        "  lv: 1,\n"
        "  shopMode: 'none',\n"
        "  shopType: DATA.bizTypes.length ? DATA.bizTypes[0].id : 'cafe',\n"
        "  disabled: {},\n"
        "  openGroups: {},\n"
        "  meetMode: 'auto',\n"
        "  meetList: [],\n"
        "  meetAreaOnly: false,\n"
        "  busy: false\n"
        "};\n"
        "function enabledList(){return ALL_CHARS.filter(function(n){return !ST.disabled[n];});}\n"
        "function disabledList(){return ALL_CHARS.filter(function(n){return !!ST.disabled[n];});}\n"
        "function areaObj(id){for(var i=0;i<DATA.areas.length;i++){if(DATA.areas[i].id===id) return DATA.areas[i];} return DATA.areas[0];}\n"
        "function bizObj(id){for(var i=0;i<DATA.bizTypes.length;i++){if(DATA.bizTypes[i].id===id) return DATA.bizTypes[i];} return DATA.bizTypes[0];}\n"
        "function pruneMeet(){ST.meetList = ST.meetList.filter(function(n){return !ST.disabled[n];});}\n"
        "function buildDisabledSummary(){\n"
        "  var dis = disabledList();\n"
        "  if(!dis.length) return '';\n"
        "  var parts = [];\n"
        "  DATA.games.forEach(function(g){\n"
        "    var off = g.members.filter(function(m){return !!ST.disabled[m[0]];});\n"
        "    if(off.length === g.members.length) parts.push(g.name + '全员(' + off.length + '人)');\n"
        "    else if(off.length) parts.push(g.name + '：' + off.map(function(m){return m[0];}).join('、'));\n"
        "  });\n"
        "  var aOff = DATA.anime.filter(function(m){return !!ST.disabled[m[0]];});\n"
        "  if(aOff.length === DATA.anime.length) parts.push('番剧角色全员(' + aOff.length + '人)');\n"
        "  else if(aOff.length) parts.push('番剧：' + aOff.map(function(m){return m[0];}).join('、'));\n"
        "  return parts.join('；');\n"
        "}\n"
        "function getShopLabel(){\n"
        "  if(ST.shopMode === 'none') return '暂不持有';\n"
        "  var nm = (byId('shopNameInput').value || '').trim();\n"
        "  if(ST.shopMode === 'pending') return (nm || '星汉临街新铺') + '（待选业态）';\n"
        "  var b = bizObj(ST.shopType);\n"
        "  return (nm || b.name) + '（' + b.name + '）';\n"
        "}\n"
        "function getMoneyValue(){\n"
        "  if(ST.moneyMode === 'inf') return -1;\n"
        "  var raw = parseInt(byId('moneyInput').value, 10);\n"
        "  if(!isFinite(raw) || raw < 0) return 6000;\n"
        "  return raw;\n"
        "}\n"
        "function buildPayload(){\n"
        "  pruneMeet();\n"
        "  var identity = (byId('idInput').value || '').trim() || '浮空神州空降交流生';\n"
        "  var age = (byId('ageInput').value || '').trim() || '20岁';\n"
        "  var auraExtra = (byId('auraInput').value || '').trim();\n"
        "  var aura = ST.auras.concat(auraExtra ? [auraExtra] : []).join('、');\n"
        "  var callPref = (byId('callInput').value || '').trim() || (ST.call === '自然发挥' ? '' : ST.call);\n"
        "  var ao = areaObj(ST.area);\n"
        "  var place = (byId('placeInput').value || '').trim() || ao.name;\n"
        "  var dateVal = (byId('dateInput').value || '').trim() || '2077-04-12';\n"
        "  var hook = (byId('hookInput').value || '').trim() || '自然开场';\n"
        "  var note = (byId('noteInput').value || '').trim();\n"
        "  var mv = getMoneyValue();\n"
        "  var infMoney = mv < 0;\n"
        "  var shopName = (byId('shopNameInput').value || '').trim();\n"
        "  var shopCfg = null;\n"
        "  if(ST.shopMode === 'pending') shopCfg = {mode:'pending', name: shopName || '星汉不夜城·临街新店', area:'chinatown'};\n"
        "  else if(ST.shopMode === 'direct'){var bo = bizObj(ST.shopType); shopCfg = {mode:'direct', typeId: bo.id, slotId: bo.slotId, name: shopName || bo.name};}\n"
        "  var dis = disabledList();\n"
        "  var enCnt = DATA.total - dis.length;\n"
        "  var meetLabel = ST.meetMode === 'solo' ? '独行开局' : (ST.meetMode === 'manual' && ST.meetList.length ? ST.meetList.join('、') : '智能安排（本区启用角色）');\n"
        "  var resLabel = 'Lv' + ST.lv + ' · ' + (infMoney ? '∞黑卡' : ('¥' + mv)) + (shopCfg ? (' · 商铺:' + getShopLabel()) : '');\n"
        "  var poolLabel = dis.length ? ('启用 ' + enCnt + '/' + DATA.total + '（已关闭 ' + dis.length + ' 人）') : ('全员 ' + DATA.total + ' 人开启');\n"
        "  var safe = function(s){return String(s || '').replace(/[|｜\\[\\]\\r\\n]+/g, ' ').trim();};\n"
        "  var ST_TAG = '\\x3c状态' + '更新\\x3e';\n"
        "  var L_OPEN = '[' + '龙脉开局' + '｜';\n"
        "  var L_CLOSE = '[/' + '龙脉开局' + ']';\n"
        "  var lines = [];\n"
        "  lines.push(L_OPEN + safe(place) + '｜' + safe(identity + ' · ' + age) + '｜' + safe(resLabel) + '｜' + safe(meetLabel) + '｜' + safe(poolLabel) + ']');\n"
        "  lines.push('请严格依据以下自定义档案开启《综漫东京2077·龙脉纪元》的第一幕正文：');\n"
        "  lines.push('- 主角身份：' + identity + '（年龄：' + age + (aura ? '；气质风格：' + aura : '') + (callPref ? '；私下称呼偏好：' + callPref : '') + '）');\n"
        "  lines.push('- 出场时间与地点：' + dateVal + '｜' + ST.slot + '｜' + place + (ST.weather !== '自动' ? ('｜天气：' + ST.weather) : ''));\n"
        "  lines.push('- 第一幕切入情境：' + hook);\n"
        "  lines.push('- 初始龙脉与资源：龙脉权限 Lv' + ST.lv + '，初始资金 ' + (infMoney ? '无限黑卡(∞)' : ('¥' + mv)) + (shopCfg ? ('，名下开局商铺：' + getShopLabel()) : '') + '。');\n"
        "  if(ST.meetMode === 'solo'){\n"
        "    lines.push('- 开局初遇安排：主角此刻独自一人置身现场，暂不强行安排熟悉女角色在场，留白让主角自由观察环境与决定去向。');\n"
        "  } else if(ST.meetMode === 'manual' && ST.meetList.length){\n"
        "    lines.push('- 开局首发初遇角色：' + ST.meetList.join('、') + '（请以合理自然的理由安排她们在第一幕登场互动，并在末尾 ' + ST_TAG + ' 中写 认识+：对应标准全名）。');\n"
        "  } else {\n"
        "    lines.push('- 开局初遇安排：请结合所选地点，从当前已启用的收录女角色中自然安排 1～3 位常驻角色作为第一幕初遇对象，并在末尾 ' + ST_TAG + ' 中写 认识+：对应标准全名。');\n"
        "  }\n"
        "  var disSum = buildDisabledSummary();\n"
        "  if(disSum){\n"
        "    lines.push('- 本局已关闭角色（对应世界书已关闭，严禁安排登场或提及）：' + disSum + '。');\n"
        "  }\n"
        "  if(note){\n"
        "    lines.push('- 额外开局要求：' + note);\n"
        "  }\n"
        "  lines.push('（不要写宏大背景科普或设定复述，直接从眼前光影、氛围动作与第一句自然对白切入第一幕，写到自然互动节点交棒，并在末尾务必按规范输出 ' + ST_TAG + ' 记录时间、地点与新结识角色。面对此刻的局势与{{user}}的到来，在场人物或眼前环境会如何展开第一拍互动？）');\n"
        "  lines.push(L_CLOSE);\n"
        "  return {\n"
        "    type: 'zm-custom-launch',\n"
        "    profile: {\n"
        "      identity: identity, age: age, aura: aura, callPref: callPref,\n"
        "      area: ST.area, place: place, date: dateVal, slot: ST.slot,\n"
        "      weather: ST.weather === '自动' ? '' : ST.weather,\n"
        "      hook: hook, note: note,\n"
        "      initMoney: infMoney ? 6000 : mv, initInfMoney: infMoney,\n"
        "      initLv: ST.lv, initShop: shopCfg\n"
        "    },\n"
        "    disabledChars: dis,\n"
        "    prompt: lines.join('\\n')\n"
        "  };\n"
        "}\n"
        "function syncFallback(){byId('fbText').value = buildPayload().prompt;}\n"
        "function renderPresets(){\n"
        "  var box = byId('presetBar'); box.innerHTML = '';\n"
        "  PRESETS.forEach(function(p){\n"
        "    var b = document.createElement('button'); b.type='button';\n"
        "    b.className = 'zm-pre' + (ST.preset === p.id ? ' on' : '');\n"
        "    b.textContent = p.label;\n"
        "    b.onclick = function(){\n"
        "      ST.preset = p.id; ST.area = p.area; ST.place = p.place;\n"
        "      ST.identity = p.identity; ST.age = p.age; ST.slot = p.slot; ST.hook = p.hook;\n"
        "      ST.shopMode = p.shopMode;\n"
        "      byId('idInput').value = p.identity; byId('ageInput').value = p.age;\n"
        "      byId('placeInput').value = p.place; byId('hookInput').value = p.hook;\n"
        "      var validMeet = p.meet.filter(function(n){return !ST.disabled[n];});\n"
        "      ST.meetMode = validMeet.length ? 'manual' : 'auto';\n"
        "      ST.meetList = validMeet;\n"
        "      renderAll();\n"
        "    };\n"
        "    box.appendChild(b);\n"
        "  });\n"
        "}\n"
        "function renderChips(elId, list, activeFn, onClick, extraCls){\n"
        "  var box = byId(elId); box.innerHTML = '';\n"
        "  list.forEach(function(item){\n"
        "    var val = Array.isArray(item) ? item[0] : item;\n"
        "    var lbl = Array.isArray(item) ? item[1] : item;\n"
        "    var s = document.createElement('button'); s.type='button';\n"
        "    s.className = 'zm-chip' + (extraCls ? ' ' + extraCls : '') + (activeFn(val) ? ' on' : '');\n"
        "    s.textContent = lbl;\n"
        "    s.onclick = function(){onClick(val);};\n"
        "    box.appendChild(s);\n"
        "  });\n"
        "}\n"
        "function renderBasic(){\n"
        "  renderChips('idChips', IDENTITIES, function(v){return byId('idInput').value.trim()===v;}, function(v){byId('idInput').value=v; ST.identity=v; renderBasic(); syncFallback();});\n"
        "  renderChips('ageChips', AGES, function(v){return byId('ageInput').value.trim()===v;}, function(v){byId('ageInput').value=v; ST.age=v; renderBasic(); syncFallback();});\n"
        "  renderChips('auraChips', AURAS, function(v){return ST.auras.indexOf(v)!==-1;}, function(v){\n"
        "    var idx = ST.auras.indexOf(v);\n"
        "    if(idx !== -1) ST.auras.splice(idx, 1); else if(ST.auras.length < 3) ST.auras.push(v); else {ST.auras.shift(); ST.auras.push(v);}\n"
        "    renderBasic(); syncFallback();\n"
        "  });\n"
        "  renderChips('callChips', CALLS, function(v){return ST.call===v;}, function(v){\n"
        "    ST.call = v; byId('callInput').value = (v==='自然发挥' ? '' : v); renderBasic(); syncFallback();\n"
        "  });\n"
        "}\n"
        "function renderStage(){\n"
        "  renderChips('areaChips', DATA.areas.map(function(a){return [a.id, a.icon + ' ' + a.name];}), function(v){return ST.area===v;}, function(v){\n"
        "    ST.area = v; var ao = areaObj(v); byId('placeInput').value = ao.name + (ao.subs.length ? ('·' + ao.subs[0]) : '');\n"
        "    renderStage(); renderMeet(); syncFallback();\n"
        "  });\n"
        "  var ao = areaObj(ST.area);\n"
        "  renderChips('subChips', ao.subs, function(v){return byId('placeInput').value.indexOf(v)!==-1;}, function(v){\n"
        "    byId('placeInput').value = ao.name + '·' + v; renderStage(); syncFallback();\n"
        "  });\n"
        "  renderChips('dateChips', DATES, function(v){return byId('dateInput').value.trim()===v;}, function(v){byId('dateInput').value=v; renderStage(); syncFallback();});\n"
        "  renderChips('slotChips', SLOTS, function(v){return ST.slot===v;}, function(v){ST.slot=v; renderStage(); syncFallback();});\n"
        "  renderChips('wxChips', WEATHERS, function(v){return ST.weather===v;}, function(v){ST.weather=v; renderStage(); syncFallback();});\n"
        "  renderChips('hookChips', HOOKS, function(v){return byId('hookInput').value.trim()===v;}, function(v){byId('hookInput').value=v; ST.hook=v; renderStage(); syncFallback();});\n"
        "}\n"
        "function renderRes(){\n"
        "  renderChips('moneyChips', [['6000','¥6,000 标准'],['30000','¥30,000 宽裕'],['100000','¥100,000 豪门'],['inf','∞ 无限黑卡']], function(v){return ST.moneyMode===v;}, function(v){\n"
        "    ST.moneyMode = v;\n"
        "    if(v !== 'inf') byId('moneyInput').value = v;\n"
        "    byId('moneyInput').disabled = (v === 'inf');\n"
        "    renderRes(); syncFallback();\n"
        "  }, 'gold');\n"
        "  renderChips('lvChips', [[1,'Lv1 初醒'],[2,'Lv2 银印'],[3,'Lv3 金印'],[4,'Lv4 枢密'],[5,'Lv5 真龙']], function(v){return ST.lv===v;}, function(v){ST.lv=v; renderRes(); syncFallback();}, 'gold');\n"
        "  byId('lvNote').textContent = LV_INFO[ST.lv - 1] || '';\n"
        "  renderChips('shopChips', [['none','暂不持有'],['pending','🎁 附赠星汉临街空铺（待选业态）'],['direct','🏪 直接挂牌开业（选业态）']], function(v){return ST.shopMode===v;}, function(v){\n"
        "    ST.shopMode = v; renderRes(); syncFallback();\n"
        "  });\n"
        "  var ex = byId('shopExtra');\n"
        "  ex.style.display = (ST.shopMode === 'none') ? 'none' : 'block';\n"
        "  byId('shopTypeSel').style.display = (ST.shopMode === 'direct') ? 'block' : 'none';\n"
        "}\n"
        "function renderGroupCard(container, gid, title, members, isAnime, q){\n"
        "  var names = members.map(function(m){return m[0];});\n"
        "  var matched = !q ? members : members.filter(function(m){\n"
        "    var nm = m[0].toLowerCase(), sr = (isAnime ? m[1] : title).toLowerCase();\n"
        "    return nm.indexOf(q) !== -1 || sr.indexOf(q) !== -1;\n"
        "  });\n"
        "  if(q && !matched.length) return;\n"
        "  var onCnt = names.filter(function(n){return !ST.disabled[n];}).length;\n"
        "  var isOpen = !!ST.openGroups[gid] || !!q;\n"
        "  var card = document.createElement('div');\n"
        "  card.className = 'zm-gcard' + (onCnt === 0 ? ' off' : '') + (isOpen ? ' open' : '');\n"
        "  var hd = document.createElement('div'); hd.className = 'zm-ghd';\n"
        "  var chk = document.createElement('span');\n"
        "  chk.className = 'zm-gchk' + (onCnt === names.length ? ' all' : (onCnt > 0 ? ' part' : ''));\n"
        "  chk.textContent = onCnt === names.length ? '✓' : (onCnt > 0 ? '−' : '');\n"
        "  chk.title = onCnt === names.length ? '点击关闭整组' : '点击开启整组';\n"
        "  chk.onclick = function(ev){\n"
        "    ev.stopPropagation();\n"
        "    var turnOn = onCnt < names.length;\n"
        "    names.forEach(function(n){ if(turnOn) delete ST.disabled[n]; else ST.disabled[n] = true; });\n"
        "    pruneMeet(); renderRoster(); renderMeet(); syncFallback();\n"
        "  };\n"
        "  var nmEl = document.createElement('span'); nmEl.className = 'zm-gnm'; nmEl.textContent = title;\n"
        "  var cntEl = document.createElement('span'); cntEl.className = 'zm-gcnt'; cntEl.textContent = onCnt + '/' + names.length;\n"
        "  var expEl = document.createElement('span'); expEl.className = 'zm-gexp'; expEl.textContent = isOpen ? '▾' : '▸';\n"
        "  hd.appendChild(chk); hd.appendChild(nmEl); hd.appendChild(cntEl); hd.appendChild(expEl);\n"
        "  hd.onclick = function(){ ST.openGroups[gid] = !ST.openGroups[gid]; renderRoster(); };\n"
        "  card.appendChild(hd);\n"
        "  if(isOpen){\n"
        "    var bd = document.createElement('div'); bd.className = 'zm-gbody';\n"
        "    matched.forEach(function(m){\n"
        "      var n = m[0], on = !ST.disabled[n];\n"
        "      var btn = document.createElement('button'); btn.type='button';\n"
        "      btn.className = 'zm-cbtn ' + (on ? 'on' : 'off');\n"
        "      btn.innerHTML = esc(n) + (isAnime ? (' <small>' + esc(m[1]) + '</small>') : '');\n"
        "      btn.onclick = function(){\n"
        "        if(ST.disabled[n]) delete ST.disabled[n]; else ST.disabled[n] = true;\n"
        "        pruneMeet(); renderRoster(); renderMeet(); syncFallback();\n"
        "      };\n"
        "      bd.appendChild(btn);\n"
        "    });\n"
        "    card.appendChild(bd);\n"
        "  }\n"
        "  container.appendChild(card);\n"
        "}\n"
        "function renderRoster(){\n"
        "  var q = (byId('rosterSearch').value || '').trim().toLowerCase();\n"
        "  var dis = disabledList();\n"
        "  var en = DATA.total - dis.length;\n"
        "  byId('rosterRatio').textContent = '已启用 ' + en + ' / ' + DATA.total;\n"
        "  byId('rosterStat').innerHTML = '<span>当前启用 <b>' + en + '</b> / ' + DATA.total + ' 位角色' + (dis.length ? ('（已关闭 <b>' + dis.length + '</b> 位）') : '（默认全开）') + '</span><span>' + (dis.length ? '⚡ 开局将同步关闭对应世界书条目并在手机隐藏' : '✨ 全部 171 位角色与世界书条目保持开启') + '</span>';\n"
        "  var gg = byId('gameGrid'); gg.innerHTML = '';\n"
        "  DATA.games.forEach(function(g){ renderGroupCard(gg, 'g_' + g.id, g.name, g.members, false, q); });\n"
        "  var ag = byId('animeGrid'); ag.innerHTML = '';\n"
        "  renderGroupCard(ag, 'anime_all', '番剧角色（含全部番剧与客串）', DATA.anime, true, q);\n"
        "  setTimeout(fit, 30);\n"
        "}\n"
        "function renderMeet(){\n"
        "  pruneMeet();\n"
        "  renderChips('meetModeChips', [['auto','🎲 智能自动（按地点安排1~3人）'],['manual','💘 手动钦点（最多3人）'],['solo','🚶 独行开局（0初遇）']], function(v){return ST.meetMode===v;}, function(v){\n"
        "    ST.meetMode = v; renderMeet(); syncFallback();\n"
        "  });\n"
        "  var wrap = byId('meetManualWrap');\n"
        "  wrap.style.display = (ST.meetMode === 'manual') ? 'block' : 'none';\n"
        "  if(ST.meetMode !== 'manual'){ setTimeout(fit, 25); return; }\n"
        "  var bArea = byId('btnMeetArea');\n"
        "  bArea.textContent = ST.meetAreaOnly ? '✓ 仅看本区常驻' : '只看本区常驻';\n"
        "  var q = (byId('meetSearch').value || '').trim().toLowerCase();\n"
        "  var pool = enabledList().filter(function(n){\n"
        "    if(ST.meetAreaOnly && CHAR_AREA[n] !== ST.area) return false;\n"
        "    if(q && n.toLowerCase().indexOf(q) === -1 && (CHAR_SERIES[n] || '').toLowerCase().indexOf(q) === -1) return false;\n"
        "    return true;\n"
        "  });\n"
        "  var box = byId('meetBox'); box.innerHTML = '';\n"
        "  if(!pool.length){\n"
        "    box.innerHTML = '<div class=\"zm-note\" style=\"margin:4px\">当前筛选下没有已启用的角色</div>';\n"
        "  } else {\n"
        "    pool.forEach(function(n){\n"
        "      var c = document.createElement('button'); c.type='button';\n"
        "      var isSel = ST.meetList.indexOf(n) !== -1;\n"
        "      c.className = 'zm-mchip' + (isSel ? ' sel' : '');\n"
        "      c.textContent = n + ' · ' + (CHAR_SERIES[n] || '');\n"
        "      c.onclick = function(){\n"
        "        var idx = ST.meetList.indexOf(n);\n"
        "        if(idx !== -1) ST.meetList.splice(idx, 1);\n"
        "        else { if(ST.meetList.length >= 3) ST.meetList.shift(); ST.meetList.push(n); }\n"
        "        renderMeet(); syncFallback();\n"
        "      };\n"
        "      box.appendChild(c);\n"
        "    });\n"
        "  }\n"
        "  byId('meetPicked').textContent = ST.meetList.length ? ('当前钦点初遇（' + ST.meetList.length + '/3）：' + ST.meetList.join('、')) : '当前未钦点（留空将交由 AI 从启用池自然安排）';\n"
        "  setTimeout(fit, 30);\n"
        "}\n"
        "function renderAll(){ renderPresets(); renderBasic(); renderStage(); renderRes(); renderRoster(); renderMeet(); syncFallback(); setTimeout(fit, 40); }\n"
        "(function initShopSel(){\n"
        "  var sel = byId('shopTypeSel'); sel.innerHTML = '';\n"
        "  DATA.bizTypes.forEach(function(b){\n"
        "    var o = document.createElement('option'); o.value = b.id; o.textContent = b.icon + ' ' + b.name;\n"
        "    sel.appendChild(o);\n"
        "  });\n"
        "  sel.value = ST.shopType;\n"
        "  sel.onchange = function(){ ST.shopType = sel.value; syncFallback(); };\n"
        "})();\n"
        "byId('idInput').value = ST.identity;\n"
        "byId('ageInput').value = ST.age;\n"
        "byId('placeInput').value = ST.place;\n"
        "byId('hookInput').value = ST.hook;\n"
        "['idInput','ageInput','auraInput','callInput','placeInput','dateInput','hookInput','shopNameInput','noteInput'].forEach(function(k){\n"
        "  byId(k).oninput = function(){ syncFallback(); };\n"
        "});\n"
        "byId('moneyInput').oninput = function(){ ST.moneyMode = 'custom'; renderRes(); syncFallback(); };\n"
        "byId('rosterSearch').oninput = renderRoster;\n"
        "byId('meetSearch').oninput = renderMeet;\n"
        "byId('btnAllOn').onclick = function(){ ST.disabled = {}; renderRoster(); renderMeet(); syncFallback(); };\n"
        "byId('btnAllOff').onclick = function(){ ALL_CHARS.forEach(function(n){ ST.disabled[n] = true; }); pruneMeet(); renderRoster(); renderMeet(); syncFallback(); };\n"
        "byId('btnGamesOnly').onclick = function(){\n"
        "  ST.disabled = {};\n"
        "  DATA.anime.forEach(function(m){ ST.disabled[m[0]] = true; });\n"
        "  pruneMeet(); renderRoster(); renderMeet(); syncFallback();\n"
        "};\n"
        "byId('btnAnimeOnly').onclick = function(){\n"
        "  ST.disabled = {};\n"
        "  DATA.games.forEach(function(g){ g.members.forEach(function(m){ ST.disabled[m[0]] = true; }); });\n"
        "  pruneMeet(); renderRoster(); renderMeet(); syncFallback();\n"
        "};\n"
        "byId('btnMeetArea').onclick = function(){ ST.meetAreaOnly = !ST.meetAreaOnly; renderMeet(); };\n"
        "byId('btnMeetRand').onclick = function(){\n"
        "  var pool = enabledList().filter(function(n){ return !ST.meetAreaOnly || CHAR_AREA[n] === ST.area; });\n"
        "  if(!pool.length) pool = enabledList();\n"
        "  ST.meetList = [];\n"
        "  var copy = pool.slice();\n"
        "  for(var i=0; i<2 && copy.length; i++){ ST.meetList.push(copy.splice(Math.floor(Math.random()*copy.length), 1)[0]); }\n"
        "  renderMeet(); syncFallback();\n"
        "};\n"
        "byId('btnMeetClear').onclick = function(){ ST.meetList = []; renderMeet(); syncFallback(); };\n"
        "byId('btnCopy').onclick = function(){\n"
        "  syncFallback(); var ta = byId('fbText'); ta.select(); document.execCommand('copy');\n"
        "  byId('btnCopy').textContent = '✅ 已复制，粘贴发送即可';\n"
        "  setTimeout(function(){ byId('btnCopy').textContent = '一键复制指令'; }, 2000);\n"
        "};\n"
        "window.addEventListener('message', function(ev){\n"
        "  var d = ev && ev.data;\n"
        "  if(!d || d.type !== 'zm-custom-launch-ack') return;\n"
        "  ST.busy = false;\n"
        "  var btn = byId('btnLaunch'); btn.disabled = false; btn.textContent = '🚀 锁定龙脉配置 · 自动开启第一幕';\n"
        "  byId('launchMsg').textContent = d.ok ? (d.msg || '✅ 已同步世界书并自动开启第一幕！') : ('⚠️ ' + (d.msg || '启动异常，可展开下方复制纯文字指令发送'));\n"
        "});\n"
        "byId('btnLaunch').onclick = function(){\n"
        "  if(ST.busy) return;\n"
        "  var payload = buildPayload();\n"
        "  ST.busy = true;\n"
        "  var btn = byId('btnLaunch'); btn.disabled = true; btn.textContent = '🐉 正在同步世界书与龙脉终端，自动开演中...';\n"
        "  byId('launchMsg').textContent = '⏳ 正在写入本局配置、同步世界书条目并唤醒第一幕...';\n"
        "  try{ window.parent.postMessage(payload, '*'); }catch(e){}\n"
        "  setTimeout(function(){\n"
        "    if(!ST.busy) return;\n"
        "    ST.busy = false; btn.disabled = false; btn.textContent = '🚀 锁定龙脉配置 · 自动开启第一幕';\n"
        "    byId('launchMsg').textContent = '已发送启动指令；若未自动开演，请确认已开启酒馆助手并加载龙脉手机脚本，或展开下方复制指令发送。';\n"
        "  }, 4500);\n"
        "};\n"
        "renderAll();\n"
        "})();"
    )
    return _wrap_html(extra_css, body, js)


def build_custom_launch_card_html() -> str:
    extra_css = """.box{border:1.5px solid #f0b7cc;background:linear-gradient(155deg,#fffbfd 0%,#fff3f8 100%);padding:13px 16px;box-shadow:0 6px 18px rgba(212,92,140,.14)}
.hd{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px}
.badge{display:inline-flex;align-items:center;gap:5px;font-size:13px;font-weight:900;color:#fff;background:linear-gradient(135deg,#ff5a8e,#ec993a);padding:3px 11px;border-radius:999px}
.chip{font-size:11px;color:#b0748c;font-weight:700}
@media (prefers-color-scheme: dark){
  body{color:#f5e6ec}
  .box{background:linear-gradient(155deg,#2c1e2a 0%,#221622 100%);border-color:#844662;box-shadow:0 6px 18px rgba(0,0,0,.4)}
  .chip,.k{color:#cfa6b8}
  .ln{border-color:#4f3544}
}"""
    body = """<div class="wrap" style="max-width:620px"><div class="box">
  <div class="hd"><span class="badge">🐉 龙脉开局档案已锚定</span><span class="chip">综漫东京 2077</span></div>
  <div class="ln"><span class="k">出场地点</span><span class="v" id="c-place"></span></div>
  <div class="ln"><span class="k">主角档案</span><span class="v" id="c-prof"></span></div>
  <div class="ln"><span class="k">初始资源</span><span class="v" id="c-res"></span></div>
  <div class="ln"><span class="k">开局初遇</span><span class="v" id="c-meet"></span></div>
  <div class="ln"><span class="k">角色启用</span><span class="v" id="c-pool"></span></div>
</div></div>
<span id="r1" style="display:none">$1</span><span id="r2" style="display:none">$2</span><span id="r3" style="display:none">$3</span><span id="r4" style="display:none">$4</span><span id="r5" style="display:none">$5</span>"""
    js = """(function(){
document.getElementById('c-place').textContent=(document.getElementById('r1').textContent||'').trim();
document.getElementById('c-prof').textContent=(document.getElementById('r2').textContent||'').trim();
document.getElementById('c-res').textContent=(document.getElementById('r3').textContent||'').trim();
document.getElementById('c-meet').textContent=(document.getElementById('r4').textContent||'').trim();
document.getElementById('c-pool').textContent=(document.getElementById('r5').textContent||'').trim();
setTimeout(fit,30);
})();"""
    return _wrap_html(extra_css, body, js)


def build_regex_scripts():
    """返回 12 条标准 SillyTavern 正则脚本（filename, script_dict）列表。"""
    tag = r"状态(?:\s*更新|[\s_-]*update)"
    block = (
        rf"<\s*{tag}\s*>[\s\S]*?(?:<\s*\/\s*{tag}\s*>|"
        r"(?=<dream_option>|<\/dream_plot>|<options>|<选项>|\r?\n[ \t]*`{3,}|$))"
    )
    unfinished_tag = rf"(?:^|\r?\n)[ \t]*<\s*(?:{tag}|状态)[^>\r\n]*$"
    # 只有状态块自己带了围栏，才吃掉其独占一行的闭合围栏。
    fence_start = r"(?:^|\r?\n)[ \t]*(`{3,})"
    after_opener = r"[ \t]*\r?\n\s*"
    def closing_fence(reference):
        return rf"(?:[ \t]*\r?\n)+[ \t]*{reference}`*[ \t]*(?=\r?\n|$)"

    named_fence = fence_start + r"[ \t]*[\w-]+" + after_opener + block + "(?:" + closing_fence(r"\1") + ")?"
    # 无语言标记的一行也可能是前一组件的结尾，只在能配对时处理。
    bare_fence = fence_start + after_opener + block + closing_fence(r"\2")
    status_rx = rf"/(?:{named_fence}|{bare_fence}|{block}|{unfinished_tag})/gi"
    prompt_trim_rx = (
        r"/(?:```[a-zA-Z]*\s*\n)?(?:<\s*状态(?:\s*更新|[\s_-]*update)\s*>[\s\S]*?"
        r"(?:<\s*\/\s*状态(?:\s*更新|[\s_-]*update)\s*>(?:\s*\n```)?|"
        r"(?=<dream_option>|<\/dream_plot>|<options>|<选项>|$))|"
        r"<\s*里程碑完成\s+[^>]*\/?>|"
        r"<\s*约会结算\s*>[\s\S]*?<\s*\/\s*约会结算\s*>|"
        r"<\s*隐藏任务\s*>[\s\S]*?<\s*\/\s*隐藏任务\s*>)/gi"
    )
    milestone_rx = (
        r"/<里程碑完成\s+(?:对象=[\"'“]([^\"'”<>]*)[\"'”](?:\s+节点=[\"'“]?(\d+)[\"'”]?)?|"
        r"节点=[\"'“]?(\d+)[\"'”]?\s+对象=[\"'“]([^\"'”<>]*)[\"'”])\s*(?:\/>|><\/里程碑完成>)/gi"
    )
    cmd_heads = (
        r"龙脉密约|天朝私帖|龙脉悬赏|龙脉册封|至高特批|特权收回|好感里程碑突破|"
        r"时间快进|使用物品|使用奇物|赠送礼物|使用特权券|"
        r"🏠\s*回到私宅|👗\s*私宅衣帽间|🙈\s*私宅做客|🔥\s*私宅做客|"
        r"日程·|私宅多人局|生日特约|城中大事件|周期事件·"
    )
    user_cmd_rx = rf"/^((?:⚠️[^\r\n]+\r?\n)?【(?:{cmd_heads})[^】]*】)([\s\S]*)$/"
    user_prompt_trim_rx = (
        r"/(?:\r?\n?<抽取>[\s\S]*?<\/抽取>|"
        r"[ \t]*\r?\n?（(?:请严格贴合|请按揭晓对象|请围绕以上设定|演完(?:若她接受委任|后)|请在正文末尾|请在本回合按规则输出|请简笔带过中间几日日常|请按道具说明与命运判定|请写出回到私宅后|请写出极致紧|请按各自人设)[^）]*）)/g"
    )

    items = [
        (
            "01-龙脉手机·隐藏状态更新（显示）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0001",
                "scriptName": "龙脉手机·本回合变化（显示）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": status_rx,
                "trimStrings": [],
                "replaceString": "",
                "placement": [1, 2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "02-龙脉手机·裁掉旧状态更新（发给AI时）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0002",
                "scriptName": "龙脉手机·裁掉旧状态更新（发给AI时）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": prompt_trim_rx,
                "trimStrings": [],
                "replaceString": "",
                "placement": [1, 2],
                "substituteRegex": 0,
                "minDepth": 4,
                "maxDepth": None,
                "markdownOnly": False,
                "promptOnly": True,
            },
        ),
        (
            "03-龙脉手机·约会结算卡.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0003",
                "scriptName": "龙脉手机·约会结算卡",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/<约会结算>([\s\S]*?)<\/约会结算>/gi",
                "trimStrings": [],
                "replaceString": build_settlement_html(),
                "placement": [2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "04-龙脉手机·隐藏任务卡.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0004",
                "scriptName": "龙脉手机·隐藏任务卡",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/<隐藏任务>([\s\S]*?)<\/隐藏任务>/gi",
                "trimStrings": [],
                "replaceString": build_hidden_task_html(),
                "placement": [2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "05-龙脉手机·里程碑突破卡.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0005",
                "scriptName": "龙脉手机·里程碑突破卡",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": milestone_rx,
                "trimStrings": [],
                "replaceString": build_milestone_html(),
                "placement": [2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "06-龙脉手机·随机结果封存.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0006",
                "scriptName": "龙脉手机·随机结果封存",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/<抽取>[\s\S]*?<\/抽取>/g",
                "trimStrings": [],
                "replaceString": "🎲 （盲盒/随机匹配结果已封存，见面揭晓）",
                "placement": [1],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "07-龙脉手机·终端指令回执卡（显示）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0007",
                "scriptName": "龙脉手机·终端指令回执卡（显示）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": user_cmd_rx,
                "trimStrings": [],
                "replaceString": build_command_receipt_html(),
                "placement": [1],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "08-龙脉手机·裁掉旧终端指令规则尾巴（发给AI时）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0008",
                "scriptName": "龙脉手机·裁掉旧终端指令规则尾巴（发给AI时）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": user_prompt_trim_rx,
                "trimStrings": [],
                "replaceString": "",
                "placement": [1],
                "substituteRegex": 0,
                "minDepth": 6,
                "maxDepth": None,
                "markdownOnly": False,
                "promptOnly": True,
            },
        ),
        (
            "09-龙脉手机·自定义开局终端（显示）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0009",
                "scriptName": "龙脉手机·自定义开局终端（显示）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/^\s*\{zm_start\}\s*$/",
                "trimStrings": [],
                "replaceString": build_custom_start_html(),
                "placement": [2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "10-龙脉手机·自定义开局档案卡（显示）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0010",
                "scriptName": "龙脉手机·自定义开局档案卡（显示）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/\[龙脉开局｜([^｜\]]+)｜([^｜\]]+)｜([^｜\]]+)｜([^｜\]]+)｜([^\]]+)\][\s\S]*?\[\/龙脉开局\]/g",
                "trimStrings": [],
                "replaceString": build_custom_launch_card_html(),
                "placement": [1, 2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": True,
                "promptOnly": False,
            },
        ),
        (
            "11-龙脉手机·历史开局指令瘦身（发给AI时）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0011",
                "scriptName": "龙脉手机·历史开局指令瘦身（发给AI时）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/\[龙脉开局｜([^｜\]]+)｜([^｜\]]+)｜[^\]]+\][\s\S]*?\[\/龙脉开局\]/g",
                "trimStrings": [],
                "replaceString": "【本局开局锚点：地点=$1｜主角档案=$2】",
                "placement": [1, 2],
                "substituteRegex": 0,
                "minDepth": 4,
                "maxDepth": None,
                "markdownOnly": False,
                "promptOnly": True,
            },
        ),
        (
            "12-龙脉手机·隐藏开局占位符（发给AI时）.json",
            {
                "id": "a101e510-2077-4d8a-9f3c-7a1e5b6d0012",
                "scriptName": "龙脉手机·隐藏开局占位符（发给AI时）",
                "disabled": False,
                "runOnEdit": True,
                "findRegex": r"/^\s*\{zm_start\}\s*$/",
                "trimStrings": [],
                "replaceString": "（系统已加载龙脉自定义开局终端，请等待并严格遵循玩家随后的开局档案指令开启第一幕。）",
                "placement": [2],
                "substituteRegex": 0,
                "minDepth": None,
                "maxDepth": None,
                "markdownOnly": False,
                "promptOnly": True,
            },
        ),
    ]
    return items


def write_regex_pack(base_dir: str):
    out_dir = os.path.join(base_dir, "regex")
    os.makedirs(out_dir, exist_ok=True)
    items = build_regex_scripts()
    paths = []
    for fn, obj in items:
        p = os.path.join(out_dir, fn)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            json.dump(obj, f, ensure_ascii=False, indent=4)
        paths.append(p)
    return paths


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    written = write_regex_pack(here)
    print(f"Generated {len(written)} regex files in {os.path.join(here, 'regex')}")
