#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ036 双图：故事图（HTML·夜明与齐志）、义理图（SVG·三记各归其位）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公七年：夜明与齐志",
    "sub": "天失常，地失收，人会失礼——史官只记，不判",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "夫人姜氏会齐侯于防",
         "line": "防是鲁地。经书「夫人姜氏会齐侯」，句式上夫人为主。",
         "quote": "（经）七年春，夫人姜氏会齐侯于防。",
         "note": "会必有主客：谁先说，谁主动——经不写。", "hi": True},
        {"t": "春", "head": "传补三字：齐志也",
         "line": "「齐志也」——这是齐侯的意思，不是夫人自己要去的。",
         "quote": "（传）七年春，文姜会齐侯于防，齐志也。",
         "note": "三字定责，不为之讳，也不为之加重。", "hi": True},
        {"t": "夏", "head": "四月辛卯，夜，恒星不见",
         "line": "常见的、不动的星，入夜全看不见了。",
         "quote": "（经）夏四月辛卯，夜，恒星不见。",
         "note": "记日必书干支：异必系日。", "hi": True},
        {"t": "夏", "head": "传曰：夜明也",
         "line": "不是星亡，是夜亮得像白天——天光把星压住了。",
         "quote": "（传）恒星不见，夜明也。",
         "note": "先给物理，后给意义。一句不多说。"},
        {"t": "夏", "head": "夜中，星陨如雨",
         "line": "半夜，星落下来，像下雨一样。",
         "quote": "（经）夜中，星陨如雨。",
         "note": "史官不知道它叫什么，只写它像什么。", "hi": True},
        {"t": "夏", "head": "传曰：与雨偕也",
         "line": "星落，同时下雨——是两件事，恰在同一夜。",
         "quote": "（传）星陨如雨，与雨偕也。",
         "note": "「如」可读「而」：星落而且雨。分辨，即是忠实。"},
        {"t": "秋", "head": "大水。无麦、苗",
         "line": "水出非常，麦已熟而被没，苗初生而被没。",
         "quote": "（经）秋，大水。（经）无麦、苗。",
         "note": "一灾伤两季之物，故分书麦与苗。", "hi": True},
        {"t": "秋", "head": "传曰：不害嘉谷也",
         "line": "嘉谷是秋成的黍稷——麦苗虽无，全年口粮未伤。",
         "quote": "（传）秋，无麦苗，不害嘉谷也。",
         "note": "记灾，不夸灾。后世报灾多誇其重，此处偏往下写一句。", "hi": True},
        {"t": "冬", "head": "夫人姜氏会齐侯于穀",
         "line": "穀是齐地。这一回，会的地方已不在鲁境。",
         "quote": "（经）冬，夫人姜氏会齐侯于穀。",
         "note": "防在鲁，穀在齐：在鲁犹可委为齐来，在齐则无可委。", "hi": True},
        {"t": "冬", "head": "传于此不释",
         "line": "春已释「齐志」，冬同例，不再释。",
         "quote": "（传无释）",
         "note": "省略不是遗漏，是承认体例已立。前释后从简。"},
        {"t": "岁", "head": "一年四笔：两笔天，两笔人",
         "line": "天失常、地失收、人失礼——各归其位，不并作一句「天谴」。",
         "quote": "（史法）记异记其实，记灾记其度，记人记其志。",
         "note": "史家的克制，恰是史家最强的地方：他不替天说话。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三记各归其位：天·地·人", "cj036b-ye-ming-yu-qi-zhi")

    f.t(60, 90, "一　本年四笔，分属天·地·人", 10.5, LG, "start")
    cols = [
        (60, "天", [("恒星不见", "夜明也", "不是星亡，是天太亮"),
                    ("星陨如雨", "与雨偕也", "星自落，雨自下")]),
        (282, "地", [("大水·无麦苗", "不害嘉谷也", "灾在水上，不在仓里")]),
        (504, "人", [("防之会", "齐志也", "谁想要，写明"),
                     ("穀之会", "不释", "体例已立，不再释")]),
    ]
    for x, lab, cells in cols:
        for i, (h, n, s) in enumerate(cells):
            y = 108 + i * 86
            f.rect(x, y, 196, 80, stroke=BR, fill="#FCFAF6")
            f.t(x + 98, y + 26, h, 9.6, INK)
            f.t(x + 98, y + 50, n, 8.2, BR)
            f.t(x + 98, y + 71, s, 7.8, BR)

    f.t(60, 300, "二　四释一不释", 10.5, LG, "start")
    cells2 = [("齐志", "记其志"), ("夜明", "记其实"), ("与雨偕", "辨两事"),
              ("不害嘉谷", "定其度"), ("（不释）", "从简")]
    for i, (h, n) in enumerate(cells2):
        x = 60 + i * 130
        f.rect(x, 310, 118, 58, stroke=BR, fill="#FCFAF6")
        f.t(x + 59, 336, h, 9, INK)
        f.t(x + 59, 358, n, 8, BR)

    f.rect(60, 380, 640, 34, stroke=OCH, fill="#FBF3EC")
    f.t(76, 402, "史家不替天说话：记其状（夜明）· 定其度（嘉谷）· 标其志（齐志）", 9, OCH, "start")

    f.concl("天不掩其异，笔不掩其志")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj036a",
                     kicker="CJ036　图一 · 故事图",
                     nav='<a href="../ch/cj035.html">← 上一篇</a>｜<a href="../ch/cj036.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
