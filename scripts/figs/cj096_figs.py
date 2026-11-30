#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ096 双图：故事图（HTML·十二头牛）、义理图（SVG·轻则寡谋无礼则脱）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公三十三年：十二头牛",
    "sub": "一个商人，站在一支军队面前",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "过周北门，超乘者三百乘",
         "line": "脱了盔，下了车，又一跃而上。",
         "quote": "（传）三十三年，春，秦师过周北门，左右免胄而下，超乘者三百乘。",
         "note": "礼做到了，骄也露了。", "hi": True},
        {"t": "春", "head": "王孙满：轻则寡谋，无礼则脱",
         "line": "一个孩子，断了一支军队。",
         "quote": "（传）王孙满尚幼，观之，言于王曰：「秦师轻而无礼，必败。轻则寡谋，无礼则脱。」",
         "note": "全篇的题。", "hi": True},
        {"t": "春", "head": "弦高以乘韦先，牛十二犒师",
         "line": "商人以国君之礼，挡一支军队。",
         "quote": "（传）及滑，郑商人弦高将市于周，遇之。以乘韦先，牛十二犒师。",
         "note": "四张牛皮，十二头牛。", "hi": True},
        {"t": "春", "head": "居则具一日之积，行则备一夕之卫",
         "line": "把「我知道你要来」说给对方听。",
         "quote": "（传）「不腆敝邑，为从者之淹，居则具一日之积，行则备一夕之卫。」",
         "note": "一句软话，一句硬防线。", "hi": True},
        {"t": "春", "head": "且使遽告于郑",
         "line": "一边犒，一边报。",
         "quote": "（传）且使遽告于郑。",
         "note": "礼数与情报，同一趟。", "hi": True},
        {"t": "春", "head": "束载、厉兵、秣马矣",
         "line": "内应已经准备好了。",
         "quote": "（传）郑穆公使视客馆，则束载、厉兵、秣马矣。",
         "note": "四个字，比刀兵更快。", "hi": True},
        {"t": "春", "head": "皇武子辞焉：取其麋鹿以闲敝邑",
         "line": "逐客，不辱客。",
         "quote": "（传）使皇武子辞焉……「吾子取其麋鹿以闲敝邑，若何？」",
         "note": "句句客气，句句是逐。", "hi": True},
        {"t": "春", "head": "孟明：郑有备矣，吾其还也",
         "line": "攻不下，围无援，只剩回。",
         "quote": "（传）孟明曰：「郑有备矣，不可冀也。攻之不克，围之不继，吾其还也。」灭滑而还。",
         "note": "灭滑，是空手而归前的顺手。", "hi": True},
        {"t": "夏", "head": "先轸：一日纵敌，数世之患",
         "line": "报仇的眼界，要长过自己的寿。",
         "quote": "（传）先轸曰：「秦违蹇叔，而以贪勤民，天奉我也……一日纵敌，数世之患也。」",
         "note": "先辩后动。", "hi": True},
        {"t": "夏", "head": "败秦师于殽，获三帅",
         "line": "就在蹇叔说过的两陵之间。",
         "quote": "（传）夏四月辛巳，败秦师于殽，获百里孟明视、西乞术、白乙丙以归。遂墨以葬文公。",
         "note": "晋于是始墨。", "hi": True},
        {"t": "夏", "head": "文嬴请三帅，先轸唾",
         "line": "一句话，放走一场胜。",
         "quote": "（传）先轸怒曰：「武夫力而拘诸原，妇人暂而免诸国……亡无日矣。」不顾而唾。",
         "note": "忠愤之极，也失礼之极。", "hi": True},
        {"t": "夏", "head": "秦伯：不以一眚掩大德",
         "line": "国君穿白衣，等在郊外。",
         "quote": "（传）秦伯素服郊次，乡师而哭曰：「孤违蹇叔以辱二三子，孤之罪也。」……「且吾不以一眚掩大德。」",
         "note": "全篇最高的一句。", "hi": True},
    ],
}


def build_svg():
    f = Fig("轻则寡谋，无礼则脱", "cj096b-qing-ze-gua-mou-wu-li-ze-tuo")

    f.t(60, 86, "一　看师：姿态先于战绩", 10.5, LG, "start")
    a = [("免胄而下", "礼做到了"), ("超乘三百", "骄也露了"),
         ("轻则寡谋", "心轻谋少"), ("入险而脱", "险地最忌松")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　挡师：商人的十二头牛", 10.5, LG, "start")
    b = [("乘韦先·牛十二", "以国礼行商"), ("一日积·一夕卫", "我知道你要来"),
         ("遽告于郑", "礼与情报同行"), ("束载厉兵秣马", "内应一露即废")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.6, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　收师：一唾与一哭", 10.5, LG, "start")
    c = [("一日纵敌", "患及数世"), ("不顾而唾", "忠愤越礼"),
         ("孤之罪也", "认错到罪字"), ("不以一眚掩大德", "不因一错废一人")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "后半另有一对：先轸「敢不自讨乎」免胄入狄师；冀缺夫妻「相待如宾」、敬为德之聚", 7.2, BR, "start")

    f.concl("轻则寡谋，无礼则脱")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj096a",
                     kicker="CJ096　图一 · 故事图",
                     nav='<a href="../ch/cj095.html">← 上一篇</a>｜<a href="../ch/cj096.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
