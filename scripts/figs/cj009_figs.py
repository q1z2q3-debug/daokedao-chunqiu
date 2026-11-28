#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ009 双图：故事图（HTML·王命与三覆）、义理图（SVG·三覆之计）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公九年：王命与三覆",
    "sub": "名义第一次被借用来伐国；裂缝第一次被提前撕开",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "天王使南季来聘",
         "line": "周桓王派大夫南季来鲁行聘礼。",
         "quote": "九年春，天王使南季来聘。",
         "note": "王与鲁的往来仍在，但已是常态化的礼节。"},
        {"t": "三月", "head": "大雨震电，庚辰大雨雪：书，时失也",
         "line": "癸酉久雨而雷震，庚辰大雪。传曰「书，时失也」，并立二定义：三日以上为霖，平地尺为大雪。",
         "quote": "王三月癸酉，大雨霖以震，书始也。庚辰，大雨雪，亦如之。书，时失也。凡雨，自三日以往为霖；平地尺为大雪。",
         "note": "先立可量之词，才断「时失」——定义先行。", "hi": True},
        {"t": "春", "head": "挟卒：不书族",
         "line": "鲁大夫挟卒。经不书其族。",
         "quote": "挟卒。",
         "note": "与上年无骇得「展氏」对读：赐族之难，一字见之。"},
        {"t": "夏", "head": "城郎：书，不时也",
         "line": "夏筑城于郎，传曰「书，不时也」。",
         "quote": "夏，城郎。书，不时也。",
         "note": "同年第二次「时」之责：与三月大雪同一把尺。"},
        {"t": "本年", "head": "宋公不王，郑伯以王命讨之",
         "line": "宋公不朝王；郑伯为周王左卿士，奉王命伐宋。",
         "quote": "宋公不王，郑伯为王左卿士，以王命讨之，伐宋。",
         "note": "《春秋》里「王命」第一次成为伐国的名义。", "hi": True},
        {"t": "本年", "head": "宋不告命，公怒而绝宋使",
         "line": "宋因隐公五年入郛之役怨鲁，不以王命告鲁；隐公怒，绝宋使。",
         "quote": "宋以入郛之役怨公，不告命。公怒，绝宋使。",
         "note": "同盟之义，系于「告」与「不告」：有事不通告，即绝。"},
        {"t": "冬", "head": "公会齐侯于防：谋伐宋",
         "line": "秋郑人以王命来告伐宋；冬隐公与齐侯会于防，谋伐宋。",
         "quote": "秋，郑人以王命来告伐宋。冬，公会齐侯于防，谋伐宋也。",
         "note": "一次王命，牵动四国：名义的传导链开始成形。"},
        {"t": "冬", "head": "北戎侵郑：三覆之计，尽殪戎师",
         "line": "郑伯患「彼徒我车」；公子突献计：勇而无刚者尝寇速退，君为三覆以待；戎轻而不整、贪而无亲、胜不相让、败不相救。祝聃衷戎师，前后击之，尽殪。",
         "quote": "公子突曰：「使勇而无刚者尝寇，而速去之；君为三覆以待之。戎轻而不整，贪而无亲，胜不相让，败不相救……」祝聃逐之，衷戎师，前后击之，尽殪。",
         "note": "胜不在力，在分：把敌人原有的裂缝，提前撕开。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三覆之计：胜在分，不在力", "cj009b-san-fu-zhi-ji")

    f.rect(150, 88, 460, 42, stroke=OCH, fill="#FBF3EC")
    f.t(380, 116, "彼徒我车，惧其侵轶我", 15, OCH, "middle")

    steps = [
        (60, "① 诱", "勇而无刚者", "尝寇即退"),
        (250, "② 伏", "三覆以待", "分三段等"),
        (440, "③ 击", "衷戎师", "前后夹之"),
    ]
    for x, no, mid, low in steps:
        f.rect(x, 158, 170, 66, stroke=BR, fill="#FCFAF6")
        f.t(x + 12, 178, no, 9.5, LG, "start")
        f.t(x + 85, 190, mid, 12, INK, "middle")
        f.t(x + 85, 212, low, 10, BR, "middle")
    f.arr(232, 190, 248, 190, BR, 0.8)
    f.arr(422, 190, 438, 190, BR, 0.8)

    f.t(60, 258, "去诱的人，必须肯退：恋战者不能为饵", 10.5, BR, "start")

    f.t(60, 296, "戎之四病", 12, INK, "start")
    f.t(60, 320, "轻而不整　　贪而无亲　　胜不相让　　败不相救", 12, INK, "start")
    f.t(60, 344, "前队见利必进 → 遇覆必速奔 → 后者不救 → 无继", 10.5, LG, "start")

    f.t(60, 384, "故郑人之胜，不在兵多，在知彼之散", 10.5, OCH, "start")

    f.concl("凡乌合之众，皆有此缝；凡能胜乌合者，皆善用此缝")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj009a",
                     kicker="CJ009　图一 · 故事图",
                     nav='<a href="../ch/cj008.html">← 上一篇</a>｜<a href="../ch/cj009.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
