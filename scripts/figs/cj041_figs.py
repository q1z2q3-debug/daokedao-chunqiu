#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ041 双图：故事图（HTML·一秋之乱）、义理图（SVG·恶一也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十二年：一秋之乱",
    "sub": "一人之力能弑君，两国之门终不藏",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "纪叔姬归于酅",
         "line": "纪国已亡，叔姬归纪季之邑酅——亡国之女最后的位置。",
         "quote": "（经）十有二年春，王三月，纪叔姬归于酅。",
         "note": "一「归」字，是全书对亡国之人最克制的一笔。"},
        {"t": "夏", "head": "夏四月——经独书月，无一事",
         "line": "无事而存月，是《春秋》的「阙文」之例。",
         "quote": "（经）夏四月。",
         "note": "原简残缺，史官不敢补。", "hi": True},
        {"t": "秋", "head": "宋万弑闵公于蒙泽",
         "line": "八月甲午，宋之大夫南宫万弑其君捷。",
         "quote": "（经）秋八月甲午，宋万弑其君捷，及大夫仇牧。（传）宋万弑闵公于蒙泽。",
         "note": "直称君名，是弑君之书法。", "hi": True},
        {"t": "秋", "head": "遇仇牧于门，批而杀之",
         "line": "一掌而死。经以「及」字连书，褒其能死君难。",
         "quote": "（传）遇仇牧于门，批而杀之。",
         "note": "「及」字，把大夫与君连在一起。", "hi": True},
        {"t": "秋", "head": "又杀大宰督于东宫之西",
         "line": "弑君者顺手又杀一卿——乱之无择。",
         "quote": "（传）遇大宰督于东宫之西，又杀之。",
         "note": "经不书督，以其不与君同难。", "hi": True},
        {"t": "秋", "head": "立子游；群公子奔萧，御说奔亳",
         "line": "无君而私立；诸公子各奔一邑。",
         "quote": "（传）立子游。群公子奔萧，公子御说奔亳。",
         "note": "奔者，后来讨乱之本。"},
        {"t": "秋", "head": "南宫牛、猛获帅师围亳",
         "line": "乱党围御说于亳——矛头直指最贤的那一位。",
         "quote": "（传）南宫牛、猛获帅师围亳。",
         "note": "上年臧孙达说「是宜为君」，本年乱党先围之。", "hi": True},
        {"t": "冬", "head": "五族以曹师伐之",
         "line": "萧叔大心与戴、武、宣、穆、庄之族，借曹国之师。",
         "quote": "（传）冬十月，萧叔大心及戴、武、宣、穆、庄之族以曹师伐之。",
         "note": "公室已无人：讨乱靠族与邑。", "hi": True},
        {"t": "冬", "head": "杀牛于师，杀子游于宋，立桓公",
         "line": "军前杀其子，都中杀所立之君，然后立御说。",
         "quote": "（传）杀南宫牛于师，杀子游于宋，立桓公。",
         "note": "乱平而君立，宋始复振。", "hi": True},
        {"t": "冬", "head": "南宫万奔陈，辇其母，一日而至",
         "line": "用车载母，自己挽车，一日行二百六十里。",
         "quote": "（传）猛获奔卫。南宫万奔陈，以乘车辇其母，一日而至。",
         "note": "六个字写其力，也写其急。", "hi": True},
        {"t": "冬", "head": "宋请猛获于卫；石祁子曰：天下之恶一也",
         "line": "「恶于宋而保于我，保之何补？得一夫而失一国，与恶而弃好，非谋也。」",
         "quote": "（传）石祁子曰：「不可。天下之恶一也，恶于宋而保于我，保之何补？得一夫而失一国，与恶而弃好，非谋也。」卫人归之。",
         "note": "不问恩，只问益：把道德算成政治账。", "hi": True},
        {"t": "冬", "head": "陈以赂请万：妇人饮之酒，犀革裹之",
         "line": "知其力大，故不以力取；以柔制刚，以革防脱。",
         "quote": "（传）亦请南宫万于陈，以赂。陈人使妇人饮之酒，而以犀革裹之。",
         "note": "知彼之极，是选对工具。", "hi": True},
        {"t": "冬", "head": "比及宋，手足皆见；宋人皆醢之",
         "line": "犀革已裂，手脚露出——罪无可遁。",
         "quote": "（传）比及宋，手足皆见。宋人皆醢之。",
         "note": "力能行二百六十里，终不能自藏一步。", "hi": True},
    ],
}


def build_svg():
    f = Fig("恶一也：乱、讨、归", "cj041b-e-yi-ye")

    f.t(60, 82, "一　一秋之乱：弑君、杀二卿、立庶、围亳", 10.5, LG, "start")
    a = [("弑闵公", "于蒙泽"), ("批杀仇牧", "一掌，经书「及」"), ("又杀大宰督", "经不书"),
         ("立子游", "群公子奔萧"), ("围亳", "牛与猛获")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 128
        hi = (i == 1)
        f.rect(x, 102, 120, 58, stroke=(OCH if hi else BR), fill=("#FBF3EC" if hi else "#FCFAF6"))
        f.t(x + 60, 126, h, 8.6, (OCH if hi else INK))
        f.t(x + 60, 148, n, 7.2, (OCH if hi else BR))

    f.t(60, 180, "二　讨乱与立君：族与邑，而非君", 10.5, LG, "start")
    b = [("五族以曹师", "戴武宣穆庄"), ("杀南宫牛", "于师"), ("杀子游", "于宋"),
         ("立桓公", "御说是也"), ("猛获奔卫", "万奔陈")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 128
        f.rect(x, 192, 120, 58, stroke=BR, fill="#FCFAF6")
        f.t(x + 60, 216, h, 8.6, INK)
        f.t(x + 60, 238, n, 7.2, BR)

    f.t(60, 268, "三　两处不保恶", 10.5, LG, "start")
    c = [("卫：石祁子", "天下之恶一也", "得一夫而失一国，与恶而弃好，非谋也"),
         ("陈：以赂请之", "妇人饮之酒，犀革裹之", "比及宋，手足皆见——力大而不可藏")]
    for i, (a1, a2, a3) in enumerate(c):
        x = 60 + i * 320
        f.rect(x, 280, 300, 90, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 304, a1, 9.2, INK)
        f.t(x + 150, 328, a2, 7.8, BR)
        f.t(x + 150, 352, a3, 7.2, BR)

    f.rect(60, 380, 640, 32, stroke=OCH, fill="#FBF3EC")
    f.t(76, 401, "宋人皆醢之——写其能者辇母二百六十里，写其尽者手足露于革外", 8.6, OCH, "start")

    f.concl("恶无国界，暴不终藏")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj041a",
                     kicker="CJ041　图一 · 故事图",
                     nav='<a href="../ch/cj040.html">← 上一篇</a>｜<a href="../ch/cj041.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
