#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ102 双图：故事图（HTML·三只黄鸟）、义理图（SVG·死而弃民）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公六年：三只黄鸟",
    "sub": "一边在立法，一边在弃民",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "蒐于夷，改蒐于董",
         "line": "换了场地，也换了元帅。",
         "quote": "（传）六年春，晋蒐于夷，舍二军……阳处父至自温，改蒐于董，易中军。",
         "note": "一句话，换手。", "hi": True},
        {"t": "春", "head": "使能，国之利也",
         "line": "用能人，是公义还是私意？",
         "quote": "（传）阳子，成季之属也，故党于赵氏，且谓赵盾能，曰：「使能，国之利也。」",
         "note": "一半对，一半私。", "hi": True},
        {"t": "春", "head": "宣子始为国政",
         "line": "九件事，写成一部法。",
         "quote": "（传）制事典，正法罪，辟狱刑，董逋逃，由质要，治旧洿，本秩礼，续常职，出滞淹。",
         "note": "从章程到用人。", "hi": True},
        {"t": "春", "head": "以为常法",
         "line": "法交出去，就不随人死。",
         "quote": "（传）既成，以授大傅阳子与大师贾佗，使行诸晋国，以为常法。",
         "note": "晋之能久在此。", "hi": True},
        {"t": "夏", "head": "秦伯任好卒",
         "line": "秦穆公走了。",
         "quote": "（传）秦伯任好卒。",
         "note": "霸业一世。", "hi": False},
        {"t": "夏", "head": "以三良为殉",
         "line": "奄息、仲行、鍼虎，一起下葬。",
         "quote": "（传）以子车氏之三子奄息、仲行、鍼虎为殉，皆秦之良也。",
         "note": "最好的三个人。", "hi": True},
        {"t": "夏", "head": "国人赋《黄鸟》",
         "line": "百姓编了一支歌。",
         "quote": "（传）国人哀之，为之赋《黄鸟》。",
         "note": "「歼我良人」。", "hi": True},
        {"t": "夏", "head": "死而弃民",
         "line": "断了。",
         "quote": "（传）君子曰：「秦穆之不为盟主也宜哉！死而弃民。」",
         "note": "死了还丢下百姓。", "hi": True},
        {"t": "夏", "head": "无法以遗后嗣",
         "line": "没留下法，还收走人。",
         "quote": "（传）今纵无法以遗后嗣，而又收其良以死，难以在上矣。",
         "note": "两种账，一起算。", "hi": True},
        {"t": "夏", "head": "不复东征",
         "line": "从此向东，再无秦师。",
         "quote": "（传）君子是以知秦之不复东征也。",
         "note": "断档比兵败更狠。", "hi": True},
        {"t": "秋", "head": "备豫不虞",
         "line": "季文子多备了一份礼。",
         "quote": "（传）文子曰：「备豫不虞，古之善教也。求而无之，实难。过求何害？」",
         "note": "最便宜的安全。", "hi": True},
        {"t": "冬", "head": "敌惠敌怨，不在后嗣",
         "line": "被辱过的人，护送了仇家的家眷。",
         "quote": "（传）臾骈曰：「敌惠敌怨，不在后嗣，忠之道也。」",
         "note": "怨可报，不可延。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一留一带：法与人的两笔账", "cj102b-si-er-qi-min")

    f.t(60, 86, "一　晋：把法交出去", 10.5, LG, "start")
    a = [("易中军", "一句话换帅"), ("九事成法", "章程到用人"),
         ("授之傅师", "法不私藏"), ("以为常法", "不随人死")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.3, (OCH if i == 3 else BR))

    f.t(60, 178, "二　秦：把人带走", 10.5, LG, "start")
    b = [("子车三良", "奄息仲行鍼虎"), ("皆秦之良", "国之所倚"),
         ("赋《黄鸟》", "歼我良人"), ("死而弃民", "断语")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　两笔账：一留，一带", 10.5, LG, "start")
    c = [("诒之法", "先王留下法度"), ("收其良", "反而收走善人"),
         ("不复东征", "人才断档"), ("备豫不虞", "弱者最便宜的安全")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：赵盾立公子雍而杀公子乐，贾季杀阳处父、奔狄；臾骈送其帑出境——晋之世卿自此分", 7.2, BR, "start")

    f.concl("死而弃民")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj102a",
                     kicker="CJ102　图一 · 故事图",
                     nav='<a href="../ch/cj101.html">← 上一篇</a>｜<a href="../ch/cj102.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
