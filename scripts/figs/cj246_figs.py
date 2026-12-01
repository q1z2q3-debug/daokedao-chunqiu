#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ246 双图：故事图（HTML·为什么不再问一次）、义理图（SVG·圣人不烦卜筮）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公十八年：为什么不再问一次",
    "sub": "宋杀皇瑗 · 公闻其情复皇氏之族 · 使皇缓为右师 · 巴人伐楚围鄾 · 右司马子国之卜观瞻曰如志 · 故命之 · 及巴师至将卜帅 · 王曰宁如志何卜焉 · 使帅师而行 · 请承 · 寝尹工尹勤先君者也 · 败巴师于鄾 · 封子国于析 · 君子曰惠王知志 · 官占唯能蔽志昆命于元龟 · 圣人不烦卜筮 · 卫石圃逐其君起 · 起奔齐 · 卫侯辄自齐复归 · 逐石圃 · 而复石魋与大叔遗",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "宋", "head": "十八年春，宋杀皇瑗",
         "line": "上年被召回的那个人，今年被杀了。",
         "quote": "（传）十八年春，宋杀皇瑗。",
         "note": "杀。", "hi": True},
        {"t": "宋", "head": "公闻其情",
         "line": "人杀完了，国君才听说实情。",
         "quote": "（传）公闻其情，",
         "note": "闻。", "hi": True},
        {"t": "宋", "head": "复皇氏之族",
         "line": "杀人还不了，只能把「族」还回去。",
         "quote": "（传）复皇氏之族，",
         "note": "补。", "hi": True},
        {"t": "宋", "head": "使皇缓为右师",
         "line": "连官位也还了——补得再厚，人也回不来。",
         "quote": "（传）使皇缓为右师。",
         "note": "位。", "hi": True},
        {"t": "楚", "head": "巴人伐楚，围鄾",
         "line": "巴国来攻，围住一座城。",
         "quote": "（传）巴人伐楚，围鄾。",
         "note": "围。", "hi": True},
        {"t": "楚", "head": "初，右司马子国之卜也，观瞻曰：如志",
         "line": "几年前为任命他卜过一次，说「合你的心愿」。",
         "quote": "（传）初，右司马子国之卜也，观瞻曰：「如志。」故命之。",
         "note": "志。", "hi": True},
        {"t": "楚", "head": "及巴师至，将卜帅",
         "line": "按规矩，这时候要再卜一次，看派谁。",
         "quote": "（传）及巴师至，将卜帅。",
         "note": "例。", "hi": True},
        {"t": "楚", "head": "王曰：宁如志，何卜焉",
         "line": "他就是那个「如志」的人，还卜什么。",
         "quote": "（传）王曰：「宁如志，何卜焉？」",
         "note": "决。", "hi": True},
        {"t": "楚", "head": "请承。王曰：寝尹、工尹，勤先君者也",
         "line": "要副手，就给两个为先君出过力的人。",
         "quote": "（传）使帅师而行，请承，王曰：「寝尹、工尹，勤先君者也。」",
         "note": "劳。", "hi": True},
        {"t": "楚", "head": "三月，败巴师于鄾，封子国于析",
         "line": "不问，打赢了；打赢了，封地。",
         "quote": "（传）三月，楚公孙宁、吴由于、薳固败巴师于鄾，故封子国于析。",
         "note": "胜。", "hi": True},
        {"t": "论", "head": "君子曰：惠王知志",
         "line": "评论只给了四个字：他知道自己的志。",
         "quote": "（传）君子曰：「惠王知志。」",
         "note": "评。", "hi": True},
        {"t": "论", "head": "官占，唯能蔽志，昆命于元龟",
         "line": "先断己意，后问大龟——卜的位置在这里。",
         "quote": "（传）《夏书》曰：「官占，唯能蔽志，昆命于元龟。」其是之谓乎？",
         "note": "序。", "hi": True},
        {"t": "论", "head": "志曰：圣人不烦卜筮",
         "line": "问天问得越勤，越说明心里没有志。",
         "quote": "（传）志曰：「圣人不烦卜筮。」惠王其有焉！",
         "note": "断。", "hi": True},
        {"t": "卫", "head": "夏，卫石圃逐其君起",
         "line": "夏天，一个卿把国君赶走了。",
         "quote": "（传）夏，卫石圃逐其君起，起奔齐。",
         "note": "逐。", "hi": True},
        {"t": "卫", "head": "卫侯辄自齐复归",
         "line": "被赶走的那一个，从齐国回来了。",
         "quote": "（传）卫侯辄自齐复归，",
         "note": "归。", "hi": True},
        {"t": "卫", "head": "逐石圃，而复石魋与大叔遗",
         "line": "赶走赶人的人，又请回当年被赶的人。",
         "quote": "（传）逐石圃，而复石魋与大叔遗。",
         "note": "换。", "hi": True},
    ],
}


def build_svg():
    f = Fig("宋、卜、卫", "cj246b-sheng-ren-bu-fan-bu-shi")

    def band(y0, items, hi_idx=()):
        for i, (h, n) in enumerate(items):
            x = 60 + i * 129
            och = (i in hi_idx)
            f.rect(x, y0, 121, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + 60, y0 + 26, h, 7.2, (OCH if och else INK))
            f.t(x + 60, y0 + 45, n, 9.0, (OCH if och else BR))

    f.t(60, 84, "一 宋：事后之决", 10.5, LG, "start")
    band(94, [("皇瑗奔晋", "奔"), ("宋杀皇瑗", "杀"), ("公闻其情", "闻"),
              ("复皇氏之族", "补"), ("皇缓为右师", "位")], (2,))

    f.t(60, 172, "二 楚：事前之决", 10.5, LG, "start")
    band(182, [("巴人围鄾", "围"), ("初卜如志", "志"),
               ("何卜焉", "决"), ("勤先君者", "劳"),
               ("败于鄾封析", "胜")], (2,))

    f.t(60, 260, "三 卫：无决之决", 10.5, LG, "start")
    band(270, [("石圃逐君起", "逐"), ("起奔齐", "奔"),
               ("辄自齐复归", "归"), ("逐石圃", "反"),
               ("复石魋遗", "换")])

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "宋补位补不到人，楚志定则不烦龟，卫一夏四易其位——三事都是「来回」。", 5.6, BR, "start")
    f.t(76, 364, "「志」是先定下的意向：定了，龟只是验证；不定，问什么都问不出结果。", 5.6, BR, "start")

    f.concl("圣人不烦卜筮")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj246a",
                     kicker="CJ246　图一 · 故事图",
                     nav='<a href="../ch/cj245.html">← 上一篇</a>｜<a href="../ch/cj246.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
