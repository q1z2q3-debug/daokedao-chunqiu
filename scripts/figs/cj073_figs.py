#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ073 双图：故事图（HTML·要给你安个罪）、义理图（SVG·欲加之罪）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十年：要给你安个罪",
    "sub": "四次清算，四种名目",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "狄灭温，苏子无信也",
         "line": "叛王即狄，又不能于狄。",
         "quote": "（传）苏子叛王即狄，又不能于狄，狄人伐之，王不救，故灭。",
         "note": "两头投，两头不留。", "hi": True},
        {"t": "春", "head": "温子奔卫，王不救",
         "line": "背叛者失救，是必然。",
         "quote": "（经）狄灭温，温子奔卫。",
         "note": "一句断语，是灭国的立案。", "hi": True},
        {"t": "夏", "head": "周公忌父、王子党会齐隰朋立晋侯",
         "line": "立君要三家人：周、齐、秦。",
         "quote": "（传）周公忌父、王子党会齐隰朋立晋侯。",
         "note": "位，是别人给的。", "hi": True},
        {"t": "夏", "head": "晋侯杀里克以说",
         "line": "人不是因罪被杀，是因「有用」。",
         "quote": "（传）晋侯杀里克以说。",
         "note": "血，是政治的通货。", "hi": True},
        {"t": "夏", "head": "微子则不及此",
         "line": "先承认功劳，再宣判罪。",
         "quote": "（传）微子则不及此。虽然，子弑二君与一大夫，为子君者不亦难乎？",
         "note": "最冷的一句褒奖。", "hi": True},
        {"t": "夏", "head": "欲加之罪，其无辞乎",
         "line": "不辩解，只揭底。",
         "quote": "（传）对曰：不有废也，君何以兴？欲加之罪，其无辞乎？",
         "note": "词是现成的。", "hi": True},
        {"t": "夏", "head": "臣闻命矣，伏剑而死",
         "line": "把最后一件事自己办完。",
         "quote": "（传）臣闻命矣。伏剑而死。",
         "note": "死也要死得体面。", "hi": True},
        {"t": "秋", "head": "改葬共大子；狐突适下国遇大子",
         "line": "去旧都，遇旧鬼。",
         "quote": "（传）晋侯改葬共大子。秋，狐突适下国，遇大子。",
         "note": "补一场礼，招一场怨。", "hi": True},
        {"t": "秋", "head": "夷吾无礼，余得请于帝矣",
         "line": "把「罚」写成天命。",
         "quote": "（传）将以晋畀秦，秦将祀余。",
         "note": "鬼话，是活人的话。", "hi": True},
        {"t": "秋", "head": "神不歆非类，民不祀非族；且民何罪",
         "line": "罚可落君，不可落民。",
         "quote": "（传）君祀无乃殄乎？且民何罪？失刑乏祀，君其图之。",
         "note": "全篇的止步线。", "hi": True},
        {"t": "秋", "head": "及期而往：帝许我罚有罪矣，敝于韩",
         "line": "一句谶语，三年后应验。",
         "quote": "（传）告之曰：帝许我罚有罪矣，敝于韩。",
         "note": "韩原之战的预告。", "hi": True},
        {"t": "冬", "head": "币重而言甘，诱我也",
         "line": "一句识破，救了三人，杀了㔻郑。",
         "quote": "（传）秦伯使泠至报问且召三子。郤芮曰：币重而言甘，诱我也。",
         "note": "七舆大夫一网打尽。", "hi": True},
    ],
}


def build_svg():
    f = Fig("欲加之罪", "cj073b-yu-jia-zhi-zui")

    f.t(60, 86, "一　无信：两头投，两头不留", 10.5, LG, "start")
    a = [("苏子叛王即狄", "投出去"), ("又不能于狄", "又处不好"),
         ("王不救，故灭", "背者无救")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 7.0, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　加罪：先记功，再宣罪", 10.5, LG, "start")
    b = [("微子则不及此", "先承认功劳"), ("弑二君与一大夫", "罪名清单"),
         ("为子君者不亦难乎", "这是问，也是判")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.9, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 272, "三　请帝与反间：一时天命，一时人事", 10.5, LG, "start")
    c = [("将以晋畀秦", "天罚之辞"), ("神不歆非类，且民何罪", "止步线"),
         ("币重而言甘，诱我也", "识破"), ("敝于韩", "三年之谶")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "四次清算，四个名目：无信、弑君、无礼、背主——名一落，人即死；本年最狠的不是刀，是「说」", 7.5, BR, "start")

    f.concl("欲加之罪，其无辞乎")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj073a",
                     kicker="CJ073　图一 · 故事图",
                     nav='<a href="../ch/cj072.html">← 上一篇</a>｜<a href="../ch/cj073.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
