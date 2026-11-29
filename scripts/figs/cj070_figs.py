#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ070 双图：故事图（HTML·一个人值一座城）、义理图（SVG·招携怀远）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公七年：一个人值一座城",
    "sub": "既不能强，又不能弱",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐人伐郑",
         "line": "逃首止之盟，第二年的兵来了。",
         "quote": "（经）七年春，齐人伐郑。",
         "note": "盟的债，分期还。", "hi": True},
        {"t": "春", "head": "心则不竞，何惮于病",
         "line": "既不能强，又不能弱，所以毙也。",
         "quote": "（传）孔叔言于郑伯曰：既不能强，又不能弱，所以毙也。",
         "note": "弱不可耻，不认弱才可耻。", "hi": True},
        {"t": "春", "head": "吾知其所由来矣，姑少待我",
         "line": "君说「我知道」，却不说怎么办。",
         "quote": "（传）公曰：吾知其所由来矣，姑少待我。",
         "note": "他在等一个台阶。", "hi": True},
        {"t": "春", "head": "朝不及夕，何以待君",
         "line": "早上保不住晚上，等不起。",
         "quote": "（传）对曰：朝不及夕，何以待君？",
         "note": "危机里最贵的是时间。", "hi": True},
        {"t": "夏", "head": "郑杀申侯以说于齐",
         "line": "杀一人以买一国。",
         "quote": "（经）郑杀其大夫申侯。（传）且用陈辕涛涂之谮也。",
         "note": "一半给齐看，一半还旧账。", "hi": True},
        {"t": "夏", "head": "文王与璧而遣之",
         "line": "唯我知女，女专利而不厌。",
         "quote": "（传）文王将死，与之璧，使行……后之人将求多于女，女必不免。",
         "note": "纵容是负债。", "hi": True},
        {"t": "夏", "head": "知臣莫若君",
         "line": "识人，要等结果出来才被承认。",
         "quote": "（传）子文闻其死也，曰：知臣莫若君。弗可改也已。",
         "note": "预言与追认。", "hi": True},
        {"t": "秋", "head": "盟于宁母，谋郑故也",
         "line": "招携以礼，怀远以德。",
         "quote": "（传）管仲言于齐侯曰：德礼不易，无人不怀。",
         "note": "这两样不快，但不会崩。", "hi": True},
        {"t": "秋", "head": "诸侯官受方物",
         "line": "礼落到账面上。",
         "quote": "（传）齐侯修礼于诸侯，诸侯官受方物。",
         "note": "礼是一套可执行的供给关系。", "hi": True},
        {"t": "秋", "head": "我以郑为内臣",
         "line": "太子把一国换成自己一位。",
         "quote": "（传）君若去之以为成，我以郑为内臣。",
         "note": "卖国，换门票。", "hi": True},
        {"t": "秋", "head": "记奸之位，君盟替矣",
         "line": "史册一落笔，信用就定价。",
         "quote": "（传）会而列奸，何以示后嗣？……作而不记，非盛德也。",
         "note": "遮丑，是另一种丑。", "hi": True},
        {"t": "冬", "head": "齐侯辞焉，郑伯请盟；惠王崩而告难",
         "line": "舍一次，得一年。",
         "quote": "（传）齐侯辞焉。子华由是得罪于郑。……不发丧而告难于齐。",
         "note": "盛中之忧，全在账上。", "hi": True},
    ],
}


def build_svg():
    f = Fig("招携怀远", "cj070b-zhao-xie-huai-yuan")

    f.t(60, 86, "一　强弱：两头不肯，是死法", 10.5, LG, "start")
    a = [("心则不竞，何惮于病", "心不强，何必怕屈"), ("既不能强，又不能弱", "所以毙也"),
         ("朝不及夕，何以待君", "等，是最奢侈的动作")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 122, h, 6.8, (OCH if i == 1 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 178, "二　申侯：纵容是负债，换人即到期", 10.5, LG, "start")
    b = [("女专利而不厌", "本性，君也知道"), ("后之人求多于女", "换一个人，账重算"),
         ("知臣莫若君", "预言与追认")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 7.0, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　德与礼：招携怀远，不变之常数", 10.5, LG, "start")
    c = [("招携以礼", "离心者"), ("怀远以德", "远方者"),
         ("会而列奸，君盟替矣", "史册定价"), ("三良为政，未可间也", "人才即国防")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.4, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "当期可赢、长期必输：拒子华而郑自来盟——不要眼前小利，才收得住长远的盟", 7.6, BR, "start")

    f.concl("招携以礼，怀远以德")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj070a",
                     kicker="CJ070　图一 · 故事图",
                     nav='<a href="../ch/cj069.html">← 上一篇</a>｜<a href="../ch/cj070.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
