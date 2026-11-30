#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ091 双图：故事图（HTML·退九十里）、义理图（SVG·师直为壮曲为老）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十八年：退九十里",
    "sub": "胜负先在心里定，再在阵上见",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "假道于卫，卫人弗许。还，自南河济",
         "line": "借路不给，就有了打的理由。",
         "quote": "（传）晋侯将伐曹，假道于卫，卫人弗许。还，自南河济。侵曹伐卫。",
         "note": "先找一个说得出口的名目。", "hi": True},
        {"t": "春", "head": "郤縠卒。原轸将中军，上德也",
         "line": "用人先看德，不看资。",
         "quote": "（传）二月，晋郤縠卒。原轸将中军，胥臣佐下军，上德也。",
         "note": "新军能立，就靠这一句。", "hi": True},
        {"t": "春", "head": "称舍于墓。曹人凶惧，棺而出之",
         "line": "不打城，打人心。",
         "quote": "（传）听舆人之谋曰：称舍于墓。师迁焉，曹人凶惧，为其所得者棺而出之。",
         "note": "曹人自己把尸首送了出来。", "hi": True},
        {"t": "春", "head": "令无入僖负羁之宫而免其族，报施也",
         "line": "报恩要报在明处。",
         "quote": "（传）令无入僖负羁之宫而免其族，报施也。",
         "note": "这是给全军看的。", "hi": True},
        {"t": "春", "head": "劳之不图，报于何有！爇僖负羁氏",
         "line": "功劳分配不公，内部先炸。",
         "quote": "（传）魏犫、颠颉怒曰：劳之不图，报于何有！爇僖负羁氏。",
         "note": "烧的不是仇人，是国君的面子。", "hi": True},
        {"t": "春", "head": "距跃三百，曲踊三百。乃舍之，杀颠颉",
         "line": "有用的人，肯当众证明自己有用。",
         "quote": "（传）魏犫束胸见使者曰：以君之灵，不有宁也？距跃三百，曲踊三百。乃舍之。",
         "note": "赦一个，杀一个，两条都服人。", "hi": True},
        {"t": "春", "head": "喜赂怒顽，能无战乎",
         "line": "先轸把「救宋」变成「四国共怒楚」。",
         "quote": "（传）先轸曰：使宋舍我而赂齐、秦……喜赂怒顽，能无战乎？",
         "note": "贪财与恼火，两样都可用。", "hi": True},
        {"t": "春", "head": "天之所置，其可废乎？《军志》曰：知难而退",
         "line": "楚成王看得极准，可他不给兵。",
         "quote": "（传）楚子曰：无从晋师。晋侯在外十九年矣……天之所置，其可废乎？",
         "note": "知不可战，又少与之师。", "hi": True},
        {"t": "春", "head": "定人之谓礼。楚有三施，我有三怨",
         "line": "先算恩与怨，再决定打不打。",
         "quote": "（传）先轸曰：定人之谓礼……不如私许复曹、卫以携之，执宛春以怒楚。",
         "note": "许诺也可以是刀。", "hi": True},
        {"t": "夏", "head": "师直为壮，曲为老。退三舍辟之，所以报也",
         "line": "全军都说不该退，他说必须退。",
         "quote": "（传）子犯曰：师直为壮，曲为老。岂在久乎？微楚之惠不及此，退三舍辟之，所以报也。",
         "note": "退，是为了占住那个「直」字。", "hi": True},
        {"t": "夏", "head": "楚众欲止，子玉不可",
         "line": "兵想停，将不肯。",
         "quote": "（传）退三舍。楚众欲止，子玉不可。",
         "note": "士气从这里开始裂。", "hi": True},
        {"t": "夏", "head": "少长有礼，其可用也。楚师败绩",
         "line": "他看的不是勇，是队列里的长幼。",
         "quote": "（传）晋侯登有莘之虚以观师，曰：少长有礼，其可用也。……楚师败绩。",
         "note": "子玉收其卒而止，故不败。", "hi": True},
    ],
}


def build_svg():
    f = Fig("师直为壮，曲为老", "cj091b-shi-zhi-wei-zhuang")

    f.t(60, 86, "一　求直：三步都在攒一个「理」字", 10.5, LG, "start")
    a = [("假道弗许", "先得名目"), ("私许复曹、卫", "许诺当刀"),
         ("执宛春以怒楚", "激他先动"), ("退三舍辟之", "报恩即占理")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　定心：主帅三疑，谋士三解", 10.5, LG, "start")
    b = [("背酅而舍", "地形之疑→表里山河"), ("若楚惠何", "恩惠之疑→汉阳诸姬"),
         ("盬脑之梦", "凶梦之疑→我得天"), ("少长有礼", "看兵看队列")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 272, "三　定局：三层战法，一层收束", 10.5, LG, "start")
    c = [("虎皮骇马", "先犯陈、蔡"), ("二旆伪退", "诱其左"),
         ("曳柴伪遁", "诱其追"), ("收卒而止", "子玉不败")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "本年晋国打赢两场：一场在城濮，一场在那九十里路上；后者才是前者的本钱", 7.7, BR, "start")

    f.concl("师直为壮，曲为老")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj091a",
                     kicker="CJ091　图一 · 故事图",
                     nav='<a href="../ch/cj090.html">← 上一篇</a>｜<a href="../ch/cj091.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
