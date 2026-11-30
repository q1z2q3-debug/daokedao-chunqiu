#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ126 双图：故事图（HTML·赢了以后，他说这不是我的功劳）、义理图（SVG·止戈为武）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十二年：止戈为武",
    "sub": "赢了邲之战的那一年，楚王说「我无一德」",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "肉袒牵羊以逆",
         "line": "郑都城破，国君光着上身牵羊迎降。",
         "quote": "（传）郑伯肉袒牵羊以逆，曰：「孤不天，不能事君……敢不唯命是听？」",
         "note": "能下人。", "hi": True},
        {"t": "春", "head": "得国无赦 · 庸可几乎",
         "line": "左右要灭郑，楚王退三十里许平。",
         "quote": "（传）王曰：「其君能下人，必能信用其民矣，庸可几乎？」退三十里而许之平。",
         "note": "服人之君最难打。", "hi": True},
        {"t": "夏", "head": "由我失霸，不如死",
         "line": "先縠违令，以中军佐独渡黄河。",
         "quote": "（传）彘子曰：「由我失霸，不如死。」以中军佐济。",
         "note": "违令的勇。", "hi": True},
        {"t": "夏", "head": "师出以律，否臧凶",
         "line": "知庄子卜其必败：有帅而不从，临孰甚焉。",
         "quote": "（传）「有帅而不从，临孰甚焉！果遇，必败，彘子尸之。」",
         "note": "律之亡。", "hi": True},
        {"t": "夏", "head": "民生在勤，勤则不匮",
         "line": "栾书拆郑国之劝：不可谓骄。",
         "quote": "（传）栾武子曰：「楚自克庸以来，其君无日不讨国人而训之……箴之曰：『民生在勤，勤则不匮。』不可谓骄。」",
         "note": "判断骄的标准。", "hi": True},
        {"t": "夏", "head": "以我卜也，郑不可从",
         "line": "郑来劝战，是拿晋的胜负定自己的去留。",
         "quote": "（传）「来劝我战，我克则来，不克遂往，以我卜也，郑不可从。」",
         "note": "不听劝。", "hi": True},
        {"t": "夏", "head": "其左善射，其右有辞",
         "line": "楚三人单车致师，各「行其所闻而复」。",
         "quote": "（传）鲍癸止之，曰：「其左善射，其右有辞，君子也。」既免。",
         "note": "战场上的风度。", "hi": False},
        {"t": "夏", "head": "二憾往矣，弗备必败",
         "line": "魏锜、赵旃怀怨赴楚，士季独设七覆。",
         "quote": "（传）郤献子曰：「二憾往矣，弗备必败。」……士季使巩朔、韩穿帅七覆于敖前，故上军不败。",
         "note": "有备者存。", "hi": True},
        {"t": "夏", "head": "宁我薄人，无人薄我",
         "line": "孙叔敖一声令下，车驰卒奔，掩袭晋军。",
         "quote": "（传）孙叔曰：「进之！宁我薄人，无人薄我。」遂疾进师，车驰卒奔，乘晋军。",
         "note": "先手夺心。", "hi": True},
        {"t": "夏", "head": "舟中之指可掬也",
         "line": "桓子鼓曰「先济者有赏」，中军下军争舟。",
         "quote": "（传）桓子不知所为，鼓于军中曰：「先济者有赏。」中军、下军争舟，舟中之指可掬也。",
         "note": "败状七个字。", "hi": True},
        {"t": "冬", "head": "夫文，止戈为武",
         "line": "潘党请筑京观，楚王不许，历数武之七德。",
         "quote": "（传）楚子曰：「非尔所知也。夫文，止戈为武。……武有七德，我无一焉，何以示子孙？」",
         "note": "胜而不夸。", "hi": True},
        {"t": "冬", "head": "三军之士，皆如挟纩",
         "line": "伐萧苦寒，王一巡，全军如披丝绵。",
         "quote": "（传）申公巫臣曰：「师人多寒。」王巡三军，拊而勉之。三军之士，皆如挟纩。",
         "note": "人心之暖。", "hi": True},
    ],
}


def build_svg():
    f = Fig("骄·老·备与武之七德", "cj126b-zhi-ge-wei-wu")

    f.t(60, 86, "一　栾书三断：不可谓骄／老／无备", 10.5, LG, "start")
    a = [("不可谓骄", "民生在勤，勤则不匮"), ("不可谓老", "师直为壮，曲为老"),
         ("不可谓无备", "内官序当其夜"), ("以我卜也", "郑不可从")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.0, INK)
        f.t(x + 71, 146, n, 5.4, BR)

    f.t(60, 178, "二　律与先：败在两处", 10.5, LG, "start")
    b = [("师出以律", "有帅而不从"), ("由我失霸不如死", "偏师独济"),
         ("宁我薄人", "无人薄我"), ("舟中之指可掬", "先济者有赏")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　武之七德：我无一焉", 10.5, LG, "start")
    c = [("禁暴·戢兵", "暴而不戢"), ("保大·定功", "犹有晋在"), ("安民·和众", "所违民欲犹多"),
         ("丰财", "利人之几")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：郑伯肉袒牵羊而楚退三十里许平；郑杀石制与公子鱼臣（毋怙乱）；荀林父请死而士贞子谏「如日月之食」复其位；楚伐萧三军如挟纩；清丘之盟恤病讨贰而卿不书", 6.0, BR, "start")

    f.concl("止戈为武")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj126a",
                     kicker="CJ126　图一 · 故事图",
                     nav='<a href="../ch/cj125.html">← 上一篇</a>｜<a href="../ch/cj126.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
