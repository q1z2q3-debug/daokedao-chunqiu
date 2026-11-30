#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ170 双图：故事图（HTML·记在册子上的一行字）、义理图（SVG·名藏在策）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公二十年：记在册子上的一行字",
    "sub": "名藏在诸侯之策 · 不与民同欲 · 五年不灭，是无天也",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "及莒平，盟于向",
         "line": "孟庄子会莒人，盟于向，因督扬之盟之故。",
         "quote": "（传）二十年春，及莒平。孟庄子会莒人，盟于向，督扬之盟故也。",
         "note": "和。", "hi": False},
        {"t": "夏", "head": "盟于澶渊，齐成故也",
         "line": "齐既服晋，诸侯会盟以定之。",
         "quote": "（传）夏，盟于澶渊，齐成故也。",
         "note": "合。", "hi": False},
        {"t": "秋", "head": "邾人骤至，弗能报也",
         "line": "邾屡犯而鲁无力报复，以诸侯之事未暇。",
         "quote": "（传）邾人骤至，以诸侯之事，弗能报也。",
         "note": "困。", "hi": False},
        {"t": "秋", "head": "孟庄子伐邾以报之",
         "line": "积至秋而后报——一年之事，盟与伐。",
         "quote": "（传）秋，孟庄子伐邾以报之。",
         "note": "报。", "hi": False},
        {"t": "秋", "head": "欲以蔡之晋，蔡人杀之",
         "line": "公子燮欲使蔡事晋，国人杀之。",
         "quote": "（传）蔡公子燮欲以蔡之晋，蔡人杀之。",
         "note": "死。", "hi": True},
        {"t": "秋", "head": "先君与于践土之盟，晋不可弃",
         "line": "蔡文侯欲事晋而畏楚，未行而卒——遗志未酬。",
         "quote": "（传）初，蔡文侯欲事晋，曰：「先君与于践土之盟，晋不可弃，且兄弟也。」畏楚，不能行而卒。",
         "note": "志。", "hi": True},
        {"t": "秋", "head": "言不与民同欲也",
         "line": " 欲事晋而国人杀之——左氏只判其「欲」不同。",
         "quote": "（传）书曰「蔡杀其大夫公子燮」，言不与民同欲也。",
         "note": "判一。", "hi": True},
        {"t": "秋", "head": "愬诸楚曰：与蔡司马同谋",
         "line": "庆虎、庆寅诬公子黄通谋于蔡，借楚讨之。",
         "quote": "（传）陈庆虎、庆寅畏公子黄之偪，愬诸楚曰：「与蔡司马同谋。」",
         "note": "谗。", "hi": True},
        {"t": "秋", "head": "公子黄出奔楚，言非其罪也",
         "line": "书「陈侯之弟」而称弟，明其无罪。",
         "quote": "（传）「陈侯之弟黄出奔楚」，言非其罪也。",
         "note": "判二。", "hi": True},
        {"t": "秋", "head": "五年不灭，是无天也",
         "line": "将奔而呼于国，给权臣定了年限。",
         "quote": "（传）公子黄将出奔，呼于国曰：「庆氏无道……五年不灭，是无天也。」",
         "note": "檄。", "hi": True},
        {"t": "秋", "head": "叔老初聘于齐，礼也",
         "line": "齐庄公新立，鲁遣叔老初聘。",
         "quote": "（传）齐子初聘于齐，礼也。",
         "note": "聘。", "hi": False},
        {"t": "冬", "head": "季武子如宋，报向戌之聘",
         "line": "褚师段迎之受享，季武子赋《常棣》七章与卒章。",
         "quote": "（传）冬，季武子如宋，报向戌之聘也。褚师段逆之以受享，赋《常棣》之七章以卒。",
         "note": "礼一。", "hi": True},
        {"t": "冬", "head": "宋人重贿之",
         "line": "宋以厚礼报之，好既成而后有赠。",
         "quote": "（传）宋人重贿之。",
         "note": "赠。", "hi": False},
        {"t": "冬", "head": "赋《鱼丽》卒章，公赋《南山有台》",
         "line": "一赋「维其时」，一赋「邦家之基」。",
         "quote": "（传）公享之，赋《鱼丽》之卒章。公赋《南山有台》。",
         "note": "礼二。", "hi": True},
        {"t": "冬", "head": "武子去所，曰臣不堪也",
         "line": "君褒之而臣避之——褒与避之间，君臣各安其位。",
         "quote": "（传）武子去所，曰：「臣不堪也。」",
         "note": "止。", "hi": True},
        {"t": "冬", "head": "卫宁惠子疾，召悼子",
         "line": "宁殖病重，召其子宁喜至床前。",
         "quote": "（传）卫宁惠子疾，召悼子曰：……",
         "note": "召。", "hi": True},
        {"t": "冬", "head": "名藏在诸侯之策",
         "line": "「孙林父、宁殖出其君」——一行字，各国史册皆载。",
         "quote": "（传）「名藏在诸侯之策，曰：『孙林父、宁殖出其君。』」",
         "note": "纲一。", "hi": True},
        {"t": "冬", "head": "君入则掩之",
         "line": "唯有国君复位，才能盖住这一行——复位不是复位，是改史。",
         "quote": "（传）「君入则掩之。」",
         "note": "纲二。", "hi": True},
        {"t": "冬", "head": "若能掩之，则吾子也",
         "line": "把父子之名，押在能否洗名上。",
         "quote": "（传）「若能掩之，则吾子也。若不能……」",
         "note": "诺。", "hi": True},
        {"t": "冬", "head": "吾有馁而已，不来食矣",
         "line": "你不替我洗名，我宁可饿着，不吃你的祭。",
         "quote": "（传）「犹有鬼神，吾有馁而已，不来食矣。」悼子许诺，惠子遂卒。",
         "note": "纲三。", "hi": True},
    ],
}


def build_svg():
    f = Fig("盟、欲、名", "cj170b-ming-cang-zai-ce")

    f.t(60, 86, "一　一年之常", 10.5, LG, "start")
    a = [("及莒平，盟于向", "和"), ("盟于澶渊", "合"),
         ("邾骤至而弗能报", "困"), ("伐邾以报", "复")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　欲与天", 10.5, LG, "start")
    b = [("欲以蔡之晋", "志"), ("不与民同欲", "判一"),
         ("五年不灭是无天", "檄"), ("言非其罪也", "判二")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBEAE6" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　礼与名", 10.5, LG, "start")
    c = [("赋《常棣》《鱼丽》", "礼"), ("臣不堪也", "止"),
         ("名藏在诸侯之策", "纲一"), ("有馁而已，不来食", "纲二")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i >= 2 else BR),
               fill=("#FBEAE6" if i >= 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i >= 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i >= 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：督扬之盟故再盟于向；齐成而诸侯盟澶渊；蔡文侯欲事晋而畏楚未行；庆虎庆寅诬公子黄；叔老初聘齐；季武子如宋赋诗三段而避席不受褒；日有食之", 5.6, BR, "start")

    f.concl("名藏在策")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj170a",
                     kicker="CJ170　图一 · 故事图",
                     nav='<a href="../ch/cj169.html">← 上一篇</a>｜<a href="../ch/cj170.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
