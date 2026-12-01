#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ225 双图：故事图（HTML·拆墙的人）、义理图（SVG·无成是无孟氏也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "定公十二年：拆墙的人",
    "sub": "仲由为季氏宰将堕三都 · 叔孙氏堕郈 · 公山不狃叔孙辄帅费人以袭鲁 · 登武子之台 · 入及公侧 · 仲尼命申句须乐颀下伐之 · 费人北 · 败诸姑蔑 · 二子奔齐 · 遂堕费 · 公敛处父堕成齐人必至北门 · 无成是无孟氏也 · 子伪不知我将不堕 · 公围成弗克 · 与其素厉宁为无勇",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "由", "head": "仲由为季氏宰，将堕三都",
         "line": "三桓的私邑，邑宰据之，反凌其主。",
         "quote": "（传）仲由为季氏宰，将堕三都。",
         "note": "谋。", "hi": True},
        {"t": "由", "head": "郈、费、成之所在",
         "line": "费属季孙，郈属叔孙，成属孟孙。",
         "quote": "（注）季孙氏采邑为费，叔孙氏之邑为郈，孟孙氏之邑为成。",
         "note": "地。", "hi": True},
        {"t": "由", "head": "阳虎据讙、阳关以叛",
         "line": "前一年先有了例子：家臣据城。",
         "quote": "（传·上年）阳虎入讙、阳关以叛。",
         "note": "鉴。", "hi": True},
        {"t": "郈", "head": "叔孙州仇帅师堕郈",
         "line": "第一家动手，顺利。",
         "quote": "（经）叔孙州仇帅师堕郈。（传）于是叔孙氏堕郈。",
         "note": "成。", "hi": True},
        {"t": "费", "head": "公山不狃、叔孙辄帅费人以袭鲁",
         "line": "墙未拆，兵先来。",
         "quote": "（传）季氏将堕费，公山不狃、叔孙辄帅费人以袭鲁。",
         "note": "叛。", "hi": True},
        {"t": "费", "head": "入于季氏之宫，登武子之台",
         "line": "君与三家同处一危。",
         "quote": "（传）公与三子入于季氏之宫，登武子之台。",
         "note": "共。", "hi": True},
        {"t": "费", "head": "费人攻之，弗克",
         "line": "台上一时守住。",
         "quote": "（传）费人攻之，弗克。",
         "note": "守。", "hi": True},
        {"t": "费", "head": "入及公侧",
         "line": "已到君主身侧，危之极。",
         "quote": "（传）入及公侧。",
         "note": "迫。", "hi": True},
        {"t": "费", "head": "仲尼命申句须、乐颀下",
         "line": "一命而决，不临阵而决阵。",
         "quote": "（传）仲尼命申句须、乐颀下，伐之，",
         "note": "命。", "hi": True},
        {"t": "费", "head": "费人北，败诸姑蔑",
         "line": "下台一击，费兵溃。",
         "quote": "（传）费人北。国人追之，败诸姑蔑。",
         "note": "胜。", "hi": True},
        {"t": "费", "head": "二子奔齐，遂堕费",
         "line": "作乱者走，墙乃真拆。",
         "quote": "（传）二子奔齐。遂堕费。",
         "note": "毕。", "hi": True},
        {"t": "成", "head": "将堕成，公敛处父谓孟孙",
         "line": "轮到第三家，说话的人换了。",
         "quote": "（传）将堕成，公敛处父谓孟孙：",
         "note": "阻。", "hi": True},
        {"t": "成", "head": "堕成，齐人必至于北门",
         "line": "第一条理由：对外。",
         "quote": "（传）「堕成，齐人必至于北门。",
         "note": "外。", "hi": True},
        {"t": "成", "head": "无成，是无孟氏也",
         "line": "第二条理由：成存则家存。",
         "quote": "（传）「且成，孟氏之保障也，无成，是无孟氏也。",
         "note": "家。", "hi": True},
        {"t": "成", "head": "子伪不知，我将不堕",
         "line": "把公事写成家事。",
         "quote": "（传）「子伪不知，我将不堕。」",
         "note": "私。", "hi": True},
        {"t": "成", "head": "冬十二月，公围成，弗克",
         "line": "君亲围一邑，而不能下。",
         "quote": "（传）冬十二月，公围成，弗克。（经）公至自围成。",
         "note": "绌。", "hi": True},
        {"t": "闲", "head": "卫公孟彄伐曹，克郊",
         "line": "同年的另一场兵。",
         "quote": "（传）十二年夏，卫公孟彄伐曹，克郊。",
         "note": "旁。", "hi": True},
        {"t": "闲", "head": "滑罗殿而未出，不退于列",
         "line": "殿后的人，挪到大军中间。",
         "quote": "（传）还，滑罗殿。未出，不退于列。",
         "note": "退。", "hi": True},
        {"t": "闲", "head": "殿而在列，其为无勇乎",
         "line": "御者一句讥。",
         "quote": "（传）其御曰：「殿而在列，其为无勇乎？」",
         "note": "讥。", "hi": True},
        {"t": "闲", "head": "与其素厉，宁为无勇",
         "line": "真勇不必显，真谋不必张。",
         "quote": "（传）罗曰：「与其素厉，宁为无勇。」",
         "note": "照。", "hi": True},
        {"t": "余", "head": "公会齐侯，盟于黄",
         "line": "上年夹谷归田，今年再盟。",
         "quote": "（经）冬十月癸亥，公会齐侯，盟于黄。",
         "note": "亲。", "hi": True},
        {"t": "余", "head": "十有一月丙寅朔，日有食之",
         "line": "史家记异，不系人事。",
         "quote": "（经）十有一月丙寅朔，日有食之。",
         "note": "异。", "hi": True},
        {"t": "余", "head": "薛伯定卒，葬薛襄公",
         "line": "小国之丧，亦在经中。",
         "quote": "（经）十有二年春，薛伯定卒。夏，葬薛襄公。",
         "note": "小。", "hi": True},
        {"t": "余", "head": "秋，大雩",
         "line": "旱而大祭，鲁是年有事。",
         "quote": "（经）秋，大雩。",
         "note": "旱。", "hi": True},
    ],
}


def build_svg():
    f = Fig("堕与不堕", "cj225b-wu-cheng")

    f.t(60, 86, "一 堕三都之次第", 10.5, LG, "start")
    a = [("仲由堕三都", "谋"), ("叔孙氏堕郈", "成"),
         ("费人袭鲁", "变"), ("仲尼命下伐，败诸姑蔑", "决"),
         ("遂堕费，二子奔齐", "毕"), ("公围成，弗克", "绌")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 107
        och = (i == 3)
        f.rect(x, 98, 96, 66, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 48, 118, h[:9], 5.6, (OCH if och else INK))
        if len(h) > 9:
            f.t(x + 48, 132, h[9:], 5.6, (OCH if och else INK))
        f.t(x + 48, 152, n, 6.0, (OCH if och else BR))

    f.t(60, 182, "二 一城之不可堕", 10.5, LG, "start")
    b = [("堕成，齐人必至北门", "外"), ("成，孟氏之保障", "体"),
         ("无成，是无孟氏", "根"), ("子伪不知，我将不堕", "私")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        och = (i == 3)
        f.rect(x, 194, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 218, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 242, n, 6.0, (OCH if och else BR))

    f.t(60, 274, "三 旁事与反照", 10.5, LG, "start")
    c = [("卫伐曹克郊", "兵"), ("滑罗殿而未出", "退"),
         ("御者讥其无勇", "讥"), ("与其素厉，宁为无勇", "照")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 286, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 310, h, 5.6, INK)
        f.t(x + 71, 334, n, 6.0, BR)

    f.rect(60, 364, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 379, "三家之事，一家一样：郈堕而无事，费堕而先乱，成不堕而君不能下。同谋者三家，同事者三种算法。", 5.6, BR, "start")
    f.t(76, 391, "滑罗一节看似闲笔，实为一反照：不炫勇者能成事，炫勇者不能。", 5.6, BR, "start")

    f.concl("无成，是无孟氏也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj225a",
                     kicker="CJ225　图一 · 故事图",
                     nav='<a href="../ch/cj224.html">← 上一篇</a>｜<a href="../ch/cj225.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
