#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ044 双图：故事图（HTML·始霸之年）、义理图（SVG·名与隙）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十五年：始霸之年",
    "sub": "传祇十九字，而以一「始」、一「间」评一代之兴",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "复会焉：五国之君再席于鄄",
         "line": "去年冬已会于鄄，本年春再会。",
         "quote": "（经）十有五年春，齐侯、宋公、陈侯、卫侯、郑伯会于鄄。",
         "note": "一会为事，两会为制。「复」字，把偶然变成常例。", "hi": True},
        {"t": "春", "head": "齐始霸也",
         "line": "三个字，加一个「始」——霸之名，于此年立。",
         "quote": "（传）十五年春，复会焉，齐始霸也。",
         "note": "北杏是事，鄄是名。名不是打出来的，是坐出来的。", "hi": True},
        {"t": "春", "head": "始者，既许其名，又限其分",
         "line": "不曰「齐霸」，而曰「齐始霸」。",
         "quote": "（传）……齐始霸也。",
         "note": "本年所立者名，所固者未固。", "hi": True},
        {"t": "夏", "head": "夫人姜氏如齐",
         "line": "文姜再适齐，经书之，传不释。",
         "quote": "（经）夏，夫人姜氏如齐。（传无）",
         "note": "传不释，是不必释：礼文掩实迹，读经者自知。", "hi": True},
        {"t": "秋", "head": "诸侯为宋伐郳",
         "line": "郳，附庸小国，宋之怨；动五国之师。",
         "quote": "（传）秋，诸侯为宋伐郳。",
         "note": "霸的第一笔支出，买的是「诸侯肯用我」。", "hi": True},
        {"t": "秋", "head": "郑人间之",
         "line": "诸侯之师一出境，郑即乘其隙。",
         "quote": "（传）郑人间之而侵宋。",
         "note": "「间」字极准：霸旗才立，隙已开了。", "hi": True},
        {"t": "秋", "head": "郑人侵宋",
         "line": "不宣而兵，深入其境而不掠。",
         "quote": "（经）郑人侵宋。",
         "note": "宋师从征在外，宋国空虚——最经济的一次出手。", "hi": True},
        {"t": "冬", "head": "冬十月",
         "line": "无事而书时，三字而已。",
         "quote": "（经）冬，十月。",
         "note": "「时不空过」；不书「王正月」，见王正之失。", "hi": True},
        {"t": "断", "head": "名成于会，隙生于间",
         "line": "许其名于前，即揭其隙于后。",
         "quote": "（传）复会焉，齐始霸也。……郑人间之而侵宋。",
         "note": "一句话里，既有褒，也有忧。", "hi": True},
    ],
}


def build_svg():
    f = Fig("名成于会，隙生于间", "cj044b-ming-yu-xi")

    f.t(60, 86, "一　事、名、断：霸之三阶", 10.5, LG, "start")
    a = [("北杏之会（庄十三）", "以平宋乱——事"), ("鄄之复会（本年）", "五国同席——名"),
         ("齐始霸也", "传文之断——始")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 8.4, INK)
        f.t(x + 98, 146, n, 7.2, BR)

    f.t(60, 178, "二　名立而隙开", 10.5, LG, "start")
    b = [("诸侯为宋伐郳", "五国之师出境"), ("郑人间之", "乘其隙"), ("郑人侵宋", "宋空而无救")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 8.6, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 7.2, (OCH if i == 1 else BR))

    f.t(60, 272, "三　礼文与实迹", 10.5, LG, "start")
    c = [("夫人姜氏如齐", "经书之：归宁之礼"), ("传不释此条", "礼文掩实迹，读者自知")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 320
        f.rect(x, 284, 300, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 308, h, 8.6, INK)
        f.t(x + 150, 332, n, 7.2, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "冬十月——无事而书时，不书「王正月」；三字之中，一严一忧", 8.4, BR, "start")

    f.concl("名成于会，隙生于间")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj044a",
                     kicker="CJ044　图一 · 故事图",
                     nav='<a href="../ch/cj043.html">← 上一篇</a>｜<a href="../ch/cj044.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
