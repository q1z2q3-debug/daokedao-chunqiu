#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ087 双图：故事图（HTML·不要赏赐的那个人）、义理图（SVG·贪天之功）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十四年：不要赏赐的那个人",
    "sub": "把上天的功劳算成自己的，是更大的盗",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "及河，子犯以璧授公子：请由此亡",
         "line": "功高者先自陈罪。",
         "quote": "（传）子犯以璧授公子，曰：臣负羁绁从君巡于天下，臣之罪甚多矣。",
         "note": "他要的不是走，是一句公开的话。", "hi": True},
        {"t": "春", "head": "所不与舅氏同心者，有如白水。投其璧于河",
         "line": "一璧一誓。",
         "quote": "（传）公子曰：所不与舅氏同心者，有如白水。投其璧于河。",
         "note": "十九年的猜疑，到此了结。", "hi": True},
        {"t": "春", "head": "入于曲沃，朝于武宫，杀怀公于高梁",
         "line": "军事、宗庙、人事，一步不乱。",
         "quote": "（传）丙午，入于曲沃。丁未，朝于武宫。戊申，使杀怀公于高梁。",
         "note": "这是入国的标准次序。", "hi": True},
        {"t": "春", "head": "夫袪犹在，女其行乎",
         "line": "两次追杀过他的人，如今来告难。",
         "quote": "（传）公使让之，且辞焉，曰：蒲城之役，君命一宿，女即至。……夫袪犹在。",
         "note": "先骂，后见。", "hi": True},
        {"t": "春", "head": "齐桓公置射钩而使管仲相",
         "line": "一句先例，把用仇变成有故事可依。",
         "quote": "（传）对曰：君命无二，古之制也。除君之恶，唯力是视。……行者甚众，岂唯刑臣。",
         "note": "忠于「命」，不忠于某个人。", "hi": True},
        {"t": "初", "head": "沐则心覆，心覆则图反",
         "line": "把「不见」解成「心倒了」。",
         "quote": "（传）谓仆人曰：沐则心覆，心覆则图反，宜吾不得见也。",
         "note": "既替自己找台阶，也替国君留面子。", "hi": True},
        {"t": "初", "head": "国君而仇匹夫，惧者甚众矣",
         "line": "记恨一个人，害怕的是一群人。",
         "quote": "（传）国君而仇匹夫，惧者甚众矣。仆人以告，公遽见之。",
         "note": "这是最实的一句政治学。", "hi": True},
        {"t": "初", "head": "得宠而忘旧，何以使人",
         "line": "赵姬让嫡。",
         "quote": "（传）赵姬请逆盾与其母……姬曰：得宠而忘旧，何以使人？必逆之。",
         "note": "让的不是位，是人心。", "hi": True},
        {"t": "初", "head": "禄亦弗及。天实置之，而二三子以为己力",
         "line": "介之推不开口要。",
         "quote": "（传）晋侯赏从亡者，介之推不言禄，禄亦弗及。",
         "note": "四个字，冷得刺人。", "hi": True},
        {"t": "初", "head": "窃人之财犹谓之盗，况贪天之功以为己力乎",
         "line": "全书最利的一个类比。",
         "quote": "（传）推曰：……下义其罪，上赏其奸，上下相蒙，难与处矣！",
         "note": "偷财叫盗，偷天叫什么。", "hi": True},
        {"t": "初", "head": "身将隐，焉用文之？是求显也。与女偕隐",
         "line": "母亲三问之后，一起入山。",
         "quote": "（传）对曰：言，身之文也。身将隐，焉用文之？是求显也。",
         "note": "真要隐，就不留名。", "hi": True},
        {"t": "冬", "head": "以绵上为之田：以志吾过，且旌善人",
         "line": "人已死，田无用。",
         "quote": "（传）晋侯求之，不获，以绵上为之田，曰：以志吾过，且旌善人。",
         "note": "这块田，是给活人看的。", "hi": True},
    ],
}


def build_svg():
    f = Fig("贪天之功", "cj087b-tan-tian-zhi-gong")

    f.t(60, 86, "一　入国：三种进退出处，同写一年", 10.5, LG, "start")
    a = [("重耳入国", "杀怀公于高梁"), ("寺人披见", "用仇不问旧"),
         ("头须求见", "记恨一人，众心离"), ("介推入山", "不言禄")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.3, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　介推的四句话：一层比一层重", 10.5, LG, "start")
    b = [("天实置之", "功劳归天"), ("贪天之功", "偷天者，更大的盗"),
         ("上下相蒙", "不可与处"), ("焉用文之", "求显即未隐")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.3, (OCH if i == 1 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 1 else BR))

    f.t(60, 272, "三　天子出居：礼的最后一层，是留体面", 10.5, LG, "start")
    c = [("兄弟阋于墙", "外御其侮"), ("报者倦矣", "施者未厌"),
         ("天子无出", "以天下为家"), ("凶服降名", "穿凶服，降称谓")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.0, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "记功的人得位，不记功的人得名：绵上一块田，替晋国留了一个说法", 7.7, BR, "start")

    f.concl("贪天之功以为己力")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj087a",
                     kicker="CJ087　图一 · 故事图",
                     nav='<a href="../ch/cj086.html">← 上一篇</a>｜<a href="../ch/cj087.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
