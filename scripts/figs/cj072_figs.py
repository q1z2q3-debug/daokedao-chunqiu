#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ072 双图：故事图（HTML·一句磨不掉的话）、义理图（SVG·斯言之玷）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公九年：一句磨不掉的话",
    "sub": "一场盟、一个死、一个诺、一个入",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "宋桓公卒，未葬而会诸侯",
         "line": "在丧称「子」：名分是时限。",
         "quote": "（传）凡在丧，王曰小童，公侯曰子。",
         "note": "称呼里有法度。", "hi": True},
        {"t": "夏", "head": "会于葵丘，寻盟且修好",
         "line": "盟不是重复签字，是重新校准。",
         "quote": "（经）公会宰周公、齐侯、宋子、卫侯、郑伯、许男、曹伯于葵丘。",
         "note": "八国会。", "hi": True},
        {"t": "夏", "head": "王使宰孔赐齐侯胙",
         "line": "祭肉分给谁，就是把谁当自家人。",
         "quote": "（传）天子有事于文武，使孔赐伯舅胙。",
         "note": "最高的亲近。", "hi": True},
        {"t": "夏", "head": "以伯舅耋老，无下拜",
         "line": "免你的礼，是恩，也是试探。",
         "quote": "（传）赐一级，无下拜。",
         "note": "受与不受，见其人。", "hi": True},
        {"t": "夏", "head": "天威不违颜咫尺，敢不下拜",
         "line": "拒一份优待，换一份名声。",
         "quote": "（传）小白余敢贪天子之命无下拜？恐陨越于下，以遗天子羞。",
         "note": "把天摆脸前，把我放最小。", "hi": True},
        {"t": "夏", "head": "下，拜，登，受",
         "line": "礼不是心情，是动作。",
         "quote": "（传）下，拜，登，受。",
         "note": "动作做完，名分落地。", "hi": True},
        {"t": "秋", "head": "凡我同盟之人，既盟之后，言归于好",
         "line": "七字盟辞，抵得上一部盟书。",
         "quote": "（传）凡我同盟之人，既盟之后，言归于好。",
         "note": "秩序靠一句可复述的话。", "hi": True},
        {"t": "秋", "head": "宰孔：不务德而勤远略；君务靖乱",
         "line": "他看穿的是晋，不是齐。",
         "quote": "（传）齐侯不务德而勤远略……君务靖乱，无勤于行。",
         "note": "力到尽头，就是德的空缺。", "hi": True},
        {"t": "秋", "head": "荀息受命：不济则以死继之",
         "line": "成则是君的福，不成则以死续。",
         "quote": "（传）臣竭其股肱之力，加之以忠贞……不济，则以死继之。",
         "note": "托孤之诺。", "hi": True},
        {"t": "秋", "head": "公家之利知无不为忠也；耦俱无猜贞也",
         "line": "一句讲做，一句讲信。",
         "quote": "（传）送往事居，耦俱无猜，贞也。",
         "note": "全书最完整的忠贞定义。", "hi": True},
        {"t": "冬", "head": "里克杀奚齐于次，又杀卓子于朝",
         "line": "杀在丧庐里，连居丧处都不放过。",
         "quote": "（经）冬，晋里克杀其君之子奚齐。／（传）荀息死之。",
         "note": "未葬，故称「君之子」。", "hi": True},
        {"t": "冬", "head": "白圭之玷尚可磨，斯言之玷不可为",
         "line": "他死的是那句话，不是某个君。",
         "quote": "（传）君子曰：斯言之玷，不可为也，荀息有焉。",
         "note": "玉可磨，言不可磨。", "hi": True},
    ],
}


def build_svg():
    f = Fig("斯言之玷", "cj072b-si-yan-zhi-dian")

    f.t(60, 86, "一　礼之言：拒优待，换名声", 10.5, LG, "start")
    a = [("赐胙，伯舅，无下拜", "恩命与试探"), ("天威不违颜咫尺", "把天摆脸前"),
         ("下，拜，登，受", "礼是动作")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 122, h, 6.9, (OCH if i == 1 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 178, "二　盟之言：一句可复述的话", 10.5, LG, "start")
    b = [("言归于好", "七字盟辞"), ("不务德而勤远略", "霸业之极限"),
         ("君务靖乱，无勤于行", "患在门内")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 7.2, INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　诺之言：兑现时比命贵", 10.5, LG, "start")
    c = [("知无不为，忠也", "讲做"), ("耦俱无猜，贞也", "讲信"),
         ("能欲复言而爱身乎", "诺与命"), ("斯言之玷，不可为也", "磨不掉的瑕")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.4, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "本年四个人的话都成了命：霸主一句保体面，盟辞一句框秩序，荀息一句换两命，夷吾一句定乱", 7.5, BR, "start")

    f.concl("斯言之玷，不可为也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj072a",
                     kicker="CJ072　图一 · 故事图",
                     nav='<a href="../ch/cj071.html">← 上一篇</a>｜<a href="../ch/cj072.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
