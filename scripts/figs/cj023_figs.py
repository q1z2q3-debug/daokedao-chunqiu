#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ023 双图：故事图（HTML·屡盟与三数）、义理图（SVG·盟废与数明）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公十二年：屡盟与三数",
    "sub": "曲池一盟而平，宋三会而战；楚以三十樵夫得一城下之盟",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "春正月：无事书月",
         "line": "经于春首书月，本年无事。",
         "quote": "十有二年春正月。",
         "note": "宁书空月，不删时次——经的骨架不因无事而断。"},
        {"t": "夏", "head": "曲池之盟：平杞、莒也",
         "line": "鲁与杞侯、莒子在曲池结盟。传只四字解之：使杞、莒讲和。",
         "quote": "十二年夏，盟于曲池，平杞、莒也。",
         "note": "不铺陈、不称功，因为二国之间本无非要打的账，缺的只是一个台阶。"},
        {"t": "秋", "head": "句渎之丘：与宋首盟，而「宋成未可知」",
         "line": "桓公想使宋、郑讲和，与宋公在句渎之丘结盟。传立刻插一句：宋国的和议能不能站住，还不知道。",
         "quote": "公欲平宋、郑。秋，公及宋公盟于句渎之丘。宋成未可知也，故又会于虚。",
         "note": "第一会之后，传就写了怀疑。这不是记盟，是记试探。", "hi": True},
        {"t": "冬", "head": "虚、龟两会：三次试探，一次不成",
         "line": "因为在虚相会之后仍无成，冬天又在龟地相会。",
         "quote": "冬，又会于龟。",
         "note": "每次往前一步，每次都不成立。会次越多，越说明信不足。"},
        {"t": "冬", "head": "宋公辞平：一旦辞，盟就只剩纸",
         "line": "宋公拒绝讲和。鲁于是与郑伯盟于武父，率师伐宋，战于宋地。传断一句：宋无信也。",
         "quote": "宋公辞平，故与郑伯盟于武父。遂帅师而伐宋，战焉，宋无信也。",
         "note": "「辞」字上年改笔，本年毁盟——同一个字，两种用法。", "hi": True},
        {"t": "冬", "head": "君子曰：苟信不继，盟无益也",
         "line": "君子说：信用接不上，结盟也没有用。《诗》云「君子屡盟，乱是用长」。",
         "quote": "君子曰：「苟信不继，盟无益也。《诗》云：『君子屡盟，乱是用长。』无信也。」",
         "note": "盟是信的凭证，不是信的替代。签得越多，越显得没有。", "hi": True},
        {"t": "夏", "head": "楚伐绞：绞小而轻，轻则寡谋",
         "line": "楚攻绞，驻军南门。莫敖屈瑕判断：绞国小、人心轻浮，轻浮就少谋。",
         "quote": "楚伐绞，军其南门。莫敖屈瑕曰：「绞小而轻，轻则寡谋。」",
         "note": "三步：判断、推断、用策。最短的一条兵法。", "hi": True},
        {"t": "夏", "head": "无扞采樵者以诱之：绞人获三十人",
         "line": "屈瑕请不派兵护卫打柴的人，以此引诱绞人。绞人果然俘获三十人。",
         "quote": "「请无扞采樵者以诱之。」从之。绞人获三十人。",
         "note": "他不打城、不加兵，只把「便宜」摆到对方门口。", "hi": True},
        {"t": "夏", "head": "明日争出：楚坐北门，覆诸山下，为城下之盟",
         "line": "第二天，绞人争着出城，把楚国的役徒赶进山里。楚人据守北门，又在山下设伏，大败绞军，逼其立城下之盟而还。",
         "quote": "明日，绞人争出，驱楚役徒于山中。楚人坐其北门而覆诸山下，大败之，为城下之盟而还。",
         "note": "不是被诱，是抢着被诱。三十个役徒既是饵，也是代价。", "hi": True},
        {"t": "夏", "head": "罗使伯嘉谍之，三巡，数之",
         "line": "伐绞之役，楚师分渡彭水。罗人打算袭击，派伯嘉侦察——走了三遍，数清了楚军数目。",
         "quote": "使伯嘉谍之，三巡，数之。",
         "note": "全传最细的一笔。今年数得清的人，明年打得准。", "hi": True},
    ],
}


def build_svg():
    f = Fig("屡盟与三数：桓公十二年", "cj023b-lv-meng-yu-san-shu")

    f.t(60, 96, "一　鲁宋：三会而战", 10.5, LG, "start")
    f.t(400, 96, "二　楚绞：以饵取盟", 10.5, LG, "start")

    f.rect(60, 108, 300, 158, stroke=BR, fill="#FCFAF6")
    for i, s in enumerate(["① 句渎之丘：与宋首盟",
                           "② 虚　再会：宋成未可知",
                           "③ 龟　三会：仍无成"]):
        f.t(76, 134 + i * 26, s, 9, BR, "start")
    f.rect(76, 192, 268, 30, stroke=OCH, fill="#FBF3EC")
    f.t(92, 212, "④ 宋公辞平——三会之后，一句话废之", 9, OCH, "start")
    f.t(76, 252, "⑤ 与郑盟于武父；伐宋，战于宋", 9, BR, "start")

    f.rect(400, 108, 300, 150, stroke=BR, fill="#FCFAF6")
    for i, s in enumerate(["绞小而轻，轻则寡谋——三字之断",
                           "无扞采樵者——把便宜摆在门口",
                           "绞获三十人；明日争出，驱役徒入山",
                           "楚坐北门，覆诸山下，大败之",
                           "为城下之盟而还"]):
        f.t(416, 132 + i * 25, s, 9, OCH if i == 4 else BR, "start")

    f.t(60, 282, "三　两笔眼：诗与数", 10.5, LG, "start")
    f.rect(60, 294, 300, 82, stroke=BR, fill="#FCFAF6")
    f.t(76, 318, "君子曰：苟信不继，盟无益也", 9, INK, "start")
    f.t(76, 340, "诗云：君子屡盟，乱是用长", 9, BR, "start")
    f.t(76, 362, "盟是凭证，不是替代", 8.5, OCH, "start")

    f.rect(400, 294, 300, 82, stroke=BR, fill="#FCFAF6")
    f.t(416, 318, "罗使伯嘉谍之：三巡，数之", 9, INK, "start")
    f.t(416, 340, "数，是打的前提", 9, BR, "start")
    f.t(416, 362, "今年数得清，明年打得准", 8.5, OCH, "start")

    f.t(60, 402, "同一年：曲池一盟而平（有势），宋三会而战（无信）——盟之成废，不在礼数，在信", 9, BR, "start")

    f.concl("信不继则盟废，数不明则敌盲")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj023a",
                     kicker="CJ023　图一 · 故事图",
                     nav='<a href="../ch/cj022.html">← 上一篇</a>｜<a href="../ch/cj023.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
