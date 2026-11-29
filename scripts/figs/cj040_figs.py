#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ040 双图：故事图（HTML·鄑与原辞）、义理图（SVG·六名与三辞）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十一年：鄑与原辞",
    "sub": "一场战怎么命名，一场灾怎么说",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "夏", "head": "宋为乘丘之役故，侵我",
         "line": "上年公败宋师于乘丘；隔一年，宋来报。",
         "quote": "（传）十一年夏，宋为乘丘之役故，侵我。",
         "note": "一胜之报，隔年而至——胜亦有账。", "hi": True},
        {"t": "夏", "head": "宋师未陈而薄之，败诸鄑",
         "line": "趁敌尚未列阵，就压上去。",
         "quote": "（传）公御之。宋师未陈而薄之，败诸鄑。",
         "note": "七字是本战之实：不是堂堂之阵。", "hi": True},
        {"t": "夏", "head": "凡师：敌未陈曰败某师",
         "line": "敌未列阵而我败之，只书「败某师」，不书「战」。",
         "quote": "（传）凡师，敌未陈曰败某师。",
         "note": "名由实生：彼未成阵，不得称战。", "hi": True},
        {"t": "夏", "head": "皆陈曰战，大崩曰败绩",
         "line": "两阵既列而后交，乃书「战」；溃不可止，乃书「败绩」。",
         "quote": "（传）皆陈曰战，大崩曰败绩。",
         "note": "六个字，对应六种不同的实况。"},
        {"t": "夏", "head": "得俊曰克，覆而败之曰取某师",
         "line": "得其人要，书「克」；掩而全取，书「取某师」。",
         "quote": "（传）得俊曰克，覆而败之曰取某师。",
         "note": "隐元年「郑伯克段于鄢」，即用「克」例。"},
        {"t": "夏", "head": "京师败曰王师败绩于某",
         "line": "天子之师溃，不书「某败王师」，而书「王师败绩于某」。",
         "quote": "（传）京师败曰王师败绩于某。",
         "note": "讳不是改事实，是改归属。", "hi": True},
        {"t": "秋", "head": "宋大水，公使吊焉",
         "line": "吊辞一句：「天作淫雨，害于粢盛，若之何不吊？」",
         "quote": "（传）秋，宋大水。公使吊焉，曰：「天作淫雨，害于粢盛，若之何不吊？」",
         "note": "恤邻做成礼，不做成人情。", "hi": True},
        {"t": "秋", "head": "对曰：孤实不敬，天降之灾",
         "line": "第一句是自己的错，不是天的不仁。",
         "quote": "（传）对曰：「孤实不敬，天降之灾，又以为君忧，拜命之辱。」",
         "note": "罪己是承担，不是示弱。", "hi": True},
        {"t": "秋", "head": "臧文仲曰：宋其兴乎",
         "line": "禹、汤罪己，其兴也悖焉；桀、纣罪人，其亡也忽焉。",
         "quote": "（传）臧文仲曰：「宋其兴乎！禹、汤罪己，其兴也悖焉；桀、纣罪人，其亡也忽焉。」",
         "note": "一场水灾，被读成兴亡之机。", "hi": True},
        {"t": "秋", "head": "且列国有凶，称孤，礼也",
         "line": "国有凶则君降辞自称孤——这一「孤」字，就是「名礼」。",
         "quote": "（传）「且列国有凶，称孤，礼也。言惧而名礼，其恒乎。」",
         "note": "从一句话看一国：辞有戒惧，称合于礼。", "hi": True},
        {"t": "秋", "head": "既而闻之：公子御说之辞也",
         "line": "原来这辞是御说教的。",
         "quote": "（传）既而闻之曰：「公子御说之辞也。」",
         "note": "余波，也是定评的入口。", "hi": True},
        {"t": "秋", "head": "臧孙达曰：是宜为君，有恤民之心",
         "line": "由辞观人，由人观国。",
         "quote": "（传）臧孙达曰：「是宜为君，有恤民之心。」",
         "note": "本年真正的论断，落在一个「宜」字上。", "hi": True},
        {"t": "冬", "head": "齐侯来逆共姬",
         "line": "婚礼而书，见齐桓方结周室。",
         "quote": "（传）冬，齐侯来逆共姬。（经）冬，王姬归于齐。",
         "note": "五字记霸业之始，不加一评。"},
    ],
}


def build_svg():
    f = Fig("六个战名，三句灾辞", "cj040b-liu-ming-san-ci")

    f.t(60, 88, "一　凡师六例：名由实生，不许含混", 10.5, LG, "start")
    six = [("败某师", "敌未陈"), ("战", "皆陈"), ("败绩", "大崩"),
           ("克", "得俊"), ("取某师", "覆而败之"), ("王师败绩", "京师败")]
    for i, (h, n) in enumerate(six):
        x = 60 + i * 106
        och = (i == 5)
        f.rect(x, 100, 96, 62, stroke=(OCH if och else BR), fill=("#FBF3EC" if och else "#FCFAF6"))
        f.t(x + 48, 124, h, 8.6, (OCH if och else INK))
        f.t(x + 48, 146, n, 7.4, (OCH if och else BR))

    f.t(60, 186, "二　吊灾三辞：一出一入", 10.5, LG, "start")
    c3 = [("鲁之吊辞", "天作淫雨，害于粢盛", "外归：恤邻以礼"),
          ("宋之对辞", "孤实不敬，拜命之辱", "内归：罪己则可有为"),
          ("臧之评辞", "言惧而名礼", "由一辞观一国")]
    for i, (a, b, c) in enumerate(c3):
        x = 60 + i * 220
        f.rect(x, 194, 200, 92, stroke=BR, fill="#FCFAF6")
        f.t(x + 100, 218, a, 9.2, INK)
        f.t(x + 100, 242, b, 7.6, BR)
        f.line(x + 24, 256, x + 176, 256, dash=True)
        f.t(x + 100, 276, c, 7.6, BR)

    f.rect(60, 306, 640, 32, stroke=OCH, fill="#FBF3EC")
    f.t(76, 327, "禹、汤罪己，其兴也悖焉；桀、纣罪人，其亡也忽焉", 9.4, OCH, "start")
    f.rect(60, 354, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 375, "既而闻之：公子御说之辞也——是宜为君，有恤民之心", 8.6, BR, "start")

    f.concl("罪己者兴，罪人者忽")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj040a",
                     kicker="CJ040　图一 · 故事图",
                     nav='<a href="../ch/cj039.html">← 上一篇</a>｜<a href="../ch/cj040.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
