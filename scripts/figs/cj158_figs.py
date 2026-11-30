#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ158 双图：故事图（HTML·一个不笑的孩子）、义理图（SVG·杖莫如信）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公八年：一个不笑的孩子",
    "sub": "杖莫如信 · 小国无文德而有武功",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公如晋朝，且听朝聘之数",
         "line": "襄公赴晋朝见，并听晋所定贡纳之数。",
         "quote": "（传）八年春，公如晋朝，且听朝聘之数。",
         "note": "朝。", "hi": False},
        {"t": "春", "head": "群公子谋子驷，子驷先之",
         "line": "郑群公子以僖公之死谋子驷，子驷抢先动手。",
         "quote": "（传）郑群公子以僖公之死也，谋子驷。子驷先之。",
         "note": "乱。", "hi": True},
        {"t": "夏", "head": "辟杀四公子",
         "line": "借口他罪杀子狐、子熙、子侯、子丁；孙击、孙恶奔卫。",
         "quote": "（传）夏四月庚辰，辟杀子狐、子熙、子侯、子丁。孙击、孙恶出奔卫。",
         "note": "狠。", "hi": True},
        {"t": "夏", "head": "侵蔡，获蔡司马公子燮",
         "line": "子国、子耳侵蔡得胜，擒蔡司马。",
         "quote": "（传）庚寅，郑子国、子耳侵蔡，获蔡司马公子燮。",
         "note": "功。", "hi": False},
        {"t": "夏", "head": "郑人皆喜，唯子产不顺",
         "line": "满堂欢喜，只有一个孩子不附和。",
         "quote": "（传）郑人皆喜，唯子产不顺。",
         "note": "独。", "hi": True},
        {"t": "夏", "head": "小国无文德而有武功，祸莫大焉",
         "line": "没有本钱却先亮刀，是祸不是喜。",
         "quote": "（传）曰：「小国无文德，而有武功，祸莫大焉。」",
         "note": "纲。", "hi": True},
        {"t": "夏", "head": "晋楚伐郑，弗得宁矣",
         "line": "从楚则晋至——四五年不得安宁。",
         "quote": "（传）从之，晋师必至。晋、楚伐郑，自今郑国，不四五年弗得宁矣。",
         "note": "循环。", "hi": True},
        {"t": "夏", "head": "童子言焉，将为戮矣",
         "line": "子国怒斥：国家大事自有正卿，小孩子议论要被杀。",
         "quote": "（传）子国怒之曰：「尔何知？国有大命，而有正卿。童子言焉，将为戮矣。」",
         "note": "斥。", "hi": True},
        {"t": "夏", "head": "邢丘之会，命朝聘之数",
         "line": "晋定诸侯朝聘贡纳之数，郑伯献捷亲听命；大夫不书，尊晋侯。",
         "quote": "（传）五月甲辰，会于邢丘，以命朝聘之数……大夫不书，尊晋侯也。",
         "note": "赋。", "hi": False},
        {"t": "夏", "head": "莒人伐我东鄙，以疆鄫田",
         "line": "鄫亡之波，此年落于鲁国边境。",
         "quote": "（传）莒人伐我东鄙，以疆鄫田。",
         "note": "怨。", "hi": False},
        {"t": "冬", "head": "楚子囊伐郑，讨其侵蔡",
         "line": "楚以侵蔡为名来讨。",
         "quote": "（传）冬，楚子囊伐郑，讨其侵蔡也。",
         "note": "讨。", "hi": False},
        {"t": "冬", "head": "俟河之清，人寿几何",
         "line": "子驷引逸诗：等河清，人活多久——待晋不济急。",
         "quote": "（传）子驷曰：「《周诗》有之曰：『俟河之清，人寿几何？兆云询多，职竞作罗。』」",
         "note": "急。", "hi": True},
        {"t": "冬", "head": "牺牲玉帛，待于二竟",
         "line": "小国的活法：礼币摆两边国境，谁强给谁，只求庇民。",
         "quote": "（传）牺牲玉帛，待于二竟，以待彊者而庇民焉。寇不为害，民不罢病，不亦可乎？",
         "note": "两头。", "hi": True},
        {"t": "冬", "head": "小所以事大，信也",
         "line": "子展：小国无信，兵乱日至，亡无日矣。",
         "quote": "（传）子展曰：「小所以事大，信也。小国无信，兵乱日至，亡无日矣。」",
         "note": "本。", "hi": True},
        {"t": "冬", "head": "五会之信，今将背之",
         "line": "五年五次盟会之信，一朝背之，楚救亦无用。",
         "quote": "（传）五会之信，今将背之，虽楚救我，将安用之？",
         "note": "负。", "hi": True},
        {"t": "冬", "head": "杖莫如信",
         "line": "倚仗什么都不如倚仗信；完守老楚，杖信待晋。",
         "quote": "（传）舍之闻之：『杖莫如信。』完守以老楚，杖信以待晋，不亦可乎？",
         "note": "纲。", "hi": True},
        {"t": "冬", "head": "发言盈庭，谁敢执其咎",
         "line": "子驷引《小旻》反将一军：意见满庭，谁来签字。",
         "quote": "（传）子驷曰：「《诗》云：『谋夫孔多，是用不集。发言盈庭，谁敢执其咎？』」",
         "note": "众议。", "hi": True},
        {"t": "冬", "head": "请从楚，也受其咎",
         "line": "从楚，责任我担——于是与楚媾和。",
         "quote": "（传）「请从楚，也受其咎。」乃及楚平。",
         "note": "签字。", "hi": True},
        {"t": "冬", "head": "民知穷困，而受盟于楚",
         "line": "王子伯骈告晋：非我要叛，是民穷了，我禁不住。",
         "quote": "（传）民知穷困，而受盟于楚，孤也与其二三臣不能禁止。不敢不告。",
         "note": "辞。", "hi": True},
        {"t": "冬", "head": "不使一个行李告于寡君",
         "line": "知武子不责叛，只责「一个使者都没派」。",
         "quote": "（传）亦不使一个行李告于寡君，而即安于楚……寡君将帅诸侯以见于城下，唯君图之！",
         "note": "失礼。", "hi": True},
        {"t": "冬", "head": "宣子赋《摽有梅》，武子赋《彤弓》",
         "line": "一场将用兵的会，只谈诗：及时、兄弟、受弓。",
         "quote": "（传）宣子赋《摽有梅》……武子赋《彤弓》。宣子曰：「敢不承命？」君子以为知礼。",
         "note": "赋诗。", "hi": True},
    ],
}


def build_svg():
    f = Fig("一童子、两路、两辞", "cj158b-zhang-mo-ru-xin")

    f.t(60, 86, "一　见：一喜一忧", 10.5, LG, "start")
    a = [("侵蔡获燮", "功"), ("郑人皆喜", "众"),
         ("唯子产不顺", "独"), ("祸莫大焉", "纲")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　路：从楚与待晋", 10.5, LG, "start")
    b = [("姑从楚以纾民", "止痛"), ("牺牲待二竟", "两头"),
         ("杖信以待晋", "治本"), ("也受其咎", "签字")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　辞与诗", 10.5, LG, "start")
    c = [("民穷而受盟", "诉"), ("一个行李不告", "责"),
         ("摽有梅", "及时"), ("彤弓", "许霸")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 0 else BR),
               fill=("#FBF3EC" if i == 0 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 0 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 0 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：群公子谋子驷，辟杀四公子而孙击孙恶奔卫；邢丘之会命朝聘之数，大夫不书尊晋侯；莒伐鲁东鄙以疆鄫田；大雩因旱；范宣子来聘告将用师于郑", 5.6, BR, "start")

    f.concl("杖莫如信")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj158a",
                     kicker="CJ158　图一 · 故事图",
                     nav='<a href="../ch/cj157.html">← 上一篇</a>｜<a href="../ch/cj158.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
