#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ049 双图：故事图（HTML·等了一年）、义理图（SVG·断援/取器/观乐）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十年：等了一年",
    "sub": "先和后兵，先断外援后入户；等到对方把破绽奏在乐声里",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "郑伯和王室，不克",
         "line": "他先试「和」：王与王子，同姓之亲，何必动兵。",
         "quote": "（传）二十年春，郑伯和王室，不克。",
         "note": "能「和」时不用兵，不能「和」时才用兵。", "hi": True},
        {"t": "春", "head": "执燕仲父",
         "line": "第一手不是打子颓，是抓燕君。",
         "quote": "（传）执燕仲父。",
         "note": "上年「卫师、燕师伐周」，卫与燕是子颓的两条腿。", "hi": True},
        {"t": "夏", "head": "郑伯遂以王归",
         "line": "「遂」字继事：调不成，就换法子。",
         "quote": "（传）夏，郑伯遂以王归。",
         "note": "奉王归郑，一半是忠，一半是势。", "hi": True},
        {"t": "夏", "head": "王处于栎",
         "line": "天子住在郑国的一个邑里。",
         "quote": "（传）王处于栎。",
         "note": "一个「处」字，见天子无都而寄食于诸侯。", "hi": True},
        {"t": "秋", "head": "王及郑伯入于邬",
         "line": "先至邬，再向成周。",
         "quote": "（传）秋，王及郑伯入于邬。",
         "note": "邬是周邑，去王城一步。", "hi": True},
        {"t": "秋", "head": "遂入成周，取其宝器而还",
         "line": "救王的手，同时搬走了周室的宝器。",
         "quote": "（传）遂入成周，取其宝器而还。",
         "note": "史家不置评，只记事实——不评比评更重。", "hi": True},
        {"t": "冬", "head": "王子颓享五大夫",
         "line": "设宴款待那五位拥立他的大夫。",
         "quote": "（传）冬，王子颓享五大夫。",
         "note": "坐上了位子，第一件事是请客。", "hi": True},
        {"t": "冬", "head": "乐及遍舞",
         "line": "云门、大咸、大韶、大夏、大濩、大武，六代奏遍。",
         "quote": "（传）乐及遍舞。",
         "note": "争位尚可退，僭乐不可退——他已忘了自己不是天子。", "hi": True},
        {"t": "冬", "head": "郑伯闻之，见虢叔",
         "line": "他不在局中，所以看得清。",
         "quote": "（传）郑伯闻之，见虢叔曰……",
         "note": "等的人看得清。", "hi": True},
        {"t": "断", "head": "「哀乐失时，殃咎必至」",
         "line": "不是天罚，是人心的序已经乱了。",
         "quote": "（传）寡人闻之，哀乐失时，殃咎必至。",
         "note": "祸不至，而事已去。", "hi": True},
        {"t": "断", "head": "「临祸忘忧，忧必及之」",
         "line": "接着一句：「盍纳王乎？」",
         "quote": "（传）临祸忘忧，忧必及之。盍纳王乎？",
         "note": "忧不是天降的，是从「忘」里长出来的。", "hi": True},
        {"t": "断", "head": "虢公曰：「寡人之愿也」",
         "line": "看破的人与想动的人，一拍即合。",
         "quote": "（传）虢公曰：「寡人之愿也。」",
         "note": "明年「同伐王城」，根在这里。", "hi": True},
    ],
}


def build_svg():
    f = Fig("临祸忘忧，忧必及之", "cj049b-lin-huo-wang-you")

    f.t(60, 86, "一　断援：先剪外，后图内", 10.5, LG, "start")
    a = [("和王室，不克", "先试「和」"), ("执燕仲父", "断子颓之臂"), ("以王归，处栎", "王入郑手")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 122, h, 8.0, INK)
        f.t(x + 98, 146, n, 7.0, BR)

    f.t(60, 178, "二　取器：义与利同手", 10.5, LG, "start")
    b = [("入于邬", "王与郑伯同至周邑"), ("入成周", "直入王都"), ("取其宝器而还", "器归郑，王室空")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 214, h, (7.2 if i == 2 else 8.0), (OCH if i == 2 else INK))
        f.t(x + 98, 238, n, 6.8, (OCH if i == 2 else BR))

    f.t(60, 272, "三　观乐：祸的形状在声里", 10.5, LG, "start")
    c = [("享五大夫", "宴其党"), ("乐及遍舞", "六代俱备，僭天子"), ("断言乐祸，与虢定谋", "盍纳王乎")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 308, h, 7.4, (OCH if i == 1 else INK))
        f.t(x + 98, 332, n, 6.7, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "败不在兵，先在声：一个人怎么用他手里的好日子，别人就看得出他还剩几天", 8.0, BR, "start")

    f.concl("临祸忘忧，忧必及之")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj049a",
                     kicker="CJ049　图一 · 故事图",
                     nav='<a href="../ch/cj048.html">← 上一篇</a>｜<a href="../ch/cj049.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
