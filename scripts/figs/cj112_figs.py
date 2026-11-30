#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ112 双图：故事图（HTML·七次都输，然后赢了）、义理图（SVG·骄与守）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十六年：七次都输，然后赢了",
    "sub": "把败当本钱的一年",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐侯弗及盟",
         "line": "鲁君有病，请盟，齐侯不肯。",
         "quote": "（传）请盟，齐侯不肯，曰：「请俟君间。」",
         "note": "托辞也是态度。", "hi": True},
        {"t": "夏", "head": "四不视朔",
         "line": "一位国君连着四个月不上朝。",
         "quote": "（传）夏五月，公四不视朔，疾也。公使襄仲纳赂于齐侯，故盟于郪丘。",
         "note": "一盟以赂成。", "hi": True},
        {"t": "秋", "head": "有蛇自泉宫出",
         "line": "蛇出宫入都，数与先君相同。",
         "quote": "（传）有蛇自泉宫出，入于国，如先君之数。",
         "note": "妖征与夫人之薨同年。", "hi": True},
        {"t": "秋", "head": "楚大饥，四方皆至",
         "line": "戎伐西南、东南，庸率群蛮叛，麇率百濮聚。",
         "quote": "（传）楚大饥……庸人帅群蛮以叛楚，麇人率百濮聚于选，将伐楚。于是申、息之北门不启。",
         "note": "饥荒引来的不只是同情。", "hi": True},
        {"t": "秋", "head": "我能往，寇亦能往",
         "line": "有人提议迁都，蒍贾说不必。",
         "quote": "（传）楚人谋徙于阪高。蒍贾曰：「不可。我能往，寇亦能往，不如伐庸。」",
         "note": "避不是策。", "hi": True},
        {"t": "秋", "head": "百濮离居，各走其邑",
         "line": "出兵十五日，百濮散去。",
         "quote": "（传）「百濮离居，将各走其邑，谁暇谋人？」乃出师。旬有五日，百濮乃罢。",
         "note": "散敌，一吓即散。", "hi": True},
        {"t": "秋", "head": "振廪同食",
         "line": "开仓，全军上下同吃。",
         "quote": "（传）自庐以往，振廪同食。",
         "note": "饥中见众。", "hi": True},
        {"t": "秋", "head": "姑又与之遇以骄之",
         "line": "师叔：再打几场，让他骄傲。",
         "quote": "（传）师叔曰：「不可。姑又与之遇以骄之。彼骄我怒，而后可克。」",
         "note": "骄敌之术。", "hi": True},
        {"t": "秋", "head": "七遇皆北",
         "line": "七场，七场都退。",
         "quote": "（传）又与之遇，七遇皆北，唯裨、儵、鱼人实逐之。",
         "note": "败，是计划的一部分。", "hi": True},
        {"t": "秋", "head": "楚不足与战矣",
         "line": "庸国从此不再设防。",
         "quote": "（传）庸人曰：「楚不足与战矣。」遂不设备。",
         "note": "骄之极致，亡之开始。", "hi": True},
        {"t": "秋", "head": "分为二队，遂灭庸",
         "line": "楚王乘驿车到前线，两路夹击。",
         "quote": "（传）楚子乘驲，会师于临品，分为二队……秦人、巴人从楚师。群蛮从楚子盟，遂灭庸。",
         "note": "一战而国亡。", "hi": True},
        {"t": "冬", "head": "臣之而逃其难，若后君何",
         "line": "宋国弑君，一个人守着不走。",
         "quote": "（传）夫人使谓司城去公，对曰：「臣之而逃其难，若后君何？」……荡意诸死之。",
         "note": "败局里的守。", "hi": True},
    ],
}


def build_svg():
    f = Fig("七败与一死：骄与守的两面", "cj112b-bi-jiao-wo-nu-er-hou-ke-ke")

    f.t(60, 86, "一　楚之六步：自饥而霸", 10.5, LG, "start")
    a = [("不徙", "我能往寇亦能往"), ("出师", "百濮自散"),
         ("同食", "振廪"), ("骄敌", "姑与之遇"),
         ("七北", "败以为用"), ("灭庸", "二队夹击")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 106
        f.rect(x, 98, 96, 62, stroke=(OCH if i >= 4 else BR),
               fill=("#FBF3EC" if i >= 4 else "#FCFAF6"))
        f.t(x + 48, 120, h, 6.2, (OCH if i >= 4 else INK))
        f.t(x + 48, 142, n, 5.4, BR)

    f.t(60, 178, "二　宋之三态：施、算、守", 10.5, LG, "start")
    b = [("公子鲍竭粟", "私惠买国"), ("公孙寿辞官", "子为身贰"),
         ("昭公择死", "君不再为臣"), ("意诸守位", "不逃其难")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 238, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 272, "三　鲁之三事：盟、疾、妖", 10.5, LG, "start")
    c = [("阳谷请盟", "齐侯不肯"), ("郪丘之盟", "纳赂而成"),
         ("四不视朔", "君失其职"), ("蛇出泉宫", "毁台")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 6.2, INK)
        f.t(x + 71, 332, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：声姜薨；秦人巴人从楚师、群蛮从楚子盟；宋文公即位，须为司城、荡虺为司马", 7.0, BR, "start")

    f.concl("彼骄我怒，而后可克")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj112a",
                     kicker="CJ112　图一 · 故事图",
                     nav='<a href="../ch/cj111.html">← 上一篇</a>｜<a href="../ch/cj112.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
