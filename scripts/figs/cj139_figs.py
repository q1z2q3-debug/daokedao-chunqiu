#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ139 双图：故事图（HTML·十五辆战车）、义理图（SVG·一岁七奔命）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公七年：十五辆战车",
    "sub": "巫臣报仇 · 教之叛楚 · 一年七次奔命",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "鼷鼠食郊牛角",
         "line": "小鼠咬坏郊牛之角，改卜一牛；又咬，于是免牛。",
         "quote": "（经）鼷鼠食郊牛角，改卜牛。鼷鼠又食其角，乃免牛。",
         "note": "礼之穷。", "hi": False},
        {"t": "春", "head": "吴伐郯，郯成",
         "line": "东南一只小国来敲门，郯国讲和。",
         "quote": "（传）七年春，吴伐郯，郯成。",
         "note": "东南起。", "hi": False},
        {"t": "春", "head": "中国不振旅，蛮夷入伐",
         "line": "季文子叹：华夏不修兵，蛮夷打进来而无人忧恤。",
         "quote": "（传）季文子曰：「中国不振旅，蛮夷入伐，而莫之或恤，无吊者也夫！」",
         "note": "失责。", "hi": True},
        {"t": "春", "head": "有上不吊，其谁不受乱",
         "line": "引《节南山》：上有霸主而不善，谁不受乱。",
         "quote": "（传）「《诗》曰：『不吊昊天，乱靡有定。』……有上不吊，其谁不受乱？吾亡无日矣！」",
         "note": "霸主之德。", "hi": True},
        {"t": "春", "head": "知惧如是，斯不亡矣",
         "line": "君子只给一句评：能这样怕，就不会亡。",
         "quote": "（传）君子曰：「知惧如是，斯不亡矣。」",
         "note": "清醒。", "hi": True},
        {"t": "秋", "head": "囚郧公钟仪，献诸晋",
         "line": "楚子重伐郑，郑人围楚军，擒郧公钟仪献晋。",
         "quote": "（传）郑共仲、侯羽军楚师，囚郧公钟仪，献诸晋。",
         "note": "献俘。", "hi": False},
        {"t": "秋", "head": "同盟于马陵，寻虫牢之盟",
         "line": "八国同盟马陵，为寻虫牢旧盟、且莒服之故。",
         "quote": "（传）八月，同盟于马陵，寻虫牢之盟，且莒服故也。",
         "note": "寻盟。", "hi": False},
        {"t": "秋", "head": "请取申、吕以为赏田",
         "line": "子重请把申、吕之地作赏田，楚王已许。",
         "quote": "（传）子重请取于申、吕以为赏田，王许之。",
         "note": "赏源。", "hi": False},
        {"t": "秋", "head": "是以为赋，以御北方",
         "line": "巫臣拦：申吕之所以为邑，正因此地出兵赋御北；赏私则无申吕。",
         "quote": "（传）申公巫臣曰：「不可。此申、吕所以邑也，是以为赋，以御北方。若取之，是无申、吕也。晋、郑必至于汉。」",
         "note": "国防。", "hi": True},
        {"t": "秋", "head": "杀巫臣之族，而分其室",
         "line": "共王即位，子重、子反杀巫臣全族，分其家财。",
         "quote": "（传）及共王即位，子重、子反杀巫臣之族子阎、子荡及清尹弗忌及襄老之子黑要，而分其室。",
         "note": "灭族。", "hi": False},
        {"t": "秋", "head": "余必使尔罢于奔命以死",
         "line": "巫臣自晋寄书二人，只一句誓。",
         "quote": "（传）巫臣自晋遗二子书，曰：「尔以谗慝贪惏事君，而多杀不辜。余必使尔罢于奔命以死。」",
         "note": "立誓。", "hi": True},
        {"t": "秋", "head": "请使于吴",
         "line": "巫臣请出使吴国，晋侯许之；吴王寿梦喜欢他。",
         "quote": "（传）巫臣请使于吴，晋侯许之。吴子寿梦说之。乃通吴于晋。",
         "note": "找杠杆。", "hi": False},
        {"t": "秋", "head": "两之一卒适吴，舍偏两之一",
         "line": "带去三十乘，留下十五乘给吴国。",
         "quote": "（传）以两之一卒适吴，舍偏两之一焉。",
         "note": "十五乘。", "hi": False},
        {"t": "秋", "head": "教乘车、教战陈、教叛楚",
         "line": "送射手御者，把乘车、阵法、叛楚三样本事教给吴。",
         "quote": "（传）与其射御，教吴乘车，教之战陈，教之叛楚。",
         "note": "杠杆。", "hi": True},
        {"t": "秋", "head": "置其子狐庸为行人",
         "line": "留儿子在吴做行人，让这套教法有人长期接着做。",
         "quote": "（传）置其子狐庸焉，使为行人于吴。",
         "note": "常驻。", "hi": False},
        {"t": "冬", "head": "一岁七奔命",
         "line": "吴伐楚、伐巢、伐徐；马陵会时吴入州来，子重自郑奔救。",
         "quote": "（传）吴始伐楚，伐巢、伐徐。子重奔命。马陵之会，吴入州来，子重自郑奔命。子重、子反于是乎一岁七奔命。",
         "note": "验。", "hi": True},
        {"t": "冬", "head": "吴始大，通吴于上国",
         "line": "属楚的蛮夷被吴尽取，吴自此与中原通好。",
         "quote": "（传）蛮夷属于楚者，吴尽取之，是以始大，通吴于上国。",
         "note": "变局。", "hi": True},
        {"t": "冬", "head": "孙林父出奔晋，晋反戚",
         "line": "卫定公厌恶孙林父，他奔晋；卫侯赴晋，晋归还戚邑。",
         "quote": "（传）卫定公恶孙林父。冬，孙林父出奔晋。卫侯如晋，晋反戚焉。",
         "note": "奔与还。", "hi": False},
    ],
}


def build_svg():
    f = Fig("吊·赋·教：三样失守与一样得手", "cj139b-yi-sui-qi-ben-ming")

    f.t(60, 86, "一　无吊：霸主失德", 10.5, LG, "start")
    a = [("中国不振旅", "不修兵"), ("蛮夷入伐而莫恤", "无人担"),
         ("有上不吊", "失德"), ("知惧如是斯不亡", "清醒")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.6, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　赋：赏源即防线", 10.5, LG, "start")
    b = [("取申吕为赏田", "赏"), ("是以为赋以御北方", "国防"),
         ("晋郑必至于汉", "后果"), ("杀族分室", "结仇")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.6, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　教：十五乘之杠杆", 10.5, LG, "start")
    c = [("舍偏两之一", "十五乘"), ("教乘车教战陈", "本事"),
         ("教之叛楚", "断"), ("一岁七奔命", "验")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i in (2, 3) else BR),
               fill=("#FBF3EC" if i in (2, 3) else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.6, (OCH if i in (2, 3) else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i in (2, 3) else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：鼷鼠两食郊牛角而免牛、不郊犹三望；吴伐郯而郯成；郑子良相成公如晋拜师；楚子重伐郑师于氾，郑囚郧公钟仪献晋；马陵同盟寻虫牢之盟；冬大雩；孙林父出奔晋而晋反戚", 5.6, BR, "start")

    f.concl("一岁七奔命")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj139a",
                     kicker="CJ139　图一 · 故事图",
                     nav='<a href="../ch/cj138.html">← 上一篇</a>｜<a href="../ch/cj139.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
