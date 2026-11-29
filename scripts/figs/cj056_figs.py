#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ056 双图：故事图（HTML·一支队伍的本钱）、义理图（SVG·界/霸/蓄）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十七年：一支队伍的本钱",
    "sub": "礼乐慈爱，战所畜也；兵之本在平时",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公会杞伯姬于洮",
         "line": "父女相见，史书「会」。",
         "quote": "（经）二十有七年，春，公会杞伯姬于洮。",
         "note": "君与女相见，亦须有名。", "hi": True},
        {"t": "春", "head": "「非事也」：与民事无关",
         "line": "三字断语，后接三条界。",
         "quote": "（传）公会杞伯姬于洮，非事也。",
         "note": "春秋之礼，不问情，只问名。", "hi": True},
        {"t": "春", "head": "天子非展义不巡守",
         "line": "出必有名。",
         "quote": "（传）天子非展义不巡守。",
         "note": "巡守不为游观。", "hi": True},
        {"t": "春", "head": "诸侯非民事不举",
         "line": "动必系民。",
         "quote": "（传）诸侯非民事不举。",
         "note": "出行须有民事之名。", "hi": True},
        {"t": "春", "head": "卿非君命不越竟",
         "line": "行必有命。",
         "quote": "（传）卿非君命不越竟。",
         "note": "此句是下文葬原仲的判词。", "hi": True},
        {"t": "夏", "head": "同盟于幽，陈郑服也",
         "line": "霸之成，在服不在战。",
         "quote": "（传）夏，同盟于幽，陈、郑服也。",
         "note": "服者，人心归之。", "hi": True},
        {"t": "秋", "head": "公子友如陈，葬原仲",
         "line": "为旧交而出境会葬。",
         "quote": "（传）秋，公子友如陈，葬原仲，非礼也。",
         "note": "人情越界，仍为非礼。", "hi": True},
        {"t": "秋", "head": "「原仲，季友之旧也」",
         "line": "五个字，把「非礼」说透。",
         "quote": "（传）原仲，季友之旧也。",
         "note": "同情，而不宽纵。", "hi": True},
        {"t": "冬", "head": "杞伯姬来，归宁也",
         "line": "回娘家省亲，曰「来」。",
         "quote": "（传）冬，杞伯姬来，归宁也。",
         "note": "同一行为，不同的字，不同的罪。", "hi": True},
        {"t": "冬", "head": "莒庆逆叔姬；杞伯来朝；会齐侯于城濮",
         "line": "婚娶、朝聘、会盟，一岁之内。",
         "quote": "（经）莒庆来逆叔姬。杞伯来朝。公会齐侯于城濮。",
         "note": "界立之后，往来才有序。", "hi": True},
        {"t": "冬", "head": "晋侯将伐虢，士蒍曰「不可」",
         "line": "「虢公骄，若骤得胜于我，必弃其民。」",
         "quote": "（传）晋侯将伐虢，士蒍曰：「不可。虢公骄……」",
         "note": "等他自弃其民，再伐。", "hi": True},
        {"t": "冬", "head": "「礼乐慈爱，战所畜也」",
         "line": "民让事、乐和、爱亲、哀丧，而后可用。",
         "quote": "（传）夫礼乐慈爱，战所畜也。",
         "note": "四样平时无用，战时无价。", "hi": True},
        {"t": "冬", "head": "「虢弗畜也，亟战将饥」；王赐齐侯命，请伐卫",
         "line": "一句断语，胜过十年战报。",
         "quote": "（传）虢弗畜也，亟战将饥。王使召伯廖赐齐侯命，且请伐卫。",
         "note": "赐命是名，伐卫是实，名与实一手交讫。", "hi": True},
    ],
}


def build_svg():
    f = Fig("礼乐慈爱，战所畜也", "cj056b-li-yue-ci-ai")

    f.t(60, 86, "一　界：三种身份，三条线", 10.5, LG, "start")
    a = [("天子：非展义不巡守", "出必有名"), ("诸侯：非民事不举", "动必系民"),
         ("卿：非君命不越竟", "行必有命")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 7.0, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　私：人情亦须有名", 10.5, LG, "start")
    b = [("公会杞伯姬于洮", "非事也"), ("公子友如陈葬原仲", "非礼也"),
         ("原仲，季友之旧也", "同情而不宽纵")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.9, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 6.9, (OCH if i == 1 else BR))

    f.t(60, 272, "三　蓄：兵之本在平时", 10.5, LG, "start")
    c = [("让事·乐和", "肯让，肯和"), ("爱亲·哀丧", "爱其亲，哀其死"),
         ("虢弗畜，亟战将饥", "不蓄则民疲")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.6, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.8, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同盟于幽，陈郑服：霸以服成，不以战胜；赐齐侯命而请伐卫：王有名，霸有兵，一手交讫", 7.6, BR, "start")

    f.concl("礼乐慈爱，战所畜也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj056a",
                     kicker="CJ056　图一 · 故事图",
                     nav='<a href="../ch/cj055.html">← 上一篇</a>｜<a href="../ch/cj056.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
