#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ138 双图：故事图（HTML·三个人的多数）、义理图（SVG·夫善，众之主也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公六年：三个人的多数",
    "sub": "迁新田 · 不袭卫 · 绕角还师",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "授玉于东楹之东",
         "line": "郑伯赴晋拜谢讲和，授玉之位偏在东楹之东。",
         "quote": "（传）郑伯如晋拜成，子游相，授玉于东楹之东。",
         "note": "失位。", "hi": False},
        {"t": "春", "head": "视流而行速",
         "line": "士贞伯当场断他死相：自弃，不安其位，不能久。",
         "quote": "（传）士贞伯曰：「郑伯其死乎？自弃也已！视流而行速，不安其位，宜不能久。」",
         "note": "死相。", "hi": True},
        {"t": "春", "head": "立武由己，非由人也",
         "line": "季文子借鞌之功立武宫，传断「非礼」。",
         "quote": "（传）季文子以鞌之功立武宫，非礼也。听于人以救其难，不可以立武。立武由己，非由人也。",
         "note": "功须自致。", "hi": True},
        {"t": "春", "head": "取鄟，言易也",
         "line": "灭一小国而书「取」，只一个字：来得容易。",
         "quote": "（传）取鄟，言易也。",
         "note": "易取。", "hi": False},
        {"t": "春", "head": "师于针，卫人不保",
         "line": "诸侯侵宋，驻在卫地；卫国信晋，城上不设防。",
         "quote": "（传）师于针，卫人不保。",
         "note": "信任。", "hi": False},
        {"t": "春", "head": "说欲袭卫",
         "line": "夏阳说动心思：打不进都，多抓俘也有功，罪不至死。",
         "quote": "（传）说欲袭卫，曰：「虽不可入，多俘而归，有罪不及死。」",
         "note": "眼前之利。", "hi": False},
        {"t": "春", "head": "若袭之，是弃信也",
         "line": "伯宗拦：抓再多俘，晋无信，拿什么求诸侯。",
         "quote": "（传）伯宗曰：「不可。卫唯信晋，故师在其郊而不设备。若袭之，是弃信也。虽多卫俘，而晋无信，何以求诸侯？」",
         "note": "守信。", "hi": True},
        {"t": "夏", "head": "必居郇瑕氏之地",
         "line": "晋议迁都，诸大夫都说郇瑕沃饶近盐，「国利君乐」。",
         "quote": "（传）诸大夫皆曰：「必居郇瑕氏之地，沃饶而近盬，国利君乐，不可失也。」",
         "note": "近利。", "hi": False},
        {"t": "夏", "head": "土薄水浅，其恶易觏",
         "line": "韩献子说不可：污秽易积，民愁则羸弱，生风湿足肿之疾。",
         "quote": "（传）对曰：「不可。郇瑕氏土薄水浅，其恶易觏。易觏则民愁，民愁则垫隘，于是乎有沉溺重膇之疾。」",
         "note": "择地。", "hi": True},
        {"t": "夏", "head": "不如新田",
         "line": "土厚水深，居之不疾，有汾浍流恶，民从教，十世之利。",
         "quote": "（传）「不如新田，土厚水深，居之不疾，有汾、浍以流其恶，且民从教，十世之利也。」",
         "note": "十世之利。", "hi": True},
        {"t": "夏", "head": "近宝，公室乃贫",
         "line": "国饶则民骄佚，近宝则公室贫，不可谓乐。",
         "quote": "（传）「国饶，则民骄佚。近宝，公室乃贫，不可谓乐。」",
         "note": "反直觉。", "hi": True},
        {"t": "夏", "head": "晋迁于新田",
         "line": "公悦而从之，四月丁丑，晋迁新田。",
         "quote": "（传）公说，从之。夏四月丁丑，晋迁于新田。",
         "note": "落定。", "hi": False},
        {"t": "秋", "head": "楚子重伐郑，郑从晋故也",
         "line": "郑服于晋，楚来问罪；鲁受晋命而侵宋。",
         "quote": "（传）楚子重伐郑，郑从晋故也。冬，季文子如晋，贺迁也。",
         "note": "连动。", "hi": False},
        {"t": "冬", "head": "绕角遇楚，晋师遂侵蔡",
         "line": "栾书救郑，楚师退，晋军顺势侵蔡。",
         "quote": "（传）晋栾书救郑，与楚师遇于绕角。楚师还，晋师遂侵蔡。",
         "note": "顺势。", "hi": False},
        {"t": "冬", "head": "是迁戮也",
         "line": "赵同、赵括请战，三卿谏：戮而不已，又怒楚师，胜亦不令。",
         "quote": "（传）知庄子、范文子、韩献子谏曰：「……是迁戮也。戮而不已，又怒楚师，战必不克。虽克，不令。」乃遂还。",
         "note": "胜而不令。", "hi": True},
        {"t": "冬", "head": "三人占，从二人",
         "line": "众欲战，有人引《商书》劝栾书从众：十一人中只三人不欲。",
         "quote": "（传）或谓栾武子曰：「子之佐十一人，其不欲战者，三人而已。欲战者可谓众矣。《商书》曰：『三人占，从二人。』众故也。」",
         "note": "多数。", "hi": True},
        {"t": "冬", "head": "夫善，众之主也",
         "line": "栾书答：善均则从众；善才是众之主，三卿为主，可谓众矣。",
         "quote": "（传）武子曰：「善钧，从众。夫善，众之主也。三卿为主，可谓众矣。从之，不亦可乎？」",
         "note": "断。", "hi": True},
    ],
}


def build_svg():
    f = Fig("地·信·众：三样长久之择", "cj138b-shan-wei-zhong-zhi")

    f.t(60, 86, "一　择地：十世之利", 10.5, LG, "start")
    a = [("沃饶而近盬", "眼前之利"), ("土薄水浅其恶易觏", "病根"),
         ("民愁则垫隘", "因果"), ("不如新田土厚水深", "十世")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.6, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　择信：不可折现", 10.5, LG, "start")
    b = [("卫人不保", "信晋"), ("说欲袭卫", "贪俘"),
         ("是弃信也", "断"), ("何以求诸侯", "失本")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.0, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　择众：善为主", 10.5, LG, "start")
    c = [("欲战者可谓众", "数人头"), ("三人占从二人", "商书之喻"),
         ("善钧从众", "条件"), ("夫善众之主也", "断")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：郑伯授玉东楹之东而士贞伯断其死；季文子以鞌功立武宫，非礼；取鄟言易；诸侯侵宋而伯宗止袭卫；韩献子主迁新田而公从之；郑悼公卒；鲁受晋命侵宋；楚子重伐郑；栾书救郑，绕角退师而还", 5.6, BR, "start")

    f.concl("夫善，众之主也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj138a",
                     kicker="CJ138　图一 · 故事图",
                     nav='<a href="../ch/cj137.html">← 上一篇</a>｜<a href="../ch/cj138.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
