#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ116 双图：故事图（HTML·撞在槐树上的那个人）、义理图（SVG·书法不隐）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公二年：撞在槐树上的那个人",
    "sub": "一条羊羹、一把狗、一篮饭、一行字",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "大棘之败",
         "line": "宋师败绩，华元被囚，乐吕被获。",
         "quote": "（传）战于大棘，宋师败绩，囚华元，获乐吕，及甲车四百六十乘，俘二百五十人，馘百人。",
         "note": "一败至此。", "hi": True},
        {"t": "春", "head": "倒戟而出之，获狂狡",
         "line": "伸手救人，反被对方擒住。",
         "quote": "（传）狂狡辂郑人，郑人入于井，倒戟而出之，获狂狡。君子曰：「失礼违命，宜其为禽也。」",
         "note": "战阵之上，礼是果断。", "hi": True},
        {"t": "春", "head": "畴昔之羊，子为政",
         "line": "一碗羊羹没分到，驾车人记了一辈子。",
         "quote": "（传）华元杀羊食士，其御羊斟不与。及战，曰：「畴昔之羊，子为政；今日之事，我为政。」",
         "note": "私憾，可以败一国。", "hi": True},
        {"t": "春", "head": "非马也，其人也",
         "line": "华元逃归，当面问驾车人。",
         "quote": "（传）见叔牂，曰：「子之马然也。」对曰：「非马也，其人也。」",
         "note": "责任在哪里。", "hi": True},
        {"t": "春", "head": "弃甲复来",
         "line": "筑城的人唱起将军的败相。",
         "quote": "（传）城者讴曰：「睅其目，皤其腹，弃甲而复。于思于思，弃甲复来。」",
         "note": "百姓之口，最快。", "hi": True},
        {"t": "夏", "head": "从台上弹人",
         "line": "国君以打人为乐，以杀宰夫为常。",
         "quote": "（传）晋灵公不君，厚敛以雕墙，从台上弹人而观其辟丸也。",
         "note": "君不君，政即戏。", "hi": True},
        {"t": "夏", "head": "过而能改，善莫大焉",
         "line": "士季先进谏，国君说「我会改」。",
         "quote": "（传）稽首而对曰：「人谁无过？过而能改，善莫大焉。」……犹不改。",
         "note": "一句空诺。", "hi": True},
        {"t": "夏", "head": "贼民之主，不忠",
         "line": "刺客看见一个人在家也端坐待朝。",
         "quote": "（传）麑退，叹而言曰：「不忘恭敬，民之主也。贼民之主，不忠；弃君之命，不信。有一于此，不如死也。」触槐而死。",
         "note": "恭敬能救人，也能杀人。", "hi": True},
        {"t": "秋", "head": "弃人用犬，虽猛何为",
         "line": "酒宴伏甲，车右提弥明搏杀獒犬而死。",
         "quote": "（传）公嗾夫獒焉，明搏而杀之。盾曰：「弃人用犬，虽猛何为。」斗且出，提弥明死之。",
         "note": "为主而死。", "hi": True},
        {"t": "秋", "head": "翳桑之饿人也",
         "line": "一篮饭记了多年，倒戟相报。",
         "quote": "（传）既而与为公介，倒戟以御公徒，而免之。问何故。对曰：「翳桑之饿人也。」",
         "note": "报恩不告名。", "hi": True},
        {"t": "秋", "head": "赵盾弑其君",
         "line": "太史写五个字，拿到朝堂上。",
         "quote": "（传）太史书曰：「赵盾弑其君。」以示于朝。……对曰：「子为正卿，亡不越竟，反不讨贼，非子而谁？」",
         "note": "责任落在职位上。", "hi": True},
        {"t": "秋", "head": "书法不隐，为法受恶",
         "line": "孔子叹：良史与良大夫，同在一笔。",
         "quote": "（传）孔子曰：「董狐，古之良史也，书法不隐。赵宣子，古之良大夫也，为法受恶。惜也，越竟乃免。」",
         "note": "断语。", "hi": True},
    ],
}


def build_svg():
    f = Fig("笔与命：一国之年的四件事", "cj116b-shu-fa-bu-yin")

    f.t(60, 86, "一　宋：一战与一羹", 10.5, LG, "start")
    a = [("大棘之败", "甲车四百六十"), ("狂狡倒戟", "救人反被擒"),
         ("羊斟私憾", "子为政我为政"), ("城者之讴", "弃甲复来")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 2 else INK))
        f.t(x + 71, 146, n, 5.8, (OCH if i == 2 else BR))

    f.t(60, 178, "二　晋：一君与三义", 10.5, LG, "start")
    b = [("灵公不君", "弹人雕墙"), ("士季进谏", "善莫大焉"),
         ("鉏麑触槐", "不忠不信"), ("提弥明死之", "弃人用犬")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.2, INK)
        f.t(x + 71, 238, n, 6.2, BR)

    f.t(60, 272, "三　责：位与笔", 10.5, LG, "start")
    c = [("翳桑一饭", "倒戟免之"), ("亡不越竟", "未出国境"),
         ("反不讨贼", "不讨赵穿"), ("太史之书", "赵盾弑君")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：秦围焦而赵盾救焦、自阴地侵郑报大棘；楚鬥椒救郑，「姑益其疾」而去；立公子黑臀，重建公族", 6.6, BR, "start")

    f.concl("书法不隐")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj116a",
                     kicker="CJ116　图一 · 故事图",
                     nav='<a href="../ch/cj115.html">← 上一篇</a>｜<a href="../ch/cj116.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
