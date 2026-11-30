#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ093 双图：故事图（HTML·一席话退一军）、义理图（SVG·邻之厚君之薄也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公三十年：一席话，退一支军队",
    "sub": "他一句求人的话都没说",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "秋", "head": "晋侯、秦伯围郑",
         "line": "两强合兵，小国当门。",
         "quote": "（传）九月甲午，晋侯、秦伯围郑，以其无礼于晋，且贰于楚也。晋军函陵，秦军氾南。",
         "note": "一笔私怨，一笔战略。", "hi": True},
        {"t": "秋", "head": "佚之狐：若使烛之武见秦君",
         "line": "荐人的人，先看见了那个老人。",
         "quote": "（传）佚之狐言于郑伯曰：「国危矣，若使烛之武见秦君，师必退。」",
         "note": "一句话，改了老人的后半生。", "hi": True},
        {"t": "秋", "head": "辞曰：臣之壮也，犹不如人",
         "line": "被求的人，先摆一摆委屈。",
         "quote": "（传）辞曰：「臣之壮也，犹不如人；今老矣，无能为也已。」",
         "note": "不是矫情，是要一句交代。", "hi": True},
        {"t": "秋", "head": "公曰：是寡人之过也",
         "line": "国君认错，认到「过」字上。",
         "quote": "（传）公曰：「吾不能早用子，今急而求子，是寡人之过也。然郑亡，子亦有不利焉。」",
         "note": "认了错，事情才谈得下去。", "hi": True},
        {"t": "秋", "head": "夜缒而出",
         "line": "城被围了，只能从墙上吊下去。",
         "quote": "（传）许之，夜缒而出，见秦伯。",
         "note": "一个人，一根绳。", "hi": True},
        {"t": "秋", "head": "郑既知亡矣：先认输",
         "line": "承认对方的强大，才谈得下去。",
         "quote": "（传）曰：「秦、晋围郑，郑既知亡矣。若亡郑而有益于君，敢以烦执事。」",
         "note": "第一句就低头。", "hi": True},
        {"t": "秋", "head": "邻之厚，君之薄也",
         "line": "按对方的账本，算给对方听。",
         "quote": "（传）「越国以鄙远，君知其难也，焉用亡郑以陪邻？邻之厚，君之薄也。」",
         "note": "全篇的枢。", "hi": True},
        {"t": "秋", "head": "东道主：好处要可兑现",
         "line": "不谈恩义，只谈路上有没有人管饭。",
         "quote": "（传）「若舍郑以为东道主，行李之往来，共其乏困，君亦无所害。」",
         "note": "「东道主」一词出于此。", "hi": True},
        {"t": "秋", "head": "朝济而夕设版焉",
         "line": "翻旧账，要翻到对方记得的细节。",
         "quote": "（传）「且君尝为晋君赐矣，许君焦、瑕，朝济而夕设版焉，君之所知也。」",
         "note": "一处墙，胜过十句控诉。", "hi": True},
        {"t": "秋", "head": "唯君图之：结论留给对方",
         "line": "不乞，只算。",
         "quote": "（传）「阙秦以利晋，唯君图之。」",
         "note": "决定是秦伯自己下的。", "hi": True},
        {"t": "秋", "head": "秦伯说，与郑人盟",
         "line": "师退了，还留下三将守城。",
         "quote": "（传）秦伯说，与郑人盟。使杞子、逢孙、杨孙戍之，乃还。",
         "note": "三戍未撤，三年后即是殽之战的伏笔。", "hi": True},
        {"t": "秋", "head": "子犯请击之，公曰不可",
         "line": "能赢的时候，选择不赢。",
         "quote": "（传）公曰：「不可。微夫人之力不及此。因人之力而敝之，不仁；失其所与，不知；以乱易整，不武。吾其还也。」",
         "note": "三句「不」，立住了退的理由。", "hi": True},
    ],
}


def build_svg():
    f = Fig("邻之厚，君之薄也", "cj093b-lin-zhi-hou-jun-zhi-bo")

    f.t(60, 86, "一　说之前：谁推荐，谁认错", 10.5, LG, "start")
    a = [("佚之狐荐", "国危，举一人"), ("臣壮不如人", "先摆委屈"),
         ("是寡人之过", "认错认到过字"), ("夜缒而出", "一根绳下城")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　怎么算：四步都替秦算", 10.5, LG, "start")
    b = [("先认输", "郑既知亡矣"), ("算代价", "邻厚即君薄"),
         ("给好处", "东道主·共乏困"), ("翻旧账", "朝济夕设版")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　赢之后：为什么可以不追", 10.5, LG, "start")
    c = [("不仁", "因人力而敝之"), ("不知", "失其所与"),
         ("不武", "以乱易整"), ("还也", "城濮胜者不战")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 7.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年另两支：鸩卫侯·赂杀元咺——有效，不足为法；公子兰入为太子以求成", 7.4, BR, "start")

    f.concl("邻之厚，君之薄也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj093a",
                     kicker="CJ093　图一 · 故事图",
                     nav='<a href="../ch/cj092.html">← 上一篇</a>｜<a href="../ch/cj093.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
