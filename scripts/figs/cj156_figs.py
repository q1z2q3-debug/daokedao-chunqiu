#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ156 双图：故事图（HTML·两个「我以为」）、义理图（SVG·恃不可恃）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公六年：两个「我以为」",
    "sub": "恃不可恃 · 鄫恃赂 · 莱恃谋",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "杞桓公卒，始赴以名",
         "line": "同盟之国，讣告开始写名字——名字一写，就有责。",
         "quote": "（传）六年春，杞桓公卒，始赴以名，同盟故也。",
         "note": "盟。", "hi": True},
        {"t": "春", "head": "少相狎，长相优，又相谤",
         "line": "宋华弱与乐辔：先无间，次无礼，终无信。",
         "quote": "（传）宋华弱与乐辔少相狎，长相优，又相谤也。",
         "note": "三段坏。", "hi": True},
        {"t": "春", "head": "以弓梏华弱于朝",
         "line": "子荡在朝堂上用弓套住华弱的脖子。",
         "quote": "（传）子荡怒，以弓梏华弱于朝。",
         "note": "辱。", "hi": True},
        {"t": "春", "head": "司武而梏于朝，难以胜矣",
         "line": "平公断：身为司马，在朝堂上被套住脖颈，威信已尽。",
         "quote": "（传）平公见之，曰：「司武而梏于朝，难以胜矣！」遂逐之。",
         "note": "失名。", "hi": True},
        {"t": "夏", "head": "宋华弱来奔",
         "line": "华弱奔鲁。",
         "quote": "（经）夏，宋华弱来奔。",
         "note": "奔。", "hi": False},
        {"t": "夏", "head": "同罪异罚，非刑也",
         "line": "子罕争：同错异罚，不叫刑；朝堂专辱，罪莫大焉。",
         "quote": "（传）司城子罕曰：「同罪异罚，非刑也。专戮于朝，罪孰大焉！」",
         "note": "刑之平。", "hi": True},
        {"t": "夏", "head": "亦逐子荡，射门而咒",
         "line": "平公亦逐子荡；子荡射子罕之门：「几日而不我从？」",
         "quote": "（传）亦逐子荡。子荡射子罕之门，曰：「几日而不从我？」",
         "note": "怨。", "hi": True},
        {"t": "夏", "head": "子罕善之如初",
         "line": "子罕待之如初，不计较。",
         "quote": "（传）子罕善之如初。",
         "note": "常。", "hi": True},
        {"t": "秋", "head": "滕成公来朝，始朝公也",
         "line": "滕君首次朝见少年襄公。",
         "quote": "（传）秋，滕成公来朝，始朝公也。",
         "note": "朝。", "hi": False},
        {"t": "秋", "head": "莒人灭鄫，鄫恃赂也",
         "line": "鄫仗着送过礼、打点过，便不设防——遂亡。",
         "quote": "（传）莒人灭鄫，鄫恃赂也。",
         "note": "恃一。", "hi": True},
        {"t": "冬", "head": "何故亡鄫",
         "line": "晋人以鄫之亡责鲁；季武子如晋，「且听命」。",
         "quote": "（传）晋人以鄫故来讨，曰：「何故亡鄫？」季武子如晋见，且听命。",
         "note": "问责。", "hi": True},
        {"t": "冬", "head": "穆叔如邾，聘且修平",
         "line": "去年狐骀之败的旧怨，一趟聘问轻轻放下。",
         "quote": "（传）冬，穆叔如邾，聘，且修平。",
         "note": "修平。", "hi": False},
        {"t": "冬", "head": "晏弱城东阳，遂围莱",
         "line": "齐人先筑城、再围城——最笨的准备。",
         "quote": "（传）晏弱城东阳，而遂围莱。",
         "note": "备。", "hi": True},
        {"t": "冬", "head": "堙之环城，傅于堞",
         "line": "环城堆土成山，一直堆到女墙根。",
         "quote": "（传）甲寅，堙之环城，傅于堞。",
         "note": "工。", "hi": True},
        {"t": "冬", "head": "王湫、正舆子、棠人军齐师",
         "line": "莱之救兵三合，一战而被齐师大败。",
         "quote": "（传）乙未，王湫帅师及正舆子、棠人军齐师，齐师大败之。",
         "note": "战。", "hi": False},
        {"t": "冬", "head": "丁未，入莱",
         "line": "齐军入莱，莱共公浮柔奔棠。",
         "quote": "（传）丁未，入莱。莱共公浮柔奔棠。",
         "note": "破。", "hi": True},
        {"t": "冬", "head": "奔莒，莒人杀之",
         "line": "王湫、正舆子奔莒，反被莒人所杀——所恃之地即杀身之地。",
         "quote": "（传）正舆子、王湫奔莒，莒人杀之。",
         "note": "反噬。", "hi": True},
        {"t": "冬", "head": "献莱宗器于襄宫",
         "line": "陈无宇把莱国宗庙宝器献入齐襄公庙，以战利告庙。",
         "quote": "（传）陈无宇献莱宗器于襄宫。",
         "note": "告庙。", "hi": True},
        {"t": "冬", "head": "围棠而灭之，迁莱于郳",
         "line": "十一月丙辰灭棠；迁莱民于郳；高厚、崔杼定其田。",
         "quote": "（传）晏弱围棠，十一月丙辰，而灭之。迁莱于郳。高厚、崔杼定其田。",
         "note": "亡之流程。", "hi": True},
        {"t": "冬", "head": "莱恃谋也",
         "line": "《左传》断语：莱亡，亡于所恃的那条谋。",
         "quote": "（传）十一月，齐侯灭莱，莱恃谋也。",
         "note": "恃二。", "hi": True},
    ],
}


def build_svg():
    f = Fig("两恃而亡，一梏而逐", "cj156b-shi-bu-ke-shi")

    f.t(60, 86, "一　恃：两国之亡", 10.5, LG, "start")
    a = [("鄫恃赂", "不备"), ("莒人灭鄫", "亡一"),
         ("莱恃谋", "不备"), ("齐侯灭莱", "亡二")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i in (0, 2) else BR),
               fill=("#FBF3EC" if i in (0, 2) else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i in (0, 2) else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i in (0, 2) else BR))

    f.t(60, 178, "二　梏：刑之不平", 10.5, LG, "start")
    b = [("以弓梏于朝", "辱"), ("司武难以胜", "失名"),
         ("同罪异罚非刑", "争"), ("亦逐子荡", "平")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　常：善之如初", 10.5, LG, "start")
    c = [("射门而咒", "怨"), ("善之如初", "常"),
         ("始赴以名", "盟"), ("何故亡鄫", "责")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：滕成公始朝；穆叔如邾聘且修平；晏弱城东阳、堙之环城傅于堞，丁未入莱；陈无宇献莱宗器于襄宫，迁莱于郳，高厚崔杼定其田", 5.6, BR, "start")

    f.concl("恃不可恃")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj156a",
                     kicker="CJ156　图一 · 故事图",
                     nav='<a href="../ch/cj155.html">← 上一篇</a>｜<a href="../ch/cj156.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
