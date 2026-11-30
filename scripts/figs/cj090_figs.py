#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ090 双图：故事图（HTML·先教人再用人）、义理图（SVG·文之教也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十七年：先教人，再用人",
    "sub": "霸不是打出来的，是教出来的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "杞桓公来朝，用夷礼，故曰子",
         "line": "礼一错，爵就降。",
         "quote": "（传）杞桓公来朝，用夷礼，故曰子。公卑杞，杞不共也。",
         "note": "你看不起他，他就不恭敬。", "hi": True},
        {"t": "夏", "head": "有齐怨，不废丧纪，礼也",
         "line": "恨归恨，丧归丧。",
         "quote": "（传）夏，齐孝公卒。有齐怨，不废丧纪，礼也。",
         "note": "礼能把私怨隔开。", "hi": True},
        {"t": "秋", "head": "子文治兵于睽，终朝而毕，不戮一人",
         "line": "宽的一路。",
         "quote": "（传）使子文治兵于睽，终朝而毕，不戮一人。",
         "note": "一上午练完，一个人不罚。", "hi": True},
        {"t": "秋", "head": "子玉治兵于蒍，终日而毕，鞭七人，贯三人耳",
         "line": "严的一路。",
         "quote": "（传）子玉复治兵于蒍，终日而毕，鞭七人，贯三人耳。",
         "note": "一天练完，罚十人。", "hi": True},
        {"t": "秋", "head": "蒍贾尚幼，后至，不贺",
         "line": "众人都在贺，只有他不贺。",
         "quote": "（传）国老皆贺子文，子文饮之酒。蒍贾尚幼，后至，不贺。",
         "note": "他不管众人，只算一笔账。", "hi": True},
        {"t": "秋", "head": "靖诸内而败诸外，所获几何",
         "line": "内安外败，等于没安。",
         "quote": "（传）对曰：子之传政于子玉，曰：以靖国也。靖诸内而败诸外，所获几何？",
         "note": "这一算，就亏。", "hi": True},
        {"t": "秋", "head": "子玉刚而无礼。过三百乘，其不能以入矣",
         "line": "一句精准的门槛。",
         "quote": "（传）子玉刚而无礼，不可以治民。过三百乘，其不能以入矣。",
         "note": "荐人不是恩，是责任。", "hi": True},
        {"t": "冬", "head": "报施救患，取威定霸，于是乎在矣",
         "line": "四个动词，一条路线。",
         "quote": "（传）先轸曰：报施救患，取威定霸，于是乎在矣。",
         "note": "战略总纲，四句话说完。", "hi": True},
        {"t": "冬", "head": "若伐曹、卫，楚必救之，则齐、宋免矣",
         "line": "打其必救。",
         "quote": "（传）狐偃曰：楚始得曹而新昏于卫，若伐曹、卫，楚必救之，则齐、宋免矣。",
         "note": "最省力的一手。", "hi": True},
        {"t": "冬", "head": "蒐于被庐，作三军，谋元帅",
         "line": "从「教民」到「编制」。",
         "quote": "（传）于是乎蒐于被庐，作三军，谋元帅。",
         "note": "新军初立，先立让的风气。", "hi": True},
        {"t": "冬", "head": "诗书，义之府也；礼乐，德之则也；德义，利之本也",
         "line": "赵衰荐郤縠，荐的是「有本」的人。",
         "quote": "（传）赵衰曰：郤縠可……说礼乐而敦诗书。诗书，义之府也；礼乐，德之则也；德义，利之本也。",
         "note": "三级递进，最后落在利上。", "hi": True},
        {"t": "冬", "head": "民听不惑而后用之。一战而霸，文之教也",
         "line": "义、信、礼，三步教完。",
         "quote": "（传）作执秩以正其官，民听不惑而后用之……一战而霸，文之教也。",
         "note": "能用人的标志，是听而不惑。", "hi": True},
    ],
}


def build_svg():
    f = Fig("文之教也", "cj090b-wen-zhi-jiao")

    f.t(60, 86, "一　两种练兵：一个练出怕，一个练出信", 10.5, LG, "start")
    a = [("终朝而毕", "子文：宽"), ("鞭七贯三", "子玉：严"),
         ("靖内败外", "所获几何"), ("刚而无礼", "过三百乘不入")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　教民三步：义、信、礼", 10.5, LG, "start")
    b = [("民未知义", "先安其居"), ("伐原示信", "信要一件事来立"),
         ("大蒐示礼", "恭敬从队列长出来"), ("听而不惑", "可用的标志")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　谋帅与战略：本与机，两条都要", 10.5, LG, "start")
    c = [("诗书义之府", "用人先看本"), ("礼乐德之则", "准则"),
         ("德义利之本", "落在利上"), ("伐曹卫救宋", "打其必救")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.0, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "子玉练出的是怕，晋文练出的是信；怕能赢一阵，信能赢一世", 7.7, BR, "start")

    f.concl("文之教也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj090a",
                     kicker="CJ090　图一 · 故事图",
                     nav='<a href="../ch/cj089.html">← 上一篇</a>｜<a href="../ch/cj090.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
