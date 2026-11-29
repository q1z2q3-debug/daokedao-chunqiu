#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ032 双图：故事图（HTML·四条释例）、义理图（SVG·疾缓判次与三档刻度）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公三年：四条释例",
    "sub": "本年不做叙事，做术语——疾、缓、判、次",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "溺会齐师伐卫——经只书「溺」，不书公子",
         "line": "三年春，公子溺会合齐军伐卫。经只书一个「溺」字。",
         "quote": "（经）三年春王正月，溺会齐师伐卫。",
         "note": "去「公子」、去「氏」，只留一个名。这是贬的第一道手续。", "hi": True},
        {"t": "春", "head": "传曰：疾之也",
         "line": "经之所以只书名，是因为憎恶他——以公子之身，会诸侯之师，代人兴兵。",
         "quote": "（传）三年春，溺会齐师伐卫，疾之也。",
         "note": "传所释的不是「史官讨厌他」，而是「为什么去其称谓」。", "hi": True},
        {"t": "夏", "head": "葬宋庄公；葬桓王",
         "line": "夏四月葬宋庄公；五月葬周桓王。",
         "quote": "夏四月，葬宋庄公。五月，葬桓王。",
         "note": "两条葬，一条常笔，一条变笔。"},
        {"t": "夏", "head": "传曰：缓也——七年始葬天子",
         "line": "桓王崩于鲁桓公十五年三月，至此已七年。天子七月而葬，此七年，故讥其缓。",
         "quote": "（传）夏五月，葬桓王，缓也。",
         "note": "讥的不是某个人，是一个朝廷。王室失序，这就是体温。", "hi": True},
        {"t": "秋", "head": "纪季以酅入于齐",
         "line": "秋，纪侯之弟纪季，以酅地归入齐国，自请为附庸。",
         "quote": "（经）秋，纪季以酅入于齐。",
         "note": "一国分作两半，一半归齐。"},
        {"t": "秋", "head": "传曰：纪于是乎始判",
         "line": "判，分也。纪国自此分为二：纪侯居国，纪季入齐。",
         "quote": "（传）秋，纪季以酅入于齐，纪于是乎始判。",
         "note": "灭是终，判是始。亡国不在最后那一年，在第一次被切开的那一年。", "hi": True},
        {"t": "冬", "head": "公次于滑，将会郑伯，谋纪故也",
         "line": "冬，鲁君驻留于滑，本欲会见郑伯，商议纪国之事。",
         "quote": "（传）冬，公次于滑，将会郑伯，谋纪故也。",
         "note": "鲁想救纪，得先拉上郑。人在滑地，等一个人。", "hi": True},
        {"t": "冬", "head": "郑伯辞以难",
         "line": "郑伯以国有内难推辞。人没有来。",
         "quote": "郑伯辞以难。",
         "note": "一个「次」字，把「求人而不得」写完了。"},
        {"t": "冬", "head": "凡师：一宿为舍，再宿为信，过信为次",
         "line": "凡军队驻留：一宿叫舍，再宿叫信，超过两宿叫次。",
         "quote": "凡师，一宿为舍，再宿为信，过信为次。",
         "note": "三档刻度一立，「次」这个字就不能乱用了。给模糊的词装上了刻度。", "hi": True},
        {"t": "论", "head": "合看四条：本年只做词条",
         "line": "疾（贬人）、缓（讥时）、判（定亡之始）、次（立字之界）。",
         "quote": "（合观）疾之也／缓也／始判／过信为次。",
         "note": "词条立住，故事才有判准——它不只给结论，还给你量具。"},
    ],
}


def build_svg():
    f = Fig("四条释例：疾·缓·判·次", "cj032b-shi-yi-li")

    f.t(60, 96, "一　四个字眼，四次判断", 10.5, LG, "start")
    four = [("疾之也", "去其称谓：贬在身份", "溺不称公子"),
            ("缓也", "计时七载：讥在失序", "天子七月而葬"),
            ("始判", "一字定亡之始", "纪分为二"),
            ("为次", "立字之界：过信", "驻留逾两宿")]
    for i, (h, n, s) in enumerate(four):
        x = 60 + i * 162
        f.rect(x, 108, 148, 100, stroke=BR, fill="#FCFAF6")
        f.t(x + 74, 136, h, 9.5, INK)
        f.t(x + 74, 162, n, 7.8, BR)
        f.t(x + 74, 186, s, 7.8, BR)

    f.t(60, 240, "二　给「驻留」装上刻度", 10.5, LG, "start")
    ticks = [("一宿", "舍", "路过"), ("再宿", "信", "有约"), ("过信", "次", "观望")]
    for i, (a, b, c) in enumerate(ticks):
        x = 60 + i * 212
        f.rect(x, 252, 196, 56, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 275, a + "　→　" + b, 10, INK)
        f.t(x + 98, 296, c, 8.5, BR)

    f.t(60, 330, "三　本年此例：公次于滑，郑伯辞以难", 10.5, LG, "start")
    f.rect(60, 340, 640, 40, stroke=OCH, fill="#FBF3EC")
    f.t(76, 365, "鲁欲谋纪，须拉郑；人在滑地，等一个人——「次」字恰好落在第三种：观望。", 9, OCH, "start")

    f.t(60, 402, "词条立住，故事才有判准", 9, BR, "start")

    f.concl("释一例，定一狱")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj032a",
                     kicker="CJ032　图一 · 故事图",
                     nav='<a href="../ch/cj031.html">← 上一篇</a>｜<a href="../ch/cj032.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
