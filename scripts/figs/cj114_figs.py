#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ114 双图：故事图（HTML·当天赶出去）、义理图（SVG·吉德与凶德）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "文公十八年：当天赶出去",
    "sub": "两条令，在同一天落地",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "君亦不闻",
         "line": "卜者说：齐侯不到期，君也听不到。",
         "quote": "（传）卜楚丘占之曰：「齐侯不及期，非疾也。君亦不闻。令龟有咎。」二月丁丑，公薨。",
         "note": "卜有验，命难延。", "hi": True},
        {"t": "春", "head": "掘而刖之",
         "line": "争田没赢，即位后掘仇人之尸，断其足。",
         "quote": "（传）及即位，乃掘而刖之，而使歜仆。纳阎职之妻，而使职骖乘。",
         "note": "仇人放在车边。", "hi": True},
        {"t": "夏", "head": "一抶女庸何伤",
         "line": "池边一鞭，引出旧恨。",
         "quote": "（传）歜曰：「人夺女妻而不怒，一抶女庸何伤？」职曰：「与刖其父而弗能病者何如？」",
         "note": "玩笑是杀机的引线。", "hi": True},
        {"t": "夏", "head": "纳诸竹中",
         "line": "弑君，藏尸竹丛，告庙而去。",
         "quote": "（传）乃谋弑懿公，纳诸竹中。归，舍爵而行。齐人立公子元。",
         "note": "公然之弑。", "hi": True},
        {"t": "秋", "head": "仲杀恶及视而立宣公",
         "line": "杀嫡立庶，书曰「子卒」，讳之也。",
         "quote": "（传）冬十月，仲杀恶及视而立宣公。书曰「子卒」，讳之也。",
         "note": "史可隐，事不可无。", "hi": True},
        {"t": "秋", "head": "死君命可也",
         "line": "叔仲应召，明知必死而入。",
         "quote": "（传）叔仲曰：「死君命可也。」公冉务人曰：「若君命可死，非君命何听？」",
         "note": "忠之辨。", "hi": True},
        {"t": "秋", "head": "埋之马矢之中",
         "line": "杀而埋于马粪，家宰携眷奔蔡。",
         "quote": "（传）弗听，乃入，杀而埋之马矢之中。公冉务人奉其帑以奔蔡。",
         "note": "忠者不独死。", "hi": True},
        {"t": "冬", "head": "杀適立庶",
         "line": "一位夫人哭着穿过市场。",
         "quote": "（传）将行，哭而过市曰：「天乎，仲为不道，杀適立庶。」市人皆哭。",
         "note": "弱者的公论。", "hi": True},
        {"t": "冬", "head": "今日必授",
         "line": "莒仆献宝，国君当日许邑。",
         "quote": "（传）仆因国人以弑纪公，以其宝玉来奔。公命与之邑，曰：「今日必授。」",
         "note": "君之私。", "hi": True},
        {"t": "冬", "head": "今日必达",
         "line": "季文子当日逐客。",
         "quote": "（传）季文子使司寇出诸竟，曰：「今日必达。」",
         "note": "臣之守。", "hi": True},
        {"t": "冬", "head": "其人则盗贼也，其器则奸兆也",
         "line": "大史克把莒仆摆到礼的尺上。",
         "quote": "（传）「夫莒仆，则其孝敬，则弑君父矣；则其忠信，则窃宝玉矣。其人，则盗贼也；其器，则奸兆也。」",
         "note": "吉德与凶德之别。", "hi": True},
        {"t": "冬", "head": "去一凶矣",
         "line": "比之舜功，二十之一。",
         "quote": "（传）「今行父虽未获一吉人，去一凶矣，于舜之功，二十之一也，庶几免于戾乎！」",
         "note": "举善去恶，一政两面。", "hi": True},
    ],
}


def build_svg():
    f = Fig("鹰鹯与鸟雀：吉德凶德之尺", "cj114b-ru-ying-zhan-zhu-niao-que")

    f.t(60, 86, "一　两条令：授与达", 10.5, LG, "start")
    a = [("公命授邑", "今日必授"), ("季文子逐之", "今日必达"),
         ("其人", "盗贼"), ("其器", "奸兆")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i >= 2 else BR),
               fill=("#FBF3EC" if i >= 2 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.2, (OCH if i >= 2 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i >= 2 else BR))

    f.t(60, 178, "二　礼之则：观德之四步", 10.5, LG, "start")
    b = [("则以观德", "以礼则观人"), ("德以处事", "以德行处之"),
         ("事以度功", "以事量功"), ("功以食民", "以功食民")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.2, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　四罪与四凶", 10.5, LG, "start")
    c = [("毁则为贼", "毁其礼则"), ("掩贼为藏", "藏贼即窝主"),
         ("窃贿为盗", "窃财货"), ("盗器为奸", "盗宝器")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 306, h, 6.2, INK)
        f.t(x + 71, 330, n, 6.4, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "古史之证：八恺八元（举十六相）　｜　浑敦穷奇梼杌饕餮（流四凶，投诸四裔）　｜　舜有大功二十而为天子", 6.6, BR, "start")

    f.concl("诛之如鹰鹯之逐鸟雀")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj114a",
                     kicker="CJ114　图一 · 故事图",
                     nav='<a href="../ch/cj113.html">← 上一篇</a>｜<a href="../ch/cj114.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
