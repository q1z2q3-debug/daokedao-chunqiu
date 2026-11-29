#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ014 双图：故事图（HTML·一桩礼数齐全的婚事）、义理图（SVG·五等与一僭）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "桓公三年：一桩礼数齐全的婚事",
    "sub": "定婚、迎女、送女、亲迎、致女——件件有礼，件件都埋着后患",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "侧影一：曲沃伐翼，夜获晋侯",
         "line": "曲沃武公伐翼，次于陉庭。韩万御戎，梁弘为右，逐翼侯于汾隰，骖絓而止，夜获之，并获栾共叔。",
         "quote": "三年春，曲沃武公伐翼……及栾共叔。",
         "note": "晋之正统几断绝。曲沃代晋的最后一幕，从这一年开场。", "hi": True},
        {"t": "春", "head": "会于嬴：成昏于齐",
         "line": "鲁公往齐地嬴，与齐侯相会，定下婚事。传只六字，无一字涉礼、无一字涉情。",
         "quote": "会于嬴，成昏于齐也。",
         "note": "传记事而不评——因为此事无可评，它只是定了一门亲。"},
        {"t": "夏", "head": "胥命于蒲：不盟也",
         "line": "齐侯与卫侯在蒲相见，以言语相命而不歃血。传释三字：不盟也。",
         "quote": "夏，齐侯、卫侯胥命于蒲，不盟也。",
         "note": "盟要歃血载书证人；胥命只要一句话。这两国的信任，还用不上血。", "hi": True},
        {"t": "六月", "head": "会杞侯于郕：杞求成",
         "line": "上年鲁入杞讨不敬，此年杞来求成。一打一拉，是霸主之前的常态。",
         "quote": "公会杞侯于郕，杞求成也。",
         "note": "打是手段，成是目的；顺序不能倒，倒则不成。"},
        {"t": "秋七月", "head": "日有食之，既",
         "line": "七月初一，日全食。「既」者尽也，是全食的专称。",
         "quote": "秋七月壬辰朔，日有食之，既。",
         "note": "灾异存而不论。史官照记，不附天道。"},
        {"t": "秋", "head": "公子翚如齐逆女：弑君者奉命迎娶",
         "line": "公子翚往齐迎女。传释：为与先君修好，故称「公子」。此翚即隐公十一年弑隐公之羽父。",
         "quote": "秋，公子翚如齐逆女。修先君之好，故曰公子。",
         "note": "书法给他一个正名，只因这次他是替先君办事。名分与品行，从来是两本账。", "hi": True},
        {"t": "九月", "head": "齐侯送姜氏于讙：非礼也",
         "line": "齐侯亲自送女至讙，鲁公来讙亲迎。传按一句「非礼也」，随后排出五等送女之例，通则末一句：公不自送。",
         "quote": "齐侯送姜氏，非礼也。凡公女嫁于敌国，姊妹则上卿送之……于小国，则上大夫送之。",
         "note": "礼不否认父亲的疼爱；礼只规定疼爱不能越过位次。", "hi": True},
        {"t": "冬", "head": "夫人姜氏至自齐；齐仲年来聘致夫人",
         "line": "夫人至鲁。齐侯派其弟仲年来聘，名为「致夫人」——问新妇安好。婚事至此全套完成。",
         "quote": "夫人姜氏至自齐。冬，齐仲年来聘，致夫人也。",
         "note": "礼数一件不缺。这就是此篇最可怕的地方：一切合礼，而祸已种下。"},
        {"t": "冬", "head": "侧影二：芮伯万之母逐其子",
         "line": "芮伯万之母芮姜厌恶芮伯宠幸的人太多，遂驱逐他，芮伯出居于魏。",
         "quote": "芮伯万之母芮姜恶芮伯之多宠人也，故逐之，出居于魏。",
         "note": "母逐子，表面是家务，实质是权力。凡「亲」字打头的关系，掺进权与利就最难收场。"},
        {"t": "本年", "head": "有年：五谷皆熟",
         "line": "经于年末书「有年」。五谷皆熟曰有年；大熟曰大有年。",
         "quote": "有年。",
         "note": "记实之笔。此年鲁国丰，而丰年之后是十八年的祸。"},
    ],
}


def build_svg():
    f = Fig("送女之礼：五等与一僭", "cj014b-wu-deng-yi-jian")

    f.t(60, 100, "一　送女五等：送者之尊卑，视所适之国", 10.5, LG, "start")
    rows = [("于天子", "诸卿皆行，公不自送"),
            ("于大国", "虽公子亦上卿送之"),
            ("于敌国", "姊妹上卿送，公子下卿送"),
            ("于小国", "上大夫送之")]
    y = 112
    for head, note in rows:
        f.rect(60, y, 600, 40, stroke=BR, fill="#FCFAF6")
        f.t(76, y + 25, head, 11.5, INK, "start")
        f.t(200, y + 25, note, 10, BR, "start")
        y += 46

    # 通则
    f.rect(60, 300, 600, 34, stroke=OCH, fill="#FBF3EC")
    f.t(76, 322, "通则　公不自送——此四等之上，一条不许破的底线", 11, OCH, "start")

    f.t(60, 366, "二　一僭　齐侯送姜氏于讙", 10.5, LG, "start")
    f.t(60, 390, "传按一句「非礼也」；行为无失，位置错了一格", 9.5, BR, "start")
    f.t(60, 412, "君主亲涉私事，国事便降为家事，对方便被抬成自家人", 9.5, BR, "start")

    f.concl("礼管位，不管情")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj014a",
                     kicker="CJ014　图一 · 故事图",
                     nav='<a href="../ch/cj013.html">← 上一篇</a>｜<a href="../ch/cj014.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
