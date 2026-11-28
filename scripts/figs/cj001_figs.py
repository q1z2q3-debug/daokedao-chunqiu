#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ001 双图：图一故事图（HTML）、图二义理图（SVG）。同一份数据出两版。

用法：python3 scripts/figs/cj001_figs.py
"""
import html
import os
import sys
from string import Template

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LINE, LG  # noqa: E402

P = "#F7F4EE"

# ───────────────────────── 一、故事图数据（三十年五幕）
STORY = {
    "title": "郑伯克段于鄢",
    "sub": "三十年五步：一家的偏爱，如何长成一国的内战",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {
            "t": "初",
            "head": "寤生惊母",
            "line": "武姜生庄公，寤生，惊，遂恶之；爱共叔段，亟请立，武公弗许。",
            "quote": "初，郑武公娶于申，曰武姜，生庄公及共叔段。庄公寤生，惊姜氏，故名曰寤生，遂恶之。爱共叔段，欲立之。亟请于武公，公弗许。",
            "note": "名字即判词：一次难产，定了母亲的恶；一次偏爱，定了三十年的乱。",
        },
        {
            "t": "即位",
            "head": "请制不许，请京许",
            "line": "段请制，公曰「虢叔死焉，佗邑唯命」；请京，许之，谓之京城大叔。",
            "quote": "及庄公即位，为之请制。公曰：「制，岩邑也，虢叔死焉。佗邑唯命。」请京，使居之，谓之京城大叔。",
            "note": "第一次让：把险地挡住，把大城放出——让的是制，不是情。",
        },
        {
            "t": "京不度",
            "head": "祭仲谏，公待之",
            "line": "京逾百雉，非制；公曰「姜氏欲之，焉辟害」，又曰「多行不义必自毙，子姑待之」。",
            "quote": "祭仲曰：「都城过百雉，国之害也……今京不度，非制也，君将不堪。」公曰：「姜氏欲之，焉辟害？」……公曰：「多行不义必自毙，子姑待之。」",
            "note": "「待之」二字，是全篇的枢纽：不是不知，是不早治。",
        },
        {
            "t": "贰鄙",
            "head": "两属、收贰、至廪延",
            "line": "段命西鄙北鄙贰于己；又收贰以为己邑，至于廪延。公子吕、子封两谏，公两按之。",
            "quote": "既而大叔命西鄙北鄙贰于己……大叔又收贰以为己邑，至于廪延。子封曰：「可矣。厚将得众。」公曰：「不义不昵，厚将崩。」",
            "note": "「贰」是裂痕的名字：一邑两主，秩序在此断开。",
        },
        {
            "t": "五月辛丑",
            "head": "完聚袭郑，克段于鄢",
            "line": "段完聚、缮甲兵、具卒乘，将袭郑；夫人将启之。公闻其期，曰「可矣」，伐京，段奔共。",
            "quote": "大叔完聚，缮甲兵，具卒乘，将袭郑。夫人将启之。公闻其期，曰：「可矣！」命子封帅车二百乘以伐京。京叛大叔段。段入于鄢。公伐诸鄢。五月辛丑，大叔出奔共。",
            "note": "等的不是时机，是名分：等到「袭郑」，才等到一个「征」字。",
        },
        {
            "t": "其后",
            "head": "寘母、誓泉、隧见",
            "line": "寘姜氏于城颍，誓「不及黄泉，无相见也」；悔之。颍考叔请隧而相见，遂为母子如初。",
            "quote": "遂寘姜氏于城颍，而誓之曰：「不及黄泉，无相见也。」既而悔之……对曰：「君何患焉？若阙地及泉，隧而相见，其谁曰不然？」……遂为母子如初。",
            "note": "「如初」二字是史家的克制：像当初，是不是当初，他不说。",
        },
    ],
}


def build_story_html():
    acts = []
    for i, a in enumerate(STORY["acts"]):
        acts.append("""
<section class="act" data-i="%d">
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
</section>""" % (i, i + 1, html.escape(a["t"]), html.escape(a["head"]),
                 html.escape(a["line"]), html.escape(a["quote"]), html.escape(a["note"])))

    return Template("""<!DOCTYPE html>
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
.act:nth-child(5):before{border-color:var(--och);background:var(--och)}
.head{all:unset;display:grid;grid-template-columns:38px 86px 1fr 22px;align-items:baseline;gap:8px;width:100%;padding:13px 15px;cursor:pointer}
.head:focus-visible{outline:1px dashed var(--och);outline-offset:2px}
.no{font-size:11px;color:var(--lg);letter-spacing:.1em}
.t{font-size:12px;color:var(--och);letter-spacing:.1em}
.h{font-size:16.5px;letter-spacing:.05em}
.mark{font-size:14px;color:var(--br);text-align:right}
.line{margin:0;padding:0 15px 13px 61px;font-size:13.5px;color:var(--ink2)}
.body{display:none;padding:2px 15px 16px 61px;border-top:1px dashed var(--line);margin-top:2px}
.act.open .body{display:block}
.act.open .mark{transform:rotate(45deg)}
.act.open{border-color:var(--br)}
.q{margin:10px 0 8px;font-size:13px;color:var(--ink2);line-height:1.95;padding-left:12px;border-left:2px solid var(--och)}
.n{margin:0;font-size:12.5px;color:var(--br)}
.foot{margin-top:30px;padding-top:12px;border-top:1px solid var(--line);display:flex;justify-content:space-between;font-size:11.5px;color:var(--lg);letter-spacing:.06em}
.foot a{color:var(--och);text-decoration:none}
@media(max-width:560px){
 .page{padding:26px 15px 40px}
 .acts{padding-left:0}.acts:before{display:none}.act:before{display:none}
 .head{grid-template-columns:30px 1fr 20px;gap:6px}
 .t{grid-column:1/2}.h{grid-column:2/3}
 .line,.body{padding-left:15px}
 h1{font-size:23px}
}
</style>
</head>
<body>
<div class="page">
<p class="kicker">润泽说 · 道可道之春秋　CJ001　图一 · 故事图</p>
<h1>$title</h1>
<p class="sub">$sub</p>
<div class="rule"></div>
<p class="hint">$hint</p>
<div class="acts">$acts</div>
<div class="foot"><div>底本《春秋左传正义》· 传文为节引</div><div><a href="../ch/cj001.html">← 回本篇</a></div></div>
</div>
<script>
document.querySelectorAll('.act .head').forEach(function(b){
  b.addEventListener('click', function(){
    var s=b.parentNode, open=s.classList.toggle('open');
    b.setAttribute('aria-expanded', open?'true':'false');
    b.querySelector('.mark').textContent = open?'＋':'＋';
  });
});
</script>
</body>
</html>
""").safe_substitute(title=STORY["title"], sub=STORY["sub"], hint=STORY["hint"], acts="".join(acts))


# ───────────────────────── 二、义理图（SVG，760×540）
def build_svg():
    f = Fig("一字的审判", "cj001b-yi-zi-de-shen-pan")

    # 经文一行：六字，克字放大赭色
    xs = [252, 312, 380, 448, 508, 566]
    chars = ["郑", "伯", "克", "段", "于", "鄢"]
    for x, c in zip(xs, chars):
        if c == "克":
            f.t(x, 122, c, 27, OCH, "middle")
        else:
            f.t(x, 122, c, 21, INK, "middle", 2)

    # 字下小注：三个称谓各带一句
    f.line(300, 138, 300, 146, LINE, 0.8)
    f.t(300, 160, "称爵不称兄", 10, BR)
    f.line(380, 138, 380, 146, LINE, 0.8)
    f.t(380, 160, "如二君故曰克", 10, BR)
    f.line(448, 138, 448, 146, LINE, 0.8)
    f.t(455, 160, "不称弟，断其亲", 10, BR)

    # 五条判词：左判语、右释义
    rows = [
        ("段不弟，故不言弟", "先断兄弟之名，再记兄弟之战"),
        ("如二君，故曰克", "用敌国之辞——兄讨弟写成了征伐"),
        ("称郑伯，讥失教也", "不称「兄」：罪不在段之叛，在兄之不教"),
        ("谓之郑志", "他等的是「袭郑」那一天，心迹被写了出来"),
        ("不言出奔，难之也", "逃而不书「奔」：此事的难言处，史家留白"),
    ]
    top = 196
    for i, (k, v) in enumerate(rows):
        y = top + i * 46
        f.t(56, y, "一二三四五"[i], 11, LG, "start")
        f.t(100, y, k, 15, INK, "start", 1)
        f.t(392, y, v, 10.5, BR, "start")
        f.line(56, y + 12, 704, y + 12, LINE, 0.6)

    f.concl("五句判词，句句落在「郑伯」二字上")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    out_story = os.path.join(ROOT, "assets", "story")
    os.makedirs(out_story, exist_ok=True)
    open(os.path.join(out_story, "cj001a.html"), "w", encoding="utf-8").write(build_story_html())
    print("story: assets/story/cj001a.html")
    print("svg: %s" % build_svg())
