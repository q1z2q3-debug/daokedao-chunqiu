#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ238 双图：故事图（HTML·我把这一仗让给你）、义理图（SVG·我请退以为子名）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公十年：我把这一仗让给你",
    "sub": "邾隐公来奔齐甥也故遂奔齐 · 公会吴子邾子郯子伐齐南鄙 · 师于鄎 · 齐人弑悼公赴于师 · 吴子三日哭于军门之外 · 徐承帅舟师将自海入齐 · 齐人败之吴师乃还 · 赵鞅帅师伐齐 · 大夫请卜之 · 吾卜于此起兵 · 事不再令卜不袭吉行也 · 取犁及辕 · 毁高唐之郭 · 侵及赖而还 · 吴子使来复儆师 · 楚子期伐陈 · 吴延州来季子救陈 · 二君不务德而力争诸侯 · 民何罪焉 · 我请退以为子名 · 务德而安民 · 乃还",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "邾", "head": "邾隐公来奔，齐甥也",
         "line": "失了国，先奔鲁，再奔齐。",
         "quote": "（传）十年春，邾隐公来奔，齐甥也，故遂奔齐。",
         "note": "奔。", "hi": True},
        {"t": "吴", "head": "公会吴子、邾子、郯子伐齐南鄙",
         "line": "四个国家，一支兵。",
         "quote": "（传）公会吴子、邾子、郯子伐齐南鄙，师于鄎。",
         "note": "会。", "hi": True},
        {"t": "吴", "head": "齐人弑悼公，赴于师",
         "line": "杀了自己的国君，跑到敌营报丧。",
         "quote": "（传）齐人弑悼公，赴于师。",
         "note": "乱。", "hi": True},
        {"t": "吴", "head": "吴子三日哭于军门之外",
         "line": "怒了，却把怒放在礼的格式里。",
         "quote": "（传）吴子三日哭于军门之外。",
         "note": "礼。", "hi": True},
        {"t": "吴", "head": "徐承帅舟师，将自海入齐",
         "line": "从海上绕过去——春秋极少见的思路。",
         "quote": "（传）徐承帅舟师，将自海入齐，",
         "note": "海。", "hi": True},
        {"t": "吴", "head": "齐人败之，吴师乃还",
         "line": "新法初试，折了便收。",
         "quote": "（传）齐人败之，吴师乃还。",
         "note": "还。", "hi": True},
        {"t": "晋", "head": "夏，赵鞅帅师伐齐",
         "line": "同一年，晋也来了一次。",
         "quote": "（传）夏，赵鞅帅师伐齐，",
         "note": "伐。", "hi": True},
        {"t": "晋", "head": "大夫请卜之",
         "line": "手下人要再占一卜。",
         "quote": "（传）大夫请卜之。赵孟曰：「吾卜于此起兵，",
         "note": "请。", "hi": True},
        {"t": "晋", "head": "事不再令，卜不袭吉",
         "line": "一件事不占两次；吉兆不重复给。",
         "quote": "（传）「事不再令，卜不袭吉，行也。」",
         "note": "决。", "hi": True},
        {"t": "晋", "head": "取犁及辕，毁高唐之郭",
         "line": "说走就走，一路拆到高唐外城。",
         "quote": "（传）于是乎取犁及辕，毁高唐之郭，",
         "note": "进。", "hi": True},
        {"t": "晋", "head": "侵及赖而还",
         "line": "进到边界，也就收了。",
         "quote": "（传）侵及赖而还。",
         "note": "止。", "hi": True},
        {"t": "楚陈", "head": "冬，楚子期伐陈",
         "line": "小国挡不住。",
         "quote": "（传）冬，楚子期伐陈。",
         "note": "危。", "hi": True},
        {"t": "吴", "head": "吴延州来季子救陈",
         "line": "一位九十多岁的老人，带兵来了。",
         "quote": "（传）吴延州来季子救陈，",
         "note": "救。", "hi": True},
        {"t": "吴", "head": "二君不务德，而力争诸侯",
         "line": "他到军前，先说的不是战。",
         "quote": "（传）谓子期曰：「二君不务德，而力争诸侯，",
         "note": "责。", "hi": True},
        {"t": "吴", "head": "民何罪焉",
         "line": "三个字问住了两国的兵。",
         "quote": "（传）「民何罪焉？",
         "note": "民。", "hi": True},
        {"t": "吴", "head": "我请退，以为子名",
         "line": "我把这一功让给你。",
         "quote": "（传）「我请退，以为子名，",
         "note": "让。", "hi": True},
        {"t": "吴", "head": "务德而安民",
         "line": "让功的条件，是请你改方向。",
         "quote": "（传）「务德而安民。」乃还。",
         "note": "德。", "hi": True},
        {"t": "断", "head": "一场兵，一仗没打",
         "line": "陈国保住了，一个人没死。",
         "quote": "（义）救人之国，可以不用一刀。",
         "note": "全。", "hi": False},
        {"t": "断", "head": "怒而止于礼",
         "line": "吴王的哭，停在军门外。",
         "quote": "（义）哭三日而不入其国，分寸在此。",
         "note": "礼。", "hi": False},
        {"t": "断", "head": "信而止于决",
         "line": "赵鞅的问，停在第一次。",
         "quote": "（义）反复问，是不认。",
         "note": "决。", "hi": False},
        {"t": "断", "head": "胜而止于德",
         "line": "季子的兵，停在边界上。",
         "quote": "（义）退的不是兵，是争。",
         "note": "德。", "hi": False},
    ],
}


def build_svg():
    f = Fig("卜、哭、退", "cj238b-wo-qing-tui-yi-wei-zi-ming")

    def band(y0, items, hi_idx=()):
        for i, (h, n) in enumerate(items):
            x = 60 + i * 81
            och = (i in hi_idx)
            f.rect(x, y0, 73, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + 36, y0 + 24, h, 5.0, (OCH if och else INK))
            f.t(x + 36, y0 + 44, n, 5.8, (OCH if och else BR))

    f.t(60, 84, "一 会吴伐齐：怒而守礼", 10.5, LG, "start")
    band(94, [("邾隐公来奔", "奔"), ("齐甥故奔齐", "亲"), ("会吴伐齐南鄙", "会"),
              ("师于鄎", "境"), ("齐人弑悼公", "乱"), ("赴于师", "告"),
              ("三日哭军门", "礼"), ("舟师自海败还", "试")])

    f.t(60, 172, "二 赵鞅伐齐：一卜不再", 10.5, LG, "start")
    band(182, [("大夫请卜之", "请"), ("吾卜此起兵", "因"),
               ("事不再令", "一"), ("卜不袭吉", "决"),
               ("行也", "断"), ("取犁及辕", "取"),
               ("毁高唐之郭", "毁"), ("侵及赖而还", "界")], (3,))

    f.t(60, 260, "三 季子救陈：胜而止于德", 10.5, LG, "start")
    band(270, [("楚子期伐陈", "危"), ("季子救陈", "援"),
               ("二君不务德", "责"), ("民何罪焉", "民"),
               ("我请退", "退"), ("以为子名", "让"),
               ("务德安民", "德"), ("乃还", "罢")], (5, ))

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "礼管住了怒，决管住了疑，德管住了功——三个「停」，都不是不能进，是不肯滥进。", 5.6, BR, "start")
    f.t(76, 364, "季子千里救陈而一仗未打；他退的不是兵，是争。让功不是不要功，是把功挪到要紧处。", 5.6, BR, "start")

    f.concl("我请退，以为子名")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj238a",
                     kicker="CJ238　图一 · 故事图",
                     nav='<a href="../ch/cj237.html">← 上一篇</a>｜<a href="../ch/cj238.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
