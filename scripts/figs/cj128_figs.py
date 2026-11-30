#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ128 双图：故事图（HTML·一个没有打招呼的使者）、义理图（SVG·不假道）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十四年：一个没有打招呼的使者",
    "sub": "「不假道」三个字，围了一座城",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "孔达缢而死",
         "line": "上一年那句「我则死之」，今年兑现了。",
         "quote": "（传）十四年春，孔达缢而死。卫人以说于晋而免。",
         "note": "一死换一国。", "hi": True},
        {"t": "春", "head": "以为成劳，复室其子",
         "line": "国家把他的死记成功劳，替他儿子成家承职。",
         "quote": "（传）卫人以为成劳，复室其子，使复其位。",
         "note": "国有记。", "hi": False},
        {"t": "夏", "head": "示之以整，使谋而来",
         "line": "晋侯伐郑不战，只阅兵给人看。",
         "quote": "（传）告于诸侯，蒐焉而还。中行桓子之谋也，曰：「示之以整，使谋而来。」",
         "note": "省力的威慑。", "hi": True},
        {"t": "夏", "head": "无假道于宋",
         "line": "楚王给使者一条路，和他一句不许打招呼的话。",
         "quote": "（传）楚子使申舟聘于齐，曰：「无假道于宋。」",
         "note": "最小的礼。", "hi": True},
        {"t": "夏", "head": "郑昭宋聋，晋使不害",
         "line": "申舟知道自己回不来，还是去了。",
         "quote": "（传）申舟……曰：「郑昭宋聋，晋使不害，我则必死。」王曰：「杀女，我伐之。」见犀而行。",
         "note": "知死而行。", "hi": True},
        {"t": "夏", "head": "过我而不假道，鄙我也",
         "line": "华元一句话，把一次过境说成了亡国。",
         "quote": "（传）华元曰：「过我而不假道，鄙我也。鄙我，亡也。」",
         "note": "身份之争。", "hi": True},
        {"t": "夏", "head": "亡一也",
         "line": "杀也亡，不杀也亡，他选了一样是亡的那条。",
         "quote": "（传）「杀其使者必伐我，伐我亦亡也。亡一也。」乃杀之。",
         "note": "算式。", "hi": True},
        {"t": "夏", "head": "屦及于窒皇",
         "line": "甩袖就走，鞋、剑、车三样一路追着送。",
         "quote": "（传）楚子闻之，投袂而起，屦及于窒皇，剑及于寝门之外，车及于蒲胥之市。",
         "note": "怒之速。", "hi": True},
        {"t": "秋", "head": "楚子围宋",
         "line": "九月，大军围城。这一围，就是很久。",
         "quote": "（经）秋九月，楚子围宋。",
         "note": "引线成火。", "hi": True},
        {"t": "冬", "head": "怀必贪，贪必谋人",
         "line": "公孙归父谈鲁乐，晏桓子断其必亡。",
         "quote": "（传）桓子告高宣子曰：「子家其亡乎，怀于鲁矣。怀必贪，贪必谋人，谋人，人亦谋己。」",
         "note": "堕落之链。", "hi": True},
        {"t": "冬", "head": "诛而荐贿，则无及也",
         "line": "孟献子劝君：礼要在平时送。",
         "quote": "（传）孟献子曰：「……谋其不免也。诛而荐贿，则无及也。今楚在宋，公其图之。」",
         "note": "时效。", "hi": True},
    ],
}


def build_svg():
    f = Fig("礼之细：一使过境与一城被围", "cj128b-bu-jia-dao")

    f.t(60, 86, "一　假道：最小的礼，最硬的账", 10.5, LG, "start")
    a = [("无假道于宋", "径过不告"), ("郑昭宋聋", "国情之判"),
         ("见犀而行", "托孤"), ("鄙我，亡也", "身份被伤")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　亡一也：没有第三个选项", 10.5, LG, "start")
    b = [("不杀则亡", "鄙我"), ("杀之亦亡", "必伐我"),
         ("亡一也", "择最小"), ("投袂而起", "屦剑车三追")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.0, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　谋其不免：礼的时效", 10.5, LG, "start")
    c = [("聘而献物", "庭实旅百"), ("朝而献功", "容貌采章"),
         ("诛而荐贿", "则无及也"), ("怀必贪", "贪必谋人")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：孔达缢而死而卫以说于晋免、复室其子使复其位；晋蒐示整而使郑自谋而来，郑使子张代子良于楚；曹伯寿卒而葬曹文公；公孙归父会齐侯于穀；孟献子劝鲁早图楚在宋", 6.0, BR, "start")

    f.concl("不假道")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj128a",
                     kicker="CJ128　图一 · 故事图",
                     nav='<a href="../ch/cj127.html">← 上一篇</a>｜<a href="../ch/cj128.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
