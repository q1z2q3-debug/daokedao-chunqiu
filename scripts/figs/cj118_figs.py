#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ118 双图：故事图（HTML·一根会动的手指）、义理图（SVG·仁而不武）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公四年：一根会动的手指",
    "sub": "一碗鳖羹、两只箭、一个老虎喂奶的孩子",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "以乱平乱，何治之有",
         "line": "替莒、郯调停不成，索性出兵取向。",
         "quote": "（传）公及齐侯平莒及郯，莒人不肯。公伐莒，取向，非礼也。……以乱平乱，何治之有？",
         "note": "手段即目的。", "hi": True},
        {"t": "春", "head": "楚人献鼋于郑灵公",
         "line": "一只大鳖进了郑国的宫。",
         "quote": "（传）楚人献鼋于郑灵公。公子宋与子家将见。",
         "note": "祸从口入。", "hi": False},
        {"t": "春", "head": "子公之食指动",
         "line": "手指自己跳起来，他笑了。",
         "quote": "（传）子公之食指动，以示子家，曰：「他日我如此，必尝异味。」",
         "note": "小兆。", "hi": True},
        {"t": "春", "head": "召子公而弗与",
         "line": "分鳖羹时，国君偏漏了他一个。",
         "quote": "（传）及食大夫鼋，召子公而弗与也。",
         "note": "一口之漏。", "hi": True},
        {"t": "春", "head": "染指于鼎，尝之而出",
         "line": "他把手指伸进鼎里，蘸了，尝了，走了。",
         "quote": "（传）子公怒，染指于鼎，尝之而出。公怒，欲杀子公。",
         "note": "「染指」二字之始。", "hi": True},
        {"t": "夏", "head": "畜老，犹惮杀之",
         "line": "子家不肯，说养头牲畜都不忍杀。",
         "quote": "（传）子家曰：「畜老，犹惮杀之，而况君乎？」",
         "note": "仁。", "hi": True},
        {"t": "夏", "head": "反谮子家，惧而从之",
         "line": "子公反告一状，子家怕了，跟了他。",
         "quote": "（传）反谮子家，子家惧而从之。夏，弑灵公。",
         "note": "仁而无断。", "hi": True},
        {"t": "夏", "head": "书曰公子归生弑其君夷",
         "line": "史书写的是子家——「权不足也」。",
         "quote": "（传）君子曰：「仁而不武，无能达也。」凡弑君，称君，君无道也；称臣，臣之罪也。",
         "note": "一笔双责。", "hi": True},
        {"t": "夏", "head": "若将亡之，则亦皆亡",
         "line": "立襄公，子良不肯独留，穆氏皆存为大夫。",
         "quote": "（传）子良不可，曰：「穆氏宜存，则固愿也。若将亡之，则亦皆亡，去疾何为？」",
         "note": "存族之义。", "hi": True},
        {"t": "秋", "head": "狼子野心，其可畜乎",
         "line": "子文看侄儿的脸与声音，劝弟弟杀掉他。",
         "quote": "（传）子文曰：「是子也，熊虎之状，而豺狼之声，弗杀，必灭若敖氏矣。谚曰：『狼子野心。』」",
         "note": "谶。", "hi": True},
        {"t": "秋", "head": "皋浒：尽于是矣",
         "line": "两箭穿车，楚王一句话让全军稳住。",
         "quote": "（传）王使巡师曰：「吾先君文王克息，获三矢焉。伯棼窃其二，尽于是矣。」鼓而进之，遂灭若敖氏。",
         "note": "辞胜于箭。", "hi": True},
        {"t": "冬", "head": "君，天也，天可逃乎",
         "line": "子文之孙归国复命，自拘请罪，王改其名曰「生」。",
         "quote": "（传）箴尹曰：「弃君之命，独谁受之？君，天也，天可逃乎？」遂归，复命而自拘于司败。……改命曰生。",
         "note": "被弃者救了一族。", "hi": True},
    ],
}


def build_svg():
    f = Fig("不忍与祸起：一年之内的三件事", "cj118b-ren-er-bu-wu")

    f.t(60, 86, "一　平：以礼不以乱", 10.5, LG, "start")
    a = [("平莒及郯", "莒人不肯"), ("伐莒取向", "非礼之举"),
         ("以乱平乱", "何治之有"), ("无治", "何以行礼")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.2, BR)

    f.t(60, 178, "二　郑：一指与一鼎", 10.5, LG, "start")
    b = [("食指自动", "必尝异味"), ("染指于鼎", "尝之而出"),
         ("书归生名", "权不足也"), ("仁而不武", "无能达也")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 5.6, (OCH if i == 3 else BR))

    f.t(60, 272, "三　楚：一谶与一族", 10.5, LG, "start")
    c = [("狼子野心", "其可畜乎"), ("圄伯嬴而杀", "处烝野攻王"),
         ("皋浒两箭", "尽于是矣"), ("灭若敖氏", "改命曰生")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 5.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：秦伯稻卒；赤狄侵齐；公如齐、至自齐；郑立襄公而穆氏皆为大夫；冬楚子伐郑，郑未服", 6.6, BR, "start")

    f.concl("仁而不武")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj118a",
                     kicker="CJ118　图一 · 故事图",
                     nav='<a href="../ch/cj117.html">← 上一篇</a>｜<a href="../ch/cj118.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
