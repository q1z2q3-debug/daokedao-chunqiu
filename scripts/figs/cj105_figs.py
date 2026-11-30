#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ105 双图：故事图（HTML·一句看透晋国的话）、义理图（SVG·慢与傲：礼的三种考法）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公九年：一句看透晋国的话",
    "sub": "慢、傲、迟——三种姿态，三种结局",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "使贼杀先克",
         "line": "去年的乱，先派刺客收一笔。",
         "quote": "（传）九年春，王正月己酉，使贼杀先克。",
         "note": "私怨出刀。", "hi": True},
        {"t": "春", "head": "五大夫先后伏法",
         "line": "先都、梁益耳、箕郑父、士縠、蒯得。",
         "quote": "（传）乙丑，晋人杀先都、梁益耳。三月甲戌，晋人杀箕郑父、士縠、蒯得。",
         "note": "一块田，五颗头。", "hi": True},
        {"t": "春", "head": "毛伯来求金",
         "line": "天子还没下葬，就来要钱。",
         "quote": "（传）毛伯卫来求金，非礼也。不书王命，未葬也。",
         "note": "连「王命」二字都不给。", "hi": True},
        {"t": "春", "head": "晋君少，不在诸侯",
         "line": "八个字，抵十万兵。",
         "quote": "（传）范山言于楚子曰：「晋君少，不在诸侯，北方可图也。」",
         "note": "断语。", "hi": True},
        {"t": "春", "head": "楚子师于狼渊以伐郑",
         "line": "话一落，兵就动了。",
         "quote": "（传）楚子师于狼渊以伐郑，囚公子坚、公子尨及乐耳。郑及楚平。",
         "note": "郑先服软。", "hi": True},
        {"t": "春", "head": "四国救郑，不及楚师",
         "line": "赶到时，人已经走了。",
         "quote": "（传）公子遂会晋赵盾、宋华耦、卫孔达、许大夫救郑，不及楚师。",
         "note": "救而迟，等于没救。", "hi": True},
        {"t": "春", "head": "卿不书，缓也",
         "line": "史官削了他们的名字。",
         "quote": "（传）卿不书，缓也，以惩不恪。",
         "note": "不写名字，就是罚。", "hi": True},
        {"t": "夏", "head": "楚侵陈，克壶丘",
         "line": "因为陈亲晋。",
         "quote": "（传）夏，楚侵陈，克壶丘，以其服于晋也。",
         "note": "小国的两难。", "hi": True},
        {"t": "秋", "head": "陈人败楚师，获公子茷",
         "line": "赢了一场，更怕了。",
         "quote": "（传）秋，楚公子朱自东夷伐陈，陈人败之，获公子茷。陈惧，乃及楚平。",
         "note": "以小胜大，故惧。", "hi": True},
        {"t": "冬", "head": "子越椒执币傲",
         "line": "捧着礼物，抬着下巴。",
         "quote": "（传）冬，楚子越椒来聘，执币傲。",
         "note": "一个姿态，露出底细。", "hi": True},
        {"t": "冬", "head": "傲其先君，神弗福也",
         "line": "惠伯断他必灭宗。",
         "quote": "（传）叔仲惠伯曰：「是必灭若敖氏之宗。傲其先君，神弗福也。」",
         "note": "傲于人之庙。", "hi": True},
        {"t": "冬", "head": "虽不当事，苟有礼焉",
         "line": "一份迟到多年的丧礼，还是被记下。",
         "quote": "（传）秦人来归僖公、成风之襚，礼也。虽不当事，苟有礼焉，书也，以无忘旧好。",
         "note": "迟到的礼，仍算礼。", "hi": True},
    ],
}


def build_svg():
    f = Fig("慢、傲、迟：礼的三种考法", "cj105b-bei-fang-ke-tu")

    f.t(60, 86, "一　晋：乱后结账", 10.5, LG, "start")
    a = [("先克被杀", "私怨出刀"), ("五大夫伏法", "一块田五颗头"),
         ("求金非礼", "丧中索利"), ("不书王命", "未葬故也")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.3, BR)

    f.t(60, 178, "二　楚：一句话向北", 10.5, LG, "start")
    b = [("晋君少", "志不在诸侯"), ("北方可图", "断语"),
         ("狼渊伐郑", "郑及楚平"), ("缓而不及", "卿不书")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (1, 3) else BR),
               fill=("#FBF3EC" if i in (1, 3) else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i in (1, 3) else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i in (1, 3) else BR))

    f.t(60, 272, "三　慢与傲：两种失礼", 10.5, LG, "start")
    c = [("缓以惩恪", "慢即是罪"), ("执币而傲", "姿态即预兆"),
         ("若敖之宗", "必灭之征"), ("迟礼犹书", "礼在则不没")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：夫人姜氏如齐、至自齐；狄侵齐；曹伯襄卒而葬；九月癸酉地震", 7.2, BR, "start")

    f.concl("晋君少，不在诸侯，北方可图也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj105a",
                     kicker="CJ105　图一 · 故事图",
                     nav='<a href="../ch/cj104.html">← 上一篇</a>｜<a href="../ch/cj105.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
