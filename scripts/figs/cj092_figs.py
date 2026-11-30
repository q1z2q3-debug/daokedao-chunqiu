#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ092 双图：故事图（HTML·没有见到主人的客人）、义理图（SVG·卿不会公侯）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十九年：没有见到主人的客人",
    "sub": "礼没有在大事上崩，是在座位上崩的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "介葛卢来朝，舍于昌衍之上",
         "line": "远客到了，先给住处。",
         "quote": "（传）二十九年春，介葛卢来朝，舍于昌衍之上。",
         "note": "待客的第一件事，是安顿。", "hi": True},
        {"t": "春", "head": "公在会，馈之刍米，礼也",
         "line": "主人不在，礼不能空。",
         "quote": "（传）公在会，馈之刍米，礼也。",
         "note": "最贱的东西，写进了《春秋》。", "hi": True},
        {"t": "夏", "head": "盟于翟泉，寻践土之盟",
         "line": "霸业不是一次会，是一年一续。",
         "quote": "（传）公会王子虎、晋狐偃、宋公孙固、齐国归父……盟于翟泉，寻践土之盟。",
         "note": "续约，才叫霸。", "hi": True},
        {"t": "夏", "head": "且谋伐郑也",
         "line": "会盟的另一面，是军议。",
         "quote": "（传）寻践土之盟，且谋伐郑也。",
         "note": "同一张桌上，谈盟也谈兵。", "hi": True},
        {"t": "夏", "head": "卿不书，罪之也",
         "line": "不写他们的名字，就是责他们。",
         "quote": "（传）卿不书，罪之也。",
         "note": "《春秋》最细的一笔褒贬。", "hi": True},
        {"t": "夏", "head": "在礼，卿不会公、侯",
         "line": "谁能与谁同席，就是秩序本身。",
         "quote": "（传）在礼，卿不会公、侯，会伯、子、男可也。",
         "note": "座位上的规矩，比战场上的胜负更日常。", "hi": True},
        {"t": "秋", "head": "大雨雹，为灾也",
         "line": "书，是因为有人受了害。",
         "quote": "（传）秋，大雨雹，为灾也。",
         "note": "不成灾，不书。", "hi": True},
        {"t": "冬", "head": "以未见公，故复来朝",
         "line": "一趟白跑，就再跑一趟。",
         "quote": "（传）冬，介葛卢来，以未见公，故复来朝。",
         "note": "他只为「没见到人」这一件事而来。", "hi": True},
        {"t": "冬", "head": "礼之，加燕好",
         "line": "礼可以加厚，不能减薄。",
         "quote": "（传）礼之，加燕好。",
         "note": "上次欠的，这次补上。", "hi": True},
        {"t": "冬", "head": "闻牛鸣：是生三牺，皆用之矣",
         "line": "他听出来的，不是神异，是本事。",
         "quote": "（传）介葛卢闻牛鸣，曰：是生三牺，皆用之矣，其音云。",
         "note": "一头牛的叫声，也有它的来历。", "hi": True},
        {"t": "冬", "head": "问之而信",
         "line": "记下来，还要核一遍。",
         "quote": "（传）问之而信。",
         "note": "《左传》记异的规矩。", "hi": True},
    ],
}


def build_svg():
    f = Fig("卿不会公、侯", "cj092b-qing-bu-hui-gong-hou")

    f.t(60, 86, "一　待客：人没见到，礼不能空", 10.5, LG, "start")
    a = [("舍于昌衍之上", "先安顿住处"), ("馈之刍米", "最贱也要给"),
         ("复来朝", "一趟白跑再跑"), ("加燕好", "可加厚不可减薄")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　盟：霸业要一年一续", 10.5, LG, "start")
    b = [("盟于翟泉", "续践土之盟"), ("且谋伐郑", "会盟即军议"),
         ("卿不书", "不写名也是责"), ("卿不会公侯", "座位即秩序")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　两件小事：一场雹与一头牛", 10.5, LG, "start")
    c = [("大雨雹", "为灾而书"), ("书灾看受害", "不成灾不书"),
         ("三牺之鸣", "本事可核"), ("问之而信", "记异必核")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "本年无兵无霸，只有一位没见到主人的客人、一群坐错位的卿、一场砸坏庄稼的雹", 7.7, BR, "start")

    f.concl("卿不会公、侯")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj092a",
                     kicker="CJ092　图一 · 故事图",
                     nav='<a href="../ch/cj091.html">← 上一篇</a>｜<a href="../ch/cj092.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
