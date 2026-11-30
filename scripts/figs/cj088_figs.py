#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ088 双图：故事图（HTML·三天的粮）、义理图（SVG·信国之宝也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十五年：三天的粮",
    "sub": "退三十里，比围三十天更快",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "二礼从国子巡城，掖以赴外，杀之",
         "line": "两个做官的兄弟，架着守臣出了城。",
         "quote": "（传）卫人伐邢，二礼从国子巡城，掖以赴外，杀之。",
         "note": "卖主的第一步，是先进入他的身边。", "hi": True},
        {"t": "春", "head": "同姓也，故名。礼至为铭曰：莫余敢止",
         "line": "灭了同姓之国，还把卖主刻成武功。",
         "quote": "（传）卫侯燬灭邢，同姓也，故名。礼至为铭曰：余掖杀国子，莫余敢止。",
         "note": "《春秋》书其名，是给这件事定性。", "hi": True},
        {"t": "春", "head": "秦伯师于河上，将纳王",
         "line": "秦国先动手，晋国后发。",
         "quote": "（传）秦伯师于河上，将纳王。",
         "note": "机不可失，失则让人先。", "hi": True},
        {"t": "春", "head": "求诸侯，莫如勤王",
         "line": "名与利，这次同路。",
         "quote": "（传）狐偃言于晋侯曰：求诸侯，莫如勤王。诸侯信之，且大义也。",
         "note": "最实用的一句政治学。", "hi": True},
        {"t": "春", "head": "遇黄帝战于阪泉之兆。公曰：吾不堪也",
         "line": "谋士把「不敢当」解成「当得起」。",
         "quote": "（传）卜偃曰：吉，遇黄帝战于阪泉之兆。公曰：吾不堪也。对曰：周礼未改，今之王，古之帝也。",
         "note": "先定策，再卜筮。", "hi": True},
        {"t": "春", "head": "辞秦师而下。右师围温，左师逆王",
         "line": "辞退秦军，独任其事。",
         "quote": "（传）晋侯辞秦师而下……右师围温，左师逆王。",
         "note": "功成而不与人分。", "hi": True},
        {"t": "夏", "head": "请隧，弗许：未有代德而有二王",
         "line": "野心第一次露头，被一句典章挡回。",
         "quote": "（传）请隧，弗许，曰：王章也。未有代德而有二王，亦叔父之所恶也。",
         "note": "赏地不赏礼，这是分寸。", "hi": True},
        {"t": "夏", "head": "德以柔中国，刑以威四夷",
         "line": "苍葛一句话，围城的理由就站不住。",
         "quote": "（传）苍葛呼曰：……此谁非王之亲姻，其俘之也！乃出其民。",
         "note": "你围的是天子的亲戚。", "hi": True},
        {"t": "秋", "head": "坎血加书，伪与子仪、子边盟者",
         "line": "伪造一场盟誓，拿下一座城。",
         "quote": "（传）宵，坎血加书，伪与子仪、子边盟者。商密人惧……乃降秦师。",
         "note": "不战而屈人之兵。", "hi": True},
        {"t": "冬", "head": "命三日之粮。原不降，命去之",
         "line": "给自己上了发条。",
         "quote": "（传）晋侯围原，命三日之粮。原不降，命去之。",
         "note": "说到就撤，这条规矩比城墙硬。", "hi": True},
        {"t": "冬", "head": "军吏曰：请待之。公曰：信，国之宝也",
         "line": "探子说城要降了，他还是撤。",
         "quote": "（传）公曰：信，国之宝也，民之所庇也。得原失信，何以庇之？所亡滋多。",
         "note": "算的是本金，不是利息。", "hi": True},
        {"t": "冬", "head": "退一舍而原降",
         "line": "三十里，换来一座城。",
         "quote": "（传）退一舍而原降。迁原伯贯于冀。赵衰为原大夫。",
         "note": "你一守信，对方就服。", "hi": True},
    ],
}


def build_svg():
    f = Fig("信，国之宝也", "cj088b-xin-guo-zhi-bao")

    f.t(60, 86, "一　得名：勤王是名与利同路的一步", 10.5, LG, "start")
    a = [("秦师于河上", "秦先动手"), ("求诸侯，莫如勤王", "名与利同路"),
         ("辞秦师而下", "功不与人分"), ("请隧，弗许", "赏地不赏礼")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 1 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 1 else BR))

    f.t(60, 178, "二　两笔账：一笔记名，一笔记信", 10.5, LG, "start")
    b = [("同姓也，故名", "亲亲的底线"), ("坎血加书", "诈用于敌"),
         ("命三日之粮", "自设期限"), ("得原失信", "算本金")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　一舍：守诺的代价与回报", 10.5, LG, "start")
    c = [("民之所庇也", "信是遮身的东西"), ("何以庇之", "反问即结账"),
         ("命去之", "说到就撤"), ("退一舍而原降", "信比兵快")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "本年晋国拿了两样东西：天子的地，与诸侯的信；后者才是称霸的本钱", 7.7, BR, "start")

    f.concl("信，国之宝也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj088a",
                     kicker="CJ088　图一 · 故事图",
                     nav='<a href="../ch/cj087.html">← 上一篇</a>｜<a href="../ch/cj088.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
