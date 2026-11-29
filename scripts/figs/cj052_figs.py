#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ052 双图：故事图（HTML·去看热闹的人）、义理图（SVG·观/谏/谮）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十三年：去看热闹的人",
    "sub": "君举必书：位置越高，能做的事越少",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公至自齐",
         "line": "上年如齐纳币，本年归鲁。",
         "quote": "（经）二十有三年，春，公至自齐。",
         "note": "一往一归，史皆书之。", "hi": True},
        {"t": "夏", "head": "公如齐观社",
         "line": "齐社盛张，男女聚观，国君特意前往。",
         "quote": "（传）夏，公如齐观社，非礼也。",
         "note": "看一场热闹，记一笔不合法。", "hi": True},
        {"t": "夏", "head": "曹刿谏曰「不可」",
         "line": "「夫礼，所以整民也。」",
         "quote": "（传）曹刿谏曰：「不可。夫礼，所以整民也。」",
         "note": "礼先整君，君整则民整。", "hi": True},
        {"t": "夏", "head": "三事各有其礼",
         "line": "会训上下之则，朝正班爵之义，征伐讨其不然。",
         "quote": "（传）故会以训上下之则，制财用之节；朝以正班爵之义，帅长幼之序；征伐以讨其不然。",
         "note": "一件事只有三种名目。", "hi": True},
        {"t": "夏", "head": "「非是，君不举矣」",
         "line": "不在名目内的出行，是无名的出行。",
         "quote": "（传）非是，君不举矣。",
         "note": "名目，就是合法性。", "hi": True},
        {"t": "夏", "head": "「君举必书，书而不法，后嗣何观」",
         "line": "史比君长：君在位数十年，史在册数百年。",
         "quote": "（传）君举必书，书而不法，后嗣何观？",
         "note": "把当下放进子孙的将来。", "hi": True},
        {"t": "夏", "head": "荆人来聘",
         "line": "楚始通鲁。",
         "quote": "（经）荆人来聘。",
         "note": "「人」者，略之。", "hi": True},
        {"t": "夏", "head": "公及齐侯遇于谷；萧叔朝公",
         "line": "遇者不期，朝者来见。",
         "quote": "（经）公及齐侯遇于谷。萧叔朝公。",
         "note": "鲁齐之密，小国之附。", "hi": True},
        {"t": "秋", "head": "丹桓宫之楹",
         "line": "把祖庙的柱子漆成朱红。",
         "quote": "（传）秋，丹桓宫之楹。",
         "note": "败坏从一根柱子开始。", "hi": True},
        {"t": "秋", "head": "晋桓、庄之族逼，献公患之",
         "line": "群公子势大，逼于公室。",
         "quote": "（传）晋桓、庄之族逼，献公患之。",
         "note": "内忧比外患更难。", "hi": True},
        {"t": "秋", "head": "士蒍曰：「去富子，则群公子可谋」",
         "line": "先除最富最强的一家。",
         "quote": "（传）士蒍曰：「去富子，则群公子可谋也已。」",
         "note": "去其首，则余者孤。", "hi": True},
        {"t": "冬", "head": "谮富子而去之；曹伯射姑卒，盟于扈",
         "line": "鲁与齐再盟，晋则初剪。",
         "quote": "（传）士蒍与群公子谋，谮富子而去之。",
         "note": "同一年的两副手段：一在礼，一在谮。", "hi": True},
    ],
}


def build_svg():
    f = Fig("君举必书，后嗣何观", "cj052b-jun-ju-bi-shu")

    f.t(60, 86, "一　观：君举有价", 10.5, LG, "start")
    a = [("公如齐观社", "看一场热闹"), ("非礼也", "三字断语"), ("丹桓宫之楹", "一根柱子的侈")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.8, (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　谏：礼以整民", 10.5, LG, "start")
    b = [("会", "训上下之则，制财用之节"), ("朝", "正班爵之义，帅长幼之序"),
         ("征伐", "讨其不然")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 9.0, INK)
        f.t(x + 98, 240, n, 6.3, BR)

    f.t(60, 272, "三　谮：先除其首", 10.5, LG, "start")
    c = [("桓庄之族逼", "群公子势大"), ("谮富子而去之", "士蒍之谋"), ("其后尽杀群公子", "见庄二十五")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.6, (OCH if i == 1 else INK))
        f.t(x + 98, 332, n, 6.7, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "礼所以整民：先整君，君整则民整；不在名目内的出行，是无名的出行，也是无法的历史", 7.8, BR, "start")

    f.concl("君举必书，后嗣何观")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj052a",
                     kicker="CJ052　图一 · 故事图",
                     nav='<a href="../ch/cj051.html">← 上一篇</a>｜<a href="../ch/cj052.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
