#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ252 双图：故事图（HTML·他说没有这种礼）、义理图（SVG·礼有其界）四带。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公二十四年：他说，没有这种礼",
    "sub": "二十四年夏四月晋侯将伐齐使来乞师 · 昔臧文仲以楚师伐齐取穀 · 寡君欲徼福于周公愿乞灵于臧氏 · 臧石帅师会之取廪丘 · 莱章曰君卑政暴天奉多矣 · 役将班矣 · 晋师乃还饩臧石牛 · 大史谢之牢礼不度 · 邾子又无道越人执之以归 · 立公子何何亦无道 · 公子荆之母嬖将以为夫人 · 宗人衅夏对曰无之 · 若以妾为夫人则固无其礼也 · 公卒立之国人始恶之 · 闰月公如越 · 将妻公而多与之地 · 季孙惧使因大宰嚭而纳赂焉",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "师", "head": "晋侯将伐齐，使来乞师",
         "line": "不借兵，先借一个姓氏。",
         "quote": "（传）二十四年夏四月，晋侯将伐齐，使来乞师，",
         "note": "乞。", "hi": True},
        {"t": "师", "head": "昔臧文仲以楚师伐齐取穀，宣叔以晋师取汶阳",
         "line": "把对方祖上的功劳摆出来，对方就不好不出人。",
         "quote": "（传）曰：「昔臧文仲以楚师伐齐，取穀。宣叔以晋师伐齐，取汶阳。寡君欲徼福于周公，愿乞灵于臧氏。」",
         "note": "名。", "hi": True},
        {"t": "师", "head": "臧石帅师会之，取廪丘 · 军吏令缮，将进",
         "line": "事做到一半，鲁人以为还要打下去。",
         "quote": "（传）臧石帅师会之，取廪丘。军吏令缮，将进。",
         "note": "半。", "hi": True},
        {"t": "师", "head": "莱章曰：君卑政暴，天奉多矣，又焉能进",
         "line": "不看阵，看政——连年得胜，天给得太多，就要收。",
         "quote": "（传）莱章曰：「君卑政暴，往岁克敌，今又胜都。天奉多矣，又焉能进？是躗言也。役将班矣！」",
         "note": "料。", "hi": True},
        {"t": "师", "head": "晋师乃还，饩臧石牛 · 大史谢之",
         "line": "仗只打一半，礼数补满：一头活牛，一位太史。",
         "quote": "（传）晋师乃还，饩臧石牛。大史谢之，曰：「以寡君之在行，牢礼不度，敢展谢之。」",
         "note": "礼。", "hi": True},
        {"t": "邾", "head": "邾子又无道，越人执之以归，而立公子何",
         "line": "十四字，一个小国的轮回。",
         "quote": "（传）邾子又无道，越人执之以归，而立公子何。何亦无道。",
         "note": "环。", "hi": True},
        {"t": "礼", "head": "将以为夫人，使宗人衅夏献其礼。对曰：无之",
         "line": "两个字：不是不知道，是礼里没有。",
         "quote": "（传）公子荆之母嬖，将以为夫人，使宗人衅夏献其礼。对曰：「无之。」",
         "note": "界。", "hi": True},
        {"t": "礼", "head": "娶于薛、娶于商、娶于齐，此礼也则有",
         "line": "有的，一条条举出来；没有的，也说得清。",
         "quote": "（传）对曰：「周公及武公娶于薛，孝、惠娶于商，自桓以下娶于齐，此礼也则有。」",
         "note": "举。", "hi": True},
        {"t": "礼", "head": "公卒立之，国人始恶之",
         "line": "国人恶的不是他宠爱谁，是他把「没有」当成「不肯」。",
         "quote": "（传）若以妾为夫人，则固无其礼也。」公卒立之，而以荆为大子，国人始恶之。",
         "note": "恶。", "hi": True},
        {"t": "越", "head": "闰月公如越，将妻公而多与之地 · 季孙纳赂乃止",
         "line": "名可借，力不可借——借越国之手伸进自己家里，只能以贿止之。",
         "quote": "（传）闰月，公如越，得大子适郢，将妻公，而多与之地。公孙有山使告于季孙。季孙惧，使因大宰嚭而纳赂焉，乃止。",
         "note": "贿。", "hi": True},
    ],
}


def build_svg():
    f = Fig("师、邾、礼、越", "cj252b-yi-qie-wei-fu-ren")

    def band(y0, items, hi_idx=(), w=153, step=161, hs=7.2, ns=8.6):
        for i, (h, n) in enumerate(items):
            x = 60 + i * step
            och = (i in hi_idx)
            f.rect(x, y0, w, 48, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + w / 2, y0 + 22, h, hs, (OCH if och else INK))
            f.t(x + w / 2, y0 + 40, n, ns, (OCH if och else BR))

    f.t(60, 82, "一 师：借名取廪丘", 10.0, LG, "start")
    band(90, [("乞灵于臧氏", "名"), ("臧石取廪丘", "半"),
              ("君卑政暴", "料"), ("饩牛太史谢", "礼")], (2,))

    f.t(60, 156, "二 邾：十四个字", 10.0, LG, "start")
    band(164, [("邾子又无道", "暴"), ("越人执之归", "执"),
               ("立公子何", "立"), ("何亦无道", "环")])

    f.t(60, 230, "三 礼：有与没有", 10.0, LG, "start")
    band(238, [("嬖母将立", "私"), ("衅夏对曰无之", "界"),
               ("娶薛商齐", "有"), ("国人始恶之", "失")], (1,))

    f.t(60, 304, "四 越：借力之险", 10.0, LG, "start")
    band(312, [("公如越得适郢", "私"), ("将妻公多地", "饵"),
               ("季孙惧", "惧"), ("纳赂乃止", "贿")])

    f.rect(60, 366, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 381, "「不合礼」尚有变通余地，「礼里没有」则无处可准——能说「无之」的宗官，比什么都能通融的更护国。", 5.6, BR, "start")
    f.t(76, 394, "哀公三界皆越：婚娶、君臣、邦交；礼既失效，贿便上场。", 5.6, BR, "start")

    f.concl("若以妾为夫人，则固无其礼也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj252a",
                     kicker="CJ252　图一 · 故事图",
                     nav='<a href="../ch/cj251.html">← 上一篇</a>｜<a href="../ch/cj252.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
