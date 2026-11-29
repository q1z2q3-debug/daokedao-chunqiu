#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ061 双图：故事图（HTML·听谁的）、义理图（SVG·神依人而行）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公三十二年：听谁的",
    "sub": "神来查账，不来发钱",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "城小谷，为管仲也",
         "line": "霸主为相国筑一座私邑之城。",
         "quote": "（传）三十二年，春，城小谷，为管仲也。",
         "note": "君臣相信之极。", "hi": True},
        {"t": "夏", "head": "宋公、齐侯遇于梁丘",
         "line": "为楚伐郑之故，先通气。",
         "quote": "（传）齐侯为楚伐郑之故，请会于诸侯。",
         "note": "霸业由北转南。", "hi": True},
        {"t": "秋七月", "head": "有神降于莘",
         "line": "虢地莘，传出神降之事。",
         "quote": "（传）秋七月，有神降于莘。",
         "note": "不曰妖，不曰祥。", "hi": True},
        {"t": "秋七月", "head": "惠王问内史过",
         "line": "「是何故也？」",
         "quote": "（传）惠王问诸内史过曰：是何故也？",
         "note": "天子亦来问。", "hi": True},
        {"t": "秋七月", "head": "将兴，监其德；将亡，观其恶",
         "line": "神来，是看，不是给。",
         "quote": "（传）国之将兴，明神降之，监其德也；将亡，神又降之，观其恶也。",
         "note": "神来查账。", "hi": True},
        {"t": "秋七月", "head": "以其物享焉",
         "line": "祭之以礼，不以祷。",
         "quote": "（传）以其物享焉，其至之日，亦其物也。",
         "note": "王从之。", "hi": True},
        {"t": "秋七月", "head": "虢请命：虐而听于神",
         "line": "内史过一闻即断其亡。",
         "quote": "（传）闻虢请命，反曰：虢必亡矣，虐而听于神。",
         "note": "问神之时，即无策之时。", "hi": True},
        {"t": "秋至冬", "head": "神居莘六月，三官往享",
         "line": "祝应、宗区、史嚚，倾国之祷。",
         "quote": "（传）神居莘六月。虢公使祝应、宗区、史嚚享焉。",
         "note": "半年的期待。", "hi": True},
        {"t": "冬", "head": "神赐之土田",
         "line": "神口许之。",
         "quote": "（传）神赐之土田。",
         "note": "许在口，不在籍。", "hi": True},
        {"t": "冬", "head": "多凉德，其何土之能得",
         "line": "史嚚一句拆穿。",
         "quote": "（传）虢多凉德，其何土之能得！",
         "note": "口头的许诺不是土地。", "hi": True},
        {"t": "冬", "head": "国将兴，听于民；将亡，听于神",
         "line": "神聪明正直而壹，依人而行。",
         "quote": "（传）神，聪明正直而壹者也，依人而行。",
         "note": "它跟着德，不牵着人。", "hi": True},
        {"t": "秋至冬", "head": "公薨路寝；贼子般于党氏",
         "line": "一正终，一逆始，隔两个月。",
         "quote": "（传）八月癸亥，公薨于路寝……冬十月己未，共仲使圉人荦贼子般于党氏。",
         "note": "庄公一卷，收于此。", "hi": True},
    ],
}


def build_svg():
    f = Fig("神依人而行", "cj061b-shen-yi-ren-er-xing")

    f.t(60, 86, "一　神：监德、观恶、依人", 10.5, LG, "start")
    a = [("将兴，监其德", "神来查账"), ("将亡，观其恶", "一降两用"),
         ("聪明正直而壹，依人而行", "随德不随祷")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, (6.9 if i == 2 else 7.4), (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　虢：请命、赐田、凉德", 10.5, LG, "start")
    b = [("请命于神", "求之以利"), ("神赐之土田", "许在口不在籍"), ("多凉德，何土之能得", "口许非所得")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, (6.9 if i == 2 else 7.2), (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　鲁：许而不与，知而不决", 10.5, LG, "start")
    c = [("割臂盟公，许以夫人", "许而不与"), ("不如杀之，是不可鞭", "知而不决"),
         ("薨于路寝，贼于党氏", "两月三变")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 308, h, 6.9, INK)
        f.t(x + 98, 332, n, 7.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "齐为管仲城，鲁为君位残：同一年，两种政治——礼享者得安，利请者得亡", 7.8, BR, "start")

    f.concl("国将兴，听于民；将亡，听于神")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj061a",
                     kicker="CJ061　图一 · 故事图",
                     nav='<a href="../ch/cj060.html">← 上一篇</a>｜<a href="../ch/cj061.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
