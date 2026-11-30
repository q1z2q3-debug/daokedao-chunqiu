#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ098 双图：故事图（HTML·怒还可以这样用）、义理图（SVG·惧而增德不可当）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公二年：怒，还可以这样用",
    "sub": "这个人被换下来，却说「换得对，就是了解我」",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "彭衙，秦师败绩",
         "line": "孟明再来，仍是败。",
         "quote": "（传）二年春，秦孟明视帅师伐晋，以报殽之役……甲子，及秦师战于彭衙。秦师败绩。",
         "note": "晋人称之为「拜赐之师」。", "hi": True},
        {"t": "春", "head": "拜赐之师",
         "line": "名字，由败者自己的话定。",
         "quote": "（传）晋人谓秦「拜赐之师」。",
         "note": "「三年将拜君赐」，成了讥辞。", "hi": True},
        {"t": "前年", "head": "莱驹失戈，狼瞫取戈",
         "line": "机会，从替人接住失误开始。",
         "quote": "（传）囚呼，莱驹失戈，狼瞫取戈以斩囚，禽之以从公乘，遂以为右。",
         "note": "一戈落地，一个车右就没了。", "hi": True},
        {"t": "秋", "head": "箕之役，先轸黜之",
         "line": "他受了委屈。",
         "quote": "（传）箕之役，先轸黜之而立续简伯。狼瞫怒。",
         "note": "怒，从这一刻起。", "hi": True},
        {"t": "秋", "head": "吾未获死所",
         "line": "死也要选地方。",
         "quote": "（传）其友曰：「盍死之？」瞫曰：「吾未获死所。」",
         "note": "不是有气就死。", "hi": True},
        {"t": "秋", "head": "吾与女为难",
         "line": "朋友递来一把刀。",
         "quote": "（传）其友曰：「吾与女为难。」",
         "note": "他接住了吗？没有。", "hi": True},
        {"t": "秋", "head": "勇则害上，不登于明堂",
         "line": "勇用错了方向，死后也进不了明堂。",
         "quote": "（传）瞫曰：「《周志》有之：『勇则害上，不登于明堂。』死而不义，非勇也。」",
         "note": "把怒先交给古书过一遍。", "hi": True},
        {"t": "秋", "head": "共用之谓勇",
         "line": "为国之用的，才叫勇。",
         "quote": "（传）「共用之谓勇。吾以勇求右，无勇而黜，亦其所也。」",
         "note": "一句话，把自己那口气说平了。", "hi": True},
        {"t": "秋", "head": "黜而宜，乃知我矣",
         "line": "罢得对，说明他看得准我。",
         "quote": "（传）「谓上不我知，黜而宜，乃知我矣。子姑待之。」",
         "note": "等，也是一种勇。", "hi": True},
        {"t": "春", "head": "以其属驰秦师，死焉",
         "line": "怒，拿去打仗。",
         "quote": "（传）及彭衙，既陈，以其属驰秦师，死焉。晋师从之，大败秦师。",
         "note": "死在了自己选的地方。", "hi": True},
        {"t": "春", "head": "秦伯犹用孟明，增修国政",
         "line": "另一条败后的路：先修政。",
         "quote": "（传）秦伯犹用孟明。孟明增修国政，重施于民。",
         "note": "败后第一件事不是报仇。", "hi": True},
        {"t": "春", "head": "惧而增德，不可当也",
         "line": "敌人说的话，最可信。",
         "quote": "（传）赵成子曰：「秦师又至，将必辟之。惧而增德，不可当也。」",
         "note": "说这话的人，自己是要挨打的。", "hi": True},
    ],
}


def build_svg():
    f = Fig("惧而增德，不可当也", "cj098b-ju-er-zeng-de-bu-ke-dang")

    f.t(60, 86, "一　狼瞫：怒的四关", 10.5, LG, "start")
    a = [("未获死所", "死要选地方"), ("勇则害上", "方向不对不算勇"),
         ("共用之谓勇", "勇为国用"), ("黜而宜", "罢得当即被知")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　孟明：败后的次序", 10.5, LG, "start")
    b = [("犹用孟明", "不换人"), ("增修国政", "先修政"),
         ("重施于民", "再厚民"), ("惧而增德", "怕完加德")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　同年另三笔：名、序、账", 10.5, LG, "start")
    c = [("拜赐之师", "名由己言定"), ("跻僖公逆祀", "祀序即政序"),
         ("及晋处父盟", "一字即判决"), ("三不仁三不知", "评人须列账")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "「怒不作乱，而以从师，可谓君子矣」——怒是能量，方向要自己选", 7.6, BR, "start")

    f.concl("惧而增德，不可当也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj098a",
                     kicker="CJ098　图一 · 故事图",
                     nav='<a href="../ch/cj097.html">← 上一篇</a>｜<a href="../ch/cj098.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
