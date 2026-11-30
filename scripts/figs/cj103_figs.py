#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ103 双图：故事图（HTML·冬天的太阳，夏天的太阳）、义理图（SVG·冬日之日，夏日之日）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公七年：冬天的太阳，夏天的太阳",
    "sub": "同一份权力，两种温度",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公伐邾，间晋难也",
         "line": "别人家里有丧事，鲁国出了兵。",
         "quote": "（传）七年春，公伐邾，间晋难也。三月甲戌，取须句，置文公子焉，非礼也。",
         "note": "取地取到了，礼丢了。", "hi": True},
        {"t": "夏", "head": "宋昭公将去群公子",
         "line": "新君想把自家人先清干净。",
         "quote": "（传）昭公将去群公子。",
         "note": "第一刀向内。", "hi": True},
        {"t": "夏", "head": "公族，公室之枝叶也",
         "line": "叶没了，根靠谁遮荫？",
         "quote": "（传）乐豫曰：「公族，公室之枝叶也。若去之，则本根无所庇荫矣。」",
         "note": "枝叶护根。", "hi": True},
        {"t": "夏", "head": "庇焉而纵寻斧焉",
         "line": "靠着它遮荫，却拿斧子砍它。",
         "quote": "（传）「此谚所谓『庇焉而纵寻斧焉』者也，必不可。」",
         "note": "最坏的糊涂。", "hi": True},
        {"t": "夏", "head": "杀公孙固、公孙郑于公宫",
         "line": "刀落在自己宫门口。",
         "quote": "（传）穆、襄之族率国人以攻公，杀公孙固、公孙郑于公宫。",
         "note": "不听劝的代价。", "hi": True},
        {"t": "夏", "head": "穆嬴日抱大子以啼于朝",
         "line": "一位母亲，站在朝廷上哭。",
         "quote": "（传）穆嬴日抱大子以啼于朝，曰：「舍适嗣不立而外求君，将焉置此？」",
         "note": "不用兵，用大义。", "hi": True},
        {"t": "夏", "head": "顿首于宣子",
         "line": "她跪在赵盾面前，说出一句托孤的话。",
         "quote": "（传）「此子也才，吾受子之赐；不才，吾唯子之怨。」",
         "note": "这句话，压住了执政。", "hi": True},
        {"t": "夏", "head": "背先蔑而立灵公",
         "line": "主意改了，公子雍不要了。",
         "quote": "（传）宣子与诸大夫皆患穆嬴，且畏偪，乃背先蔑而立灵公，以御秦师。",
         "note": "势胜于理。", "hi": True},
        {"t": "夏", "head": "先人有夺人之心",
         "line": "既已翻脸，就不能慢。",
         "quote": "（传）「先人有夺人之心，军之善谋也；逐寇如追逃，军之善政也。」",
         "note": "两句兵法。", "hi": True},
        {"t": "夏", "head": "败秦师于令狐",
         "line": "夜里起兵，一战而定。",
         "quote": "（传）训卒利兵，秣马蓐食，潜师夜起。戊子，败秦师于令狐。",
         "note": "护送者成了敌人。", "hi": True},
        {"t": "夏", "head": "同官为寮",
         "line": "劝不住，也送到底。",
         "quote": "（传）荀伯尽送其帑及其器用财贿于秦，曰：「为同寮故也。」",
         "note": "僚谊在制度之外。", "hi": True},
        {"t": "秋", "head": "冬日之日，夏日之日",
         "line": "十四个字，断两个人。",
         "quote": "（传）对曰：「赵衰，冬日之日也；赵盾，夏日之日也。」",
         "note": "断语。", "hi": True},
    ],
}


def build_svg():
    f = Fig("枝叶与本根：一内一外的两种庇荫", "cj103b-dong-ri-yu-xia-ri")

    f.t(60, 86, "一　宋：砍枝叶者伤本根", 10.5, LG, "start")
    a = [("去群公子", "第一刀向内"), ("公族枝叶", "本根所庇"),
         ("纵寻斧焉", "靠它又砍它"), ("公宫流血", "不听劝之报")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.3, (OCH if i == 3 else BR))

    f.t(60, 178, "二　晋：托孤之哭与令狐之夜", 10.5, LG, "start")
    b = [("啼于朝", "抱子而哭"), ("顿首于宣子", "先君之言在耳"),
         ("背雍立灵", "势胜于理"), ("先夺其心", "夜起败秦")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.2, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　一内一外：德的两面", 10.5, LG, "start")
    c = [("同官为寮", "僚谊不断"), ("威以讨叛", "叛者知惧"),
         ("怀以柔服", "服者知归"), ("冬日夏日", "断语")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：鲁取须句而置邾公子（非礼）、扈之盟公后至（辟不敏）、穆伯自娶莒女而惠伯成之", 7.2, BR, "start")

    f.concl("冬日之日，夏日之日")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj103a",
                     kicker="CJ103　图一 · 故事图",
                     nav='<a href="../ch/cj102.html">← 上一篇</a>｜<a href="../ch/cj103.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
