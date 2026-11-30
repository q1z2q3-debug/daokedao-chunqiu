#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ151 双图：故事图（HTML·一个字的重量）、义理图（SVG·非宋地追书也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公元年：一个字的重量",
    "sub": "围彭城 · 不登叛人 · 新君四岁",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公即位",
         "line": "鲁襄公即位——这一年他才四岁。",
         "quote": "（经）元年春，王正月，公即位。",
         "note": "新君。", "hi": False},
        {"t": "春", "head": "九国围宋彭城",
         "line": "仲孙蔑会晋栾黡、宋华元、卫宁殖及曹莒邾滕薛，围宋彭城。",
         "quote": "（经）仲孙蔑会晋栾黡、宋华元、卫宁殖、曹人、莒人、邾人、滕人、薛人围宋彭城。",
         "note": "合围。", "hi": True},
        {"t": "春", "head": "非宋地，追书也",
         "line": "彭城此时属楚，书「宋彭城」是事后追记。",
         "quote": "（传）元年春己亥，围宋彭城。非宋地，追书也。",
         "note": "纲。", "hi": True},
        {"t": "春", "head": "为宋讨鱼石，故称宋",
         "line": "此役为宋讨叛，故以地归宋。",
         "quote": "（传）于是为宋讨鱼石，故称宋。",
         "note": "正名。", "hi": True},
        {"t": "春", "head": "不登叛人也",
         "line": "不录叛臣之名——不予其名分。",
         "quote": "（传）且不登叛人也。",
         "note": "贬。", "hi": True},
        {"t": "春", "head": "谓之宋志",
         "line": "照宋人之心愿书之。",
         "quote": "（传）谓之宋志。",
         "note": "立场。", "hi": True},
        {"t": "春", "head": "置诸瓠丘",
         "line": "彭城降晋，晋人以宋五大夫归，安置于瓠丘。",
         "quote": "（传）彭城降晋，晋人以宋五大夫在彭城者归，置诸瓠丘。",
         "note": "安置。", "hi": False},
        {"t": "春", "head": "齐大子光为质于晋",
         "line": "齐人未会彭城，晋人以为讨；二月，齐以太子光为质。",
         "quote": "（传）齐人不会彭城，晋人以为讨。二月，齐大子光为质于晋。",
         "note": "代价。", "hi": True},
        {"t": "夏", "head": "入其郛，败其徒兵于洧上",
         "line": "韩厥、荀偃帅诸侯之师伐郑，入外城，败郑步兵于洧水之滨。",
         "quote": "（传）夏五月，晋韩厥、荀偃帅诸侯之师伐郑，入其郛，败其徒兵于洧上。",
         "note": "深。", "hi": True},
        {"t": "夏", "head": "以鄫之师侵楚焦、夷及陈",
         "line": "东诸侯次鄫以待；晋师率鄫之师侵楚焦夷及陈。",
         "quote": "（传）于是东诸侯之师次于鄫，以待晋师。晋师自郑以鄫之师侵楚焦、夷及陈。",
         "note": "连。", "hi": True},
        {"t": "夏", "head": "次于戚，以为之援",
         "line": "晋侯、卫侯驻戚，作后援。",
         "quote": "（传）晋侯、卫侯次于戚，以为之援。",
         "note": "后手。", "hi": True},
        {"t": "秋", "head": "楚子辛救郑，侵宋吕、留",
         "line": "楚救郑而侵宋二地；郑子然亦侵宋，取犬丘。",
         "quote": "（传）秋，楚子辛救郑，侵宋吕、留。郑子然侵宋，取犬丘。",
         "note": "报复。", "hi": False},
        {"t": "秋", "head": "九月辛酉，天王崩",
         "line": "周简王崩。",
         "quote": "（经）九月辛酉，天王崩。",
         "note": "丧。", "hi": False},
        {"t": "秋", "head": "邾子来朝，礼也",
         "line": "小国朝新君。",
         "quote": "（传）九月，邾子来朝，礼也。",
         "note": "礼一。", "hi": True},
        {"t": "冬", "head": "卫子叔、晋知武子来聘",
         "line": "大国遣使聘问新君。",
         "quote": "（传）冬，卫子叔、晋知武子来聘，礼也。",
         "note": "礼二。", "hi": True},
        {"t": "冬", "head": "继好结信，谋事补阙",
         "line": "诸侯即位之礼：小国朝、大国聘，为续好、结信、谋事、补阙。",
         "quote": "（传）凡诸侯即位，小国朝之，大国聘焉，以继好结信，谋事补阙，礼之大者也。",
         "note": "总纲。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一个地名，一个立场，一套常礼", "cj151b-fei-song-di")

    f.t(60, 86, "一　书：一地的名字", 10.5, LG, "start")
    a = [("非宋地", "实"), ("追书也", "笔"),
         ("不登叛人", "贬"), ("谓之宋志", "纲")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　兵：一步一后手", 10.5, LG, "start")
    b = [("九国围彭城", "合"), ("入郛败徒兵", "深"),
         ("侵焦夷及陈", "连"), ("次于戚为援", "援")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　礼：新君之常", 10.5, LG, "start")
    c = [("小国朝之", "朝"), ("大国聘焉", "聘"),
         ("继好结信", "好"), ("谋事补阙", "阙")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：彭城降晋，五大夫置诸瓠丘；齐不会彭城而以太子光为质；楚子辛救郑侵宋吕留，郑子然取犬丘；九月辛酉天王崩", 5.6, BR, "start")

    f.concl("非宋地，追书也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj151a",
                     kicker="CJ151　图一 · 故事图",
                     nav='<a href="../ch/cj150.html">← 上一篇</a>｜<a href="../ch/cj151.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
