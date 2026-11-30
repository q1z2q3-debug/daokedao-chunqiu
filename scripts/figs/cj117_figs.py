#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ117 双图：故事图（HTML·九只鼎有多重）、义理图（SVG·在德不在鼎）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公三年：九只鼎有多重",
    "sub": "一头牛、九只鼎、一朵兰花",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "郊牛之口伤",
         "line": "祭天的牛伤了嘴，换一头，又死。",
         "quote": "（经）三年，春，王正月，郊牛之口伤，改卜牛，牛死，乃不郊。犹三望。",
         "note": "小处告凶，大事宁废。", "hi": True},
        {"t": "春", "head": "不郊亦无望，可也",
         "line": "不祭天，却还祭山川。",
         "quote": "（传）三年春，不郊而望，皆非礼也。望，郊之属也。不郊亦无望，可也。",
         "note": "礼不可拆零。", "hi": True},
        {"t": "春", "head": "郑及晋平，士会入盟",
         "line": "郑在两大之间，年年换盟。",
         "quote": "（传）晋侯伐郑，及郔。郑及晋平，士会入盟。",
         "note": "两属之国。", "hi": False},
        {"t": "春", "head": "观兵于周疆",
         "line": "楚军到洛水边，列队给周天子看。",
         "quote": "（传）楚子伐陆浑之戎，遂至于洛，观兵于周疆。定王使王孙满劳楚子。",
         "note": "力先于辞。", "hi": True},
        {"t": "春", "head": "问鼎之大小轻重",
         "line": "楚王问的不是器，是周的虚实。",
         "quote": "（传）楚子问鼎之大小轻重焉。",
         "note": "一问定一年之重。", "hi": True},
        {"t": "春", "head": "在德不在鼎",
         "line": "王孙满把秤，从器物换到人。",
         "quote": "（传）对曰：「在德不在鼎。昔夏之方有德也，远方图物，贡金九牧，铸鼎象物。」",
         "note": "换秤。", "hi": True},
        {"t": "春", "head": "虽小重，虽大轻",
         "line": "德好的时候，鼎小也搬不动。",
         "quote": "（传）「德之休明，虽小，重也。其奸回昏乱，虽大，轻也。」",
         "note": "分量与体量反比。", "hi": True},
        {"t": "春", "head": "未可问也",
         "line": "周德衰了，天命没改——还不能问。",
         "quote": "（传）「周德虽衰，天命未改，鼎之轻重，未可问也。」",
         "note": "一只手收了回去。", "hi": True},
        {"t": "秋", "head": "尽逐武、穆之族",
         "line": "宋国内争，武氏主谋，逐族出境。",
         "quote": "（传）宋文公即位，三年，杀母弟须及昭公子，武氏之谋也。……尽逐武、穆之族。",
         "note": "内争引外师。", "hi": False},
        {"t": "秋", "head": "宋师围曹",
         "line": "被逐的族带曹兵攻宋，宋转而围曹。",
         "quote": "（传）武、穆之族以曹师伐宋。秋，宋师围曹，报武氏之乱也。",
         "note": "邻国来收账。", "hi": True},
        {"t": "冬", "head": "梦天使与己兰",
         "line": "燕姞梦见祖先递来一朵兰花。",
         "quote": "（传）初，郑文公有贱妾曰燕姞，梦天使与己兰，曰：「余为伯儵。……以兰有国香，人服媚之如是。」",
         "note": "身世之信。", "hi": True},
        {"t": "冬", "head": "刈兰而卒",
         "line": "他说：兰死，我也该死，我是兰生的。",
         "quote": "（传）穆公有疾，曰：「兰死，吾其死乎，吾所以生也。」刈兰而卒。",
         "note": "为一句自己的话而死。", "hi": True},
    ],
}


def build_svg():
    f = Fig("德与鼎：一年之内的三杆秤", "cj117b-zai-de-bu-zai-ding")

    f.t(60, 86, "一　郊与望：礼之整", 10.5, LG, "start")
    a = [("郊牛口伤", "三告乃废"), ("改卜牛死", "牲死礼废"),
         ("犹三望", "郊之属也"), ("无望，可也", "礼不可拆")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 6.2, INK)
        f.t(x + 71, 146, n, 6.2, BR)

    f.t(60, 178, "二　问鼎：德与器", 10.5, LG, "start")
    b = [("观兵周疆", "力先于辞"), ("问鼎轻重", "问位虚实"),
         ("在德不在鼎", "器可迁德不迁"), ("虽大亦轻", "德坏则轻")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.0, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 5.4, (OCH if i == 2 else BR))

    f.t(60, 272, "三　兰与命：信与生", 10.5, LG, "start")
    c = [("梦兰", "伯儵之赐"), ("征兰", "以兰为信"),
         ("姬姞相耦", "其裔必蕃"), ("刈兰而卒", "兰死吾死")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.2, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.2, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：晋伐郑及郔而郑平、士会入盟；楚人侵郑，郑即晋；赤狄侵齐；宋逐武、穆之族而以曹师伐宋，宋师围曹报之", 6.4, BR, "start")

    f.concl("在德不在鼎")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj117a",
                     kicker="CJ117　图一 · 故事图",
                     nav='<a href="../ch/cj116.html">← 上一篇</a>｜<a href="../ch/cj117.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
