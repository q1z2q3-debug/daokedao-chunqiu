#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ250 双图：故事图（HTML·他为什么说自己老了）、义理图（SVG·孤老矣）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公二十二年：他为什么说自己老了",
    "sub": "二十二年夏四月邾隐公自齐奔越 · 吴为无道执父立子 · 越人归之 · 大子革奔越 · 冬十一月丁卯越灭吴 · 请使吴王居甬东 · 辞曰孤老矣焉能事君 · 乃缢 · 越人以归 · 夫椒不杀句践 · 二十年后请居甬东",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "邾", "head": "二十二年夏四月，邾隐公自齐奔越",
         "line": "一个亡国之君，逃到新强国的门前。",
         "quote": "（传）二十二年夏四月，邾隐公自齐奔越，",
         "note": "奔。", "hi": True},
        {"t": "邾", "head": "曰：吴为无道，执父立子",
         "line": "四个字，把旧霸主的行事方式告了一状。",
         "quote": "（传）曰：「吴为无道，执父立子。」",
         "note": "告。", "hi": True},
        {"t": "邾", "head": "越人归之",
         "line": "越人只做了一件顺手的事，收了一个口碑。",
         "quote": "（传）越人归之，",
         "note": "归。", "hi": True},
        {"t": "邾", "head": "大子革奔越",
         "line": "父亲回来了，儿子跑了。",
         "quote": "（传）大子革奔越。",
         "note": "避。", "hi": True},
        {"t": "吴", "head": "冬十一月丁卯，越灭吴",
         "line": "《左传》全书的霸局，三个字收结。",
         "quote": "（传）冬十一月丁卯，越灭吴，",
         "note": "灭。", "hi": True},
        {"t": "吴", "head": "请使吴王居甬东",
         "line": "不杀，不囚，给海边一小块地——先给你留个位子。",
         "quote": "（传）请使吴王居甬东。",
         "note": "请。", "hi": True},
        {"t": "吴", "head": "辞曰：孤老矣，焉能事君",
         "line": "他不说「我不降」，他说「我老了」。",
         "quote": "（传）辞曰：「孤老矣，焉能事君？」",
         "note": "辞。", "hi": True},
        {"t": "吴", "head": "乃缢",
         "line": "一个霸主，用一根绳结束二十二年。",
         "quote": "（传）乃缢。",
         "note": "死。", "hi": True},
        {"t": "回", "head": "二十年前，夫椒不杀句践",
         "line": "他既是施与者，也是承受者。",
         "quote": "（参）哀公元年：夫椒之役，吴不灭越而许其成。",
         "note": "因。", "hi": True},
        {"t": "回", "head": "越人以归",
         "line": "人死了，尸体被带走——霸主之死，六个字。",
         "quote": "（传）越人以归。",
         "note": "终。", "hi": True},
    ],
}


def build_svg():
    f = Fig("邾、甬、老", "cj250b-gu-lao-yi-yan-neng-shi-jun")

    def band(y0, items, hi_idx=()):
        for i, (h, n) in enumerate(items):
            x = 60 + i * 161
            och = (i in hi_idx)
            f.rect(x, y0, 153, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + 76, y0 + 25, h, 7.6, (OCH if och else INK))
            f.t(x + 76, y0 + 45, n, 9.4, (OCH if och else BR))

    f.t(60, 84, "一 邾：一状告吴", 10.5, LG, "start")
    band(94, [("邾隐公奔越", "奔"), ("执父立子", "告"),
              ("越人归之", "归"), ("大子革奔越", "避")])

    f.t(60, 172, "二 吴：三个字之终", 10.5, LG, "start")
    band(182, [("丁卯越灭吴", "灭"), ("请居甬东", "请"),
               ("辞曰孤老矣", "辞"), ("乃缢", "死")], (1,))

    f.t(60, 260, "三 回环：不杀两次", 10.5, LG, "start")
    band(270, [("夫椒不杀句践", "赦"), ("二十年后", "二十"),
               ("焉能事君", "拒"), ("越人以归", "终")], (2,))

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "二十年前他不杀句践，二十年后句践不杀他——两次都是「不杀」，两次都用了一个「请」字。", 5.6, BR, "start")
    f.t(76, 364, "第一次是失策，第二次是分寸；而两次都落在同一个人身上。", 5.6, BR, "start")

    f.concl("孤老矣，焉能事君")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj250a",
                     kicker="CJ250　图一 · 故事图",
                     nav='<a href="../ch/cj249.html">← 上一篇</a>｜<a href="../ch/cj250.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
