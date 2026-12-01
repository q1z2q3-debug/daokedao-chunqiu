#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ233 双图：故事图（HTML·仇人派我去守城）、义理图（SVG·私仇不及公）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公五年：仇人派我去守城",
    "sub": "晋围柏人 · 荀寅士吉射奔齐 · 王生恶张柳朔而言诸昭子使为柏人 · 夫非而仇乎 · 私仇不及公好不废过恶不去善义之经也 · 范氏出 · 尔从主勉之 · 我将止死王生授我矣吾不可以僭之 · 遂死于柏人 · 赵鞅伐卫围中牟 · 燕姬生子不成而死 · 荼嬖 · 君之齿长矣未有大子 · 亦姑谋乐何忧于无君 · 立荼置群公子于莱 · 齐景公卒 · 五公子出奔 · 莱人之歌何党之乎 · 闰月葬齐景公 · 郑驷秦富而侈 · 嬖大夫陈卿之车服 · 郑人恶而杀之 · 不解于位民之攸塈 · 不守其位而能久者鲜矣 · 不僭不滥不敢怠皇",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "柏", "head": "晋围柏人",
         "line": "柏人是范氏最后的据点。",
         "quote": "（传）五年春，晋围柏人，",
         "note": "急。", "hi": True},
        {"t": "柏", "head": "荀寅、士吉射奔齐",
         "line": "守不住，两个大夫出奔。",
         "quote": "（传）荀寅、士吉射奔齐。",
         "note": "奔。", "hi": True},
        {"t": "柏", "head": "王生恶张柳朔，而言诸昭子",
         "line": "讨厌他，却推荐他。",
         "quote": "（传）初，范氏之臣王生恶张柳朔，言诸昭子，",
         "note": "举。", "hi": True},
        {"t": "柏", "head": "使为柏人",
         "line": "派到最险的地方去。",
         "quote": "（传）「使为柏人。",
         "note": "任。", "hi": True},
        {"t": "柏", "head": "昭子曰：夫非而仇乎",
         "line": "主人也吃了一惊。",
         "quote": "（传）昭子曰：「夫非而仇乎？」",
         "note": "疑。", "hi": True},
        {"t": "柏", "head": "私仇不及公",
         "line": "五字，一年的纲。",
         "quote": "（传）对曰：「私仇不及公，",
         "note": "经。", "hi": True},
        {"t": "柏", "head": "好不废过，恶不去善",
         "line": "喜欢别遮错，讨厌别抹好。",
         "quote": "（传）「好不废过，恶不去善，义之经也，臣敢违之？」",
         "note": "度。", "hi": True},
        {"t": "柏", "head": "及范氏出，张柳朔谓其子",
         "line": "守不住的时候，先交代儿子。",
         "quote": "（传）及范氏出，张柳朔谓其子：「尔从主，勉之。",
         "note": "嘱。", "hi": True},
        {"t": "柏", "head": "我将止死，王生授我矣",
         "line": "举荐即是托死。",
         "quote": "（传）「我将止死，王生授我矣，",
         "note": "托。", "hi": True},
        {"t": "柏", "head": "吾不可以僭之",
         "line": "不能失信于一个仇人。",
         "quote": "（传）「吾不可以僭之。」",
         "note": "信。", "hi": True},
        {"t": "柏", "head": "遂死于柏人",
         "line": "五字，无一语壮烈。",
         "quote": "（传）遂死于柏人。",
         "note": "节。", "hi": True},
        {"t": "柏", "head": "赵鞅伐卫，遂围中牟",
         "line": "因卫助范氏。",
         "quote": "（传）夏，赵鞅伐卫，范氏之故也，遂围中牟。",
         "note": "讨。", "hi": True},
        {"t": "齐", "head": "燕姬生子，不成而死",
         "line": "嫡夫人无子。",
         "quote": "（传）齐燕姬生子，不成而死，",
         "note": "阙。", "hi": True},
        {"t": "齐", "head": "鬻姒之子荼嬖",
         "line": "宠子当立未立。",
         "quote": "（传）诸子鬻姒之子荼嬖。",
         "note": "宠。", "hi": True},
        {"t": "齐", "head": "大夫曰：君之齿长矣，未有大子",
         "line": "臣下替他着急。",
         "quote": "（传）诸大夫恐其为大子也，言于公曰：「君之齿长矣，未有大子，若之何？」",
         "note": "问。", "hi": True},
        {"t": "齐", "head": "亦姑谋乐，何忧于无君",
         "line": "一个政权松手的声音。",
         "quote": "（传）公曰：「二三子间于忧虞，则有疾疢。亦姑谋乐，何忧于无君？」",
         "note": "慢。", "hi": True},
        {"t": "齐", "head": "公疾，使国惠子、高昭子立荼",
         "line": "临病才立。",
         "quote": "（传）公疾，使国惠子、高昭子立荼，",
         "note": "立。", "hi": True},
        {"t": "齐", "head": "置群公子于莱",
         "line": "不是安置，是逐。",
         "quote": "（传）「置群公子于莱。",
         "note": "逐。", "hi": True},
        {"t": "齐", "head": "秋，齐景公卒",
         "line": "在位几十年，位终而嗣乱。",
         "quote": "（传）秋，齐景公卒。",
         "note": "终。", "hi": True},
        {"t": "齐", "head": "五公子奔卫、来奔",
         "line": "嘉、驹、黔奔卫；鉏、阳生来奔。",
         "quote": "（传）冬十月，公子嘉、公子驹、公子黔奔卫，公子鉏、公子阳生来奔。",
         "note": "散。", "hi": True},
        {"t": "齐", "head": "莱人歌之：何党之乎",
         "line": "三句三问，亡国之音。",
         "quote": "（传）莱人歌之曰：「景公死乎不与埋，三军之事乎不与谋。师乎师乎，何党之乎？」",
         "note": "歌。", "hi": True},
        {"t": "齐", "head": "闰月，葬齐景公",
         "line": "经特书「闰月」，讥缓葬。",
         "quote": "（经）闰月，葬齐景公。",
         "note": "缓。", "hi": True},
        {"t": "郑", "head": "驷秦富而侈",
         "line": "有钱，也奢侈。",
         "quote": "（传）郑驷秦富而侈，嬖大夫也，",
         "note": "富。", "hi": True},
        {"t": "郑", "head": "常陈卿之车服于其庭",
         "line": "不在其位，而用其服。",
         "quote": "（传）「而常陈卿之车服于其庭。",
         "note": "僭。", "hi": True},
        {"t": "郑", "head": "郑人恶而杀之",
         "line": "罪不在富，在僭。",
         "quote": "（传）郑人恶而杀之。",
         "note": "戮。", "hi": True},
        {"t": "郑", "head": "不解于位，民之攸塈",
         "line": "子思引《大雅》。",
         "quote": "（传）子思曰：「《诗》曰：『不解于位，民之攸塈。』",
         "note": "诗。", "hi": True},
        {"t": "郑", "head": "不守其位，而能久者鲜矣",
         "line": "一句判语，压住全篇。",
         "quote": "（传）「不守其位，而能久者鲜矣。",
         "note": "断。", "hi": True},
        {"t": "余", "head": "城毗、齐侯伐宋、叔还如齐",
         "line": "鲁亦城、亦使。",
         "quote": "（经）五年春，城毗。（经）夏，齐侯伐宋。（经）冬，叔还如齐。",
         "note": "余。", "hi": True},
    ],
}


def build_svg():
    f = Fig("仇、位、歌", "cj233b-si-chou-bu-ji-gong")

    def band(y0, items, wgap, hi_idx=()):
        for i, (h, n) in enumerate(items):
            x = 60 + i * wgap
            w = wgap - 10
            och = (i in hi_idx)
            f.rect(x, y0, w, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + w / 2, y0 + 24, h, 5.4, (OCH if och else INK))
            f.t(x + w / 2, y0 + 44, n, 6.0, (OCH if och else BR))

    f.t(60, 84, "一 柏人之守", 10.5, LG, "start")
    band(94, [("恶之而举之", "反"), ("使为柏人", "任"), ("夫非而仇乎", "疑"),
              ("私仇不及公", "经"), ("恶不去善", "度"), ("我将止死", "托"),
              ("不可僭之", "信"), ("遂死于柏人", "节")], 81, (5,))

    f.t(60, 172, "二 齐景公之终", 10.5, LG, "start")
    band(182, [("未有大子", "阙"), ("亦姑谋乐", "慢"), ("立荼于疾", "立"),
               ("置群公子于莱", "逐"), ("五公子出奔", "散"), ("何党之乎", "歌")], 108)

    f.t(60, 260, "三 郑驷秦之僭", 10.5, LG, "start")
    band(270, [("嬖大夫陈卿服", "僭"), ("郑人恶而杀之", "戮"),
               ("不解于位", "诗一"), ("不守其位不久", "诗二"), ("不僭不滥", "诗三")], 130, (3,))

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "仇人举荐仇人，仇人为之死节；在位四十年的人，把继承推给了运气；不在其位的人，穿了那个位的东西。", 5.6, BR, "start")
    f.t(76, 364, "三事不同，一言可断：守位者久，僭位者不久。", 5.6, BR, "start")

    f.concl("私仇不及公")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj233a",
                     kicker="CJ233　图一 · 故事图",
                     nav='<a href="../ch/cj232.html">← 上一篇</a>｜<a href="../ch/cj233.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
