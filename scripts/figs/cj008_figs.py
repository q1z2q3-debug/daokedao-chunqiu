#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ008 双图：故事图（HTML·名之所出）、义理图（SVG·三层来路）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公八年：名之所出",
    "sub": "姓从生，氏从土，族从字，谥从行——四个出处，一处不可虚",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "宋公、卫侯遇于垂（犬丘）",
         "line": "齐侯将为宋、卫解和，已有会期；宋公用币请于卫，请先相见，故遇于犬丘。",
         "quote": "八年春，齐侯将平宋、卫，有会期。宋公以币请于卫，请先相见，故遇于犬丘。",
         "note": "两个小国先私下见面——礼未行，意已成。"},
        {"t": "三月", "head": "郑伯使宛来归祊：以祊易许田",
         "line": "郑伯请释泰山之祀而祀周公，以泰山之祊易鲁之许田；三月使宛来归祊，不祀泰山也。庚寅，我入祊。",
         "quote": "郑伯请释泰山之祀而祀周公，以泰山之祊易许田。三月，郑伯使宛来归祊，不祀泰山也。",
         "note": "以田易田本无不可；不可的是理由——「不再祭」。", "hi": True},
        {"t": "夏", "head": "虢公忌父始作卿士于周",
         "line": "虢公忌父开始在周任卿士。",
         "quote": "夏，虢公忌父始作卿士于周。",
         "note": "郑伯本为周卿士，王分其政于虢：王与郑的裂缝自此开。"},
        {"t": "四月", "head": "郑忽逆妇妫：先配而后祖",
         "line": "郑公子忽赴陈迎妇，先成婚而后告庙。陈鍼子曰「是不为夫妇，诬其祖矣，非礼也，何以能育」。",
         "quote": "陈鍼子送女，先配而后祖。鍼子曰：「是不为夫妇，诬其祖矣，非礼也，何以能育？」",
         "note": "序不是形式，是承认：不告庙，则此婚在祖前不成立。", "hi": True},
        {"t": "秋", "head": "会于温，盟于瓦屋：释东门之役",
         "line": "齐人终于使宋、卫与郑和解。会于温，盟于瓦屋，以解隐公四年东门之围。",
         "quote": "齐人卒平宋、卫于郑。秋，会于温，盟于瓦屋，以释东门之役，礼也。",
         "note": "四年前的一场围城，四年后一次盟会了账。"},
        {"t": "八月", "head": "郑伯以齐人朝王 · 葬蔡宣公",
         "line": "郑伯率齐人朝见周王，传曰「礼也」。八月，葬蔡宣公。",
         "quote": "八月丙戌，郑伯以齐人朝王，礼也。",
         "note": "同一年：周王分郑之政于虢，郑伯却率齐来朝——各算各的账。"},
        {"t": "九月", "head": "公及莒人盟于浮来：成纪好",
         "line": "隐公与莒人盟于浮来，以成全与纪国之好。",
         "quote": "公及莒人盟于浮来，以成纪好也。",
         "note": "鲁为纪与莒解怨：小国的和平，多由第三者斡旋。"},
        {"t": "冬", "head": "无骇卒：请谥与族，命为展氏",
         "line": "无骇卒，羽父请谥与族。公问族于众仲，众仲对以天子赐姓命氏、诸侯以字为族之法；公命以字为展氏。",
         "quote": "冬，无骇卒。羽父请谥与族……众仲对曰：「天子建德，因生以赐姓，胙之土而命之氏。诸侯以字为谥，因以为族。官有世功，则有官族，邑亦如之。」公命以字为展氏。",
         "note": "全书最系统的一段命名制度：名字是来路，不是标签。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三层来路：姓 · 氏 · 族", "cj008b-san-ceng-lai-lu")

    bands = [
        (96, "天子", "因生以赐姓　　胙之土而命之氏", "姓与氏，皆非自取，是授"),
        (176, "诸侯", "以字为谥，因以为族", "族从字出，字从行出"),
        (256, "卿大夫", "官有世功，则有官族　　邑亦如之", "唯一自致之门：功与邑"),
    ]
    for y, who, rule, note in bands:
        f.t(60, y + 20, who, 14, INK, "start")
        f.rect(150, y, 400, 46, stroke=BR, fill="#FCFAF6")
        f.t(170, y + 30, rule, 12, INK, "start")
        f.t(60, y + 62, note, 10, LG, "start")
    f.arr(350, 142, 350, 176, BR, 0.8)
    f.arr(350, 222, 350, 256, BR, 0.8)

    f.rect(150, 342, 400, 46, stroke=OCH, fill="#FBF3EC")
    f.t(350, 371, "公命以字为展氏", 15, OCH, "middle")
    f.t(60, 371, "落地", 10.5, LG, "start")
    f.arr(350, 306, 350, 340, BR, 0.8)

    f.concl("名字不是标签，是来路：每一环都有出处，每一环都可核")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj008a",
                     kicker="CJ008　图一 · 故事图",
                     nav='<a href="../ch/cj007.html">← 上一篇</a>｜<a href="../ch/cj008.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
