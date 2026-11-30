#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ146 双图：故事图（HTML·灵前的那口饭）、义理图（SVG·吾不获鱄也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公十四年：灵前的那口饭",
    "sub": "定姜三断 · 苦成叔之傲 · 孙氏移器",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋侯强见孙林父",
         "line": "卫侯如晋，晋侯硬要他会见出奔的孙林父，定公不肯。",
         "quote": "（传）十四年春，卫侯如晋，晋侯强见孙林父焉，定公不可。",
         "note": "逼。", "hi": False},
        {"t": "夏", "head": "卫侯欲辞，定姜曰不可",
         "line": "晋送孙林父归国求见；卫侯想推辞，定姜说不可。",
         "quote": "（传）卫侯欲辞，定姜曰：「不可。是先君宗卿之嗣也，大国又以为请，不许，将亡。」",
         "note": "断一。", "hi": True},
        {"t": "夏", "head": "虽恶之，不犹愈于亡乎",
         "line": "讨厌他，总比亡国好些：君且忍之，安民而宥宗卿。",
         "quote": "（传）「虽恶之，不犹愈于亡乎？君其忍之！安民而宥宗卿，不亦可乎？」卫侯见而复之。",
         "note": "算术。", "hi": True},
        {"t": "夏", "head": "苦成叔傲",
         "line": "卫侯设享礼待郤犨，宁惠子相礼；客人在席上傲慢。",
         "quote": "（传）卫侯飨苦成叔，宁惠子相。苦成叔傲。",
         "note": "兆。", "hi": True},
        {"t": "夏", "head": "享食以观威仪、省祸福",
         "line": "宁惠子说：古人设享礼，是看威仪、察祸福的。",
         "quote": "（传）宁子曰：「古之为享食也，以观威仪、省祸福也。」",
         "note": "观测。", "hi": True},
        {"t": "夏", "head": "彼交匪傲，万福来求",
         "line": "引《桑扈》：不徼幸不傲慢，万福自聚。今夫子傲，取祸之道。",
         "quote": "（传）「故《诗》曰：『兕觥其觩，旨酒思柔，彼交匪傲，万福来求。』今夫子傲，取祸之道也。」",
         "note": "断二。", "hi": True},
        {"t": "秋", "head": "宣伯如齐逆女",
         "line": "叔孙侨如赴齐迎夫人；《春秋》称族，是尊君命。",
         "quote": "（传）秋，宣伯如齐逆女。称族，尊君命也。",
         "note": "书法。", "hi": False},
        {"t": "秋", "head": "郑子罕伐许，败焉",
         "line": "子罕伐许而败；郑伯再伐，入其外城，许人以叔申之封求和。",
         "quote": "（传）八月，郑子罕伐许，败焉。戊戌，郑伯复伐许。庚子，入其郛。许人平以叔申之封。",
         "note": "副线。", "hi": False},
        {"t": "秋", "head": "微而显，志而晦",
         "line": "侨如以夫人至自齐，《春秋》舍族尊夫人；君子称五例。",
         "quote": "（传）君子曰：「《春秋》之称，微而显，志而晦，婉而成章，尽而不汙，惩恶而劝善。」",
         "note": "史法。", "hi": True},
        {"t": "冬", "head": "立敬姒之子衎",
         "line": "卫侯病，使孔成子、宁惠子立敬姒之子衎为太子。",
         "quote": "（传）卫侯有疾，使孔成子、宁惠子立敬姒之子衎以为大子。",
         "note": "因。", "hi": False},
        {"t": "冬", "head": "见大子之不哀也",
         "line": "定公卒；夫人哭毕，见太子不哀，也不肯进粗食饮水。",
         "quote": "（传）冬十月，卫定公卒。夫人姜氏既哭而息，见大子之不哀也，不内酌饮。",
         "note": "察。", "hi": True},
        {"t": "冬", "head": "其必始于未亡人",
         "line": "她叹：这个人不只败卫国，祸必从我这未亡人开始。",
         "quote": "（传）叹曰：「是夫也，将不唯卫国之败，其必始于未亡人！」",
         "note": "断三。", "hi": True},
        {"t": "冬", "head": "吾不获鱄也使主社稷",
         "line": "天祸卫国！我没能让鱄来主持社稷。",
         "quote": "（传）「乌呼！天祸卫国也夫！吾不获鱄也使主社稷。」",
         "note": "恨。", "hi": True},
        {"t": "冬", "head": "大夫闻之，无不耸惧",
         "line": "一句话，满朝大夫悚然。",
         "quote": "（传）大夫闻之，无不耸惧。",
         "note": "应。", "hi": True},
        {"t": "冬", "head": "尽置诸戚，甚善晋大夫",
         "line": "孙文子从此不敢把宝器留在都城，尽置戚邑，并与晋大夫交好。",
         "quote": "（传）孙文子自是不敢舍其重器于卫，尽置诸戚，而甚善晋大夫。",
         "note": "避。", "hi": True},
        {"t": "冬", "head": "莒子朱卒、秦伯卒",
         "line": "同年莒渠丘公、秦桓公相继去世。",
         "quote": "（经）十有四年春，王正月，莒子朱卒。……冬十月庚寅，卫侯臧卒。秦伯卒。",
         "note": "并记。", "hi": False},
    ],
}


def build_svg():
    f = Fig("三断：忍、观、哭", "cj146b-wu-bu-huo-zhuan")

    f.t(60, 86, "一　忍：以亡国为尺", 10.5, LG, "start")
    a = [("晋侯强见", "逼"), ("卫侯欲辞", "拒"),
         ("虽恶之", "情"), ("愈于亡", "断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　观：享礼看人", 10.5, LG, "start")
    b = [("苦成叔傲", "兆"), ("观威仪", "法"),
         ("彼交匪傲", "诗"), ("取祸之道", "断")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　哭：丧礼看心", 10.5, LG, "start")
    c = [("不哀、不酌饮", "察"), ("始于未亡人", "断"),
         ("不获鱄也", "恨"), ("重器置戚", "避")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：宣伯如齐逆女而称族、侨如以夫人至而舍族，君子称《春秋》五例「微而显，志而晦，婉而成章，尽而不汙，惩恶而劝善」；郑子罕伐许败、郑伯再伐入郛，许人平以叔申之封；莒子朱、秦伯卒", 5.6, BR, "start")

    f.concl("吾不获鱄也使主社稷")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj146a",
                     kicker="CJ146　图一 · 故事图",
                     nav='<a href="../ch/cj145.html">← 上一篇</a>｜<a href="../ch/cj146.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
