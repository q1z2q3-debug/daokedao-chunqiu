#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ048 双图：故事图（HTML·一扇门）、义理图（SVG·闭门与开门）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十九年：一扇门",
    "sub": "忠者闭门，乱者开门；门之所守不在木，在人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "楚子御巴人，大败于津",
         "line": "上年的巴人伐楚，打到楚家门口，楚子迎战而败。",
         "quote": "（传）十九年春，楚子御之，大败于津。",
         "note": "败在自家门口，这一败就不好看了。", "hi": True},
        {"t": "春", "head": "还，鬻拳弗纳",
         "line": "守门的人不开门。楚王在城门外站着。",
         "quote": "（传）还，鬻拳弗纳。",
         "note": "不是无礼，是军法：败军之将不入宗庙。", "hi": True},
        {"t": "春", "head": "遂伐黄，败黄师于碏陵",
         "line": "被拒之后，他不争门，去打一仗。",
         "quote": "（传）遂伐黄，败黄师于碏陵。",
         "note": "他要的不是进城，是「有资格进城」。", "hi": True},
        {"t": "夏", "head": "还及湫，有疾；六月庚申卒",
         "line": "胜与死，同一条路。",
         "quote": "（传）还，及湫，有疾。夏六月庚申卒。",
         "note": "一扇门，逼出一个胜仗，也逼出一条死路。", "hi": True},
        {"t": "初", "head": "强谏：临之以兵，惧而从之",
         "line": "楚子不听劝，鬻拳拿起武器对着他。",
         "quote": "（传）初，鬻拳强谏楚子，楚子弗从，临之以兵，惧而从之。",
         "note": "臣以兵加君，是礼法之极罪。", "hi": True},
        {"t": "初", "head": "「吾惧君以兵，罪莫大焉」——遂自刖",
         "line": "他不给君主动手的机会，把处分权收在自己手里。",
         "quote": "（传）鬻拳曰：「吾惧君以兵，罪莫大焉。」遂自刖也。",
         "note": "以刑自任，是古代臣子最极端的一种自律。", "hi": True},
        {"t": "初", "head": "楚人以为大阍，谓之大伯，使其后掌之",
         "line": "断足之人，守完整的门；子孙世袭此职。",
         "quote": "（传）楚人以为大阍，谓之大伯，使其后掌之。",
         "note": "守门不是差事，是身份。", "hi": True},
        {"t": "夏", "head": "葬诸夕室，亦自杀也，而葬于绖皇",
         "line": "他把国君葬好，自己死在墓门前。",
         "quote": "（传）鬻拳葬诸夕室，亦自杀也，而葬于绖皇。",
         "note": "守门到死，连坟也守在门边。", "hi": True},
        {"t": "初", "head": "惠王四夺：圃、宫、田、秩",
         "line": "夺蒍国之圃、边伯之宫、子禽祝跪与詹父之田、膳夫之秩。",
         "quote": "（传）取蒍国之圃以为囿……王夺子禽祝跪与詹父田，而收膳夫之秩。",
         "note": "夺取从来不是一个人的事，是一串人的事。", "hi": True},
        {"t": "秋", "head": "五大夫奉子颓以伐王，不克，出奔温",
         "line": "蒍国、边伯、石速、詹父、子禽祝跪，因苏氏作乱。",
         "quote": "（传）故蒍国、边伯、石速、詹父、子禽祝跪作乱，因苏氏。秋，五大夫奉子颓以伐王，不克，出奔温。",
         "note": "被夺者的合股。", "hi": True},
        {"t": "冬", "head": "苏子奉子颓奔卫；卫师、燕师伐周；立子颓",
         "line": "有门无人，门同虚设。",
         "quote": "（传）苏子奉子颓以奔卫。卫师、燕师伐周。冬，立子颓。",
         "note": "书「立」不书「废」，是给周室留最后一点体面。", "hi": True},
        {"t": "断", "head": "忠者闭门，乱者开门",
         "line": "君子曰：「谏以自纳于刑，刑犹不忘纳君于善。」",
         "quote": "（传）君子曰：「鬻拳可谓爱君矣……」",
         "note": "同是一扇门，守的人不同，事就两样。", "hi": True},
    ],
}


def build_svg():
    f = Fig("忠者闭门，乱者开门", "cj048b-bi-men-kai-men")

    f.t(60, 86, "一　闭门：败君不入", 10.5, LG, "start")
    a = [("楚子大败于津", "败在自家门口"), ("鬻拳弗纳", "守门者拒其君"),
         ("遂伐黄而胜", "不争门，争功")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 122, h, 8.2, (OCH if i == 1 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 178, "二　以刑自任：守法须付身体", 10.5, LG, "start")
    b = [("临之以兵", "惧而从之"), ("遂自刖", "罪莫大焉"), ("大阍世掌", "断足者守完整之门")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, 8.4, INK)
        f.t(x + 98, 238, n, 6.8, BR)

    f.t(60, 272, "三　开门：有门无人", 10.5, LG, "start")
    c = [("惠王四夺", "圃·宫·田·秩"), ("五大夫奉子颓伐王", "不克，奔温"),
         ("冬，立子颓", "卫燕伐周")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 8.0, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.9, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "君子曰「谏以自纳于刑，刑犹不忘纳君于善」——关键不在忠，在刑之后还谏", 8.2, BR, "start")

    f.concl("忠者闭门，乱者开门")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj048a",
                     kicker="CJ048　图一 · 故事图",
                     nav='<a href="../ch/cj047.html">← 上一篇</a>｜<a href="../ch/cj048.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
