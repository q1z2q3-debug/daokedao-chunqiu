#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ059 双图：故事图（HTML·把家产搬出去的人）、义理图（SVG·三条名分）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公三十年：把家产搬出去的人",
    "sub": "一人僭居、一人进谏、一人行诛、一人毁家",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "王命虢公讨樊皮",
         "line": "上年叛王，今年出兵。",
         "quote": "（传）三十年春，王命虢公讨樊皮。",
         "note": "力在虢，名在王。", "hi": True},
        {"t": "夏四月", "head": "虢公入樊",
         "line": "入其邑，不灭其国。",
         "quote": "（传）夏四月丙辰，虢公入樊。",
         "note": "「入」与「灭」有别。", "hi": True},
        {"t": "夏四月", "head": "执樊仲皮，归于京师",
         "line": "执而献王，不自己留下。",
         "quote": "（传）执樊仲皮，归于京师。",
         "note": "去处即定性。", "hi": True},
        {"t": "夏", "head": "楚公子元归自伐郑",
         "line": "前年伐郑的主帅回来了。",
         "quote": "（传）楚公子元归自伐郑。",
         "note": "一笔接上庄二十八年。", "hi": True},
        {"t": "夏", "head": "而处王宫",
         "line": "不住自己家，住进国君的宫。",
         "quote": "（传）而处王宫。",
         "note": "最轻的僭，最难退。", "hi": True},
        {"t": "夏", "head": "斗射师谏，则执而梏之",
         "line": "劝他的人，被戴上手械。",
         "quote": "（传）斗射师谏，则执而梏之。",
         "note": "堵嘴即拆耳。", "hi": True},
        {"t": "秋", "head": "申公斗班杀子元",
         "line": "杀他的，是同族之人。",
         "quote": "（传）秋，申公斗班杀子元。",
         "note": "乱从宗室出。", "hi": True},
        {"t": "秋", "head": "斗谷於菟为令尹",
         "line": "子文受政于国难之际。",
         "quote": "（传）斗谷於菟为令尹。",
         "note": "一乱一治，接在同月。", "hi": True},
        {"t": "秋", "head": "自毁其家",
         "line": "把自家的财物搬出去。",
         "quote": "（传）自毁其家。",
         "note": "权初受而先出私。", "hi": True},
        {"t": "秋", "head": "以纾楚国之难",
         "line": "替国家缓一口气。",
         "quote": "（传）以纾楚国之难。",
         "note": "国最难时，缺的是信。", "hi": True},
        {"t": "冬", "head": "公及齐侯遇于鲁济",
         "line": "齐鲁之君，济水边相见。",
         "quote": "（经）冬，公及齐侯遇于鲁济。",
         "note": "礼从简，谋从重。", "hi": True},
        {"t": "冬", "head": "谋山戎，以其病燕",
         "line": "出兵的理由，写成一个「救」字。",
         "quote": "（传）谋山戎也，以其病燕故也。",
         "note": "攘夷之名自此立。", "hi": True},
    ],
}


def build_svg():
    f = Fig("自毁其家，以纾国难", "cj059b-zi-hui-qi-jia")

    f.t(60, 86, "一　王：力在虢，名在王", 10.5, LG, "start")
    a = [("王命虢公讨樊皮", "名自王出"), ("虢公入樊，执樊仲皮", "入其邑不灭其国"),
         ("归于京师", "执者是虢，归者是王")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.2, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　楚：僭于居，治于散", 10.5, LG, "start")
    b = [("处王宫", "僭之始"), ("梏谏者", "耳之塞"), ("斗班杀子元", "乱从宗室"),
         ("子文为令尹", "治之所出"), ("自毁其家", "先出私")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 126
        f.rect(x, 190, 112, 62, stroke=(OCH if i == 4 else BR),
               fill=("#FBF3EC" if i == 4 else "#FCFAF6"))
        f.t(x + 56, 214, h, 6.9, (OCH if i == 4 else INK))
        f.t(x + 56, 238, n, 6.6, (OCH if i == 4 else BR))

    f.t(60, 272, "三　齐：以「救」正「伐」", 10.5, LG, "start")
    c = [("遇于鲁济", "礼轻谋重"), ("谋山戎：以其病燕", "理由先正"), ("齐人伐山戎", "功成于救")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 308, h, 7.2, INK)
        f.t(x + 98, 332, n, 7.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同一年三处名分：讨叛必归王，居宫即僭君，出兵须有名——名先立，事乃成", 8.0, BR, "start")

    f.concl("自毁其家，以纾国难")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj059a",
                     kicker="CJ059　图一 · 故事图",
                     nav='<a href="../ch/cj058.html">← 上一篇</a>｜<a href="../ch/cj059.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
