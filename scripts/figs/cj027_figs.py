#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ027 双图：故事图（HTML·名先乱与两子之死）、义理图（SVG·三错位与两死）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公十六年：名先乱与两子之死",
    "sub": "父不父，子仍守子——礼最深处的一场悲剧",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "会于曹，谋伐郑",
         "line": "春正月，鲁与宋公、蔡侯、卫侯在曹相会，商议伐郑。",
         "quote": "十六年春正月，会于曹，谋伐郑也。",
         "note": "上年弗克而还，本年再合诸侯——郑国的君位，仍在外人手里打转。"},
        {"t": "夏", "head": "夏，伐郑；秋七月，公至，饮至",
         "line": "夏，伐郑。秋七月，鲁君从伐郑归来，行饮至之礼。",
         "quote": "夏，伐郑。秋七月，公至自伐郑，以饮至之礼也。",
         "note": "仪式成了，事没成——厉公终未能入郑。"},
        {"t": "冬", "head": "城向，书时也",
         "line": "冬，在向地筑城。经之所以书，是因为不妨农时。",
         "quote": "冬，城向，书时也。",
         "note": "四字，是本年唯一一处「礼未坏」的记录。"},
        {"t": "初", "head": "烝于夷姜：生急子",
         "line": "当初，卫宣公与父之姬妾夷姜私通，生了急子，把急子托给右公子。",
         "quote": "初，卫宣公烝于夷姜，生急子，属诸右公子。",
         "note": "第一处错位：父纳父妾。「烝」是以下淫上的专字，礼所最讳。", "hi": True},
        {"t": "初", "head": "为之娶于齐而美，公取之：生寿及朔",
         "line": "为急子在齐娶妻，那女子很美，宣公自己娶了她，生了寿和朔，把寿托给左公子。",
         "quote": "为之娶于齐而美，公取之，生寿及朔，属寿于左公子。",
         "note": "第二处错位：父夺子妻。一句话写完，传不加一评——因为不必评。", "hi": True},
        {"t": "初", "head": "夷姜缢；宣姜与朔构急子",
         "line": "夷姜自缢。宣姜与公子朔构陷急子。",
         "quote": "夷姜缢。宣姜与公子朔构急子。",
         "note": "第三处错位：继母谮前子。三个位置，全在「父子之名」上。", "hi": True},
        {"t": "初", "head": "公使诸齐，使盗待诸莘",
         "line": "宣公差急子赴齐，派刺客在莘地等候，准备杀他。",
         "quote": "公使诸齐，使盗待诸莘，将杀之。",
         "note": "以国事之名，行杀人之实。父命成了刀。"},
        {"t": "初", "head": "寿子告之，使行；急子曰：弃父之命，恶用子矣",
         "line": "寿子告诉他，让他逃走。急子不肯：丢掉父亲的命令，还要儿子做什么！若有无父之国，才可以去。",
         "quote": "寿子告之，使行。不可，曰：「弃父之命，恶用子矣！有无父之国则可也。」",
         "note": "一句极端的说法：没有这样的国，所以无处可逃。", "hi": True},
        {"t": "初", "head": "寿子载其旌以先，盗杀之",
         "line": "临行，寿子用酒把急子灌醉，自己插着急子的旗走在前面，刺客杀了寿子。",
         "quote": "及行，饮以酒。寿子载其旌以先，盗杀之。",
         "note": "他让父亲那道命令，落在一个愿意承接的人身上。", "hi": True},
        {"t": "初", "head": "急子至：我之求也，此何罪？请杀我乎",
         "line": "急子赶到，说：他们要杀的是我。他有什么罪？请杀我吧！刺客又杀了他。",
         "quote": "急子至，曰：「我之求也。此何罪？请杀我乎！」又杀之。",
         "note": "他也不肯让那道命令落空。两人同死于一件事：不肯让父亲的话不算数。", "hi": True},
        {"t": "冬", "head": "二公子立黔牟，惠公奔齐",
         "line": "左右二公子因此怨恨惠公。十一月，立公子黔牟为君。惠公出奔齐国。",
         "quote": "二公子故怨惠公。十一月，左公子洩、右公子职立公子黔牟。惠公奔齐。",
         "note": "名乱在前，逐君在后。「卫侯朔出奔齐」——国不有其君之辞。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三处错位与两子之死：卫宣公一朝", "cj027b-ming-xian-luan")

    f.t(60, 96, "一　三处错位：全在父子之名", 10.5, LG, "start")
    cells = [("烝于夷姜", "父纳父妾｜生急子"),
             ("公取子妇", "父夺子妻｜生寿、朔"),
             ("宣姜构急子", "继母谮前子｜夷姜缢")]
    for i, (h, n) in enumerate(cells):
        x = 60 + i * 212
        f.rect(x, 108, 196, 84, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 138, h, 10, INK)
        f.t(x + 98, 166, n, 8, BR)

    f.t(60, 220, "二　两子之死：同一句话的两种承接", 10.5, LG, "start")
    f.rect(60, 232, 300, 100, stroke=BR, fill="#FCFAF6")
    f.t(76, 256, "寿：载其旌以先，盗杀之", 9.5, INK, "start")
    f.t(76, 280, "「弃父之命，恶用子矣」", 9, BR, "start")
    f.t(76, 304, "以己代兄——让父命有人承接", 8.5, BR, "start")

    f.rect(400, 232, 300, 100, stroke=BR, fill="#FCFAF6")
    f.t(416, 256, "急：我之求也，请杀我乎", 9.5, INK, "start")
    f.t(416, 280, "弟已为我死，我不能走", 9, BR, "start")
    f.t(416, 304, "以己殉之——使父命不落空", 8.5, BR, "start")

    f.rect(60, 348, 640, 40, stroke=OCH, fill="#FBF3EC")
    f.t(76, 373, "二公子故怨惠公 → 立公子黔牟 → 惠公奔齐（国不有其君）", 9.5, OCH, "start")

    f.t(60, 410, "父已不父，子仍守子——制度失灵时，守制度的人先死", 9.5, LG, "start")

    f.concl("名先乱者，亲不得全")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj027a",
                     kicker="CJ027　图一 · 故事图",
                     nav='<a href="../ch/cj026.html">← 上一篇</a>｜<a href="../ch/cj027.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
