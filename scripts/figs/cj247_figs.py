#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ247 双图：故事图（HTML·一场打给别人看的仗）、义理图（SVG·以误吴也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公十九年：一场打给别人看的仗",
    "sub": "十九年春越人侵楚 · 以误吴也 · 夏楚公子庆公孙宽追越师 · 至冥不及乃还 · 秋楚沈诸梁伐东夷 · 三夷男女及楚师盟于敖 · 冬叔青如京师 · 敬王崩故也",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "越", "head": "十九年春，越人侵楚",
         "line": "越国出兵，打的却是楚国。",
         "quote": "（传）十九年春，越人侵楚，",
         "note": "侵。", "hi": True},
        {"t": "越", "head": "以误吴也",
         "line": "四个字注明动机：这一仗，是打给吴国的眼睛看的。",
         "quote": "（传）以误吴也。",
         "note": "误。", "hi": True},
        {"t": "越", "head": "打得快，走得也快",
         "line": "不占地，不留守——因为它不需要战果。",
         "quote": "（传）春，越人侵楚……（越师旋退）",
         "note": "走。", "hi": True},
        {"t": "楚", "head": "公子庆、公孙宽追越师",
         "line": "楚国带兵去追。",
         "quote": "（传）夏，楚公子庆、公孙宽追越师，",
         "note": "追。", "hi": True},
        {"t": "楚", "head": "至冥，不及，乃还",
         "line": "追到一个叫冥的地方，追不上，回来。",
         "quote": "（传）至冥，不及，乃还。",
         "note": "空。", "hi": True},
        {"t": "楚", "head": "秋，楚沈诸梁伐东夷",
         "line": "刚平完内乱的那个老人，又出来了。",
         "quote": "（传）秋，楚沈诸梁伐东夷，",
         "note": "伐。", "hi": True},
        {"t": "楚", "head": "三夷男女及楚师盟于敖",
         "line": "不是三夷之君，是三夷的男女都来。",
         "quote": "（传）三夷男女及楚师盟于敖。",
         "note": "盟。", "hi": True},
        {"t": "周", "head": "冬，叔青如京师",
         "line": "鲁国派一个大夫，去周的都城。",
         "quote": "（传）冬，叔青如京师，",
         "note": "使。", "hi": True},
        {"t": "周", "head": "敬王崩故也",
         "line": "在位四十四年的天子死了，鲁只遣一大夫。",
         "quote": "（传）敬王崩故也。",
         "note": "丧。", "hi": True},
    ],
}


def build_svg():
    f = Fig("越、追、盟", "cj247b-yi-wu-ye")

    def band(y0, items, hi_idx=()):
        for i, (h, n) in enumerate(items):
            x = 60 + i * 161
            och = (i in hi_idx)
            f.rect(x, y0, 153, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + 76, y0 + 25, h, 7.6, (OCH if och else INK))
            f.t(x + 76, y0 + 45, n, 9.4, (OCH if och else BR))

    f.t(60, 84, "一 越：真事置于错向", 10.5, LG, "start")
    band(94, [("越人侵楚", "侵"), ("以误吴也", "误"),
              ("不占地不留守", "走"), ("吴遂不备", "懈")], (1,))

    f.t(60, 172, "二 楚：追烟与真伐", 10.5, LG, "start")
    band(182, [("公子庆公孙宽", "追"), ("至冥不及", "空"),
               ("沈诸梁伐东夷", "伐"), ("三夷盟于敖", "盟")])

    f.t(60, 260, "三 周：被看见的失去", 10.5, LG, "start")
    band(270, [("叔青如京师", "使"), ("敬王崩", "丧"),
               ("鲁遣一大夫", "轻"), ("王止为纪年", "名")])

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "越人真出兵、真交战、真死人——所有事都真，只方向是错的。", 5.6, BR, "start")
    f.t(76, 364, "追不上，是因为所追之物本不存在；你追的是烟，不是火。", 5.6, BR, "start")

    f.concl("以误吴也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj247a",
                     kicker="CJ247　图一 · 故事图",
                     nav='<a href="../ch/cj246.html">← 上一篇</a>｜<a href="../ch/cj247.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
