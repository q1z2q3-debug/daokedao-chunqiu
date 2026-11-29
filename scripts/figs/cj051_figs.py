#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ051 双图：故事图（HTML·不肯点灯的人）、义理图（SVG·辞/止/占/验）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十二年：不肯点灯的人",
    "sub": "辞高位、止夜饮；一句卜辞活了两百年",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "陈人杀其大子御寇",
         "line": "陈国之乱，起于储位。",
         "quote": "（传）二十二年，春，陈人杀其大子御寇。",
         "note": "乱不在外，在家内。", "hi": True},
        {"t": "春", "head": "陈公子完与颛孙奔齐",
         "line": "亡公子出奔，一人往齐，一人转鲁。",
         "quote": "（传）陈公子完与颛孙奔齐。颛孙自齐来奔。",
         "note": "羁旅之臣，从此开始。", "hi": True},
        {"t": "春", "head": "齐侯使敬仲为卿",
         "line": "客卿之位，最高的一级。",
         "quote": "（传）齐侯使敬仲为卿。",
         "note": "位高而无根。", "hi": True},
        {"t": "春", "head": "辞：敢辱高位，以速官谤",
         "line": "「羁旅之臣……请以死告」。",
         "quote": "（传）辞曰：「……敢辱高位，以速官谤？请以死告。」",
         "note": "位高于人望，则谤随之。", "hi": True},
        {"t": "春", "head": "《诗》云：岂不欲往，畏我友朋",
         "line": "不是不想做卿，是怕故人看轻。",
         "quote": "（传）《诗》云：「翘翘车乘，招我以弓。岂不欲往，畏我友朋。」",
         "note": "亡命者仅剩的体面。", "hi": True},
        {"t": "春", "head": "使为工正",
         "line": "掌百工之官，位在卿下。",
         "quote": "（传）使为工正。",
         "note": "辞了高位，得了实职。", "hi": True},
        {"t": "夏", "head": "饮桓公酒，乐",
         "line": "主客相得，酒至酣处。",
         "quote": "（传）饮桓公酒，乐。",
         "note": "最易失度的时候到了。", "hi": True},
        {"t": "夏", "head": "公曰：「以火继之」",
         "line": "举火把，续长夜。",
         "quote": "（传）公曰：「以火继之。」",
         "note": "君命不可直拒。", "hi": True},
        {"t": "夏", "head": "辞曰：「臣卜其昼，未卜其夜，不敢」",
         "line": "把「不」说成「没算过」。",
         "quote": "（传）辞曰：「臣卜其昼，未卜其夜，不敢。」",
         "note": "以礼为盾，君不丢面，己不落不是。", "hi": True},
        {"t": "初", "head": "懿氏卜妻：凤皇于飞，和鸣锵锵",
         "line": "五世其昌，并于正卿；八世之后，莫之与京。",
         "quote": "（传）是谓『凤皇于飞，和鸣锵锵。有妫之后，将育于姜。』",
         "note": "诗言其昌。", "hi": True},
        {"t": "初", "head": "周史筮《观》之《否》：观国之光，利用宾于王",
         "line": "不在此，其在异国；非此其身，在其子孙。",
         "quote": "（传）遇《观》之《否》。曰：「是谓『观国之光，利用宾于王』。」",
         "note": "易言其客；光，远而自他有耀者也。", "hi": True},
        {"t": "验", "head": "陈初亡，桓子大于齐；后亡，成子得政",
         "line": "占辞在前，验辞在后，中间近两百年。",
         "quote": "（传）及陈之初亡也，陈桓子始大于齐。其后亡也，成子得政。",
         "note": "一句卜辞，活到田氏代齐。", "hi": True},
    ],
}


def build_svg():
    f = Fig("酒以成礼，不继以淫", "cj051b-jiu-yi-cheng-li")

    f.t(60, 86, "一　辞：位高而无根", 10.5, LG, "start")
    a = [("使为卿", "客卿之尊"), ("辞以官谤", "畏我友朋"), ("为工正", "辞高就实")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 8.2, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　止：兴头上停得住", 10.5, LG, "start")
    b = [("以火继之", "君命续夜"), ("未卜其夜", "以卜为辞"), ("义与仁", "对己守义，对君行仁")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 214, h, 8.2, (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 6.8, (OCH if i == 1 else BR))

    f.t(60, 272, "三　占与验：一诗一易，两百年后应验", 10.5, LG, "start")
    c = [("凤皇于飞，五世其昌", "诗言其昌"), ("观国之光，利用宾于王", "易言其客"),
         ("八世莫与京，成子得政", "验在后世")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, (7.0 if i != 1 else 7.0), (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.8, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "物莫能两大：一族之兴，以一族之衰为土；大族之兴，不在多要，在不肯多要", 8.0, BR, "start")

    f.concl("酒以成礼，不继以淫")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj051a",
                     kicker="CJ051　图一 · 故事图",
                     nav='<a href="../ch/cj050.html">← 上一篇</a>｜<a href="../ch/cj051.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
