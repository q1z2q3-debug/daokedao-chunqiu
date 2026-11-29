#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ067 双图：故事图（HTML·一座山一条江）、义理图（SVG·德与力）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公四年：一座山，一条江",
    "sub": "外面一盟，里面一缢",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "八国之师侵蔡，蔡溃",
         "line": "伐楚之由，起于蔡姬一事。",
         "quote": "（经）公会齐侯、宋公、陈侯、卫侯、郑伯、许男、曹伯侵蔡。蔡溃。",
         "note": "上年的晃船，今年的兵。", "hi": True},
        {"t": "春", "head": "遂伐楚，次于陉",
         "line": "先驻下，再开口。",
         "quote": "（经）遂伐楚，次于陉。",
         "note": "驻，是给谈判留位置。", "hi": True},
        {"t": "春", "head": "风马牛不相及",
         "line": "楚使之问，端而不卑。",
         "quote": "（传）君处北海，寡人处南海，唯是风马牛不相及也。",
         "note": "责问之辞。", "hi": True},
        {"t": "春", "head": "五侯九伯，女实征之",
         "line": "管仲先举「授权文书」。",
         "quote": "（传）昔召康公命我先君大公曰：五侯九伯，女实征之。",
         "note": "先正名，后动兵。", "hi": True},
        {"t": "春", "head": "包茅不入／昭王不复",
         "line": "一实罪，一旧痛。",
         "quote": "（传）尔贡包茅不入……昭王南征而不复，寡人是问。",
         "note": "实者以收，虚者以压。", "hi": True},
        {"t": "春", "head": "贡不入寡君之罪；问诸水滨",
         "line": "认一件，推一件。",
         "quote": "（传）贡之不入，寡君之罪也……昭王之不复，君其问诸水滨。",
         "note": "弱势方最经济的应对。", "hi": True},
        {"t": "夏", "head": "屈完如师，师退次于召陵",
         "line": "楚使一来，齐师即退。",
         "quote": "（传）楚子使屈完如师。师退，次于召陵。",
         "note": "把战场换成会场。", "hi": True},
        {"t": "夏", "head": "陈诸侯之师，与之乘而观",
         "line": "示威之作派，尽在一个「观」。",
         "quote": "（传）齐侯陈诸侯之师，与屈完乘而观之。",
         "note": "让人看，胜过让人听。", "hi": True},
        {"t": "夏", "head": "以此众战，谁能御之",
         "line": "以力相夸，语极直。",
         "quote": "（传）以此众战，谁能御之？以此攻城，何城不克？",
         "note": "强者最容易失言。", "hi": True},
        {"t": "夏", "head": "以德绥诸侯／方城为城，汉水为池",
         "line": "一句顶一军。",
         "quote": "（传）君若以德绥诸侯，谁敢不服……虽众，无所用之。",
         "note": "力之所穷，德之所起。", "hi": True},
        {"t": "夏", "head": "屈完及诸侯盟；辕涛涂见执",
         "line": "献策的被执，反告的得城。",
         "quote": "（传）屈完及诸侯盟……齐侯说，与之虎牢。执辕涛涂。",
         "note": "霸主爱「对我有利」的话。", "hi": True},
        {"t": "冬", "head": "卜不吉而筮吉；太子缢于新城",
         "line": "外面以盟收场，里面以缢收场。",
         "quote": "（传）卜之，不吉；筮之，吉。公曰：从筮……十二月戊申，缢于新城。",
         "note": "挑答案的人，早已知道答案。", "hi": True},
    ],
}


def build_svg():
    f = Fig("方城为城，汉水为池", "cj067b-fang-cheng-han-shui")

    f.t(60, 86, "一　名：先讲「凭什么」，兵才动", 10.5, LG, "start")
    a = [("五侯九伯，女实征之", "授权"), ("包茅不入", "可补之实罪"),
         ("昭王南征不复", "不可问之旧痛")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, (6.9 if i == 2 else 7.2), INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　对：以德与以力", 10.5, LG, "start")
    b = [("以此众战，谁能御之", "以力相夸"), ("以德绥诸侯，谁敢不服", "以德相待"),
         ("方城为城，汉水为池", "山川即城郭"), ("虽众，无所用之", "力之天花板")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.6, (OCH if i == 1 else INK))
        f.t(x + 71, 238, n, 6.6, (OCH if i == 1 else BR))

    f.t(60, 272, "三　乱：择吉、谗言、缢死", 10.5, LG, "start")
    c = [("卜不吉而筮吉", "从其所欲"), ("毒胙而诬太子", "谗言之价"),
         ("被此名以出，人谁纳我", "以死全名")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, (6.9 if i == 2 else 7.2), (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 7.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "盟者两存，谗者一尽：礼能止兵，谗能杀人——力能压一时，德能压很久", 7.8, BR, "start")

    f.concl("君若以德绥诸侯，谁敢不服")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj067a",
                     kicker="CJ067　图一 · 故事图",
                     nav='<a href="../ch/cj066.html">← 上一篇</a>｜<a href="../ch/cj067.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
