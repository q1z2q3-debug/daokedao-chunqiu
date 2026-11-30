#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ122 双图：故事图（HTML·次日的那一场乐）、义理图（SVG·非礼也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公八年：次日的那一场乐",
    "sub": "一支籥的去留，一场雨的去留",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "白狄及晋平，会晋伐秦",
         "line": "北方的狄与晋讲和，一起去打秦国。",
         "quote": "（传）八年春，白狄及晋平。夏，会晋伐秦。",
         "note": "敌人的敌人。", "hi": False},
        {"t": "夏", "head": "杀诸绛市，六日而苏",
         "line": "秦国的间谍在绛都被杀，六天之后活了。",
         "quote": "（传）晋人获秦谍，杀诸绛市，六日而苏。",
         "note": "史书也记怪事。", "hi": True},
        {"t": "夏", "head": "仲遂卒于垂",
         "line": "老臣走到半路病倒，恰在祭日死去。",
         "quote": "（经）辛巳，有事于大庙。仲遂卒于垂。",
         "note": "丧与祭撞在同一天。", "hi": True},
        {"t": "夏", "head": "犹绎：万入去籥",
         "line": "第二天照旧再祭一场，只是去了一支籥。",
         "quote": "（经）壬午，犹绎。万入去籥。（传）有事于大庙，襄仲卒而绎，非礼也。",
         "note": "减一分声，不算尽一分心。", "hi": True},
        {"t": "夏", "head": "楚灭舒蓼，盟吴越而还",
         "line": "楚王划界到滑水弯，与吴、越结盟。",
         "quote": "（传）楚为众舒叛故，伐舒蓼，灭之。楚子疆之，及滑汭，盟吴、越而还。",
         "note": "吴越第一次入中原史书。", "hi": True},
        {"t": "秋", "head": "日有食之，既",
         "line": "七月甲子，太阳整个暗下去。",
         "quote": "（经）秋七月甲子，日有食之，既。",
         "note": "一字「既」。", "hi": False},
        {"t": "秋", "head": "废胥克，使赵朔佐下军",
         "line": "患病的大夫被废，赵盾的儿子接了上来。",
         "quote": "（传）晋胥克有蛊疾，郤缺为政。秋，废胥克，使赵朔佐下军。",
         "note": "一国的秩序，从换人开始。", "hi": True},
        {"t": "冬", "head": "雨，不克葬",
         "line": "母亲要下葬，天却下起大雨。",
         "quote": "（经）冬十月己丑，葬我小君敬嬴。雨，不克葬。（传）雨，不克葬，礼也。",
         "note": "停一天，是礼。", "hi": True},
        {"t": "冬", "head": "卜葬，先远日，辟不怀也",
         "line": "选日子先挑远日，是怕人不念死者。",
         "quote": "（传）礼，卜葬，先远日，辟不怀也。",
         "note": "礼的深处，原是情。", "hi": True},
        {"t": "冬", "head": "旱，无麻，始用葛茀",
         "line": "天旱没有麻，第一次改用葛做引棺绳。",
         "quote": "（传）冬，葬敬嬴。旱，无麻，始用葛茀。",
         "note": "物可变，敬不可减。", "hi": False},
        {"t": "冬", "head": "城平阳，书，时也",
         "line": "修城而书，因其不碍农时。",
         "quote": "（传）城平阳，书，时也。",
         "note": "工不夺农时。", "hi": False},
        {"t": "冬", "head": "陈及晋平，楚师伐陈",
         "line": "陈与晋讲和，楚就来打，订个和又走。",
         "quote": "（传）陈及晋平。楚师伐陈，取成而还。",
         "note": "两头拜的小国。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一失一得：礼在次日的声与雨里", "cj122b-fei-li-ye")

    f.t(60, 86, "一　绎：丧而作乐", 10.5, LG, "start")
    a = [("仲遂卒于垂", "祭日之丧"), ("壬午，犹绎", "次日再祭"),
         ("万入去籥", "减声存舞"), ("非礼也", "失礼之断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.2, (OCH if i == 3 else BR))

    f.t(60, 178, "二　葬：雨与远日", 10.5, LG, "start")
    b = [("雨，不克葬", "停一日"), ("日中而克葬", "礼也"),
         ("卜葬先远日", "留怀念"), ("辟不怀也", "礼之深处是情")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.0, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　疆：南方的地图与晋之换人", 10.5, LG, "start")
    c = [("灭舒蓼，疆及滑汭", "楚画南疆"), ("盟吴、越而还", "吴越登场"),
         ("废胥克，赵朔进", "晋之换人"), ("城平阳，书时", "不夺农时")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.4, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：晋获秦谍杀于绛市六日而苏；秋七月日有食之既；旱无麻始用葛茀；陈及晋平而楚师伐陈取成", 6.4, BR, "start")

    f.concl("非礼也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj122a",
                     kicker="CJ122　图一 · 故事图",
                     nav='<a href="../ch/cj121.html">← 上一篇</a>｜<a href="../ch/cj122.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
