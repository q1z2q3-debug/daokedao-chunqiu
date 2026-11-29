#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ039 双图：故事图（HTML·长勺一日）、义理图（SVG·先情次气后察）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十年：长勺一日",
    "sub": "先情，次气，后察；同一年，三国以失礼受兵",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐师伐我，公将战，曹刿请见",
         "line": "乡人拦他：「肉食者谋之，又何间焉。」",
         "quote": "（传）十年春，齐师伐我。公将战，曹刿请见。其乡人曰：「肉食者谋之，又何间焉。」",
         "note": "一个布衣，要问国君一个「凭什么」。", "hi": True},
        {"t": "春", "head": "刿曰：肉食者鄙，未能远谋",
         "line": "在位者见识短——这话由一位不在位的人说。",
         "quote": "（传）刿曰：「肉食者鄙，未能远谋。」乃入见。",
         "note": "史家不辩，让结果替他作证。", "hi": True},
        {"t": "春", "head": "一问：何以战",
         "line": "三字是全书最简的战前问对之纲。",
         "quote": "（传）问：「何以战？」",
         "note": "先问凭据，不问兵数。", "hi": True},
        {"t": "春", "head": "一答：衣食分人——小惠未遍",
         "line": "公说不敢独享衣食，必分与人。刿说：惠不及众，民不从。",
         "quote": "（传）公曰：「衣食所安，弗敢专也，必以分人。」对曰：「小惠未遍，民弗从也。」",
         "note": "恩只能及近，不能及众。"},
        {"t": "春", "head": "二答：牲币以信——小信未孚",
         "line": "公说祭祀不敢虚报。刿说：一人之信，神不福。",
         "quote": "（传）公曰：「牺牲玉帛，弗敢加也，必以信。」对曰：「小信未孚，神弗福也。」",
         "note": "信若只及于己，仍是私。"},
        {"t": "春", "head": "三答：小大之狱，必以情——忠之属也",
         "line": "刿独取此答：可以一战，战则请从。",
         "quote": "（传）公曰：「小大之狱，虽不能察，必以情。」对曰：「忠之属也，可以一战，战则请从。」",
         "note": "民所感的不是恩，是公。", "hi": True},
        {"t": "春", "head": "公与之乘；公将鼓之，刿曰未可",
         "line": "君与布衣同车。第一次「未可」。",
         "quote": "（传）公与之乘，战于长勺。公将鼓之，刿曰：「未可。」",
         "note": "鼓是令，一鼓即一令；不肯先把令用空。", "hi": True},
        {"t": "春", "head": "齐人三鼓，刿曰可矣；齐师败绩",
         "line": "等敌气自竭，我才一击。",
         "quote": "（传）齐人三鼓，刿曰：「可矣。」齐师败绩。",
         "note": "胜不在我强，在敌先竭。", "hi": True},
        {"t": "春", "head": "公将驰之，刿曰未可；视辙、望旗，乃可",
         "line": "下车看辙，登车凭轼远望，然后追。",
         "quote": "（传）公将驰之，刿曰：「未可。」下，视其辙，登，轼而望之，曰：「可矣。」遂逐齐师。",
         "note": "第二处「未可」靠验，不靠勇。", "hi": True},
        {"t": "春", "head": "既克问故：一鼓作气，再而衰，三而竭",
         "line": "彼竭我盈，故克之；辙乱旗靡，故逐之。",
         "quote": "（传）对曰：「夫战，勇气也。一鼓作气，再而衰，三而竭。彼竭我盈，故克之……吾视其辙乱，望其旗靡，故逐之。」",
         "note": "全篇的骨，在这两句话里。", "hi": True},
        {"t": "夏", "head": "乘丘：宋师不整，公子偃窃出",
         "line": "公弗许，他便自雩门私出，蒙皋比先犯宋师。",
         "quote": "（传）公子偃曰：「宋师不整，可败也。」公弗许。自雩门窃出，蒙皋比而先犯之。公从之，大败宋师于乘丘。",
         "note": "史家照书「窃」，也照书「大败」——功过并存。", "hi": True},
        {"t": "秋", "head": "莘：蔡侯曰吾姨也，止而见之，弗宾",
         "line": "息侯闻而怒，诱楚伐蔡；以蔡侯献舞归。",
         "quote": "（传）蔡侯曰：「吾姨也。」止而见之，弗宾。息侯闻之，怒……秋九月，楚败蔡师于莘，以蔡侯献舞归。",
         "note": "礼是彼此的分寸；一句失礼，一国君主被俘。", "hi": True},
        {"t": "冬", "head": "谭不礼焉；诸侯皆贺，谭又不至",
         "line": "两次失礼。冬，齐师灭谭——谭无礼也。",
         "quote": "（传）齐侯之出也，过谭，谭不礼焉。及其入也，诸侯皆贺，谭又不至。冬，齐师灭谭，谭无礼也。",
         "note": "两次失礼，一次灭国。", "hi": True},
    ],
}


def build_svg():
    f = Fig("先情，次气，后察", "cj039b-yi-gu-zuo-qi")

    f.t(60, 88, "一　气之三节：一鼓作气，再而衰，三而竭", 10.5, LG, "start")
    qi = [("一鼓", "作气"), ("再鼓", "而衰"), ("三鼓", "而竭"), ("彼竭我盈", "故克之")]
    for i, (h, n) in enumerate(qi):
        x = 60 + i * 164
        och = (i == 3)
        f.rect(x, 102, 148, 58, stroke=(OCH if och else BR), fill=("#FBF3EC" if och else "#FCFAF6"))
        f.t(x + 74, 126, h, 9.4, (OCH if och else INK))
        f.t(x + 74, 147, n, 7.8, (OCH if och else BR))

    f.t(60, 186, "二　战之次第：情·气·察", 10.5, LG, "start")
    steps = [("以情断狱", "民可从战"), ("待其三鼓", "以整待乱"), ("视辙望旗", "胜必验形")]
    for i, (h, n) in enumerate(steps):
        x = 60 + i * 164
        f.rect(x, 194, 148, 54, stroke=BR, fill="#FCFAF6")
        f.t(x + 74, 217, h, 9.2, INK)
        f.t(x + 74, 237, n, 7.8, BR)
    f.rect(552, 194, 148, 54, stroke=BR, fill="#FCFAF6")
    f.t(626, 217, "两验而后逐", 9.2, INK)
    f.t(626, 237, "惧其有伏", 7.8, BR)

    f.t(60, 274, "三　同年四战：一以忠胜，三以失礼受兵", 10.5, LG, "start")
    cells = [("长勺", "忠之属也", "鲁以「情」与「待」胜"),
             ("乘丘", "宋师不整", "不整者先败"),
             ("莘", "弗宾", "一礼失则兵至"),
             ("谭", "不礼·不至", "再失礼则国灭")]
    for i, (a, b, c) in enumerate(cells):
        x = 60 + i * 164
        f.rect(x, 282, 148, 92, stroke=BR, fill="#FCFAF6")
        f.t(x + 74, 306, a, 9.4, INK)
        f.t(x + 74, 330, b, 7.8, BR)
        f.line(x + 18, 342, x + 130, 342, dash=True)
        f.t(x + 74, 360, c, 7.4, BR)

    f.rect(60, 388, 640, 32, stroke=OCH, fill="#FBF3EC")
    f.t(76, 409, "「肉食者鄙，未能远谋」——一个布衣的问，胜过满朝之谋", 8.6, OCH, "start")

    f.concl("气盈则克，礼失则受兵")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj039a",
                     kicker="CJ039　图一 · 故事图",
                     nav='<a href="../ch/cj038.html">← 上一篇</a>｜<a href="../ch/cj039.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
