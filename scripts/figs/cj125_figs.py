#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ125 双图：故事图（HTML·牵牛踩了别人的田）、义理图（SVG·蹊田夺牛）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十一年：牵牛踩了别人的田",
    "sub": "一句老话，让楚国吐出已吃下的一个国",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "楚子伐郑，及栎",
         "line": "楚兵打到栎地，郑国要选边了。",
         "quote": "（传）十一年春，楚子伐郑，及栎。",
         "note": "小国的难题。", "hi": False},
        {"t": "春", "head": "晋、楚无信，我焉得有信",
         "line": "子良一句话，把郑国的立场定了。",
         "quote": "（传）子良曰：「晋、楚不务德而兵争，与其来者可也。晋、楚无信，我焉得有信。」",
         "note": "无信之世的自处。", "hi": True},
        {"t": "夏", "head": "盟于辰陵，陈、郑服",
         "line": "楚国主盟，两个国家低头。",
         "quote": "（传）夏，楚盟于辰陵，陈、郑服也。",
         "note": "霸权的形式。", "hi": False},
        {"t": "夏", "head": "城沂：三旬而成，不愆于素",
         "line": "孙叔敖修一座城，十四个动作，三十天完工。",
         "quote": "（传）令尹蒍艾猎城沂……量功命日，分财用，平板干，称畚筑，程土物，议远迩，略基趾，具餱粮，度有司，事三旬而成，不愆于素。",
         "note": "工程之能。", "hi": True},
        {"t": "秋", "head": "非德，莫如勤",
         "line": "郤成子不求召狄，自己跑去狄人那里。",
         "quote": "（传）郤成子曰：「非德，莫如勤，非勤，何以求人？」",
         "note": "以勤代德。", "hi": True},
        {"t": "秋", "head": "文王犹勤，况寡德乎",
         "line": "引一句《诗》，把道理落在自己身上。",
         "quote": "（传）《诗》曰：「文王既勤止。」文王犹勤，况寡德乎？",
         "note": "说服之力。", "hi": False},
        {"t": "冬", "head": "将讨于少西氏",
         "line": "楚王说：我不是来打陈国，是来讨一个人。",
         "quote": "（传）冬，楚子为陈夏氏乱故，伐陈。谓陈人无动，将讨于少西氏。",
         "note": "讨罪要有名。", "hi": True},
        {"t": "冬", "head": "杀徵舒，因县陈",
         "line": "人杀了，国也顺手收了。",
         "quote": "（传）遂入陈，杀夏徵舒，轘诸栗门，因县陈。",
         "note": "罚过其罪。", "hi": True},
        {"t": "冬", "head": "女独不庆寡人，何故",
         "line": "满朝称贺，只有一位使者一言不发。",
         "quote": "（传）申叔时使于齐，反，复命而退。王使让之曰：「诸侯县公皆庆寡人，女独不庆寡人，何故？」",
         "note": "不合群的那个人。", "hi": True},
        {"t": "冬", "head": "牵牛以蹊人之田，而夺之牛",
         "line": "一句老话，把整件事说清了。",
         "quote": "（传）「牵牛以蹊人之田，而夺之牛。牵牛以蹊者，信有罪矣；而夺之牛，罚已重矣。」",
         "note": "一把量罚的尺。", "hi": True},
        {"t": "冬", "head": "以讨召诸侯，而以贪归之",
         "line": "用讨罪的名义召人，用贪利收场。",
         "quote": "（传）「今县陈，贪其富也。以讨召诸侯，而以贪归之，无乃不可乎？」",
         "note": "名与实的裂缝。", "hi": True},
        {"t": "冬", "head": "取诸其怀而与之",
         "line": "王说「还给他」，陈国又立起来了。",
         "quote": "（传）王曰：「反之，可乎？」对曰：「可哉！吾侪小人所谓取诸其怀而与之也。」乃复封陈，乡取一人焉以归，谓之夏州。",
         "note": "书有礼也。", "hi": True},
    ],
}


def build_svg():
    f = Fig("无信·勤·度：一年的三把尺", "cj125b-xi-tian-duo-niu")

    f.t(60, 86, "一　从楚：无信之世", 10.5, LG, "start")
    a = [("楚子伐郑及栎", "兵临其境"), ("与其来者可也", "谁强从谁"),
         ("晋楚无信", "信不可守"), ("我焉得有信", "小国之难")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.0, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　勤与城：不愆于素", 10.5, LG, "start")
    b = [("城沂三旬而成", "十四个动词"), ("量功命日", "有预算"),
         ("非德莫如勤", "以勤代德"), ("文王犹勤", "说服之力")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　度：蹊田与夺牛", 10.5, LG, "start")
    c = [("因县陈", "罚过其罪"), ("牵牛蹊田夺牛", "一句老话"),
         ("罚已重矣", "尺"), ("取诸其怀与之", "书有礼也")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.6, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：公孙归父会齐人伐莒；晋侯会狄于欑函而众狄服；楚左尹子重侵宋；复封陈而乡取一人谓之夏州；郑既受盟辰陵又徼事于晋", 6.0, BR, "start")

    f.concl("蹊田夺牛")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj125a",
                     kicker="CJ125　图一 · 故事图",
                     nav='<a href="../ch/cj124.html">← 上一篇</a>｜<a href="../ch/cj125.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
