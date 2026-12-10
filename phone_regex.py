# -*- coding: utf-8 -*-
"""生成 综漫东京2077·龙脉密约手机 专用 SillyTavern 正则包（6 条标准单文件 JSON）"""
import json
import os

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


def build_regex_scripts():
    """返回 6 条标准 SillyTavern 正则脚本（filename, script_dict）列表。"""
    tag = r"状态(?:\s*更新|[\s_-]*update)"
    block = (
        rf"<\s*{tag}\s*>[\s\S]*?(?:<\s*\/\s*{tag}\s*>|"
        r"(?=<dream_option>|<\/dream_plot>|<options>|<选项>|\r?\n[ \t]*`{3,}|$))"
    )
    # 只有状态块自己带了围栏，才吃掉其独占一行的闭合围栏。
    fence_start = r"(?:^|\r?\n)[ \t]*(`{3,})"
    after_opener = r"[ \t]*\r?\n\s*"
    def closing_fence(reference):
        return rf"(?:[ \t]*\r?\n)+[ \t]*{reference}`*[ \t]*(?=\r?\n|$)"

    named_fence = fence_start + r"[ \t]*[\w-]+" + after_opener + block + "(?:" + closing_fence(r"\1") + ")?"
    # 无语言标记的一行也可能是前一组件的结尾，只在能配对时处理。
    bare_fence = fence_start + after_opener + block + closing_fence(r"\2")
    status_rx = rf"/(?:{named_fence}|{bare_fence}|{block})/gi"
    prompt_trim_rx = (
        r"/(?:```[a-zA-Z]*\s*\n)?(?:<\s*状态(?:\s*更新|[\s_-]*update)\s*>[\s\S]*?"
        r"(?:<\s*\/\s*状态(?:\s*更新|[\s_-]*update)\s*>(?:\s*\n```)?|"
        r"(?=<dream_option>|<\/dream_plot>|<options>|<选项>|$))|"
        r"<\s*里程碑完成\s+[^>]*\/?>)/gi"
    )
    milestone_rx = (
        r"/<里程碑完成\s+(?:对象=[\"'“]([^\"'”<>]*)[\"'”](?:\s+节点=[\"'“]?(\d+)[\"'”]?)?|"
        r"节点=[\"'“]?(\d+)[\"'”]?\s+对象=[\"'“]([^\"'”<>]*)[\"'”])\s*(?:\/>|><\/里程碑完成>)/gi"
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
