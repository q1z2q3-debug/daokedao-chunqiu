#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ099 双图：故事图（HTML·沉船的那一天）、义理图（SVG·举人之周与人之壹）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公三年：沉船的那一天",
    "sub": "败后第三年，秦国把败翻成了霸",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "伐沈，以其服于楚也",
         "line": "打的是「站错队」。",
         "quote": "（传）三年春，庄叔会诸侯之师伐沈，以其服于楚也。沈溃。",
         "note": "凡民逃其上曰溃，在上曰逃。", "hi": True},
        {"t": "夏", "head": "王叔文公卒，吊如同盟",
         "line": "以同列之礼，吊一位周卿。",
         "quote": "（传）夏四月乙亥，王叔文公卒，来赴，吊如同盟，礼也。",
         "note": "礼之加厚。", "hi": True},
        {"t": "夏", "head": "济河焚舟",
         "line": "过了河，先烧船。",
         "quote": "（传）秦伯伐晋，济河焚舟。",
         "note": "把退路交给火。", "hi": True},
        {"t": "夏", "head": "取王官，及郊",
         "line": "一路打到人家门口。",
         "quote": "（传）取王官，及郊。",
         "note": "三年之报。", "hi": True},
        {"t": "夏", "head": "晋人不出",
         "line": "城门关着，是最硬的回答。",
         "quote": "（传）晋人不出。",
         "note": "不与拼命之师争锋。", "hi": True},
        {"t": "夏", "head": "自茅津济",
         "line": "换一个渡口回家。",
         "quote": "（传）遂自茅津济。",
         "note": "不硬拼，也不空手。", "hi": True},
        {"t": "夏", "head": "封殽尸而还",
         "line": "先收尸，再回国。",
         "quote": "（传）封殽尸而还。",
         "note": "把「败」变成可以交代。", "hi": True},
        {"t": "夏", "head": "遂霸西戎，用孟明也",
         "line": "四个字说尽因果。",
         "quote": "（传）遂霸西戎，用孟明也。",
         "note": "不是天意，是人。", "hi": True},
        {"t": "夏", "head": "举人之周，与人之壹",
         "line": "看人全，信人专。",
         "quote": "（传）君子是以知秦穆公之为君也，举人之周也，与人之壹也。",
         "note": "全篇之题。", "hi": True},
        {"t": "夏", "head": "其不解也，能惧思也",
         "line": "被信的人，还须自己不懈、自己会怕。",
         "quote": "（传）孟明之臣也，其不解也，能惧思也。",
         "note": "怕是谋的开始。", "hi": True},
        {"t": "夏", "head": "其知人也，能举善也",
         "line": "忠的最高形式，是推人。",
         "quote": "（传）子桑之忠也，其知人也，能举善也。",
         "note": "孟明是子桑推的。", "hi": True},
        {"t": "冬", "head": "请改盟，赋《菁菁者莪》",
         "line": "去年辱之，今年补之。",
         "quote": "（传）晋人惧其无礼于公也，请改盟……晋侯飨公，赋《菁菁者莪》。",
         "note": "强国也会修正自己的失礼。", "hi": True},
    ],
}


def build_svg():
    f = Fig("举人之周，与人之壹也", "cj099b-ju-ren-zhi-zhou-yu-ren-zhi-yi")

    f.t(60, 86, "一　战场：断退路与收尸骨", 10.5, LG, "start")
    a = [("济河焚舟", "先断退路"), ("晋人不出", "不开门不应战"),
         ("封殽尸还", "先收尸再庆功"), ("遂霸西戎", "用人换来霸业")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　三评：君、臣、荐者", 10.5, LG, "start")
    b = [("举人之周", "看人看得全"), ("与人之壹", "信人不半途"),
         ("不解·惧思", "不懈且会怕"), ("知人举善", "忠在推人")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　名分与诗：礼的两个面", 10.5, LG, "start")
    c = [("溃与逃", "一字两写法"), ("三诗配三德", "德要有典"),
         ("请改盟", "失过的礼要补"), ("敢不慎仪", "小国的活法")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "采蘩·烝民·文王有声：供事、事君、贻谋——三种德，各有一个出处", 7.4, BR, "start")

    f.concl("举人之周，与人之壹也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj099a",
                     kicker="CJ099　图一 · 故事图",
                     nav='<a href="../ch/cj098.html">← 上一篇</a>｜<a href="../ch/cj099.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
