#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ007 双图：故事图（HTML·一岁五账）、义理图（SVG·五事五判）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公七年：一岁五账",
    "sub": "名 · 时 · 亲 · 义 · 宾——五件小事，五次量",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "叔姬归于纪",
         "line": "周历三月，叔姬嫁于纪。经书「王三月」，用周正。",
         "quote": "七年春，王三月，叔姬归于纪。",
         "note": "此年唯一一条纯记事、无判语的经条。"},
        {"t": "春", "head": "滕侯卒，不书名",
         "line": "滕侯卒，经不书其名，因未与鲁同盟。",
         "quote": "七年春，滕侯卒。不书名，未同盟也。",
         "note": "名字不是身份，是关系的凭证。", "hi": True},
        {"t": "春", "head": "传发凡：同盟称名，谓之礼经",
         "line": "凡诸侯同盟则称名；死则赴以名，告终、称嗣，以继好息民，谓之礼经。",
         "quote": "凡诸侯同盟，于是称名；故薨则赴以名，告终、称嗣也，以继好息民，谓之礼经。",
         "note": "记账不是为记，是为续：继好、息民四字是账的目的。", "hi": True},
        {"t": "夏", "head": "城中丘：书，不时也",
         "line": "夏，筑城于中丘。经书之，因夺农时。",
         "quote": "夏，城中丘。书，不时也。",
         "note": "同一件工程，做在农隙则合，做在农忙则罪。"},
        {"t": "夏", "head": "齐侯使其弟年来聘，有礼",
         "line": "齐僖公派其弟夷仲年来鲁行聘礼，传曰「有礼」。",
         "quote": "齐侯使其弟年来聘。有礼。",
         "note": "礼有三重：聘是礼，使弟是亲亲，来鲁是睦邻。"},
        {"t": "秋", "head": "公伐邾，为宋讨也",
         "line": "隐公伐邾，传曰「为宋讨也」——邾曾导郑伐宋。",
         "quote": "秋，公伐邾，为宋讨也。",
         "note": "伐要有名义：为谁而伐，比伐本身更该记。"},
        {"t": "冬", "head": "天王使凡伯来聘",
         "line": "周桓王派卿士凡伯来鲁行聘礼。",
         "quote": "冬，天王使凡伯来聘。",
         "note": "王使之聘，是这一年里最高规格的一礼。"},
        {"t": "冬", "head": "戎伐凡伯于楚丘以归：弗宾之账",
         "line": "戎人在楚丘劫走凡伯。初，戎朝于周，向公卿致币，凡伯不以宾礼相待。",
         "quote": "戎伐凡伯于楚丘以归。初，戎朝于周，发币于公卿，凡伯弗宾。",
         "note": "不是偶然遭劫，是旧账到期：礼有账期，且账期很长。", "hi": True},
    ],
}


def build_svg():
    f = Fig("五事五判：名 · 时 · 亲 · 义 · 宾", "cj007b-wu-shi-wu-pan")

    # 中轴
    f.line(330, 96, 330, 372, BR, 0.8)
    f.t(330, 88, "礼", 13, OCH, "middle")
    f.t(330, 384, "度", 13, OCH, "middle")

    rows = [
        ("滕侯卒", "不书名：未同盟", True),
        ("城中丘", "书，不时也", False),
        ("齐侯使其弟年来聘", "称弟：有礼", False),
        ("公伐邾", "为宋讨也", False),
        ("戎伐凡伯于楚丘", "初，弗宾", True),
    ]
    y = 116
    for i, (left, right, hi) in enumerate(rows):
        f.dot(330, y - 6, 3.4, OCH if hi else BR)
        f.t(60, y, left, 13, INK, "start")
        f.t(352, y, right, 11, OCH if hi else BR, "start")
        if i < 4:
            pass
        y += 56

    f.t(60, 404, "名是凭证，时是刻度，亲是等，义是名，宾是秤", 10.5, LG, "start")

    f.concl("礼不是虚文，它有账期：今日拨歪一寸，来日在别处到期")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj007a",
                     kicker="CJ007　图一 · 故事图",
                     nav='<a href="../ch/cj006.html">← 上一篇</a>｜<a href="../ch/cj007.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
