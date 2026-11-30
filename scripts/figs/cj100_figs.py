#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ100 双图（第100篇）：故事图（HTML·那场没有回答的宴会）、义理图（SVG·君而卑之立而废之）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公四年：那场没有回答的宴会",
    "sub": "礼不是好话，是一份「谁该做」的清单",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋归孔达：以为卫之良也",
         "line": "敌国之间，也有一杆秤。",
         "quote": "（传）四年春，晋人归孔达于卫，以为卫之良也，故免之。",
         "note": "放他，是因为他值得放。", "hi": True},
        {"t": "春", "head": "曹伯如晋，会正",
         "line": "去商量怎么交贡。",
         "quote": "（传）夏，卫侯如晋拜。曹伯如晋，会正。",
         "note": "小国的日常。", "hi": True},
        {"t": "夏", "head": "逆妇姜于齐，卿不行",
         "line": "该由卿做的事，没派卿。",
         "quote": "（传）逆妇姜于齐，卿不行，非礼也。",
         "note": "规格，就是日后的位置。", "hi": True},
        {"t": "夏", "head": "贵聘而贱逆之",
         "line": "聘时贵，迎时贱，一头重一头轻。",
         "quote": "（传）曰：「贵聘而贱逆之，君而卑之，立而废之，弃信而坏其主。」",
         "note": "君子据此推她不得善终。", "hi": True},
        {"t": "夏", "head": "在国必乱，在家必亡",
         "line": "失信于内主，乱先从里面起。",
         "quote": "（传）「在国必乱，在家必亡。不允宜哉！」",
         "note": "预言靠推礼，不靠灵。", "hi": True},
        {"t": "秋", "head": "晋侯伐秦，围邧、新城",
         "line": "报王官那一役。",
         "quote": "（传）秋，晋侯伐秦，围邧、新城，以报王官之役。",
         "note": "三年之报，还未了。", "hi": True},
        {"t": "秋", "head": "楚灭江，秦伯降服出次不举",
         "line": "同盟亡了，换素服、搬出正屋、撤乐。",
         "quote": "（传）楚人灭江，秦伯为之降服、出次、不举，过数。",
         "note": "做得比礼还重。", "hi": True},
        {"t": "秋", "head": "敢不矜乎！吾自惧也",
         "line": "哀的是人，怕的是己。",
         "quote": "（传）公曰：「同盟灭，虽不能救，敢不矜乎！吾自惧也。」",
         "note": "怕，才不至于成为下一个。", "hi": True},
        {"t": "冬", "head": "宁武子来聘，公赋《湛露》《彤弓》",
         "line": "主人唱了两首不该在这里唱的诗。",
         "quote": "（传）卫宁武子来聘，公与之宴，为赋《湛露》及《彤弓》。",
         "note": "那是天子的礼。", "hi": True},
        {"t": "冬", "head": "不辞，又不答赋",
         "line": "不说话，就是最稳的回答。",
         "quote": "（传）不辞，又不答赋。",
         "note": "拒绝可以不拒绝。", "hi": True},
        {"t": "冬", "head": "臣以为肄业及之也",
         "line": "把一场政治失礼，化成一句家常话。",
         "quote": "（传）使行人私焉。对曰：「臣以为肄业及之也。」",
         "note": "托词，是给对方留面子。", "hi": True},
        {"t": "冬", "head": "其敢干大礼以自取戾",
         "line": "不该我得的，我不拿。",
         "quote": "（传）「今陪臣来继旧好，君辱贶之，其敢干大礼以自取戾？」",
         "note": "分寸的最高处，是不敢。", "hi": True},
    ],
}


def build_svg():
    f = Fig("君而卑之，立而废之", "cj100b-jun-er-bei-zhi-li-er-fei-zhi")

    f.t(60, 86, "一　礼的规格：一头重，一头轻", 10.5, LG, "start")
    a = [("卿不行", "该谁做没做"), ("贵聘贱逆", "轻重不一"),
         ("君而卑之", "名给礼不给"), ("立而废之", "立了等于没立")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　礼的上下限：可过，不可干", 10.5, LG, "start")
    b = [("降服出次", "哀可以过数"), ("敢不矜乎", "不能救至少要哀"),
         ("吾自惧也", "哀人之后自惧"), ("肄业及之", "托词留面子")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　宁武子：一人守住两头", 10.5, LG, "start")
    c = [("天子当阳", "礼有专属"), ("彤弓彤矢", "赐功之器"),
         ("不辞不答", "沉默即答"), ("不敢干大礼", "分寸的最高处")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "第一百篇：礼是一份「谁该做」的清单——名给了而礼不给，这张名头就是待废的纸", 7.3, BR, "start")

    f.concl("君而卑之，立而废之")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj100a",
                     kicker="CJ100　图一 · 故事图　第100篇",
                     nav='<a href="../ch/cj099.html">← 上一篇</a>｜<a href="../ch/cj100.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
