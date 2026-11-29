#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ054 双图：故事图（HTML·日食那天的鼓）、义理图（SVG·非常/常度/剪尽）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十五年：日食那天的鼓",
    "sub": "礼有常度；怕的时候，礼告诉你手往哪儿放",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "陈女叔来聘，始结陈好",
         "line": "「嘉之，故不名」。",
         "quote": "（传）二十五年，春，陈女叔来聘，始结陈好也。嘉之，故不名。",
         "note": "一字之褒，重于千金。", "hi": True},
        {"t": "夏", "head": "日有食之，鼓，用牲于社",
         "line": "天暗下来，鲁人击鼓、杀牲祭社。",
         "quote": "（传）夏，六月辛未，朔，日有食之。鼓，用牲于社，非常也。",
         "note": "不是「无礼」，是「过了度」。", "hi": True},
        {"t": "夏", "head": "唯正月之朔，慝未作，乃用币于社、伐鼓于朝",
         "line": "救日有定式：正阳之月、社用币、朝伐鼓。",
         "quote": "（传）唯正月之朔，慝未作，日有食之，于是乎用币于社，伐鼓于朝。",
         "note": "礼之精密，在于时令条件。", "hi": True},
        {"t": "夏", "head": "伯姬归于杞",
         "line": "鲁女出嫁，往来之礼。",
         "quote": "（经）伯姬归于杞。",
         "note": "婚嫁亦书，天下无隐事。", "hi": True},
        {"t": "秋", "head": "大水，鼓，用牲于社、于门",
         "line": "又一回：鼓也打了，牲也杀了。",
         "quote": "（传）秋，大水。鼓，用牲于社、于门，亦非常也。",
         "note": "同一年内，两度「非常」。", "hi": True},
        {"t": "秋", "head": "「凡天灾，有币无牲」",
         "line": "币是敬，牲是赂。",
         "quote": "（传）凡天灾，有币无牲。",
         "note": "敬而不赂，是礼；赂而求免，是谄。", "hi": True},
        {"t": "秋", "head": "「非日月之眚，不鼓」",
         "line": "鼓是动众之器，不可轻用。",
         "quote": "（传）非日月之眚，不鼓。",
         "note": "一动众，则人心可劫。", "hi": True},
        {"t": "冬", "head": "士蒍使群公子尽杀游氏之族",
         "line": "让群公子自己动手，杀尽一族。",
         "quote": "（传）晋士蒍使群公子尽杀游氏之族。",
         "note": "借其手，去其党。", "hi": True},
        {"t": "冬", "head": "乃城聚而处之",
         "line": "筑一座城，把群公子安置进去。",
         "quote": "（传）乃城聚而处之。",
         "note": "聚，是安置，也是收拢。", "hi": True},
        {"t": "冬", "head": "晋侯围聚",
         "line": "冬天，兵围其城。",
         "quote": "（传）冬，晋侯围聚。",
         "note": "经只书此四字。", "hi": True},
        {"t": "冬", "head": "尽杀群公子",
         "line": "一族尽死，晋无公族。",
         "quote": "（传）尽杀群公子。",
         "note": "「不过二年」的期限，正好到期。", "hi": True},
        {"t": "冬", "head": "其后六卿分晋",
         "line": "公族尽而卿族兴。",
         "quote": "（史）晋之公族尽矣。",
         "note": "旁枝尽，树亦危。", "hi": True},
    ],
}


def build_svg():
    f = Fig("非日月之眚，不鼓", "cj054b-fei-ri-yue-zhi-sheng")

    f.t(60, 86, "一　非常：两度过度", 10.5, LG, "start")
    a = [("日食：鼓、牲于社", "六月辛未朔"), ("大水：鼓、牲于社于门", "秋"), ("皆曰非常", "过则为乱")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.4, (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　常度：礼有定式", 10.5, LG, "start")
    b = [("正阳之月：币于社、鼓于朝", "救日之正礼"), ("天灾有币无牲", "敬而不赂"),
         ("非日月之眚不鼓", "声不轻动")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 212, h, (6.7 if i == 0 else 7.8), INK)
        f.t(x + 98, 238, n, 6.9, BR)

    f.t(60, 272, "三　剪尽：三年收网", 10.5, LG, "start")
    c = [("城聚而处之", "安置即收拢"), ("晋侯围聚", "经止四字"), ("尽杀群公子", "晋无公族")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 8.0, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.9, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "敬者「我尽我的心」，赂者「你免我的灾」；一为礼，一为谄。公族尽则卿族兴，晋之祸自此始", 7.6, BR, "start")

    f.concl("非日月之眚，不鼓")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj054a",
                     kicker="CJ054　图一 · 故事图",
                     nav='<a href="../ch/cj053.html">← 上一篇</a>｜<a href="../ch/cj054.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
