#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ130 双图：故事图（HTML·盗贼自己走了）、义理图（SVG·善人在上）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十六年：盗贼自己走了",
    "sub": "一个善人站上去，一整国的侥幸就失效",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "灭赤狄甲氏及留吁、铎辰",
         "line": "收狄三年，到这一年收完了。",
         "quote": "（传）十六年春，晋士会帅师灭赤狄甲氏及留吁、铎辰。",
         "note": "终。", "hi": False},
        {"t": "春", "head": "以黻冕命士会将中军",
         "line": "献俘于王，请命而后正式任命：执政兼太傅。",
         "quote": "（传）三月，献狄俘。晋侯请于王，戊申，以黻冕命士会将中军，且为大傅。",
         "note": "王命。", "hi": True},
        {"t": "春", "head": "晋国之盗逃奔于秦",
         "line": "没有抓，没有杀，他们自己走了。",
         "quote": "（传）于是晋国之盗逃奔于秦。",
         "note": "治理的最高评价。", "hi": True},
        {"t": "春", "head": "禹称善人，不善人远",
         "line": "羊舌职用一个古事解释这件事。",
         "quote": "（传）羊舌职曰：「吾闻之，禹称善人，不善人远，此之谓也夫。」",
         "note": "举。", "hi": True},
        {"t": "春", "head": "如临深渊，如履薄冰",
         "line": "为什么人人小心？因为上面有人。",
         "quote": "（传）《诗》曰：「战战兢兢，如临深渊，如履薄冰。」善人在上也。",
         "note": "标准在场。", "hi": True},
        {"t": "春", "head": "善人在上，则国无幸民",
         "line": "这一年的判词，八个字。",
         "quote": "（传）「善人在上，则国无幸民。谚曰：『民之多幸，国之不幸也。』是无善人之谓也。」",
         "note": "断。", "hi": True},
        {"t": "夏", "head": "人火之也",
         "line": "东都台榭起火，史官写明：是人放的。",
         "quote": "（传）夏，成周宣榭火，人火之也。",
         "note": "责任。", "hi": True},
        {"t": "夏", "head": "人火曰火，天火曰灾",
         "line": "同样的火，两个名字。",
         "quote": "（传）凡火，人火曰火，天火曰灾。",
         "note": "两字分人天。", "hi": True},
        {"t": "秋", "head": "郯伯姬来归，出也",
         "line": "五个字，加两个字的解释。",
         "quote": "（经）秋，郯伯姬来归。（传）出也。",
         "note": "史笔克制。", "hi": False},
        {"t": "冬", "head": "殽烝：一顿饭的切法",
         "line": "肉为什么切成块？士会悄悄问了一句。",
         "quote": "（传）冬，晋侯使士会平王室，定王享之，原襄公相礼，殽烝。武子私问其故。",
         "note": "敏感。", "hi": True},
        {"t": "冬", "head": "王享有体荐，宴有折俎",
         "line": "天子把「诸侯享、卿宴」的差别讲给他听。",
         "quote": "（传）王曰：「王享有体荐，宴有折俎。公当享，卿当宴，王室之礼也。」",
         "note": "礼之差。", "hi": True},
        {"t": "冬", "head": "以修晋国之法",
         "line": "回国后研习典礼，把学到的礼写成国法。",
         "quote": "（传）武子归而讲求典礼，以修晋国之法。",
         "note": "落地。", "hi": True},
    ],
}


def build_svg():
    f = Fig("善人·火灾·殽烝：三则小传", "cj130b-shan-ren-zai-shang")

    f.t(60, 86, "一　善人在上：盗自走", 10.5, LG, "start")
    a = [("请于王而命卿", "王命"), ("晋国之盗奔秦", "政效"),
         ("禹称善人", "不善人远"), ("国无幸民", "断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.0, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　火与灾：责任的分法", 10.5, LG, "start")
    b = [("宣榭火", "人火之也"), ("人火曰火", "人为"),
         ("天火曰灾", "天降"), ("郯伯姬来归", "出也")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.0, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　殽烝：礼的差别与落地", 10.5, LG, "start")
    c = [("武子私问其故", "敢问"), ("体荐／折俎", "享／宴"),
         ("公当享，卿当宴", "身份秩序"), ("以修晋国之法", "落地")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：士会帅师灭赤狄甲氏留吁铎辰而献狄俘；王室因毛召之难复乱、王孙苏奔晋而晋人复之；冬大有年。全篇三小段各有其妙：盗奔见政效，火灾见书法，殽烝见礼学", 5.6, BR, "start")

    f.concl("善人在上")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj130a",
                     kicker="CJ130　图一 · 故事图",
                     nav='<a href="../ch/cj129.html">← 上一篇</a>｜<a href="../ch/cj130.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
