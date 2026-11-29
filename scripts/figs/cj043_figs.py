#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ043 双图：故事图（HTML·蛇斗之年）、义理图（SVG·妖与贰）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十四年：蛇斗之年",
    "sub": "妖由人兴，贰必有报；一句称誉，三国之祸",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "诸侯伐宋，齐请师于周",
         "line": "伐宋而不自专，先请天子之师。",
         "quote": "（传）十四年春，诸侯伐宋，齐请师于周。",
         "note": "霸之所以为霸：替天子行其事，不夺其名。", "hi": True},
        {"t": "夏", "head": "单伯会之，取成于宋而还",
         "line": "天子之卿来会，兵至而不战，取和而退。",
         "quote": "（传）夏，单伯会之，取成于宋而还。",
         "note": "能以「成」收兵，比能以「战」取胜更高一层。", "hi": True},
        {"t": "夏", "head": "郑厉公自栎侵郑，获傅瑕",
         "line": "至大陵，获郑之守臣傅瑕。",
         "quote": "（传）郑厉公自栎侵郑，及大陵，获傅瑕。",
         "note": "一个俘虏，用一句交易换命。", "hi": True},
        {"t": "夏", "head": "傅瑕曰：苟舍我，吾请纳君",
         "line": "与之盟而赦之。六月甲子，他杀了郑子及其二子。",
         "quote": "（传）傅瑕曰：「苟舍我，吾请纳君。」与之盟而赦之。六月甲子，傅瑕杀郑子及其二子，而纳厉公。",
         "note": "以贰卖君，是他换命的价钱。", "hi": True},
        {"t": "初", "head": "内蛇与外蛇斗，内蛇死；六年而厉公入",
         "line": "郑南门之中，二蛇相斗，内蛇死。",
         "quote": "（传）初，内蛇与外蛇斗于郑南门中，内蛇死。六年而厉公入。",
         "note": "内者子仪，外者厉公——内外相争之象。", "hi": True},
        {"t": "初", "head": "公问：犹有妖乎",
         "line": "庄公问申繻：「还有妖吗？」",
         "quote": "（传）公闻之，问于申繻曰：「犹有妖乎？」",
         "note": "公所见是妖，申繻所见是人。", "hi": True},
        {"t": "初", "head": "对曰：妖由人兴也",
         "line": "「人无衅焉，妖不自作。人弃常则妖兴，故有妖。」",
         "quote": "（传）对曰：「人之所忌，其气焰以取之，妖由人兴也。人无衅焉，妖不自作。人弃常则妖兴，故有妖。」",
         "note": "先有缝，才有妖。这是《左传》的纲。", "hi": True},
        {"t": "秋", "head": "厉公入，遂杀傅瑕",
         "line": "入国第一件事，是杀那个送他入国的人。",
         "quote": "（传）厉公入，遂杀傅瑕。",
         "note": "「周有常刑」——杀之有名，亦灭其口。", "hi": True},
        {"t": "秋", "head": "使谓原繁：伯父无里言，又不念寡人",
         "line": "厉公责原繁不通风声、不念旧君。",
         "quote": "（传）使谓原繁曰：「且寡人出，伯父无里言；入，又不念寡人，寡人憾焉。」",
         "note": "责人「贰」，而己以贰得国。", "hi": True},
        {"t": "秋", "head": "原繁对：臣无二心，天之制也",
         "line": "「子仪在位十四年矣，而谋召君者，庸非贰乎？」",
         "quote": "（传）对曰：「臣无二心，天之制也。子仪在位十四年矣，而谋召君者，庸非贰乎？」",
         "note": "一句反问，击中君之得国方式。", "hi": True},
        {"t": "秋", "head": "臣闻命矣——乃缢而死",
         "line": "受命而非伏罪；以死绝其君臣之义。",
         "quote": "（传）「臣闻命矣。」乃缢而死。",
         "note": "不辩，是因为已无话可说。", "hi": True},
        {"t": "秋", "head": "蔡侯绳息妫以语楚子；楚遂灭息",
         "line": "一句称誉，成了攻息的引信。",
         "quote": "（传）蔡哀侯为莘故，绳息妫以语楚子。楚子如息，以食入享，遂灭息。",
         "note": "以美为兵：蔡侯之罪，不在称美，在用它。", "hi": True},
        {"t": "秋", "head": "息妫未言：吾一妇人而事二夫，其又奚言",
         "line": "入楚而生二子，终不与之言。",
         "quote": "（传）以息妫归，生堵敖及成王焉。未言。对曰：「吾一妇人而事二夫，纵弗能死，其又奚言？」",
         "note": "「未言」二字，胜过一篇哀辞。", "hi": True},
        {"t": "秋", "head": "楚入蔡；君子引《商书》",
         "line": "「恶之易也，如火之燎于原，不可乡迩，其犹可扑灭。」",
         "quote": "（传）秋七月，楚入蔡。君子曰：「……其如蔡哀侯乎！」",
         "note": "一句称誉，灭息、入蔡——三事一因，一年而成。", "hi": True},
    ],
}


def build_svg():
    f = Fig("妖由人兴，贰成刑及", "cj043b-yao-yu-er")

    f.t(60, 86, "一　王命与成：霸业的正法", 10.5, LG, "start")
    a = [("齐请师于周", "不自专"), ("单伯会之", "天子之卿"), ("取成而还", "兵至不战")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 124, h, 9.2, INK)
        f.t(x + 98, 146, n, 7.6, BR)

    f.t(60, 178, "二　妖由人兴：先有衅，后有妖", 10.5, LG, "start")
    b = [("蛇斗于南门，内蛇死", "六年而厉公入——象在其先"),
         ("人无衅焉，妖不自作", "人弃常则妖兴，故有妖")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 320
        f.rect(x, 190, 300, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 216, h, 8.8, INK)
        f.t(x + 150, 238, n, 7.4, BR)

    f.t(60, 272, "三　贰之链：卖、入、杀、讥", 10.5, LG, "start")
    c = [("傅瑕贰", "杀郑子及二子"), ("纳厉公", "六月甲子"),
         ("厉公杀瑕", "贰有常刑"), ("原繁自缢", "「谋召君者，庸非贰乎」")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 164
        hi = (i == 3)
        f.rect(x, 284, 148, 62, stroke=(OCH if hi else BR), fill=("#FBF3EC" if hi else "#FCFAF6"))
        f.t(x + 74, 308, h, 8.6, (OCH if hi else INK))
        f.t(x + 74, 330, n, 6.9, (OCH if hi else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "恶之易也，如火之燎于原——绳息妫一语，灭息、入蔡，三事一因", 8.4, BR, "start")

    f.concl("常弃则妖兴，贰成则刑及")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj043a",
                     kicker="CJ043　图一 · 故事图",
                     nav='<a href="../ch/cj042.html">← 上一篇</a>｜<a href="../ch/cj043.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
