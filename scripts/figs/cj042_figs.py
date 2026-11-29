#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ042 双图：故事图（HTML·北杏与柯）、义理图（SVG·会与平）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十三年：北杏与柯",
    "sub": "霸业的第一年，只有一个「会」和一个「平」",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "会于北杏",
         "line": "齐地北杏，齐为主；经不书「公」——鲁未与此会。",
         "quote": "（经）十有三年春，会于北杏。",
         "note": "在齐境会，是齐为主；而齐尚未称伯，故亦不书主。", "hi": True},
        {"t": "春", "head": "以平宋乱",
         "line": "四个字里，没有一个「兵」字。",
         "quote": "（传）十三年春，会于北杏，以平宋乱。",
         "note": "以会代讨，以平代伐——霸业的第一句宣言。", "hi": True},
        {"t": "春", "head": "遂人不至",
         "line": "一个不来。传不为遂人留一句辩解，也不为齐人留一句责备。",
         "quote": "（传）遂人不至。",
         "note": "四字之罪，即四字之由。", "hi": True},
        {"t": "夏", "head": "齐人灭遂而戍之",
         "line": "灭其国，留兵戍守——不是罚，是占。",
         "quote": "（经）夏六月，齐人灭遂。（传）齐人灭遂而戍之。",
         "note": "霸业的第一块地，是这样拿到的。", "hi": True},
        {"t": "夏", "head": "遂：鲁之附庸，一「不至」而亡",
         "line": "遂在鲁之东北，为鲁附庸；不赴齐会，故齐灭之。",
         "quote": "（释）遂，小国；北杏之会不至，遂灭。",
         "note": "此举一半立威，一半削鲁。", "hi": True},
        {"t": "冬", "head": "公会齐侯，盟于柯",
         "line": "柯在鲁齐交界，鲁公亲往——低姿态。",
         "quote": "（经）冬，公会齐侯，盟于柯。",
         "note": "书「公」，是鲁自往；书「齐侯」，是齐以君位相接。", "hi": True},
        {"t": "冬", "head": "始及齐平也",
         "line": "五个字。自乾时之败至今，四年之仇，一句而解。",
         "quote": "（传）冬，盟于柯，始及齐平也。",
         "note": "「始」字最重：这是鲁对齐桓的第一次承认。", "hi": True},
        {"t": "冬", "head": "宋人背北杏之会",
         "line": "会为平宋，而宋背之——被平者先叛。",
         "quote": "（传）宋人背北杏之会。",
         "note": "霸业的第一会，第一年就留下第一道裂缝。", "hi": True},
        {"t": "余", "head": "两「平」字，撑起一个时代",
         "line": "会诸侯以平宋乱，盟于柯以平鲁怨。",
         "quote": "（史法）北杏主「会」，柯主「盟」——皆为「平」。",
         "note": "不以兵车，而诸侯从。", "hi": True},
    ],
}


def build_svg():
    f = Fig("会与平：霸业的第一年", "cj042b-hui-yu-ping")

    f.t(60, 86, "一　北杏：以会代讨，以平代伐", 10.5, LG, "start")
    a = [("会于北杏", "齐地；经不书「公」"), ("以平宋乱", "四字无「兵」"),
         ("遂人不至", "四字之罪")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        hi = (i == 2)
        f.rect(x, 98, 196, 66, stroke=(OCH if hi else BR), fill=("#FBF3EC" if hi else "#FCFAF6"))
        f.t(x + 98, 126, h, 9.2, (OCH if hi else INK))
        f.t(x + 98, 150, n, 7.6, (OCH if hi else BR))

    f.t(60, 186, "二　两个「不至」，两个亡国", 10.5, LG, "start")
    b = [("谭", "诸侯皆贺而不至", "齐师灭谭，谭无礼也（庄十年）"),
         ("遂", "北杏之会不至", "灭遂而戍之（本年）")]
    for i, (t1, t2, t3) in enumerate(b):
        x = 60 + i * 320
        f.rect(x, 198, 300, 78, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 222, t1, 10, INK)
        f.t(x + 150, 248, t2, 7.8, BR)
        f.line(x + 30, 256, x + 270, 256, dash=True)
        f.t(x + 150, 271, t3, 7.4, BR)

    f.t(60, 296, "三　柯之盟，与一背", 10.5, LG, "start")
    c = [("柯之盟：公会齐侯", "始及齐平也——四年之仇，一句而解"),
         ("宋：背北杏之会", "被平者先叛——平乱易，安乱难")]
    for i, (t1, t2) in enumerate(c):
        x = 60 + i * 320
        f.rect(x, 308, 300, 68, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 332, t1, 9.2, INK)
        f.t(x + 150, 356, t2, 7.6, BR)

    f.rect(60, 384, 640, 30, stroke=OCH, fill="#FBF3EC")
    f.t(380, 404, "不以兵车：会得人，伐得地——第一年只有「会」与「平」", 8.4, OCH, "middle")

    f.concl("以会平乱者霸，以盟始平者和")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj042a",
                     kicker="CJ042　图一 · 故事图",
                     nav='<a href="../ch/cj041.html">← 上一篇</a>｜<a href="../ch/cj042.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
