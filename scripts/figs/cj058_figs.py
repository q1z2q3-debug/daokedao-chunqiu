#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ058 双图：故事图（HTML·什么该记）、义理图（SVG·四条凡例）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十九年：什么该记",
    "sub": "史家的笔不是流水账，是一把尺子",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "新作延厩",
         "line": "春天新建养马之舍。",
         "quote": "（传）二十九年，春，新作延厩。",
         "note": "春天农事将起，兴土木为不时。", "hi": True},
        {"t": "春", "head": "书，不时也",
         "line": "史书记之，因为不合时令。",
         "quote": "（传）书，不时也。",
         "note": "事无善恶，时有其宜。", "hi": True},
        {"t": "春", "head": "凡马，日中而出，日中而入",
         "line": "春分出牧，秋分入厩。",
         "quote": "（传）凡马，日中而出，日中而入。",
         "note": "连马都有节气。", "hi": True},
        {"t": "夏", "head": "郑人侵许",
         "line": "不敲钟鼓，入其境。",
         "quote": "（经）夏，郑人侵许。",
         "note": "名不正，故曰「侵」。", "hi": True},
        {"t": "夏", "head": "凡师，有钟鼓曰伐",
         "line": "声罪致讨，名正。",
         "quote": "（传）凡师，有钟鼓曰伐。",
         "note": "打仗也先要正名。", "hi": True},
        {"t": "夏", "head": "无曰侵，轻曰袭",
         "line": "不宣而进曰侵，乘其不备曰袭。",
         "quote": "（传）无曰侵，轻曰袭。",
         "note": "三字之别，罪等递增。", "hi": True},
        {"t": "秋", "head": "有蜚，为灾也",
         "line": "食苗之虫，成了灾。",
         "quote": "（传）秋，有蜚，为灾也。",
         "note": "记异，是为了记灾。", "hi": True},
        {"t": "秋", "head": "凡物，不为灾不书",
         "line": "不成灾的异事，不记。",
         "quote": "（传）凡物，不为灾不书。",
         "note": "不写，也是判断。", "hi": True},
        {"t": "冬", "head": "城诸及防，书，时也",
         "line": "冬月农隙，动土得时。",
         "quote": "（传）冬，十二月，城诸及防，书，时也。",
         "note": "同一类工程，不同月份，不同评语。", "hi": True},
        {"t": "冬", "head": "凡土功：龙见毕务，火见致用",
         "line": "苍龙出而止农，大火出而备器。",
         "quote": "（传）凡土功，龙见而毕务，戒事也；火见而致用。",
         "note": "一年只有一个动土的窗口。", "hi": True},
        {"t": "冬", "head": "水昏正而栽，日至而毕",
         "line": "定星中天立柱，冬至停工。",
         "quote": "（传）水昏正而栽，日至而毕。",
         "note": "工程之历，即民生之历。", "hi": True},
        {"t": "冬", "head": "纪叔姬卒；樊皮叛王",
         "line": "一旧族之终，一畿内之叛。",
         "quote": "（经）十有二月，纪叔姬卒。（传）樊皮叛王。",
         "note": "王室之衰，写在一句短记里。", "hi": True},
    ],
}


def build_svg():
    f = Fig("书，不时也", "cj058b-shu-bu-shi-ye")

    f.t(60, 86, "一　时：同工而异月", 10.5, LG, "start")
    a = [("春，新作延厩", "书，不时也"), ("凡马日中出入", "物有其时"), ("冬，城诸及防", "书，时也")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.6, (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　名：伐、侵、袭", 10.5, LG, "start")
    b = [("有钟鼓曰伐", "声罪致讨"), ("无曰侵", "不宣而进"), ("轻曰袭", "乘其不备")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 8.0, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　记与不记；动土的窗口", 10.5, LG, "start")
    c = [("有蜚，为灾也", "不为灾则不书"), ("龙见毕务，水昏正而栽", "日至而毕"),
         ("樊皮叛王", "四字起一案")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, (6.9 if i == 1 else 7.4), (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.9, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "凡例是尺，事变是物：尺量物，物亦校验尺；懂得不写，比懂得写更难", 8.0, BR, "start")

    f.concl("书，不时也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj058a",
                     kicker="CJ058　图一 · 故事图",
                     nav='<a href="../ch/cj057.html">← 上一篇</a>｜<a href="../ch/cj058.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
