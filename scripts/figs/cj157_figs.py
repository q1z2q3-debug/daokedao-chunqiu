#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ157 双图：故事图（HTML·早了一步，晚了一步）、义理图（SVG·过而不悛）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公七年：早了一步，晚了一步",
    "sub": "过而不悛，亡之本也 · 参和为仁",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "郯子、小邾子来朝",
         "line": "两国之君首次朝见少年襄公。",
         "quote": "（传）七年春，郯子来朝，始朝公也。……小邾穆公来朝，亦始朝公也。",
         "note": "朝。", "hi": False},
        {"t": "夏", "head": "三卜郊，不从，乃免牲",
         "line": "三次为郊祭占卜皆不吉，于是不用牺牲。",
         "quote": "（传）夏四月，三卜郊，不从，乃免牲。",
         "note": "问。", "hi": True},
        {"t": "夏", "head": "吾乃今而后知有卜筮",
         "line": "孟献子顿悟：不是神明不灵，是我问错了时候。",
         "quote": "（传）孟献子曰：「吾乃今而后知有卜筮。」",
         "note": "悟。", "hi": True},
        {"t": "夏", "head": "启蛰而郊，郊而后耕",
         "line": "礼在耕前；既耕而卜郊，宜其不从。",
         "quote": "（传）是故启蛰而郊，郊而后耕。今既耕而卜郊，宜其不从也。",
         "note": "时。", "hi": True},
        {"t": "夏", "head": "请城费，吾多与而役",
         "line": "叔仲昭伯求媚南遗，许以工役，于是季氏筑费城。",
         "quote": "（传）谓遗：「请城费，吾多与而役。」故季氏城费。",
         "note": "谄。", "hi": True},
        {"t": "夏", "head": "故季氏城费",
         "line": "国家的力役，变成私门的城墙——《春秋》只书「城费」二字。",
         "quote": "（经）城费。",
         "note": "固私。", "hi": True},
        {"t": "秋", "head": "季武子如卫，报聘且辞缓报",
         "line": "回报子叔之聘，并解释迟报非有二心。",
         "quote": "（传）秋，季武子如卫，报子叔之聘，且辞缓报，非贰也。",
         "note": "释。", "hi": False},
        {"t": "秋", "head": "八月螽",
         "line": "蝗灾。",
         "quote": "（经）八月，螽。",
         "note": "灾。", "hi": False},
        {"t": "冬", "head": "韩献子告老，将立穆子",
         "line": "公族穆子有废疾，父欲以卿位传之。",
         "quote": "（传）冬十月，晋韩献子告老。公族穆子有废疾，将立之。",
         "note": "传位。", "hi": False},
        {"t": "冬", "head": "岂不夙夜，谓行多露",
         "line": "无忌辞：难道不想赶路，只怕露重——身有疾，不当任事。",
         "quote": "（传）辞曰：「《诗》曰：『岂不夙夜，谓行多露。』」",
         "note": "辞一。", "hi": True},
        {"t": "冬", "head": "弗躬弗亲，庶民弗信",
         "line": "不能亲事，则民不信——辞二。",
         "quote": "（传）又曰：「『弗躬弗亲，庶民弗信。』无忌不才，让，其可乎？」",
         "note": "辞二。", "hi": True},
        {"t": "冬", "head": "请立起也，与田苏游而好仁",
         "line": "举弟韩起，称其好仁。",
         "quote": "（传）请立起也。与田苏游，而曰好仁。",
         "note": "举贤。", "hi": True},
        {"t": "冬", "head": "恤民为德，正直为正，正曲为直",
         "line": "三德之分——全篇最重的一段定义。",
         "quote": "（传）恤民为德，正直为正，正曲为直，参和为仁。",
         "note": "三德。", "hi": True},
        {"t": "冬", "head": "参和为仁",
         "line": "三者和合为仁；神听之，介福降之。",
         "quote": "（传）参和为仁。如是，则神听之，介福降之。",
         "note": "仁。", "hi": True},
        {"t": "冬", "head": "使掌公族大夫",
         "line": "让了卿位，得了师长之位——晋侯谓无忌仁。",
         "quote": "（传）晋侯谓韩无忌仁，使掌公族大夫。",
         "note": "安置。", "hi": True},
        {"t": "冬", "head": "公登亦登",
         "line": "孙文子聘鲁，与君并肩登阶。",
         "quote": "（传）卫孙文子来聘……公登亦登。",
         "note": "僭。", "hi": True},
        {"t": "冬", "head": "寡君未尝后卫君，吾子其少安",
         "line": "穆叔争一步：我不曾低你，你不可齐我。",
         "quote": "（传）叔孙穆子相，趋进曰：「诸侯之会，寡君未尝后卫君……吾子其少安！」",
         "note": "止。", "hi": True},
        {"t": "冬", "head": "无辞，亦无悛容",
         "line": "不辩是理屈，无悔是心不服。",
         "quote": "（传）孙子无辞，亦无悛容。",
         "note": "不服。", "hi": True},
        {"t": "冬", "head": "衡而委蛇必折",
         "line": "横而缓者必折——骄的形状。",
         "quote": "（传）穆叔曰：「为臣而君，过而不悛，亡之本也……衡而委蛇必折。」",
         "note": "纲。", "hi": True},
        {"t": "冬", "head": "子囊围陈，会于鄬以救之",
         "line": "楚围陈，诸侯会于鄬谋救。",
         "quote": "（传）楚子囊围陈，会于鄬以救之。",
         "note": "救。", "hi": False},
        {"t": "冬", "head": "不礼者三",
         "line": "郑僖公不礼子罕、不礼子丰、又不礼子驷。",
         "quote": "（传）与子罕适晋，不礼焉。又与子丰适楚，亦不礼焉。……子驷相，又不礼焉。",
         "note": "积怨。", "hi": True},
        {"t": "冬", "head": "侍者谏，不听，又谏，杀之",
         "line": "谏者死，则言路绝；言路绝，则弑至。",
         "quote": "（传）侍者谏，不听，又谏，杀之。",
         "note": "绝谏。", "hi": True},
        {"t": "冬", "head": "使贼夜弑，以疟疾赴",
         "line": "子驷夜弑僖公，讣告称疟疾；简公五岁，奉而立之。",
         "quote": "（传）子驷使贼夜弑僖公，而以疟疾赴于诸侯。简公生五年，奉而立之。",
         "note": "祸。", "hi": True},
        {"t": "冬", "head": "陈侯逃归",
         "line": "二庆与楚合谋执公子黄，以「二图」相胁，陈侯遂逃归。",
         "quote": "（传）二庆使告陈侯于会，曰：「楚人执公子黄矣……惧有二图。」陈侯逃归。",
         "note": "困。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一时、一位、一让、一谏", "cj157b-guo-er-bu-quan")

    f.t(60, 86, "一　时与位：两失其序", 10.5, LG, "start")
    a = [("既耕而卜郊", "晚"), ("宜其不从", "必然"),
         ("城费以媚", "私"), ("公登亦登", "僭")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　让：三德参和", 10.5, LG, "start")
    b = [("恤民为德", "德"), ("正直为正", "正"),
         ("正曲为直", "直"), ("参和为仁", "合")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 272, "三　过：不悛之报", 10.5, LG, "start")
    c = [("无辞无悛容", "骄"), ("衡而委蛇必折", "断"),
         ("三谏而杀谏者", "绝"), ("夜弑以疟疾赴", "祸")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：郯子、小邾子始朝；季武子如卫报聘且辞缓报；八月螽；子囊围陈而会鄬救之；二庆执公子黄以胁陈侯，陈侯逃归；简公五岁立", 5.6, BR, "start")

    f.concl("过而不悛")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj157a",
                     kicker="CJ157　图一 · 故事图",
                     nav='<a href="../ch/cj156.html">← 上一篇</a>｜<a href="../ch/cj157.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
