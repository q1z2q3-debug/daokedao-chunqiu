#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ121 双图：故事图（HTML·不写的那一行）、义理图（SVG·讳之也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公七年：不写的那一行",
    "sub": "两件没做的事、一次被扣、一个「讳」字",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "卫孙桓子来盟",
         "line": "卫国第一次派人来通好。",
         "quote": "（传）七年春，卫孙桓子来盟，始通，且谋会晋也。",
         "note": "通好，为的是赴会。", "hi": False},
        {"t": "夏", "head": "公会齐侯伐莱",
         "line": "跟着齐国去打莱国，事先并不知道。",
         "quote": "（传）夏，公会齐侯伐莱，不与谋也。",
         "note": "跟着走，不等于共谋。", "hi": True},
        {"t": "夏", "head": "与谋曰及，不与谋曰会",
         "line": "史书一个字，分出两种责任。",
         "quote": "（传）凡师出，与谋曰及，不与谋曰会。",
         "note": "一字之差，即责任之差。", "hi": True},
        {"t": "秋", "head": "赤狄取向阴之禾",
         "line": "不打城，只抢庄稼。",
         "quote": "（传）赤狄侵晋，取向阴之禾。",
         "note": "最伤民的战法。", "hi": False},
        {"t": "冬", "head": "郑及晋平，公子宋之谋",
         "line": "郑国转向晋，靠一个人策划。",
         "quote": "（传）郑及晋平，公子宋之谋也，故相郑伯以会。",
         "note": "牵线者担相礼之责。", "hi": False},
        {"t": "冬", "head": "王叔桓公临之",
         "line": "周卿士坐在盟坛上，商量对付不和的人。",
         "quote": "（传）冬，盟于黑壤，王叔桓公临之，以谋不睦。",
         "note": "周衰而礼的场面还在。", "hi": True},
        {"t": "冬", "head": "公不朝焉，又不使大夫聘",
         "line": "晋君新立，鲁公既没去朝，也没派人问。",
         "quote": "（传）晋侯之立也，公不朝焉，又不使大夫聘。",
         "note": "两件该做的事，都没做。", "hi": True},
        {"t": "冬", "head": "晋人止公于会",
         "line": "于是在黑壤的会上，鲁公被扣下了。",
         "quote": "（传）晋人止公于会。",
         "note": "失礼的账，当面就收。", "hi": True},
        {"t": "冬", "head": "盟于黄父，以赂免",
         "line": "诸侯去黄父盟誓，鲁公送礼才回来。",
         "quote": "（传）盟于黄父，公不与盟，以赂免。",
         "note": "钱能赎身，赎不回体面。", "hi": True},
        {"t": "冬", "head": "故黑壤之盟不书，讳之也",
         "line": "经里只有「会」，没有「盟」。",
         "quote": "（传）故黑壤之盟不书，讳之也。",
         "note": "不写，也是一种写法。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三支笔：书过·不隐·讳", "cj121b-hui-zhi-ye")

    f.t(60, 86, "一　会：一字分责", 10.5, LG, "start")
    a = [("公会齐侯伐莱", "跟着出征"), ("不与谋也", "未与其谋"),
         ("与谋曰及", "共谋之书"), ("不与谋曰会", "随行之书")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.2, BR)

    f.t(60, 178, "二　止：不朝不聘之账", 10.5, LG, "start")
    b = [("公不朝焉", "新君即位"), ("不使大夫聘", "又失一问"),
         ("晋人止公", "扣于会上"), ("以赂免", "送礼乃归")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.2, (OCH if i == 3 else BR))

    f.t(60, 272, "三　讳：空白也是史", 10.5, LG, "start")
    c = [("盟于黄父", "公不与盟"), ("只书曰会", "讳去盟字"),
         ("讳之也", "为君隐耻"), ("三种笔", "书过·不隐·讳")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 5.6, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：卫孙桓子来盟始通而谋会晋；赤狄侵晋取向阴之禾；郑及晋平，公子宋相郑伯以会；王叔桓公临盟，以谋不睦", 6.4, BR, "start")

    f.concl("讳之也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj121a",
                     kicker="CJ121　图一 · 故事图",
                     nav='<a href="../ch/cj120.html">← 上一篇</a>｜<a href="../ch/cj121.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
