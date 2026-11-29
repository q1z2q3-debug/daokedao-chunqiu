#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ064 双图：故事图（HTML·搬家的那一国）、义理图（SVG·霸主三职）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公元年：搬家的那一国",
    "sub": "救到底，才算救",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "不称即位，公出故也",
         "line": "新君是被人从外面请回来的。",
         "quote": "（传）不称即位，公出故也。公出复入，不书，讳之也。",
         "note": "讳国恶，礼也。", "hi": True},
        {"t": "春", "head": "三师次于聂北，救邢",
         "line": "先驻下，再动手。",
         "quote": "（经）齐师、宋师、曹师次于聂北，救邢。",
         "note": "救不是冲上去。", "hi": True},
        {"t": "春", "head": "邢人溃，出奔师",
         "line": "国已不能自守，人先投军。",
         "quote": "（传）邢人溃，出奔师。",
         "note": "溃者，散也。", "hi": True},
        {"t": "春", "head": "具邢器用而迁之，师无私焉",
         "line": "连家当一起搬，一件不取。",
         "quote": "（传）具邢器用而迁之，师无私焉。",
         "note": "手不伸，才可信。", "hi": True},
        {"t": "夏六月", "head": "邢迁于夷仪",
         "line": "地可以弃，国不可以灭。",
         "quote": "（经）夏六月，邢迁于夷仪。",
         "note": "迁以存国。", "hi": True},
        {"t": "夏", "head": "三国城邢，救患也",
         "line": "替它把城墙筑好。",
         "quote": "（传）诸侯城之，救患也。",
         "note": "救到它能自己站着。", "hi": True},
        {"t": "夏", "head": "救患、分灾、讨罪，礼也",
         "line": "霸主的三项职务。",
         "quote": "（传）凡侯伯，救患、分灾、讨罪，礼也。",
         "note": "做全了叫霸。", "hi": True},
        {"t": "秋", "head": "楚人伐郑，郑即齐故也",
         "line": "伐郑不为郑，为齐。",
         "quote": "（传）楚人伐郑，郑即齐故也。",
         "note": "南方的对手到了。", "hi": True},
        {"t": "秋八月", "head": "盟于荦，谋救郑也",
         "line": "盟不为礼，为事。",
         "quote": "（传）盟于荦，谋救郑也。",
         "note": "危机响应机制。", "hi": True},
        {"t": "秋九月", "head": "公败邾师于偃",
         "line": "打的是「将归」之戍。",
         "quote": "（传）公败邾师于偃，虚丘之戍将归者也。",
         "note": "新君先立威。", "hi": True},
        {"t": "冬", "head": "败莒师于郦，获莒挐；赐季友汶阳及费",
         "line": "季友受田，季氏生根。",
         "quote": "（传）公子友败诸郦，获莒子之弟挐……公赐季友汶阳之田及费。",
         "note": "一次赏赐长出三百年。", "hi": True},
        {"t": "冬十二月", "head": "夫人氏之丧至自齐",
         "line": "齐杀之，鲁葬之；君子曰「已甚」。",
         "quote": "（传）君子以齐人之杀哀姜也为已甚矣。",
         "note": "批评的分寸，也在礼里。", "hi": True},
    ],
}


def build_svg():
    f = Fig("救患、分灾、讨罪", "cj064b-jiu-huan-fen-zai-tao-zui")

    f.t(60, 86, "一　侯伯三职：本年之例", 10.5, LG, "start")
    a = [("救患：救邢城邢", "三步才救完"), ("分灾：具器用而迁", "师无私焉"),
         ("讨罪：盟荦谋救郑", "讨在次年")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.2, (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　鲁：名、威、赏", 10.5, LG, "start")
    b = [("不称即位", "公出故也"), ("讳国恶", "不书非改书"),
         ("败邾于偃", "趁其将归"), ("赐季友汶阳及费", "恩变成结构")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 7.0, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.6, (OCH if i == 3 else BR))

    f.t(60, 272, "三　哀姜之丧：两边的「已甚」", 10.5, LG, "start")
    c = [("齐人杀之于夷", "越界之一"), ("鲁请其尸而葬", "犹以夫人之礼"),
         ("君子曰已甚", "太过亦失礼")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 308, h, 7.2, INK)
        f.t(x + 98, 332, n, 7.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "先证自己不贪，别人才肯让你主持；救到能自立，才叫救完——半途的援手，比不援更伤人", 7.6, BR, "start")

    f.concl("救患、分灾、讨罪，礼也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj064a",
                     kicker="CJ064　图一 · 故事图",
                     nav='<a href="../ch/cj063.html">← 上一篇</a>｜<a href="../ch/cj064.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
