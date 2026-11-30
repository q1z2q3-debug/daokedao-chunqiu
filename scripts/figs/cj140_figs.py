#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ140 双图：故事图（HTML·一个孩子的活路）、义理图（SVG·为善者其惧矣）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公八年：一个孩子的活路",
    "sub": "赵氏之讨 · 一块还来还去的田 · 一堵坏墙",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "归汶阳之田于齐",
         "line": "七年前晋为鲁取田，今年晋侯派韩穿来说：还给齐国。",
         "quote": "（传）八年春，晋侯使韩穿来言汶阳之田，归之于齐。",
         "note": "反覆。", "hi": False},
        {"t": "春", "head": "信以行义，义以成命",
         "line": "季文子饯行私言：信、义、命，是小国所望所怀。",
         "quote": "（传）季文子饯之，私焉，曰：「……信以行义，义以成命，小国所望而怀也。信不可知，义无所立，四方诸侯，其谁不解体？」",
         "note": "立据。", "hi": True},
        {"t": "春", "head": "士也罔极，二三其德",
         "line": "引《氓》：一与一夺，还有比这更反复的吗？",
         "quote": "（传）「《诗》曰：『女也不爽，士贰其行。士也罔极，二三其德。』七年之中，一与一夺，二三孰甚焉！」",
         "note": "断。", "hi": True},
        {"t": "春", "head": "其何以长有诸侯",
         "line": "士之反复尚失配偶，霸主反复，何以长有诸侯。",
         "quote": "（传）「霸主将德是以，而二三之，其何以长有诸侯乎？」",
         "note": "霸之资产。", "hi": True},
        {"t": "春", "head": "从善如流，宜哉",
         "line": "栾书侵蔡、侵楚、侵沈，皆从知、范、韩之言；君子赞之。",
         "quote": "（传）君子曰：「从善如流，宜哉！《诗》曰：『恺悌君子，遐不作人。』求善也夫！」",
         "note": "纳言。", "hi": True},
        {"t": "夏", "head": "原、屏将为乱",
         "line": "赵庄姬因赵婴之亡，向晋侯诬告赵同、赵括；栾、郤作证。",
         "quote": "（传）晋赵庄姬为赵婴之亡故，谮之于晋侯，曰：「原、屏将为乱。」栾、郤为征。",
         "note": "家祸。", "hi": False},
        {"t": "夏", "head": "晋讨赵同、赵括",
         "line": "六月，赵氏被诛；赵武随母养在公宫，赵田给了祁奚。",
         "quote": "（传）六月，晋讨赵同、赵括。武从姬氏畜于公宫。以其田与祁奚。",
         "note": "灭族。", "hi": False},
        {"t": "夏", "head": "为善者其惧矣",
         "line": "韩厥只举两人的功与忠，说：善人无后，想做好事的人就害怕了。",
         "quote": "（传）韩厥言于晋侯曰：「成季之勋，宣孟之忠，而无后，为善者其惧矣。」",
         "note": "断。", "hi": True},
        {"t": "夏", "head": "乃立武，而反其田",
         "line": "国君立赵武为后，把田还给赵家。",
         "quote": "（传）乃立武，而反其田焉。",
         "note": "补救。", "hi": True},
        {"t": "秋", "head": "召桓公来赐公命",
         "line": "周天子遣召伯来赐鲁公命服仪物。",
         "quote": "（传）秋，召桓公来赐公命。",
         "note": "王命。", "hi": False},
        {"t": "秋", "head": "城已恶",
         "line": "巫臣过莒，站在护城河边说：这城墙坏得太厉害了！",
         "quote": "（传）与渠丘公立于池上，曰：「城已恶！」",
         "note": "警。", "hi": True},
        {"t": "秋", "head": "辟陋在夷，其孰以我为虞",
         "line": "莒君自恃偏僻：谁打我的主意？",
         "quote": "（传）莒子曰：「辟陋在夷，其孰以我为虞？」",
         "note": "自满。", "hi": False},
        {"t": "秋", "head": "勇夫重闭，况国乎",
         "line": "巫臣答：狡焉思启封疆者何国蔑有；勇士尚且层层闭户。",
         "quote": "（传）对曰：「夫狡焉思启封疆以利社稷者，何国蔑有？……勇夫重闭，况国乎？」",
         "note": "国防。", "hi": True},
        {"t": "冬", "head": "杞叔姬卒，来归自杞，故书",
         "line": "被休归回的鲁女去世，《春秋》记之，因她已归自杞。",
         "quote": "（传）冬，杞叔姬卒。来归自杞，故书。",
         "note": "出妇。", "hi": False},
        {"t": "冬", "head": "君命无贰，失信不立",
         "line": "晋命伐郯，鲁公送贿赂请缓师；士燮不受：礼无加货，事无二成。",
         "quote": "（传）文子不可，曰：「君命无贰，失信不立。礼无加货，事无二成。」",
         "note": "使命不打折。", "hi": True},
        {"t": "冬", "head": "卫人来媵共姬",
         "line": "卫人送女陪嫁共姬，礼也；同姓媵之，异姓则否。",
         "quote": "（传）卫人来媵共姬，礼也。凡诸侯嫁女，同姓媵之，异姓则否。",
         "note": "礼细。", "hi": False},
    ],
}


def build_svg():
    f = Fig("信·后·闭：三样不能缺", "cj140b-wei-shan-zhe-qi-ju")

    f.t(60, 86, "一　信：霸主的全部资产", 10.5, LG, "start")
    a = [("一与一夺", "反复"), ("二三其德", "验"),
         ("士贰其行犹丧妃耦", "喻"), ("何以长有诸侯", "断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.6, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　后：善须有继", 10.5, LG, "start")
    b = [("原屏将为乱", "谮与证"), ("讨同括而田与祁奚", "灭"),
         ("成季之勋宣孟之忠", "功"), ("为善者其惧矣", "断")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.6, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 272, "三　闭·从·成：分寸三则", 10.5, LG, "start")
    c = [("勇夫重闭况国乎", "自守"), ("从善如流", "纳言"),
         ("礼无加货事无二成", "使命"), ("同姓媵之", "礼细")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.6, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：栾书侵蔡楚获申骊、侵沈获揖初而郑伯会师攻许东门；声伯如莒逆妇；宋华元来聘共姬、公孙寿纳币；召桓公赐公命；杞叔姬卒；士燮迫鲁伐郯而季孙惧；卫人来媵共姬", 5.6, BR, "start")

    f.concl("为善者其惧矣")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj140a",
                     kicker="CJ140　图一 · 故事图",
                     nav='<a href="../ch/cj139.html">← 上一篇</a>｜<a href="../ch/cj140.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
