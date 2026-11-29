#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ071 双图：故事图（HTML·把国家让出去的人）、义理图（SVG·能以国让）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公八年：把国家让出去的人",
    "sub": "定、驭、致、让：四件事都在处理「位置」",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "盟于洮，会王人与七国",
         "line": "诸侯替天子定一个王位。",
         "quote": "（经）公会王人、齐侯、宋公、卫侯、许男、曹伯、陈世子款，盟于洮。",
         "note": "会王人而盟。", "hi": True},
        {"t": "春", "head": "郑伯乞盟，请服也",
         "line": "同一个意思，低了一格。",
         "quote": "（传）郑伯乞盟，请服也。",
         "note": "上年请，今年乞。", "hi": True},
        {"t": "春", "head": "襄王定位而后发丧",
         "line": "先定王位，再发父丧。",
         "quote": "（传）襄王定位而后发丧。",
         "note": "次序即政治。", "hi": True},
        {"t": "夏", "head": "败狄于采桑，三说并陈",
         "line": "追、止、虑——三种都对，只有一种成事。",
         "quote": "（传）梁由靡曰：狄无耻，从之必大克。里克曰：惧之而已。",
         "note": "胜后怎么办。", "hi": True},
        {"t": "夏", "head": "无速众狄",
         "line": "打怕就行，别把敌人打成联盟。",
         "quote": "（传）里克曰：惧之而已，无速众狄。",
         "note": "知止，是最省的一手。", "hi": True},
        {"t": "夏", "head": "期年狄必至，复期月",
         "line": "一次示弱，一年的账。",
         "quote": "（传）虢射曰：期年，狄必至，示之弱矣。……复期月。",
         "note": "不作为也有成本。", "hi": True},
        {"t": "秋", "head": "禘于大庙，用致夫人",
         "line": "五年大祭，拿来补一件没办好的事。",
         "quote": "（经）秋七月，禘于大庙，用致夫人。",
         "note": "「用」字冷。", "hi": True},
        {"t": "秋", "head": "凡夫人四者皆阙，则弗致也",
         "line": "薨于寝、殡于庙、赴于同、祔于姑。",
         "quote": "（传）凡夫人不薨于寝，不殡于庙，不赴于同，不祔于姑，则弗致也。",
         "note": "门槛不能商量。", "hi": True},
        {"t": "冬", "head": "王人来告丧，难故也",
         "line": "天子之丧，要诸侯来定。",
         "quote": "（传）冬，王人来告丧，难故也，是以缓。",
         "note": "王室之衰，一句见。", "hi": True},
        {"t": "冬", "head": "宋公疾，大子兹父固请",
         "line": "让位的理由，是「长」与「仁」。",
         "quote": "（传）大子兹父固请曰：目夷长，且仁，君其立之。",
         "note": "求让，不是客气。", "hi": True},
        {"t": "冬", "head": "能以国让，仁孰大焉",
         "line": "推辞的第一句，是抬对方。",
         "quote": "（传）子鱼辞，曰：能以国让，仁孰大焉？臣不及也。",
         "note": "让有理由，才不是作态。", "hi": True},
        {"t": "冬", "head": "且又不顺，遂走而退",
         "line": "一抬制度，二抬干净。",
         "quote": "（传）且又不顺。遂走而退。",
         "note": "真正的拒绝，不留余地。", "hi": True},
    ],
}


def build_svg():
    f = Fig("能以国让", "cj071b-neng-yi-guo-rang")

    f.t(60, 86, "一　定：次序即政治", 10.5, LG, "start")
    a = [("盟于洮，谋王室也", "会王人而盟"), ("郑伯乞盟，请服也", "低头一次，安一年"),
         ("定位而后发丧", "先定后办")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 7.0, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　驭：胜后要知止", 10.5, LG, "start")
    b = [("狄无耻，从之必大克", "追到底"), ("惧之而已，无速众狄", "止于此"),
         ("期年狄必至，示之弱矣", "虑其后")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.9, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 272, "三　致与让：门槛不能商量，让要给对人", 10.5, LG, "start")
    c = [("四礼皆阙而禘致之", "大礼补不了小礼"), ("目夷长且仁，君其立之", "让有理由"),
         ("臣不及也／且又不顺", "抬对方，抬制度"), ("遂走而退", "不留余地")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.4, (OCH if i == 0 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 0 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "四件事都处理「位置」：谁配做王、谁配进庙、谁配为君——礼的价值，全在它不打折", 7.6, BR, "start")

    f.concl("能以国让，仁孰大焉")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj071a",
                     kicker="CJ071　图一 · 故事图",
                     nav='<a href="../ch/cj070.html">← 上一篇</a>｜<a href="../ch/cj071.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
