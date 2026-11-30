#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ094 双图：故事图（HTML·走得快的那个人）、义理图（SVG·不速行将无及也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公三十一年：走得快的那个人",
    "sub": "机会不是被抢走的，是被「不急」让掉的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "取济西田，分曹地也",
         "line": "曹亡了，地要分。",
         "quote": "（传）三十一年，春，取济西田，分曹地也。",
         "note": "分的是别人亡国的余数。", "hi": True},
        {"t": "春", "head": "宿于重馆",
         "line": "半路上的一处驿舍。",
         "quote": "（传）使臧文仲往，宿于重馆。",
         "note": "提醒他的人，在这里出现。", "hi": True},
        {"t": "春", "head": "不速行，将无及也",
         "line": "慢一步，就没了。",
         "quote": "（传）重馆人告曰：「晋新得诸侯，必亲其共。不速行，将无及也。」",
         "note": "一句驿舍里的话，顶一场朝议。", "hi": True},
        {"t": "春", "head": "自洮以南，东傅于济",
         "line": "快走一趟，好地尽得。",
         "quote": "（传）从之。分曹地，自洮以南，东傅于济，尽曹地也。",
         "note": "份额，是按脚程分的。", "hi": True},
        {"t": "春", "head": "襄仲如晋，拜曹田也",
         "line": "受了利，要专程去谢。",
         "quote": "（传）襄仲如晋，拜曹田也。",
         "note": "谢，是把账做平。", "hi": True},
        {"t": "夏", "head": "四卜郊不从，乃免牲",
         "line": "连卜四次，都不吉，就不祭了。",
         "quote": "（传）夏四月，四卜郊，不从，乃免牲，非礼也。",
         "note": "礼不卜常祀。", "hi": True},
        {"t": "夏", "head": "牲成而卜郊，上怠慢也",
         "line": "牛都定了，还问要不要祭。",
         "quote": "（传）礼不卜常祀，而卜其牲、日。牛卜日曰牲。牲成而卜郊，上怠慢也。",
         "note": "心里先不想做，才拿龟甲再问。", "hi": True},
        {"t": "夏", "head": "犹三望：半套不如不做",
         "line": "不郊却仍望祭山川。",
         "quote": "（传）望，郊之细也。不郊，亦无望可也。",
         "note": "形式在、内容空，就是失礼。", "hi": True},
        {"t": "秋", "head": "晋蒐于清原，作五军",
         "line": "威胁来了，先改自己的编制。",
         "quote": "（传）秋，晋蒐于清原，作五军以御狄。赵衰为卿。",
         "note": "三军变五军。", "hi": True},
        {"t": "冬", "head": "狄围卫，卫迁于帝丘",
         "line": "搬一次家，押一次国运。",
         "quote": "（传）冬，狄围卫，卫迁于帝丘。卜曰三百年。",
         "note": "一句预言，写进迁都的边上。", "hi": True},
        {"t": "冬", "head": "梦康叔：相夺予享",
         "line": "梦里说，有人抢了我的供。",
         "quote": "（传）卫成公梦康叔曰：「相夺予享。」公命祀相。",
         "note": "一场梦，就要改祀典。", "hi": True},
        {"t": "冬", "head": "宁武子不可：不可以间成王、周公之命祀",
         "line": "臣驳回君命。",
         "quote": "（传）宁武子不可，曰：「鬼神非其族类，不歆其祀……不可以间成王、周公之命祀。请改祀命。」",
         "note": "制度比一个人的恐惧活得久。", "hi": True},
    ],
}


def build_svg():
    f = Fig("不速行，将无及也", "cj094b-bu-su-xing-jiang-wu-ji")

    f.t(60, 86, "一　分利：快慢决定份额", 10.5, LG, "start")
    a = [("宿于重馆", "半路遇提醒"), ("不速行无及", "慢一步即无"),
         ("自洮至济", "好地尽得"), ("拜曹田", "受利须谢")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.9, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　郊祭：形式空转即怠慢", 10.5, LG, "start")
    b = [("四卜不从", "乃免牲"), ("礼不卜常祀", "只卜牲与日"),
         ("牲成卜郊", "上怠慢也"), ("犹三望", "半套不如不做")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　御与祀：改编制，不改祀典", 10.5, LG, "start")
    c = [("作五军", "御狄先改制"), ("迁帝丘", "卜曰三百年"),
         ("梦康叔", "梦可进言"), ("宁武子不可", "臣可驳君命")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.4, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "鬼神非其族类，不歆其祀：祀有主，典有定，不可以一间", 7.6, BR, "start")

    f.concl("不速行，将无及也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj094a",
                     kicker="CJ094　图一 · 故事图",
                     nav='<a href="../ch/cj093.html">← 上一篇</a>｜<a href="../ch/cj094.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
