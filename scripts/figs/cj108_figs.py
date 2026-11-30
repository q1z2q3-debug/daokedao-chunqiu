#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ108 双图：故事图（HTML·三辞玉）、义理图（SVG·辞让与骄躁）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十二年：三辞玉",
    "sub": "一辞，存国体；一骄，破军谋",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "郕伯来奔",
         "line": "太子带着城与宝，跑到鲁国。",
         "quote": "（传）郕伯卒，郕人立君。大子以夫钟与郕邽来奔。",
         "note": "名分先丢了。", "hi": True},
        {"t": "春", "head": "公以诸侯逆之，非礼也",
         "line": "礼给过了头。",
         "quote": "（传）公以诸侯逆之，非礼也。故书曰「郕伯来奔」，不书地，尊诸侯也。",
         "note": "过与不足，同是失礼。", "hi": True},
        {"t": "春", "head": "绝叔姬而无绝昏",
         "line": "休其女，不断两国之婚。",
         "quote": "（传）且请绝叔姬而无绝昏，公许之。",
         "note": "小国的算路。", "hi": True},
        {"t": "春", "head": "不言杞，绝也",
         "line": "一个称谓，说明一段关系断了。",
         "quote": "（传）不言杞，绝也；书叔姬，言非女也。",
         "note": "史笔之细。", "hi": True},
        {"t": "夏", "head": "群舒叛楚",
         "line": "令尹一换，边地就动。",
         "quote": "（传）楚令尹大孙伯卒，成嘉为令尹。群舒叛楚。夏，子孔执舒子平及宗子，遂围巢。",
         "note": "政随人转。", "hi": True},
        {"t": "秋", "head": "西乞术来聘，且言将伐晋",
         "line": "送礼的使者，先报一个战讯。",
         "quote": "（传）秦伯使西乞术来聘，且言将伐晋。",
         "note": "聘亦为谋。", "hi": True},
        {"t": "秋", "head": "寡君敢辞玉",
         "line": "主人第一次推却。",
         "quote": "（传）襄仲辞玉曰：「……重之以大器，寡君敢辞玉。」",
         "note": "辞让是礼的骨。", "hi": True},
        {"t": "秋", "head": "主人三辞",
         "line": "三次之后，才受。",
         "quote": "（传）对曰：「不腆敝器，不足辞也。」主人三辞。",
         "note": "让而后受。", "hi": True},
        {"t": "秋", "head": "不有君子，其能国乎",
         "line": "一句话，把一个国说高了。",
         "quote": "（传）襄仲曰：「不有君子，其能国乎？国无陋矣。」厚贿之。",
         "note": "断语。", "hi": True},
        {"t": "冬", "head": "秦不能久，请深垒固军",
         "line": "晋不战，只守。",
         "quote": "（传）臾骈曰：「秦不能久，请深垒固军以待之。」从之。",
         "note": "守即谋。", "hi": True},
        {"t": "冬", "head": "若使轻者肆焉",
         "line": "士会指出赵穿的短处。",
         "quote": "（传）「赵有侧室曰穿……有宠而弱，不在军事，好勇而狂……若使轻者肆焉，其可。」",
         "note": "缺口在自己人身上。", "hi": True},
        {"t": "冬", "head": "我不知谋，将独出",
         "line": "一个人，破了一军之谋。",
         "quote": "（传）穿曰：「我不知谋，将独出。」乃以其属出。",
         "note": "骄，是谋的天敌。", "hi": True},
    ],
}


def build_svg():
    f = Fig("三辞与独出：礼让与骄躁", "cj108b-bu-you-jun-zi")

    f.t(60, 86, "一　春秋诸国：名分与体面", 10.5, LG, "start")
    a = [("郕伯来奔", "礼过其分"), ("不书地", "史笔留体面"),
         ("绝而不绝昏", "小国算路"), ("不言杞", "称谓即关系")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.3, BR)

    f.t(60, 178, "二　鲁：三辞而后受", 10.5, LG, "start")
    b = [("辞玉", "寡君敢辞玉"), ("三辞", "让而后受"),
         ("瑞节", "以玉为信"), ("国无陋", "断语")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　晋：谋败于骄", 10.5, LG, "start")
    c = [("深垒固军", "守以待之"), ("有宠而弱", "缺口在人"),
         ("将独出", "一人破谋"), ("目动言肆", "识破而拦不住")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：楚围巢而群舒叛、滕昭公始朝、秦师夜遁复入瑕、季孙行父城诸及郓而书时也", 7.2, BR, "start")

    f.concl("不有君子，其能国乎？")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj108a",
                     kicker="CJ108　图一 · 故事图",
                     nav='<a href="../ch/cj107.html">← 上一篇</a>｜<a href="../ch/cj108.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
