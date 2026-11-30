#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ120 双图：故事图（HTML·一个想当卿的人）、义理图（SVG·无德而贪）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公六年：一个想当卿的人",
    "sub": "一句心里话、一卦爻辞、一绳满了的账",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋、卫侵陈",
         "line": "上一年陈与楚讲和，这一年晋就来讨。",
         "quote": "（传）六年春，晋、卫侵陈，陈即楚故也。",
         "note": "选边的账，一年就到。", "hi": True},
        {"t": "夏", "head": "定王使子服求后于齐",
         "line": "天子的婚事，要向强国问一声。",
         "quote": "（传）夏，定王使子服求后于齐。",
         "note": "王纲下移。", "hi": True},
        {"t": "秋", "head": "赤狄围怀，及邢丘",
         "line": "狄兵入晋，围了两座城。",
         "quote": "（传）秋，赤狄伐晋。围怀，及邢丘。晋侯欲伐之。",
         "note": "晋侯想打。", "hi": False},
        {"t": "秋", "head": "使疾其民，以盈其贯",
         "line": "中行桓子说：别急，让他把坏事做满一绳。",
         "quote": "（传）中行桓子曰：「使疾其民，以盈其贯，将可殪也。」",
         "note": "以时间代刀兵。", "hi": True},
        {"t": "秋", "head": "殪戎殷，此类之谓也",
         "line": "用《周书》一句话，为这条谋作证。",
         "quote": "（传）「《周书》曰：『殪戎殷。』此类之谓也。」",
         "note": "古书为谋。", "hi": False},
        {"t": "冬", "head": "召桓公逆王后于齐",
         "line": "夏天求，冬天迎，一年办完。",
         "quote": "（传）冬，召桓公逆王后于齐。",
         "note": "一求一逆。", "hi": False},
        {"t": "冬", "head": "楚人伐郑，取成而还",
         "line": "打一下，订个和，就回去。",
         "quote": "（传）楚人伐郑，取成而还。",
         "note": "楚之惯例。", "hi": True},
        {"t": "冬", "head": "欲为卿",
         "line": "郑公子曼满对伯廖说漏了一句心里话。",
         "quote": "（传）郑公子曼满与王子伯廖语，欲为卿。",
         "note": "贪位。", "hi": True},
        {"t": "冬", "head": "无德而贪，丰之离",
         "line": "伯廖回头对人说：这应在《丰》之《离》。",
         "quote": "（传）伯廖告人曰：「无德而贪，其在《周易》《丰》之《离》，弗过之矣。」",
         "note": "卦不是预言，是账。", "hi": True},
        {"t": "冬", "head": "间一岁，郑人杀之",
         "line": "不到三年，那句话应了。",
         "quote": "（传）间一岁，郑人杀之。",
         "note": "满贯之日，即可殪之时。", "hi": True},
    ],
}


def build_svg():
    f = Fig("待与满：一年的三笔账", "cj120b-wu-de-er-tan")

    f.t(60, 86, "一　侵陈：选边之账", 10.5, LG, "start")
    a = [("晋、卫侵陈", "兵加其境"), ("陈即楚", "上年平楚"),
         ("一年之账", "来得极快"), ("小国讲和", "留了地址")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.2, BR)

    f.t(60, 178, "二　待满：中行桓子之谋", 10.5, LG, "start")
    b = [("赤狄围怀", "及于邢丘"), ("晋侯欲伐", "急于动手"),
         ("使疾其民", "以民为薪"), ("以盈其贯", "满则可殪")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.2, (OCH if i == 3 else BR))

    f.t(60, 272, "三　占贪：一卦三年", 10.5, LG, "start")
    c = [("欲为卿", "一句心里话"), ("无德而贪", "德不配位"),
         ("丰之离", "三岁不觌"), ("弗过之矣", "间一岁杀之")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 5.8, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：夏定王使子服求后于齐，冬召桓公逆王后于齐；楚人伐郑取成而还；秋八月螽，一书而已", 6.6, BR, "start")

    f.concl("无德而贪")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj120a",
                     kicker="CJ120　图一 · 故事图",
                     nav='<a href="../ch/cj119.html">← 上一篇</a>｜<a href="../ch/cj120.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
