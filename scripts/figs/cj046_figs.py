#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ046 双图：故事图（HTML·一执一歼）、义理图（SVG·朝与飨）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十七年：一执一歼",
    "sub": "责人以朝，报我以飨；四事一年，皆在力所及处",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐人执郑詹——「郑不朝也」",
         "line": "去年八国同盟于幽，今年郑不来朝，齐便拘其大夫。",
         "quote": "（传）十七年春，齐人执郑詹，郑不朝也。",
         "note": "盟是共誓，朝是臣礼。盟可平等，朝不能。", "hi": True},
        {"t": "春", "head": "执其使，不执其君",
         "line": "齐人不伐郑，只抓一个使者。",
         "quote": "（经）春，齐人执郑詹。",
         "note": "留一线，郑还可回；断了线，郑必叛。", "hi": True},
        {"t": "夏", "head": "四族飨齐戍：因氏、颌氏、工娄氏、须遂氏",
         "line": "遂亡四年，族还在；守兵还在原地。",
         "quote": "（传）夏，遂因氏、颌氏、工娄氏、须遂氏飨齐戍……",
         "note": "灭国只是换了旗子，族没死透。", "hi": True},
        {"t": "夏", "head": "醉而杀之",
         "line": "不用甲兵，只用礼数。",
         "quote": "（传）……飨齐戍，醉而杀之。",
         "note": "「飨」是礼的外壳，里面装着刀。", "hi": True},
        {"t": "夏", "head": "齐人歼于遂",
         "line": "一个戍所，一个人也没剩。",
         "quote": "（经）夏，齐人歼于遂。",
         "note": "「歼」不是战败，是被杀尽。霸业第一次整建制覆灭。", "hi": True},
        {"t": "秋", "head": "郑詹自齐逃来",
         "line": "被押在齐的郑大夫，跑回了鲁国。",
         "quote": "（经）秋，郑詹自齐逃来。",
         "note": "抓得住人，抓不住心。", "hi": True},
        {"t": "冬", "head": "多麋",
         "line": "麋鹿成群，糟蹋庄稼。",
         "quote": "（经）冬，多麋。",
         "note": "人可以不管天，天却管着人的饭。", "hi": True},
        {"t": "断", "head": "责人以朝，报我以飨",
         "line": "春执人使，夏失戍卒，秋逃其囚，冬兽害稼。",
         "quote": "（传）齐人执郑詹，郑不朝也。……醉而杀之，齐人歼焉。",
         "note": "四事一年，都在「力所及处」。", "hi": True},
    ],
}


def build_svg():
    f = Fig("责人以朝，报我以飨", "cj046b-chao-yu-xiang")

    f.t(60, 86, "一　执：盟可平等，朝不能", 10.5, LG, "start")
    a = [("郑不朝 → 齐执郑詹", "执其使，不执其君"), ("郑詹自齐逃来", "拘人不能拘心")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 320
        f.rect(x, 98, 300, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 122, h, 8.6, INK)
        f.t(x + 150, 146, n, 7.2, BR)

    f.t(60, 178, "二　歼：礼为壳，刀为里", 10.5, LG, "start")
    b = [("四族飨齐戍", "以酒食款待"), ("醉而杀之", "一「醉」字，见无备"), ("齐人歼焉", "一戍尽没")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, 8.6, (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　天时之害", 10.5, LG, "start")
    f.rect(60, 284, 640, 62, stroke=BR, fill="#FCFAF6")
    f.t(380, 308, "冬，多麋", 9.2, INK)
    f.t(380, 332, "麋群害稼——记「多」，即记「今年要饿」", 7.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "春执人使，夏失戍卒，秋逃其囚，冬兽害稼——四事一年，皆在力所及处", 8.2, BR, "start")

    f.concl("责人以朝，报我以飨")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj046a",
                     kicker="CJ046　图一 · 故事图",
                     nav='<a href="../ch/cj045.html">← 上一篇</a>｜<a href="../ch/cj046.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
