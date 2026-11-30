#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ082 双图：故事图（HTML·被当作祭品的人）、义理图（SVG·民神之主也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十九年：被当作祭品的人",
    "sub": "祭祀为了人，人是神的主人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "宋人执滕子婴齐",
         "line": "盟主的第一招，是抓人。",
         "quote": "（经）十有九年春，王三月，宋人执滕子婴齐。",
         "note": "立威先抓小国之君。", "hi": True},
        {"t": "夏", "head": "用鄫子于次睢之社，欲以属东夷",
         "line": "杀人是为了收人。",
         "quote": "（传）夏，宋公使邾文公用鄫子于次睢之社，欲以属东夷。",
         "note": "一个「用」字，把人归到牲口。", "hi": True},
        {"t": "夏", "head": "古者六畜不相为用，小事不用大牲",
         "line": "先承认等级，再问「何况用人」。",
         "quote": "（传）司马子鱼曰：古者六畜不相为用，小事不用大牲，而况敢用人乎？",
         "note": "礼数之内，反问最狠。", "hi": True},
        {"t": "夏", "head": "祭祀以为人也",
         "line": "五个字，把祭祀的目的翻过来。",
         "quote": "（传）祭祀以为人也。",
         "note": "神不是目的，人是。", "hi": True},
        {"t": "夏", "head": "民，神之主也。用人，其谁飨之",
         "line": "神要靠人供奉。",
         "quote": "（传）民，神之主也。用人，其谁飨之？",
         "note": "人是主，神是客。", "hi": True},
        {"t": "夏", "head": "存三亡国犹曰薄德；得死为幸",
         "line": "标准越高，越显得你薄。",
         "quote": "（传）齐桓公存三亡国以属诸侯，义士犹曰薄德……得死为幸！",
         "note": "不求成功，只求善终。", "hi": True},
        {"t": "秋", "head": "卫人伐邢，以报菟圃之役",
         "line": "上年的账，今年算。",
         "quote": "（传）秋，卫人伐邢，以报菟圃之役。",
         "note": "打完了才知麻烦。", "hi": True},
        {"t": "秋", "head": "卜有事于山川，不吉；师兴而雨",
         "line": "问神不吉，问天却点头。",
         "quote": "（传）于是卫大旱，卜有事于山川，不吉……从之，师兴而雨。",
         "note": "借天意决事。", "hi": True},
        {"t": "秋", "head": "宋人围曹，讨不服也",
         "line": "称霸的第三招，是围人。",
         "quote": "（传）宋人围曹，讨不服也。",
         "note": "越打越不像盟主。", "hi": True},
        {"t": "秋", "head": "军三旬而不降，退修教而复伐之",
         "line": "先退，再打。",
         "quote": "（传）子鱼曰：文王闻崇德乱而伐之，军三旬而不降，退修教而复伐之，因垒而降。",
         "note": "修己之后，兵不血刃。", "hi": True},
        {"t": "冬", "head": "盟于齐，修桓公之好",
         "line": "霸主死了，规矩还在撑。",
         "quote": "（传）陈穆公请修好于诸侯以无忘齐桓之德。冬，盟于齐。",
         "note": "旧秩序的余温。", "hi": True},
        {"t": "冬", "head": "梁伯好土功，民惧而溃，秦遂取梁",
         "line": "不用打，国就空了。",
         "quote": "（传）梁伯好土功，亟城而弗处，民罢而弗堪……民惧而溃，秦遂取梁。不书其主，自取之也。",
         "note": "自己造的谣言，最伤自己。", "hi": True},
    ],
}


def build_svg():
    f = Fig("民，神之主也", "cj082b-min-shen-zhi-zhu")

    f.t(60, 86, "一　用：一次会而害二国之君", 10.5, LG, "start")
    a = [("执滕子婴齐", "立威先抓人"), ("用鄫子于次睢之社", "人成了牲"),
         ("欲以属东夷", "杀人为了收人")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 6.8, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　谏：祭祀为了人，人是神之主", 10.5, LG, "start")
    b = [("六畜不相为用，小事不用大牲", "先立等级"), ("祭祀以为人也", "目的在人"),
         ("民，神之主也", "人主神客")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.3, (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　亡：役民之极，国自空", 10.5, LG, "start")
    c = [("好土功，亟城而弗处", "工程上瘾"), ("民罢而弗堪", "越过红线"),
         ("沟公宫，曰秦将袭我", "国君自己造谣"), ("民惧而溃，自取之也", "无凶手可书")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "把民当牲的，民就散；把民当役的，民就逃：用鄫子与梁伯，同一处失其主", 7.5, BR, "start")

    f.concl("民，神之主也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj082a",
                     kicker="CJ082　图一 · 故事图",
                     nav='<a href="../ch/cj081.html">← 上一篇</a>｜<a href="../ch/cj082.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
