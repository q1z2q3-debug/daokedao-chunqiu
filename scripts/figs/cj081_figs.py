#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ081 双图：故事图（HTML·三块铜钟）、义理图（SVG·无以铸兵）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十八年：三块铜钟",
    "sub": "他禁的那一件，才是他真正在意的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "宋襄公以诸侯伐齐",
         "line": "名为定乱，实为图霸。",
         "quote": "（传）十八年春，宋襄公以诸侯伐齐。",
         "note": "旗号真，心思也真。", "hi": True},
        {"t": "春", "head": "三月，齐人杀无亏",
         "line": "靠政变上位的人，最容易被政变拿下。",
         "quote": "（传）三月，齐人杀无亏。",
         "note": "三个月，够用了。", "hi": True},
        {"t": "夏", "head": "郑伯始朝于楚",
         "line": "中原秩序的第一道裂缝。",
         "quote": "（传）郑伯始朝于楚。",
         "note": "「始」字极重。", "hi": True},
        {"t": "夏", "head": "楚子赐之金，既而悔之",
         "line": "给的时候大方，想起来就后悔。",
         "quote": "（传）楚子赐之金，既而悔之。",
         "note": "后悔之后不是收回，是立约。", "hi": True},
        {"t": "夏", "head": "与之盟曰：无以铸兵",
         "line": "一份军备限制条款。",
         "quote": "（传）与之盟曰：无以铸兵。",
         "note": "他禁的是兵器，不是铜。", "hi": True},
        {"t": "夏", "head": "故以铸三钟",
         "line": "把军备变成礼器。",
         "quote": "（传）故以铸三钟。",
         "note": "限制里找出路，也是一种自保。", "hi": True},
        {"t": "夏", "head": "宋败齐师于甗，立孝公而还",
         "line": "这是宋襄公唯一的一次胜。",
         "quote": "（传）夏五月，宋败齐师于甗，立孝公而还。",
         "note": "胜的是内乱的齐师。", "hi": True},
        {"t": "夏", "head": "狄救齐",
         "line": "敌人的敌人，也能当救兵。",
         "quote": "（经）狄救齐。",
         "note": "不愿宋人独占齐。", "hi": True},
        {"t": "秋", "head": "八月，葬齐桓公",
         "line": "死了十个月，才落土。",
         "quote": "（经）秋八月丁亥，葬齐桓公。",
         "note": "霸主的丧礼被推迟了十个月。", "hi": True},
        {"t": "冬", "head": "卫侯以国让父兄子弟及朝众",
         "line": "把君位摆到桌上。",
         "quote": "（传）卫侯以国让父兄子弟及朝众曰：苟能治之，燬请从焉。",
         "note": "让得极干脆。", "hi": True},
        {"t": "冬", "head": "众不可，而后师于訾娄，狄师还",
         "line": "让完才用兵，是真让。",
         "quote": "（传）众不可，而后师于訾娄。狄师还。",
         "note": "姿态比刀更管用。", "hi": True},
        {"t": "冬", "head": "梁伯益其国而不能实，秦取之",
         "line": "地不认名字，认人。",
         "quote": "（传）梁伯益其国而不能实也，命曰新里，秦取之。",
         "note": "拓地不拓人，地替别人看着。", "hi": True},
    ],
}


def build_svg():
    f = Fig("无以铸兵", "cj081b-wu-yi-zhu-bing")

    f.t(60, 86, "一　予与禁：给完就后悔，后悔就立约", 10.5, LG, "start")
    a = [("赐之金", "当时金即铜"), ("既而悔之", "战略警觉"),
         ("无以铸兵", "禁的是兵器")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.0, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　转：在限制之内找出路", 10.5, LG, "start")
    b = [("故以铸三钟", "铸不成兵就铸钟"), ("立孝公而还", "宋争霸的第一步"),
         ("狄救齐", "敌友无常")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 6.9, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　让与虚：谁都在转身", 10.5, LG, "start")
    c = [("苟能治之，燬请从焉", "让位示范"), ("众不可，而后师于訾娄", "让以收人心"),
         ("益其国而不能实", "拓地不拓人"), ("命曰新里，秦取之", "地不认名字")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.1, (OCH if i == 0 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 0 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同样一堆铜：可铸兵，可铸钟；同一年里，宋取齐而误判，卫让国而守成，梁拓地而亡", 7.3, BR, "start")

    f.concl("无以铸兵")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj081a",
                     kicker="CJ081　图一 · 故事图",
                     nav='<a href="../ch/cj080.html">← 上一篇</a>｜<a href="../ch/cj081.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
