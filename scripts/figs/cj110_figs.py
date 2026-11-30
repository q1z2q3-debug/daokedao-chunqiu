#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ110 双图：故事图（HTML·八百辆兵车退回来了）、义理图（SVG·力与理）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十四年：八百辆兵车，退回来了",
    "sub": "一句话，退了一支诸侯之师",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "顷王崩而不赴",
         "line": "王室里争政，连丧都不报。",
         "quote": "（传）十四年春，顷王崩。周公阅与王孙苏争政，故不赴。",
         "note": "不告，则不书。", "hi": True},
        {"t": "春", "head": "惩不敬也",
         "line": "史笔的规矩，写在四个字里。",
         "quote": "（传）凡崩、薨，不赴则不书；祸、福，不告亦不书。惩不敬也。",
         "note": "敬是史的门槛。", "hi": True},
        {"t": "春", "head": "吊焉不敬，南鄙被伐",
         "line": "一次吊丧的失礼，换来一场仗。",
         "quote": "（传）邾文公之卒也，公使吊焉，不敬。邾人来讨，伐我南鄙。",
         "note": "小礼，大祸。", "hi": True},
        {"t": "夏", "head": "叔姬无宠，舍无威",
         "line": "君位的基础，母子两个人都不牢。",
         "quote": "（传）子叔姬妃齐昭公，生舍。叔姬无宠，舍无威。",
         "note": "位之不稳，先见于内。", "hi": True},
        {"t": "夏", "head": "骤施于国，贷于公有司",
         "line": "商人耗尽家财，还借公家的钱买人心。",
         "quote": "（传）公子商人骤施于国，而多聚士，尽其家，贷于公有司以继之。",
         "note": "篡弑的财政学。", "hi": True},
        {"t": "秋", "head": "商人弑舍而让元",
         "line": "杀了国君，再把位子让给哥哥。",
         "quote": "（传）秋七月乙卯夜，齐商人弑舍而让元。",
         "note": "让位是试探，也是自保。", "hi": True},
        {"t": "秋", "head": "尔求之久矣，尔为之",
         "line": "元不接受：你要的位子，你自己坐。",
         "quote": "（传）元曰：「尔求之久矣。我能事尔，尔不可使多蓄憾，将免我乎？尔为之。」",
         "note": "懂人心的人不接。", "hi": True},
        {"t": "秋", "head": "星孛入于北斗",
         "line": "一颗彗星进了北斗。",
         "quote": "（传）有星孛入于北斗，周内史叔服曰：「不出七年，宋、齐、晋之君皆将死乱。」",
         "note": "天象被读成政事。", "hi": True},
        {"t": "秋", "head": "八百乘纳捷菑",
         "line": "晋国送人回国，兵车八百辆。",
         "quote": "（传）晋赵盾以诸侯之师八百乘纳捷菑于邾。",
         "note": "力气到了极处。", "hi": True},
        {"t": "秋", "head": "齐出貜且长",
         "line": "邾人只说了一句：那个年长。",
         "quote": "（传）邾人辞曰：「齐出貜且长。」",
         "note": "一句有理的话。", "hi": True},
        {"t": "秋", "head": "辞顺而弗从，不祥",
         "line": "赵盾退兵。",
         "quote": "（传）宣子曰：「辞顺而弗从，不祥。」乃还。",
         "note": "断语。", "hi": True},
        {"t": "秋", "head": "不义宋公而出",
         "line": "宋国一位边境小官，辞卿而去。",
         "quote": "（传）宋高哀为萧封人，以为卿，不义宋公而出，遂来奔。书曰「宋子哀来奔」，贵之也。",
         "note": "士可以走，不可以不义。", "hi": True},
    ],
}


def build_svg():
    f = Fig("八百乘与一句话：力与理", "cj110b-ci-shun-er-fu-cong")

    f.t(60, 86, "一　齐：人心买出来，君位杀出来", 10.5, LG, "start")
    a = [("无宠无威", "位基不牢"), ("骤施聚士", "买人心"),
         ("贷公财", "借公家的钱"), ("弑舍让元", "让是试探")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.3, (OCH if i == 3 else BR))

    f.t(60, 178, "二　晋：八百乘遇一句话", 10.5, LG, "start")
    b = [("纳捷菑", "诸侯之师八百乘"), ("邾人之辞", "齐出貜且长"),
         ("辞顺", "理在对方口中"), ("乃还", "力收回手里")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (2, 3) else BR),
               fill=("#FBF3EC" if i in (2, 3) else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i in (2, 3) else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i in (2, 3) else BR))

    f.t(60, 272, "三　礼、天、义：三把尺", 10.5, LG, "start")
    c = [("吊而不敬", "小礼大祸"), ("星孛入斗", "天戒七年"),
         ("不义而去", "士之底线"), ("平王室", "王纲之坠")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：楚二子作乱杀子孔、挟君出郢而被诱杀；穆伯复而去，卒于齐而葬不许；齐执单伯与子叔姬", 7.0, BR, "start")

    f.concl("辞顺而弗从，不祥")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj110a",
                     kicker="CJ110　图一 · 故事图",
                     nav='<a href="../ch/cj109.html">← 上一篇</a>｜<a href="../ch/cj110.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
