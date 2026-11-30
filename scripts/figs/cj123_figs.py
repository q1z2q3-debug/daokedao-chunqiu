#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ123 双图：故事图（HTML·把内衣穿在朝服里）、义理图（SVG·无自立辟）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公九年：把内衣穿在朝服里",
    "sub": "一件衵服、一句「我能改」、一个赢了仗就不笑的人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "王使来征聘",
         "line": "周王使人来示意，鲁国便遣使聘周。",
         "quote": "（传）九年春，王使来征聘。夏，孟献子聘于周，王以为有礼，厚贿之。",
         "note": "衰世犹有人认礼。", "hi": False},
        {"t": "秋", "head": "取根牟，言易也",
         "line": "一个小国被取，史书只用一个「取」字。",
         "quote": "（传）秋，取根牟，言易也。",
         "note": "史笔称量代价。", "hi": False},
        {"t": "秋", "head": "会于扈，陈侯不会",
         "line": "晋在扈地会诸侯，陈侯没来。",
         "quote": "（传）会于扈，讨不睦也。陈侯不会。晋荀林父以诸侯之师伐陈。",
         "note": "不来即罪。", "hi": True},
        {"t": "秋", "head": "晋侯卒于扈，乃还",
         "line": "霸主死在会上，兵就撤了。",
         "quote": "（传）晋侯卒于扈，乃还。",
         "note": "一人的命，定一军的去留。", "hi": True},
        {"t": "冬", "head": "宋人围滕，因其丧也",
         "line": "滕君刚死，宋国就来围城。",
         "quote": "（传）冬，宋人围滕，因其丧也。",
         "note": "乘丧是最便宜的战法。", "hi": True},
        {"t": "冬", "head": "皆衷其衵服以戏于朝",
         "line": "三人把她的内衣穿在朝服里，在朝堂上相笑。",
         "quote": "（传）陈灵公与孔宁、仪行父通于夏姬，皆衷其衵服以戏于朝。",
         "note": "无耻成了公开的表演。", "hi": True},
        {"t": "冬", "head": "公卿宣淫，民无效焉",
         "line": "泄冶去劝，先说的是后果，不是名分。",
         "quote": "（传）泄冶谏曰：「公卿宣淫，民无效焉，且闻不令，君其纳之。」",
         "note": "谏者的第一句是后果。", "hi": True},
        {"t": "冬", "head": "吾能改矣，公告二子",
         "line": "君说会改，回头把这句劝告转给了那两个人。",
         "quote": "（传）公曰：「吾能改矣。」公告二子，二子请杀之，公弗禁，遂杀泄冶。",
         "note": "沉默也是杀人。", "hi": True},
        {"t": "冬", "head": "民之多辟，无自立辟",
         "line": "孔子引《诗》，叹的不是淫者，是谏者。",
         "quote": "（传）孔子曰：「《诗》云：『民之多辟，无自立辟。』其泄冶之谓乎。」",
         "note": "圣人之评最冷。", "hi": True},
        {"t": "冬", "head": "楚子为厉之役故伐郑",
         "line": "楚国旧账未清，又发兵来。",
         "quote": "（传）楚子为厉之役故，伐郑。",
         "note": "欠账总要还。", "hi": False},
        {"t": "冬", "head": "郑伯败楚师于柳棼",
         "line": "借晋之力，郑国赢了一场。",
         "quote": "（传）晋郤缺救郑，郑伯败楚师于柳棼。国人皆喜。",
         "note": "赢的人都在笑。", "hi": True},
        {"t": "冬", "head": "是国之灾也，吾死无日矣",
         "line": "只有子良不笑——他看见了后面的账。",
         "quote": "（传）唯子良忧曰：「是国之灾也，吾死无日矣。」",
         "note": "见微者先被压住。", "hi": True},
    ],
}


def build_svg():
    f = Fig("见微：一衵服·一句诺·一场胜", "cj123b-wu-zi-li-pi")

    f.t(60, 86, "一　礼与取：衰世的两面", 10.5, LG, "start")
    a = [("王使来征聘", "示意遣使"), ("聘周而有礼", "厚贿之"),
         ("取根牟", "言易也"), ("会扈而陈不至", "讨不睦")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　谏：一语之死", 10.5, LG, "start")
    b = [("衷衵服戏朝", "无耻公开"), ("宣淫民无效", "先说后果"),
         ("吾能改矣", "转头告二子"), ("公弗禁遂杀", "沉默即刀")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 272, "三　胜：笑与忧", 10.5, LG, "start")
    c = [("败楚于柳棼", "借晋之力"), ("国人皆喜", "赢者皆笑"),
         ("唯子良忧", "是国之灾"), ("吾死无日矣", "见微先受伤")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 5.8, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：齐侯伐莱；滕昭公卒而宋人围滕因其丧；晋荀林父伐陈而晋侯黑臀卒于扈乃还；卫侯郑卒；楚伐郑而晋郤缺救之", 6.0, BR, "start")

    f.concl("无自立辟")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj123a",
                     kicker="CJ123　图一 · 故事图",
                     nav='<a href="../ch/cj122.html">← 上一篇</a>｜<a href="../ch/cj123.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
