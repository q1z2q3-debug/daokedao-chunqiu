#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ115 双图：故事图（HTML·一句话，丢掉一个盟主）、义理图（SVG·信与赂）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公元年：一句话，丢掉一个盟主",
    "sub": "霸主是怎么失去诸侯的",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公即位",
         "line": "杀嫡立庶的新君，第一年。",
         "quote": "（经）元年春，王正月，公即位。",
         "note": "位不正，则事事外求。", "hi": True},
        {"t": "春", "head": "尊君命也，尊夫人也",
         "line": "一笔书「公子遂」，一笔单书「遂」。",
         "quote": "（传）公子遂如齐逆女，尊君命也；遂以夫人妇姜至自齐，尊夫人也。",
         "note": "礼之细，见分寸。", "hi": True},
        {"t": "夏", "head": "纳贿以请会",
         "line": "会面要用财货去买。",
         "quote": "（传）夏，季文子如齐，纳贿以请会。",
         "note": "会以贿成。", "hi": True},
        {"t": "夏", "head": "放胥甲父于卫",
         "line": "四年前河曲的不效命，到今年才追。",
         "quote": "（传）晋人讨不用命者，放胥甲父于卫，而立胥克。先辛奔齐。",
         "note": "军令追责不迟。", "hi": True},
        {"t": "夏", "head": "取济西之田",
         "line": "鲁国拿田谢齐，为的是这位国君的位子。",
         "quote": "（传）会于平州，以定公位……六月，齐人取济西之田，为立公故，以赂齐也。",
         "note": "君位有价。", "hi": True},
        {"t": "夏", "head": "皆取赂而还",
         "line": "晋两次出兵，两次收礼就撤。",
         "quote": "（传）又会诸侯于扈，将为鲁讨齐。皆取赂而还。",
         "note": "兵出而信亡。", "hi": True},
        {"t": "夏", "head": "晋不足与也",
         "line": "郑穆公一句话，郑国改跟楚国。",
         "quote": "（传）郑穆公曰：「晋不足与也。」遂受盟于楚。",
         "note": "断语。", "hi": True},
        {"t": "夏", "head": "楚人不礼焉",
         "line": "陈共公之丧，楚人失一吊，陈即晋。",
         "quote": "（传）陈共公之卒，楚人不礼焉。陈灵公受盟于晋。",
         "note": "一礼之失，一国去之。", "hi": True},
        {"t": "秋", "head": "楚子侵陈，遂侵宋",
         "line": "楚军南下；晋赵盾救陈、宋。",
         "quote": "（经）楚子、郑人侵陈，遂侵宋。晋赵盾帅师救陈。",
         "note": "南北争锋。", "hi": True},
        {"t": "秋", "head": "囚晋解扬",
         "line": "棐林会伐郑，北林遇楚，晋师退。",
         "quote": "（传）会于棐林，以伐郑也。楚蒍贾救郑，遇于北林，囚晋解扬，晋人乃还。",
         "note": "力亦绌。", "hi": True},
        {"t": "冬", "head": "我侵崇，秦必救之",
         "line": "赵穿以打促谈，秦国不接。",
         "quote": "（传）赵穿曰：「我侵崇，秦急崇，必救之。吾以求成焉。」冬，赵穿侵崇，秦弗与成。",
         "note": "诈谋失算。", "hi": True},
        {"t": "冬", "head": "骤谏而不入，故不竞于楚",
         "line": "君侈臣谏，晋自此争不过楚。",
         "quote": "（传）于是，晋侯侈，赵宣子为政，骤谏而不入，故不竞于楚。",
         "note": "史官之判。", "hi": True},
    ],
}


def build_svg():
    f = Fig("信与赂：霸主之衰的三笔账", "cj115b-jin-bu-zu-yu-ye")

    f.t(60, 86, "一　鲁：以赂得位", 10.5, LG, "start")
    a = [("逆女", "尊君命"), ("纳贿", "以请会"),
         ("平州", "定公位"), ("济西田", "立公之价")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　晋：以赂失信", 10.5, LG, "start")
    b = [("伐宋受赂", "宋及晋平"), ("扈会受赂", "为鲁讨齐"),
         ("郑判", "晋不足与"), ("郑即楚", "盟于楚")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (2, 3) else BR),
               fill=("#FBF3EC" if i in (2, 3) else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i in (2, 3) else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i in (2, 3) else BR))

    f.t(60, 272, "三　楚与晋：力之绌", 10.5, LG, "start")
    c = [("楚不礼陈", "陈即晋"), ("北林", "囚解扬"),
         ("侵崇", "秦弗与成"), ("君侈谏不入", "不竞于楚")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：晋放胥甲父而立胥克、先辛奔齐；邾子来朝；棐林会伐郑；晋宋伐郑以报北林", 7.0, BR, "start")

    f.concl("晋不足与也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj115a",
                     kicker="CJ115　图一 · 故事图",
                     nav='<a href="../ch/cj114.html">← 上一篇</a>｜<a href="../ch/cj115.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
