#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ038 双图：故事图（HTML·乾时与堂阜）、义理图（SVG·三忠一让）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公九年：乾时与堂阜",
    "sub": "鲁慢一步而败，齐让一位而兴",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "雍廪杀无知",
         "line": "上年末一句「无知虐于雍廪」，本年即见其报。",
         "quote": "（经）九年春，齐人杀无知。（传）九年春，雍廪杀无知。",
         "note": "一虐之报，不到一年。", "hi": True},
        {"t": "春", "head": "公及齐大夫盟于蔇：齐无君也",
         "line": "齐无君，故鲁可与大夫盟——想把公子纠送回去。",
         "quote": "（传）公及齐大夫盟于蔇，齐无君也。",
         "note": "四字交代一个制度的边界：无君则可与大夫盟。", "hi": True},
        {"t": "夏", "head": "公伐齐，纳子纠；桓公自莒先入",
         "line": "鲁送纠入齐，小白却从莒先到了。",
         "quote": "（传）夏，公伐齐，纳子纠。桓公自莒先入。",
         "note": "「先入」二字，是本年全部因果的枢。", "hi": True},
        {"t": "秋", "head": "战于乾时，我师败绩，公丧戎路",
         "line": "国君的指挥车丢了，换轻车逃回。",
         "quote": "（传）师及齐师战于乾时，我师败绩。公丧戎路，传乘而归。",
         "note": "败绩最具体的证据，是国君的车。", "hi": True},
        {"t": "秋", "head": "秦子、梁子以公旗辟于下道，皆止",
         "line": "两人举着国君的旗，把追兵引到下道，都被俘。",
         "quote": "（传）秦子、梁子以公旗辟于下道，是以皆止。",
         "note": "败军之中，犹有臣节。", "hi": True},
        {"t": "秋", "head": "鲍叔帅师来言：子纠，亲也，请君讨之",
         "line": "不自己动手：杀亲之名，请鲁国担。",
         "quote": "（传）鲍叔帅师来言曰：「子纠，亲也，请君讨之。管、召，雠也，请受而甘心焉。」",
         "note": "一个「请」字，把杀人做成了礼节。", "hi": True},
        {"t": "秋", "head": "杀子纠于生窦；召忽死之",
         "line": "鲁照办。召忽殉主。",
         "quote": "（传）乃杀子纠于生窦，召忽死之。",
         "note": "「死之」二字，是《春秋》记殉节最简的写法。", "hi": True},
        {"t": "秋", "head": "管仲请囚，鲍叔受之",
         "line": "同一件事，两种回答：一死，一囚。",
         "quote": "（传）管仲请囚，鲍叔受之。",
         "note": "史家并列而不评：节与用，都是忠的形状。", "hi": True},
        {"t": "秋", "head": "及堂阜而说之",
         "line": "到齐鲁交界的堂阜，就解其囚、悦其心。",
         "quote": "（传）及堂阜而说之。",
         "note": "「说」可读「脱」，亦可读「悦」——两义相因。", "hi": True},
        {"t": "秋", "head": "归而以告：管夷吾治于高傒，使相可也",
         "line": "荐语只六字，无一句私情。",
         "quote": "（传）归而以告曰：「管夷吾治于高傒，使相可也。」",
         "note": "他荐的不是人才，是自己的位置。", "hi": True},
        {"t": "秋", "head": "公从之",
         "line": "三个字之后，是四十年霸业。",
         "quote": "（传）公从之。",
         "note": "史家不肯添一句赞，因为赞了就小了。", "hi": True},
        {"t": "冬", "head": "浚洙",
         "line": "深挖洙水——败后自守之实。",
         "quote": "（经）冬，浚洙。",
         "note": "明年长勺之胜，就出在这一「备」字里。"},
    ],
}


def build_svg():
    f = Fig("三忠一让：乾时之后", "cj038b-san-zhong-yi-rang")

    f.t(60, 92, "一　一败一入：鲁全盘皆后于「先入」二字", 10.5, LG, "start")
    chain = [("盟于蔇", "齐无君"), ("纳子纠", "以兵送入"),
             ("桓公先入", "小白自莒先至"), ("乾时败绩", "丧戎路，杀子纠")]
    for i, (h, n) in enumerate(chain):
        x = 60 + i * 164
        f.rect(x, 104, 148, 56, stroke=BR, fill="#FCFAF6")
        f.t(x + 74, 128, h, 9.2, INK)
        f.t(x + 74, 149, n, 7.6, BR)

    f.t(60, 190, "二　四种忠，一种让", 10.5, LG, "start")
    cells = [("秦子·梁子", "以公旗辟于下道", "形忠：以身为饵"),
             ("召忽", "子纠死，死之", "节忠：以死明分"),
             ("管仲", "请囚，终为相", "用忠：以功报知"),
             ("鲍叔", "受之、荐之、让相", "让德：以位让能")]
    for i, (a, b, c) in enumerate(cells):
        x = 60 + i * 164
        f.rect(x, 200, 148, 92, stroke=BR, fill="#FCFAF6")
        f.t(x + 74, 224, a, 9.4, INK)
        f.t(x + 74, 250, b, 7.6, BR)
        f.line(x + 18, 264, x + 130, 264, dash=True)
        f.t(x + 74, 279, c, 7.8, BR)

    f.rect(60, 302, 640, 34, stroke=OCH, fill="#FBF3EC")
    f.t(76, 324, "「子纠，亲也，请君讨之」——杀亲之名推给鲁，报仇之名留齐，用人之实归己", 8.4, OCH, "start")
    f.rect(60, 368, 640, 34, stroke=BR, fill="#FCFAF6")
    f.t(76, 390, "召忽死，管仲相：忠有两种，一种守节，一种成事——史家并列，不判高下", 8.4, BR, "start")

    f.concl("守节者烈，让位者远")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj038a",
                     kicker="CJ038　图一 · 故事图",
                     nav='<a href="../ch/cj037.html">← 上一篇</a>｜<a href="../ch/cj038.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
