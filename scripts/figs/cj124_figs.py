#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ124 双图：故事图（HTML·也像你）、义理图（SVG·亦似君）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十年：也像你",
    "sub": "一席酒、一句笑、一支从马房射出的箭",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "归济西之田",
         "line": "齐侯因鲁国顺服，把十年前割走的田还了回来。",
         "quote": "（传）十年春，公如齐。齐侯以我服故，归济西之田。",
         "note": "一笔赂账，十年才结。", "hi": True},
        {"t": "夏", "head": "公如齐奔丧",
         "line": "齐惠公死，鲁公再去齐国。",
         "quote": "（传）夏，齐惠公卒。公如齐奔丧。",
         "note": "一年两度如齐。", "hi": False},
        {"t": "夏", "head": "崔杼有宠，高国逐之",
         "line": "受宠太甚，主人一死，就被两家赶走。",
         "quote": "（传）崔杼有宠于惠公，高、国畏其偪也，公卒而逐之，奔卫。",
         "note": "宠即是罪。", "hi": True},
        {"t": "夏", "head": "书曰崔氏，非其罪也",
         "line": "史书只写其族，不写其名。",
         "quote": "（传）书曰「崔氏」，非其罪也，且告以族，不以名。",
         "note": "史笔的体谅。", "hi": True},
        {"t": "夏", "head": "某氏之守臣某，失守宗庙",
         "line": "出亡的大夫，只报给有往来的国家。",
         "quote": "（传）凡诸侯之大夫违，告于诸侯曰：「某氏之守臣某，失守宗庙，敢告。」所有玉帛之使者则告。",
         "note": "礼有边界。", "hi": True},
        {"t": "夏", "head": "饮酒于夏氏",
         "line": "陈灵公与二臣，在夏家喝酒。",
         "quote": "（传）陈灵公与孔宁、仪行父饮酒于夏氏。",
         "note": "祸从席上起。", "hi": False},
        {"t": "夏", "head": "徵舒似女",
         "line": "国君笑着指向在座人家的儿子。",
         "quote": "（传）公谓行父曰：「徵舒似女。」",
         "note": "递刀。", "hi": True},
        {"t": "夏", "head": "亦似君",
         "line": "臣子端起杯子，笑着回了三个字。",
         "quote": "（传）对曰：「亦似君。」徵舒病之。",
         "note": "回刀，且记账。", "hi": True},
        {"t": "夏", "head": "自其厩射而杀之",
         "line": "国君出门，走到马房门口，一支箭。",
         "quote": "（传）公出，自其厩射而杀之。二子奔楚。",
         "note": "等到了。", "hi": True},
        {"t": "夏", "head": "滕恃晋而不事宋",
         "line": "仗着远的，得罪近的，宋师来伐。",
         "quote": "（传）滕人恃晋而不事宋，六月，宋师伐滕。",
         "note": "靠远失近。", "hi": True},
        {"t": "冬", "head": "逐楚师于颍北，诸侯戍郑",
         "line": "郑一年被两边各打一次。",
         "quote": "（传）楚子伐郑。晋士会救郑，逐楚师于颍北。诸侯之师戍郑。",
         "note": "两头拜，两头打。", "hi": True},
        {"t": "冬", "head": "斫子家之棺，谥之曰灵",
         "line": "人死了，账还在。",
         "quote": "（传）郑人讨幽公之乱，斫子家之棺而逐其族。改葬幽公，谥之曰灵。",
         "note": "死者受刑。", "hi": True},
    ],
}


def build_svg():
    f = Fig("归还·逐出·射杀：一年的三种清算", "cj124b-yi-si-jun")

    f.t(60, 86, "一　归：十年之账", 10.5, LG, "start")
    a = [("以我服故", "齐归济西田"), ("公如齐奔丧", "一年两至"),
         ("崔杼有宠", "高国畏偪"), ("书族不书名", "非其罪也")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.0, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　戏：一句话的刀", 10.5, LG, "start")
    b = [("饮酒于夏氏", "祸从席起"), ("徵舒似女", "君递刀"),
         ("亦似君", "臣回刀"), ("病之而射", "等到马房")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　算：死人也要还账", 10.5, LG, "start")
    c = [("恃晋不事宋", "宋师伐滕"), ("两属郑国", "两边各打"),
         ("斫子家之棺", "逐其族"), ("谥幽公曰灵", "以谥掩丑")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：天王使王季子来聘而刘康公报聘；公孙归父伐邾取绎；大水、饥；齐侯使国佐来聘；郑及楚平而诸侯伐郑取成", 6.0, BR, "start")

    f.concl("亦似君")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj124a",
                     kicker="CJ124　图一 · 故事图",
                     nav='<a href="../ch/cj123.html">← 上一篇</a>｜<a href="../ch/cj124.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
