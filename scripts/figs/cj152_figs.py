#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ152 双图：故事图（HTML·一座城让一个国家服了）、义理图（SVG·请城虎牢以偪郑）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公二年：一座城，让一个国家服了",
    "sub": "城虎牢 · 知武子的三层话 · 齐姜之丧",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "郑师侵宋，楚令也",
         "line": "郑奉楚命而侵宋——郑仍在楚的一边。",
         "quote": "（传）二年春，郑师侵宋，楚令也。",
         "note": "属楚。", "hi": False},
        {"t": "春", "head": "赂夙沙卫以索马牛",
         "line": "齐伐莱，莱人以精选马牛各百匹赂齐之宠臣，齐师乃还。",
         "quote": "（传）齐侯伐莱，莱人使正舆子赂夙沙卫以索马牛，皆百匹，齐师乃还。",
         "note": "灵。", "hi": True},
        {"t": "春", "head": "知齐灵公之为「灵」也",
         "line": "君子由此知其谥「灵」——贪小利而退兵。",
         "quote": "（传）君子是以知齐灵公之为「灵」也。",
         "note": "评。", "hi": True},
        {"t": "夏", "head": "取以葬",
         "line": "齐姜薨；穆姜曾择美槚自为内棺与颂琴，季文子取以葬齐姜。",
         "quote": "（传）初，穆姜使择美槚，以自为榇与颂琴，季文子取以葬。",
         "note": "错。", "hi": True},
        {"t": "夏", "head": "亏姑以成妇，逆莫大焉",
         "line": "君子断其非礼：媳妇是奉养婆婆的，损婆婆以成媳妇，是最坏的颠倒。",
         "quote": "（传）君子曰：「非礼也。礼无所逆，妇，养姑者也，亏姑以成妇，逆莫大焉。」",
         "note": "序。", "hi": True},
        {"t": "夏", "head": "城东阳以偪之",
         "line": "齐侯使诸姜、宗妇送葬；召莱子不至，晏弱遂城东阳以逼莱。",
         "quote": "（传）召莱子，莱子不会，故晏弱城东阳以偪之。",
         "note": "偪一。", "hi": True},
        {"t": "夏", "head": "亲集矢于其目",
         "line": "郑成公不肯弃楚：楚君为郑而目中箭，是替寡人受的。",
         "quote": "（传）公曰：「楚君以郑故，亲集矢于其目，非异人任，寡人也。若背之，是弃力与言，其谁昵我？」",
         "note": "恩。", "hi": True},
        {"t": "夏", "head": "免寡人，唯二三子",
         "line": "「要我不犯错，就靠各位了。」",
         "quote": "（传）「免寡人，唯二三子！」",
         "note": "托。", "hi": True},
        {"t": "秋", "head": "郑伯睔卒，官命未改",
         "line": "郑成公卒；子罕当国、子驷为政、子国为司马；晋师侵郑，诸大夫欲从晋，子驷曰「官命未改」。",
         "quote": "（传）于是子罕当国，子驷为政，子国为司马。晋师侵郑，诸大夫欲从晋，子驷曰：「官命未改。」",
         "note": "守。", "hi": True},
        {"t": "秋", "head": "请城虎牢以偪郑",
         "line": "会于戚谋郑，孟献子请筑虎牢之城以逼郑。",
         "quote": "（传）会于戚，谋郑故也。孟献子曰：「请城虎牢以偪郑。」",
         "note": "纲。", "hi": True},
        {"t": "秋", "head": "寡君之忧不唯郑",
         "line": "知武子先称善，再指出病根：滕、薛、小邾不至，皆齐故也。",
         "quote": "（传）知武子曰：「善。鄫之会，吾子闻崔子之言，今不来矣。滕、薛、小邾之不至，皆齐故也。寡君之忧不唯郑。」",
         "note": "见。", "hi": True},
        {"t": "秋", "head": "复于寡君，而请于齐",
         "line": "先回禀国君、再请齐；得请则功归孟献子，不得请则兵向齐。",
         "quote": "（传）「罃将复于寡君，而请于齐。得请而告，吾子之功也。若不得请，事将在齐。吾子之请，诸侯之福也。」",
         "note": "阶。", "hi": True},
        {"t": "秋", "head": "穆叔聘于宋，通嗣君也",
         "line": "叔孙豹赴宋聘问，通报襄公即位。",
         "quote": "（传）穆叔聘于宋，通嗣君也。",
         "note": "礼。", "hi": False},
        {"t": "冬", "head": "崔武子及滕薛小邾皆会",
         "line": "冬复会于戚，齐崔杼与滕、薛、小邾之大夫皆至，「知武子之言故也」。",
         "quote": "（传）冬，复会于戚，齐崔武子及滕、薛、小邾之大夫皆会，知武子之言故也。",
         "note": "应。", "hi": True},
        {"t": "冬", "head": "遂城虎牢，郑人乃成",
         "line": "诸侯同心筑城，郑国于是与晋讲和。",
         "quote": "（传）遂城虎牢，郑人乃成。",
         "note": "果。", "hi": True},
        {"t": "冬", "head": "多受小国之赂，以偪二卿",
         "line": "楚右司马公子申贪赂而逼子重、子辛，楚人杀之。",
         "quote": "（传）楚公子申为右司马，多受小国之赂，以偪子重、子辛，楚人杀之。故书曰：「楚杀其大夫公子申。」",
         "note": "死。", "hi": True},
    ],
}


def build_svg():
    f = Fig("先齐后郑，城的三种偪", "cj152b-cheng-hu-lao")

    f.t(60, 86, "一　谋：一句话的战略", 10.5, LG, "start")
    a = [("请城虎牢", "请"), ("以偪郑", "逼"),
         ("不用兵", "省"), ("诸侯之福", "纲")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　辞：知武子三层", 10.5, LG, "start")
    b = [("忧不唯郑", "见"), ("复于寡君", "禀"),
         ("请于齐", "联"), ("事将在齐", "备")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　成：遂城虎牢", 10.5, LG, "start")
    c = [("崔武子至", "应"), ("滕薛小邾至", "同"),
         ("遂城虎牢", "力"), ("郑人乃成", "服")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：齐伐莱受赂而还，君子知其谥「灵」；齐姜之丧，季文子取穆姜之美槚以葬，君子讥「亏姑以成妇」；郑成公「亲集矢于其目」「免寡人唯二三子」；楚杀贪赂之公子申", 5.6, BR, "start")

    f.concl("请城虎牢以偪郑")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj152a",
                     kicker="CJ152　图一 · 故事图",
                     nav='<a href="../ch/cj151.html">← 上一篇</a>｜<a href="../ch/cj152.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
