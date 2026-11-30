#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ107 双图：故事图（HTML·一个被用来起名的俘虏）、义理图（SVG·四世四首与一个名字）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十一年：一个被用来起名的俘虏",
    "sub": "四颗头埋在四国的城门下，一个名字留在鲁国的家谱里",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "楚子伐麇",
         "line": "逃会的那个小国，被一路打到边地。",
         "quote": "（传）十一年春，楚子伐麇，成大心败麇师于防渚。潘崇复伐麇，至于钖穴。",
         "note": "逃会是要还的。", "hi": True},
        {"t": "夏", "head": "谋诸侯之从于楚者",
         "line": "晋鲁相会，议的不是地，是名单。",
         "quote": "（传）夏，叔仲惠伯会晋郤缺于承筐，谋诸侯之从于楚者。",
         "note": "霸主讲追随者。", "hi": True},
        {"t": "秋", "head": "曹伯来朝",
         "line": "新君即位，先来见一见。",
         "quote": "（传）秋，曹文公来朝，即位而来见也。",
         "note": "小国以朝为安。", "hi": True},
        {"t": "秋", "head": "言荡意诸而复之",
         "line": "替去年逃来的守节之臣说话。",
         "quote": "（传）襄仲聘于宋，且言司城荡意诸而复之。",
         "note": "给人留一条回国的路。", "hi": True},
        {"t": "冬", "head": "鄋瞒侵齐，遂伐我",
         "line": "打完齐国，回头打鲁国。",
         "quote": "（传）鄋瞒侵齐，遂伐我。",
         "note": "一支狄人，四处开战。", "hi": True},
        {"t": "冬", "head": "卜使叔孙得臣追之，吉",
         "line": "先占一卦，再出追兵。",
         "quote": "（传）公卜使叔孙得臣追之，吉。",
         "note": "出兵先卜。", "hi": True},
        {"t": "冬", "head": "败狄于鹹，获长狄侨如",
         "line": "抓到了他们的君长。",
         "quote": "（传）冬十月甲午，败狄于鹹，获长狄侨如。",
         "note": "一战擒其酋。", "hi": True},
        {"t": "冬", "head": "摏其喉以戈，杀之",
         "line": "不以乱刃，撞喉而正其罪。",
         "quote": "（传）富父终甥摏其喉以戈，杀之。",
         "note": "杀得明白。", "hi": True},
        {"t": "冬", "head": "埋其首于子驹之门",
         "line": "头埋在都城的西门底下。",
         "quote": "（传）埋其首于子驹之门。",
         "note": "战功钉在城门。", "hi": True},
        {"t": "冬", "head": "以命宣伯",
         "line": "把他的名字，给了自己的儿子。",
         "quote": "（传）以命宣伯。",
         "note": "断语。", "hi": True},
        {"t": "旧事", "head": "长丘获缘斯，耏门之赏",
         "line": "宋国旧战：胜了，也死了两个儿子。",
         "quote": "（传）以败狄于长丘，获长狄缘斯，皇父之二子死焉……谓之耏门。",
         "note": "胜仗要算死者。", "hi": True},
        {"t": "旧事", "head": "四世四首，鄋瞒遂亡",
         "line": "缘斯、焚如、荣如、简如，埋于四国城门。",
         "quote": "（传）晋之灭潞也，获侨如之弟焚如……卫人获其季弟简如，鄋瞒由是遂亡。",
         "note": "一族终。", "hi": True},
    ],
}


def build_svg():
    f = Fig("四世四首，一个名字", "cj107b-yi-ming-xuan-bo")

    f.t(60, 86, "一　四世：四颗头，四座城门", 10.5, LG, "start")
    a = [("缘斯", "宋·长丘"), ("焚如", "晋灭潞"),
         ("荣如", "齐·周首北门"), ("简如", "卫人所获")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.3, (OCH if i == 3 else BR))

    f.t(60, 178, "二　一战：从俘到名", 10.5, LG, "start")
    b = [("获侨如", "鹹地之捷"), ("摏其喉以戈", "正其罪"),
         ("埋首于门", "子驹之门"), ("以命宣伯", "断语")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　胜的账与争的名单", 10.5, LG, "start")
    c = [("二子死焉", "胜带丧"), ("食其征", "赏以门税"),
         ("谋从楚者", "争追随者"), ("国人弗徇", "自安者失国")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：楚伐麇至钖穴、承筐之会谋从楚者、曹文公来朝、襄仲聘宋言荡意诸复位、郕太子自安夫钟", 7.2, BR, "start")

    f.concl("以命宣伯")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj107a",
                     kicker="CJ107　图一 · 故事图",
                     nav='<a href="../ch/cj106.html">← 上一篇</a>｜<a href="../ch/cj107.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
