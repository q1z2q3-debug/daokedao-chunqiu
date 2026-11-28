#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ002 双图：图一故事图（HTML·七幕）、图二义理图（SVG·省处即判处）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LINE, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公二年：七事一线",
    "sub": "一次会、两次入、一次盟、一桩婚、一场丧、一国伐——都在「修好」二字里",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春·潜", "head": "会戎，辞其盟",
         "line": "公会戎于潜，修惠公之好也；戎请盟，公辞。",
         "quote": "二年春，公会戎于潜，修惠公之好也。戎请盟，公辞。",
         "note": "先会而不盟：不轻诺。辞是节拍，不是拒绝。"},
        {"t": "夏·向", "head": "莒人入向，以姜氏还",
         "line": "莒子娶于向，向姜不安莒而归；莒人入向，把姜氏带回去。",
         "quote": "莒子娶于向，向姜不安莒而归。夏，莒人入向，以姜氏还。",
         "note": "一场军事行动，为的是一个人：入而不居，取了人就退。", "hi": True},
        {"t": "夏·极", "head": "无骇入极，费庈父胜之",
         "line": "司空无骇攻入极国，实际战胜占取的是费庈父。",
         "quote": "司空无骇入极，费庈父胜之。",
         "note": "经只书帅师者，不书胜之者——一功两人，史书只记一名。"},
        {"t": "秋·唐", "head": "公及戎盟于唐",
         "line": "戎再请盟，秋盟于唐，复修戎好。",
         "quote": "戎请盟。秋，盟于唐，复修戎好也。",
         "note": "辞过再盟，盟才有分量。"},
        {"t": "秋·纪", "head": "逆女 · 归纪 · 纪莒盟",
         "line": "九月纪裂繻来逆女；冬十月伯姬归于纪；纪子帛与莒子盟于密，为鲁故。",
         "quote": "九月，纪裂繻来逆女，卿为君逆也。……冬，纪子帛、莒子盟于密，鲁故也。",
         "note": "一桩婚事，牵出三国两次盟：卿为君逆是礼，纪莒盟密是善后。"},
        {"t": "十二月", "head": "夫人子氏薨，不书葬",
         "line": "夫人子氏去世，只书薨，不书葬。",
         "quote": "十有二月乙卯，夫人子氏薨。",
         "note": "有薨无葬：身份未定，丧礼就没有下文。空白即是判决。", "hi": True},
        {"t": "冬·郑卫", "head": "郑人伐卫",
         "line": "郑人伐卫，讨公孙滑之乱。",
         "quote": "郑人伐卫，讨公孙滑之乱也。",
         "note": "上年的余波：共叔段之乱，出了郑国，还在邻国发酵。"},
    ],
}


def build_svg():
    f = Fig("省处即判处", "cj002b-sheng-chu-ji-pan-chu")

    # 栏一：无骇不系氏
    f.rect(56, 96, 440, 54, stroke=BR, fill="#FCFAF6")
    f.t(76, 130, "无骇帅师入极", 18, INK, "start", 2)
    f.line(496, 104, 508, 112, LINE, 0.8)
    f.rect(512, 100, 96, 46, stroke=OCH, fill="none", lw=1.0, dash="4 3")
    f.t(560, 131, "氏", 18, OCH)
    f.t(560, 168, "族未赐", 10, BR)
    f.t(56, 186, "不系氏，不是贬——《左传》至隐公八年始「命以字为展氏」", 10.5, BR, "start")

    # 栏二：夫人不书葬
    f.rect(56, 226, 440, 54, stroke=BR, fill="#FCFAF6")
    f.t(76, 260, "夫人子氏薨", 18, INK, "start", 2)
    f.line(496, 234, 508, 242, LINE, 0.8)
    f.rect(512, 230, 96, 46, stroke=OCH, fill="none", lw=1.0, dash="4 3")
    f.t(560, 261, "葬", 18, OCH)
    f.t(560, 298, "夫人未定", 10, BR)
    f.t(56, 316, "有薨无葬：史家不确认她是谁的夫人，丧礼便无下文", 10.5, BR, "start")

    # 三种「省」
    f.line(56, 336, 704, 336, LINE, 0.7)
    f.t(56, 356, "同一个「省」，三种理由", 11, INK, "start")
    tags = [("制度", "此时本无氏可书"), ("叙事", "不必举其名，称「莒人」"), ("存疑", "不能定其人，遂空其葬")]
    for i, (a, b) in enumerate(tags):
        x = 56 + i * 220
        f.t(x, 384, a, 12, INK, "start", 2)
        f.t(x, 404, b, 10, BR, "start")

    f.concl("省一个字是判断；空一场葬，是承认不知道")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj002a",
                     kicker="CJ002　图一 · 故事图", nav='<a href="../ch/cj001.html">← 上一篇</a>｜<a href="../ch/cj002.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
