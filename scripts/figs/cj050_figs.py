#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ050 双图：故事图（HTML·两门并入）、义理图（SVG·定谋/效尤/赏隙）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十一年：两件礼物",
    "sub": "判得对，未必守得住；赢的那天，最见人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "胥命于弭",
         "line": "郑伯与虢公以言语相命，不盟而约。",
         "quote": "（传）二十一年，春，胥命于弭。",
         "note": "从一句话到一件事，中间隔一个春天。", "hi": True},
        {"t": "夏", "head": "同伐王城",
         "line": "两国之兵，同向一城。",
         "quote": "（传）夏，同伐王城。",
         "note": "先有可公开的约定，才有可并进的兵。", "hi": True},
        {"t": "夏", "head": "郑伯将王，自圉门入",
         "line": "王在他的军中。",
         "quote": "（传）郑伯将王，自圉门入。",
         "note": "王在军中，是名。", "hi": True},
        {"t": "夏", "head": "虢叔自北门入",
         "line": "两门分进，断其两面。",
         "quote": "（传）虢叔自北门入。",
         "note": "两门分入，是势。", "hi": True},
        {"t": "夏", "head": "杀王子颓及五大夫",
         "line": "上年拥立子颓的五人，一并诛之。",
         "quote": "（传）杀王子颓及五大夫。",
         "note": "乱终，而周室更弱。", "hi": True},
        {"t": "夏", "head": "享王于阙西辟，乐备",
         "line": "六代之乐、八音之器，全上。",
         "quote": "（传）郑伯享王于阙西辟，乐备。",
         "note": "乐备，比「遍舞」更全。", "hi": True},
        {"t": "夏", "head": "王与之武公之略，自虎牢以东",
         "line": "赐的是郑国旧疆的实地。",
         "quote": "（传）王与之武公之略，自虎牢以东。",
         "note": "纳王得地，不是空名。", "hi": True},
        {"t": "夏", "head": "原伯曰：「郑伯效尤，其亦将有咎」",
         "line": "周之卿士，无立场之私。",
         "quote": "（传）原伯曰：「郑伯效尤，其亦将有咎。」",
         "note": "判词与死讯之间，只隔一个逗号。", "hi": True},
        {"t": "夏", "head": "五月，郑厉公卒",
         "line": "赢的同一年，他死了。",
         "quote": "（传）五月，郑厉公卒。",
         "note": "巧合也是常事：国君中年而卒，国随以乱。", "hi": True},
        {"t": "秋", "head": "王巡虢守，虢公为王宫于玤",
         "line": "为天子筑行宫，王与之酒泉。",
         "quote": "（传）王巡虢守。虢公为王宫于玤，王与之酒泉。",
         "note": "赏亦有劳。", "hi": True},
        {"t": "冬", "head": "鞶鉴与爵：一微一重",
         "line": "王后之革带铜镜予郑伯，礼器之爵予虢公。",
         "quote": "（传）王以后之鞶鉴予之；虢公请器，王予之爵。",
         "note": "同功而异赏，怨从小物生。", "hi": True},
        {"t": "冬", "head": "郑伯由是始恶于王；冬，王归自虢",
         "line": "一切在本年结清，一切在本年埋下。",
         "quote": "（传）郑伯由是始恶于王。冬，王归自虢。",
         "note": "周室之政，自此移于二卿之手。", "hi": True},
    ],
}


def build_svg():
    f = Fig("效尤者，其亦将有咎", "cj050b-xiao-you-zhi-jiu")

    f.t(60, 86, "一　定谋：名与势并用", 10.5, LG, "start")
    a = [("胥命于弭", "相命而不盟"), ("两门并入", "郑南虢北"), ("杀颓与五大夫", "乱终")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 8.0, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　效尤：判过的事，自己做了一遍", 10.5, LG, "start")
    b = [("上年讥「遍舞」", "哀乐失时，殃咎必至"), ("本年「乐备」", "享王阙西，六代俱陈"), ("原伯之判", "其亦将有咎")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 8.0, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 6.7, (OCH if i == 1 else BR))

    f.t(60, 272, "三　赏隙：同功而异赐", 10.5, LG, "start")
    c = [("武公之略", "虎牢以东，实地"), ("鞶鉴予郑伯", "佩饰之微"), ("爵予虢公，郑始恶王", "礼器之重")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.5, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.7, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "他断得对，也守不住：罪判得准，罚落得也准——五月而卒，冬王归自虢", 8.0, BR, "start")

    f.concl("效尤者，其亦将有咎")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj050a",
                     kicker="CJ050　图一 · 故事图",
                     nav='<a href="../ch/cj049.html">← 上一篇</a>｜<a href="../ch/cj050.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
