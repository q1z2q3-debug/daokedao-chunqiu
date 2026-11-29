#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ074 双图：故事图（HTML·接过玉的那一下）、义理图（SVG·礼干敬舆）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公十一年：接过玉的那一下",
    "sub": "礼是骨架，敬是车",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "晋杀其大夫㔻郑父",
         "line": "清党之续，杀完要通报各国。",
         "quote": "（经）十有一年春，晋杀其大夫㔻郑父。",
         "note": "杀一个人，也要走「名」的手续。", "hi": True},
        {"t": "春", "head": "晋侯使以㔻郑之乱来告",
         "line": "对内清党，对外通报。",
         "quote": "（传）十一年春，晋侯使以㔻郑之乱来告。",
         "note": "告，是给别人一个说法。", "hi": True},
        {"t": "春", "head": "天王使召武公、内史过赐晋侯命",
         "line": "天子赐命，是正式认证一次。",
         "quote": "（传）天王使召武公、内史过赐晋侯命。",
         "note": "一份文书，一块玉。", "hi": True},
        {"t": "春", "head": "受玉惰",
         "line": "三个字，判了一个人的后嗣。",
         "quote": "（传）受玉惰。",
         "note": "接物的姿态，就是接命的态度。", "hi": True},
        {"t": "春", "head": "先自弃也已，其何继之有",
         "line": "别人弃你还有救，自己先弃没救。",
         "quote": "（传）王赐之命而惰于受瑞，先自弃也已。",
         "note": "不是诅咒，是推断。", "hi": True},
        {"t": "春", "head": "礼，国之干也；敬，礼之舆也",
         "line": "骨架与车，缺一不成。",
         "quote": "（传）不敬则礼不行，礼不行则上下昏，何以长世？",
         "note": "全书最完整的一句礼论。", "hi": True},
        {"t": "夏", "head": "六戎同伐京师，入王城，焚东门",
         "line": "这就是「上下昏」的实景。",
         "quote": "（传）扬、拒、泉、皋、伊、洛之戎同伐京师，入王城，焚东门。",
         "note": "礼一废，兵就进门。", "hi": True},
        {"t": "夏", "head": "王子带召之也",
         "line": "最深的缝，在最亲的人身上。",
         "quote": "（传）王子带召之也。",
         "note": "外患从内门进来。", "hi": True},
        {"t": "夏", "head": "秦、晋伐戎以救周",
         "line": "天子之都，要靠诸侯来救。",
         "quote": "（传）秦、晋伐戎以救周。",
         "note": "救与控，一线之隔。", "hi": True},
        {"t": "秋", "head": "晋侯平戎于王",
         "line": "先伐再平，位置从「救者」变「调人」。",
         "quote": "（传）秋，晋侯平戎于王。",
         "note": "兵摆门口，说话就重。", "hi": True},
        {"t": "秋", "head": "大雩",
         "line": "旱而求雨，也是礼。",
         "quote": "（经）秋八月，大雩。",
         "note": "礼连天时都要管。", "hi": True},
        {"t": "冬", "head": "黄人不归楚贡，楚人伐黄",
         "line": "靠山一远，账就来。",
         "quote": "（传）黄人不归楚贡。冬，楚人伐黄。",
         "note": "地理比盟约更硬。", "hi": True},
    ],
}


def build_svg():
    f = Fig("礼干敬舆", "cj074b-li-gan-jing-yu")

    f.t(60, 86, "一　人：受玉惰，三个字判一生", 10.5, LG, "start")
    a = [("受玉惰", "接物即接命"), ("先自弃也已", "自己先弃"),
         ("其何继之有", "无后之断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 212
        f.rect(x, 98, 196, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 98, 122, h, 7.4, (OCH if i == 0 else INK))
        f.t(x + 98, 146, n, 7.0, (OCH if i == 0 else BR))

    f.t(60, 178, "二　礼论：干与舆", 10.5, LG, "start")
    b = [("礼，国之干也", "骨架"), ("敬，礼之舆也", "动力"),
         ("不敬则礼不行", "无车不运"), ("礼不行则上下昏", "三层崩塌")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.6, INK)
        f.t(x + 71, 238, n, 6.5, BR)

    f.t(60, 272, "三　证：国与邦交", 10.5, LG, "start")
    c = [("六戎入王城，焚东门", "礼不行的实景"), ("王子带召之也", "亲者之乱"),
         ("晋侯平戎于王", "救者变调人"), ("黄不归贡，楚伐黄", "恃远不恃近")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.4, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.5, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "一个「敬」字缺席三次：君不敬受命、臣不敬王城、小国不敬其贡——三层不敬，三层出事", 7.6, BR, "start")

    f.concl("礼，国之干也；敬，礼之舆也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj074a",
                     kicker="CJ074　图一 · 故事图",
                     nav='<a href="../ch/cj073.html">← 上一篇</a>｜<a href="../ch/cj074.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
