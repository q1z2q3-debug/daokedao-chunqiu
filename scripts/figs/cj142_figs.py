#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ142 双图：故事图（HTML·一锅新麦）、义理图（SVG·不食新矣）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公十年：一锅新麦",
    "sub": "晋景公梦厉 · 桑田巫三字 · 病入膏肓",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "籴茷如楚报聘",
         "line": "晋侯派籴茷去楚，回报上年楚太宰子商之聘。",
         "quote": "（传）十年春，晋侯使籴茷如楚，报大宰子商之使也。",
         "note": "报聘。", "hi": False},
        {"t": "春", "head": "卫子叔黑背侵郑",
         "line": "卫国出兵侵郑，是奉晋国之命。",
         "quote": "（传）卫子叔黑背侵郑，晋命也。",
         "note": "晋命。", "hi": False},
        {"t": "春", "head": "郑人立君，执一人何益",
         "line": "郑国两度易君，子如奔许；栾武子主张伐郑归其君以求成。",
         "quote": "（传）栾武子曰：「郑人立君，我执一人焉，何益？不如伐郑而归其君，以求成焉。」",
         "note": "权术。", "hi": False},
        {"t": "夏", "head": "晋立太子州蒲",
         "line": "晋侯有疾，五月立太子州蒲为君，会诸侯伐郑；郑赂襄钟、盟修泽、子驷为质，郑伯归。",
         "quote": "（传）五月，晋立大子州蒲以为君，而会诸侯伐郑。郑子罕赂以襄钟，子然盟于修泽，子驷为质。辛巳，郑伯归。",
         "note": "易君。", "hi": False},
        {"t": "梦", "head": "被发及地，搏膺而踊",
         "line": "晋侯梦见大厉鬼，长发拖地，捶胸跳跃。",
         "quote": "（传）晋侯梦大厉，被发及地，搏膺而踊。",
         "note": "起。", "hi": True},
        {"t": "梦", "head": "杀余孙，不义",
         "line": "鬼说：你杀我子孙不义，我已得上天准许。",
         "quote": "（传）曰：「杀余孙，不义。余得请于帝矣！」",
         "note": "冤。", "hi": True},
        {"t": "梦", "head": "坏大门及寝门而入",
         "line": "撞坏大门寝门而入，公入于室，又坏户。",
         "quote": "（传）坏大门及寝门而入。公惧，入于室。又坏户。",
         "note": "逼近。", "hi": True},
        {"t": "梦", "head": "巫言如梦",
         "line": "醒召桑田巫，巫所述与梦境一模一样。",
         "quote": "（传）公觉，召桑田巫。巫言如梦。",
         "note": "证。", "hi": True},
        {"t": "梦", "head": "不食新矣",
         "line": "问会怎样，巫答三个字：吃不到新麦了。",
         "quote": "（传）公曰：「何如？」曰：「不食新矣。」",
         "note": "谶。", "hi": True},
        {"t": "病", "head": "秦伯使医缓为之",
         "line": "病重，向秦求医，秦伯派名医缓来。",
         "quote": "（传）公疾病，求医于秦。秦伯使医缓为之。",
         "note": "求实。", "hi": False},
        {"t": "病", "head": "居肓之上，膏之下",
         "line": "医未至，公梦病化二竖子：躲到肓上膏下，他能怎样？",
         "quote": "（传）其一曰：「居肓之上，膏之下，若我何？」",
         "note": "深处。", "hi": True},
        {"t": "病", "head": "攻之不可，达之不及",
         "line": "医缓一语断然：灸不能，针不及，药不到，不可为。",
         "quote": "（传）医至，曰：「疾不可为也。在肓之上，膏之下，攻之不可，达之不及，药不至焉，不可为也。」",
         "note": "判。", "hi": True},
        {"t": "病", "head": "良医也，厚礼而归",
         "line": "公不怒，赞一句「良医也」，厚礼送归。",
         "quote": "（传）公曰：「良医也。」厚为之礼而归之。",
         "note": "敬医。", "hi": True},
        {"t": "麦", "head": "甸人献麦，馈人为之",
         "line": "六月丙午，公欲麦，甸人献新麦，厨官烹好。",
         "quote": "（传）六月丙午，晋侯欲麦，使甸人献麦，馈人为之。",
         "note": "示威。", "hi": False},
        {"t": "麦", "head": "示而杀之",
         "line": "召桑田巫来看新麦饭，然后把他杀了。",
         "quote": "（传）召桑田巫，示而杀之。",
         "note": "自欺。", "hi": True},
        {"t": "麦", "head": "将食，张，如厕，陷而卒",
         "line": "刚要下咽，腹胀，如厕，跌入坑中而死。",
         "quote": "（传）将食，张，如厕，陷而卒。",
         "note": "判词。", "hi": True},
        {"t": "葬", "head": "负晋侯出诸厕，遂以为殉",
         "line": "晨梦负公登天的小臣，中午负公出厕，遂以为殉。",
         "quote": "（传）小臣有晨梦负公以登天，及日中，负晋侯出诸厕。遂以为殉。",
         "note": "余波。", "hi": True},
        {"t": "葬", "head": "诸侯莫在，讳之也",
         "line": "晋止鲁公使送葬，诸侯无一到者；鲁以为耻，故《春秋》不书。",
         "quote": "（传）公送葬，诸侯莫在。鲁人辱之，故不书，讳之也。",
         "note": "耻。", "hi": False},
    ],
}


def build_svg():
    f = Fig("不食新矣：一君之死与三句真言", "cj142b-bu-shi-xin-yi")

    f.t(60, 86, "一　厉：冤之形", 10.5, LG, "start")
    a = [("被发及地", "形"), ("杀余孙不义", "由"),
         ("得请于帝", "准"), ("坏门坏户", "逼")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　言：三句真言", 10.5, LG, "start")
    b = [("巫言如梦", "证"), ("不食新矣", "谶"),
         ("疾不可为也", "判"), ("良医也", "敬")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 1 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 1 else BR))

    f.t(60, 272, "三　应：杀信者与真事", 10.5, LG, "start")
    c = [("示而杀之", "自欺"), ("张，如厕", "腹胀"),
         ("陷而卒", "坑中"), ("诸侯莫在", "讳")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：籴茷如楚报聘；卫黑背侵郑奉晋命；郑两易君而晋伐郑归其君；郑伯杀叔申叔禽，君子「忠为令德，非其人犹不可」；五卜郊不从；齐人来媵", 5.6, BR, "start")

    f.concl("不食新矣")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj142a",
                     kicker="CJ142　图一 · 故事图",
                     nav='<a href="../ch/cj141.html">← 上一篇</a>｜<a href="../ch/cj142.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
