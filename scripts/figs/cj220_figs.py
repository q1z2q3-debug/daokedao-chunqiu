#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ220 双图：故事图（HTML·一句「不算祸」）、义理图（SVG·虎不图祸）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "定公七年：一句「不算祸」",
    "sub": "儋翩入于仪栗以叛 · 齐人归郓阳关 · 阳虎居之以为政 · 单武公刘桓公败尹氏于穷谷 · 齐侯郑伯盟于鹹 · 征会于卫 · 卫侯欲叛晋 · 诸大夫不可 · 使北宫结如齐 · 执结以侵我 · 乃盟于琐 · 大雩 · 齐国夏帅师伐我西鄙 · 阳虎御季桓子 · 公敛处父御孟懿子 · 将宵军齐师 · 齐师闻之堕伏而待之 · 虎不图祸而必死 · 虎陷二子于难 · 不待有司余必杀女 · 虎惧乃还不败 · 单子刘子逆王于庆氏 · 晋籍秦送王 · 王入于王城 · 馆于公族党氏 · 而后朝于庄宫",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "儋翩入于仪栗以叛",
         "line": "周室旧党，尚未尽。",
         "quote": "（传）七年春二月，周儋翩入于仪栗以叛。",
         "note": "乱。", "hi": True},
        {"t": "春", "head": "齐人归郓、阳关",
         "line": "齐国忽然还了两座城。",
         "quote": "（传）齐人归郓、阳关，",
         "note": "饵。", "hi": True},
        {"t": "春", "head": "阳虎居之以为政",
         "line": "五个字，一个家臣据邑行政。",
         "quote": "（传）「阳虎居之以为政。」",
         "note": "专。", "hi": True},
        {"t": "夏", "head": "单、刘败尹氏于穷谷",
         "line": "周乱始收。",
         "quote": "（传）夏四月，单武公、刘桓公败尹氏于穷谷。",
         "note": "收。", "hi": True},
        {"t": "秋", "head": "齐侯、郑伯盟于鹹，征会于卫",
         "line": "齐郑结盟，召卫来会。",
         "quote": "（传）秋，齐侯、郑伯盟于鹹，征会于卫。",
         "note": "召。", "hi": True},
        {"t": "秋", "head": "卫侯欲叛晋，诸大夫不可",
         "line": "想叛，不敢明叛。",
         "quote": "（传）卫侯欲叛晋，诸大夫不可。",
         "note": "难。", "hi": True},
        {"t": "秋", "head": "使北宫结如齐",
         "line": "派使者去齐国。",
         "quote": "（传）使北宫结如齐，",
         "note": "使。", "hi": True},
        {"t": "秋", "head": "私于齐侯：执结以侵我",
         "line": "八个字，把「我要叛」做成「他逼我」。",
         "quote": "（传）「而私于齐侯曰：『执结以侵我。』」",
         "note": "计。", "hi": True},
        {"t": "秋", "head": "齐侯从之，乃盟于琐",
         "line": "齐人抓了使者，也来打了，卫人便无话可说。",
         "quote": "（传）齐侯从之，乃盟于琐。（经）齐人执卫行人北宫结以侵卫。齐侯、卫侯盟于沙。",
         "note": "成。", "hi": True},
        {"t": "秋", "head": "大雩",
         "line": "秋旱，举大雩。九月又大雩。",
         "quote": "（经）大雩。……九月，大雩。",
         "note": "旱。", "hi": True},
        {"t": "秋", "head": "国夏帅师伐我西鄙",
         "line": "齐国夏来打鲁国西边。",
         "quote": "（经）齐国夏帅师伐我西鄙。（传）齐国夏伐我。",
         "note": "兵。", "hi": True},
        {"t": "秋", "head": "阳虎御季桓子",
         "line": "阳虎亲自为季桓子驾车。",
         "quote": "（传）阳虎御季桓子，",
         "note": "近。", "hi": True},
        {"t": "秋", "head": "公敛处父御孟懿子",
         "line": "孟氏家臣为孟懿子驾车。",
         "quote": "（传）「公敛处父御孟懿子，",
         "note": "并。", "hi": True},
        {"t": "秋", "head": "将宵军齐师",
         "line": "两位主君亲在，要去夜袭。",
         "quote": "（传）「将宵军齐师。」",
         "note": "险。", "hi": True},
        {"t": "秋", "head": "齐师闻之，堕，伏而待之",
         "line": "密谋已泄：齐人拆营、设伏，等他们来。",
         "quote": "（传）齐师闻之，堕，伏而待之。",
         "note": "备。", "hi": True},
        {"t": "秋", "head": "虎不图祸，而必死",
         "line": "处父不算胜负，只算祸。",
         "quote": "（传）处父曰：「虎不图祸，而必死。」",
         "note": "算。", "hi": True},
        {"t": "秋", "head": "不待有司，余必杀女",
         "line": "苫夷一句，把话说到家法上。",
         "quote": "（传）苫夷曰：「虎陷二子于难，不待有司，余必杀女。」",
         "note": "愤。", "hi": True},
        {"t": "秋", "head": "虎惧，乃还，不败",
         "line": "一场兵，收在一个「惧」字上。",
         "quote": "（传）虎惧，乃还，不败。",
         "note": "止。", "hi": True},
        {"t": "冬", "head": "单子、刘子逆王于庆氏",
         "line": "两公去姑莸迎天子。",
         "quote": "（传）冬十一月戊午，单子、刘子逆王于庆氏。",
         "note": "迎。", "hi": True},
        {"t": "冬", "head": "晋籍秦送王",
         "line": "晋人一路护送。",
         "quote": "（传）晋籍秦送王。",
         "note": "送。", "hi": True},
        {"t": "冬", "head": "王入于王城",
         "line": "上年居姑莸，此年归都。",
         "quote": "（传）己巳，王入于王城，",
         "note": "归。", "hi": True},
        {"t": "冬", "head": "馆于公族党氏",
         "line": "先有居。",
         "quote": "（传）「馆于公族党氏，",
         "note": "居。", "hi": True},
        {"t": "冬", "head": "而后朝于庄宫",
         "line": "后有朝：先后之序，即是礼。",
         "quote": "（传）「而后朝于庄宫。」",
         "note": "礼。", "hi": True},
    ],
}


def build_svg():
    f = Fig("饵、计、惧", "cj220b-hu-bu-tu-huo")

    f.t(60, 86, "一 阳虎得邑", 10.5, LG, "start")
    a = [("儋翩入仪栗以叛", "乱"), ("齐人归郓、阳关", "饵"),
         ("阳虎居之以为政", "专"), ("单刘败尹氏于穷谷", "收")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        och = (i == 2)
        f.rect(x, 98, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if och else BR))

    f.t(60, 178, "二 齐卫之盟", 10.5, LG, "start")
    b = [("盟于鹹而征会于卫", "召"), ("卫侯欲叛晋，大夫不可", "难"),
         ("执结以侵我", "计"), ("乃盟于琐", "成")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        och = (i == 2)
        f.rect(x, 190, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if och else BR))

    f.t(60, 272, "三 宵军之罢", 10.5, LG, "start")
    c = [("将宵军齐师", "险"), ("齐师堕，伏而待之", "备"),
         ("虎不图祸，而必死", "算"), ("虎惧，乃还，不败", "止")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.6, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 377, "同年余事：苫夷曰「虎陷二子于难，不待有司，余必杀女」；鲁秋大雩、九月又大雩；单子刘子逆王，晋籍秦送王，", 5.6, BR, "start")
    f.t(76, 389, "己巳王入于王城，馆于公族党氏，而后朝于庄宫。", 5.6, BR, "start")

    f.concl("虎不图祸，而必死")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj220a",
                     kicker="CJ220　图一 · 故事图",
                     nav='<a href="../ch/cj219.html">← 上一篇</a>｜<a href="../ch/cj220.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
