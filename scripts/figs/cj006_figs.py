#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ006 双图：故事图（HTML·一句轻慢与一场大获）、义理图（SVG·去草四步）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "隐公六年：一句轻慢与一场大获",
    "sub": "「宋、卫实难，郑何能为？」——七个字，一年后换成一场大败",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "郑人来渝平：更成",
         "line": "郑人来鲁，变怨为和。传曰「更成也」——解狐壤旧怨。",
         "quote": "六年春，郑人来渝平，更成也。",
         "note": "鲁与郑：一次旧怨的了结，此后鲁国被拉进中原的棋盘。"},
        {"t": "春", "head": "嘉父逆晋侯，纳诸鄂",
         "line": "晋之九宗五正顷父之子嘉父，迎晋侯于随，居于鄂，晋人谓之鄂侯。",
         "quote": "翼九宗五正顷父之子嘉父逆晋侯于随，纳诸鄂，晋人谓之鄂侯。",
         "note": "称其地而不称其国：位不定，故以地名人。"},
        {"t": "夏", "head": "盟于艾：始平于齐",
         "line": "隐公与齐侯盟于艾。传曰「始平于齐也」。",
         "quote": "夏，盟于艾，始平于齐也。",
         "note": "鲁齐自此始和——后来十四年的会、伐，都从这一次盟起。"},
        {"t": "夏五月", "head": "郑伯侵陈，大获",
         "line": "五月庚申，郑伯侵陈，大获。",
         "quote": "五月庚申，郑伯侵陈，大获。",
         "note": "从「请成不许」到「侵而大获」，只隔一个「往岁」。", "hi": True},
        {"t": "往岁", "head": "陈侯不许成：郑何能为",
         "line": "往年郑伯请成于陈，陈侯不许。五父谏曰「亲仁善邻，国之宝也」，陈侯曰「宋、卫实难，郑何能为」。",
         "quote": "五父谏曰：「亲仁善邻，国之宝也。君其许郑！」陈侯曰：「宋、卫实难，郑何能为？」遂不许。",
         "note": "不是判断失误，是尺度失误：看存量，不看斜率。", "hi": True},
        {"t": "本年", "head": "君子曰：善不可失，恶不可长",
         "line": "君子曰：善不可失，恶不可长，其陈桓公之谓乎？长恶不悛，从自及也。",
         "quote": "君子曰：「善不可失，恶不可长，其陈桓公之谓乎？长恶不悛，从自及也。虽欲救之，其将能乎？」",
         "note": "恶不必别人来罚：它自己会长到你身上。", "hi": True},
        {"t": "本年", "head": "引《商书》与周任：火燎于原 · 去草四步",
         "line": "《商书》：恶之易也，如火之燎于原，不可乡迩。周任：为国家者，见恶如农夫之务去草——芟夷蕴崇，绝其本根，勿使能殖，则善者信矣。",
         "quote": "《商书》曰：「恶之易也，如火之燎于原，不可乡迩，其犹可扑灭？」周任有言曰：「为国家者，见恶如农夫之务去草焉，芟夷蕴崇之，绝其本根，勿使能殖，则善者信矣。」",
         "note": "此年全部的方法论，都在这四步里。", "hi": True},
        {"t": "冬", "head": "请籴四国 · 王不礼郑伯",
         "line": "秋宋取长葛（经书冬，传书秋）。冬京师告饥，公请籴于宋、卫、齐、郑，礼也。郑伯始朝桓王，王不礼焉，周桓公谏「善郑以劝来者」。",
         "quote": "冬，京师来告饥。公为之请籴于宋、卫、齐、郑，礼也。……王不礼焉。周桓公言于王曰：「我周之东迁，晋、郑焉依。善郑以劝来者，不礼焉，焉能来之？」",
         "note": "鲁做对一次礼，周王做错一次礼——后者的账，到繻葛才结。"},
    ],
}


def build_svg():
    f = Fig("去草四步：恶的速率与治理工序", "cj006b-qu-cao-si-bu")

    # 一、一句话
    f.rect(200, 90, 360, 44, stroke=OCH, fill="#FBF3EC")
    f.t(380, 119, "宋、卫实难，郑何能为？", 16, OCH, "middle")
    f.t(60, 118, "陈侯之失", 10.5, LG, "start")

    # 二、速率
    f.t(60, 166, "恶之易也，如火之燎于原，不可乡迩", 15, INK, "start")
    f.t(60, 188, "——恶不是线性增长，是蔓延；能看见它时，已经靠不近它", 10.5, BR, "start")

    # 三、四步
    steps = [
        ("①", "芟夷", "割"),
        ("②", "蕴崇", "堆"),
        ("③", "绝其本根", "断"),
        ("④", "勿使能殖", "绝"),
    ]
    x = 60
    for i, (no, name, verb) in enumerate(steps):
        f.rect(x, 216, 138, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 14, 241, no, 10.5, OCH, "start")
        f.t(x + 69, 250, name, 13, INK, "middle")
        f.t(x + 69, 270, verb, 10.5, OCH, "middle")
        if i < 3:
            f.arr(x + 140, 247, x + 164, 247, BR, 0.8)
        x += 162

    f.t(60, 300, "割：止其表现　　堆：隔其传染　　断：去其条件　　绝：立不再生之制", 10, BR, "start")

    # 四、结果
    f.rect(200, 326, 360, 40, stroke=BR, fill="#FCFAF6")
    f.t(380, 353, "勿使能殖，则善者信矣", 14, INK, "middle")

    f.t(380, 396, "善不是提倡出来的，是把草除净才伸得开的", 10.5, LG, "middle")

    f.concl("不是「早晚要治」，是「此刻就要治」")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj006a",
                     kicker="CJ006　图一 · 故事图",
                     nav='<a href="../ch/cj005.html">← 上一篇</a>｜<a href="../ch/cj006.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
