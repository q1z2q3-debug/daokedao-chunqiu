#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ249 双图：故事图（HTML·一首唱给鲁国的歌）、义理图（SVG·唯其儒书）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公二十一年：一首唱给鲁国的歌",
    "sub": "二十一年夏五月越人始来 · 秋八月公及齐侯邾子盟于顾 · 齐人责稽首 · 因歌之曰鲁人之皋 · 数年不觉使我高蹈 · 唯其儒书以为二国忧 · 是行也公先至于阳谷 · 齐闾丘息曰君辱举玉趾 · 群臣将传遽以告寡君 · 为仆人之未次请除馆于舟道 · 辞曰敢勤仆人",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "越", "head": "二十一年夏五月，越人始来",
         "line": "二百多年里，越国第一次派使者到鲁国。",
         "quote": "（传）二十一年夏五月，越人始来。",
         "note": "始。", "hi": True},
        {"t": "越", "head": "只记六个字",
         "line": "不书聘礼，不书所谈——先记下它来过。",
         "quote": "（传）越人始来。（六字而已）",
         "note": "记。", "hi": True},
        {"t": "顾", "head": "公及齐侯、邾子盟于顾",
         "line": "秋天，三国在顾地会盟。",
         "quote": "（传）秋八月，公及齐侯、邾子盟于顾。",
         "note": "盟。", "hi": True},
        {"t": "顾", "head": "齐人责稽首",
         "line": "上年蒙之盟，齐侯叩头而鲁公只揖——账来了。",
         "quote": "（传）齐人责稽首，",
         "note": "责。", "hi": True},
        {"t": "顾", "head": "因歌之曰：鲁人之皋",
         "line": "他们不骂人，不讲理，把这件事编成歌唱。",
         "quote": "（传）因歌之曰：「鲁人之皋，",
         "note": "歌。", "hi": True},
        {"t": "顾", "head": "数年不觉，使我高蹈",
         "line": "好几年了还不觉得，气得我直跺脚。",
         "quote": "（传）「数年不觉，使我高蹈。",
         "note": "怒。", "hi": True},
        {"t": "顾", "head": "唯其儒书，以为二国忧",
         "line": "就因为你们太信那些书，才让两国不安。",
         "quote": "（传）唯其儒书，以为二国忧。」",
         "note": "刺。", "hi": True},
        {"t": "阳", "head": "是行也，公先至于阳谷",
         "line": "被讥为傲慢的那个人，这一次先到了。",
         "quote": "（传）是行也，公先至于阳谷。",
         "note": "先。", "hi": True},
        {"t": "阳", "head": "君辱举玉趾，以在寡君之军",
         "line": "齐国的大夫说：劳您举步，来存问寡君之军。",
         "quote": "（传）齐闾丘息曰：「君辱举玉趾，以在寡君之军。」",
         "note": "客。", "hi": True},
        {"t": "阳", "head": "为仆人之未次，请除馆于舟道",
         "line": "仆役还没安置，请先在舟道清扫馆舍歇着。",
         "quote": "（传）「群臣将传遽以告寡君，比其复也，君无乃勤。为仆人之未次，请除馆于舟道。」",
         "note": "馆。", "hi": True},
        {"t": "阳", "head": "辞曰：敢勤仆人",
         "line": "他推辞：怎敢劳动贵国的仆役。推过之后，还是歇了。",
         "quote": "（传）辞曰：「敢勤仆人？」",
         "note": "让。", "hi": True},
    ],
}


def build_svg():
    f = Fig("越、顾、馆", "cj249b-wei-qi-ru-shu")

    def band(y0, items, hi_idx=()):
        for i, (h, n) in enumerate(items):
            x = 60 + i * 161
            och = (i in hi_idx)
            f.rect(x, y0, 153, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + 76, y0 + 25, h, 7.6, (OCH if och else INK))
            f.t(x + 76, y0 + 45, n, 9.4, (OCH if och else BR))

    f.t(60, 84, "一 越：边界在移动", 10.5, LG, "start")
    band(94, [("越人始来", "始"), ("二百余年", "久"),
              ("不书聘礼", "略"), ("先记其来", "记")], (0,))

    f.t(60, 172, "二 顾：一首歌", 10.5, LG, "start")
    band(182, [("盟于顾", "盟"), ("责稽首", "责"),
               ("数年不觉", "怒"), ("编成歌唱", "歌")], (3,))

    f.t(60, 260, "三 阳谷：一次推辞", 10.5, LG, "start")
    band(270, [("公先至阳谷", "先"), ("举玉趾", "客"),
               ("请馆舟道", "馆"), ("敢勤仆人", "让")])

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "鲁执礼而被歌，齐执怨而占便宜，越执势而无多言——三者相持，最吃亏的是守得最认真的。", 5.6, BR, "start")
    f.t(76, 364, "歌者所唱未必是公道话；能传两千年的歌，是说中了某种结构性的困境。", 5.6, BR, "start")

    f.concl("唯其儒书，以为二国忧")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj249a",
                     kicker="CJ249　图一 · 故事图",
                     nav='<a href="../ch/cj248.html">← 上一篇</a>｜<a href="../ch/cj249.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
