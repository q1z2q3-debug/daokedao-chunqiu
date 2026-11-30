#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ127 双图：故事图（HTML·自己召来的）、义理图（SVG·己则取之）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十三年：自己召来的",
    "sub": "四句话，四个人，把上一年的账结清",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "莒恃晋而不事齐",
         "line": "靠着远处的强国，不理近处的邻居，于是挨打。",
         "quote": "（传）十三年春，齐师伐莒，莒恃晋而不事齐故也。",
         "note": "恃远慢近。", "hi": True},
        {"t": "夏", "head": "楚子伐宋，以其救萧",
         "line": "去年救萧的账，今年被人来讨。",
         "quote": "（传）夏，楚子伐宋，以其救萧也。",
         "note": "救难有代价。", "hi": False},
        {"t": "夏", "head": "唯宋可以免焉",
         "line": "清丘四国盟誓，只有宋国真的去救了。",
         "quote": "（传）君子曰：「清丘之盟，唯宋可以免焉。」",
         "note": "盟誓的第二年。", "hi": True},
        {"t": "秋", "head": "赤狄伐晋，及清",
         "line": "外族军队一路打进晋国，到了清原。",
         "quote": "（传）秋，赤狄伐晋，及清。",
         "note": "祸自外来。", "hi": False},
        {"t": "秋", "head": "先縠召之也",
         "line": "五个字，把这场兵祸接到了一个人名下。",
         "quote": "（传）……先縠召之也。",
         "note": "怨有出口。", "hi": True},
        {"t": "冬", "head": "讨邲之败，与清之师",
         "line": "两笔账，一个人，一起算。",
         "quote": "（传）冬，晋人讨邲之败，与清之师，归罪于先縠而杀之。",
         "note": "同一性子。", "hi": True},
        {"t": "冬", "head": "尽灭其族",
         "line": "这一刀，不只落在一个人身上。",
         "quote": "（传）……而杀之，尽灭其族。",
         "note": "刚愎的代价。", "hi": True},
        {"t": "冬", "head": "恶之来也，己则取之",
         "line": "君子的判词，只有八个字。",
         "quote": "（传）君子曰：「恶之来也，己则取之，其先縠之谓乎！」",
         "note": "断。", "hi": True},
        {"t": "冬", "head": "苟利社稷，请以我说",
         "line": "同年另一人，把罪名揽到自己身上。",
         "quote": "（传）孔达曰：「苟利社稷，请以我说，罪我之由。我则为政而亢大国之讨，将以谁任？我则死之。」",
         "note": "自认。", "hi": True},
    ],
}


def build_svg():
    f = Fig("四事一链：从恃到取", "cj127b-ji-ze-qu-zhi")

    f.t(60, 86, "一　一年四事", 10.5, LG, "start")
    a = [("齐师伐莒", "莒恃晋而不事齐"), ("楚子伐宋", "以其救萧"),
         ("秋，螽", "灾"), ("晋杀先縠", "以罪讨")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.0, INK)
        f.t(x + 71, 146, n, 5.4, BR)

    f.t(60, 178, "二　先縠之终：两账并算", 10.5, LG, "start")
    b = [("召狄及清", "怨之外泄"), ("讨邲与清", "两账一人"),
         ("尽灭其族", "极刑"), ("己则取之", "自招")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.0, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　两义：免与认", 10.5, LG, "start")
    c = [("唯宋可以免焉", "真救难"), ("罪无所归将加而师", "逼迫"),
         ("请以我说", "自认"), ("我则为政将以谁任", "无可推")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.6, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "一篇四句，句句是上年的回声：恃在莒，信在宋，怨在先縠，义在孔达；同一年的两个「死」字，分在「为谁」", 6.0, BR, "start")

    f.concl("己则取之")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj127a",
                     kicker="CJ127　图一 · 故事图",
                     nav='<a href="../ch/cj126.html">← 上一篇</a>｜<a href="../ch/cj127.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
