#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ143 双图：故事图（HTML·河两岸）、义理图（SVG·始之不从）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公十一年：河两岸",
    "sub": "令狐之盟 · 声伯夺妇 · 郤至争田",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋人以公为贰于楚",
         "line": "鲁公自晋归，晋人疑其亲楚而扣留；公请受盟，然后放归。",
         "quote": "（传）晋人以公为贰于楚，故止公。公请受盟，而后使归。",
         "note": "疑与赎。", "hi": False},
        {"t": "春", "head": "郤犨来聘，且莅盟",
         "line": "晋使郤犨来聘，并参与鲁国的盟誓。",
         "quote": "（传）郤犨来聘，且莅盟。",
         "note": "聘盟。", "hi": False},
        {"t": "春", "head": "吾不以妾为姒",
         "line": "声伯之母来时未行聘礼，穆姜不认她为平辈；生声伯后即被遣出。",
         "quote": "（传）声伯之母不聘，穆姜曰：「吾不以妾为姒。」生声伯而出之。",
         "note": "名分。", "hi": False},
        {"t": "春", "head": "夺施氏妇以与之",
         "line": "郤犨求婚，声伯把已嫁施孝叔的外妹夺来给他。",
         "quote": "（传）郤犨来聘，求妇于声伯。声伯夺施氏妇以与之。",
         "note": "无情。", "hi": True},
        {"t": "春", "head": "鸟兽犹不失俪",
         "line": "妇人问丈夫：鸟兽都不肯丢开伴侣，你打算怎么办？",
         "quote": "（传）妇人曰：「鸟兽犹不失俪，子将若何？」",
         "note": "人之常。", "hi": True},
        {"t": "春", "head": "吾不能死亡",
         "line": "丈夫答：我不能为你而死，也不能带你逃亡。她于是走了。",
         "quote": "（传）曰：「吾不能死亡。」妇人遂行，生二子于郤氏。",
         "note": "软弱。", "hi": True},
        {"t": "后", "head": "沉其二子",
         "line": "郤氏亡，她被送回施氏；施氏迎于河，把她的两个儿子沉进河里。",
         "quote": "（传）晋人归之施氏，施氏逆诸河，沉其二子。",
         "note": "报复。", "hi": True},
        {"t": "后", "head": "将何以终，遂誓施氏",
         "line": "她斥其无信无义，誓不复为施氏之妇。",
         "quote": "（传）妇人怒曰：「已不能庇其伉俪而亡之，又不能字人之孤而杀之，将何以终？」遂誓施氏。",
         "note": "判词。", "hi": True},
        {"t": "夏", "head": "季文子如晋报聘",
         "line": "季文子往晋报聘，并参与盟誓。",
         "quote": "（传）夏，季文子如晋报聘，且莅盟也。",
         "note": "礼。", "hi": False},
        {"t": "夏", "head": "盟于鄄而入，三日复出",
         "line": "周公楚与伯舆争政不胜而出，王使人盟而复之，三日后又奔晋。",
         "quote": "（传）周公楚……怒而出。及阳樊，王使刘子复之，盟于鄄而入。三日，复出奔晋。",
         "note": "无定。", "hi": False},
        {"t": "秋", "head": "温，吾故也",
         "line": "郤至与周争鄇田，说温是我的旧邑。",
         "quote": "（传）晋郤至与周争鄇田……郤至曰：「温，吾故也，故不敢失。」",
         "note": "争。", "hi": False},
        {"t": "秋", "head": "若治其故，则王官之邑也",
         "line": "刘子、单子把温的来历数回苏忿生，断为王朝官邑：你怎么能得到？",
         "quote": "（传）刘子、单子曰：「……若治其故，则王官之邑也，子安得之？」晋侯使郤至勿敢争。",
         "note": "断。", "hi": True},
        {"t": "冬", "head": "华元合晋楚之成",
         "line": "宋华元既善子重又善栾书，冬如楚遂如晋，促成晋楚和好。",
         "quote": "（传）冬，华元如楚，遂如晋，合晋、楚之成。",
         "note": "枢纽。", "hi": False},
        {"t": "冬", "head": "秦伯不肯涉河",
         "line": "秦晋约盟令狐，晋侯先至；秦伯停在对岸，不肯过河。",
         "quote": "（传）秦、晋为成，将会于令狐。晋侯先至焉，秦伯不肯涉河，次于王城。",
         "note": "开端。", "hi": True},
        {"t": "冬", "head": "两盟于两岸",
         "line": "秦使史颗盟晋侯于河东，晋使郤犨盟秦伯于河西。",
         "quote": "（传）使史颗盟晋侯于河东。晋郤犨盟秦伯于河西。",
         "note": "分裂。", "hi": True},
        {"t": "冬", "head": "始之不从，其可质乎",
         "line": "范文子断：斋盟所以质信，会所是信之始；开头就不来，还质什么。",
         "quote": "（传）范文子曰：「是盟也何益？齐盟，所以质信也。会所，信之始也。始之不从，其可质乎？」",
         "note": "断。", "hi": True},
        {"t": "冬", "head": "秦伯归而背晋成",
         "line": "回去之后，秦伯就把这个盟约背弃了。",
         "quote": "（传）秦伯归而背晋成。",
         "note": "验。", "hi": True},
    ],
}


def build_svg():
    f = Fig("始之不从：一河两岸与三桩无信", "cj143b-shi-zhi-bu-cong")

    f.t(60, 86, "一　盟：开端即失", 10.5, LG, "start")
    a = [("晋侯先至", "等"), ("秦伯不涉河", "避"),
         ("两盟于两岸", "裂"), ("始之不从", "断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　人：夺妇与沉子", 10.5, LG, "start")
    b = [("声伯夺妇", "无情"), ("鸟兽不失俪", "常"),
         ("不能死亡", "弱"), ("沉其二子", "报")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　物：争田与来源", 10.5, LG, "start")
    c = [("温，吾故也", "争"), ("治其故", "溯"),
         ("王官之邑", "断"), ("勿敢争", "止")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：鲁公受盟而归；季文子如晋报聘莅盟；周公楚争政不胜出奔、盟三日复出；宣伯聘齐修好；秦伯背成，次年遂有麻隧之战", 5.6, BR, "start")

    f.concl("始之不从")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj143a",
                     kicker="CJ143　图一 · 故事图",
                     nav='<a href="../ch/cj142.html">← 上一篇</a>｜<a href="../ch/cj143.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
