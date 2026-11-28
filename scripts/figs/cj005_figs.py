#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ005 双图：故事图（HTML·一件鱼与三条度）、义理图（SVG·轨与物）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公五年：一件鱼与三条度",
    "sub": "君之度、兵之度、礼数之度——同一年里，三次「越格」与三次「知止」",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "臧僖伯谏：君将纳民于轨物",
         "line": "公将如棠观鱼。僖伯曰：物不足以讲大事、材不足以备器用，则君不举；不轨不物，谓之乱政。",
         "quote": "凡物不足以讲大事，其材不足以备器用，则君不举焉。君，将纳民于轨、物者也……不轨不物，谓之乱政。",
         "note": "此篇的总纲：君职的定义，就是一串可验的刻度。", "hi": True},
        {"t": "春", "head": "「吾将略地焉」：换名不改行",
         "line": "公以略地为辞，遂往，陈鱼而观之；僖伯称疾不从。经书「公矢鱼于棠」，非礼也，且言远地也。",
         "quote": "公曰：「吾将略地焉。」遂往，陈鱼而观之，僖伯称疾不从。书曰「公矢鱼于棠」，非礼也，且言远地也。",
         "note": "两责并下：一责不轨不物，一责越境。名可改，事不可掩。", "hi": True},
        {"t": "春", "head": "曲沃伐翼，王助之，翼侯奔随",
         "line": "曲沃庄伯以郑人、邢人伐翼，王使尹氏、武氏助之；翼侯奔随。",
         "quote": "曲沃庄伯以郑人、邢人伐翼，王使尹氏、武氏助之。翼侯奔随。",
         "note": "晋之乱始：一支旁庶，借王师以伐宗国。"},
        {"t": "夏", "head": "缓葬卫桓公",
         "line": "诸侯五月而葬；卫乱，故缓。",
         "quote": "夏，葬卫桓公。卫乱，是以缓。",
         "note": "上年弑君之乱的余波：连葬礼的日程都被打乱。"},
        {"t": "六月", "head": "北制之败：不备不虞，不可以师",
         "line": "郑侵卫牧报东门之役；卫以燕师伐郑，郑潜军于后，燕人不虞制人，败于北制。",
         "quote": "燕人畏郑三军，而不虞制人。六月，郑二公子以制人败燕师于北制。君子曰：「不备不虞，不可以师。」",
         "note": "防备总跟着看得见的敌人走，败在看不见的那一路。", "hi": True},
        {"t": "秋", "head": "卫师入郕",
         "line": "卫乱之时郕人侵卫，故卫师入郕。",
         "quote": "卫之乱也，郕人侵卫，故卫师入郕。",
         "note": "乱一起，邻国便来量你的深浅。"},
        {"t": "九月", "head": "考仲子之宫，初献六羽",
         "line": "仲子之宫落成，将万舞。公问羽数，众仲曰天子八、诸侯六、大夫四、士二，故自八以下；公从之，始用六佾。",
         "quote": "对曰：「天子用八，诸侯用六，大夫四，士二。夫舞，所以节八音而行八风，故自八以下。」公从之。于是初献六羽，始用六佾也。",
         "note": "同年第三次「度」：这一次是往下减，减得对。", "hi": True},
        {"t": "冬", "head": "怒止救宋 · 僖伯卒而葬加一等",
         "line": "郑入宋郛，公将救之，问「师何及」，使者曰「未及国」，公怒乃止。十二月僖伯卒，公曰「叔父有憾于寡人，寡人弗敢忘」，葬之加一等。宋围长葛。",
         "quote": "公怒，乃止……冬十二月，臧僖伯卒。公曰：「叔父有憾于寡人，寡人弗敢忘。」葬之加一等。",
         "note": "一言废一义，一礼补一谏：此年的收束，两笔都冷。"},
    ],
}


def build_svg():
    f = Fig("轨与物：一件鱼的判决", "cj005b-gui-yu-wu")

    # 一、经句
    f.rect(150, 92, 460, 46, stroke=BR, fill="#FCFAF6")
    f.t(380, 122, "公　矢鱼于棠", 20, INK, "middle")
    f.t(60, 122, "君之一举", 10.5, LG, "start")
    f.arr(380, 142, 380, 178, BR, 0.9)
    f.t(392, 164, "以二尺度之", 9.5, LG, "start")

    # 二、两条判定
    f.rect(60, 182, 300, 82, stroke=BR, fill="#FCFAF6")
    f.t(80, 210, "轨", 15, INK, "start")
    f.t(104, 210, "讲事以度轨量", 11, INK, "start")
    f.t(80, 234, "不足以讲大事者", 10.5, BR, "start")
    f.t(80, 250, "君不举焉", 10.5, BR, "start")

    f.rect(400, 182, 300, 82, stroke=BR, fill="#FCFAF6")
    f.t(420, 210, "物", 15, INK, "start")
    f.t(444, 210, "取材以章物采", 11, INK, "start")
    f.t(420, 234, "肉不登于俎", 10.5, BR, "start")
    f.t(420, 250, "材不登于器　则君不射", 10.5, BR, "start")

    f.arr(210, 266, 300, 300, BR, 0.9)
    f.arr(550, 266, 460, 300, BR, 0.9)

    # 三、判决
    f.rect(230, 302, 300, 56, stroke=OCH, fill="#FBF3EC")
    f.t(380, 337, "不轨不物，谓之乱政", 15, OCH, "middle")

    # 四、两枚印
    for x, w1, w2, cap in ((186, "非", "礼", "不轨不物"), (382, "远", "地", "出疆而观")):
        f.rect(x, 380, 48, 34, stroke=OCH)
        f.t(x + 24, 403, w1 + w2, 13, OCH, "middle")
        f.t(x + 58, 402, cap, 9.5, LG, "start")

    f.concl("乱政不必大：一件不入格的物就够了")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj005a",
                     kicker="CJ005　图一 · 故事图",
                     nav='<a href="../ch/cj004.html">← 上一篇</a>｜<a href="../ch/cj005.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
