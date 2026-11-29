#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ034 双图：故事图（HTML·名与默）、义理图（SVG·默·名·纳）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公五年：名与默",
    "sub": "一桩大事传默然，一位小君的名字传详释",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "五年春王正月",
         "line": "春王正月，无事。",
         "quote": "五年春王正月。",
         "note": "无事书月，是《春秋》的常例。"},
        {"t": "夏", "head": "夫人姜氏如齐师",
         "line": "夏，夫人姜氏往齐国军队之中。",
         "quote": "（经）夏，夫人姜氏如齐师。",
         "note": "「师」是军队。妇人入军，是礼制里并不存在的动作。", "hi": True},
        {"t": "夏", "head": "公羊曰：其言如齐师何？师在也",
         "line": "《公羊》问：为什么说「如齐师」？答：因为齐国的军队在那里。",
         "quote": "其言如齐师何？师在也。",
         "note": "三字点破：不是「如齐」，是「如齐军」。"},
        {"t": "夏", "head": "传一个字也不给",
         "line": "传于此条，无一字之释。上年「会于禚」还有「书，奸也」四字，本年连四字也省了。",
         "quote": "（传）五年……（无）",
         "note": "沉默，是最高一级的批评。解释是为「还可辩」的事准备的。", "hi": True},
        {"t": "秋", "head": "郳犁来来朝",
         "line": "秋，郳国犁来来朝。郳是小国，后称小邾。",
         "quote": "（经）秋，郳犁来来朝。",
         "note": "诸侯来朝，例书其爵与其名。"},
        {"t": "秋", "head": "传曰：名，未王命也",
         "line": "经只书其名，是因为他未受周王之命——位不列于诸侯之班。",
         "quote": "（传）五年秋，郳犁来来朝，名，未王命也。",
         "note": "这不是贬，是实：他确实还没有那个位。名分问的是凭据。", "hi": True},
        {"t": "秋", "head": "一个字省了，整条秩序链看得见",
         "line": "有王命则有位，有位则有班，有班则有礼。",
         "quote": "（推）未命→无位→无班→无礼。",
         "note": "传在此处的语气是「叙实」，与对文姜的沉默截然不同。"},
        {"t": "冬", "head": "公会齐人、宋人、陈人、蔡人伐卫",
         "line": "冬，鲁君会合齐、宋、陈、蔡四国之师伐卫。",
         "quote": "（经）冬，公会齐人、宋人、陈人、蔡人伐卫。",
         "note": "五国出动。若不读传，只知「伐卫」。"},
        {"t": "冬", "head": "传曰：纳惠公也",
         "line": "是为了送卫惠公朔回国。他于桓公十六年出奔齐，至此五年。",
         "quote": "（传）冬，伐卫，纳惠公也。",
         "note": "一个动词，就是一场战争的性质。伐是中性，纳是定向。", "hi": True},
        {"t": "论", "head": "合看：一默、一名、一纳",
         "line": "对最丑的事不说，对最小的名分说清，对最大的行动说准。",
         "quote": "（合观）如齐师不释／未王命书名／纳惠公三字定性。",
         "note": "「说」与「不说」，用的是同一把尺：这件事还需不需要解释。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三条经与两句传：默·名·纳", "cj034b-wei-ming-zhe-ming")

    f.t(60, 96, "一　传的取舍：三种说话方式", 10.5, LG, "start")
    cells = [("如齐师", "不释：已无可辩", "妇人入军"),
             ("郳犁来", "释名：位未立", "未受王命"),
             ("伐卫", "释向：定性", "纳惠公也")]
    for i, (h, n, s) in enumerate(cells):
        x = 60 + i * 212
        f.rect(x, 108, 196, 92, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 136, h, 10, INK)
        f.t(x + 98, 162, n, 8.2, BR)
        f.t(x + 98, 186, s, 8.2, BR)

    f.t(60, 228, "二　一个字省了，整条秩序链看得见", 10.5, LG, "start")
    chain = ["未王命", "无位", "无班", "无礼"]
    for i, c in enumerate(chain):
        x = 60 + i * 128
        f.rect(x, 240, 112, 44, stroke=BR, fill="#FCFAF6")
        f.t(x + 56, 268, c, 9, INK)
        if i < 3:
            f.line(x + 112, 262, x + 128, 262, INK, 1)
    f.t(600, 262, "→ 故只书名", 8.5, BR, "start")

    f.t(60, 310, "三　一段流亡的三年三步", 10.5, LG, "start")
    f.rect(60, 322, 640, 38, stroke=BR, fill="#FCFAF6")
    f.t(76, 346, "桓十六年：卫侯朔出奔齐　→　本年：伐卫，纳惠公　→　明年：卫侯朔入于卫", 9, INK, "start")

    f.rect(60, 370, 640, 44, stroke=OCH, fill="#FBF3EC")
    f.t(76, 397, "辞愈简，罪愈明——沉默是最高一级的批评", 9.5, OCH, "start")

    f.concl("未命者名，失礼者默")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj034a",
                     kicker="CJ034　图一 · 故事图",
                     nav='<a href="../ch/cj033.html">← 上一篇</a>｜<a href="../ch/cj034.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
