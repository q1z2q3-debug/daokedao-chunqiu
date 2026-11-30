#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ133 双图：故事图（HTML·刚刚讲和就动手）、义理图（SVG·知难而有备）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公元年：刚刚讲和，就动手",
    "sub": "侥幸、加赋、备守：同一年的三种算盘",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "瑕嘉平戎于王",
         "line": "晋国替周天子和戎人讲和，讲成了。",
         "quote": "（传）元年春，晋侯使瑕嘉平戎于王，单襄公如晋拜成。",
         "note": "和。", "hi": False},
        {"t": "春", "head": "刘康公徼戎",
         "line": "刚讲完和，就想趁人不备打一下。",
         "quote": "（传）刘康公徼戎，将遂伐之。",
         "note": "侥幸。", "hi": True},
        {"t": "春", "head": "背盟不祥，欺大国不义",
         "line": "内史叔服拦住他：神人都不帮你。",
         "quote": "（传）叔服曰：「背盟而欺大国，此必败。背盟不祥，欺大国不义，神人弗助，将何以胜？」",
         "note": "道义即胜负。", "hi": True},
        {"t": "春", "head": "败绩于徐吾氏",
         "line": "三月，王师被茅戎一部打得大败。",
         "quote": "（传）不听，遂伐茅戎。三月癸未，败绩于徐吾氏。",
         "note": "验。", "hi": True},
        {"t": "春", "head": "无冰",
         "line": "《春秋》只记两个字：冬天没有结冰。",
         "quote": "（经）无冰。",
         "note": "记异。", "hi": False},
        {"t": "春", "head": "为齐难故，作丘甲",
         "line": "怕齐国来，就把一甸的兵赋压给一丘。",
         "quote": "（传）为齐难故，作丘甲。",
         "note": "加赋。", "hi": True},
        {"t": "夏", "head": "闻齐将出楚师",
         "line": "听说齐国要请楚国出兵，鲁国先动。",
         "quote": "（传）闻齐将出楚师，夏，盟于赤棘。",
         "note": "买时间。", "hi": True},
        {"t": "秋", "head": "王人来告败",
         "line": "周天子派人来通报那场败仗。",
         "quote": "（传）秋，王人来告败。",
         "note": "告。", "hi": False},
        {"t": "冬", "head": "修赋、缮完、具守备",
         "line": "臧宣叔下三道命令：赋、城、器。",
         "quote": "（传）冬，臧宣叔令修赋、缮完、具守备。",
         "note": "三样。", "hi": True},
        {"t": "冬", "head": "是齐、楚同我也",
         "line": "算清敌人会怎么联手。",
         "quote": "（传）「齐、楚结好，我新与晋盟，晋、楚争盟，齐师必至。虽晋人伐齐，楚必救之，是齐、楚同我也。」",
         "note": "联手。", "hi": True},
        {"t": "冬", "head": "知难而有备，乃可以逞",
         "line": "不求赢，只求过关。",
         "quote": "（传）「知难而有备，乃可以逞。」",
         "note": "断。", "hi": True},
    ],
}


def build_svg():
    f = Fig("侥幸·重赋·备守：一年三算", "cj133b-zhi-nan-er-you-bei")

    f.t(60, 86, "一　徼戎：侥幸是一种败法", 10.5, LG, "start")
    a = [("瑕嘉平戎于王", "和"), ("刘康公徼戎", "乘不备"),
         ("背盟不祥欺大国不义", "道义即胜负"), ("败绩于徐吾氏", "验")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.2, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　作丘甲：害怕的第一个动作", 10.5, LG, "start")
    b = [("为齐难故", "来由"), ("一甸之赋压于一丘", "重敛"),
         ("无冰", "天时记异"), ("盟于赤棘", "买时间")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.6, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　备：赋·城·器", 10.5, LG, "start")
    c = [("修赋", "兵赋"), ("缮完", "城郭"),
         ("具守备", "器用"), ("知难而有备乃可以逞", "断")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：公即位而葬我君宣公；三月作丘甲（讥重赋）；夏臧孙许及晋侯盟于赤棘；秋王师败绩于茅戎而王人来告败；冬十月。算敌人得知「是齐楚同我也」——不看一家，看联手", 5.6, BR, "start")

    f.concl("知难而有备")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj133a",
                     kicker="CJ133　图一 · 故事图",
                     nav='<a href="../ch/cj132.html">← 上一篇</a>｜<a href="../ch/cj133.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
