#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ020 双图：故事图（HTML·横陈而北）、义理图（SVG·三逐不克，衡陈而北）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公九年：横陈而北",
    "sub": "斗廉没有多一个兵，只多了一个「背」",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "纪季姜归于京师：唯王后书",
         "line": "纪国的季姜出嫁到京师。传只补一句例：凡诸侯之女出嫁，唯嫁为王者书。",
         "quote": "九年春，纪季姜归于京师。凡诸侯之女行，唯王后书。",
         "note": "书其行，不书其逆；送之者隐，受之者显。书法替人选了主角。"},
        {"t": "夏·秋", "head": "夏四月、秋七月：无事亦书时",
         "line": "经于四时之首各书月份，虽无事而不阙。",
         "quote": "夏，四月。秋，七月。",
         "note": "宁书空月，不删时次——「时」是经的骨架。"},
        {"t": "春", "head": "巴请好于邓，楚使道朔将巴客以聘",
         "line": "巴子使韩服告于楚，请与邓为好；楚子使道朔率巴国使者往邓聘问。",
         "quote": "巴子使韩服告于楚，请与邓为好。楚子使道朔将巴客以聘于邓。",
         "note": "巴要通邓，得借楚的道；楚答应得爽快。一条路上，三种算计。"},
        {"t": "春", "head": "鄾人夺币，杀道朔与巴行人",
         "line": "邓国南鄙鄾地之人攻其使团，夺走聘礼，杀了道朔和巴国使者。",
         "quote": "邓南鄙鄾人攻而夺之币，杀道朔及巴行人。",
         "note": "一场聘问死在半路。杀的不是两个人，是一条路。", "hi": True},
        {"t": "春", "head": "薳章让邓，邓人弗受",
         "line": "楚子使薳章责让邓国，邓人拒不接受。",
         "quote": "楚子使薳章让于邓，邓人弗受。",
         "note": "一句「弗受」，兵端就定了。让是最后一次不用兵的机会。", "hi": True},
        {"t": "夏", "head": "斗廉帅楚巴之师围鄾；邓二甥救之",
         "line": "楚使斗廉率楚师与巴师围鄾。邓国养甥、聃甥率师来救。",
         "quote": "夏，楚使斗廉帅师及巴师围鄾。邓养甥、聃甥帅师救鄾。",
         "note": "围的是边邑，救的是国体。邓人不能不来。"},
        {"t": "夏", "head": "三逐巴师，不克",
         "line": "邓师三次冲击巴师，三次都没有得手。",
         "quote": "三逐巴师，不克。",
         "note": "三次都朝同一个方向用力；「不克」之后不作一问：为何不克。", "hi": True},
        {"t": "夏", "head": "衡陈而北：邓人逐之，背巴师，夹攻",
         "line": "斗廉把楚师横列在巴师之中接战，一交即佯败后退。邓人追楚，追过了楚阵——背后就是巴师。楚巴夹攻，邓师大败，鄾人夜里溃散。",
         "quote": "斗廉衡陈其师于巴师之中以战，而北。邓人逐之，背巴师。而夹攻之，邓师大败，鄾人宵溃。",
         "note": "六十字，七步，一步不虚。他不增一卒，只把「背」预先摆好。", "hi": True},
        {"t": "秋", "head": "五国伐曲沃",
         "line": "虢仲、芮伯、梁伯、荀侯、贾伯，五国共伐曲沃。",
         "quote": "秋，虢仲、芮伯、梁伯、荀侯、贾伯伐曲沃。",
         "note": "经不书「王命」。诸侯自发的合力——篡者第一次撞上的不是天子，是同类。"},
        {"t": "冬", "head": "曹大子来朝，初献乐奏而叹",
         "line": "曹世子射姑来朝，鲁以上卿之礼待之；享礼初献、乐声一起，他叹了口气。施父曰：「曹大子其有忧乎，非叹所也。」",
         "quote": "冬，曹大子来朝，宾之以上卿，礼也。享曹大子，初献，乐奏而叹。施父曰：「曹大子其有忧乎，非叹所也。」",
         "note": "礼所不在，一叹即露。传只记一个声音，不下判语。", "hi": True},
    ],
}


def build_svg():
    f = Fig("横陈而北：三逐无功", "cj020b-heng-chen-er-bei")

    f.t(60, 96, "一　邓：三次尝试，一个方向", 10.5, LG, "start")
    f.t(400, 96, "二　楚：一次变阵，一个位置", 10.5, LG, "start")

    f.rect(60, 108, 300, 92, stroke=BR, fill="#FCFAF6")
    for i, s in enumerate(["一逐　冲其正面", "二逐　仍冲其正面", "三逐　仍不克"]):
        f.t(76, 132 + i * 22, s, 10, INK if i < 2 else OCH, "start")

    f.rect(400, 108, 300, 92, stroke=BR, fill="#FCFAF6")
    for i, s in enumerate(["一　楚师横插巴师之中", "二　一交即退，让出空位", "三　邓人追过，背朝巴师"]):
        f.t(416, 132 + i * 22, s, 10, INK if i < 2 else OCH, "start")

    f.t(60, 224, "三　这一退，把「背」交了出去", 10.5, LG, "start")

    boxes = [(60, "追击者", "邓师三逐不克，见楚退"),
             (290, "追过楚阵", "阵已横列，一穿即过"),
             (520, "背朝巴师", "楚巴夹攻，邓师败绩")]
    for i, (x, head, note) in enumerate(boxes):
        stroke = OCH if i == 2 else BR
        f.rect(x, 236, 180, 58, stroke=stroke, fill="#FBF3EC" if i == 2 else "#FCFAF6")
        f.t(x + 90, 260, head, 10.5, OCH if i == 2 else INK)
        f.t(x + 90, 281, note, 9, BR)
        if i < 2:
            f.arr(x + 182, 265, x + 226, 265, BR, 1.0)

    f.t(340, 320, "斗廉不增一卒，只把「背」预先摆好", 9.5, BR)

    f.t(60, 352, "秋：虢仲、芮伯、梁伯、荀侯、贾伯伐曲沃——五国之力，无王命", 9.5, LG, "start")
    f.t(60, 376, "冬：曹大子来朝，初献乐奏而叹——施父曰「非叹所也」", 9.5, LG, "start")
    f.t(60, 404, "三逐者力也，衡陈者位也，五国伐曲沃者势也", 9, BR, "start")

    f.concl("三逐不移其向，一北已造其背")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj020a",
                     kicker="CJ020　图一 · 故事图",
                     nav='<a href="../ch/cj019.html">← 上一篇</a>｜<a href="../ch/cj020.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
