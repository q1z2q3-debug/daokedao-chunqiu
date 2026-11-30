#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ083 双图：故事图（HTML·量一量自己）、义理图（SVG·量力而动）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十年：量一量自己",
    "sub": "成败由己，不由人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "新作南门。书，不时也",
         "line": "修个城门也要记。",
         "quote": "（传）二十年春，新作南门。书，不时也。",
         "note": "役民要合农时。", "hi": True},
        {"t": "春", "head": "凡启塞从时",
         "line": "连开门关门都有节令。",
         "quote": "（传）凡启塞从时。",
         "note": "礼不是虚文，是时间表。", "hi": True},
        {"t": "夏", "head": "滑人叛郑而服于卫",
         "line": "小国的忠诚是租来的。",
         "quote": "（传）滑人叛郑而服于卫。",
         "note": "向背就是大国的账。", "hi": True},
        {"t": "夏", "head": "郑公子士、泄堵寇帅师入滑",
         "line": "「入」不是「灭」。",
         "quote": "（传）夏，郑公子士、泄堵寇帅师入滑。",
         "note": "史笔于此极严。", "hi": True},
        {"t": "秋", "head": "齐、狄盟于邢，为邢谋卫难也",
         "line": "卫强了，就有人扶邢。",
         "quote": "（传）秋，齐、狄盟于邢，为邢谋卫难也。",
         "note": "制衡。", "hi": True},
        {"t": "秋", "head": "于是卫方病邢",
         "line": "胜利的账，晚一年到。",
         "quote": "（传）于是卫方病邢。",
         "note": "打了才知麻烦。", "hi": True},
        {"t": "冬", "head": "随以汉东诸侯叛楚",
         "line": "替人出头的，先替人挨刀。",
         "quote": "（传）随以汉东诸侯叛楚。",
         "note": "小国之勇。", "hi": True},
        {"t": "冬", "head": "楚鬥穀於菟帅师伐随，取成而还",
         "line": "不灭随，只要一个和约。",
         "quote": "（传）冬，楚鬥穀於菟帅师伐随，取成而还。",
         "note": "楚要的是秩序。", "hi": True},
        {"t": "冬", "head": "随之见伐，不量力也",
         "line": "挨打的理由是算错自己。",
         "quote": "（传）君子曰：随之见伐，不量力也。",
         "note": "不是有错，是算错。", "hi": True},
        {"t": "冬", "head": "量力而动，其过鲜矣",
         "line": "不是不动，是先量再动。",
         "quote": "（传）量力而动，其过鲜矣。",
         "note": "一条可用的法则。", "hi": True},
        {"t": "冬", "head": "善败由己，而由人乎哉",
         "line": "责任收回到自己身上。",
         "quote": "（传）善败由己，而由人乎哉？",
         "note": "全书反复说的一句。", "hi": True},
        {"t": "冬", "head": "以欲从人则可，以人从欲鲜济",
         "line": "让别人顺着你，难。",
         "quote": "（传）臧文仲闻之曰：以欲从人，则可；以人从欲，鲜济。",
         "note": "明年鹿上、盂之会即验。", "hi": True},
    ],
}


def build_svg():
    f = Fig("量力而动", "cj083b-liang-li-er-dong")

    f.t(60, 86, "一　时：做事要合节令", 10.5, LG, "start")
    a = [("新作南门，不时也", "役民合农时"), ("凡启塞从时", "开门也有节令"),
         ("郜子来朝", "小国来朝")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 6.9, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　量：先量自己，再动手", 10.5, LG, "start")
    b = [("随以汉东诸侯叛楚", "替人出头先挨刀"), ("取成而还", "楚只要秩序"),
         ("不量力也", "算错了自己")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.8, (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　欲：顺人则济，强人则鲜", 10.5, LG, "start")
    c = [("量力而动，其过鲜矣", "先量再动"), ("善败由己", "责任归己"),
         ("谓行多露", "怕也是量力"), ("以人从欲，鲜济", "顺人才能成")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "此年无大战，只有几笔小账：卫胜而病邢，随叛而取成，宋欲而人从之难——皆「量力」二字之注脚", 7.1, BR, "start")

    f.concl("量力而动")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj083a",
                     kicker="CJ083　图一 · 故事图",
                     nav='<a href="../ch/cj082.html">← 上一篇</a>｜<a href="../ch/cj083.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
