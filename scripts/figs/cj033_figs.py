#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ033 双图：故事图（HTML·大去与心荡）、义理图（SVG·两头并置）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公四年：大去与心荡",
    "sub": "一个国走了，一个王荡了——同一年的两个尽头",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "夫人姜氏享齐侯于祝丘",
         "line": "春二月，夫人姜氏在祝丘以享礼款待齐侯。",
         "quote": "（经）四年春王二月，夫人姜氏享齐侯于祝丘。",
         "note": "诸侯相享是国礼；妇人而享诸侯，是以国礼自处。上年「会」，本年「享」，僭升一级。", "hi": True},
        {"t": "春", "head": "楚武王荆尸，授师孑焉，以伐随",
         "line": "春三月，楚武王用荆尸之阵，授兵于师，以伐随。",
         "quote": "（传）四年春，王三月，楚武王荆尸，授师孑焉，以伐随。",
         "note": "前半是国家之力：授兵、修路、架桥、结营。"},
        {"t": "春", "head": "将齐，入告夫人邓曼曰：余心荡",
         "line": "将斋戒出兵，入内告诉夫人邓曼：我的心在荡。",
         "quote": "将齐，入告夫人邓曼曰：「余心荡。」",
         "note": "不是病，是心的失位。将发大命，而心先动。", "hi": True},
        {"t": "春", "head": "邓曼叹曰：王禄尽矣，盈而荡，天之道也",
         "line": "邓曼叹道：王的福禄到头了。满就会荡，这是天道。",
         "quote": "邓曼叹曰：「王禄尽矣。盈而荡，天之道也。」",
         "note": "八个字，一部盛衰论。物的满，就是人的死。", "hi": True},
        {"t": "春", "head": "若师徒无亏，王薨于行，国之福也",
         "line": "若军队没有损失，王死在行军之中，那是国家的福气。",
         "quote": "「若师徒无亏，王薨于行，国之福也。」",
         "note": "她已经在替这个国家算最小的损失。"},
        {"t": "夏", "head": "王遂行，卒于樠木之下",
         "line": "王于是出发，死在樠木之下。",
         "quote": "王遂行，卒于樠木之下。",
         "note": "死在他自己最满的那一年、最满的那一刻。"},
        {"t": "夏", "head": "除道梁溠，营军临随；随人惧，行成",
         "line": "令尹、莫敖修路架桥，结营逼随。随人恐惧，求和。",
         "quote": "令尹斗祁、莫敖屈重除道梁溠，营军临随。随人惧，行成。",
         "note": "王已经死了，军还在走——这才是最难的一段。"},
        {"t": "夏", "head": "济汉而后发丧",
         "line": "莫敖以王命入盟随侯，请会于汉汭而还。渡过汉水之后才发丧。",
         "quote": "莫敖以王命入盟随侯，且请为会于汉汭而还。济汉而后发丧。",
         "note": "六个字：秘丧以成军。把「王禄尽」这件事，暂时扣在军情之下。", "hi": True},
        {"t": "夏", "head": "纪侯不能下齐，以与纪季",
         "line": "纪侯不肯屈事齐国，把国交给弟弟纪季。",
         "quote": "纪侯不能下齐，以与纪季。",
         "note": "战则国残，降则君辱，走则国亡而君不辱——他选了第三条。", "hi": True},
        {"t": "夏", "head": "纪侯大去其国，违齐难也",
         "line": "夏，纪侯大去其国，是避齐之难。上年「始判」，本年「大去」，纪国至此不在了。",
         "quote": "夏，纪侯大去其国，违齐难也。",
         "note": "不书「灭」，不书「奔」，只书「大去」：国亡了，人不算逃。", "hi": True},
        {"t": "夏", "head": "齐侯葬纪伯姬",
         "line": "六月乙丑，齐侯葬纪伯姬——灭人国的人，葬了人家的女儿。",
         "quote": "（经）六月乙丑，齐侯葬纪伯姬。",
         "note": "这一笔比任何谴责都重：礼由凶手来行。"},
        {"t": "冬", "head": "公及齐人狩于禚",
         "line": "冬，鲁君与齐人在禚地狩猎。经不书「齐侯」，只书「齐人」。",
         "quote": "（经）冬，公及齐人狩于禚。",
         "note": "与杀父之国同猎。不书齐侯，是讳。", "hi": True},
    ],
}


def build_svg():
    f = Fig("两处尽头：一国之去与一王之死", "cj033b-da-qu-yu-xin-dang")

    f.t(60, 96, "一　一王之死：由满而荡", 10.5, LG, "start")
    ch = [("将齐", "余心荡"), ("邓曼", "王禄尽矣"), ("樠木", "卒于行")]
    for i, (a, b) in enumerate(ch):
        x = 60 + i * 150
        f.rect(x, 108, 136, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 68, 134, a, 9, BR)
        f.t(x + 68, 156, b, 9.5, INK)
        if i < 2:
            f.line(x + 136, 139, x + 150, 139, INK, 1)

    f.t(60, 200, "二　一国之去：由屈而亡", 10.5, LG, "start")
    ch2 = [("始判", "以酅入齐"), ("不能下齐", "以与纪季"), ("大去", "违齐难")]
    for i, (a, b) in enumerate(ch2):
        x = 60 + i * 150
        f.rect(x, 212, 136, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 68, 238, a, 9, BR)
        f.t(x + 68, 260, b, 9.5, INK)
        if i < 2:
            f.line(x + 136, 243, x + 150, 243, INK, 1)

    f.t(520, 232, "战则国残", 8.5, BR, "start")
    f.t(520, 252, "降则君辱", 8.5, BR, "start")
    f.t(520, 272, "走则国亡而君不辱", 8.5, OCH, "start")

    f.t(60, 302, "三　两个不写之写", 10.5, LG, "start")
    f.rect(60, 314, 640, 38, stroke=BR, fill="#FCFAF6")
    f.t(76, 338, "齐侯葬纪伯姬（礼由凶手来行）　／　济汉而后发丧（秘丧以成军）", 9, INK, "start")

    f.rect(60, 360, 640, 44, stroke=OCH, fill="#FBF3EC")
    f.t(76, 387, "盈而荡，天之道也——不是外敌使你得败，是你自己先满", 9.5, OCH, "start")

    f.concl("心荡者禄尽，不能下者国去")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj033a",
                     kicker="CJ033　图一 · 故事图",
                     nav='<a href="../ch/cj032.html">← 上一篇</a>｜<a href="../ch/cj033.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
