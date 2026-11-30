#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ104 双图：故事图（HTML·那一枚符节）、义理图（SVG·两枚节：一死一出）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公八年：那一枚符节",
    "sub": "一死，一走，都守住了",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "归匡、戚之田于卫",
         "line": "去岁占的地，今岁还了回去。",
         "quote": "（传）八年春，晋侯使解扬归匡、戚之田于卫。",
         "note": "结账。", "hi": True},
        {"t": "夏", "head": "秦人取武城",
         "line": "仇也在当年就报。",
         "quote": "（传）夏，秦人伐晋，取武城，以报令狐之役。",
         "note": "一报还一报。", "hi": True},
        {"t": "秋", "head": "天王崩",
         "line": "天下共主走了。",
         "quote": "（传）秋，襄王崩。",
         "note": "王纲已坠。", "hi": True},
        {"t": "冬", "head": "盟于衡雍",
         "line": "鲁君迟到的礼，用一场盟补。",
         "quote": "（传）冬，襄仲会晋赵孟，盟于衡雍，报扈之盟也。",
         "note": "补礼。", "hi": True},
        {"t": "冬", "head": "以币奔莒",
         "line": "吊丧的使者，拐去了莒国。",
         "quote": "（传）穆伯如周吊丧，不至，以币奔莒，从己氏焉。",
         "note": "去年的私事，成了今年的去处。", "hi": True},
        {"t": "冬", "head": "宋襄夫人杀三公子",
         "line": "一位夫人，动手清人。",
         "quote": "（传）夫人因戴氏之族，以杀襄公之孙孔叔、公孙钟离及大司马公子卬。",
         "note": "皆昭公之党。", "hi": True},
        {"t": "冬", "head": "司马握节以死",
         "line": "一块牌子，攥到断了气。",
         "quote": "（传）司马握节以死，故书以官。",
         "note": "断语。", "hi": True},
        {"t": "冬", "head": "效节于府人而出",
         "line": "司城先交还符节，才走出国门。",
         "quote": "（传）司城荡意诸来奔，效节于府人而出。",
         "note": "节是官的，不是人的。", "hi": True},
        {"t": "冬", "head": "以其官逆之",
         "line": "鲁君按原官接待他。",
         "quote": "（传）公以其官逆之，皆复之。亦书以官，皆贵之也。",
         "note": "天下惜其守。", "hi": True},
        {"t": "冬", "head": "狐、赵之勋，不可废也",
         "line": "老功臣的后人，还得用。",
         "quote": "（传）先克曰：「狐、赵之勋，不可废也。」从之。",
         "note": "功是人情账，也是旧秩序。", "hi": True},
        {"t": "冬", "head": "夺蒯得田于堇阴",
         "line": "同一个人，转身夺了别人的田。",
         "quote": "（传）先克夺蒯得田于堇阴。",
         "note": "最小的不义。", "hi": True},
        {"t": "冬", "head": "五大夫作乱",
         "line": "一块田，动摇了国。",
         "quote": "（传）故箕郑父、先都、士縠、梁益耳、蒯得作乱。",
         "note": "私怨成公乱。", "hi": True},
    ],
}


def build_svg():
    f = Fig("两枚节：一死一出，各守其分", "cj104b-wo-jie-yi-si")

    f.t(60, 86, "一　宋乱：党争与三具尸", 10.5, LG, "start")
    a = [("昭公失礼", "不礼于襄夫人"), ("戴族动手", "杀昭公之党"),
         ("公宫流血", "孔叔钟离司马"), ("乱及大位", "国本动摇")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.3, BR)

    f.t(60, 178, "二　两枚节：两种守", 10.5, LG, "start")
    b = [("握节以死", "节不可丢"), ("效节而出", "节不可携"),
         ("书以官", "褒在书法"), ("皆贵之也", "天下惜之")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (0, 1) else BR),
               fill=("#FBF3EC" if i in (0, 1) else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i in (0, 1) else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i in (0, 1) else BR))

    f.t(60, 272, "三　晋事：结账与生乱", 10.5, LG, "start")
    c = [("归田于卫", "去年占的今年还"), ("报扈之盟", "迟礼双倍补"),
         ("狐赵之勋", "功不可废"), ("夺田作乱", "私怨成公乱")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：天王崩而鲁使不至（穆伯以币奔莒）、螽为灾——王纲与年谷俱损", 7.2, BR, "start")

    f.concl("握节以死")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj104a",
                     kicker="CJ104　图一 · 故事图",
                     nav='<a href="../ch/cj103.html">← 上一篇</a>｜<a href="../ch/cj104.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
