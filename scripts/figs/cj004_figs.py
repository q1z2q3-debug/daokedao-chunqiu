#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ004 双图：故事图（HTML·弑杀立）、义理图（SVG·三个称谓三段判决）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LINE, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公四年：弑 · 杀 · 立",
    "sub": "四个月里，一位国君被杀、一位弑君者被杀、一位新君被立",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "莒伐杞，取牟娄",
         "line": "莒人伐杞，取其邑牟娄。经一句，传无释。",
         "quote": "四年春，王二月，莒人伐杞，取牟娄。",
         "note": "小事入经而不入传：不是每件事都值得解释。"},
        {"t": "二月", "head": "州吁弑其君完",
         "line": "卫州吁杀桓公完而自立。",
         "quote": "戊申，卫州吁弑其君完。……四年春，卫州吁弑桓公而立。",
         "note": "称国称名、不称公子：先剥其身份；称「其君」：先把被杀者立为君。", "hi": True},
        {"t": "夏", "head": "公及宋公遇于清",
         "line": "本约寻宿之盟，未及期而卫告乱，二公相遇于清。",
         "quote": "公与宋公为会，将寻宿之盟。未及期，卫人来告乱。夏，公及宋公遇于清。",
         "note": "「遇」是不期而会：一场会盟被邻国之乱打乱。"},
        {"t": "夏", "head": "四国伐郑，围东门",
         "line": "州吁修先君之怨于郑、求宠于诸侯以和其民；宋、陈、蔡、卫伐郑，围东门五日而还。",
         "quote": "将修先君之怨于郑，而求宠于诸侯，以和其民……故宋公、陈侯、蔡人、卫人伐郑，围其东门，五日而还。",
         "note": "以战功补名分：第一步。"},
        {"t": "夏", "head": "众仲论：兵犹火也",
         "line": "公问州吁能成否。众仲曰：以乱和民，犹治丝而棼；阻兵无众，安忍无亲；兵犹火，弗戢将自焚。",
         "quote": "臣闻以德和民，不闻以乱……夫州吁，阻兵而安忍。阻兵无众，安忍无亲……夫兵犹火也，弗戢，将自焚也。",
         "note": "判词在下，不在上：此年最准的一段预言。", "hi": True},
        {"t": "秋", "head": "翚帅师：固请专命",
         "line": "宋来乞师，公辞；羽父固请而行，故书「翚帅师」；诸侯败郑徒兵，取禾而还。",
         "quote": "公辞之。羽父请以师会之，公弗许。固请而行，故书曰「翚帅师」，疾之也。",
         "note": "同一年被剥去称谓的第二个人：疾其专命。"},
        {"t": "九月", "head": "石碏假陈，执二人",
         "line": "石厚问定君，石碏教以朝陈请王；二人如陈，石碏告陈「实弑寡君」，陈执之。",
         "quote": "石子曰：「王觐为可。」……石碏使告于陈曰：「……此二人者，实弑寡君，敢即图之。」陈人执之而请莅于卫。",
         "note": "以国除贼：全程不出国门，假手于人。"},
        {"t": "九月·十二月", "head": "杀州吁于濮 · 杀石厚于陈 · 立晋",
         "line": "卫使右宰丑杀州吁于濮；石碏使家宰獳羊肩杀石厚于陈；卫人立晋。",
         "quote": "九月，卫人使右宰丑莅杀州吁于濮，石碏使其宰獳羊肩莅杀石厚于陈。……冬十有二月，卫人立晋。",
         "note": "「卫人」三见：杀之者众，立之者众。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三个称谓，三段判决", "cj004b-san-ci-pan-jue")

    rows = [
        (92, ["卫州吁", "弑", "其君完"], "称国称名、不称公子：先剥其身；称「其君」：先立其为君"),
        (196, ["卫人", "杀", "州吁于濮"], "不称「弑」，因他已不是君；称「卫人」，因讨之者众"),
        (300, ["卫人", "立", "晋"], "称「立」者，众人共立，非一人私授"),
    ]
    for y, parts, note in rows:
        f.rect(60, y, 640, 50, stroke=BR, fill="#FCFAF6")
        text = "".join(parts)
        key = parts[1]
        kpos = len(parts[0])
        for i, ch in enumerate(text):
            f.t(80 + i * 21, y + 33, ch, 17, OCH if i == kpos else INK, "start")
        f.t(60, y + 72, note, 10.5, BR, "start")

    f.arr(380, 150, 380, 186, BR, 0.9)
    f.t(392, 172, "名分一失", 9.5, LG, "start")
    f.arr(380, 254, 380, 290, BR, 0.9)
    f.t(392, 276, "旧君既死", 9.5, LG, "start")

    f.concl("名分一破，刀兵补不上；刀兵一起，名分断得更彻底")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj004a",
                     kicker="CJ004　图一 · 故事图",
                     nav='<a href="../ch/cj003.html">← 上一篇</a>｜<a href="../ch/cj004.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
