#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ075 双图：故事图（HTML·推掉一级的人）、义理图（SVG·让不忘其上）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十二年：推掉一级的人",
    "sub": "恃者亡，让者存",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "诸侯城卫楚丘之郛",
         "line": "卫国要立，大家出力。",
         "quote": "（传）十二年春，诸侯城卫楚丘之郛，惧狄难也。",
         "note": "霸权的实际形态：分摊。", "hi": True},
        {"t": "春", "head": "黄人恃诸侯之睦于齐，不共楚职",
         "line": "靠的不是自己，是别人的关系。",
         "quote": "（传）黄人恃诸侯之睦于齐也，不共楚职。",
         "note": "靠别人的关系活，关系一改命就改。", "hi": True},
        {"t": "春", "head": "自郢及我九百里，焉能害我",
         "line": "他算距离，不算实力。",
         "quote": "（传）曰：自郢及我九百里，焉能害我？",
         "note": "亡国的标准遗言。", "hi": True},
        {"t": "夏", "head": "夏，楚灭黄",
         "line": "九百里，对一支军队只是几天。",
         "quote": "（经）夏，楚人灭黄。",
         "note": "账，说来就来。", "hi": True},
        {"t": "夏", "head": "王以戎难故，讨王子带",
         "line": "上年召戎入王城，此年算账。",
         "quote": "（传）王以戎难故，讨王子带。",
         "note": "亲者之乱，也要收尾。", "hi": True},
        {"t": "秋", "head": "王子带奔齐",
         "line": "乱臣也知道找谁。",
         "quote": "（传）秋，王子带奔齐。",
         "note": "他投的是霸主。", "hi": True},
        {"t": "冬", "head": "管夷吾平戎于王，隰朋平戎于晋",
         "line": "同一个人的手，抚平两处火。",
         "quote": "（传）齐侯使管夷吾平戎于王，使隰朋平戎于晋。",
         "note": "功劳在这里。", "hi": True},
        {"t": "冬", "head": "王以上卿之礼飨管仲",
         "line": "天子拿最高的礼待一个臣。",
         "quote": "（传）王以上卿之礼飨管仲。",
         "note": "赏的是齐国的功。", "hi": True},
        {"t": "冬", "head": "臣，贱有司也；有二守国、高在",
         "line": "他辞的不是礼，是位。",
         "quote": "（传）管仲辞曰：臣，贱有司也，有天子之二守国、高在。",
         "note": "替制度守门。", "hi": True},
        {"t": "冬", "head": "若节春秋来承王命，何以礼焉",
         "line": "我受了这级，那两位怎么办？",
         "quote": "（传）陪臣敢辞。",
         "note": "全书最好的推辞。", "hi": True},
        {"t": "冬", "head": "王曰：嘉乃勋，应乃懿德，无逆朕命",
         "line": "天子也要讲方法。",
         "quote": "（传）往践乃职，无逆朕命。",
         "note": "先抬，再请。", "hi": True},
        {"t": "冬", "head": "管仲受下卿之礼而还；让不忘其上",
         "line": "全辞是矫，全受是贪。",
         "quote": "（传）管仲受下卿之礼而还。君子曰：管氏之世祀也宜哉！让不忘其上。",
         "note": "让一次，换一族之祀。", "hi": True},
    ],
}


def build_svg():
    f = Fig("让不忘其上", "cj075b-rang-bu-wang-qi-shang")

    f.t(60, 86, "一　恃：算距离，不算实力", 10.5, LG, "start")
    a = [("恃诸侯之睦于齐", "靠别人的关系"), ("自郢及我九百里", "算的是路"),
         ("焉能害我", "亡国遗言")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.0, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　讨：亲者之乱也要收尾", 10.5, LG, "start")
    b = [("诸侯城卫楚丘之郛", "分摊不是命令"), ("王讨王子带，带奔齐", "乱臣找霸主"),
         ("管仲平戎于王，隰朋平戎于晋", "一手抚两火")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 214, h, (6.4 if i == 2 else 6.9), INK)
        f.t(x + 98, 238, n, 7.0, BR)

    f.t(60, 272, "三　让：不是谦，是守位", 10.5, LG, "start")
    c = [("上卿之礼／贱有司也", "先把自己放低"), ("有二守国、高在", "辞的是位"),
         ("何以礼焉／陪臣敢辞", "身份说准"), ("受下卿之礼而还", "辞一级，受一级")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "黄以恃亡，管仲以让存：恃与让，一死一生；让一次，换一族之祀", 7.7, BR, "start")

    f.concl("让不忘其上")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj075a",
                     kicker="CJ075　图一 · 故事图",
                     nav='<a href="../ch/cj074.html">← 上一篇</a>｜<a href="../ch/cj075.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
