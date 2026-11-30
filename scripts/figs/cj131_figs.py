#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ131 双图：故事图（HTML·几个妇人在帷幕后面笑了）、义理图（SVG·喜怒以类）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十七年：几个妇人在帷幕后面笑了",
    "sub": "一笑成一誓；一怒成一国之事",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐顷公帷妇人，使观之",
         "line": "为了看一位跛脚的大夫上台阶，主人挂了道帷幕。",
         "quote": "（传）晋侯使郤克征会于齐。齐顷公帷妇人，使观之。",
         "note": "失礼。", "hi": True},
        {"t": "春", "head": "妇人笑于房",
         "line": "上台阶时一跛一跛，帷幕后传来笑声。",
         "quote": "（传）郤子登，妇人笑于房。",
         "note": "辱。", "hi": True},
        {"t": "春", "head": "所不此报，无能涉河",
         "line": "他对着天，给自己定了一条期限。",
         "quote": "（传）献子怒，出而誓曰：「所不此报，无能涉河！」",
         "note": "誓。", "hi": True},
        {"t": "春", "head": "不得齐事，无复命矣",
         "line": "把一个随从留在齐国，办不成事就别回来。",
         "quote": "（传）献子先归，使栾京庐待命于齐，曰：「不得齐事，无复命矣。」",
         "note": "死命令。", "hi": False},
        {"t": "春", "head": "请以其私属，又弗许",
         "line": "请伐齐不许，请带自家族人也不许。",
         "quote": "（传）请伐齐，晋侯弗许；请以其私属，又弗许。",
         "note": "怒之沉。", "hi": True},
        {"t": "夏", "head": "高固及敛盂而逃",
         "line": "听说郤克记着仇，齐大夫半路跑回去。",
         "quote": "（传）及敛盂，高固逃归。",
         "note": "闻怨。", "hi": False},
        {"t": "夏", "head": "辞齐人 · 执三子",
         "line": "拒绝齐国参会，又把来的三人分三地关起来。",
         "quote": "（传）盟于卷楚，辞齐人。晋人执晏弱于野王，执蔡朝于原，执南郭偃于温。",
         "note": "过。", "hi": True},
        {"t": "夏", "head": "以信齐沮，吾不既过矣乎",
         "line": "苗贲皇说：扣人等于替对方的劝阻者作证。",
         "quote": "（传）「吾若善逆彼以怀来者，吾又执之，以信齐沮，吾不既过矣乎？」",
         "note": "自纠。", "hi": True},
        {"t": "夏", "head": "晋人缓之，逸",
         "line": "放松看管，晏弱跑了回去。",
         "quote": "（传）晋人缓之，逸。",
         "note": "改。", "hi": False},
        {"t": "秋", "head": "喜怒以类者鲜",
         "line": "士会告老前，先给儿子上一课。",
         "quote": "（传）范武子将老，召文子曰：「燮乎！吾闻之，喜怒以类者鲜，易者实多。」",
         "note": "标准。", "hi": True},
        {"t": "秋", "head": "君子之喜怒，以已乱也",
         "line": "喜怒不是私事，是止乱的工具。",
         "quote": "（传）「君子之喜怒，以已乱也。弗已者，必益之。」",
         "note": "判。", "hi": True},
        {"t": "秋", "head": "使郤子逞其志，庶有豸乎",
         "line": "让位给那个怒着的人，赌他能止住乱。",
         "quote": "（传）「余将老，使郤子逞其志，庶有豸乎？」乃请老，郤献子为政。",
         "note": "让。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一笑之誓与一怒之论", "cj131b-xi-nu-yi-lei")

    f.t(60, 86, "一　一笑之誓：辱怎么变成事", 10.5, LG, "start")
    a = [("帷妇人笑于房", "失礼"), ("所不此报无能涉河", "期"),
         ("不得齐事无复命", "死命令"), ("请伐齐弗许", "怒沉")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.4, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　执与缓：扣人的反效果", 10.5, LG, "start")
    b = [("高固逃归", "闻怨"), ("辞齐人，执三子", "过"),
         ("以信齐沮", "替对方作证"), ("晋人缓之，逸", "改")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　喜怒以类：怒的两种用法", 10.5, LG, "start")
    c = [("君子如怒，乱庶遄沮", "止乱"), ("弗已者，必益之", "加乱"),
         ("使郤子逞其志", "让"), ("郤献子为政", "换手")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.4, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：许男锡我、蔡侯申卒而葬昭公文公；六月癸卯日有食之；己未公会晋侯卫侯曹伯邾子同盟于断道「讨贰也」；秋晋师还；冬公弟叔肸卒——公母弟，公在曰公子、不在曰弟，凡称弟皆母弟", 5.4, BR, "start")

    f.concl("喜怒以类")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj131a",
                     kicker="CJ131　图一 · 故事图",
                     nav='<a href="../ch/cj130.html">← 上一篇</a>｜<a href="../ch/cj131.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
