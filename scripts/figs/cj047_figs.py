#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ047 双图：故事图（HTML·等之失）、义理图（SVG·礼与刑）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公十八年：等之失",
    "sub": "礼逾等则轻，刑遗族则乱；内隙是外兵的门",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "虢公、晋侯朝王",
         "line": "新受命的晋侯，第一次以诸侯之礼朝天子。",
         "quote": "（传）十八年春，虢公、晋侯朝王……",
         "note": "上年曲沃伯始受一军之命，本年即来朝。", "hi": True},
        {"t": "春", "head": "飨醴、命宥、赐玉五玨、马三匹",
         "line": "天子厚赐，传却断一句：「非礼也。」",
         "quote": "（传）王飨醴，命之宥，皆赐玉五玨、马三匹，非礼也。",
         "note": "礼有一定等级，不能借给不够格的人。", "hi": True},
        {"t": "春", "head": "名位不同，礼亦异数",
         "line": "「不以礼假人」——给多了，不是厚，是乱。",
         "quote": "（传）王命诸侯，名位不同，礼亦异数，不以礼假人。",
         "note": "礼可借，则礼不再为礼。", "hi": True},
        {"t": "夏", "head": "公追戎于济西",
         "line": "戎已入鲁，鲁公逐之，一直追到济水之西。",
         "quote": "（经）夏，公追戎于济西。",
         "note": "「追」是成绩，是能书的那一半。", "hi": True},
        {"t": "夏", "head": "不言其来，讳之也",
         "line": "经不书戎之来，因为被侵是耻。",
         "quote": "（传）不言其来，讳之也。",
         "note": "讳不是隐瞒，是不忍直书。", "hi": True},
        {"t": "秋", "head": "有蜮，为灾也",
         "line": "含沙射人的小虫，多而成灾。",
         "quote": "（传）秋，有蜮，为灾也。",
         "note": "一虫之灾，与日食大水同列。", "hi": True},
        {"t": "初", "head": "克权、杀斗缗、迁权于那处",
         "line": "灭其国、杀其尹、迁其民，另派阎敖去守。",
         "quote": "（传）初，楚武王克权，使斗缗尹之。以叛，围而杀之，迁权于那处，使阎敖尹之。",
         "note": "迁民不迁心：每一步都留下一批不服的人。", "hi": True},
        {"t": "冬", "head": "与巴人伐申，惊其师",
         "line": "联军同出，楚惊动了巴师，巴人叛楚。",
         "quote": "（传）及文王即位，与巴人伐申而惊其师，巴人叛楚而伐那处，取之，遂门于楚。",
         "note": "盟一失礼，即成仇。", "hi": True},
        {"t": "冬", "head": "阎敖游涌而逸，楚子杀之",
         "line": "弃城而逃，罪在军法；杀之有名。",
         "quote": "（传）阎敖游涌而逸。楚子杀之，其族为乱。",
         "note": "刑及一身，恨及一族。", "hi": True},
        {"t": "冬", "head": "巴人因之以伐楚",
         "line": "外兵不能自来，必因内隙。",
         "quote": "（传）冬，巴人因之以伐楚。",
         "note": "没有那场内乱，巴人进不了楚门。", "hi": True},
        {"t": "断", "head": "礼逾等则轻，刑遗族则乱",
         "line": "一赐、一追、一虫、一族——四事一年。",
         "quote": "（传）不以礼假人。……楚子杀之，其族为乱。",
         "note": "等者，礼刑之骨。", "hi": True},
    ],
}


def build_svg():
    f = Fig("礼逾等则轻，刑遗族则乱", "cj047b-li-yu-xing")

    f.t(60, 86, "一　赐：礼可借则礼轻", 10.5, LG, "start")
    a = [("虢公晋侯朝王", "飨醴·命宥"), ("赐玉五玨·马三匹", "传断：非礼也"),
         ("名位不同，礼亦异数", "不以礼假人")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 122, h, 8.2, (OCH if i == 1 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 1 else BR))

    f.t(60, 178, "二　追与灾：书其可书", 10.5, LG, "start")
    b = [("公追戎于济西", "不言其来，讳之也"), ("有蜮", "为灾也——灾不因小而略")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 320
        f.rect(x, 190, 300, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 150, 214, h, 8.8, INK)
        f.t(x + 150, 238, n, 7.2, BR)

    f.t(60, 272, "三　刑：及身与遗族", 10.5, LG, "start")
    c = [("阎敖游涌而逸", "弃城，楚子杀之"), ("其族为乱", "恨落到一族"),
         ("巴人因之伐楚", "内隙是外兵的门")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 308, h, 8.2, (OCH if i == 2 else INK))
        f.t(x + 98, 332, n, 6.9, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "一赐、一追、一虫、一族——四事一年；等者，礼刑之骨，骨失则礼刑俱废", 8.2, BR, "start")

    f.concl("礼逾等则轻，刑遗族则乱")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj047a",
                     kicker="CJ047　图一 · 故事图",
                     nav='<a href="../ch/cj046.html">← 上一篇</a>｜<a href="../ch/cj047.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
