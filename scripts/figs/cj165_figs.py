#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ165 双图：故事图（HTML·一块玉与一个不要玉的人）、义理图（SVG·各宝其宝）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公十五年：一块玉，一个不要玉的人",
    "sub": "各宝其宝 · 不贪为宝 · 此处无人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "向戌来聘，且寻盟",
         "line": "宋平公使向戌聘鲁，重温旧盟。",
         "quote": "（传）十五年春，宋向戌来聘，且寻盟。",
         "note": "聘。", "hi": False},
        {"t": "春", "head": "子有令闻，而美其室",
         "line": "向戌一进门便责其宅过美，与美名不相称。",
         "quote": "（传）见孟献子，尤其室，曰：「子有令闻，而美其室，非所望也！」",
         "note": "责。", "hi": True},
        {"t": "春", "head": "毁之重劳，且不敢间",
         "line": "孟献子不拆、不辩：房子是哥哥修的，不敢说哥哥不对。",
         "quote": "（传）对曰：「我在晋，吾兄为之，毁之重劳，且不敢间。」",
         "note": "守。", "hi": True},
        {"t": "春", "head": "卿不行，非礼也",
         "line": "周王娶后，只遣大夫往迎，左氏讥其失礼。",
         "quote": "（传）官师从单靖公逆王后于齐。卿不行，非礼也。",
         "note": "失礼。", "hi": False},
        {"t": "春", "head": "九人各就其位",
         "line": "楚以公子午为令尹，罢戎为右尹……养由基为宫厩尹。",
         "quote": "（传）楚公子午为令尹，公子罢戎为右尹……以靖国人。",
         "note": "序。", "hi": False},
        {"t": "春", "head": "能官人，则民无觊心",
         "line": "君子论官人：位定则心定，人心不侥幸。",
         "quote": "（传）「官人，国之急也。能官人，则民无觊心。」",
         "note": "治。", "hi": True},
        {"t": "春", "head": "各居其列，所谓周行",
         "line": "引《卷耳》「置彼周行」，解作百官行列。",
         "quote": "（传）「王及公、侯、伯、子、男、甸、采、卫大夫，各居其列，所谓周行也。」",
         "note": "序二。", "hi": True},
        {"t": "春", "head": "纳贿于宋，以马四十乘",
         "line": "郑为报三卿之仇，贿宋以百六十匹马与两乐师。",
         "quote": "（传）郑人以子西、伯有、子产之故，纳贿于宋，以马四十乘与师茷、师慧。",
         "note": "货一。", "hi": True},
        {"t": "春", "head": "良司臣而逸之",
         "line": "子罕交货之余，独放贤者，托于季武子，置于卞。",
         "quote": "（传）司城子罕以堵女父、尉翩、司齐与之，良司臣而逸之。",
         "note": "留一。", "hi": True},
        {"t": "春", "head": "郑人醢之三人",
         "line": "三仇交回，郑人剁为肉酱——一笔血账收讫。",
         "quote": "（传）郑人醢之三人也。",
         "note": "报。", "hi": False},
        {"t": "春", "head": "师慧过宋朝，将私焉",
         "line": "盲乐师经过宋之朝廷，欲就地方便。",
         "quote": "（传）师慧过宋朝，将私焉。其相曰：「朝也。」",
         "note": "讥一。", "hi": False},
        {"t": "春", "head": "慧曰：无人焉",
         "line": "一句「这里没人」，把满朝说倒。",
         "quote": "（传）慧曰：「无人焉。」相曰：「朝也，何故无人？」",
         "note": "讥二。", "hi": True},
        {"t": "春", "head": "以千乘之相易淫乐之矇",
         "line": "若朝中有人，怎会拿贤相换我这奏俗乐的瞎子。",
         "quote": "（传）「若犹有人，岂其以千乘之相易淫乐之矇？必无人焉故也。」",
         "note": "讥三。", "hi": True},
        {"t": "春", "head": "固请而归之",
         "line": "子罕闻之，坚请送师慧归国。",
         "quote": "（传）子罕闻之，固请而归之。",
         "note": "收。", "hi": True},
        {"t": "夏", "head": "齐侯围成，贰于晋故也",
         "line": "齐叛晋而围鲁成邑；鲁于是修成之外城。",
         "quote": "（传）夏，齐侯围成，贰于晋故也。于是乎城成郛。",
         "note": "叛。", "hi": False},
        {"t": "秋", "head": "晋将为会以讨邾、莒",
         "line": "邾伐鲁南鄙，鲁告晋，晋拟合诸侯讨之。",
         "quote": "（传）秋，邾人伐我南鄙。使告于晋，晋将为会以讨邾、莒。",
         "note": "拟。", "hi": False},
        {"t": "冬", "head": "晋侯有疾，乃止",
         "line": "四个字，事情搁下——霸业的转折常在一「止」字。",
         "quote": "（传）晋侯有疾，乃止。",
         "note": "止。", "hi": True},
        {"t": "冬", "head": "晋悼公卒，遂不克会",
         "line": "悼公之死，晋霸由盛转衰的分界。",
         "quote": "（传）冬，晋悼公卒，遂不克会。",
         "note": "终。", "hi": True},
        {"t": "冬", "head": "公孙夏奔丧，子蟜送葬",
         "line": "郑两卿如晋，一奔丧，一送葬。",
         "quote": "（传）郑公孙夏如晋奔丧，子蟜送葬。",
         "note": "礼。", "hi": False},
        {"t": "冬", "head": "宋人或得玉，献诸子罕",
         "line": "得玉献子罕，子罕弗受。",
         "quote": "（传）宋人或得玉，献诸子罕。子罕弗受。",
         "note": "献。", "hi": True},
        {"t": "冬", "head": "玉人以为宝，故敢献之",
         "line": "献者以玉工之评为凭，言此玉是真宝。",
         "quote": "（传）献玉者曰：「以示玉人，玉人以为宝也，故敢献之。」",
         "note": "凭。", "hi": False},
        {"t": "冬", "head": "我以不贪为宝",
         "line": "子罕自陈其宝：不贪。",
         "quote": "（传）子罕曰：「我以不贪为宝，尔以玉为宝。」",
         "note": "纲一。", "hi": True},
        {"t": "冬", "head": "若以与我，皆丧宝也",
         "line": "给了我，两人都失宝——廉若成占有，即非廉。",
         "quote": "（传）「若以与我，皆丧宝也。」",
         "note": "纲二。", "hi": True},
        {"t": "冬", "head": "不若人有其宝",
         "line": "不如各人守着各人的宝。",
         "quote": "（传）「不若人有其宝。」",
         "note": "纲三。", "hi": True},
        {"t": "冬", "head": "小人怀璧，不可以越乡",
         "line": "献者叩头：怀璧走不出乡里，献之以请命。",
         "quote": "（传）稽首而告曰：「小人怀璧，不可以越乡。纳此以请死也。」",
         "note": "困。", "hi": True},
        {"t": "冬", "head": "富而后使复其所",
         "line": "子罕置之于里，使玉人琢之，待其富而后送归。",
         "quote": "（传）子罕置诸其里，使玉人为之攻之，富而后使复其所。",
         "note": "安置。", "hi": True},
        {"t": "冬", "head": "夺堵狗之妻，归诸范氏",
         "line": "末记一笔小恶：夺人之妻而归其母家。",
         "quote": "（传）十二月，郑人夺堵狗之妻，而归诸范氏。",
         "note": "恶。", "hi": False},
    ],
}


def build_svg():
    f = Fig("四问：何者为宝", "cj165b-ge-bao-qi-bao")

    f.t(60, 86, "一　名与宅：不相称", 10.5, LG, "start")
    a = [("有令闻", "名"), ("美其室", "物"),
         ("非所望也", "责"), ("不敢间", "守")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　位与才：各居其列", 10.5, LG, "start")
    b = [("九人各就其职", "序"), ("能官人", "治"),
         ("民无觊心", "效"), ("置彼周行", "证")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　玉与不贪：各宝其宝", 10.5, LG, "start")
    c = [("以千乘之相易矇", "此处无人"), ("我以不贪为宝", "我之宝"),
         ("尔以玉为宝", "尔之宝"), ("不若人有其宝", "纲")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBEAE6" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：向戌寻盟、尤宅而孟献子不敢间；卿不行逆后为非礼；郑纳贿换仇、子罕良司臣而逸之、醢三人；邾伐南鄙、晋拟讨而悼公卒不克会；郑卿奔丧送葬；夺堵狗之妻", 5.6, BR, "start")

    f.concl("各宝其宝")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj165a",
                     kicker="CJ165　图一 · 故事图",
                     nav='<a href="../ch/cj164.html">← 上一篇</a>｜<a href="../ch/cj165.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
