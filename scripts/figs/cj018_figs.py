#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ018 双图：故事图（HTML·四种不正之取）、义理图（SVG·四级台阶）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公七年：四种不正之取",
    "sub": "焚物、贱名、背约、诱杀——从物到人，四级台阶",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春二月", "head": "焚咸丘：火田尽物",
         "line": "二月己亥，焚咸丘。焚者，烧草莱以驱禽兽而猎，非焚邑。林烧了，兽尽了。",
         "quote": "七年春，二月己亥，焚咸丘。",
         "note": "这不是打猎，是把猎场当一次性资源用。取尽者无遗。"},
        {"t": "春", "head": "谷伯绥、邓侯吾离来朝：两国之君，远来求通",
         "line": "谷、邓二君来朝鲁。两个小国，远在汉水之上，无力自通于大国，只能来朝。",
         "quote": "夏，谷伯绥来朝。邓侯吾离来朝。",
         "note": "上年讲「名」，本年名就成了刑具。无力加兵，就先加名。"},
        {"t": "春", "head": "传曰：「名，贱之也」",
         "line": "经书其名而不书褒辞。传一句点破：称他们的名字，是轻贱他们。",
         "quote": "七年春，谷伯、邓侯来朝。名，贱之也。",
         "note": "贱的不是他们的人，是他们的「来朝」。一个动作若只为求存而无礼义，给它一个名字就是给它一个判决。", "hi": True},
        {"t": "夏", "head": "盟、向求成于郑，既而背之",
         "line": "盟、向二邑向郑求成，不久又背弃。「既而」二字，就是全部判词。",
         "quote": "夏，盟、向求成于郑，既而背之。",
         "note": "求成之时是真求，背之之时也是真背。传不评对错，只放两个转折字。"},
        {"t": "秋", "head": "郑齐卫伐盟向；王迁其民于郏",
         "line": "三国伐之，周王不救，只把盟、向的百姓迁到郏地。地还在，人没有了。",
         "quote": "秋，郑人、齐人、卫人伐盟、向。王迁盟、向之民于郏。",
         "note": "背约的代价，最后落在百姓身上：他们被从自己的土地上迁走。", "hi": True},
        {"t": "冬", "head": "曲沃伯诱晋小子侯，杀之",
         "line": "曲沃武公诱骗晋小子侯而杀之。桓二年师服说「本既弱矣」，此年兑成了人命。",
         "quote": "冬，曲沃伯诱晋小子侯，杀之。",
         "note": "三代晋君，一获一杀，曲沃的路只剩最后一步。绕开的正面，最后都要在正面补一次。", "hi": True},
        {"t": "本年", "head": "收束：一条路数",
         "line": "焚是取尽，贱是取辱，背是取便，诱是取命。四件事彼此无关，手法却是一路：都不正面取。",
         "quote": "——",
         "note": "从物到名到约到人，一级比一级重，成本也一级比一级高。"},
    ],
}


def build_svg():
    f = Fig("四级台阶：从焚物到杀人", "cj018b-si-ji-tai-jie")

    f.t(60, 96, "四种不正之取——逐级上升", 10.5, LG, "start")
    steps = [("焚咸丘", "对　物", "取尽无遗"),
             ("名，贱之", "对　名", "以名行罚"),
             ("盟向背之", "对　约", "求成复背"),
             ("曲沃诱杀", "对　人", "诱而取命")]
    base = 372
    for i, (head, obj, y2) in enumerate(steps):
        h = 92 + i * 26
        x = 60 + i * 152
        f.rect(x, base - h, 140, h, stroke=BR, fill="#FCFAF6" if i < 3 else "#FBF3EC")
        col = INK if i < 3 else OCH
        f.t(x + 70, base - h + 30, head, 12.5, col, "middle")
        f.t(x + 70, base - h + 58, obj, 9.5, BR, "middle")
        f.t(x + 70, base - h + 82, y2, 9.5, BR, "middle")

    f.line(60, base, 700, base, BR, 0.8)
    f.t(60, 396, "轻　——　——　——　——　重", 9, LG, "start")
    f.t(60, 418, "火田尽物　　书名示贬　　求成复背　　诈取其国", 9, BR, "start")

    f.concl("不正面取者，终须正面补")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj018a",
                     kicker="CJ018　图一 · 故事图",
                     nav='<a href="../ch/cj017.html">← 上一篇</a>｜<a href="../ch/cj018.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
