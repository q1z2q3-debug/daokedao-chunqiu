#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ162 双图：故事图（HTML·哭丧站哪里，求婚怎么说）、义理图（SVG·礼辞有之）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公十二年：哭丧站哪里，求婚怎么说",
    "sub": "礼辞有之 · 亲疏有位 · 一来一往",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "莒人伐我东鄙，围台",
         "line": "莒围鲁之台邑；东鄙告急。",
         "quote": "（传）十二年春，莒人伐我东鄙，围台。",
         "note": "起。", "hi": False},
        {"t": "春", "head": "救台，遂入郓",
         "line": "救人之急毕，乘势入郓——一个「遂」字，便与利缝在一处。",
         "quote": "（传）季武子救台，遂入郓。",
         "note": "便。", "hi": True},
        {"t": "春", "head": "取其钟以为公盘",
         "line": "取郓之钟熔为公室之盘：归公，故贪亦体面。",
         "quote": "（传）取其钟以为公盘。",
         "note": "取。", "hi": True},
        {"t": "夏", "head": "士鲂来聘，且拜师",
         "line": "聘问之外另带一任务：拜谢鲁出兵助晋伐郑。",
         "quote": "（传）夏，晋士鲂来聘，且拜师。",
         "note": "报一。", "hi": True},
        {"t": "秋", "head": "吴子寿梦卒",
         "line": "吴始通上国不过数年，其君卒，鲁往吊。",
         "quote": "（传）秋，吴子寿梦卒。",
         "note": "丧。", "hi": False},
        {"t": "秋", "head": "临于周庙，礼也",
         "line": "鲁为诸姬，哭于周文王庙。",
         "quote": "（传）临于周庙，礼也。",
         "note": "位一。", "hi": True},
        {"t": "秋", "head": "异姓临于外，同姓于宗庙",
         "line": "亲疏四级，四个地方——礼先标定距离。",
         "quote": "（传）凡诸侯之丧，异姓临于外，同姓于宗庙。",
         "note": "位二。", "hi": True},
        {"t": "秋", "head": "同宗于祖庙，同族于祢庙",
         "line": "同宗哭于始封君之庙，同族哭于父庙。",
         "quote": "（传）同宗于祖庙，同族于祢庙。",
         "note": "位三。", "hi": False},
        {"t": "秋", "head": "为六国，临于周公之庙",
         "line": "邢、凡、蒋、茅、胙、祭同出周公，另有其庙。",
         "quote": "（传）为邢、凡、蒋、茅、胙、祭，临于周公之庙。",
         "note": "位四。", "hi": False},
        {"t": "冬", "head": "以报晋之取郑也",
         "line": "楚子囊、秦庶长无地伐宋，师于杨梁——一年一结账。",
         "quote": "（传）冬，楚子囊、秦庶长无地伐宋，师于杨梁，以报晋之取郑也。",
         "note": "账。", "hi": True},
        {"t": "冬", "head": "灵王求后于齐",
         "line": "天子求婚，齐侯不知如何答对，问于晏桓子。",
         "quote": "（传）灵王求后于齐。齐侯问对于晏桓子。",
         "note": "问。", "hi": False},
        {"t": "冬", "head": "先王之礼辞有之",
         "line": "礼不是临场态度，是早已写好的话。",
         "quote": "（传）桓子对曰：「先王之礼辞有之。」",
         "note": "纲。", "hi": True},
        {"t": "冬", "head": "夫妇所生若而人",
         "line": "答辞须分嫡出：夫人所生者若干人。",
         "quote": "（传）「诸侯对曰：『夫妇所生若而人。』」",
         "note": "辞一。", "hi": True},
        {"t": "冬", "head": "妾妇之子若而人",
         "line": "庶出另列，不混嫡庶。",
         "quote": "（传）「『妾妇之子若而人。』」",
         "note": "辞二。", "hi": False},
        {"t": "冬", "head": "先守某公之遗女若而人",
         "line": "无女而姊妹、姑姊妹，则以先君遗女为辞。",
         "quote": "（传）「无女而有姊妹及姑姊妹，则曰：『先守某公之遗女若而人。』」",
         "note": "辞三。", "hi": True},
        {"t": "冬", "head": "齐侯许昏，王使阴里结之",
         "line": "许婚后先作口头约定，礼未行而信已立。",
         "quote": "（传）齐侯许昏，王使阴里结之。",
         "note": "约。", "hi": False},
        {"t": "冬", "head": "公如晋，朝，且拜士鲂之辱",
         "line": "你谢我出兵，我谢你下顾——账记平了。",
         "quote": "（传）公如晋，朝，且拜士鲂之辱，礼也。",
         "note": "报二。", "hi": True},
        {"t": "冬", "head": "为夫人宁，礼也",
         "line": "秦嬴归秦省母，楚遣司马子庚聘秦——一趟省亲走成两次聘问。",
         "quote": "（传）秦嬴归于楚。楚司马子庚聘于秦，为夫人宁，礼也。",
         "note": "宁。", "hi": True},
    ],
}


def build_svg():
    f = Fig("四个位置、三段辞、两次报", "cj162b-li-ci-you-zhi")

    f.t(60, 86, "一　位：哭丧四处", 10.5, LG, "start")
    a = [("异姓·于外", "疏"), ("同姓·宗庙", "亲"),
         ("同宗·祖庙", "更亲"), ("同族·祢庙", "最近")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　辞：答婚三式", 10.5, LG, "start")
    b = [("夫妇所生", "嫡"), ("妾妇之子", "庶"),
         ("先君遗女", "无女"), ("礼辞有之", "纲")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBEAE6" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 272, "三　报：往来两笔", 10.5, LG, "start")
    c = [("拜师", "我来谢"), ("拜辱", "我回谢"),
         ("为夫人宁", "聘以行礼"), ("取其钟", "反照")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBEAE6" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：吴寿梦卒而鲁临于周庙；为邢凡蒋茅胙祭六国临于周公之庙；楚秦伐宋师于杨梁以报晋取郑；齐许昏王使阴里结之", 5.6, BR, "start")

    f.concl("先王之礼辞有之")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj162a",
                     kicker="CJ162　图一 · 故事图",
                     nav='<a href="../ch/cj161.html">← 上一篇</a>｜<a href="../ch/cj162.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
