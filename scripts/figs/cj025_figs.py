#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ025 双图：故事图（HTML·以与椽）、义理图（SVG·阙文、不害、以与椽）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公十四年：以与椽",
    "sub": "一个字写权力，一根椽子写羞辱",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "会于曹，曹人致馈：礼的最小单位",
         "line": "春正月，鲁与郑伯在曹会见。曹人送来饩食，传断四字：礼也。",
         "quote": "十四年春，会于曹。曹人致馈，礼也。",
         "note": "礼之大者，常从最小处开始：一顿饭的供给，是可核的善意。"},
        {"t": "春", "head": "无冰：记异不记赈",
         "line": "春正月而无冰。经书记气候之异，不记其后如何处置。",
         "quote": "无冰。",
         "note": "史笔记异，是为了留下可核的年份，不是为了议论。"},
        {"t": "夏", "head": "夏五：两个字，一个空",
         "line": "经只有「夏五」二字：无月，无事。历代注家皆以为阙文，史官不补。",
         "quote": "夏，五。",
         "note": "不知道该写什么的时候，就不写。传于此不释一字——传书之德，有时就是不补。", "hi": True},
        {"t": "夏", "head": "郑伯使其弟语来盟",
         "line": "郑伯派他的弟弟语来鲁结盟。传作「郑子人来寻盟，且修曹之会」。",
         "quote": "郑伯使其弟语来盟。",
         "note": "经记其事，传释其意：既要重申旧盟，也要续上曹的那次会。"},
        {"t": "秋", "head": "御廪灾；乙亥，尝",
         "line": "八月壬申，储藏祭粮的御廪失火。乙亥，举行尝祭。",
         "quote": "秋八月壬申，御廪灾。乙亥，尝。",
         "note": "四日之内照常行礼。火是真的，礼没有断。"},
        {"t": "秋", "head": "书，不害也",
         "line": "传断：经之所以记下这件事，是表示这场灾不足为害。",
         "quote": "书，不害也。",
         "note": "「不害」不是说火小，是说祭祀未废。灾与礼，两件事。", "hi": True},
        {"t": "冬", "head": "丁巳，齐侯禄父卒",
         "line": "十二月，齐僖公禄父去世。",
         "quote": "冬十有二月丁巳，齐侯禄父卒。",
         "note": "一年之内，齐的旧主谢幕；而齐的兵，正在别人的名下出征。"},
        {"t": "冬", "head": "宋人以四国伐郑：「以」者，能左右之",
         "line": "宋人率领齐、蔡、卫、陈之师伐郑，报在宋地的那一战。",
         "quote": "宋人以齐人、蔡人、卫人、陈人伐郑。",
         "note": "一个「以」字，四国之师皆成其手。经例：以者为主，被以者为从。", "hi": True},
        {"t": "冬", "head": "焚渠门，入及大逵，伐东郊，取牛首",
         "line": "联军焚烧郑都的渠门，攻入城中直抵大道；攻打东郊，夺取牛首。",
         "quote": "焚渠门，入及大逵。伐东郊，取牛首。",
         "note": "门可修，邑可夺，大道可再走一遍。到这里为止，还是可以计算的账。"},
        {"t": "冬", "head": "以大宫之椽归，为卢门之椽",
         "line": "把郑国祖庙的椽子拆回去，做了宋国卢门的椽子。",
         "quote": "以大宫之椽归，为卢门之椽。",
         "note": "拆的是郑的祖庙，装的是宋的城门。同一根木换了位置，性质就变了——这不是抢东西，是把对方的祖先搬到自己门口站着。", "hi": True},
    ],
}


def build_svg():
    f = Fig("以与椽：桓公十四年", "cj025b-yi-yu-chuan")

    f.t(60, 96, "一　一个空：夏五", 10.5, LG, "start")
    f.t(400, 96, "二　一次灾：书，不害也", 10.5, LG, "start")

    f.rect(60, 108, 300, 118, stroke=BR, fill="#FCFAF6")
    f.t(76, 134, "经：夏，五。", 11, INK, "start")
    for i, s in enumerate(["无月，无事——原文只有二字",
                           "注家皆以为阙文，史官不补",
                           "传于此不释一字：不补即德"]):
        f.t(76, 160 + i * 22, s, 8.5, BR, "start")

    f.rect(400, 108, 300, 118, stroke=BR, fill="#FCFAF6")
    f.t(416, 134, "壬申灾 → 乙亥尝", 11, INK, "start")
    for i, s in enumerate(["御廪：藏祭粮之仓，火是真的",
                           "四日之内照常行尝祭",
                           "不害者：不为害于祭祀"]):
        f.t(416, 160 + i * 22, s, 8.5, BR, "start")

    f.t(60, 254, "三　一根椽：从祖庙到城门", 10.5, LG, "start")

    f.rect(60, 268, 190, 66, stroke=BR, fill="#FCFAF6")
    f.t(155, 292, "郑 · 大宫之椽", 10, INK)
    f.t(155, 316, "宗庙之器", 8.5, BR)
    f.arr(258, 301, 500, 301, OCH, 1.4)
    f.t(379, 292, "以大宫之椽归", 8.5, BR)
    f.t(379, 316, "为卢门之椽", 8.5, BR)
    f.rect(510, 268, 190, 66, stroke=OCH, fill="#FBF3EC")
    f.t(605, 292, "宋 · 卢门之椽", 10, OCH)
    f.t(605, 316, "敌国城门", 8.5, BR)

    f.t(60, 362, "地可还，邑可夺；椽一装上别人的门，就再也还不回去", 9, BR, "start")
    f.t(60, 386, "宋「以」四国伐郑：一个「以」字，四国之师皆成其手——能左右之", 9.5, LG, "start")
    f.t(60, 410, "同一年：一处留空（夏五），一处照行（灾后之尝）——该空的空，该行的行", 9, BR, "start")

    f.concl("能左右之谓之「以」，不可复得谓之辱")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj025a",
                     kicker="CJ025　图一 · 故事图",
                     nav='<a href="../ch/cj024.html">← 上一篇</a>｜<a href="../ch/cj025.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
