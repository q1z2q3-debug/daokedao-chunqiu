#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ015 双图：故事图（HTML·一个短年，三把尺）、义理图（SVG·时与名）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公四年：一个短年，三把尺",
    "sub": "经只有两条：一条判时，一条判名；传末再记一次估错",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春王正月", "head": "公狩于郎：周正正月，正是冬猎之时",
         "line": "鲁公在郎地行冬狩。周正正月当夏正十一月，仍属冬；冬猎曰狩，以取禽兽荐宗庙、兼以讲武。",
         "quote": "四年春王正月，公狩于郎。",
         "note": "《尔雅》：春搜、夏苗、秋狝、冬狩。四时之田各有其名，各有其用。"},
        {"t": "春", "head": "传曰：「书，时，礼也」",
         "line": "这是全书第一次明说「礼也」，前此诸篇多为「非礼」。传不明言「打猎合礼」，而言「书记其时」——判的是时间。",
         "quote": "四年春正月，公狩于郎。书，时，礼也。",
         "note": "同一动作，早三个月是躁进，恰在其时才是礼。礼的第一要件不是做什么，是什么时候做。", "hi": True},
        {"t": "夏", "head": "天王使宰渠伯纠来聘",
         "line": "周王派宰官渠伯纠来鲁聘问。聘问是常礼；此条之重不在「来」，在「怎么称他」。",
         "quote": "夏，天王使宰渠伯纠来聘。",
         "note": "王使远来，礼之正；而书法于此悄悄挪了一个字。"},
        {"t": "夏", "head": "父在，故名：书法改称其名",
         "line": "经不称其字，称其名。传释：因其父尚在，他还不够格受那个表示已立门户的尊称。",
         "quote": "夏，周宰渠伯纠来聘。父在，故名。",
         "note": "名与字之间隔着父辈一口气。名分上的提前，往往就是权力上的提前。", "hi": True},
        {"t": "秋", "head": "秦师侵芮，败焉，小之也",
         "line": "秦师侵入芮国，反被芮所败。传只揭败因：轻其小弱。",
         "quote": "秋，秦师侵芮，败焉，小之也。",
         "note": "记败因，不记罪名。《左传》把判断留给读的人。", "hi": True},
        {"t": "冬", "head": "王师、秦师围魏，执芮伯以归",
         "line": "上年芮伯万被母逐出居于魏；本年冬，周王与秦合围魏，执芮伯而回。",
         "quote": "冬，王师、秦师围魏，执芮伯以归。",
         "note": "一年之内，家务变成国事。被母亲赶走的人，成了两国捉走的人。"},
        {"t": "本年", "head": "收束：短年不短",
         "line": "经两条、传四句，无一字议论铺陈。该说的只一句，不该说的一个字不加。",
         "quote": "——",
         "note": "态度最清楚的一年：判而不辩。宋襄之「不重伤」，与此年之「不评罪名」，同一笔法。"},
    ],
}


def build_svg():
    f = Fig("时与名：本年两条经的两个字", "cj015b-shi-yu-ming")

    # 左：时
    f.t(60, 100, "一　时　狩于郎：书，时，礼也", 10.5, LG, "start")
    f.rect(60, 112, 300, 40, stroke=BR, fill="#FCFAF6")
    f.t(76, 138, "先时　躁进（夺农时）", 10, BR, "start")
    f.rect(60, 158, 300, 40, stroke=OCH, fill="#FBF3EC")
    f.t(76, 184, "当时　礼也（冬狩在冬）", 10, OCH, "start")
    f.rect(60, 204, 300, 40, stroke=BR, fill="#FCFAF6")
    f.t(76, 230, "后时　废弛（失其节）", 10, BR, "start")
    f.t(60, 268, "同一动作，时一错，性质全变", 9.5, LG, "start")

    # 右：名
    f.t(400, 100, "二　名　父在，故名", 10.5, LG, "start")
    f.rect(400, 112, 300, 72, stroke=BR, fill="#FCFAF6")
    f.t(416, 138, "父在　→　称名", 11.5, INK, "start")
    f.t(416, 162, "未成尊，名不敢进", 9.5, BR, "start")
    f.rect(400, 190, 300, 72, stroke=BR, fill="#FCFAF6")
    f.t(416, 216, "父没（或已立）→　称字", 11.5, INK, "start")
    f.t(416, 240, "成尊而后得以字称", 9.5, BR, "start")
    f.t(400, 288, "名是位的刻度", 9.5, LG, "start")

    # 三：小之
    f.line(60, 310, 700, 310, BR, 0.6)
    f.t(60, 336, "三　小之也　秦轻芮而败", 10.5, LG, "start")
    f.t(60, 358, "轻敌是判断错误，不是道德错误；但它照样要付代价", 9.5, BR, "start")

    f.t(60, 400, "一判时，一判名——本年两条经合读，是读经的入门法：先问何时，再问何名", 9.5, LG, "start")

    f.concl("时对了才叫礼，名够了才叫尊")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj015a",
                     kicker="CJ015　图一 · 故事图",
                     nav='<a href="../ch/cj014.html">← 上一篇</a>｜<a href="../ch/cj015.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
