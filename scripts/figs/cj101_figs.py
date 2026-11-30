#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ101 双图：故事图（HTML·走到半路他回去了）、义理图（SVG·华而不实怨之所聚）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公五年：走到半路，他回去了",
    "sub": "只看半路，就能看出一个人是什么做的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "王使荣叔归含，且赗",
         "line": "天子为一位诸侯夫人致礼。",
         "quote": "（传）五年春，王使荣叔来含且赗，召昭公来会葬，礼也。",
         "note": "诸侯夫人之丧，也有定制。", "hi": True},
        {"t": "夏", "head": "鄀叛楚即秦，又贰于楚",
         "line": "投了秦，又通楚。",
         "quote": "（传）初，鄀叛楚即秦，又贰于楚。夏，秦人入鄀。",
         "note": "反复的小国，最先亡。", "hi": True},
        {"t": "秋", "head": "楚灭六，又灭蓼",
         "line": "两个小国，一年之内没了。",
         "quote": "（传）六人叛楚即东夷。秋，楚成大心、仲归帅师灭六。冬，楚子燮灭蓼。",
         "note": "换依靠，换不出活路。", "hi": True},
        {"t": "秋", "head": "皋陶、庭坚不祀忽诸",
         "line": "亡国的第一件事，是没人再祭他。",
         "quote": "（传）臧文仲闻六与蓼灭，曰：「皋陶、庭坚不祀忽诸。」",
         "note": "亡国先亡祀。", "hi": True},
        {"t": "秋", "head": "德之不建，民之无援",
         "line": "德不立，人就没有依靠。",
         "quote": "（传）「德之不建，民之无援，哀哉！」",
         "note": "《左传》论亡国的常用判词。", "hi": True},
        {"t": "冬", "head": "阳处父聘于卫，反过宁",
         "line": "一位使臣，回程路过一个驿馆。",
         "quote": "（传）晋阳处父聘于卫，反过宁。",
         "note": "宁嬴在这里遇见他。", "hi": True},
        {"t": "冬", "head": "宁嬴从之",
         "line": "驿馆的主人，决定跟着他。",
         "quote": "（传）宁嬴从之。",
         "note": "想投到门下去。", "hi": True},
        {"t": "冬", "head": "及温而还",
         "line": "走到温山，掉头回家。",
         "quote": "（传）及温而还。其妻问之。",
         "note": "半路足以见性。", "hi": True},
        {"t": "冬", "head": "以刚",
         "line": "两个字，判一个人。",
         "quote": "（传）嬴曰：「以刚。」",
         "note": "不是听他说了什么。", "hi": True},
        {"t": "冬", "head": "沉渐刚克，高明柔克",
         "line": "柔的人用刚立，刚的人用柔化。",
         "quote": "（传）《商书》曰：「沉渐刚克，高明柔克。」夫子壹之，其不没乎。",
         "note": "德要两副手，他只有一副。", "hi": True},
        {"t": "冬", "head": "天为刚德，犹不干时",
         "line": "最刚的东西，最守节律。",
         "quote": "（传）「天为刚德，犹不干时，况在人乎？」",
         "note": "天都不敢违节气。", "hi": True},
        {"t": "冬", "head": "华而不实，怨之所聚也",
         "line": "花开得好看，不结果。",
         "quote": "（传）「且华而不实，怨之所聚也。犯而聚怨，不可以定身。」",
         "note": "怨是自己聚的。", "hi": True},
    ],
}


def build_svg():
    f = Fig("华而不实，怨之所聚也", "cj101b-hua-er-bu-shi")

    f.t(60, 86, "一　亡国：先断的是祀", 10.5, LG, "start")
    a = [("鄀反复", "即秦又贰楚"), ("六蓼被灭", "一年失两国"),
         ("不祀忽诸", "转眼无人祭"), ("德不建民无援", "根断则人散")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.2, (OCH if i == 3 else BR))

    f.t(60, 178, "二　观人：半路即见性", 10.5, LG, "start")
    b = [("及温而还", "跟了几十里就回头"), ("以刚", "只两个字"),
         ("壹之", "只有一副手"), ("不干时", "天都不违节气")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.3, (OCH if i == 3 else BR))

    f.t(60, 272, "三　两副手：德的分寸", 10.5, LG, "start")
    c = [("沉渐刚克", "柔者以刚立"), ("高明柔克", "刚者以柔化"),
         ("华而不实", "言超于行"), ("不可以定身", "聚怨则站不住")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年末尾一笔：赵衰、栾枝、先且居、胥臣四卿皆卒——晋之旧人一朝退场", 7.4, BR, "start")

    f.concl("华而不实，怨之所聚也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj101a",
                     kicker="CJ101　图一 · 故事图",
                     nav='<a href="../ch/cj100.html">← 上一篇</a>｜<a href="../ch/cj101.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
