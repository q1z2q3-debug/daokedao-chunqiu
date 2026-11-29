#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ057 双图：故事图（HTML·一扇没有关的门）、义理图（SVG·名/位/疑/礼）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "庄公二十八年：一扇没有关的门",
    "sub": "不设防，有时比设防更强",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "齐侯伐卫，败卫师",
         "line": "以王命为名，出兵伐卫。",
         "quote": "（传）二十八年春，齐侯伐卫，战，败卫师。",
         "note": "名义先立。", "hi": True},
        {"t": "春", "head": "数之以王命，取赂而还",
         "line": "责备完了，收了贿赂回来。",
         "quote": "（传）数之以王命，取赂而还。",
         "note": "顺序就是判词：名义在前，实利在后。", "hi": True},
        {"t": "春", "head": "晋献公娶于贾，无子",
         "line": "烝于齐姜，生申生；娶二女于戎，生重耳、夷吾。",
         "quote": "（传）晋献公娶于贾，无子。烝于齐姜，生秦穆夫人及大子申生。",
         "note": "「烝」字，史笔之贬。", "hi": True},
        {"t": "春", "head": "伐骊戎，骊戎男女以骊姬，生奚齐",
         "line": "其娣生卓子。",
         "quote": "（传）晋伐骊戎，骊戎男女以骊姬，归，生奚齐，其娣生卓子。",
         "note": "以女免祸，小国常态。", "hi": True},
        {"t": "春", "head": "骊姬嬖，赂外嬖梁五与东关嬖五",
         "line": "不谗、不哭，先贿赂两个人。",
         "quote": "（传）骊姬嬖，欲立其子，赂外嬖梁五与东关嬖五。",
         "note": "她用的是政治手段。", "hi": True},
        {"t": "春", "head": "二五之言：宗邑无主则民不威，疆埸无主则启戎心",
         "line": "请让大子、重耳、夷吾去守边。",
         "quote": "（传）「曲沃，君之宗也；蒲与二屈，君之疆也，不可以无主……」",
         "note": "把一个人赶走，最好给他一个不能不去的位置。", "hi": True},
        {"t": "夏", "head": "使大子居曲沃，重耳居蒲城，夷吾居屈",
         "line": "三个继承人，三个边邑。",
         "quote": "（传）夏，使大子居曲沃，重耳居蒲城，夷吾居屈。",
         "note": "政变靠位置，不靠兵。", "hi": True},
        {"t": "夏", "head": "群公子皆鄙，唯二姬之子在绛",
         "line": "一句话写完一个国家的未来。",
         "quote": "（传）群公子皆鄙，唯二姬之子在绛。",
         "note": "都城只留宠姬之子。", "hi": True},
        {"t": "夏", "head": "二五卒与骊姬谮群公子而立奚齐，晋人谓之「二五耦」",
         "line": "并肩者，同心为奸。",
         "quote": "（传）二五卒与骊姬谮群公子而立奚齐，晋人谓之「二五耦」。",
         "note": "史家引俗语，比议论更准。", "hi": True},
        {"t": "夏", "head": "子元蛊文夫人，为馆于宫侧而振万",
         "line": "军舞用在私情，名分先坏。",
         "quote": "（传）楚令尹子元欲蛊文夫人，为馆于其宫侧而振万焉。",
         "note": "他先坏了自己的名。", "hi": True},
        {"t": "夏", "head": "夫人泣：不寻诸仇雠，而于未亡人之侧",
         "line": "「妇人不忘袭仇，我反忘之！」",
         "quote": "（传）夫人闻之，泣曰：「……不亦异乎！」",
         "note": "一句话，让他脸红，也让他出兵。", "hi": True},
        {"t": "秋", "head": "子元以车六百乘伐郑，入于桔柣之门，及逵市",
         "line": "兵已至城下之市。",
         "quote": "（传）秋，子元以车六百乘伐郑，入于桔柣之门。",
         "note": "来势极盛。", "hi": True},
        {"t": "秋", "head": "县门不发，楚言而出：郑有人焉",
         "line": "内城悬门没有放下。",
         "quote": "（传）县门不发，楚言而出。子元曰：「郑有人焉。」",
         "note": "他输给了自己的想象。", "hi": True},
        {"t": "冬", "head": "楚幕有乌；告籴于齐，礼也；邑曰筑",
         "line": "帐上栖乌，示营已空；乱世仍记小礼。",
         "quote": "（传）谍告曰：「楚幕有乌。」乃止。冬，饥。臧孙辰告籴于齐，礼也。",
         "note": "一个间谍抵一支军。", "hi": True},
    ],
}


def build_svg():
    f = Fig("县门不发，郑有人焉", "cj057b-xian-men-bu-fa")

    f.t(60, 86, "一　名：先数王命，后取赂", 10.5, LG, "start")
    a = [("齐伐卫，败卫师", "以王命为名"), ("数之以王命", "名义在前"), ("取赂而还", "实利在后")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.8, (OCH if i == 2 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 2 else BR))

    f.t(60, 178, "二　位：把继承人放到远处", 10.5, LG, "start")
    b = [("赂二五，托辞边防", "宗邑疆埸不可无主"), ("大子曲沃，二公子蒲、屈", "三人三边"),
         ("群公子皆鄙，二姬子在绛", "都城只余宠子")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 212
        f.rect(x, 190, 196, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 98, 212, h, (6.5 if i == 1 else 6.6), (OCH if i == 1 else INK))
        f.t(x + 98, 238, n, 6.8, (OCH if i == 1 else BR))

    f.t(60, 272, "三　疑：不关门，敌自退", 10.5, LG, "start")
    c = [("六百乘入桔柣，及逵市", "兵临城下"), ("县门不发，楚言而出", "示以不惧"),
         ("郑有人焉；幕有乌", "疑则退，见则止")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 306, h, 6.6, INK)
        f.t(x + 98, 332, n, 6.8, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "乱世仍记小礼：臧孙辰告籴于齐，礼也；邑曰筑，都曰城——五个字的分量重于一场胜仗", 7.6, BR, "start")

    f.concl("县门不发，郑有人焉")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj057a",
                     kicker="CJ057　图一 · 故事图",
                     nav='<a href="../ch/cj056.html">← 上一篇</a>｜<a href="../ch/cj057.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
