#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ113 双图：故事图（HTML·一封写给晋国大夫的信）、义理图（SVG·畏首畏尾身其余几）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十七年：一封写给晋国大夫的信",
    "sub": "小国把账摊开的那一年",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "何故弑君",
         "line": "四国伐宋，声讨弑君。",
         "quote": "（传）十七年春，晋荀林父、卫孔达、陈公孙宁、郑石楚伐宋。讨曰：「何故弑君！」",
         "note": "以名为讨。", "hi": True},
        {"t": "春", "head": "犹立文公而还",
         "line": "讨了半天，仍立那个人为君。",
         "quote": "（传）犹立文公而还。卿不书，失其所也。",
         "note": "名不正，则讨无功。", "hi": True},
        {"t": "夏", "head": "葬声姜，有齐难",
         "line": "君夫人下葬迟了，因为齐国在打。",
         "quote": "（传）夏四月癸亥，葬声姜。有齐难，是以缓。",
         "note": "礼让于急。", "hi": True},
        {"t": "夏", "head": "盟于穀，会于扈",
         "line": "一盟一会，齐患未已。",
         "quote": "（传）齐侯伐我北鄙。襄仲请盟。六月，盟于穀。……书曰「诸侯」，无功也。",
         "note": "会而无成，只留「诸侯」二字。", "hi": True},
        {"t": "夏", "head": "晋侯不见郑伯",
         "line": "一句话，把小国推到墙角。",
         "quote": "（传）于是，晋侯不见郑伯，以为贰于楚也。",
         "note": "疑，比兵更重。", "hi": True},
        {"t": "夏", "head": "使执讯而与之书",
         "line": "郑国不哭不送，只写信。",
         "quote": "（传）郑子家使执讯而与之书，以告赵宣子。",
         "note": "自辩用账，不用泪。", "hi": True},
        {"t": "夏", "head": "一朝于襄，而再见于君",
         "line": "把每一年的朝聘摊开。",
         "quote": "（传）「在位之中，一朝于襄，而再见于君。夷与孤之二三臣相及于绛，虽我小国，则蔑以过之矣。」",
         "note": "礼之极限。", "hi": True},
        {"t": "夏", "head": "畏首畏尾，身其余几",
         "line": "两头都怕，中间的身子还剩多少。",
         "quote": "（传）「古人有言曰：『畏首畏尾，身其余几。』」",
         "note": "断语。", "hi": True},
        {"t": "夏", "head": "鹿死不择音",
         "line": "鹿快死时，顾不上挑树荫。",
         "quote": "（传）「又曰：『鹿死不择音。』」",
         "note": "逼急无择。", "hi": True},
        {"t": "夏", "head": "德则其人，不德则其鹿",
         "line": "待人的方式，决定对方是人是鹿。",
         "quote": "（传）「小国之事大国也，德，则其人也；不德，则其鹿也，铤而走险，急何能择？」",
         "note": "一书之眼。", "hi": True},
        {"t": "夏", "head": "行成而质",
         "line": "晋国收手：讲和，留人质。",
         "quote": "（传）晋巩朔行成于郑，赵穿、公婿池为质焉。",
         "note": "信不足，以质补。", "hi": True},
        {"t": "冬", "head": "齐君之语偷",
         "line": "襄仲听一句话，判一个国。",
         "quote": "（传）复曰：「臣闻齐人将食鲁之麦。以臣观之，将不能。齐君之语偷。臧文仲有言曰：『民主偷必死。』」",
         "note": "观人先观其语。", "hi": True},
    ],
}


def build_svg():
    f = Fig("两头都怕：小国的三笔账", "cj113b-wei-shou-wei-wei")

    f.t(60, 86, "一　账：事晋之年月", 10.5, LG, "start")
    a = [("三年", "召蔡同事"), ("十二年", "佐嫡朝晋"),
         ("十四年", "又朝蒇陈"), ("十五年", "陈自郑朝"),
         ("往年", "烛之武朝夷"), ("八月", "寡君又朝")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 106
        f.rect(x, 98, 96, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 48, 120, h, 6.0, INK)
        f.t(x + 48, 142, n, 5.4, BR)

    f.t(60, 178, "二　理：小国何以自处", 10.5, LG, "start")
    b = [("德则其人", "以人道相事"), ("不德则鹿", "铤而走险"),
         ("急何能择", "绝境无择"), ("从于强令", "岂其罪也")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (1, 2) else BR),
               fill=("#FBF3EC" if i in (1, 2) else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i in (1, 2) else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i in (1, 2) else BR))

    f.t(60, 272, "三　势：晋、齐、周之三事", 10.5, LG, "start")
    c = [("讨而立之", "失其所也"), ("会而无功", "书曰诸侯"),
         ("甘歜败戎", "乘其饮酒"), ("语偷必死", "观齐之将")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：葬声姜缓；赵穿公婿池为质于郑；郑太子夷石楚为质于晋；襄仲如齐拜穀之盟", 7.0, BR, "start")

    f.concl("畏首畏尾，身其余几")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj113a",
                     kicker="CJ113　图一 · 故事图",
                     nav='<a href="../ch/cj112.html">← 上一篇</a>｜<a href="../ch/cj113.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
