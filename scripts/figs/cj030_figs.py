#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ030 双图：故事图（HTML·三不三礼）、义理图（SVG·阙削别）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公元年：三不三礼",
    "sub": "全书最短的一年，笔法最密的一年",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "元年春王正月——不书「公即位」",
         "line": "元年春王正月之下，经不书「公即位」。全书最重要的一处留白。",
         "quote": "（经）元年春王正月。（传）元年春，不称即位，文姜出故也。",
         "note": "缺的不是一个字，是一场礼：母奔于外，则子之即位无从行礼。", "hi": True},
        {"t": "春", "head": "文姜出故也：不是归罪于她，是指出内位有亏",
         "line": "传把这一角归到「文姜出」——内位不备，则即位之礼不成。",
         "quote": "不称即位，文姜出故也。",
         "note": "书法之阙，是礼之阙，不是位之阙。"},
        {"t": "春", "head": "三月，夫人孙于齐——讳奔曰孙",
         "line": "三月，夫人出奔齐国。不书「奔」而书「孙」（逊），为尊者讳。",
         "quote": "三月，夫人孙于齐。",
         "note": "「孙」是讳辞：实在出奔，写作逊让。", "hi": True},
        {"t": "春", "head": "不称姜氏：存其位而去其姓",
         "line": "经只书「夫人」，削去「姜氏」之姓——与母断绝，不以为亲，这是合礼的。",
         "quote": "不称姜氏，绝不为亲，礼也。",
         "note": "去姓者，绝之为亲；书夫人者，存其位也。一笔两用。", "hi": True},
        {"t": "春", "head": "绝的对象是关系，不是人",
         "line": "礼许庄公与母绝，是因为母之行为使「亲」无法维持。但这不是给文姜定的罪。",
         "quote": "（分寸）绝不为亲——是庄公的自处之道，不是对文姜的判决。",
         "note": "存其位而去其姓，正是「绝而不断」的分寸。"},
        {"t": "夏", "head": "单伯送王姬：天子嫁女，鲁为主婚",
         "line": "夏，单伯送王姬至鲁。周王之女将嫁于齐，鲁为婚姻之主。",
         "quote": "夏，单伯送王姬。",
         "note": "齐，是杀庄公之父的国家。主婚之事，自此而入本年。"},
        {"t": "秋", "head": "筑王姬之馆于外：为外，礼也",
         "line": "秋，在城外为王姬筑行馆，不使入公宫，以外国之礼待之——这是合礼的。",
         "quote": "秋，筑王姬之馆于外。为外，礼也。",
         "note": "所许者，是「别内外」这一节的仪，不是「为齐主婚」这一件事的义。", "hi": True},
        {"t": "秋", "head": "仪合礼，不等于义合礼",
         "line": "高士奇斥之：「忘父仇而为之主婚，丧心甚矣，何以为礼」。",
         "quote": "（后儒）忘父仇而为之主婚，丧心甚矣。",
         "note": "传只说前一句。读《左传》的难处，正在于它常常只说一句。"},
        {"t": "冬", "head": "王姬归于齐；齐师迁纪、郱、鄑、郚",
         "line": "王姬嫁于齐。齐师迁纪国郱、鄑、郚三邑之民。传于此年一字不释。",
         "quote": "王姬归于齐。齐师迁纪、郱、鄑、郚。",
         "note": "礼在堂上，兵在邻国——两件事并置，是本年最深的一层。", "hi": True},
        {"t": "冬", "head": "王使荣叔来锡桓公命",
         "line": "冬十月乙亥，陈侯林卒；王使荣叔来追赐桓公策命。",
         "quote": "冬十月乙亥，陈侯林卒。王使荣叔来锡桓公命。",
         "note": "桓公已死，而王赐其命——追锡。死者的名，还在被使用。"},
    ],
}


def build_svg():
    f = Fig("三不三礼：阙·削·别", "cj030b-bi-zhi-suo-que")

    f.t(60, 96, "一　三处笔法，三种形式", 10.5, LG, "start")
    cells = [("不称即位", "阙：君位之礼缺一角"), ("不称姜氏", "削：存位而去其姓"), ("馆于外", "别：以外国之礼处之")]
    for i, (h, n) in enumerate(cells):
        x = 60 + i * 212
        f.rect(x, 108, 196, 88, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 136, h, 10, INK)
        f.t(x + 98, 164, n, 8, BR)
        f.t(x + 98, 184, ["阙（不书）", "削 · 绝", "别 · 礼也"][i], 8.5, OCH)

    f.t(60, 224, "二　一笔两用：存其位，去其姓", 10.5, LG, "start")
    f.rect(60, 236, 640, 40, stroke=BR, fill="#FCFAF6")
    f.t(76, 261, "夫人（存位）　＋　无姜氏（去姓）　＝　绝而不断：绝的是关系，不是人", 9.5, INK, "start")

    f.t(60, 308, "三　同一年里并置的两件事", 10.5, LG, "start")
    two = [("王姬归于齐", "礼在堂上：主婚于杀父之国"),
           ("齐师迁纪三邑", "兵在邻国：灭纪之始，传不著一字")]
    for i, (a, b) in enumerate(two):
        y = 320 + i * 44
        f.rect(60, y, 640, 38, stroke=BR, fill="#FCFAF6")
        f.t(84, y + 24, a, 9.5, INK, "start")
        f.t(300, y + 24, b, 9, BR, "start")

    f.concl("笔之所阙，即礼之所在")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj030a",
                     kicker="CJ030　图一 · 故事图",
                     nav='<a href="../ch/cj029.html">← 上一篇</a>｜<a href="../ch/cj030.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
