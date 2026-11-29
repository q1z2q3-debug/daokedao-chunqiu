#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ053 双图：故事图（HTML·两样见面礼）、义理图（SVG·侈/贽/剪）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十四年：两样见面礼",
    "sub": "俭是众德的总名；侈从一道椽起",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "刻桓宫桷",
         "line": "上年漆柱，本年雕椽。",
         "quote": "（传）二十四年，春，刻其桷，皆非礼也。",
         "note": "「皆」字把上年丹楹一并断了。", "hi": True},
        {"t": "春", "head": "御孙谏：俭，德之共也；侈，恶之大也",
         "line": "「臣闻之」四字，先立公论。",
         "quote": "（传）御孙谏曰：「臣闻之：『俭，德之共也；侈，恶之大也。』」",
         "note": "俭是「不多取」的总名。", "hi": True},
        {"t": "春", "head": "「先君有共德，而君纳诸大恶」",
         "line": "不说您错了，说您亏欠了先君。",
         "quote": "（传）先君有共德，而君纳诸大恶，无乃不可乎！",
         "note": "让被谏者面对他不敢辜负的人。", "hi": True},
        {"t": "春", "head": "葬曹庄公",
         "line": "曹伯射姑上年卒，本年葬。",
         "quote": "（经）葬曹庄公。",
         "note": "邻国之丧，鲁往会葬。", "hi": True},
        {"t": "夏", "head": "公如齐逆女",
         "line": "亲迎，婚礼之重。",
         "quote": "（经）夏，公如齐逆女。",
         "note": "鲁齐之亲，至此更密。", "hi": True},
        {"t": "秋", "head": "哀姜至",
         "line": "八月丁丑，夫人姜氏入。",
         "quote": "（传）秋，哀姜至。",
         "note": "新夫人一到，礼的难题就来了。", "hi": True},
        {"t": "秋", "head": "使宗妇觌，用币",
         "line": "同姓大夫之妇去见新夫人，带的是束帛。",
         "quote": "（传）公使宗妇觌，用币，非礼也。",
         "note": "一份见面礼，被提到国法的高度。", "hi": True},
        {"t": "秋", "head": "男贽玉帛禽鸟，以章物也",
         "line": "以所执之物，明其等级。",
         "quote": "（传）男贽大者玉帛，小者禽鸟，以章物也。",
         "note": "物替人说话。", "hi": True},
        {"t": "秋", "head": "女贽不过榛栗枣修，以告虔也",
         "line": "「不过」二字，见其限。",
         "quote": "（传）女贽不过榛栗枣修，以告虔也。",
         "note": "敬而已，不在贵重。", "hi": True},
        {"t": "秋", "head": "「今男女同贽，是无别也」",
         "line": "「男女之别，国之大节也，而由夫人乱之。」",
         "quote": "（传）今男女同贽，是无别也。男女之别，国之大节也。",
         "note": "秩序靠无数小差别维持。", "hi": True},
        {"t": "冬", "head": "晋士蒍使杀游氏之二子",
         "line": "剪枝第二刀。",
         "quote": "（传）晋士蒍又与群公子谋，使杀游氏之二子。",
         "note": "由外而内，由弱而强。", "hi": True},
        {"t": "冬", "head": "「不过二年，君必无患」",
         "line": "政治计划的时间表。",
         "quote": "（传）士蒍告晋侯曰：「可矣。不过二年，君必无患。」",
         "note": "兑现于庄二十五年。", "hi": True},
    ],
}


def build_svg():
    f = Fig("俭，德之共也；侈，恶之大也", "cj053b-jian-she-zhi-jie")

    f.t(60, 86, "一　侈之两级：丹楹而后刻桷", 10.5, LG, "start")
    a = [("丹桓宫之楹", "先漆其柱"), ("刻其桷", "后雕其椽"), ("皆非礼也", "两年一笔")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 122, h, 8.2, (OCH if i == 1 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 178, "二　贽之别：男女不同物", 10.5, LG, "start")
    b = [("男贽：玉帛·禽鸟", "以章物也"), ("女贽：榛栗枣修", "以告虔也"),
         ("同贽则无别", "国之大节")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, 7.6, (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　剪枝：由外而内", 10.5, LG, "start")
    c = [("谮富子", "去年，去其首"), ("杀游氏二子", "今年，剪其枝"), ("尽杀群公子", "明年，拔其根")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 308, h, 8.2, INK)
        f.t(x + 98, 332, n, 6.9, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "俭是「不多取」的总名：不多取于民、于物、于名；侈从一根柱、一道椽、一份贽起", 7.8, BR, "start")

    f.concl("俭，德之共也；侈，恶之大也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj053a",
                     kicker="CJ053　图一 · 故事图",
                     nav='<a href="../ch/cj052.html">← 上一篇</a>｜<a href="../ch/cj053.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
