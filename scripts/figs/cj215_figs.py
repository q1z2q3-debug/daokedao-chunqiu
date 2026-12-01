#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ215 双图：故事图（HTML·一场大火和三件小事）、义理图（SVG·新作雉门及两观）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "定公二年：一场大火，和三件小事",
    "sub": "雉门及两观灾 · 冬十月新作雉门及两观 · 巩氏之群子弟贼简公 · 弃其子弟而好用远人 · 桐叛楚 · 使舒鸠氏诱楚人 · 以师临我我伐桐 · 为我使之无忌 · 楚囊瓦伐吴师于豫章 · 见舟于豫章 · 潜师于巢 · 吴军楚师败之 · 遂围巢克之 · 获楚公子繁 · 邾庄公与夷射姑饮酒 · 私出 · 阍乞肉焉 · 夺之杖以敲之",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "二年春，王正月",
         "line": "《经》开年只三字，无传。",
         "quote": "（经）二年春，王正月。",
         "note": "始。", "hi": True},
        {"t": "春", "head": "巩氏之群子弟贼简公",
         "line": "上年「弃其子弟」一句，此年第一句就应了。",
         "quote": "（传）二年夏四月辛酉，巩氏之群子弟贼简公。",
         "note": "报。", "hi": True},
        {"t": "夏", "head": "雉门及两观灾",
         "line": "宫殿南门与两旁之观，一夜被烧。",
         "quote": "（经）夏五月壬辰，雉门及两观灾。",
         "note": "火。", "hi": True},
        {"t": "夏", "head": "雉门：公宫之南门",
         "line": "注家点明：雉门是宫城正门。",
         "quote": "（注）杜注：「雉门，公宫之南门。」「两观，阙也，其上重屋。」",
         "note": "制。", "hi": True},
        {"t": "夏", "head": "两观：可以望远的高台",
         "line": "门两旁筑台，台上重屋，登而可望——一国的门面。",
         "quote": "（注）两观：雉门两旁之土台，上有重屋，可以观望。",
         "note": "望。", "hi": True},
        {"t": "夏", "head": "《传》无一字及此灾",
         "line": "经存而传阙，是《左传》之一体。",
         "quote": "（按）此年《传》无雉门两观之文，经存而传阙。",
         "note": "阙。", "hi": True},
        {"t": "秋", "head": "桐叛楚",
         "line": "楚之属国，忽然倒向吴。",
         "quote": "（传）桐叛楚。",
         "note": "畔。", "hi": True},
        {"t": "秋", "head": "使舒鸠氏诱楚人",
         "line": "吴子选了一个楚国的旧仇家去做说客。",
         "quote": "（传）吴子使舒鸠氏诱楚人。",
         "note": "谋。", "hi": True},
        {"t": "秋", "head": "以师临我，我伐桐",
         "line": "一句话，布下三方合演的一局。",
         "quote": "（传）曰：「以师临我，我伐桐。」",
         "note": "局。", "hi": True},
        {"t": "秋", "head": "为我使之无忌",
         "line": "全部阴谋的自白书，就这五个字。",
         "quote": "（传）「为我使之无忌。」",
         "note": "隐。", "hi": True},
        {"t": "秋", "head": "楚囊瓦伐吴，师于豫章",
         "line": "楚令尹子常出兵，屯于豫章。",
         "quote": "（传）秋，楚囊瓦伐吴，师于豫章。",
         "note": "兵。", "hi": True},
        {"t": "秋", "head": "见舟于豫章",
         "line": "把战船明明白白摆出来，让人看见。",
         "quote": "（传）吴人见舟于豫章，",
         "note": "明。", "hi": True},
        {"t": "秋", "head": "而潜师于巢",
         "line": "真正的兵，悄悄开到巢地。",
         "quote": "（传）「而潜师于巢。」",
         "note": "暗。", "hi": True},
        {"t": "冬", "head": "吴军楚师于豫章，败之",
         "line": "看见船的楚军，被没看见的兵打垮。",
         "quote": "（传）冬十月，吴军楚师于豫章，败之。",
         "note": "胜。", "hi": True},
        {"t": "冬", "head": "遂围巢，克之",
         "line": "乘胜取巢，楚之东境自此不稳。",
         "quote": "（传）遂围巢，克之，",
         "note": "地。", "hi": True},
        {"t": "冬", "head": "获楚公子繁",
         "line": "守巢之楚大夫被活捉。",
         "quote": "（传）「获楚公子繁。」",
         "note": "获。", "hi": True},
        {"t": "冬", "head": "冬十月，新作雉门及两观",
         "line": "烧了半年，冬天重造起来。",
         "quote": "（经）冬十月，新作雉门及两观。",
         "note": "复。", "hi": True},
        {"t": "冬", "head": "「新作」二字有两读",
         "line": "一为美其复旧，一为讥其不恤灾而急营宫室。",
         "quote": "（疏）孔疏：「新作者，有所增改而为之，非复其旧也。」",
         "note": "读。", "hi": True},
        {"t": "冬", "head": "邾庄公与夷射姑饮酒",
         "line": "一场冬日的酒，成了下年祸事的开头。",
         "quote": "（传）邾庄公与夷射姑饮酒，",
         "note": "宴。", "hi": True},
        {"t": "冬", "head": "私出",
         "line": "中途出去方便，离席片刻。",
         "quote": "（传）「私出。」",
         "note": "微。", "hi": True},
        {"t": "冬", "head": "阍乞肉焉",
         "line": "守门人只想讨一块肉。",
         "quote": "（传）阍乞肉焉，",
         "note": "贱。", "hi": True},
        {"t": "冬", "head": "夺之杖以敲之",
         "line": "不给肉，还夺了他的棍子打他。",
         "quote": "（传）「夺之杖以敲之。」",
         "note": "怨。", "hi": True},
        {"t": "冬", "head": "此段当与下年传为一",
         "line": "注家点破：一根杖的分量，要明年才见。",
         "quote": "（注）此段当与下一年传为一条。",
         "note": "伏。", "hi": True},
    ],
}


def build_svg():
    f = Fig("火、报、形", "cj215b-xin-zuo-zhi-men")

    f.t(60, 86, "一 一火与一作", 10.5, LG, "start")
    a = [("雉门及两观灾", "火"), ("冬十月，新作雉门及两观", "复"),
         ("经存而传阙", "体"), ("新作二字，美讥两存", "读")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        och = (i == 1)
        f.rect(x, 98, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if och else BR))

    f.t(60, 178, "二 一弃与一报", 10.5, LG, "start")
    b = [("弃其子弟，好用远人", "因"), ("群子弟贼简公", "报"),
         ("阍乞肉，夺杖敲之", "微"), ("小怨成祸，待之下年", "伏")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.6, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三 兵之形", 10.5, LG, "start")
    c = [("以师临我，我伐桐", "局"), ("为我使之无忌", "隐"),
         ("见舟豫章，潜师于巢", "形"), ("败楚取巢，获公子繁", "验")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        och = (i == 2)
        f.rect(x, 284, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if och else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 377, "同年余事：雉门为公宫南门，两观为门旁之台，《经》书灾、书新作而《传》无一字，是为经存传阙；吴以舒鸠氏诱楚，", 5.6, BR, "start")
    f.t(76, 389, "使桐不疑；邾庄公与夷射姑饮酒一节，注家谓当与下年连读，其祸至明年而发。", 5.6, BR, "start")

    f.concl("新作雉门及两观")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj215a",
                     kicker="CJ215　图一 · 故事图",
                     nav='<a href="../ch/cj214.html">← 上一篇</a>｜<a href="../ch/cj215.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
