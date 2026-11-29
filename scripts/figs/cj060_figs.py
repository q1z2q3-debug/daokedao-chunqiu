#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ060 双图：故事图（HTML·献上去的俘虏）、义理图（SVG·三条凡例）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公三十一年：献上去的俘虏",
    "sub": "功劳越大，手越要收",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "筑台于郎",
         "line": "农时动土，造第一座台。",
         "quote": "（经）三十有一年春，筑台于郎。",
         "note": "台是观游之所，非急务。", "hi": True},
        {"t": "夏四月", "head": "薛伯卒；筑台于薛",
         "line": "邻国之君刚死，又造一座台。",
         "quote": "（经）夏四月，薛伯卒。筑台于薛。",
         "note": "两事同月，并记。", "hi": True},
        {"t": "夏六月", "head": "齐侯来献戎捷",
         "line": "齐桓把伐戎的战利品，送到鲁国。",
         "quote": "（传）三十一年，夏六月，齐侯来献戎捷。",
         "note": "上年的谋，今年的献。", "hi": True},
        {"t": "夏六月", "head": "非礼也",
         "line": "史官只写四个字。",
         "quote": "（传）非礼也。",
         "note": "《春秋》不给强者让路。", "hi": True},
        {"t": "夏六月", "head": "四夷之功，则献于王",
         "line": "打夷狄的功，归天子。",
         "quote": "（传）凡诸侯有四夷之功，则献于王。",
         "note": "受者有定，唯王。", "hi": True},
        {"t": "夏六月", "head": "王以警于夷",
         "line": "俘虏不是人货，是告示。",
         "quote": "（传）王以警于夷。",
         "note": "谁拿它，谁替王说话。", "hi": True},
        {"t": "夏六月", "head": "中国则否",
         "line": "诸夏之间，赢了也不献。",
         "quote": "（传）中国则否。",
         "note": "诸夏是亲戚，不是敌人。", "hi": True},
        {"t": "夏六月", "head": "诸侯不相遗俘",
         "line": "连互相赠送都不许。",
         "quote": "（传）诸侯不相遗俘。",
         "note": "俘虏不入流通。", "hi": True},
        {"t": "秋", "head": "筑台于秦",
         "line": "第三座台，还在农时。",
         "quote": "（经）秋，筑台于秦。",
         "note": "三台连书，即判词。", "hi": True},
        {"t": "秋", "head": "一岁三台",
         "line": "春郎、夏薛、秋秦。",
         "quote": "（经）春筑台于郎，夏筑台于薛，秋筑台于秦。",
         "note": "夺的是耕，不是钱。", "hi": True},
        {"t": "冬", "head": "不雨",
         "line": "经只记两个字。",
         "quote": "（经）冬，不雨。",
         "note": "最重的评语，最轻的笔。", "hi": True},
        {"t": "冬", "head": "一年之账",
         "line": "三座台，一场胜，一个「不」字。",
         "quote": "（传）非礼也。（经）冬，不雨。",
         "note": "霸者亦有手，手须收。", "hi": True},
    ],
}


def build_svg():
    f = Fig("诸侯不相遗俘", "cj060b-zhu-hou-bu-xiang-yi-fu")

    f.t(60, 86, "一　献：受者有定，唯王", 10.5, LG, "start")
    a = [("四夷之功，献于王", "功当归王"), ("王以警于夷", "俘是告示"), ("献于鲁，非礼也", "受者错位")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.2, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　中国则否；遗亦不许", 10.5, LG, "start")
    b = [("中国则否", "诸夏不立俘"), ("告事而已", "胜而不献功"), ("诸侯不相遗俘", "俘不入流通")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, 7.4, (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　一岁三台；冬不雨", 10.5, LG, "start")
    c = [("春，筑台于郎", "农时兴役"), ("夏，筑台于薛", "与薛伯卒同月"), ("秋，筑台于秦", "冬不雨，两字结账")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 308, h, 7.2, INK)
        f.t(x + 98, 332, n, 7.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "俘者，名器也：献唯王，遗不许——一流通则战成买卖；三台连筑而冬不雨，一年之账两字结", 7.8, BR, "start")

    f.concl("诸侯不相遗俘")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj060a",
                     kicker="CJ060　图一 · 故事图",
                     nav='<a href="../ch/cj059.html">← 上一篇</a>｜<a href="../ch/cj060.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
