#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ079 双图：故事图（HTML·天上掉下来的石头）、义理图（SVG·吉凶由人）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十六年：天上掉下来的石头",
    "sub": "天管气象，人管吉凶",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "陨石于宋五，陨星也",
         "line": "五个字，次序不乱。",
         "quote": "（传）十六年春，陨石于宋五，陨星也。",
         "note": "先看见石，后数出五。", "hi": True},
        {"t": "春", "head": "六鹢退飞过宋都，风也",
         "line": "不是鸟的本事，是风。",
         "quote": "（传）六鹢退飞过宋都，风也。",
         "note": "把神异拆成气象。", "hi": True},
        {"t": "春", "head": "是何祥也？吉凶焉在",
         "line": "他要的是征兆，不是道理。",
         "quote": "（传）宋襄公问焉，曰：是何祥也？吉凶焉在？",
         "note": "问法已注定答不好。", "hi": True},
        {"t": "春", "head": "今兹鲁多大丧，明年齐有乱",
         "line": "顺着说，句句不是他要的答案。",
         "quote": "（传）对曰：今兹鲁多大丧，明年齐有乱，君将得诸侯而不终。",
         "note": "预言应验，逻辑未立。", "hi": True},
        {"t": "春", "head": "君失问",
         "line": "不是答错，是问错。",
         "quote": "（传）退而告人曰：君失问。",
         "note": "史家最狠的一句评语。", "hi": True},
        {"t": "春", "head": "是阴阳之事，非吉凶所在",
         "line": "天象归天。",
         "quote": "（传）是阴阳之事，非吉凶所在也。",
         "note": "切开之后，天就不管人了。", "hi": True},
        {"t": "春", "head": "吉凶由人，吾不敢逆君故也",
         "line": "四个字，是全书骨干。",
         "quote": "（传）吉凶由人，吾不敢逆君故也。",
         "note": "当面顺，背后正。", "hi": True},
        {"t": "夏", "head": "齐伐厉不克，救徐而还",
         "line": "霸主的名号在，手已软。",
         "quote": "（传）夏，齐伐厉不克，救徐而还。",
         "note": "衰落从救不动开始。", "hi": True},
        {"t": "秋", "head": "狄侵晋，因晋败也",
         "line": "败国的门是开着的。",
         "quote": "（传）秋，狄侵晋，取狐厨、受铎，涉汾，及昆都，因晋败也。",
         "note": "韩原之后，晋无门。", "hi": True},
        {"t": "冬", "head": "王以戎难告于齐，齐征诸侯而戍周",
         "line": "天子告急，找的是霸主。",
         "quote": "（传）王以戎难告于齐，齐征诸侯而戍周。",
         "note": "这就是当时的秩序。", "hi": True},
        {"t": "冬", "head": "城鄫，役人病",
         "line": "筑城的人累垮了。",
         "quote": "（传）城鄫，役人病。",
         "note": "民心的刻度。", "hi": True},
        {"t": "冬", "head": "夜登丘而呼曰：齐有乱。不果城而还",
         "line": "一个人的一句话，停了一场大役。",
         "quote": "（传）有夜登丘而呼曰：齐有乱。不果城而还。",
         "note": "乱世第一声，出自最底下。", "hi": True},
    ],
}


def build_svg():
    f = Fig("吉凶由人", "cj079b-ji-xiong-you-ren")

    f.t(60, 86, "一　象：石落、鸟退，先说是什么", 10.5, LG, "start")
    a = [("陨石于宋五", "陨星也"), ("六鹢退飞过宋都", "风也"),
         ("过宋都", "一国人看见")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 6.9, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　问：问错了，答案就废了", 10.5, LG, "start")
    b = [("是何祥也？吉凶焉在", "要征兆不要道理"), ("君失问", "不是答错是问错"),
         ("吾不敢逆君故也", "当面顺，背后正")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.7, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 272, "三　判：天管气象，人管吉凶", 10.5, LG, "start")
    c = [("是阴阳之事", "归天"), ("非吉凶所在", "不归天"),
         ("吉凶由人", "落点在人事"), ("鲁多大丧，齐有乱", "事实追认预言")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "石是石，风是风；天不管人，人自招吉凶——本年三丧应验，预言却未因此为真", 7.3, BR, "start")

    f.concl("吉凶由人")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj079a",
                     kicker="CJ079　图一 · 故事图",
                     nav='<a href="../ch/cj078.html">← 上一篇</a>｜<a href="../ch/cj079.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
