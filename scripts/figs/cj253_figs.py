#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ253 双图：故事图（HTML·你怎么这么胖）、义理图（SVG·君无戏言）三带。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公二十五年：你怎么这么胖",
    "sub": "二十五年夏五月庚辰卫侯出奔宋 · 为灵台于藉圃与诸大夫饮酒 · 褚师声子袜而登席 · 公戟其手曰必断而足 · 今日幸而后亡 · 夺南氏邑夺司寇亥政 · 久役三匠 · 优狡盟拳弥 · 因三匠与拳弥以作乱 · 使拳弥入于公宫 · 众怒难犯休而易间也 · 请适城鉏以鉤越 · 载宝以归 · 因祝史挥以侵卫 · 懿子请逐挥 · 使如越请师 · 六月公至自越 · 逆于五梧 · 何肥也 · 是食言多矣能无肥乎 · 公与大夫始有恶",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "台", "head": "卫侯为灵台于藉圃，与诸大夫饮酒",
         "line": "一场酒，一只袜子。",
         "quote": "（传）二十五年夏五月庚辰，卫侯出奔宋。卫侯为灵台于藉圃，与诸大夫饮酒焉。",
         "note": "宴。", "hi": True},
        {"t": "台", "head": "褚师声子袜而登席 · 臣有疾，是以不敢",
         "line": "登席脱袜是礼；他脚有病，不敢脱，还说明了原因。",
         "quote": "（传）褚师声子袜而登席。公怒。辞曰：「臣有疾，异于人。若见之，君将哕之，是以不敢。」",
         "note": "礼。", "hi": True},
        {"t": "台", "head": "公戟其手，曰：必断而足",
         "line": "君之失，常先失于口。",
         "quote": "（传）公愈怒。大夫辞之，不可。褚师出，公戟其手，曰：「必断而足。」",
         "note": "詈。", "hi": True},
        {"t": "台", "head": "褚师与司寇亥乘，曰：今日幸而后亡",
         "line": "一句威胁，把大夫变成了逃亡预备者。",
         "quote": "（传）闻之，褚师与司寇亥乘，曰：「今日幸而后亡。」",
         "note": "惧。", "hi": True},
        {"t": "乱", "head": "夺南氏邑，夺司寇亥政，纳懿子之车于池",
         "line": "夺、扔、辱——账一笔笔列出来。",
         "quote": "（传）公之入也，夺南氏邑，而夺司寇亥政。公使侍人纳公文懿子之车于池。",
         "note": "积。", "hi": True},
        {"t": "乱", "head": "久役三匠，优狡盟拳弥而甚近信之",
         "line": "五件小事，凑成一次政变。",
         "quote": "（传）公使三匠久。公使优狡盟拳弥，而甚近信之。",
         "note": "近。", "hi": True},
        {"t": "乱", "head": "使拳弥入于公宫，自大子疾之宫噪以攻公",
         "line": "内应进了宫，外面鼓噪起来。",
         "quote": "（传）故褚师比、公孙弥牟、公文要、司寇亥、司徒期因三匠与拳弥以作乱……使拳弥入于公宫，而自大子疾之宫噪以攻公。",
         "note": "变。", "hi": True},
        {"t": "乱", "head": "众怒难犯，休而易间也",
         "line": "劝国君不要抵抗的，正是那个要他走的人。",
         "quote": "（传）弥援其手，曰：「……当今不可，众怒难犯，休而易间也。」",
         "note": "诳。", "hi": True},
        {"t": "乱", "head": "请适城鉏以鉤越 · 请速，自我始 · 乃载宝以归",
         "line": "一路替你想，一路把你送出去，最后把宝器运回都城。",
         "quote": "（传）将适蒲……将适鄄……将适泠，弥曰：「鲁不足与，请适城鉏以鉤越，越有君。」乃适城鉏。弥曰：「卫盗不可知也，请速，自我始。」乃载宝以归。",
         "note": "夺。", "hi": True},
        {"t": "肥", "head": "六月公至自越，逆于五梧 · 武伯曰：何肥也",
         "line": "当着国君的面，讥笑替他驾车的人。",
         "quote": "（传）六月，公至自越。季康子、孟武伯逆于五梧。……武伯为祝，恶郭重，曰：「何肥也！」",
         "note": "讥。", "hi": True},
        {"t": "肥", "head": "是食言多矣，能无肥乎 · 公与大夫始有恶",
         "line": "一句玩笑，把酒席变成了清算。",
         "quote": "（传）公曰：「是食言多矣，能无肥乎？」饮酒不乐，公与大夫始有恶。",
         "note": "隙。", "hi": True},
    ],
}


def build_svg():
    f = Fig("台、宝、肥", "cj253b-shi-yan-duo-yi")

    def band(y0, items, hi_idx=(), w=153, step=161, hs=7.2, ns=8.6):
        for i, (h, n) in enumerate(items):
            x = 60 + i * step
            och = (i in hi_idx)
            f.rect(x, y0, w, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + w / 2, y0 + 25, h, hs, (OCH if och else INK))
            f.t(x + w / 2, y0 + 45, n, ns, (OCH if och else BR))

    f.t(60, 84, "一 台：一只袜子", 10.5, LG, "start")
    band(94, [("藉圃饮酒", "宴"), ("袜而登席", "礼"),
              ("必断而足", "詈"), ("今日幸而后亡", "惧")])

    f.t(60, 172, "二 宝：叛徒选路", 10.5, LG, "start")
    band(182, [("夺邑夺政", "积"), ("久役三匠", "近"),
               ("噪以攻公", "变"), ("众怒难犯", "诳"),
               ("载宝以归", "夺")], (3,), w=121, step=129, hs=6.8, ns=8.6)

    f.t(60, 260, "三 肥：君无戏言", 10.5, LG, "start")
    band(270, [("五梧之宴", "宴"), ("武伯何肥", "讥"),
               ("季孙请饮彘", "转"), ("食言多矣", "隙")], (3,))

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "卫侯「必断而足」以私怒为公令，哀公「食言多矣」以公事为私嘲——两句都在酒席上，都当众说。", 5.6, BR, "start")
    f.t(76, 364, "离你最近的人，替你选路的人，也就是决定你去哪的人。", 5.6, BR, "start")

    f.concl("是食言多矣，能无肥乎")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj253a",
                     kicker="CJ253　图一 · 故事图",
                     nav='<a href="../ch/cj252.html">← 上一篇</a>｜<a href="../ch/cj253.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
