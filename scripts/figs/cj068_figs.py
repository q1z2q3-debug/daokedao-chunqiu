#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ068 双图：故事图（HTML·借路的邻居）、义理图（SVG·唇亡齿寒）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公五年：借路的邻居",
    "sub": "同宗、祭品、姻亲，一样也靠不住",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋侯杀其世子申生",
         "line": "死在上年，告在此年。",
         "quote": "（经）五年春，晋侯杀其世子申生。",
         "note": "经从告，不从死。", "hi": True},
        {"t": "春", "head": "无戎而城，仇必保焉",
         "line": "士蒍筑蒲、屈，故意「置薪」。",
         "quote": "（传）无丧而戚，忧必仇焉；无戎而城，仇必保焉。",
         "note": "城是给敌人筑的。", "hi": True},
        {"t": "春", "head": "狐裘尨茸，一国三公",
         "line": "一个看透的官，只剩敷衍。",
         "quote": "（传）退而赋曰：狐裘尨茸，一国三公，吾谁适从？",
         "note": "多头，是最快的耗损。", "hi": True},
        {"t": "春", "head": "君父之命不校，逾垣而走",
         "line": "寺人披斩其袪，重耳奔翟。",
         "quote": "（传）重耳曰：君父之命不校。乃徇曰：校者吾仇也。",
         "note": "叛而不乱，是他自保的法子。", "hi": True},
        {"t": "夏", "head": "会王世子于首止，谋宁周也",
         "line": "齐桓公替周定了太子。",
         "quote": "（传）会于首止，会王大子郑，谋宁周也。",
         "note": "功与权，同在一会。", "hi": True},
        {"t": "秋", "head": "郑伯逃归，不盟",
         "line": "王命「从楚」，君弃其众。",
         "quote": "（传）吾抚女以从楚……孔叔止之曰：国君不可以轻。",
         "note": "逃一次盟，十倍来赎。", "hi": True},
        {"t": "秋", "head": "辕涛涂先助其美城，后谮其将叛",
         "line": "最可怕的敌人，是帮你办事的人。",
         "quote": "（传）美城之，大名也……遂谮诸郑伯曰：美城其赐邑，将以叛也。",
         "note": "帮忙是最便宜的投资。", "hi": True},
        {"t": "秋", "head": "楚灭弦，弦子恃姻亲而不设备",
         "line": "靠山一远，自己就空了。",
         "quote": "（传）弦子恃之而不事楚，又不设备，故亡。",
         "note": "外援是变量。", "hi": True},
        {"t": "冬", "head": "复假道于虞以伐虢",
         "line": "晋不可启，寇不可玩。",
         "quote": "（传）一之谓甚，其可再乎？",
         "note": "第一次已是过分。", "hi": True},
        {"t": "冬", "head": "辅车相依，唇亡齿寒",
         "line": "虢，虞之表也。虢亡，虞必从之。",
         "quote": "（传）谚所谓辅车相依、唇亡齿寒者，其虞、虢之谓也。",
         "note": "救邻，就是救己。", "hi": True},
        {"t": "冬", "head": "享祀丰絜／黍稷非馨，明德惟馨",
         "line": "祭品越丰，越像讨价还价。",
         "quote": "（传）鬼神非人实亲，惟德是依……非德，民不和，神不享矣。",
         "note": "神不亲人，神亲德。", "hi": True},
        {"t": "冬", "head": "灭虢，馆于虞，遂袭虞",
         "line": "住在你家，然后灭你。",
         "quote": "（传）师还，馆于虞，遂袭虞，灭之，执虞公……故书曰：晋人执虞公。",
         "note": "一字「执」，说尽了「易」。", "hi": True},
    ],
}


def build_svg():
    f = Fig("唇亡齿寒", "cj068b-chun-wang-chi-han")

    f.t(60, 86, "一　表：虢，虞之表也", 10.5, LG, "start")
    a = [("虢亡，虞必从之", "一衣之表里"), ("晋不可启，寇不可玩", "野心一开，关不上"),
         ("一之谓甚，其可再乎", "两次借道")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 7.0, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　亲：同宗与勋旧，皆不足恃", 10.5, LG, "start")
    b = [("晋，吾宗也，岂害我哉", "虞公之信"), ("桓庄之族何罪，而以为戮", "亲而势逼"),
         ("将虢是灭，何爱于虞", "勋在盟府亦无用")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 214, h, 6.7, (OCH if i == 0 else INK))
        f.t(x + 98, 238, n, 6.7, (OCH if i == 0 else BR))

    f.t(60, 272, "三　德：鬼神非人实亲，惟德是依", 10.5, LG, "start")
    c = [("享祀丰絜，神必据我", "虞公之信"), ("皇天无亲，惟德是辅", "周书三引"),
         ("非德，民不和，神不享", "全篇之枢"), ("神其吐之乎", "最狠一刀")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.5, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "三靠俱破：姻亲亡弦、宗祀亡虞、王命亡郑——救邻即救己，自备即自强", 7.8, BR, "start")

    f.concl("鬼神非人实亲，惟德是依")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj068a",
                     kicker="CJ068　图一 · 故事图",
                     nav='<a href="../ch/cj067.html">← 上一篇</a>｜<a href="../ch/cj068.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
