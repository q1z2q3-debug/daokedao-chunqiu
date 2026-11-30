#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ132 双图：故事图（HTML·在野地里筑一座土坛）、义理图（SVG·坛帷复命）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十八年：在野地里筑一座土坛",
    "sub": "被逐的人，把最后一道手续走完",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋侯、卫世子臧伐齐",
         "line": "打到阳穀，齐国以公子彊为质求和。",
         "quote": "（传）十八年春，晋侯、卫大子臧伐齐，至于阳穀。齐侯会晋侯盟于缯，以公子彊为质于晋。",
         "note": "服。", "hi": False},
        {"t": "春", "head": "蔡朝、南郭偃逃归",
         "line": "上一年被扣的三人，至此都跑回去了。",
         "quote": "（传）晋师还，蔡朝、南郭偃逃归。",
         "note": "三子皆逸。", "hi": False},
        {"t": "夏", "head": "公使如楚乞师",
         "line": "鲁国想借楚国的兵去伐齐。",
         "quote": "（传）夏，公使如楚乞师，欲以伐齐。",
         "note": "借力。", "hi": False},
        {"t": "秋", "head": "自外曰戕",
         "line": "外人杀其君叫戕，国内杀其君叫弑。",
         "quote": "（传）秋，邾人戕鄫子于鄫。凡自内虐其君曰弑，自外曰戕。",
         "note": "正名。", "hi": True},
        {"t": "秋", "head": "楚庄王旅卒，楚师不出",
         "line": "要靠的那只手，先没了。",
         "quote": "（传）楚庄王卒，楚师不出。既而用晋师，楚于是乎有蜀之役。",
         "note": "借不到。", "hi": True},
        {"t": "秋", "head": "欲去三桓以张公室",
         "line": "一个有宠之臣，想把君权放大。",
         "quote": "（传）公孙归父以襄仲之立公也，有宠，欲去三桓以张公室。",
         "note": "志。", "hi": True},
        {"t": "秋", "head": "与公谋而聘于晋",
         "line": "他和国君商量好，去晋国借外力。",
         "quote": "（传）与公谋而聘于晋，欲以晋人去之。",
         "note": "借外。", "hi": True},
        {"t": "冬", "head": "冬，公薨",
         "line": "他还没回国，国君已经死了。",
         "quote": "（传）冬，公薨。",
         "note": "变。", "hi": True},
        {"t": "冬", "head": "使我杀適立庶者，仲也夫",
         "line": "三十年前的旧账，被翻了出来。",
         "quote": "（传）季文子言于朝曰：「使我杀適立庶以失大援者，仲也夫！」",
         "note": "追账。", "hi": True},
        {"t": "冬", "head": "后之人何罪",
         "line": "臧宣叔一句话，把惩罚划在了当事人身上。",
         "quote": "（传）臧宣叔怒曰：「当其时不能治也，后之人何罪？子欲去之，许请去之。」",
         "note": "边界。", "hi": True},
        {"t": "冬", "head": "遂逐东门氏",
         "line": "话虽如此，族还是被逐了。",
         "quote": "（传）遂逐东门氏。",
         "note": "族祸。", "hi": True},
        {"t": "冬", "head": "坛帷，复命于介",
         "line": "野地里筑坛挂帷，向副手交清差事。",
         "quote": "（传）子家还，及笙，坛帷，复命于介。",
         "note": "礼。", "hi": True},
        {"t": "冬", "head": "袒、括发，即位哭，三踊而出",
         "line": "交完了，才脱衣束发，就位而哭。",
         "quote": "（传）既复命，袒、括发，即位哭，三踊而出。遂奔齐。",
         "note": "丧节。", "hi": True},
        {"t": "冬", "head": "书曰归父还自晋，善之也",
         "line": "史官只赞六个字，赞的是程序。",
         "quote": "（传）书曰：「归父还自晋。」善之也。",
         "note": "史评。", "hi": True},
    ],
}


def build_svg():
    f = Fig("张公室·逐族·复命：一年三变", "cj132b-tan-wei-fu-ming")

    f.t(60, 86, "一　张公室：一次借外力的失败", 10.5, LG, "start")
    a = [("襄仲立公而有宠", "出身"), ("欲去三桓以张公室", "志"),
         ("与公谋而聘于晋", "借外"), ("楚子旅卒，楚师不出", "借不到")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.4, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　逐东门：账算什么人的", 10.5, LG, "start")
    b = [("冬，公薨", "变"), ("使我杀適立庶者仲也夫", "追账"),
         ("后之人何罪", "边界"), ("遂逐东门氏", "族祸")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.2, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　坛帷复命：绝境中的程序", 10.5, LG, "start")
    c = [("坛帷，复命于介", "无君可复"), ("袒、括发", "丧服"),
         ("即位哭，三踊而出", "哭有定位"), ("书曰善之也", "史赞")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.4, (OCH if i == 0 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 0 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：晋卫伐齐及阳穀而齐以公子彊为质；蔡朝南郭偃逃归；公使如楚乞师而庄王卒楚师不出、后有用晋师而有蜀之役；邾人戕鄫子于鄫——自内曰弑，自外曰戕。宣公卷十八年终", 5.4, BR, "start")

    f.concl("坛帷复命")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj132a",
                     kicker="CJ132　图一 · 故事图",
                     nav='<a href="../ch/cj131.html">← 上一篇</a>｜<a href="../ch/cj132.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
