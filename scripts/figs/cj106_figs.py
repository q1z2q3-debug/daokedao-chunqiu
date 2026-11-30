#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ106 双图：故事图（HTML·打国君仆人的那个人）、义理图（SVG·三种职守）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十年：打国君仆人的那个人",
    "sub": "打的不是君，是君的仆；守的不是面子，是职分",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋取少梁，秦取北徵",
         "line": "你记一笔，我记一笔。",
         "quote": "（传）十年春，晋人伐秦，取少梁。夏，秦伯伐晋，取北徵。",
         "note": "仇成了常态。", "hi": True},
        {"t": "夏", "head": "三君皆将强死",
         "line": "一个巫者，说了三个人的结局。",
         "quote": "（传）楚范巫矞似谓成王与子玉、子西曰：「三君皆将强死。」",
         "note": "谶语跟了一生。", "hi": True},
        {"t": "夏", "head": "子西缢而县绝",
         "line": "绳子断了，人活了。",
         "quote": "（传）止子西，子西缢而县绝，王使适至，遂止之。",
         "note": "一次偶然的活。", "hi": True},
        {"t": "夏", "head": "臣归死于司败也",
         "line": "被救下的人，先急着解释。",
         "quote": "（传）惧而辞曰：「臣免于死……臣归死于司败也。」",
         "note": "怕，是要解释的。", "hi": True},
        {"t": "夏", "head": "又与子家谋弑穆王",
         "line": "救他的，是上一代君；他要杀的，是这一代。",
         "quote": "（传）又与子家谋弑穆王。穆王闻之，五月，杀鬥宜申及仲归。",
         "note": "恩不换忠。", "hi": True},
        {"t": "秋", "head": "盟于女栗",
         "line": "新天子即位，先与王卿结盟。",
         "quote": "（传）秋七月，及苏子盟于女栗，顷王立故也。",
         "note": "礼随王立。", "hi": True},
        {"t": "冬", "head": "楚欲弱我也",
         "line": "楚兵压来，宋国先算账。",
         "quote": "（传）宋华御事曰：「楚欲弱我也。先为之弱乎，何必使诱我？」",
         "note": "示弱也是算法。", "hi": True},
        {"t": "冬", "head": "我实不能，民何罪",
         "line": "一句话，把百姓摘出来。",
         "quote": "（传）「我实不能，民何罪？」乃逆楚子，劳，且听命。",
         "note": "护民第一。", "hi": True},
        {"t": "冬", "head": "田于孟诸",
         "line": "宋君列右，郑君列左。",
         "quote": "（传）遂道以田孟诸。宋公为右盂，郑伯为左盂。",
         "note": "两个国君，成了两列阵。", "hi": True},
        {"t": "冬", "head": "命夙驾载燧",
         "line": "天亮出发，带上火种。",
         "quote": "（传）命夙驾载燧。",
         "note": "军令细到火。", "hi": True},
        {"t": "冬", "head": "无畏抶其仆以徇",
         "line": "宋君违令，他打了宋君的车夫。",
         "quote": "（传）宋公违命，无畏抶其仆以徇。或谓子舟曰：「国君不可戮也。」",
         "note": "打仆不打君。", "hi": True},
        {"t": "冬", "head": "当官而行，何强之有",
         "line": "八个字，把「强横」重新定义。",
         "quote": "（传）子舟曰：「当官而行，何强之有？……敢爱死以乱官乎！」",
         "note": "断语。", "hi": True},
    ],
}


def build_svg():
    f = Fig("刚不吐，柔不茹：职守的分量", "cj106b-dang-guan-er-xing")

    f.t(60, 86, "一　楚：谶语与恩义", 10.5, LG, "start")
    a = [("三君强死", "一句谶，三个人"), ("县绝得活", "偶然续命"),
         ("为商公", "救而后用"), ("谋弑被诛", "恩不换忠")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.3, (OCH if i == 3 else BR))

    f.t(60, 178, "二　宋：示弱与护民", 10.5, LG, "start")
    b = [("先为之弱", "主动低头"), ("民何罪", "把百姓摘出"),
         ("逆而听命", "劳军听令"), ("田于孟诸", "两君列阵")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.2, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　无畏：职守的三重分", 10.5, LG, "start")
    c = [("抶其仆", "不正君身正其从"), ("当官而行", "断语"),
         ("刚不吐柔不茹", "不欺软不怕硬"), ("不爱死以乱官", "怕事才是辱")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i in (1, 3) else BR),
               fill=("#FBF3EC" if i in (1, 3) else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i in (1, 3) else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i in (1, 3) else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：臧孙辰卒（为卿五十年）、自正月不雨至于秋七月、狄侵宋、麇子逃归", 7.2, BR, "start")

    f.concl("当官而行，何强之有？")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj106a",
                     kicker="CJ106　图一 · 故事图",
                     nav='<a href="../ch/cj105.html">← 上一篇</a>｜<a href="../ch/cj106.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
