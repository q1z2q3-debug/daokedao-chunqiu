#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ111 双图：故事图（HTML）、义理图（SVG·礼以顺天）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十五年：两个守门的儿子",
    "sub": "一句诬告，两条命，一副棺木",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "季文子如晋",
         "line": "为单伯与子叔姬的事走一趟。",
         "quote": "（传）十五年春，季文子如晋，为单伯与子叔姬故也。",
         "note": "小国的安全，寄于大国一诺。", "hi": True},
        {"t": "三月", "head": "其官皆从之",
         "line": "宋国司马带全体属官来盟。",
         "quote": "（传）三月，宋华耦来盟，其官皆从之。书曰「宋司马华孙」，贵之也。",
         "note": "以众从，示重其事。", "hi": True},
        {"t": "三月", "head": "其敢辱君",
         "line": "宴席上他辞谢：先人有恶名在诸侯之策。",
         "quote": "（传）辞曰：「君之先臣督，得罪于宋殇公，名在诸侯之策。臣承其祀，其敢辱君？」",
         "note": "承恶名而自抑。", "hi": True},
        {"t": "夏", "head": "饰棺置诸堂阜",
         "line": "齐人替孟氏出主意：放在边界，鲁必来取。",
         "quote": "（传）齐人或为孟氏谋，曰：「鲁，尔亲也。饰棺置诸堂阜，鲁必取之。」",
         "note": "一副棺木，两国之间。", "hi": True},
        {"t": "夏", "head": "惠叔立于朝以待命",
         "line": "儿子哀毁如初，站在朝廷上等一句话。",
         "quote": "（传）卞人以告。惠叔犹毁以为请，立于朝以待命。许之，取而殡之。",
         "note": "为孟氏，且国故。", "hi": True},
        {"t": "夏", "head": "帷堂而哭",
         "line": "母亲不肯看棺材，只在帷幕外哭。",
         "quote": "（传）声己不视，帷堂而哭。",
         "note": "恨之，不欲见其柩。", "hi": True},
        {"t": "夏", "head": "虽不能始，善终可也",
         "line": "惠伯劝襄仲去哭。",
         "quote": "（传）惠伯曰：「丧，亲之终也。虽不能始，善终可也。」",
         "note": "礼予人善终的机会。", "hi": True},
        {"t": "夏", "head": "兄弟致美",
         "line": "情可以不同，爱不可绝。",
         "quote": "（传）「救乏、贺善、吊灾、祭敬、丧哀，情虽不同，毋绝其爱，亲之道也。」",
         "note": "亲之道的底线。", "hi": True},
        {"t": "后年", "head": "或谮之曰：将杀子",
         "line": "两个莒国生的儿子，被人诬告。",
         "quote": "（传）他年，其二子来，孟献子爱之，闻于国。或谮之曰：「将杀子。」",
         "note": "爱之反而招诬。", "hi": True},
        {"t": "后年", "head": "远礼不如死",
         "line": "两个年轻人的回答。",
         "quote": "（传）二子曰：「夫子以爱我闻，我以将杀子闻，不亦远于礼乎？远礼不如死。」",
         "note": "名重于命。", "hi": True},
        {"t": "后年", "head": "一人门于句鼆，一人门于戾丘，皆死",
         "line": "两道城门，两个人。",
         "quote": "（传）一人门于句鼆，一人门于戾丘，皆死。",
         "note": "以死洗一句诬言。", "hi": True},
        {"t": "冬", "head": "礼以顺天，天之道也",
         "line": "季文子论齐侯：自己无礼，却讨有礼之人。",
         "quote": "（传）季文子曰：「己则无礼，而讨于有礼者，曰：『女何故行礼！』礼以顺天，天之道也。」",
         "note": "断语之前的一句。", "hi": True},
    ],
}


def build_svg():
    f = Fig("礼以顺天：怕与不怕的三层", "cj111b-duo-xing-wu-li-fu-neng-zai")

    f.t(60, 86, "一　礼之四事：朝、丧、救日、盟", 10.5, LG, "start")
    a = [("五年再朝", "修王命"), ("归丧", "国故与家"),
         ("救日", "示有等威"), ("扈盟", "无能为")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.4, BR)

    f.t(60, 178, "二　人之四事：抑、终、美、名", 10.5, LG, "start")
    b = [("华耦自抑", "其敢辱君"), ("惠叔求终", "立于朝以待命"),
         ("兄弟致美", "情异爱不绝"), ("二子守门", "礼重于命")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　齐侯三失：赂、讨、伐曹", 10.5, LG, "start")
    c = [("受赂而退", "晋霸之轻"), ("讨人行礼", "何故行礼"),
         ("伐曹入郛", "讨其来朝"), ("不畏于天", "将何能保")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：日食鼓牲非礼；单伯至自齐而贵之；郤缺入蔡以城下之盟还；齐归子叔姬因王命", 7.0, BR, "start")

    f.concl("多行无礼，弗能在矣")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj111a",
                     kicker="CJ111　图一 · 故事图",
                     nav='<a href="../ch/cj110.html">← 上一篇</a>｜<a href="../ch/cj111.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
