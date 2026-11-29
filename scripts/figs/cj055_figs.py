#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ055 双图：故事图（HTML·墙加高的那年）、义理图（SVG·赏/墙/侵）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十六年：墙加高的那年",
    "sub": "内尽则外侮至；墙加高一尺，国土薄一层",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋士蒍为大司空",
         "line": "上年主杀，本年主建——一双手。",
         "quote": "（传）二十六年，春，晋士蒍为大司空。",
         "note": "狠事被一个体面的职位盖住。", "hi": True},
        {"t": "春", "head": "曹杀其大夫",
         "line": "小国内溃，不书名。",
         "quote": "（经）曹杀其大夫。",
         "note": "无传，则只书其事。", "hi": True},
        {"t": "夏", "head": "士蒍城绛",
         "line": "加固国都绛的城墙。",
         "quote": "（传）夏，士蒍城绛。",
         "note": "筑的是墙，也是自己的位置。", "hi": True},
        {"t": "夏", "head": "以深其宫",
         "line": "宫墙加高加深。",
         "quote": "（传）以深其宫。",
         "note": "防外，也防内；谏者难入。", "hi": True},
        {"t": "夏", "head": "公族尽，宫墙深",
         "line": "上三年清空了里面，本年把墙加厚。",
         "quote": "（势）公族尽而君自固。",
         "note": "宫愈深，耳目愈塞。", "hi": True},
        {"t": "秋", "head": "虢人侵晋",
         "line": "不敲钟鼓，不宣而进。",
         "quote": "（传）秋，虢人侵晋。",
         "note": "试其能不能拒。", "hi": True},
        {"t": "冬", "head": "虢人又侵晋",
         "line": "一岁再侵。",
         "quote": "（传）冬，虢人又侵晋。",
         "note": "两次不动，则成常例。", "hi": True},
        {"t": "冬", "head": "侵而非伐",
         "line": "连鼓都不敲，是没把你当需要宣战的国家。",
         "quote": "（凡例）有钟鼓曰伐，无曰侵，轻曰袭。",
         "note": "弱国最怕的不是战，是被当作家常。", "hi": True},
        {"t": "冬", "head": "冬，日有食之",
         "line": "十二月癸亥朔，日食。",
         "quote": "（经）冬，十有二月癸亥，朔，日有食之。",
         "note": "一栏之内：霸者动兵、小国内溃、天示灾异。", "hi": True},
        {"t": "后", "head": "四十年后，晋灭虢",
         "line": "本年两侵，是长线之始。",
         "quote": "（僖五年）晋侯复假道于虞以伐虢。",
         "note": "一时之侵，终成三国之局。", "hi": True},
    ],
}


def build_svg():
    f = Fig("内尽则外侮至", "cj055b-nei-jin-ze-wai-wu")

    f.t(60, 86, "一　赏：狠事换体面职位", 10.5, LG, "start")
    a = [("谮富子", "庄二十三"), ("杀尽群公子", "庄二十五"), ("为大司空", "庄二十六")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 8.2, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　墙：防外，亦防内", 10.5, LG, "start")
    b = [("城绛", "固其国都"), ("以深其宫", "宫墙加深"), ("宫愈深，耳目愈塞", "谏者难入")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 7.8, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 6.8, (OCH if i == 1 else BR))

    f.t(60, 272, "三　侵：一岁两试", 10.5, LG, "start")
    c = [("秋，虢人侵晋", "无钟鼓，不宣而进"), ("冬，又侵晋", "试其敢不敢报"),
         ("公族尽则无屏藩", "外侮随至")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.6, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.8, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "杀→赏→墙→侵：史家越是平静，读者越是心惊；四十年后，晋假道于虞以灭虢，此其长线之始", 7.6, BR, "start")

    f.concl("内尽则外侮至")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj055a",
                     kicker="CJ055　图一 · 故事图",
                     nav='<a href="../ch/cj054.html">← 上一篇</a>｜<a href="../ch/cj055.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
