#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ228 双图：故事图（HTML·看一个人怎么拿玉）、义理图（SVG·夫礼死生存亡之体）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "定公十五年：看一个人怎么拿玉",
    "sub": "邾隐公来朝 · 子贡观焉 · 邾子执玉高其容仰 · 公受玉卑其容俯 · 二君者皆有死亡焉 · 夫礼死生存亡之体也 · 皆不度心已亡矣 · 嘉事不体何以能久 · 高仰骄也卑俯替也 · 骄近乱替近疾 · 君为主其先亡乎 · 楚灭胡 · 存亡有命事楚何为 · 公薨于高寝 · 赐不幸言而中 · 郑罕达败宋师于老丘 · 姒氏卒不称夫人不赴且不祔 · 葬定公雨不克襄事礼也 · 葬定姒不称小君不成丧也 · 城漆不时告也",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "观", "head": "邾隐公来朝，子贡观焉",
         "line": "朝堂之上，一个学生在看。",
         "quote": "（传）十五年春，邾隐公来朝。子贡观焉。",
         "note": "观。", "hi": True},
        {"t": "观", "head": "邾子执玉高，其容仰",
         "line": "手举得高，脸也仰起。",
         "quote": "（传）邾子执玉高，其容仰。",
         "note": "骄。", "hi": True},
        {"t": "观", "head": "公受玉卑，其容俯",
         "line": "手放得低，脸也低下。",
         "quote": "（传）公受玉卑，其容俯。",
         "note": "替。", "hi": True},
        {"t": "观", "head": "以礼观之，二君皆有死亡",
         "line": "一句断两人，断得极准。",
         "quote": "（传）子贡曰：「以礼观之，二君者，皆有死亡焉。",
         "note": "断。", "hi": True},
        {"t": "观", "head": "夫礼，死生存亡之体也",
         "line": "礼不是仪节，是气数所寄。",
         "quote": "（传）「夫礼，死生存亡之体也。",
         "note": "骨。", "hi": True},
        {"t": "观", "head": "左右周旋，进退俯仰，于是乎取之",
         "line": "一切动作，都从礼里取法。",
         "quote": "（传）「将左右周旋，进退俯仰，于是乎取之。",
         "note": "取。", "hi": True},
        {"t": "观", "head": "朝祀丧戎，于是乎观之",
         "line": "四件事，都能看出人心。",
         "quote": "（传）「朝祀丧戎，于是乎观之。",
         "note": "见。", "hi": True},
        {"t": "观", "head": "皆不度，心已亡矣",
         "line": "外不合度，内已先亡。",
         "quote": "（传）「今正月相朝，而皆不度，心已亡矣。",
         "note": "亡。", "hi": True},
        {"t": "观", "head": "嘉事不体，何以能久",
         "line": "喜事都不成体统，谈何长久。",
         "quote": "（传）「嘉事不体，何以能久？",
         "note": "问。", "hi": True},
        {"t": "观", "head": "高仰，骄也；卑俯，替也",
         "line": "两种脸色，两种衰世。",
         "quote": "（传）「高仰，骄也；卑俯，替也。",
         "note": "相。", "hi": True},
        {"t": "观", "head": "骄近乱，替近疾",
         "line": "骄则召乱，替则致疾。",
         "quote": "（传）「骄近乱，替近疾。",
         "note": "辨。", "hi": True},
        {"t": "观", "head": "君为主，其先亡乎",
         "line": "断得稳，也断得狠。",
         "quote": "（传）「君为主，其先亡乎！」",
         "note": "验。", "hi": True},
        {"t": "胡", "head": "胡子尽俘楚邑之近胡者",
         "line": "乘人之乱，抢人之邑。",
         "quote": "（传）吴之入楚也，胡子尽俘楚邑之近胡者。",
         "note": "贪。", "hi": True},
        {"t": "胡", "head": "存亡有命，事楚何为",
         "line": "把命推给天，把事推给费。",
         "quote": "（传）胡子豹又不事楚，曰：「存亡有命，事楚何为？多取费焉。」",
         "note": "诿。", "hi": True},
        {"t": "胡", "head": "二月，楚灭胡",
         "line": "推给命的人，先弃了事。",
         "quote": "（传）二月，楚灭胡。",
         "note": "灭。", "hi": True},
        {"t": "薨", "head": "夏五月壬申，公薨于高寝",
         "line": "四个月后，预言应了。",
         "quote": "（经）壬申，公薨于高寝。（传）夏五月壬申，公薨。",
         "note": "应。", "hi": True},
        {"t": "薨", "head": "赐不幸言而中",
         "line": "仲尼六字，是责，也是哀。",
         "quote": "（传）仲尼曰：「赐不幸言而中，是使赐多言者也。」",
         "note": "叹。", "hi": True},
        {"t": "余", "head": "郑罕达败宋师于老丘",
         "line": "宋乱未已，郑人乘之。",
         "quote": "（传）郑罕达败宋师于老丘。（经）郑罕达帅师伐宋。",
         "note": "兵。", "hi": True},
        {"t": "余", "head": "齐侯、卫侯次于蘧挐，谋救宋",
         "line": "齐卫欲救，兵未即出。",
         "quote": "（传）齐侯、卫侯次于蘧挐，谋救宋也。",
         "note": "谋。", "hi": True},
        {"t": "丧", "head": "姒氏卒，不称夫人",
         "line": "一字之贬，见礼之坏。",
         "quote": "（传）秋七月壬申，姒氏卒。不称夫人，不赴，且不祔也。",
         "note": "法。", "hi": True},
        {"t": "丧", "head": "葬定公，雨，不克襄事，礼也",
         "line": "一场雨，成了礼的证明。",
         "quote": "（传）葬定公。雨，不克襄事，礼也。",
         "note": "变。", "hi": True},
        {"t": "丧", "head": "戊午，日下昃，乃克葬",
         "line": "第二天傍晚，才算办成。",
         "quote": "（经）丁巳，葬我君定公，雨，不克葬。戊午，日下昃，乃克葬。",
         "note": "成。", "hi": True},
        {"t": "丧", "head": "葬定姒，不称小君",
         "line": "未以夫人之礼成丧。",
         "quote": "（传）葬定姒。不称小君，不成丧也。",
         "note": "缺。", "hi": True},
        {"t": "丧", "head": "滕子来会葬，邾子来奔丧",
         "line": "小国之君，奔走于丧。",
         "quote": "（经）邾子来奔丧。（经）九月，滕子来会葬。",
         "note": "礼。", "hi": True},
        {"t": "余", "head": "鼷鼠食郊牛，牛死，改卜牛",
         "line": "小兽食牛，郊祀失牲。",
         "quote": "（经）鼷鼠食郊牛，牛死，改卜牛。",
         "note": "异。", "hi": True},
        {"t": "余", "head": "八月庚辰朔，日有食之",
         "line": "日食在丧月，史家记之。",
         "quote": "（经）八月庚辰朔，日有食之。",
         "note": "异。", "hi": True},
        {"t": "余", "head": "冬，城漆，不时告也",
         "line": "一城之筑，也记合不合时。",
         "quote": "（传）冬，城漆。书，不时告也。",
         "note": "时。", "hi": True},
    ],
}


def build_svg():
    f = Fig("容与礼", "cj228b-li-wei-ti")

    f.t(60, 86, "一 一块玉，两个姿势", 10.5, LG, "start")
    a = [("邾子执玉高，其容仰", "骄"), ("公受玉卑，其容俯", "替"),
         ("皆不度，心已亡矣", "亡"), ("高仰骄也，卑俯替也", "相"),
         ("骄近乱，替近疾", "辨"), ("君为主，其先亡乎", "验")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 107
        och = (i == 5)
        f.rect(x, 98, 96, 64, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        if i == 3:
            f.t(x + 48, 120, "高仰，骄也", 5.6, INK)
            f.t(x + 48, 136, "卑俯，替也", 5.6, INK)
        else:
            f.t(x + 48, 128, h, 5.6, (OCH if och else INK))
        f.t(x + 48, 150, n, 6.0, (OCH if och else BR))

    f.t(60, 182, "二 礼为之体", 10.5, LG, "start")
    b = [("夫礼，死生存亡之体", "骨"), ("左右周旋进退俯仰取之", "法"),
         ("朝祀丧戎于是乎观之", "观"), ("嘉事不体，何以能久", "问")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 194, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 218, h, 5.6, INK)
        f.t(x + 71, 242, n, 6.0, BR)

    f.t(60, 274, "三 四笔小断（书法见褒贬）", 10.5, LG, "start")
    c = [("存亡有命，事楚何为", "灭胡"), ("姒氏卒不称夫人", "不赴不祔"),
         ("葬定公雨不克襄事", "礼也"), ("城漆书不时告", "时")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        och = (i == 1)
        f.rect(x, 286, 143, 60, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 310, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if och else BR))

    f.rect(60, 360, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 375, "一篇以「礼」为骨：朝礼（执玉之容）、丧礼（不称夫人·不称小君）、葬礼（雨不克襄事）、告礼（城漆不时告），", 5.6, BR, "start")
    f.t(76, 388, "四礼皆见。定公一朝十五年，始以陪臣执国命，终以两君失容而君薨。", 5.6, BR, "start")

    f.concl("夫礼，死生存亡之体也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj228a",
                     kicker="CJ228　图一 · 故事图",
                     nav='<a href="../ch/cj227.html">← 上一篇</a>｜<a href="../ch/cj228.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
