#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ066 双图：故事图（HTML·晃船的那一下）、义理图（SVG·三处分寸）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公三年：晃船的那一下",
    "sub": "名不到事未成；该断时不断",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "不雨",
         "line": "经只写「不雨」，不写「旱」。",
         "quote": "（经）三年春，王正月，不雨。",
         "note": "记事，不断灾。", "hi": True},
        {"t": "夏四月", "head": "又不雨",
         "line": "自上年十月，至此已八月。",
         "quote": "（传）自十月不雨至于五月。",
         "note": "长旱而不书旱。", "hi": True},
        {"t": "夏六月", "head": "雨；不曰旱，不为灾也",
         "line": "雨一到，灾就不成。",
         "quote": "（传）不曰旱，不为灾也。",
         "note": "名不到，事未成。", "hi": True},
        {"t": "夏", "head": "徐人取舒",
         "line": "东夷自相取。",
         "quote": "（经）徐人取舒。",
         "note": "秩序之外的另一秩序。", "hi": True},
        {"t": "秋", "head": "会于阳谷，谋伐楚也",
         "line": "第一次把「伐楚」摆上桌面。",
         "quote": "（传）秋，会于阳谷，谋伐楚也。",
         "note": "从「救」到「伐」。", "hi": True},
        {"t": "秋", "head": "江、黄与会",
         "line": "上年受盟，此年同行。",
         "quote": "（经）秋，齐侯、宋公、江人、黄人会于阳谷。",
         "note": "盟约变同盟。", "hi": True},
        {"t": "冬", "head": "来寻盟；公子友如齐莅盟",
         "line": "鲁以卿往受盟。",
         "quote": "（传）齐侯为阳谷之会，来寻盟。冬，公子友如齐莅盟。",
         "note": "把「认」做成一件差事。", "hi": True},
        {"t": "冬", "head": "楚人伐郑；郑伯欲成",
         "line": "两面受兵，求和是本能的正确。",
         "quote": "（传）楚人伐郑，郑伯欲成。",
         "note": "小国的日常。", "hi": True},
        {"t": "冬", "head": "齐方勤我，弃德不祥",
         "line": "孔叔否决了本能的正确。",
         "quote": "（传）孔叔不可，曰：齐方勤我，弃德不祥。",
         "note": "德是唯一可再生之资。", "hi": True},
        {"t": "冬", "head": "齐侯与蔡姬乘舟于囿",
         "line": "君与夫人同舟，本是私事。",
         "quote": "（传）齐侯与蔡姬乘舟于囿。",
         "note": "祸端之轻，正如玩笑之轻。", "hi": True},
        {"t": "冬", "head": "荡公；禁之，不可；公怒，归之",
         "line": "一笑、一惧、一怒。",
         "quote": "（传）荡公。公惧，变色，禁之，不可。公怒，归之。",
         "note": "以私情断公事。", "hi": True},
        {"t": "冬", "head": "未之绝也；蔡人嫁之",
         "line": "半决断，把决定权交给了别人。",
         "quote": "（传）未之绝也。蔡人嫁之。",
         "note": "明年伐蔡的引线。", "hi": True},
    ],
}


def build_svg():
    f = Fig("未之绝也", "cj066b-wei-zhi-jue-ye")

    f.t(60, 86, "一　天时：记事而不断灾", 10.5, LG, "start")
    a = [("春不雨／夏四月不雨", "八个多月"), ("六月雨", "雨至而灾免"),
         ("不曰旱，不为灾也", "名不到则事未成")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 6.9, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　谋楚：从「救」到「伐」", 10.5, LG, "start")
    b = [("会于阳谷，谋伐楚", "第一次摆上桌面"), ("江黄与会", "盟约变同盟"),
         ("公子友莅盟", "小国生存术"), ("弃德不祥", "恩是债")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.9, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.6, (OCH if i == 3 else BR))

    f.t(60, 272, "三　一舟：五步成祸", 10.5, LG, "start")
    c = [("荡公", "玩笑之轻"), ("公惧变色，禁之不可", "令不行于内"),
         ("怒而归之", "私断公"), ("未绝而人嫁", "半决断")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.6, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.6, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "史官谨守「不曰旱」，国君却「怒而归之」：一个时代的水平，看最讲究的人与最随意的人差多远", 7.4, BR, "start")

    f.concl("弃德不祥")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj066a",
                     kicker="CJ066　图一 · 故事图",
                     nav='<a href="../ch/cj065.html">← 上一篇</a>｜<a href="../ch/cj066.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
