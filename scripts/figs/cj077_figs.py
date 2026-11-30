#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ077 双图：故事图（HTML·两张皮）、义理图（SVG·皮之不存毛将安傅）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十四年：两张皮",
    "sub": "恩是一笔债，债可以不还，账不会消失",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "诸侯城缘陵而迁杞焉",
         "line": "救不动，就搬家。",
         "quote": "（传）十四年春，诸侯城缘陵而迁杞焉。",
         "note": "霸权的救济，常常是搬迁。", "hi": True},
        {"t": "春", "head": "不书其人，有阙也",
         "line": "不知道就说不知道。",
         "quote": "（传）不书其人，有阙也。",
         "note": "承认缺，比补齐更硬。", "hi": True},
        {"t": "夏", "head": "鄫季姬来宁，公怒，止之",
         "line": "把人不放回去。",
         "quote": "（传）鄫季姬来宁，公怒，止之，以鄫子之不朝也。",
         "note": "家事成了国事。", "hi": True},
        {"t": "夏", "head": "遇于防，而使来朝",
         "line": "见一面，换一场朝贡。",
         "quote": "（传）夏，遇于防，而使来朝。",
         "note": "婚姻是一根绳子。", "hi": True},
        {"t": "秋", "head": "沙鹿崩",
         "line": "山先响。",
         "quote": "（经）秋八月辛卯，沙鹿崩。",
         "note": "灾异是提前的钟声。", "hi": True},
        {"t": "秋", "head": "期年将有大咎，几亡国",
         "line": "人后败。",
         "quote": "（传）晋卜偃曰：期年将有大咎，几亡国。",
         "note": "山崩是征兆，不是判决。", "hi": True},
        {"t": "冬", "head": "秦饥，使乞籴于晋，晋人弗与",
         "line": "两个字，断了秦晋之好。",
         "quote": "（传）冬，秦饥，使乞籴于晋，晋人弗与。",
         "note": "同一件事，两个方向。", "hi": True},
        {"t": "冬", "head": "背施无亲，幸灾不仁，贪爱不祥，怒邻不义",
         "line": "四根柱子，一次全丢。",
         "quote": "（传）庆郑曰：背施无亲，幸灾不仁，贪爱不祥，怒邻不义。四德皆失，何以守国？",
         "note": "道德在这里是国防。", "hi": True},
        {"t": "冬", "head": "皮之不存，毛将安傅",
         "line": "那张皮早就烂了。",
         "quote": "（传）虢射曰：皮之不存，毛将安傅？",
         "note": "恩义成了破产的资产。", "hi": True},
        {"t": "冬", "head": "弃信背邻，患孰恤之",
         "line": "有难谁来救。",
         "quote": "（传）庆郑曰：弃信背邻，患孰恤之？无信患作，失援必毙。",
         "note": "失援，就是失保险。", "hi": True},
        {"t": "冬", "head": "无损于怨而厚于寇，不如勿与",
         "line": "他算得不错，只算错人。",
         "quote": "（传）虢射曰：无损于怨而厚于寇，不如勿与。",
         "note": "利害算到极处，养壮敌人。", "hi": True},
        {"t": "冬", "head": "弗听。退曰：君其悔是哉",
         "line": "提前写好的悼词。",
         "quote": "（传）弗听。退曰：君其悔是哉！",
         "note": "明年韩原，应验。", "hi": True},
    ],
}


def build_svg():
    f = Fig("皮之不存，毛将安傅", "cj077b-pi-bu-cun")

    f.t(60, 86, "一　迁与阙：救不动就搬，不知就阙", 10.5, LG, "start")
    a = [("城缘陵而迁杞", "给一国造新家"), ("不书其人，有阙也", "史官说实话"),
         ("止季姬，使她来朝", "婚姻即绳子")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 6.9, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　四德：一丢就守不住国", 10.5, LG, "start")
    b = [("背施无亲，幸灾不仁", "受恩不还，见灾则喜"), ("贪爱不祥，怒邻不义", "惜粮、激邻"),
         ("四德皆失，何以守国", "亲仁祥义")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 6.6, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　皮与毛：恩义破产之后", 10.5, LG, "start")
    c = [("所许五城，一座未与", "皮：那张空头支票"), ("籴粮之事", "毛：几车粟"),
         ("无损于怨而厚于寇", "给也不减怨"), ("失援必毙", "账还在")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "十三年秦输粟，十四年晋闭籴，十五年战于韩：恩、背、战，三年一条线", 7.6, BR, "start")

    f.concl("皮之不存，毛将安傅")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj077a",
                     kicker="CJ077　图一 · 故事图",
                     nav='<a href="../ch/cj076.html">← 上一篇</a>｜<a href="../ch/cj077.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
