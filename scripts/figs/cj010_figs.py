#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ010 双图：故事图（HTML·取而不贪）、义理图（SVG·正之体）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公十年：取而不贪",
    "sub": "打下两座城，送还给盟友——「正」第一次有了可核的形态",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "会于中丘，盟于邓为师期",
         "line": "隐公与齐侯、郑伯会于中丘；癸丑盟于邓，定出师之期。",
         "quote": "十年春，公会齐侯、郑伯于中丘。癸丑，盟于邓，为师期。",
         "note": "三国合谋：一次以王命为名的联合出兵。"},
        {"t": "夏五月", "head": "羽父先会齐、郑于老桃",
         "line": "羽父先期而与齐侯、郑伯会于老桃，未经君命。",
         "quote": "夏五月，羽父先会齐侯、郑伯于老桃。",
         "note": "「先会」二字与上年「固请而行」同类：专命之再。"},
        {"t": "六月", "head": "公败宋师于菅",
         "line": "壬戌，隐公在菅地击败宋军。",
         "quote": "壬戌，公败宋师于菅。",
         "note": "此役鲁为主力，故经书「公败宋师」。"},
        {"t": "六月", "head": "郑师入郜、入防，归于我",
         "line": "庚午郑入郜，辛未归鲁；庚辰郑入防，辛巳归鲁。",
         "quote": "庚午，郑师入郜；辛未，归于我。庚辰，郑师入防；辛巳，归于我。",
         "note": "取之有道，归之有名：两邑皆不入郑。"},
        {"t": "本年", "head": "君子曰：正之体也",
         "line": "君子谓郑庄公「以王命讨不庭，不贪其土以劳王爵，正之体也」。",
         "quote": "君子谓郑庄公「于是乎可谓正矣，以王命讨不庭，不贪其土以劳王爵，正之体也」。",
         "note": "正不是形容词，是两个可核动作的合称。", "hi": True},
        {"t": "本年", "head": "蔡、卫、郕不会王命",
         "line": "三国不参与王命之役。",
         "quote": "蔡人、卫人、郕人不会王命。",
         "note": "同一条名义，从此有了「不合作者」这份名单。"},
        {"t": "八月", "head": "郑伯围戴，取三师：不和而败",
         "line": "宋、卫入郑，以伐戴召蔡人而不予其分；蔡人怒，故不和而败。郑伯围戴克之，取三师。",
         "quote": "宋、卫既入郑，而以伐戴召蔡人，蔡人怒，故不和而败。……八月壬戌，郑伯围戴。癸亥，克之，取三师焉。",
         "note": "联盟的敌人，第一位不是对手，是分配表。", "hi": True},
        {"t": "九月·冬", "head": "郑伯入宋；齐、郑入郕",
         "line": "九月戊寅郑伯入宋；冬齐人、郑人入郕，讨违王命也。",
         "quote": "九月戊寅，郑伯入宋。冬，齐人、郑人入郕，讨违王命也。",
         "note": "一年之内，名义完成了从召集到清算的全过程。"},
    ],
}


def build_svg():
    f = Fig("正之体：取 · 归 · 分", "cj010b-zheng-zhi-ti")

    # 上：正例
    f.rect(60, 94, 200, 56, stroke=BR, fill="#FCFAF6")
    f.t(160, 116, "郑师入郜·入防", 13, INK, "middle")
    f.t(160, 138, "取之有道", 10, BR, "middle")

    f.arr(266, 122, 296, 122, BR, 0.9)

    f.rect(302, 94, 180, 56, stroke=BR, fill="#FCFAF6")
    f.t(392, 116, "归于我（鲁）", 13, INK, "middle")
    f.t(392, 138, "归之有名", 10, BR, "middle")

    f.arr(488, 122, 518, 122, BR, 0.9)

    f.rect(524, 94, 176, 56, stroke=OCH, fill="#FBF3EC")
    f.t(612, 116, "正之体", 15, OCH, "middle")
    f.t(612, 138, "取而不贪", 10, OCH, "middle")

    f.t(60, 176, "以王命讨不庭　　不贪其土以劳王爵", 11.5, INK, "start")

    # 下：反例
    f.line(60, 200, 700, 200, BR, 0.6)
    f.t(60, 226, "反证：不会王命者与分配不均者", 11.5, INK, "start")

    f.rect(60, 244, 190, 52, stroke=BR, fill="#FCFAF6")
    f.t(155, 266, "蔡·卫·郕", 12, INK, "middle")
    f.t(155, 286, "不会王命", 9.5, BR, "middle")

    f.arr(256, 270, 286, 270, BR, 0.8)

    f.rect(292, 244, 190, 52, stroke=BR, fill="#FCFAF6")
    f.t(387, 266, "郑伯围戴", 12, INK, "middle")
    f.t(387, 286, "取三师", 9.5, BR, "middle")

    f.arr(488, 270, 518, 270, BR, 0.8)

    f.rect(524, 244, 176, 52, stroke=BR, fill="#FCFAF6")
    f.t(612, 266, "入郕", 12, INK, "middle")
    f.t(612, 286, "讨违王命", 9.5, BR, "middle")

    f.t(60, 330, "宋、卫以伐戴召蔡人，而不予其分；蔡人怒，故不和而败", 10.5, OCH, "start")
    f.t(60, 354, "——败不在战，在召之不以分", 10, LG, "start")

    f.t(60, 392, "三者齐备，才叫「体」；缺一，就只是姿态", 10.5, LG, "start")

    f.concl("不问心，问形：凭什么、做了什么、分给了谁")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj010a",
                     kicker="CJ010　图一 · 故事图",
                     nav='<a href="../ch/cj009.html">← 上一篇</a>｜<a href="../ch/cj010.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
