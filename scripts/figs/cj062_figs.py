#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ062 双图：故事图（HTML·不走的那个叔叔）、义理图（SVG·灭病根与守国本）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "闵公元年：不走的那个叔叔",
    "sub": "鲁有难，齐救邢，晋分土",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "不书即位，乱故也",
         "line": "该有的典礼，办不成。",
         "quote": "（传）元年，春，不书即位，乱故也。",
         "note": "乱夺的不是权，是礼。", "hi": True},
        {"t": "春", "head": "狄人伐邢",
         "line": "狄已深入中原。",
         "quote": "（传）狄人伐邢。",
         "note": "邢，姬姓之国。", "hi": True},
        {"t": "春", "head": "戎狄豺狼，不可厌；诸夏亲昵，不可弃",
         "line": "管仲之三句，头两句。",
         "quote": "（传）戎狄豺狼，不可厌也；诸夏亲昵，不可弃也。",
         "note": "一手硬，一手暖。", "hi": True},
        {"t": "春", "head": "宴安鸩毒，不可怀也",
         "line": "安逸是最像幸福的毒。",
         "quote": "（传）宴安鸩毒，不可怀也。",
         "note": "毒在判断失灵。", "hi": True},
        {"t": "春", "head": "畏此简书：同恶相恤",
         "line": "盟约是互助条款，不是礼数。",
         "quote": "（传）《诗》云：岂不怀归，畏此简书。简书，同恶相恤之谓也。",
         "note": "履约，不是施恩。", "hi": True},
        {"t": "春", "head": "齐人救邢",
         "line": "「救」字最正。",
         "quote": "（经）齐人救邢。",
         "note": "霸业成名于救。", "hi": True},
        {"t": "夏六月", "head": "葬庄公，乱故缓",
         "line": "十个月才葬。",
         "quote": "（传）夏六月，葬庄公。乱故，是以缓。",
         "note": "乱痕在「该有的既迟」。", "hi": True},
        {"t": "秋八月", "head": "盟于落姑，请复季友",
         "line": "以盟换一个贤臣。",
         "quote": "（传）公及齐侯盟于落姑，请复季友也。",
         "note": "此时人比地值钱。", "hi": True},
        {"t": "秋八月", "head": "季子来归，嘉之也",
         "line": "多一个「子」字，就是夸他。",
         "quote": "（传）季子来归，嘉之也。",
         "note": "褒贬在称谓。", "hi": True},
        {"t": "冬", "head": "仲孙湫来省难",
         "line": "「不去庆父，鲁难未已」。",
         "quote": "（传）仲孙归曰：不去庆父，鲁难未已。",
         "note": "病根不除，止痛皆暂。", "hi": True},
        {"t": "冬", "head": "鲁可取乎？不可，犹秉周礼",
         "line": "国将亡，本必先颠。",
         "quote": "（传）不可，犹秉周礼……国将亡，本必先颠，而后枝叶从之。",
         "note": "根在，则不可动。", "hi": True},
        {"t": "冬", "head": "晋作二军，灭耿霍魏",
         "line": "城曲沃、位以卿——先为之极。",
         "quote": "（传）晋侯作二军……以灭耿、灭霍、灭魏……士蒍曰：大子不得立矣。",
         "note": "厚待即是不再给。", "hi": True},
    ],
}


def build_svg():
    f = Fig("本必先颠", "cj062b-ben-bi-xian-dian")

    f.t(60, 86, "一　外：齐救邢，三句为纲", 10.5, LG, "start")
    a = [("豺狼不可厌", "硬：不能喂饱"), ("诸夏不可弃", "暖：不能丢下"),
         ("宴安鸩毒不可怀", "戒：不能贪安")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 7.4, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　内：鲁之乱，名与礼俱缺", 10.5, LG, "start")
    b = [("不书即位", "名无从安"), ("缓葬十月", "礼不能行"),
         ("不去庆父", "病根未除"), ("犹秉周礼", "本在则不可动")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 7.0, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 6.6, (OCH if i == 2 else BR))

    f.t(60, 272, "三　晋：以「分」代「废」", 10.5, LG, "start")
    c = [("作二军，灭耿霍魏", "国力倍之"), ("城曲沃，位以卿", "先为之极"),
         ("毕万之后必大", "名数启之")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.2, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 7.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "霸者之器：亲有礼、因重固、间携贰、覆昏乱——先分类，再动手；根未倒者，动不得", 7.8, BR, "start")

    f.concl("不去庆父，鲁难未已")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj062a",
                     kicker="CJ062　图一 · 故事图",
                     nav='<a href="../ch/cj061.html">← 上一篇</a>｜<a href="../ch/cj062.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
