#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ086 双图：故事图（HTML·走了十九年的人）、义理图（SVG·怀与安实败名）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十三年：走了十九年的人",
    "sub": "磨难不毁人，安逸才毁人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐侯伐宋，围缗",
         "line": "讨宋不与齐盟。",
         "quote": "（传）二十三年春，齐侯伐宋，围缗，以讨其不与盟于齐也。",
         "note": "旧盟的账，年底还算。", "hi": True},
        {"t": "夏", "head": "宋襄公卒，伤于泓故也",
         "line": "泓水那一箭，隔年要命。",
         "quote": "（传）夏五月，宋襄公卒，伤于泓故也。",
         "note": "死因写得极短，极冷。", "hi": True},
        {"t": "秋", "head": "有大功而无贵仕，其人能靖者与有几",
         "line": "子文让令尹。",
         "quote": "（传）子文以为之功，使为令尹。叔伯曰：子若国何？对曰：吾以靖国也。",
         "note": "让的不是位，是祸。", "hi": True},
        {"t": "冬", "head": "父教子贰，何以事君",
         "line": "怀公执狐突，狐突不召二子。",
         "quote": "（传）对曰：策名委质，贰乃辟也。……父教子贰，何以事君？",
         "note": "八个字，把忠说尽了。", "hi": True},
        {"t": "冬", "head": "民不见德而唯戮是闻，其何后之有",
         "line": "卜偃称疾不出。",
         "quote": "（传）卜偃称疾不出，曰：己则不明而杀人以逞，不亦难乎？",
         "note": "不劝，不争，只是不出。", "hi": True},
        {"t": "初", "head": "保君父之命而享其生禄……吾其奔也",
         "line": "不肯以蒲城之众抗君父。",
         "quote": "（传）重耳不可，曰：有人而校，罪莫大焉。吾其奔也。",
         "note": "逃亡第一课：知道自己不该争。", "hi": True},
        {"t": "初", "head": "处狄十二年。待我二十五年，不来而后嫁",
         "line": "季隗答：我二十五年矣，请待子。",
         "quote": "（传）谓季隗曰：待我二十五年，不来而后嫁。对曰：……请待子。",
         "note": "十二年里，什么都没做。", "hi": True},
        {"t": "初", "head": "野人与之块。子犯曰：天赐也",
         "line": "侮辱读成土地。",
         "quote": "（传）乞食于野人，野人与之块。公子怒，欲鞭之。子犯曰：天赐也。稽首，受而载之。",
         "note": "政治家会顺势。", "hi": True},
        {"t": "初", "head": "有马二十乘，公子安之",
         "line": "磨难没困住他，安逸差点困住他。",
         "quote": "（传）及齐，齐桓公妻之，有马二十乘，公子安之。",
         "note": "最险的一关，不在路上。", "hi": True},
        {"t": "初", "head": "怀与安，实败名。醉而遣之",
         "line": "姜氏杀蚕妾，与子犯灌醉他。",
         "quote": "（传）姜曰：行也。怀与安，实败名。……醉而遣之。醒，以戈逐子犯。",
         "note": "要推人上路，先断他退路。", "hi": True},
        {"t": "初", "head": "受飧反璧",
         "line": "饭是情，璧是贿。",
         "quote": "（传）乃馈盘飧，置璧焉。公子受飧反璧。",
         "note": "收情，退贿。", "hi": True},
        {"t": "初", "head": "晋、楚治兵，其辟君三舍",
         "line": "五年前的一句话，五年后兑现。",
         "quote": "（传）对曰：若以君之灵，得反晋国，晋、楚治兵，遇于中原，其辟君三舍。",
         "note": "春秋的信，是靠做的。", "hi": True},
    ],
}


def build_svg():
    f = Fig("怀与安，实败名", "cj086b-huai-yu-an")

    f.t(60, 86, "一　一路：每一站都在称他的分量", 10.5, LG, "start")
    a = [("狄十二年", "最长的一段等待"), ("卫不与礼", "乞食得块"),
         ("齐二十乘", "安而不欲行"), ("曹窥骈胁", "无礼之极")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 2 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 2 else BR))

    f.t(60, 178, "二　三句话：把他从安逸里推出去", 10.5, LG, "start")
    b = [("吾其奔也", "不以私兵抗君父"), ("天赐也", "侮辱可读成土地"),
         ("怀与安，实败名", "六个字说尽"), ("醉而遣之", "替他做决定")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 2 else BR))

    f.t(60, 272, "三　两种眼光：看随从，还是看诺言", 10.5, LG, "start")
    c = [("皆足以相国", "僖负羁之妻"), ("受飧反璧", "收情退贿"),
         ("其辟君三舍", "许下的诺"), ("违天必有大咎", "楚子之自制")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.0, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "十九年被称量八次：称出他有分量的，不是他自己，是肯送他走的那些人", 7.7, BR, "start")

    f.concl("怀与安，实败名")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj086a",
                     kicker="CJ086　图一 · 故事图",
                     nav='<a href="../ch/cj085.html">← 上一篇</a>｜<a href="../ch/cj086.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
