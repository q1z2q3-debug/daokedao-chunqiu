#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ109 双图：故事图（HTML·对百姓有利，就是对我有利）、义理图（SVG·一卦一谋）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十三年：对百姓有利，就是对我有利",
    "sub": "一卦说「不利于君」，他还是迁了",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "守桃林之塞",
         "line": "晋人把守秦国东出的大门。",
         "quote": "（传）十三年春，晋侯使詹嘉处瑕，以守桃林之塞。",
         "note": "守要害，胜过守城。", "hi": True},
        {"t": "夏", "head": "随会在秦，贾季在狄",
         "line": "两个人才在外，晋国睡不着。",
         "quote": "（传）赵宣子曰：「随会在秦，贾季在狄，难日至矣，若之何？」",
         "note": "怕的是人用对了。", "hi": True},
        {"t": "夏", "head": "能贱而有耻，柔而不犯",
         "line": "郤缺一句话，替士会写了评语。",
         "quote": "（传）郤成子曰：「……不如随会，能贱而有耻，柔而不犯，其知足使也，且无罪。」",
         "note": "知耻比能干稀缺。", "hi": True},
        {"t": "夏", "head": "伪以魏叛者",
         "line": "一个局：假装带着魏地投秦。",
         "quote": "（传）乃使魏寿馀伪以魏叛者，以诱士会；执其帑于晋，使夜逸。",
         "note": "诱人要用他最放不下的。", "hi": True},
        {"t": "夏", "head": "履士会之足于朝",
         "line": "朝堂上，踩了一下脚。",
         "quote": "（传）请自归于秦，秦伯许之。履士会之足于朝。",
         "note": "一个暗号。", "hi": True},
        {"t": "夏", "head": "晋人，虎狼也",
         "line": "士会知道回去意味着什么。",
         "quote": "（传）士会辞曰：「晋人，虎狼也。若背其言，臣死，妻子为戮，无益于君。」",
         "note": "话说透了才肯走。", "hi": True},
        {"t": "夏", "head": "有如河",
         "line": "秦国君拿河神作抵押。",
         "quote": "（传）秦伯曰：「若背其言，所不归尔帑者，有如河！」",
         "note": "誓言的分量。", "hi": True},
        {"t": "夏", "head": "子无谓秦无人",
         "line": "绕朝赠鞭，说了句体面话。",
         "quote": "（传）绕朝赠之以策，曰：「子无谓秦无人，吾谋适不用也。」",
         "note": "失败者的风度。", "hi": True},
        {"t": "夏", "head": "魏人噪而还",
         "line": "计成了，岸上的人一起喊。",
         "quote": "（传）既济，魏人噪而还。秦人归其帑。其处者为刘氏。",
         "note": "留下的人得了姓。", "hi": True},
        {"t": "夏", "head": "利于民而不利于君",
         "line": "太史看完卦，说了七个字。",
         "quote": "（传）邾文公卜迁于绎。史曰：「利于民而不利于君。」",
         "note": "一把试君的尺。", "hi": True},
        {"t": "夏", "head": "苟利于民，孤之利也",
         "line": "他把卜辞读反了。",
         "quote": "（传）邾子曰：「苟利于民，孤之利也。天生民而树之君，以利之也。」",
         "note": "断语。", "hi": True},
        {"t": "夏", "head": "命在养民",
         "line": "迁都，五月而卒，君子曰「知命」。",
         "quote": "（传）「命在养民。死之短长，时也。民苟利矣，迁也，吉莫如之！」遂迁于绎。五月，邾文公卒。君子曰：「知命。」",
         "note": "命该用在哪里。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一卦一谋：民之利与国之算", "cj109b-gou-li-yu-min")

    f.t(60, 86, "一　晋谋：把人才请回来", 10.5, LG, "start")
    a = [("患其用", "怕对手用对人"), ("能贱有耻", "可任之才"),
         ("伪叛相诱", "执帑使逸"), ("噪而还", "计成于岸")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.3, BR)

    f.t(60, 178, "二　秦：誓与体面", 10.5, LG, "start")
    b = [("晋人虎狼", "话说透了"), ("有如河", "以河为誓"),
         ("赠之以策", "谋适不用"), ("为刘氏", "留者得姓")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.2, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　邾：一卦读出君的本分", 10.5, LG, "start")
    c = [("利于民", "卜辞所许"), ("不利于君", "卜辞所忌"),
         ("孤之利也", "断语"), ("知命", "五月而卒")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i >= 2 else BR),
               fill=("#FBF3EC" if i >= 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i >= 2 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i >= 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：大室屋坏而书不共、公如晋寻盟、卫郑皆请平于晋而公成之、棐之宴赋诗四首", 7.2, BR, "start")

    f.concl("苟利于民，孤之利也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj109a",
                     kicker="CJ109　图一 · 故事图",
                     nav='<a href="../ch/cj108.html">← 上一篇</a>｜<a href="../ch/cj109.html">回本篇</a>')
    print("story:", p)
print("svg:", build_svg())
