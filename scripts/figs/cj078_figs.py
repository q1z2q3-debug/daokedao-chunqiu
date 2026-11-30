#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ078 双图：故事图（HTML·泥里的车）、义理图（SVG·愎谏违卜）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十五年：泥里的车",
    "sub": "败在耳朵，胜在分寸",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "楚人伐徐，徐即诸夏故也",
         "line": "跟中原走，就挨楚打。",
         "quote": "（传）十五年春，楚人伐徐，徐即诸夏故也。",
         "note": "旧账先起。", "hi": True},
        {"t": "春", "head": "盟于牡丘，寻葵丘之盟，且救徐",
         "line": "七年前的盟，只剩个名字。",
         "quote": "（传）三月，盟于牡丘，寻葵丘之盟，且救徐也。诸侯次于匡以待之。",
         "note": "齐霸只剩一个等字。", "hi": True},
        {"t": "秋", "head": "晋饥，秦输之粟；秦饥，晋闭之籴",
         "line": "十个字，两国的国品。",
         "quote": "（传）晋饥，秦输之粟；秦饥，晋闭之籴。故秦伯伐晋。",
         "note": "三施无报，是以来也。", "hi": True},
        {"t": "秋", "head": "涉河，侯车败",
         "line": "卦先说了车。",
         "quote": "（传）卜徒父筮之，吉：涉河，侯车败。",
         "note": "战还没打，卦先点了马。", "hi": True},
        {"t": "秋", "head": "君实深之，可若何",
         "line": "是你放他进来的。",
         "quote": "（传）晋侯谓庆郑曰：寇深矣，若之何？对曰：君实深之，可若何？公曰：不孙。",
         "note": "答不上话，就评态度。", "hi": True},
        {"t": "秋", "head": "卜右，庆郑吉，弗使",
         "line": "问天而不听天。",
         "quote": "（传）卜右，庆郑吉，弗使。",
         "note": "问卜只是求安心。", "hi": True},
        {"t": "秋", "head": "必乘其产……外强中干",
         "line": "用不熟的，临事必变。",
         "quote": "（传）庆郑曰：古者大事，必乘其产……外强中干，进退不可……君必悔之。弗听。",
         "note": "马如此，人亦如此。", "hi": True},
        {"t": "秋", "head": "我怠秦奋，倍犹未也",
         "line": "胜负在士气，不在人数。",
         "quote": "（传）韩简曰：今又击之，我怠秦奋，倍犹未也。",
         "note": "战前最准的判断。", "hi": True},
        {"t": "冬", "head": "晋戎马还泞而止。公号庆郑",
         "line": "马陷在泥里，出不来。",
         "quote": "（传）壬戌，战于韩原，晋戎马还泞而止。公号庆郑。",
         "note": "外强中干，一遇泥泞就现形。", "hi": True},
        {"t": "冬", "head": "愎谏违卜，固败是求，又何逃焉",
         "line": "失败是你自己求来的。",
         "quote": "（传）庆郑曰：愎谏违卜，固败是求，又何逃焉。遂去之。",
         "note": "八个字，钉死一个人的败因。", "hi": True},
        {"t": "冬", "head": "秦获晋侯以归；穆姬登台履薪",
         "line": "一场战，在别人的家事里收场。",
         "quote": "（传）若晋君朝以入，则婢子夕以死；夕以入，则朝以死。",
         "note": "用命做筹码。", "hi": True},
        {"t": "冬", "head": "贰而执之，服而舍之；吾怨其君而矜其民",
         "line": "最厚的恩，最威的刑。",
         "quote": "（传）贰而执之，服而舍之，德莫厚焉，刑莫威焉。秦伯曰：是吾心也。……吾怨其君而矜其民。",
         "note": "仁里有利，利里有仁。", "hi": True},
    ],
}


def build_svg():
    f = Fig("愎谏违卜", "cj078b-bi-jian-wei-bu")

    f.t(60, 86, "一　由：三施无报，故秦师至", 10.5, LG, "start")
    a = [("出因其资，入用其宠", "两回受惠"), ("饥食其粟", "一次受粟"),
         ("三施而无报", "账一直都在")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 6.7, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　败：愎谏、违卜、用异产之马", 10.5, LG, "start")
    b = [("卜右，庆郑吉，弗使", "问天不听天"), ("乘小驷，弗听其谏", "外强中干"),
         ("君实深之，可若何", "责在人不在己"), ("我怠秦奋，倍犹未也", "一头松一头紧")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.1, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　度：胜者怎么处置败者", 10.5, LG, "start")
    c = [("穆姬履薪以死相要", "战俘成了家事"), ("大夫请以入", "杀与囚之间"),
         ("贰而执之，服而舍之", "恩最厚刑最威"), ("馈七牢，又饩之粟", "怨君而矜民")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.1, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "晋败在耳朵，秦胜在分寸：愎谏违卜者自求其败，服而舍之者乃成其霸", 7.8, BR, "start")

    f.concl("愎谏违卜")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj078a",
                     kicker="CJ078　图一 · 故事图",
                     nav='<a href="../ch/cj077.html">← 上一篇</a>｜<a href="../ch/cj078.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
