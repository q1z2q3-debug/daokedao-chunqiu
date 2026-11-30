#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ097 双图：故事图（HTML·新君的第一件事）、义理图（SVG·卑让德之基也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公元年：新君的第一件事",
    "sub": "鲁国派人出门，楚国派兵围门",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公即位，卿出并聘",
         "line": "新君第一件事：出去见人。",
         "quote": "（传）穆伯如齐，始聘焉，礼也。凡君即位，卿出并聘。",
         "note": "忠信卑让，由此起。", "hi": True},
        {"t": "春", "head": "卑让，德之基也",
         "line": "基，是最底下那一层。",
         "quote": "（传）忠，德之正也；信，德之固也；卑让，德之基也。",
         "note": "全篇的题。", "hi": True},
        {"t": "春", "head": "叔服相二子：穀也食子",
         "line": "一句相语，断两代人的命。",
         "quote": "（传）叔服曰：「穀也食子，难也收子。穀也丰下，必有后于鲁国。」",
         "note": "相术在春秋是正经学问。", "hi": True},
        {"t": "春", "head": "闰三月，非礼也",
         "line": "历错一寸，政错一丈。",
         "quote": "（传）于是闰三月，非礼也。先王之正时也，履端于始，举正于中，归余于终。",
         "note": "始、中、终，三字骨架。", "hi": True},
        {"t": "夏", "head": "晋侯伐卫，既祥而动",
         "line": "报仇也要等时候。",
         "quote": "（传）晋襄公既祥，使告于诸侯而伐卫，及南阳。",
         "note": "礼给复仇一个时间。", "hi": True},
        {"t": "夏", "head": "先且居：效尤，祸也",
         "line": "请君朝王，臣从师。",
         "quote": "（传）先且居曰：「效尤，祸也。请君朝王，臣从师。」",
         "note": "名分先摆正，兵才动。", "hi": True},
        {"t": "夏", "head": "围戚取戚，获孙昭子",
         "line": "一战而取，一战而疆。",
         "quote": "（传）五月辛酉朔，晋师围戚。六月戊戌，取之，获孙昭子。",
         "note": "秋，晋侯疆戚田。", "hi": True},
        {"t": "夏", "head": "陈共公：更伐之，我辞之",
         "line": "让邻国替自己拿主意。",
         "quote": "（传）卫人使告于陈。陈共公曰：「更伐之，我辞之。」……君子以为古。古者越国而谋。",
         "note": "借脑，是最贵的借。", "hi": True},
        {"t": "秋", "head": "子上：蜂目而豺声，忍人也",
         "line": "一眼断狠，断在儿子的脸上。",
         "quote": "（传）子上曰：「……且是人也，蜂目而豺声，忍人也，不可立也。」弗听。",
         "note": "相人之辞可以断国。", "hi": True},
        {"t": "秋", "head": "享江芈而勿敬",
         "line": "用一场失礼，试一句话。",
         "quote": "（传）潘崇曰：「享江芈而勿敬也。」……江芈怒曰：「呼，役夫！宜君王之欲杀女而立职也。」",
         "note": "一句骂，泄了实情。", "hi": True},
        {"t": "冬", "head": "三问：事、行、大事",
         "line": "三次让路，他自己走第三条。",
         "quote": "（传）潘崇曰：「能事诸乎？」曰：「不能。」「能行乎？」曰：「不能。」「能行大事乎？」曰：「能。」",
         "note": "三个字，把刀递了过去。", "hi": True},
        {"t": "冬", "head": "以宫甲围成王，谥灵不瞑",
         "line": "最亲的兵，围住了父亲。",
         "quote": "（传）冬十月，以宫甲围成王。王请食熊蹯而死，弗听……谥之曰灵，不瞑；曰成，乃瞑。",
         "note": "死者有否决权。", "hi": True},
    ],
}


def build_svg():
    f = Fig("卑让，德之基也", "cj097b-bei-rang-de-zhi-ji-ye")

    f.t(60, 86, "一　即位：先出去，不先动手", 10.5, LG, "start")
    a = [("卿出并聘", "遍访诸侯"), ("践修旧好", "接续旧好"),
         ("要结外援", "先结外面"), ("卑让为基", "基在最下")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　底线：三德与正时", 10.5, LG, "start")
    b = [("忠·德之正", "第一层"), ("信·德之固", "第二层"),
         ("履端举正归余", "历正是政"), ("效尤祸也", "学错招祸")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　反面：一个人在宫里围住了父亲", 10.5, LG, "start")
    c = [("蜂目豺声", "忍人不可立"), ("享而勿敬", "一句话试出"),
         ("事·行·大事", "三问三条路"), ("灵不瞑成乃瞑", "死者不受恶谥")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.0, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同一年另两笔：晋「既祥」而伐卫、秦伯「孤实贪以祸夫子」不杀孟明", 7.4, BR, "start")

    f.concl("卑让，德之基也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj097a",
                     kicker="CJ097　图一 · 故事图",
                     nav='<a href="../ch/cj096.html">← 上一篇</a>｜<a href="../ch/cj097.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
