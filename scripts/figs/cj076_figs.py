#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ076 双图：故事图（HTML·借粮的那一年）、义理图（SVG·其君是恶其民何罪）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十三年：借粮的那一年",
    "sub": "君可怨，民不可怨",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐侯使仲孙湫聘于周，且言王子带",
         "line": "奉命去说情。",
         "quote": "（传）十三年春，齐侯使仲孙湫聘于周，且言王子带。",
         "note": "使命写在脸上。", "hi": True},
        {"t": "春", "head": "事毕，不与王言",
         "line": "礼数做尽，话一句没说。",
         "quote": "（传）事毕，不与王言。",
         "note": "知道此刻说不进去，就不说。", "hi": True},
        {"t": "春", "head": "王怒未怠，其十年乎",
         "line": "把人心当时间算。",
         "quote": "（传）归，复命曰：未可。王怒未怠，其十年乎？不十年，王弗召也。",
         "note": "怒有期限，等是本事。", "hi": True},
        {"t": "夏", "head": "会于咸，淮夷病杞故，且谋王室也",
         "line": "一会而两事。",
         "quote": "（传）夏，会于咸，淮夷病杞故，且谋王室也。",
         "note": "救杞是迁，谋王室是安。", "hi": True},
        {"t": "秋", "head": "诸侯戍周，齐仲孙湫致之",
         "line": "霸主的日常是值班。",
         "quote": "（传）秋，为戎难故，诸侯戍周，齐仲孙湫致之。",
         "note": "不是号令，是分摊。", "hi": True},
        {"t": "冬", "head": "晋荐饥，使乞籴于秦",
         "line": "腰弯下去了。",
         "quote": "（传）冬，晋荐饥，使乞籴于秦。",
         "note": "天下的话头从会转到粟。", "hi": True},
        {"t": "冬", "head": "重施而报，君将何求",
         "line": "先算回报。",
         "quote": "（传）秦伯谓子桑：与诸乎？对曰：重施而报，君将何求？",
         "note": "子桑之对是投资论。", "hi": True},
        {"t": "冬", "head": "天灾流行，国家代有，救灾恤邻，道也",
         "line": "灾是常态，救是本分。",
         "quote": "（传）谓百里：与诸乎？对曰：天灾流行，国家代有，救灾恤邻，道也。行道有福。",
         "note": "百里之对是天道论。", "hi": True},
        {"t": "冬", "head": "㔻郑之子豹在秦，请伐晋",
         "line": "私仇想借国兵。",
         "quote": "（传）㔻郑之子豹在秦，请伐晋。",
         "note": "等了很多年，等的是这一日。", "hi": True},
        {"t": "冬", "head": "其君是恶，其民何罪",
         "line": "恨的是这个人，不是这些人。",
         "quote": "（传）秦伯曰：其君是恶，其民何罪？",
         "note": "全书最重要的一次切分。", "hi": True},
        {"t": "冬", "head": "输粟于晋，自雍及绛相继",
         "line": "一条河上的国运。",
         "quote": "（传）秦于是乎输粟于晋，自雍及绛相继。",
         "note": "救灾成了工程。", "hi": True},
        {"t": "冬", "head": "命之曰泛舟之役",
         "line": "命名即立碑。",
         "quote": "（传）命之曰泛舟之役。",
         "note": "船队会散，名字留下。", "hi": True},
    ],
}


def build_svg():
    f = Fig("其君是恶，其民何罪", "cj076b-qi-jun-shi-e")

    f.t(60, 86, "一　使：知不可言而不言", 10.5, LG, "start")
    a = [("聘于周，且言王子带", "奉命说情"), ("事毕，不与王言", "礼尽而话止"),
         ("王怒未怠，其十年乎", "把怒当时间算")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 122, h, (6.4 if i == 0 else 6.9), (OCH if i == 1 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 178, "二　会：一会有两事，戍周是值班", 10.5, LG, "start")
    b = [("淮夷病杞，会于咸", "救不动就迁"), ("谋王室", "王子带之乱未了"),
         ("诸侯戍周，仲孙湫致之", "霸权的分摊")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 6.7, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　施：救灾恤邻，君民分账", 10.5, LG, "start")
    c = [("秦饥晋籴／重施而报", "先算两层"), ("救灾恤邻，道也", "灾是常态"),
         ("其君是恶", "恶止其身"), ("其民何罪", "不及其民")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "仲孙湫知不可言而不言，秦伯知可施而施之：皆能审时；施在十三年，怨在十四年", 7.4, BR, "start")

    f.concl("其君是恶，其民何罪")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj076a",
                     kicker="CJ076　图一 · 故事图",
                     nav='<a href="../ch/cj075.html">← 上一篇</a>｜<a href="../ch/cj076.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
