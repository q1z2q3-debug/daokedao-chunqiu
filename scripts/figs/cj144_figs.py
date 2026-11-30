#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ144 双图：故事图（HTML·地下室里的钟声）、义理图（SVG·政以礼成）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公十二年：地下室里的钟声",
    "sub": "宋西门之盟 · 郤至论礼 · 一矢之问",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "周公出奔晋",
         "line": "周公楚出奔晋；《春秋》书「出」，因自周无出之例，此其自出。",
         "quote": "（传）凡自周无出，周公自出故也。",
         "note": "书法。", "hi": False},
        {"t": "夏", "head": "宋华元克合晋楚之成",
         "line": "宋华元促成晋楚和好，两国使者相会。",
         "quote": "（传）宋华元克合晋、楚之成。夏五月，晋士燮会楚公子罢、许偃。",
         "note": "人。", "hi": False},
        {"t": "夏", "head": "盟于宋西门之外",
         "line": "癸亥立盟，晋楚不以兵相加，好恶相同。",
         "quote": "（传）癸亥，盟于宋西门之外，曰：「凡晋、楚无相加戎，好恶同之，同恤菑危，备救凶患。」",
         "note": "约。", "hi": True},
        {"t": "夏", "head": "若有害楚，则晋伐之",
         "line": "互保条款：害楚则晋伐，在晋则楚亦如之；使者往来道路无壅。",
         "quote": "（传）「若有害楚，则晋伐之。在晋，楚亦如之。交贽往来，道路无壅，谋其不协，而讨不庭。」",
         "note": "互保。", "hi": True},
        {"t": "夏", "head": "明神殛之，无克胙国",
         "line": "背盟之罚：神明诛之，使其师败，不能保国。",
         "quote": "（传）「有渝此盟，明神殛之，俾队其师，无克胙国。」",
         "note": "罚。", "hi": True},
        {"t": "夏", "head": "会于琐泽",
         "line": "郑伯如晋听成，诸侯会于琐泽，因和好之故。",
         "quote": "（传）郑伯如晋听成。会于琐泽，成故也。",
         "note": "服。", "hi": False},
        {"t": "秋", "head": "狄间宋盟以侵晋",
         "line": "狄人趁宋盟之隙侵晋，却不设防；晋败狄于交刚。",
         "quote": "（传）狄人间宋之盟以侵晋，而不设备。秋，晋人败狄于交刚。",
         "note": "隙。", "hi": False},
        {"t": "冬", "head": "为地室而县焉",
         "line": "郤至如楚聘且莅盟；楚子享之，子反为相，掘地下室悬钟磬。",
         "quote": "（传）晋郤至如楚聘，且莅盟。楚子享之，子反相，为地室而县焉。",
         "note": "逾礼。", "hi": True},
        {"t": "冬", "head": "金奏作于下，惊而走出",
         "line": "郤至将登堂，钟声自下而起，惊而退出。",
         "quote": "（传）郤至将登，金奏作于下，惊而走出。",
         "note": "失序。", "hi": True},
        {"t": "冬", "head": "寡君须矣，吾子其入也",
         "line": "子反两次催请，说天色已晚、国君在等。",
         "quote": "（传）子反曰：「日云莫矣，寡君须矣，吾子其入也！」",
         "note": "催。", "hi": False},
        {"t": "冬", "head": "何以代此，下臣不敢",
         "line": "郤至辞：两君相见还能加什么礼？下臣不敢当。",
         "quote": "（传）宾曰：「……如天之福，两君相见，何以代此。下臣不敢。」",
         "note": "辞。", "hi": True},
        {"t": "冬", "head": "唯是一矢以相加遗",
         "line": "子反说：两君相见也不过一支箭相赠，何用乐？",
         "quote": "（传）子反曰：「如天之福，两君相见，无亦唯是一矢以相加遗，焉用乐？」",
         "note": "战之念。", "hi": True},
        {"t": "冬", "head": "享以训共俭，宴以示慈惠",
         "line": "郤至陈礼：享教恭俭，宴示慈惠；行礼布政，政以礼成而民息。",
         "quote": "（传）宾曰：「……享以训共俭，宴以示慈惠。共俭以行礼，而慈惠以布政。政以礼成，民是以息。」",
         "note": "礼论。", "hi": True},
        {"t": "冬", "head": "公侯干城，公侯腹心",
         "line": "两引《兔罝》：治世武夫为干城，乱世武夫为腹心爪牙。",
         "quote": "（传）「故《诗》曰：『赳赳武夫，公侯干城。』……故《诗》曰：『赳赳武夫，公侯腹心。』」",
         "note": "两诗。", "hi": True},
        {"t": "冬", "head": "乱则反之，不可以为法",
         "line": "郤至断：天下有道则公侯为民干城而制其腹心，乱则反之；今子之言，乱之道也。",
         "quote": "（传）「天下有道，则公侯能为民干城，而制其腹心。乱则反之。今吾子之言，乱之道也，不可以为法。」",
         "note": "断。", "hi": True},
        {"t": "冬", "head": "遂入，卒事",
         "line": "虽不以其言为法，仍以主人之故入席成礼。",
         "quote": "（传）「然吾子，主也，至敢不从？」遂入，卒事。",
         "note": "分寸。", "hi": False},
        {"t": "冬", "head": "无礼必食言",
         "line": "归告范文子，文子曰：无礼者必食言，吾死无日矣。",
         "quote": "（传）文子曰：「无礼必食言，吾死无日矣夫！」",
         "note": "预。", "hi": True},
        {"t": "冬", "head": "盟于赤棘",
         "line": "楚公子罢如晋聘且莅盟，十二月与晋侯盟于赤棘。",
         "quote": "（传）冬，楚公子罢如晋聘，且莅盟。十二月，晋侯及楚公子罢盟于赤棘。",
         "note": "成。", "hi": False},
    ],
}


def build_svg():
    f = Fig("政以礼成：一盟、一钟、一矢", "cj144b-zheng-yi-li-cheng")

    f.t(60, 86, "一　盟：宋西门之外", 10.5, LG, "start")
    a = [("无相加戎", "约"), ("同恤菑危", "互保"),
         ("道路无壅", "通"), ("明神殛之", "罚")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　钟与矢：礼之失序", 10.5, LG, "start")
    b = [("为地室而县", "逾"), ("金奏作于下", "惊"),
         ("一矢相加遗", "战念"), ("无礼必食言", "预")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 272, "三　礼论：从享宴到干城", 10.5, LG, "start")
    c = [("享训共俭", "礼一"), ("宴示慈惠", "礼二"),
         ("政以礼成", "断"), ("公侯干城", "诗")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：周公自出而书「出」；郑伯如晋听成、会于琐泽；狄间宋盟侵晋而不设备、败于交刚；楚公子罢如晋莅盟、盟于赤棘", 5.6, BR, "start")

    f.concl("政以礼成")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj144a",
                     kicker="CJ144　图一 · 故事图",
                     nav='<a href="../ch/cj143.html">← 上一篇</a>｜<a href="../ch/cj144.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
