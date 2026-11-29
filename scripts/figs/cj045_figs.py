#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ045 双图：故事图（HTML·两成之年）、义理图（SVG·礼与报）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十六年：两成之年",
    "sub": "郑以盟成，晋以命成；而缓礼者伐，废报者乱",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "夏", "head": "宋、齐、卫伐郑——「宋故也」",
         "line": "去年郑乘隙侵宋，今年三国替宋清账。",
         "quote": "（传）十六年，夏，诸侯伐郑，宋故也。",
         "note": "霸之为霸，在于有账必清；替受屈者讨，则诸侯信之。", "hi": True},
        {"t": "秋", "head": "郑伯自栎入，缓告于楚",
         "line": "入国一年，通报楚国的文书迟了。",
         "quote": "（传）郑伯自栎入，缓告于楚。",
         "note": "一纸文书的迟速，就是一场兵的来由。", "hi": True},
        {"t": "秋", "head": "楚伐郑，及栎——「为不礼故也」",
         "line": "兵至厉公旧居而止。",
         "quote": "（传）秋，楚伐郑，及栎，为不礼故也。",
         "note": "「及」字，是分寸：告知失礼，不取其国。", "hi": True},
        {"t": "九月", "head": "郑伯治雍纠之党：杀公子阏，刖强鉏",
         "line": "旧案清算，一杀一刑。",
         "quote": "（传）郑伯治与于雍纠之乱者。九月，杀公子阏，刖强鉏。",
         "note": "刑及其身——除内患，才有盟外之身。", "hi": True},
        {"t": "九月", "head": "公父定叔出奔卫",
         "line": "共叔段之后，逐出郑国。",
         "quote": "（传）公父定叔出奔卫。",
         "note": "逐之，是刑；复之，是恩。", "hi": True},
        {"t": "其后", "head": "三年而复之：不可使共叔无后于郑",
         "line": "「共叔虽有罪，不当绝其祀。」",
         "quote": "（传）三年而复之，曰：「不可使共叔无后于郑。」",
         "note": "刑不及其祀——一手持刀，一手留线。", "hi": True},
        {"t": "其后", "head": "使以十月入：良月也，就盈数焉",
         "line": "连归期也要合于数。",
         "quote": "（传）使以十月入，曰：「良月也，就盈数焉。」",
         "note": "把「复归」做成「礼」，见古人对时的敬。", "hi": True},
        {"t": "冬", "head": "同盟于幽，郑成也",
         "line": "八国之君同席：齐、宋、陈、卫、郑、许、滑、滕。",
         "quote": "（传）冬，同盟于幽，郑成也。",
         "note": "打之而后盟之——服人以盟，不以兵。", "hi": True},
        {"t": "冬", "head": "王使虢公命曲沃伯以一军为晋侯",
         "line": "曲沃三世篡晋，至本年得天子之命。",
         "quote": "（传）王使虢公命曲沃伯以一军为晋侯。",
         "note": "名由王出，不由力出；名给了，兵额也限了。", "hi": True},
        {"t": "初", "head": "夷诡诸：蒍国请而免之，既而弗报",
         "line": "救他一命的人，他不报。",
         "quote": "（传）初，晋武公伐夷，执夷诡诸。蒍国请而免之。既而弗报。",
         "note": "恩与仇之间，只隔一次「报」与「不报」。", "hi": True},
        {"t": "初", "head": "子国作乱，以晋师伐夷，杀夷诡诸",
         "line": "周公忌父出奔虢，至惠王乃复。",
         "quote": "（传）遂以晋师伐夷，杀夷诡诸。周公忌父出奔虢。惠王立而复之。",
         "note": "一恩不报，遂成乱阶。", "hi": True},
        {"t": "断", "head": "礼不缓，报不废，名乃成",
         "line": "君子又惜强鉏：「不能卫其足。」",
         "quote": "（传）君子谓：「强鉏不能卫其足。」",
         "note": "刑名之外，另立一义：惜其无智，不责其有罪。", "hi": True},
    ],
}


def build_svg():
    f = Fig("礼不缓，报不废，名乃成", "cj045b-li-yu-bao")

    f.t(60, 86, "一　两成：名之所出", 10.5, LG, "start")
    a = [("郑成于幽", "八国共盟——名由众出"), ("晋命于王", "一军为晋侯——名由上出")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 320
        f.rect(x, 98, 300, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 122, h, 9.2, INK)
        f.t(x + 150, 146, n, 7.4, BR)

    f.t(60, 178, "二　两败：礼与报", 10.5, LG, "start")
    b = [("缓告于楚", "楚伐郑，及栎——不礼故也"), ("请免而弗报", "子国作乱，杀夷诡诸")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 320
        f.rect(x, 190, 300, 62, stroke=OCH, fill="#FCFAF6")
        f.t(x + 150, 214, h, 8.8, OCH)
        f.t(x + 150, 238, n, 7.2, OCH)

    f.t(60, 272, "三　刑与恩：一手持刀，一手留线", 10.5, LG, "start")
    c = [("杀公子阏·刖强鉏·逐定叔", "刑及其身"), ("复公父定叔，「良月就盈」", "刑不及其祀")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 320
        f.rect(x, 284, 300, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 308, h, 8.4, INK)
        f.t(x + 150, 332, n, 7.2, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "君子曰「强鉏不能卫其足」——刑名之外另立一义；又书「王正月」，见霸上有王", 8.2, BR, "start")

    f.concl("礼不缓，报不废，名乃成")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj045a",
                     kicker="CJ045　图一 · 故事图",
                     nav='<a href="../ch/cj044.html">← 上一篇</a>｜<a href="../ch/cj045.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
