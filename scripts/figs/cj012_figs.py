#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ012 双图：故事图（HTML·一个「假」字的诞生）、义理图（SVG·假与即位）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公元年：一个「假」字的诞生",
    "sub": "一桩田产交易，先配一块玉，再配一个字",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春王正月", "head": "公即位：经书四个字",
         "line": "上年十一月，羽父使贼弑隐公于寪氏。本年春，经书「元年春王正月，公即位」——弑兄者得即位之文。",
         "quote": "元年春王正月，公即位。",
         "note": "对照：隐公摄位十一年，经一次也未书「即位」。位的公章，礼只管盖，不管来路。", "hi": True},
        {"t": "春", "head": "修好于郑：坐稳位子，先认邻居",
         "line": "即位第一件事不是告庙颁政，是与郑国修好。位来得不正，就要外面先认。",
         "quote": "元年春，公即位，修好于郑。",
         "note": "新君要用旧账，证明自己是旧君的继承人。"},
        {"t": "春", "head": "郑人来催旧账：请复祀周公，卒易祊田",
         "line": "隐公八年郑以祊归鲁而鲁未以许田归郑，此账悬了三年。郑人来催，公一句「许之」，把前朝承诺原封接下。",
         "quote": "郑人请复祀周公，卒易祊田，公许之。",
         "note": "卒易：终于完成交换。一件事拖了三年，等到换了一个君，才办成。"},
        {"t": "三月", "head": "会于垂。郑伯以璧假许田",
         "line": "郑伯拿着一块璧来「借」许田。经不书「易」，书「假」——一桩永久交换，被一个字改成临时借用。",
         "quote": "三月，公会郑伯于垂，郑伯以璧假许田。",
         "note": "璧不是价钱，是礼的形状。人做不该做的事，先给它配一件礼器。", "hi": True},
        {"t": "四月丁未", "head": "盟于越：结祊成也",
         "line": "为把交易敲定而盟。盟辞以国祚为质：有背盟者，不得享国。",
         "quote": "夏四月丁未，公及郑伯盟于越，结祊成也。盟曰：「渝盟无享国。」",
         "note": "越是怕人反悔的盟，越说明换的是本不该换的东西。"},
        {"t": "秋", "head": "大水：凡平原出水为大水",
         "line": "本年秋，平地出水。传只释其例，不论天道。",
         "quote": "秋，大水。凡平原出水为大水。",
         "note": "释例之文，非记事。灾异与人事的对应，存而不论。"},
        {"t": "冬", "head": "郑伯拜盟：礼的最后一层包装",
         "line": "郑伯来拜谢这次盟约。田既得，且来谢一次，把交易彻底说成礼往。",
         "quote": "冬，郑伯拜盟。",
         "note": "得利的一方来道谢，是最省钱的一次洗白。"},
        {"t": "年末", "head": "宋华父督目逆而送之：一句闲笔，一条引信",
         "line": "宋华父督在路上见孔父之妻，目迎目送，曰「美而艳」。与鲁郑之事全无关系。",
         "quote": "宋华父督见孔父之妻于路，目逆而送之，曰：「美而艳。」",
         "note": "明年即弑殇公之祸。《左传》把引信埋在最不像引信的地方。", "hi": True},
    ],
}


def build_svg():
    f = Fig("假与即位：两个字的粉饰", "cj012b-jia-yu-ji-wei")

    # 一、实与名
    f.t(60, 100, "一　实与名：一场永久对换，被一个字改成临时借用", 10.5, LG, "start")
    f.rect(60, 112, 600, 100, stroke=BR, fill="#FCFAF6")
    f.t(76, 140, "实　祊田 ↔ 许田", 13, INK, "start")
    f.t(76, 161, "田过去了，永不再回——本当写作「易」", 9.5, BR, "start")
    f.line(76, 175, 644, 175, BR, 0.5)
    f.t(76, 196, "名　以璧假许田", 13, OCH, "start")
    f.t(300, 196, "璧加其上，说成「借」——写作「假」", 9.5, BR, "start")

    # 二、即位
    f.t(60, 246, "二　即位：位可书，德不书", 10.5, LG, "start")
    f.rect(60, 258, 288, 66, stroke=BR, fill="#FCFAF6")
    f.t(204, 284, "隐公元年　不书即位", 12.5, INK, "middle")
    f.t(204, 307, "让国摄位，无即位之文", 9.5, BR, "middle")
    f.rect(372, 258, 288, 66, stroke=OCH, fill="#FBF3EC")
    f.t(516, 284, "桓公元年　书即位", 12.5, OCH, "middle")
    f.t(516, 307, "弑兄据位，有即位之文", 9.5, BR, "middle")
    f.t(60, 348, "同一句式，一字有无——书法给对称，判断要自己下", 10, LG, "start")

    # 三、璧
    f.t(60, 378, "三　璧：礼之形，价之掩", 10.5, LG, "start")
    f.t(60, 400, "礼可为约束，亦可为包装；包装越精美，被包装的东西越经不起打开", 9.5, BR, "start")

    f.concl("假得了字，假不了事")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj012a",
                     kicker="CJ012　图一 · 故事图",
                     nav='<a href="../ch/cj011.html">← 上一篇</a>｜<a href="../ch/cj012.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
