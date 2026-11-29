#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""道可道·春秋「图一·故事图」公共画具：把一份分幕数据排成单文件 HTML。

用法：
    from storylib import render_story
    render_story(data, out_dir, prev_link="../ch/cj001.html", prev_text="← 上一篇")
data 形如：
    {"title":..., "sub":..., "hint":..., "foot":..., "acts":[{t,head,line,quote,note}...]}
"""
import html
import os
from string import Template

TPL = Template("""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>$title · 故事图｜润泽说 道可道之春秋</title>
<style>
:root{--paper:#F7F4EE;--paper2:#FCFAF6;--ink:#25211D;--ink2:#3B352F;--och:#994433;--br:#7C6D5C;--line:#DCD5C8;--lg:#9A9186}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Noto Serif CJK SC","Noto Serif SC","Songti SC",serif;line-height:1.9}
.page{max-width:860px;margin:0 auto;padding:34px 22px 46px}
.kicker{font-size:11.5px;letter-spacing:.28em;color:var(--lg)}
h1{margin:.35em 0 .2em;font-size:27px;letter-spacing:.14em;font-weight:600}
.sub{margin:0;color:var(--br);font-size:13.5px;letter-spacing:.06em}
.rule{height:1px;background:var(--och);width:120px;margin:18px 0 6px;opacity:.85}
.hint{font-size:11.5px;color:var(--lg);letter-spacing:.08em;margin:0 0 26px}
.acts{position:relative;padding-left:26px}
.acts:before{content:"";position:absolute;left:6px;top:8px;bottom:8px;width:1px;background:var(--line)}
.act{position:relative;margin:0 0 10px;background:var(--paper2);border:1px solid var(--line)}
.act:before{content:"";position:absolute;left:-26px;top:20px;width:9px;height:9px;border-radius:50%;background:var(--paper);border:1px solid var(--br)}
.act.hi:before{border-color:var(--och);background:var(--och)}
.head{all:unset;display:grid;grid-template-columns:38px 96px 1fr 22px;align-items:baseline;gap:8px;width:100%;padding:13px 15px;cursor:pointer}
.head:focus-visible{outline:1px dashed var(--och);outline-offset:2px}
.no{font-size:11px;color:var(--lg);letter-spacing:.1em}
.t{font-size:12px;color:var(--och);letter-spacing:.1em}
.h{font-size:16.5px;letter-spacing:.05em}
.mark{font-size:14px;color:var(--br);text-align:right;transition:transform .18s}
.line{margin:0;padding:0 15px 13px 61px;font-size:13.5px;color:var(--ink2)}
.body{display:none;padding:2px 15px 16px 61px;border-top:1px dashed var(--line);margin-top:2px}
.act.open .body{display:block}
.act.open{border-color:var(--br)}
.q{margin:10px 0 8px;font-size:13px;color:var(--ink2);line-height:1.95;padding-left:12px;border-left:2px solid var(--och)}
.n{margin:0;font-size:12.5px;color:var(--br)}
.foot{margin-top:30px;padding-top:12px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;font-size:11.5px;color:var(--lg);letter-spacing:.06em}
.foot a{color:var(--och);text-decoration:none}
@media(max-width:560px){
 .page{padding:26px 15px 40px}
 .acts{padding-left:0}.acts:before{display:none}.act:before{display:none}
 .head{grid-template-columns:30px 1fr 20px;gap:6px}
 .h{grid-column:2/3}
 .line,.body{padding-left:15px}
 h1{font-size:23px}
}
</style>
</head>
<body>
<div class="page">
<p class="kicker">润泽说 · 道可道之春秋　$kicker</p>
<h1>$title</h1>
<p class="sub">$sub</p>
<div class="rule"></div>
<p class="hint">$hint</p>
<div class="acts">$acts</div>
<div class="foot"><div>$foot</div><div>$nav</div></div>
</div>
<script>
document.querySelectorAll('.act .head').forEach(function(b){
  b.addEventListener('click', function(){
    var s=b.parentNode, open=s.classList.toggle('open');
    b.setAttribute('aria-expanded', open?'true':'false');
  });
});
// 回传高度给篇页，供内嵌自适应
function reportH(){
  try{ if(window.parent!==window){var el=document.querySelector('.page')||document.body;var r=el.getBoundingClientRect();var h=Math.ceil(r.bottom+window.scrollY+2);window.parent.postMessage({storyHeight:h},'*')}; }catch(e){}
}
window.addEventListener('load', reportH);
document.querySelectorAll('.act .head').forEach(function(b){ b.addEventListener('click', function(){ setTimeout(reportH, 30); }); });
</script>
</body>
</html>
""")


def render_story(data, out_dir, name, kicker="", nav=""):
    acts = []
    for i, a in enumerate(data["acts"]):
        cls = "act hi" if a.get("hi") else "act"
        acts.append("""
<section class="%s" data-i="%d">
  <button class="head" aria-expanded="false">
    <span class="no">%02d</span>
    <span class="t">%s</span>
    <span class="h">%s</span>
    <span class="mark">＋</span>
  </button>
  <p class="line">%s</p>
  <div class="body">
    <p class="q">%s</p>
    <p class="n">%s</p>
  </div>
</section>""" % (cls, i, i + 1, html.escape(a["t"]), html.escape(a["head"]),
                 html.escape(a["line"]), html.escape(a["quote"]), html.escape(a["note"])))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, name + ".html")
    open(path, "w", encoding="utf-8").write(TPL.safe_substitute(
        title=html.escape(data["title"]), sub=html.escape(data["sub"]),
        hint=html.escape(data.get("hint", "点一幕，展开《左传》原句")),
        acts="".join(acts), kicker=kicker, foot=data.get("foot", "底本《春秋左传正义》· 传文为节引"), nav=nav))
    return path
