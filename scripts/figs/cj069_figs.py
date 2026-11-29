#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ069 双图：故事图（HTML·抬着棺材去投降）、义理图（SVG·面缚衔璧）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公六年：抬着棺材去投降",
    "sub": "三种退法，四种交出去的东西",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋侯使贾华伐屈",
         "line": "去年士蒍筑的城，今年来用。",
         "quote": "（传）六年春，晋侯使贾华伐屈。",
         "note": "「置薪」之验。", "hi": True},
        {"t": "春", "head": "夷吾不能守，盟而行",
         "line": "打不过，就谈一个走的条件。",
         "quote": "（传）夷吾不能守，盟而行。",
         "note": "退要有退的样子。", "hi": True},
        {"t": "春", "head": "后出同走，罪也；不如之梁",
         "line": "避嫌与择邻，是流亡的第一笔账。",
         "quote": "（传）郤芮曰：后出同走，罪也。不如之梁。梁近秦而幸焉。",
         "note": "十九年后回国的起点。", "hi": True},
        {"t": "夏", "head": "诸侯伐郑，以其逃首止之盟故也",
         "line": "逃一次盟，要用一座城来还。",
         "quote": "（传）诸侯伐郑，以其逃首止之盟故也。",
         "note": "盟的牙齿。", "hi": True},
        {"t": "夏", "head": "围新密，郑所以不时城也",
         "line": "你最用力的地方，就是破口。",
         "quote": "（传）围新密，郑所以不时城也。",
         "note": "用力过猛处，正是人攻处。", "hi": True},
        {"t": "秋", "head": "楚子围许以救郑",
         "line": "解救别人，从别处下手。",
         "quote": "（传）秋，楚子围许以救郑。",
         "note": "攻其所必救。", "hi": True},
        {"t": "秋", "head": "诸侯救许，乃还",
         "line": "你要救，我就退：本不求战。",
         "quote": "（传）诸侯救许，乃还。",
         "note": "目的已达，不必久留。", "hi": True},
        {"t": "冬", "head": "蔡穆侯将许僖公见楚子于武城",
         "line": "降，要有人引见。",
         "quote": "（传）蔡穆侯将许僖公以见楚子于武城。",
         "note": "媒人也是礼的一部分。", "hi": True},
        {"t": "冬", "head": "面缚衔璧，大夫衰绖，士舆榇",
         "line": "身、国、服、命，四样都交出去。",
         "quote": "（传）许男面缚衔璧，大夫衰绖，士舆榇。",
         "note": "把死摆在前面。", "hi": True},
        {"t": "冬", "head": "楚子问诸逢伯",
         "line": "杀人容易，收人难。",
         "quote": "（传）楚子问诸逢伯。",
         "note": "霸主也要照规矩办。", "hi": True},
        {"t": "冬", "head": "微子启如是：先例一出，行为有据",
         "line": "礼的效力，一半来自先例。",
         "quote": "（传）昔武王克殷，微子启如是。",
         "note": "规则要有人先走过。", "hi": True},
        {"t": "冬", "head": "释缚／受璧而祓／焚榇／复其所",
         "line": "解其囚、受其国、除其罪、还其位。",
         "quote": "（传）礼而命之，使复其所。楚子从之。",
         "note": "敌人变成藩属。", "hi": True},
    ],
}


def build_svg():
    f = Fig("面缚衔璧", "cj069b-mian-fu-xian-bi")

    f.t(60, 86, "一　退：三种走法，三种后续", 10.5, LG, "start")
    a = [("夷吾不能守，盟而行", "谈一个走的条件"), ("郑伯逃归，围新密", "逃一次盟，还一座城"),
         ("不能守之验：屈城置薪", "去年的话应了")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 6.8, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　围：以攻代救", 10.5, LG, "start")
    b = [("楚子围许以救郑", "攻其所必救"), ("诸侯救许，乃还", "目的已达即退"),
         ("郑所以不时城也", "破口在用力处")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 7.0, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　降与受：四交、四收", 10.5, LG, "start")
    c = [("面缚衔璧", "身与国"), ("大夫衰绖", "服"), ("士舆榇", "命"),
         ("释缚祓之焚榇复国", "四步受降")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.5, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "降要成套，收也要成套：礼的效力一半来自先例，胜而不绝人祀是最省的胜法", 7.6, BR, "start")

    f.concl("礼而命之，使复其所")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj069a",
                     kicker="CJ069　图一 · 故事图",
                     nav='<a href="../ch/cj068.html">← 上一篇</a>｜<a href="../ch/cj069.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
