#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ065 双图：故事图（HTML·一面被拿走的镜子）、义理图（SVG·修与拆）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二年：一面被拿走的镜子",
    "sub": "同一年，一个在修，一个在拆",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "诸侯城楚丘而封卫",
         "line": "亡国一年，被人扶起。",
         "quote": "（传）二年，春，诸侯城楚丘而封卫焉。",
         "note": "齐桓的第二次「救患」。", "hi": True},
        {"t": "春", "head": "不书所会，后也",
         "line": "鲁君迟到，史官不书其会。",
         "quote": "（传）不书所会，后也。",
         "note": "到不到，就是认不认。", "hi": True},
        {"t": "春", "head": "以屈产之乘、垂棘之璧，假道于虞",
         "line": "两样国宝，换一条路。",
         "quote": "（传）晋荀息请以屈产之乘与垂棘之璧，假道于虞以伐虢。",
         "note": "借的是路，给的是国。", "hi": True},
        {"t": "春", "head": "是吾宝也；犹外府也",
         "line": "宝不必带回家，只要别人的国变成我的库。",
         "quote": "（传）对曰：若得道于虞，犹外府也。",
         "note": "把人国算成仓储。", "hi": True},
        {"t": "春", "head": "宫之奇懦，君昵之，虽谏不听",
         "line": "荀息算的是人，不是势。",
         "quote": "（传）宫之奇之为人也，懦而不能强谏……虽谏，将不听。",
         "note": "算准「不会」。", "hi": True},
        {"t": "春", "head": "辞令之美：为君伐冀，请罪于虢",
         "line": "先给恩，再开口。",
         "quote": "（传）冀之既病，则亦唯君故……敢请假道以请罪于虢。",
         "note": "美辞掩实。", "hi": True},
        {"t": "春", "head": "虞公许之，且请先伐虢",
         "line": "受赂者比行赂者更急。",
         "quote": "（传）虞公许之，且请先伐虢。宫之奇谏，不听。",
         "note": "贪者自效其劳。", "hi": True},
        {"t": "夏", "head": "里克、荀息会虞师伐虢，灭下阳",
         "line": "一条路，换一座城。",
         "quote": "（传）夏，晋里克、荀息帅师会虞师伐虢，灭下阳。",
         "note": "门户已破。", "hi": True},
        {"t": "夏", "head": "先书虞，贿故也",
         "line": "经以虞为首——顺序即判决。",
         "quote": "（传）先书虞，贿故也。",
         "note": "不问强弱，问谁先动手。", "hi": True},
        {"t": "秋", "head": "盟于贯，服江、黄",
         "line": "霸业伸到楚的侧背。",
         "quote": "（传）秋，盟于贯，服江、黄也。",
         "note": "包抄对手后方。", "hi": True},
        {"t": "秋", "head": "寺人貂始漏师于多鱼",
         "line": "「始」字在此年。",
         "quote": "（传）齐寺人貂始漏师于多鱼。",
         "note": "裂口先从内部漏。", "hi": True},
        {"t": "秋至冬", "head": "亡下阳不惧，而又有功：天夺之鉴",
         "line": "桑田之胜，卜偃言五年必亡；冬楚伐郑囚聃伯。",
         "quote": "（传）是天夺之鉴，而益其疾也……不可以五稔。",
         "note": "胜利可以是麻醉剂。", "hi": True},
    ],
}


def build_svg():
    f = Fig("得道于虞，犹外府也", "cj065b-wai-fu-zhi-suan")

    f.t(60, 86, "一　齐：以「封」立信", 10.5, LG, "start")
    a = [("城楚丘而封卫", "亡国复立"), ("盟于贯，服江黄", "包抄楚之侧背"),
         ("寺人貂始漏师", "裂口自内起")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.2, (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　晋：以「假」取利", 10.5, LG, "start")
    b = [("屈产之乘、垂棘之璧", "以宝易路"), ("犹外府也", "人国即我库"),
         ("算宫之奇之懦", "算人不算势"), ("灭下阳，先书虞", "顺序即定性")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.7, (OCH if i == 1 else INK))
        f.t(x + 71, 238, n, 6.6, (OCH if i == 1 else BR))

    f.t(60, 272, "三　虢：亡国之相，是不惧", 10.5, LG, "start")
    c = [("亡下阳不惧", "失门户而不知痛"), ("桑田有功", "成功即麻醉"),
         ("不可以五稔", "五年之内")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.2, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 7.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "一以礼兴，一以诈兴：同一年，两条路——亡国不从「怕」开始，从「不怕」开始", 7.8, BR, "start")

    f.concl("天夺之鉴，而益其疾")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj065a",
                     kicker="CJ065　图一 · 故事图",
                     nav='<a href="../ch/cj064.html">← 上一篇</a>｜<a href="../ch/cj065.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
