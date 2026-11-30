#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ095 双图：故事图（HTML·城门外那个哭的老人）、义理图（SVG·劳师以袭远）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公三十二年：城门外那个哭的老人",
    "sub": "劝不住的事，可以哭；哭过，还要说清孩子埋在哪儿",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋、楚始通",
         "line": "城濮的仇，六年之后变成聘问。",
         "quote": "（传）三十二年，春，楚鬥章请平于晋，晋阳处父报之。晋、楚始通。",
         "note": "敌国之间也会先开门。", "hi": True},
        {"t": "夏", "head": "狄有乱，卫人侵狄",
         "line": "小国看大国的空隙动手。",
         "quote": "（传）夏，狄有乱。卫人侵狄，狄请平焉。秋，卫人及狄盟。",
         "note": "一段小事，见狄之衰。", "hi": True},
        {"t": "冬", "head": "晋文公卒，柩有声如牛",
         "line": "一国举丧。",
         "quote": "（传）冬，晋文公卒。庚辰，将殡于曲沃，出绛，柩有声如牛。",
         "note": "同一冬，另一国出师。", "hi": True},
        {"t": "冬", "head": "君命大事：击之，必大捷",
         "line": "异声被读成军令。",
         "quote": "（传）卜偃使大夫拜，曰：「君命大事：将有西师过轶我，击之，必大捷焉。」",
         "note": "占卜的权力，在最需要时被使用。", "hi": True},
        {"t": "冬", "head": "杞子：掌其北门之管",
         "line": "最危险的提议，来自最靠里的人。",
         "quote": "（传）杞子自郑使告于秦，曰：「郑人使我掌其北门之管，若潜师以来，国可得也。」",
         "note": "守门的人，能开价。", "hi": True},
        {"t": "冬", "head": "蹇叔：劳师以袭远，非所闻也",
         "line": "老臣只讲四笔账，不谈吉凶。",
         "quote": "（传）蹇叔曰：「劳师以袭远，非所闻也。」",
         "note": "全篇的骨。", "hi": True},
        {"t": "冬", "head": "四笔账：力、备、密、心",
         "line": "一条一条，都可核。",
         "quote": "（传）「师劳力竭，远主备之……勤而无所，必有悖心。且行千里，其谁不知？」",
         "note": "最后一笔最轻也最重。", "hi": True},
        {"t": "冬", "head": "公辞焉：召三帅出师东门",
         "line": "不听。",
         "quote": "（传）公辞焉。召孟明、西乞、白乙，使出师于东门之外。",
         "note": "贪字一出，四笔账皆成耳旁风。", "hi": True},
        {"t": "冬", "head": "蹇叔哭师：见出不见入",
         "line": "哭不是抗议，是记录。",
         "quote": "（传）蹇叔哭之，曰：「孟子！吾见师之出而不见其入也。」",
         "note": "劝不住，就不劝第二遍。", "hi": True},
        {"t": "冬", "head": "尔墓之木拱矣",
         "line": "拒谏以「你老了」为刀。",
         "quote": "（传）公使谓之曰：「尔何知？中寿，尔墓之木拱矣。」",
         "note": "六个字，写尽拒谏之态。", "hi": True},
        {"t": "冬", "head": "必死是间，余收尔骨焉",
         "line": "替儿子把坟看好了。",
         "quote": "（传）蹇叔之子与师，哭而送之，曰：「晋人御师必于殽……必死是间，余收尔骨焉。」",
         "note": "不是预言，是他走过那条路。", "hi": True},
        {"t": "冬", "head": "秦师遂东",
         "line": "一字收一年。",
         "quote": "（传）秦师遂东。",
         "note": "后果留到明年——这就是分年。", "hi": True},
    ],
}


def build_svg():
    f = Fig("劳师以袭远，非所闻也", "cj095b-lao-shi-yi-xi-yuan")

    f.t(60, 86, "一　起事的两个口子", 10.5, LG, "start")
    a = [("北门之管", "内应来自最靠里"), ("柩声如牛", "异声读为军令"),
         ("击之必大捷", "有人需要一场仗"), ("公辞焉", "不听")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.2, (OCH if i == 3 else BR))

    f.t(60, 178, "二　四笔硬账：力、备、密、心", 10.5, LG, "start")
    b = [("师劳力竭", "一算体力"), ("远主备之", "二算对方准备"),
         ("行千里谁知", "三算秘密"), ("勤而无所得", "四算人心")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　劝不住之后：哭、辱、骨", 10.5, LG, "start")
    c = [("见出不见入", "哭是记录"), ("尔墓木拱矣", "以老为刀"),
         ("御师必于殽", "路走过一遍"), ("余收尔骨焉", "替儿看好坟")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "秦师遂东——本年只写一个「东」字，胜负留到明年殽山", 7.8, BR, "start")

    f.concl("劳师以袭远，非所闻也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj095a",
                     kicker="CJ095　图一 · 故事图",
                     nav='<a href="../ch/cj094.html">← 上一篇</a>｜<a href="../ch/cj095.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
