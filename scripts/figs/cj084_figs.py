#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ084 双图：故事图（HTML·大旱那一年）、义理图（SVG·小国争盟祸也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十一年：大旱那一年",
    "sub": "求来的名分，是借来的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "宋人为鹿上之盟，以求诸侯于楚",
         "line": "想当盟主，却求霸主批准。",
         "quote": "（传）二十一年春，宋人为鹿上之盟，以求诸侯于楚。",
         "note": "求的是名，交出去的是实。", "hi": True},
        {"t": "春", "head": "楚人许之",
         "line": "答应得太快，要当心。",
         "quote": "（传）楚人许之。",
         "note": "你正好落进套里。", "hi": True},
        {"t": "春", "head": "小国争盟，祸也；幸而后败",
         "line": "明知必败，只求晚一点。",
         "quote": "（传）公子目夷曰：小国争盟，祸也。宋其亡乎，幸而后败。",
         "note": "把话说到最底线。", "hi": True},
        {"t": "夏", "head": "大旱。公欲焚巫尪",
         "line": "把自己的无能推给最弱的人。",
         "quote": "（传）夏，大旱。公欲焚巫尪。",
         "note": "最坏的政治。", "hi": True},
        {"t": "夏", "head": "非旱备也",
         "line": "烧人不是救灾。",
         "quote": "（传）臧文仲曰：非旱备也。",
         "note": "先把错误定性。", "hi": True},
        {"t": "夏", "head": "修城郭，贬食省用，务穑劝分",
         "line": "五条可执行的政策。",
         "quote": "（传）修城郭，贬食省用，务穑劝分，此其务也。",
         "note": "救灾第一步：上面先瘦。", "hi": True},
        {"t": "夏", "head": "天欲杀之，则如勿生；若能为旱，焚之滋甚",
         "line": "顺着对方的逻辑反打。",
         "quote": "（传）巫尪何为？天欲杀之，则如勿生；若能为旱，焚之滋甚。",
         "note": "拆得干净，因为逻辑清楚。", "hi": True},
        {"t": "夏", "head": "公从之。是岁也，饥而不害",
         "line": "荒年而民不伤。",
         "quote": "（传）公从之。是岁也，饥而不害。",
         "note": "这就是救灾的成绩单。", "hi": True},
        {"t": "秋", "head": "会于盂。子鱼曰：君欲已甚，其何以堪之",
         "line": "欲望过头，就给人递刀。",
         "quote": "（传）秋，诸侯会宋公于盂。子鱼曰：祸其在此乎！君欲已甚，其何以堪之？",
         "note": "别人就有了下手的理由。", "hi": True},
        {"t": "秋", "head": "楚执宋公以伐宋",
         "line": "请来的客人，变成人质。",
         "quote": "（经）执宋公以伐宋。",
         "note": "盟主这张牌能反着打。", "hi": True},
        {"t": "冬", "head": "会于薄以释之",
         "line": "放回来了。",
         "quote": "（传）冬，会于薄以释之。",
         "note": "一场会，一个下场。", "hi": True},
        {"t": "冬", "head": "祸犹未也，未足以惩君",
         "line": "祸还没完。",
         "quote": "（传）子鱼曰：祸犹未也，未足以惩君。",
         "note": "这个人还会再来一次。", "hi": True},
    ],
}


def build_svg():
    f = Fig("小国争盟，祸也", "cj084b-xiao-guo-zheng-meng")

    f.t(60, 86, "一　争：求来的名分，是借来的", 10.5, LG, "start")
    a = [("鹿上之盟，求诸侯于楚", "拿名分换实"), ("楚人许之", "答应得太快"),
         ("小国争盟，祸也", "位与力不配")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 6.5, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　灾：烧人不是救灾，五事才是", 10.5, LG, "start")
    b = [("公欲焚巫尪", "推给最弱者"), ("修城郭，贬食省用", "上面先瘦"),
         ("务穑劝分", "劝有余者分"), ("饥而不害", "成绩单")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.0, (OCH if i == 0 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 0 else BR))

    f.t(60, 272, "三　执：欲望过头，别人就有了刀", 10.5, LG, "start")
    c = [("君欲已甚", "谁受得了"), ("执宋公以伐宋", "客人变人质"),
         ("会于薄以释之", "放你一马"), ("祸犹未也", "还没到头")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "宋襄求名而失身，鲁僖救灾而免祸：对「欲」的处理，分出两种结局", 7.7, BR, "start")

    f.concl("小国争盟，祸也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj084a",
                     kicker="CJ084　图一 · 故事图",
                     nav='<a href="../ch/cj083.html">← 上一篇</a>｜<a href="../ch/cj084.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
