#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ024 双图：故事图（HTML·趾高与刑谏）、义理图（SVG·观形与封口）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公十三年：趾高与刑谏",
    "sub": "两个人的眼，一个人的耳；一场败仗在开战前就写好了",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "二会：公与纪侯、郑伯会；及四国之师战",
         "line": "春二月，鲁与纪侯、郑伯相会。己巳，与齐、宋、卫、燕之师战，四师败绩。",
         "quote": "十有三年春二月，公会纪侯、郑伯。己巳，及齐侯、宋公、卫侯、燕人战。齐师、宋师、卫师、燕师败绩。",
         "note": "经「不书所战，后也」——鲁军迟到，连战地都无从书。"},
        {"t": "春", "head": "斗伯比送之：举趾高，心不固矣",
         "line": "楚屈瑕伐罗，斗伯比送行。回来对御者说：莫敖一定失败。他走路脚抬得高，心已经不能持重了。",
         "quote": "斗伯比送之。还，谓其御曰：「莫敖必败，举趾高，心不固矣。」",
         "note": "不问兵数、不问粮草，只看走路。不是相术，是经验的转写。", "hi": True},
        {"t": "春", "head": "「必济师」：一句话，压到最短",
         "line": "斗伯比进见楚子，只说一句：一定要增兵。楚子拒绝。",
         "quote": "遂见楚子曰：「必济师。」楚子辞焉。",
         "note": "他不解释。解释是给肯听的人准备的。"},
        {"t": "春", "head": "邓曼：非众之谓——抚民以信，训司以德，威莫敖以刑",
         "line": "楚子入告夫人邓曼。邓曼替他把话说完：大夫说的不是人数，是要君主抚小民以信、训百官以德、以刑威莫敖。",
         "quote": "邓曼曰：「大夫其非众之谓，其谓君抚小民以信，训诸司以德，而威莫敖以刑也。」",
         "note": "一句军令，被译成一篇政纲。数量与制度，两种解法。", "hi": True},
        {"t": "春", "head": "狃于蒲骚，将自用，必小罗",
         "line": "邓曼断定：莫敖惯于蒲骚那一功，会自恃己能，必轻视罗国；君主若不镇抚，他不是要不设防了吗。",
         "quote": "莫敖狃于蒲骚之役，将自用也，必小罗。君若不镇抚，其不设备乎。",
         "note": "上年他看破绞国之轻；本年他轻罗。轻别人易，轻自己难。", "hi": True},
        {"t": "春", "head": "使赖人追之，不及",
         "line": "楚子派赖国人去追屈瑕，没有追上。",
         "quote": "楚子使赖人追之，不及。",
         "note": "追不上，不是因为路远，是因为话已经晚了。"},
        {"t": "春", "head": "徇于师曰「谏者有刑」",
         "line": "莫敖在军中宣令：敢谏的人要受刑。",
         "quote": "莫敖使徇于师曰：「谏者有刑。」",
         "note": "入军第一件事不是布阵，是封口。四字，比一场败仗更可怕。", "hi": True},
        {"t": "春", "head": "及鄢，乱次以济；遂无次，且不设备",
         "line": "到鄢水，行列大乱而渡；于是全无行列，又不设防。",
         "quote": "及鄢，乱次以济。遂无次，且不设备。",
         "note": "封口的第一个后果：没有人能告诉他「这样渡不行」。"},
        {"t": "春", "head": "罗与卢戎两军之，大败；莫敖缢于荒谷",
         "line": "到罗国，罗与卢戎两面夹击，楚师大败。莫敖缢死荒谷，群帅自囚于冶父以待刑。",
         "quote": "及罗，罗与卢戎两军之。大败之。莫敖缢于荒谷，群帅囚于冶父以听刑。",
         "note": "不是打输的，是一路走输的。", "hi": True},
        {"t": "春", "head": "楚子曰「孤之罪也」，皆免之",
         "line": "楚子说：这是我的罪过。把将帅全部赦免。",
         "quote": "楚子曰：「孤之罪也。」皆免之。",
         "note": "事前该用刑而未用，事后揽罪——补的是人心，不是制度。", "hi": True},
        {"t": "夏·冬", "head": "宋多责赂于郑；郑人来请修好",
         "line": "宋屡索赂于郑，郑不堪其求，故与齐、宋、卫、燕战。年末，郑人来请修好。",
         "quote": "宋多责赂于郑，郑不堪命，故以纪、鲁及齐与宋、卫、燕战。……郑人来请修好。",
         "note": "去年的赂，今年变成了兵；一次迟到，被写进了经。"},
    ],
}


def build_svg():
    f = Fig("趾高与刑谏：屈瑕之败", "cj024b-zhi-gao-yu-xing-jian")

    f.t(60, 96, "一　观形：败先写在身体上", 10.5, LG, "start")
    f.t(400, 96, "二　译辞：数量还是制度", 10.5, LG, "start")

    f.rect(60, 108, 300, 132, stroke=BR, fill="#FCFAF6")
    f.t(76, 132, "斗伯比：莫敖必败", 10, INK, "start")
    for i, s in enumerate(["举趾高——步态失其常态",
                           "心不固——不能持重",
                           "必败——败在开战之前"]):
        f.t(76, 158 + i * 24, s, 9, OCH if i == 2 else BR, "start")
    f.t(76, 226, "只一句：必济师", 8.5, BR, "start")

    f.rect(400, 108, 300, 132, stroke=BR, fill="#FCFAF6")
    f.t(416, 132, "邓曼：其非众之谓", 10, INK, "start")
    for i, s in enumerate(["抚小民以信　训诸司以德",
                           "威莫敖以刑——三事三对",
                           "不镇抚，则其不设备"]):
        f.t(416, 158 + i * 24, s, 9, OCH if i == 2 else BR, "start")
    f.t(416, 226, "把军令翻成政纲", 8.5, BR, "start")

    f.t(60, 262, "三　自毁：封口之后，判断再无校正", 10.5, LG, "start")
    cells = [("① 狃于蒲骚", "将自用，必小罗"),
             ("② 徇于师", "谏者有刑"),
             ("③ 及鄢", "乱次以济，不设备"),
             ("④ 罗与卢戎", "两军之，大败")]
    for i, (h, n) in enumerate(cells):
        x = 60 + i * 162
        last = (i == 3)
        f.rect(x, 274, 148, 66, stroke=OCH if last else BR,
               fill="#FBF3EC" if last else "#FCFAF6")
        f.t(x + 74, 297, h, 9.5, OCH if last else INK)
        f.t(x + 74, 320, n, 8, BR)

    f.t(60, 360, "莫敖缢于荒谷；群帅囚于冶父以听刑", 9, BR, "start")
    f.rect(60, 374, 640, 34, stroke=BR, fill="#FCFAF6")
    f.t(76, 396, "楚子曰「孤之罪也」，皆免之——事前未用刑，事后揽罪于己", 9, INK, "start")

    f.t(60, 428, "一场败仗不是打输的，是一路走输的：形→政→军→败", 9, BR, "start")

    f.concl("趾高者心不固，刑谏者耳先亡")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj024a",
                     kicker="CJ024　图一 · 故事图",
                     nav='<a href="../ch/cj023.html">← 上一篇</a>｜<a href="../ch/cj024.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
