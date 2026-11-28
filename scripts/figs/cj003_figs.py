#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ003 双图：故事图（HTML·三事三病）、义理图（SVG·信押体外）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LINE, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公三年：三事三病",
    "sub": "一桩交质、一次还位、一场宠子——秩序的三处伤口",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "日食 · 天王崩",
         "line": "二月己巳日食；三月庚戌天王崩——传曰实死壬戌，赴以庚戌。",
         "quote": "三年春，王三月壬戌，平王崩。赴以庚戌，故书之。",
         "note": "经从赴告，不自行核日：史从告，是当时的制度伦理。"},
        {"t": "夏", "head": "君氏卒：三不三无",
         "line": "声子卒。不赴、不反哭、不祔，故不曰薨；不称夫人，故不言葬；不书姓。",
         "quote": "夏，君氏卒——声子也。不赴于诸侯，不反哭于寝，不祔于姑，故不曰薨；不称夫人，故不言葬；不书姓，为公故曰君氏。",
         "note": "三处礼数未走，三个字便都省了：书法由礼制生成。", "hi": True},
        {"t": "夏·周郑", "head": "交质：狐与忽",
         "line": "平王贰于虢，郑伯怨；王曰「无之」，故周郑交质。",
         "quote": "王贰于虢，郑伯怨王，王曰「无之」，故周郑交质：王子狐为质于郑，郑公子忽为质于周。",
         "note": "互派质子，等于双方公开承认：我不信你。"},
        {"t": "四月·秋", "head": "取温之麦，取成周之禾",
         "line": "王崩，周人将畀虢公政；郑祭足取温之麦，秋又取成周之禾，周郑交恶。",
         "quote": "王崩，周人将畀虢公政。四月，郑祭足帅师取温之麦；秋，又取成周之禾。周郑交恶。",
         "note": "人质未归，麦禾已取：抵押品完好，关系已断。"},
        {"t": "秋", "head": "武氏子来求赙",
         "line": "周室派武氏之子来鲁求取助丧之财，因王未葬。",
         "quote": "武氏子来求赙，王未葬也。",
         "note": "天子之丧，反向诸侯伸手：王室之贫，一见于此。"},
        {"t": "八月", "head": "宋穆公还位",
         "line": "穆公疾，属殇公于孔父；群臣愿奉冯，公不可；使公子冯出居郑。",
         "quote": "先君舍与夷而立寡人，寡人弗敢忘……若弃德不让，是废先君之举也……使公子冯出居于郑。",
         "note": "把「位」看作出自先君的托付：义立而祸随——冯奔郑，宋乱自此起。"},
        {"t": "冬", "head": "齐郑盟于石门 · 车偾于济",
         "line": "齐、郑盟于石门，寻卢之盟；庚戌，郑伯之车偾于济。",
         "quote": "冬，齐、郑盟于石门，寻卢之盟也。庚戌，郑伯之车偾于济。",
         "note": "盟后即书车翻，旧说以为「不终」之兆。"},
        {"t": "卫", "head": "宠州吁，石碏谏",
         "line": "庄姜无子，戴妫生桓公，庄姜以为己子；州吁有宠而好兵，公弗禁。石碏谏六逆六顺，不听。",
         "quote": "公子州吁，嬖人之子也，有宠而好兵，公弗禁……石碏谏曰：「臣闻爱子，教之以义方，弗纳于邪……」弗听。",
         "note": "骄奢淫泆，皆由宠禄过：恶不是天生的，是宠出来的。", "hi": True},
    ],
}


def build_svg():
    f = Fig("信押体外，便不在体内", "cj003b-xin-ya-ti-wai")

    # 左：周
    f.rect(56, 100, 196, 88, stroke=BR, fill="#FCFAF6")
    f.t(154, 134, "周", 20, INK)
    f.t(154, 162, "王子狐　质于郑", 10.5, BR)
    # 右：郑
    f.rect(508, 100, 196, 88, stroke=BR, fill="#FCFAF6")
    f.t(606, 134, "郑", 20, INK)
    f.t(606, 162, "公子忽　质于周", 10.5, BR)
    # 双向
    f.arr(262, 132, 496, 132, BR, 0.9)
    f.arr(496, 158, 262, 158, BR, 0.9)
    f.t(380, 126, "交质", 11, OCH, "middle", 2)
    f.t(380, 208, "两名人质，四字交恶", 10.5, LG)

    # 信
    f.t(380, 274, "信", 40, OCH)
    f.t(380, 302, "不由中", 11, BR)
    f.line(56, 330, 704, 330, LINE, 0.7)

    # 三层释义
    items = [("质", "押在体外的凭据"), ("礼", "走在路上的分寸"), ("中", "从心里出来的那一点")]
    for i, (a, b) in enumerate(items):
        x = 56 + i * 220
        f.t(x, 366, a, 14, INK, "start", 2)
        f.t(x, 390, b, 10.5, BR, "start")

    f.concl("信不由中，质无益也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj003a",
                     kicker="CJ003　图一 · 故事图",
                     nav='<a href="../ch/cj002.html">← 上一篇</a>｜<a href="../ch/cj003.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
