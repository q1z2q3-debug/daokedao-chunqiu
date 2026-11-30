#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ119 双图：故事图（HTML·被留在齐国的那一年）、义理图（SVG·书，过也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公五年：被留在齐国的那一年",
    "sub": "一句话留住一位国君，三个字记下一桩过错",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公如齐",
         "line": "春天，鲁侯到齐国去，像往年一样。",
         "quote": "（经）五年春，公如齐。",
         "note": "寻常的一次出访。", "hi": False},
        {"t": "春", "head": "高固使齐侯止公",
         "line": "齐大夫高固请齐侯，把鲁侯留下来。",
         "quote": "（传）五年春，公如齐，高固使齐侯止公，请叔姬焉。",
         "note": "一国之君，成了一件聘礼的抵押。", "hi": True},
        {"t": "夏", "head": "书，过也",
         "line": "夏天鲁侯终于回来，史书记下这一笔。",
         "quote": "（传）夏，公至自齐，书，过也。杜注：「公既见止，连婚于邻国之臣。」",
         "note": "记下来，就是因为错了。", "hi": True},
        {"t": "秋", "head": "齐高固来逆叔姬",
         "line": "九月，高固亲自到鲁国来迎亲。",
         "quote": "（经）秋九月，齐高固来逆叔姬。",
         "note": "书名，即是贬。", "hi": True},
        {"t": "秋", "head": "自为也，卿自逆也",
         "line": "按礼当遣使，他却为自己来了。",
         "quote": "（传）秋九月，齐高固来逆女，自为也。故书曰：「逆叔姬。」卿自逆也。",
         "note": "为私而越公。", "hi": True},
        {"t": "冬", "head": "来，反马也",
         "line": "冬天二人又来一趟，为的是还马。",
         "quote": "（传）冬，来，反马也。",
         "note": "礼之末节，史亦不遗。", "hi": True},
        {"t": "秋", "head": "叔孙得臣卒",
         "line": "鲁国老臣死了一年，史书只五个字。",
         "quote": "（经）叔孙得臣卒。",
         "note": "史笔有轻重。", "hi": False},
        {"t": "冬", "head": "楚子伐郑，陈及楚平",
         "line": "南边的棋，又落一子。",
         "quote": "（传）楚子伐郑，陈及楚平。",
         "note": "小国讲和，即是选边。", "hi": False},
        {"t": "冬", "head": "晋荀林父救郑，伐陈",
         "line": "晋国出兵救郑，顺手伐陈。",
         "quote": "（传）晋荀林父救郑，伐陈。",
         "note": "南北对落。", "hi": True},
    ],
}


def build_svg():
    f = Fig("见止·卿自逆·反马：一年的三段礼", "cj119b-shu-guo-ye")

    f.t(60, 86, "一　见止：一句话留住国君", 10.5, LG, "start")
    a = [("公如齐", "寻常出访"), ("齐侯止公", "高固使之"),
         ("请叔姬", "私事用国"), ("公至自齐", "书，过也")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.2, (OCH if i == 3 else BR))

    f.t(60, 178, "二　自逆：卿为私而越公", 10.5, LG, "start")
    b = [("来逆叔姬", "九月之书"), ("自为也", "为己娶"),
         ("书其名", "高固来逆"), ("卿自逆", "礼之降格")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.2, INK)
        f.t(x + 71, 238, n, 6.2, BR)

    f.t(60, 272, "三　反马：礼之末节", 10.5, LG, "start")
    c = [("及子叔姬来", "冬月再至"), ("反马也", "留车还马"),
         ("三月之期", "婚成而反"), ("末节不遗", "史笔之细")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.0, INK)
        f.t(x + 71, 332, n, 5.8, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：叔孙得臣卒，一书而无传；楚子伐郑而陈及楚平；晋荀林父救郑、伐陈——南北各落一子", 6.6, BR, "start")

    f.concl("书，过也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj119a",
                     kicker="CJ119　图一 · 故事图",
                     nav='<a href="../ch/cj118.html">← 上一篇</a>｜<a href="../ch/cj119.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
