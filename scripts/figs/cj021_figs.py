#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ021 双图：故事图（HTML·有辞与无厌）、义理图（SVG·辞立与辞亡）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公十年：有辞与无厌",
    "sub": "一番话换一支王师；一个字改一场兵",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "王正月庚申，曹伯终生卒",
         "line": "曹伯终生去世，经书「王正月」、书日、书爵名。五月，葬曹桓公。",
         "quote": "十年春，王正月庚申，曹伯终生卒。夏五月，葬曹桓公。",
         "note": "经有日，传只作「曹桓公卒」——经详传略，正见一经一传之分工。"},
        {"t": "春", "head": "虢仲谮其大夫詹父于王",
         "line": "虢仲在周王面前诬陷自己的大夫詹父。家里的账，拿到了公庭上算。",
         "quote": "虢仲谮其大夫詹父于王。",
         "note": "谮者是君，被谮者是臣；臣无兵，君有诉。此局看似已定。", "hi": True},
        {"t": "春", "head": "詹父有辞，以王师伐虢",
         "line": "詹父有一番可以自解的话，说动了周王，便领着周王的军队讨伐虢国。",
         "quote": "詹父有辞，以王师伐虢。",
         "note": "他没有兵，只有话。一番话换一支王师——本年第一次「以辞易兵」。", "hi": True},
        {"t": "夏", "head": "虢公出奔虞",
         "line": "夏天，虢公出逃到虞国。",
         "quote": "夏，虢公出奔虞。",
         "note": "谮人者反被逐。因为他把一件家事，办成了天子案下的案子。", "hi": True},
        {"t": "秋", "head": "秦人纳芮伯万于芮",
         "line": "秋天，秦国人把芮伯万送回芮国。",
         "quote": "秋，秦人纳芮伯万于芮。",
         "note": "一句闲笔。同一年，鲁争次序，虢出奔，虞伐君，秦送君——史笔只能一件一件写。"},
        {"t": "初", "head": "虞叔有玉：匹夫无罪，怀璧其罪",
         "line": "虞叔藏有美玉，虞公索求，他不献；过后又悔，说「周谚有之：匹夫无罪，怀璧其罪」，于是献了。",
         "quote": "初，虞叔有玉，虞公求旃，弗献。既而悔之，曰：「周谚有之：『匹夫无罪，怀璧其罪。』」乃献之。",
         "note": "他怕的不是玉，是玉替他招来的眼光。", "hi": True},
        {"t": "初", "head": "又求其宝剑；叔曰「是无厌也」",
         "line": "虞公又来求他的宝剑。虞叔说：「这是没有满足的。没有满足，祸就会轮到我。」",
         "quote": "又求其宝剑。叔曰：「是无厌也。无厌，将及我。」",
         "note": "五字准过一切兵书：玉不招祸，无止的索取招祸。", "hi": True},
        {"t": "初", "head": "遂伐虞公，虞公出奔共池",
         "line": "虞叔于是攻打虞公，虞公出逃到共池。",
         "quote": "遂伐虞公，故虞公出奔共池。",
         "note": "他没有辞可用，只能用「事」替「辞」。刀一出，名就没了——传不着一字评，是最重的评。", "hi": True},
        {"t": "冬", "head": "鲁以周班后郑：一次排次的争端",
         "line": "北戎困齐，诸侯救之，郑公子忽有功。齐人馈诸侯之师，使鲁排次序；鲁依周室爵次，把郑排在后面。郑怒，请师于齐。",
         "quote": "初，北戎病齐，诸侯救之，郑公子忽有功焉。齐人饩诸侯，使鲁次之。鲁以周班后郑。郑人怒，请师于齐。",
         "note": "一场大战的起因，是一顿饭的座次。"},
        {"t": "冬", "head": "来战于郎：我有辞也，故不称侵伐",
         "line": "齐以卫师助郑，三国来战于郎。传断「我有辞也」，故经不称侵伐；先书齐、卫，王爵也。",
         "quote": "冬，齐、卫、郑来战于郎，我有辞也。……故不称侵伐。先书齐、卫，王爵也。",
         "note": "三处改笔：不称侵伐、书「来战」、先齐卫依爵。事实未动，责任的朝向已反。", "hi": True},
    ],
}


def build_svg():
    f = Fig("有辞与无厌：桓公十年", "cj021b-ci-li-yu-wu-yan")

    f.t(60, 96, "一　有辞：两处落地", 10.5, LG, "start")

    f.rect(60, 108, 300, 140, stroke=BR, fill="#FCFAF6")
    f.t(76, 132, "詹父有辞，以王师伐虢", 10, INK, "start")
    for i, s in enumerate(["虢仲谮之于王：家事成了公案",
                           "一番话，说动周王",
                           "以王师伐虢——借来的是兵",
                           "夏，虢公出奔虞"]):
        f.t(76, 156 + i * 22, s, 9, OCH if i == 3 else BR, "start")

    f.rect(400, 108, 300, 140, stroke=BR, fill="#FCFAF6")
    f.t(416, 132, "鲁有辞，故不称侵伐", 10, INK, "start")
    for i, s in enumerate(["齐饩诸侯，鲁以周班后郑",
                           "郑怒请师，齐以卫师助之",
                           "来战于郎——兵自外来",
                           "不称侵伐；先齐卫，王爵也"]):
        f.t(416, 156 + i * 22, s, 9, OCH if i == 3 else BR, "start")

    f.t(60, 274, "二　无辞：只有刀", 10.5, LG, "start")
    f.rect(60, 286, 640, 74, stroke=BR, fill="#FCFAF6")
    f.t(76, 310, "虞叔有玉——虞公求之，献；又求其宝剑——「是无厌也。无厌，将及我。」", 9.5, INK, "start")
    f.t(76, 332, "遂伐虞公，虞公出奔共池。传不着一字评。", 9.5, BR, "start")
    f.t(76, 356, "玉无罪，求者使之有罪；无辞者，以事代言", 9, OCH, "start")

    f.t(60, 386, "同一年：一处借来王师，一处改掉一个字，一处只剩一把刀", 9.5, BR, "start")

    f.t(60, 412, "笔之三改：不称侵伐　·　书「来战」　·　先齐、卫依王爵", 9.5, LG, "start")
    f.t(60, 432, "事实未动，责任的朝向已反", 9, BR, "start")

    f.concl("辞立则师有名，辞亡则斗无休")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj021a",
                     kicker="CJ021　图一 · 故事图",
                     nav='<a href="../ch/cj020.html">← 上一篇</a>｜<a href="../ch/cj021.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
