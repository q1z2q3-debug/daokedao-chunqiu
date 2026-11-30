#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ080 双图：故事图（HTML·没有人收殓的那六十七天）、义理图（SVG·五公子皆求立）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十七年：没有人收殓的那六十七天",
    "sub": "强人最难安排的，是身后",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐人为徐伐英氏，以报娄林之役",
         "line": "兑现的是报仇，不是救活。",
         "quote": "（传）十七年春，齐人为徐伐英氏，以报娄林之役也。",
         "note": "霸权的余力还在。", "hi": True},
        {"t": "夏", "head": "晋大子圉为质于秦，秦归河东而妻之",
         "line": "一场败仗的账，用婚姻结。",
         "quote": "（传）夏，晋大子圉为质于秦，秦归河东而妻之。",
         "note": "地还，婚成，太子入质。", "hi": True},
        {"t": "夏", "head": "男为人臣，女为人妾",
         "line": "孩子还没生，命已写好。",
         "quote": "（传）卜招父与其子卜之……招曰：然。男为人臣，女为人妾。",
         "note": "用名字把命记住。", "hi": True},
        {"t": "夏", "head": "故名男曰圉，女曰妾",
         "line": "名字是父亲给的判决。",
         "quote": "（传）故名男曰圉，女曰妾。",
         "note": "名字定了命，命又应了名字。", "hi": True},
        {"t": "夏", "head": "师灭项；齐人以为讨，而止公",
         "line": "霸主扣霸主之下的国君。",
         "quote": "（传）师灭项。淮之会，公有诸侯之事未归而取项。齐人以为讨，而止公。",
         "note": "罚得毫不客气。", "hi": True},
        {"t": "秋", "head": "声姜以公故，会齐侯于卞",
         "line": "夫人出面，为夫解围。",
         "quote": "（传）秋，声姜以公故，会齐侯于卞。九月，公至。",
         "note": "不是干政，是办事。", "hi": True},
        {"t": "秋", "head": "书曰至自会……且讳之也",
         "line": "史官替他遮一句。",
         "quote": "（传）书曰至自会，犹有诸侯之事焉，且讳之也。",
         "note": "遮一句，也是记录。", "hi": True},
        {"t": "秋", "head": "齐侯之夫人三，皆无子",
         "line": "这是后面一切乱子的根。",
         "quote": "（传）齐侯之夫人三：王姬、徐嬴、蔡姬，皆无子。",
         "note": "三正夫人，一个儿子也没有。", "hi": True},
        {"t": "秋", "head": "内嬖如夫人者六人",
         "line": "六个「如夫人」，六份继承权。",
         "quote": "（传）齐侯好内，多内宠，内嬖如夫人者六人。",
         "note": "「如」字是制度漏洞。", "hi": True},
        {"t": "秋", "head": "属孝公于宋襄公；公许之立武孟",
         "line": "一张嘴，许了两个人。",
         "quote": "（传）公与管仲属孝公于宋襄公，以为大子……公许之立武孟。",
         "note": "口头许诺是最廉价的祸根。", "hi": True},
        {"t": "冬", "head": "五公子皆求立；易牙因内宠以杀群吏",
         "line": "先杀管事的人，再立自己的人。",
         "quote": "（传）管仲卒，五公子皆求立。冬十月乙亥，齐桓公卒。易牙入，与寺人貂因内宠以杀群吏，而立公子无亏。",
         "note": "乱从厨房起，厨房通朝堂。", "hi": True},
        {"t": "冬", "head": "十二月乙亥赴，辛巳夜殡",
         "line": "六十七天，没人管。",
         "quote": "（传）孝公奔宋。十二月乙亥赴，辛巳夜殡。",
         "note": "一个霸主的丧礼，被儿子的刀推迟。", "hi": True},
    ],
}


def build_svg():
    f = Fig("五公子皆求立", "cj080b-wu-gongzi-jie-qiu-li")

    f.t(60, 86, "一　宠：三位夫人无子，六位如夫人有子", 10.5, LG, "start")
    a = [("王姬、徐嬴、蔡姬，皆无子", "病根在此"), ("内嬖如夫人者六人", "六份继承权"),
         ("公许之立武孟", "一句诺，两个太子")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, (6.3 if i == 0 else 6.8), (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　乱：五个皆求立，没有一个让", 10.5, LG, "start")
    b = [("管仲卒", "无人正其家"), ("易牙、寺人貂因内宠杀群吏", "厨房通朝堂"),
         ("立公子无亏，孝公奔宋", "政变上位")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 6.6, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　殡：一个霸主的丧礼被推迟了六十七天", 10.5, LG, "start")
    c = [("十月乙亥，桓公卒", "死在争位的当月"), ("十二月乙亥赴", "两月才发讣"),
         ("辛巳夜殡", "夜里入殓"), ("六十七日", "尸不入棺")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "齐桓九合诸侯四十年，死后第一件事是儿子抢位，第二件事是尸身不入棺：霸业的尽头在自家", 7.2, BR, "start")

    f.concl("五公子皆求立")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj080a",
                     kicker="CJ080　图一 · 故事图",
                     nav='<a href="../ch/cj079.html">← 上一篇</a>｜<a href="../ch/cj080.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
