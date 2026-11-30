#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ089 双图：故事图（HTML·空房子里的人）、义理图（SVG·恃先王之命）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十六年：空房子里的人",
    "sub": "一句没作废的话，可以挡一支兵",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "盟于向，寻洮之盟也",
         "line": "盟约要年年续。",
         "quote": "（传）公会莒兹㔻公、宁庄子，盟于向，寻洮之盟也。",
         "note": "不续，就作废。", "hi": True},
        {"t": "春", "head": "齐师侵我西鄙，讨是二盟也",
         "line": "结盟也会招兵。",
         "quote": "（传）齐师侵我西鄙，讨是二盟也。",
         "note": "名分是有代价的。", "hi": True},
        {"t": "夏", "head": "公使展喜犒师，使受命于展禽",
         "line": "派谁去不重要，向谁请教才重要。",
         "quote": "（传）公使展喜犒师，使受命于展禽。",
         "note": "柳下惠没出面，他的辞令出面了。", "hi": True},
        {"t": "夏", "head": "寡君闻君亲举玉趾，将辱于敝邑",
         "line": "先把对方抬高。",
         "quote": "（传）展喜从之，曰：寡君闻君亲举玉趾，将辱于敝邑，使下臣犒执事。",
         "note": "抬高他，他才不好发狠。", "hi": True},
        {"t": "夏", "head": "齐侯曰：鲁人恐乎？对曰：小人恐矣，君子则否",
         "line": "不否认恐惧，也不承认溃败。",
         "quote": "（传）齐侯曰：鲁人恐乎？对曰：小人恐矣，君子则否。",
         "note": "分层回答，是辞令的第二步。", "hi": True},
        {"t": "夏", "head": "室如县罄，野无青草，何恃而不恐",
         "line": "对方的实话，也是刀。",
         "quote": "（传）齐侯曰：室如县罄，野无青草，何恃而不恐？",
         "note": "他逼一句「你什么都没有」。", "hi": True},
        {"t": "夏", "head": "恃先王之命。载在盟府，大师职之",
         "line": "全场唯一的支点。",
         "quote": "（传）对曰：恃先王之命。昔周公、大公股肱周室，夹辅成王……载在盟府，大师职之。",
         "note": "没有兵，没有粮，有一句话。", "hi": True},
        {"t": "夏", "head": "周公、太公、成王、桓公：四个名字一道墙",
         "line": "把历史排起来压人。",
         "quote": "（传）桓公是以纠合诸侯而谋其不协，弥缝其阙而匡救其灾，昭旧职也。",
         "note": "以历史压人，比以兵压人稳。", "hi": True},
        {"t": "夏", "head": "岂其嗣世九年而弃命废职，其若先君何",
         "line": "你才九年；你父亲做了四十余年。",
         "quote": "（传）曰：岂其嗣世九年而弃命废职，其若先君何？君必不然。恃此以不恐。",
         "note": "最利的一问，是问他父亲。", "hi": True},
        {"t": "夏", "head": "齐侯乃还",
         "line": "退兵的，是名不是兵。",
         "quote": "（传）齐侯乃还。",
         "note": "他一进兵，就等于认了那句话。", "hi": True},
        {"t": "秋", "head": "夔子不祀祝融与鬻熊……又何祀焉",
         "line": "同一个逻辑，另一个结局。",
         "quote": "（传）夔子不祀祝融与鬻熊，楚人让之，对曰：……吾是以失楚，又何祀焉？",
         "note": "替自己开脱的理，救不了国。", "hi": True},
        {"t": "冬", "head": "凡师能左右之曰以。取穀",
         "line": "借来的兵，记在别人账上。",
         "quote": "（传）公以楚师伐齐，取穀。凡师能左右之曰以。",
         "note": "鲁国没打赢一场仗，却取了一座城。", "hi": True},
    ],
}


def build_svg():
    f = Fig("恃先王之命", "cj089b-shi-xian-wang-zhi-ming")

    f.t(60, 86, "一　三问三答：一场辞令的四层", 10.5, LG, "start")
    a = [("鲁人恐乎", "试探"), ("小人恐矣，君子则否", "分层"),
         ("室如县罄", "亮出你的空"), ("恃先王之命", "唯一的支点")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.4, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　一道墙：四个名字，压住一个人", 10.5, LG, "start")
    b = [("周公、大公", "股肱周室"), ("成王赐盟", "世世无相害"),
         ("齐桓昭旧职", "纠合诸侯"), ("其若先君何", "问他父亲")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.0, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　两个对照：一个被劝退，一个被带走", 10.5, LG, "start")
    c = [("展喜：你不该来", "替对方设限"), ("夔子：我不祭有理", "替自己开脱"),
         ("齐侯乃还", "名逼退了兵"), ("以夔子归", "辞救不了国")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "实力是硬的，名分是软的；软的那个，在硬的不肯用的时候最管用", 7.7, BR, "start")

    f.concl("恃先王之命")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj089a",
                     kicker="CJ089　图一 · 故事图",
                     nav='<a href="../ch/cj088.html">← 上一篇</a>｜<a href="../ch/cj089.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
