#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ136 双图：故事图（HTML·一次不恭敬的见面）、义理图（SVG·敬之敬之）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公四年：一次不恭敬的见面",
    "sub": "晋侯不敬 · 命在诸侯 · 两块田的官司",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "通嗣君，归叔姬",
         "line": "宋国派华元来聘，为新君通好；杞伯来朝，为休弃叔姬之事。",
         "quote": "（传）四年春，宋华元来聘，通嗣君也。杞伯来朝，归叔姬故也。",
         "note": "一聘一朝。", "hi": False},
        {"t": "夏", "head": "晋侯见公，不敬",
         "line": "鲁公至晋朝见，晋景公礼数不周。史只记三个字。",
         "quote": "（传）夏，公如晋，晋侯见公，不敬。",
         "note": "失礼。", "hi": True},
        {"t": "夏", "head": "晋侯必不免",
         "line": "季文子当场下断：这个人将来逃不过。",
         "quote": "（传）季文子曰：「晋侯必不免。」",
         "note": "断人。", "hi": True},
        {"t": "夏", "head": "敬之敬之，命不易哉",
         "line": "他引《周颂》作据：天理昭显，保命不易。",
         "quote": "（传）《诗》曰：『敬之敬之，天惟显思，命不易哉！』",
         "note": "立据。", "hi": True},
        {"t": "夏", "head": "晋侯之命在诸侯矣",
         "line": "霸主的命不在兵，在诸侯肯不肯听。",
         "quote": "（传）夫晋侯之命在诸侯矣，可不敬乎？",
         "note": "霸之实。", "hi": True},
        {"t": "秋", "head": "欲求成于楚而叛晋",
         "line": "鲁公回国，气还没消，想改投楚国。",
         "quote": "（传）秋，公至自晋，欲求成于楚而叛晋。",
         "note": "转向。", "hi": False},
        {"t": "秋", "head": "国大、臣睦、迩于我、诸侯听",
         "line": "季文子摆四条可验的事实：还不能翻脸。",
         "quote": "（传）季文子曰：「不可。晋虽无道，未可叛也。国大臣睦，而迩于我，诸侯听焉，未可以贰。」",
         "note": "四笔账。", "hi": True},
        {"t": "秋", "head": "非我族类，其心必异",
         "line": "引史佚之志：异姓大国之爱我，必有所取。",
         "quote": "（传）史佚之志有之，曰：『非我族类，其心必异。』楚虽大，非吾族也，其肯字我乎？",
         "note": "宗法之实。", "hi": True},
        {"t": "冬", "head": "公乃止",
         "line": "鲁公作罢。一次转向，被一次算账拦住。",
         "quote": "（传）公乃止。",
         "note": "谏行。", "hi": False},
        {"t": "冬", "head": "疆许田，败诸展陂",
         "line": "郑公孙申去划许田边界，许人在展陂把他打了。",
         "quote": "（传）冬十一月，郑公孙申帅师疆许田，许人败诸展陂。",
         "note": "争界。", "hi": False},
        {"t": "冬", "head": "取鉏任、泠敦之田",
         "line": "郑伯亲伐许，夺了两处田；晋栾书救许伐郑，取汜、祭。",
         "quote": "（传）郑伯伐许，取鉏任、泠敦之田。晋栾书将中军……以救许伐郑，取汜、祭。",
         "note": "大国入场。", "hi": False},
        {"t": "冬", "head": "侧不足以知二国之成",
         "line": "郑许二君到楚营互告，子反不敢判：请去见我君。",
         "quote": "（传）子反不能决也，曰：「君若辱在寡君……不然，侧不足以知二国之成。」",
         "note": "强国有界。", "hi": True},
        {"t": "冬", "head": "晋赵婴通于赵庄姬",
         "line": "十一个字，无评论；赵氏之祸的引线在此。",
         "quote": "（传）晋赵婴通于赵庄姬。",
         "note": "埋线。", "hi": True},
    ],
}


def build_svg():
    f = Fig("敬·命·族：一个霸主的三条底线", "cj136b-jing-zhi-jing-zhi")

    f.t(60, 86, "一　不敬：两个字断一个人", 10.5, LG, "start")
    a = [("晋侯见公不敬", "失礼"), ("晋侯必不免", "断人"),
         ("命不易哉", "立据"), ("命在诸侯", "霸之实")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　叛晋：四笔可验的账", 10.5, LG, "start")
    b = [("国大", "实力"), ("臣睦", "内治"),
         ("迩于我", "地近"), ("诸侯听焉", "号令")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.0, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　族与讼：交出去的东西", 10.5, LG, "start")
    c = [("非我族类其心必异", "异姓无深交"), ("其肯字我乎", "问句即断"),
         ("郑许讼于楚", "上他堂"), ("侧不能知二国之成", "强国有界")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.6, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：宋华元来聘通嗣君；杞伯来朝为归叔姬；四月臧孙许卒；冬城郓；公孙申疆许田而败于展陂；郑取鉏任泠敦之田；栾书救许伐郑取汜祭；末句「晋赵婴通于赵庄姬」为赵氏之祸埋线", 5.6, BR, "start")

    f.concl("敬之敬之")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj136a",
                     kicker="CJ136　图一 · 故事图",
                     nav='<a href="../ch/cj135.html">← 上一篇</a>｜<a href="../ch/cj136.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
