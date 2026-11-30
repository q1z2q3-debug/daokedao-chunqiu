#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ137 双图：故事图（HTML·山自己会塌）、义理图（SVG·山有朽壤而崩）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公五年：山自己会塌",
    "sub": "梁山崩 · 一个做梦的人 · 一句玩笑",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "原、屏放诸齐",
         "line": "赵婴与赵庄姬私通，两个哥哥把他放逐到齐国。",
         "quote": "（传）五年春，原、屏放诸齐。",
         "note": "家祸。", "hi": False},
        {"t": "春", "head": "舍我何害",
         "line": "他说：有我在栾氏不敢动；人各有能有不能，留我何害。",
         "quote": "（传）婴曰：「我在，故栾氏不作。我亡，吾二昆其忧哉！且人各有能有不能，舍我何害？」弗听。",
         "note": "自恃。", "hi": True},
        {"t": "春", "head": "祭余，余福女",
         "line": "梦见天使许他：祭我，我保佑你。",
         "quote": "（传）婴梦天使谓己：「祭余，余福女。」",
         "note": "求福。", "hi": False},
        {"t": "春", "head": "神福仁而祸淫",
         "line": "士贞伯不肯当面答，背后只说一句：淫而无罚，已是福了。",
         "quote": "（传）贞伯曰：「不识也。」既而告其人曰：「神福仁而祸淫，淫而无罚，福也。祭，其得亡乎？」",
         "note": "断。", "hi": True},
        {"t": "春", "head": "祭之，之明日而亡",
         "line": "祭了神，第二天还是被送走。",
         "quote": "（传）祭之，之明日而亡。",
         "note": "验。", "hi": True},
        {"t": "春", "head": "孟献子如宋，报华元也",
         "line": "鲁国回访宋国；晋荀首赴齐迎女，宣伯在穀地馈食。",
         "quote": "（传）孟献子如宋，报华元也。夏，晋荀首如齐逆女，故宣伯餫诸穀。",
         "note": "两报。", "hi": False},
        {"t": "夏", "head": "梁山崩",
         "line": "山塌了。晋侯派传车去召伯宗。",
         "quote": "（传）梁山崩，晋侯以传召伯宗。",
         "note": "天变。", "hi": False},
        {"t": "夏", "head": "待我，不如捷之速也",
         "line": "伯宗令重车让道，押车人回一句：等我让，不如您抄近路快。",
         "quote": "（传）伯宗辟重，曰：「辟传！」重人曰：「待我，不如捷之速也。」",
         "note": "民间之智。", "hi": True},
        {"t": "夏", "head": "山有朽壤而崩，可若何",
         "line": "问绛事，答一句断因：土朽了才塌，你能怎么办。",
         "quote": "（传）曰：「山有朽壤而崩，可若何？」",
         "note": "断因。", "hi": True},
        {"t": "夏", "head": "不举、降服、乘缦、彻乐、出次",
         "line": "国主山川：君减膳、素服、素车、撤乐、出居别室。",
         "quote": "（传）「国主山川，故山崩川竭，君为之不举，降服，乘缦，彻乐，出次，祝币，史辞，以礼焉。」",
         "note": "八事。", "hi": True},
        {"t": "夏", "head": "其如此而已",
         "line": "「虽伯宗若之何？」伯宗请见之，不可，遂以告而从之。",
         "quote": "（传）「其如此而已，虽伯宗若之何？」伯宗请见之，不可。遂以告而从之。",
         "note": "分寸。", "hi": True},
        {"t": "夏", "head": "郑悼公如楚讼，不胜",
         "line": "许愬郑于楚，郑伯赴楚对质输掉，皇戌、子国被拘。",
         "quote": "（传）许灵公愬郑伯于楚。六月，郑悼公如楚，讼，不胜，楚人执皇戌及子国。",
         "note": "输了官司。", "hi": False},
        {"t": "秋", "head": "请成于晋，盟于垂棘",
         "line": "郑归国便转向，使公子偃求成于晋。",
         "quote": "（传）故郑伯归，使公子偃请成于晋。秋八月，郑伯及晋赵同盟于垂棘。",
         "note": "换靠山。", "hi": False},
        {"t": "秋", "head": "习攻华氏",
         "line": "宋公子围龟在华元宴上击鼓进出，说是演习攻打华氏；宋公杀之。",
         "quote": "（传）请鼓噪以出，鼓噪以复入，曰：「习攻华氏。」宋公杀之。",
         "note": "戏言取死。", "hi": True},
        {"t": "冬", "head": "同盟于虫牢，郑服也",
         "line": "八国同盟于虫牢；诸侯谋复会，宋以子灵之难辞。",
         "quote": "（传）冬，同盟于虫牢，郑服也。诸侯谋复会，宋公使向为人辞以子灵之难。",
         "note": "收郑。", "hi": False},
        {"t": "冬", "head": "定王崩",
         "line": "十一月己酉，周定王崩。",
         "quote": "（经）冬十有一月己酉，天王崩。",
         "note": "王崩。", "hi": False},
    ],
}


def build_svg():
    f = Fig("朽壤·八事·戏言：三样崩塌", "cj137b-shan-you-xiu-rang")

    f.t(60, 86, "一　因：山有朽壤", 10.5, LG, "start")
    a = [("以传召伯宗", "急"), ("待我不如捷之速", "民智"),
         ("山有朽壤而崩", "断因"), ("可若何", "无可如何")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 2 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　礼：八事皆减", 10.5, LG, "start")
    b = [("不举·降服", "减膳素服"), ("乘缦·彻乐", "素车撤乐"),
         ("出次·祝币·史辞", "出寝陈辞"), ("其如此而已", "分寸")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.6, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　淫与戏：内朽自倒", 10.5, LG, "start")
    c = [("舍我何害", "自恃"), ("祭余余福女", "求福"),
         ("祭之明日而亡", "验"), ("习攻华氏", "戏言取死")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.0, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：杞叔姬来归；孟献子如宋报华元；荀首如齐逆女而宣伯餫诸穀；许愬郑于楚，郑讼不胜而执皇戌子国，转而请成于晋、盟于垂棘；秋大水；虫牢同盟郑服，宋以子灵之难辞会；定王崩", 5.6, BR, "start")

    f.concl("山有朽壤而崩")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj137a",
                     kicker="CJ137　图一 · 故事图",
                     nav='<a href="../ch/cj136.html">← 上一篇</a>｜<a href="../ch/cj137.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
