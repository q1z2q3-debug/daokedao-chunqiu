#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ031 双图：故事图（HTML·书奸也）、义理图（SVG·阙与书的对子）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二年：书，奸也",
    "sub": "全书传文最短的一篇，只有四个字",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "葬陈庄公：常笔",
         "line": "春二月，葬陈庄公。陈侯林上年卒，本年葬，诸侯五月而葬。",
         "quote": "二年春王二月，葬陈庄公。",
         "note": "五条经里，这一条是常笔——常笔不评。"},
        {"t": "夏", "head": "公子庆父帅师伐于余丘",
         "line": "夏，公子庆父率师伐邾国之余丘。",
         "quote": "夏，公子庆父帅师伐于余丘。",
         "note": "兵权从国君手里挪到公子手里，是一个「帅」字完成的。三桓之萌。", "hi": True},
        {"t": "夏", "head": "公羊问：曷为不系乎邾娄？国之也",
         "line": "《公羊》问：何以不书「邾余丘」？答：把它当作国来书。",
         "quote": "「余丘者何？邾娄之邑也。曷为不系乎邾娄？国之也。」",
         "note": "三传的「问—答」体，正是书法的自我解释。"},
        {"t": "秋", "head": "齐王姬卒：外夫人不卒，此何以卒",
         "line": "秋七月，嫁于齐的周王姬死。《公羊》问：外国夫人不书卒，何以书？答：因为鲁主婚，故录。",
         "quote": "秋七月，齐王姬卒。「录焉尔，我主之也。」",
         "note": "上年「王姬归于齐」，本年「齐王姬卒」——一条人命，隔年而已。"},
        {"t": "冬", "head": "夫人姜氏会齐侯于禚",
         "line": "冬十二月，夫人姜氏与齐侯在禚地相会。禚，齐地。",
         "quote": "冬十有二月，夫人姜氏会齐侯于禚。",
         "note": "妇人无外事。书「会」，是以本不属于她的礼书之。", "hi": True},
        {"t": "冬", "head": "传只一句：书，奸也",
         "line": "传只说一句：经之所以书此事，是为了著明其奸。",
         "quote": "传曰：夫人姜氏会齐侯于禚。书，奸也。",
         "note": "四字。书是动作，奸是判词，也是定案。", "hi": True},
        {"t": "论", "head": "为什么只释这一条",
         "line": "本年经五条，传只释一条。其余四条是常笔（葬、卒、伐），只有这一条是变笔。",
         "quote": "（史法）常笔不评，变笔必判。",
         "note": "史官对变笔才下判词——取舍本身就是判断。"},
        {"t": "论", "head": "上年去姓，本年复称：姜氏",
         "line": "上年「不称姜氏」是断亲；本年书「姜氏」是正名以定罪。",
         "quote": "（对读）元年「不称姜氏，绝不为亲」／二年「夫人姜氏会齐侯」。",
         "note": "若本年仍不称姓，所书只是一个「夫人」在会齐侯——罪无所归。", "hi": True},
        {"t": "论", "head": "阙与书：两把刀",
         "line": "上年以「不写」定罪，本年以「写」定罪。",
         "quote": "（合观）元年：不称即位、不称姜氏。二年：书，奸也。",
         "note": "留白的那把，读者要自己看出空白；落笔的那把，史官直接告诉你为什么写。", "hi": True},
        {"t": "冬", "head": "乙酉，宋公冯卒",
         "line": "乙酉，宋庄公卒。常笔。",
         "quote": "乙酉，宋公冯卒。",
         "note": "本年经末一条，又是一记常笔——与第一条遥相呼应。"},
    ],
}


def build_svg():
    f = Fig("阙与书：一支笔的两把刀", "cj031b-que-yu-shu")

    f.t(60, 96, "一　两篇相接，一副对子", 10.5, LG, "start")
    f.rect(60, 108, 300, 96, stroke=BR, fill="#FCFAF6")
    f.t(76, 136, "元年：阙", 9.5, INK, "start")
    f.t(76, 162, "不称即位　·　不称姜氏", 8.5, BR, "start")
    f.t(76, 186, "以「不写」存礼", 8.5, BR, "start")

    f.rect(400, 108, 300, 96, stroke=BR, fill="#FBF3EC")
    f.t(416, 136, "二年：书", 9.5, OCH, "start")
    f.t(416, 162, "夫人姜氏会齐侯于禚", 8.5, BR, "start")
    f.t(416, 186, "以「写」定罪：书，奸也", 8.5, BR, "start")

    f.t(60, 232, "二　四字的三个成分", 10.5, LG, "start")
    trio = [("书", "动作：我特意写这一条"), ("奸", "判词：非礼之交的正式罪名"), ("也", "定案：不留余地")]
    for i, (h, n) in enumerate(trio):
        x = 60 + i * 212
        f.rect(x, 244, 196, 74, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 272, h, 13, INK)
        f.t(x + 98, 300, n, 8, BR)

    f.t(60, 344, "三　同年的两条参照：书与不书，皆有其故", 10.5, LG, "start")
    f.rect(60, 354, 640, 34, stroke=BR, fill="#FCFAF6")
    f.t(76, 376, "「曷为不系乎邾娄？国之也」　／　「外夫人不卒，此何以卒？录焉尔，我主之也」", 8.5, INK, "start")

    f.t(60, 412, "去姓断亲，复姓定罪——笔随事转，不随人转", 9, BR, "start")

    f.concl("阙者存礼，书者定罪")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj031a",
                     kicker="CJ031　图一 · 故事图",
                     nav='<a href="../ch/cj030.html">← 上一篇</a>｜<a href="../ch/cj031.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
