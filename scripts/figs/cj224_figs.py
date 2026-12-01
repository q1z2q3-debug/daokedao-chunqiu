#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ224 双图：故事图（HTML·四匹白马之后）、义理图（SVG·宠向魋故也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "定公十一年：四匹白马之后",
    "sub": "公子地有白马四 · 公嬖向魋 · 朱其尾鬣以与之 · 使其徒抶魋而夺之 · 公闭门而泣之目尽肿 · 子为君礼不过出竟 · 公子地出奔陈公弗止 · 是我迋吾兄也 · 辰暨仲佗石彄出奔陈 · 辰及仲佗石彄公子地自陈入于萧以叛 · 乐大心自曹入于萧 · 大为宋患 · 宠向魋故也 · 冬及郑平 · 始叛晋也 · 叔还如郑莅盟",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "前事", "head": "公子地有白马四",
         "line": "四匹马，是这一年的伏笔。",
         "quote": "（传·上年）公子地有白马四。",
         "note": "伏。", "hi": True},
        {"t": "前事", "head": "公取而朱其尾鬣以与之",
         "line": "国君抢了臣子的马，染红了尾巴送人。",
         "quote": "（传·上年）公嬖向魋，魋欲之，公取而朱其尾鬣以与之。",
         "note": "私。", "hi": True},
        {"t": "前事", "head": "使其徒抶魋而夺之",
         "line": "打了一顿，把马抢回来。",
         "quote": "（传·上年）地怒，使其徒抶魋而夺之。",
         "note": "争。", "hi": True},
        {"t": "前事", "head": "公闭门而泣之，目尽肿",
         "line": "一个国君关起门来为宠臣哭。",
         "quote": "（传·上年）魋惧，将走，公闭门而泣之，目尽肿。",
         "note": "溺。", "hi": True},
        {"t": "前事", "head": "子为君礼，不过出竟",
         "line": "辰劝他：按礼避一避，君必留你。",
         "quote": "（传·上年）母弟辰曰：「……子为君礼，不过出竟，君必止子。」",
         "note": "劝。", "hi": True},
        {"t": "前事", "head": "公子地出奔陈，公弗止",
         "line": "君不留，请也不听。",
         "quote": "（传·上年）公子地出奔陈，公弗止。辰为之请，弗听。",
         "note": "冷。", "hi": True},
        {"t": "前事", "head": "是我迋吾兄也",
         "line": "辰一句自省，跟着也走了。",
         "quote": "（传·上年）辰曰：「是我迋吾兄也。吾以国人出，君谁与处？」",
         "note": "愧。", "hi": True},
        {"t": "前事", "head": "辰暨仲佗、石彄出奔陈",
         "line": "四匹马，走掉四位大人物。",
         "quote": "（经·上年）宋公之弟辰暨仲佗、石彄出奔陈。",
         "note": "散。", "hi": True},
        {"t": "春", "head": "自陈入于萧以叛",
         "line": "走的人回来了，据一座城。",
         "quote": "（经）十有一年春，宋公之弟辰及仲佗、石彄、公子地自陈入于萧以叛。",
         "note": "叛。", "hi": True},
        {"t": "春", "head": "四人入于萧以叛",
         "line": "《传》再书一遍，见其事之重。",
         "quote": "（传）十一年春，宋公母弟辰暨仲佗、石彄、公子地入于萧以叛。",
         "note": "据。", "hi": True},
        {"t": "秋", "head": "乐大心自曹入于萧",
         "line": "上年被逐的右师，来当向导。",
         "quote": "（经）秋，宋乐大心自曹入于萧。（传）秋，乐大心从之，",
         "note": "导。", "hi": True},
        {"t": "秋", "head": "大为宋患",
         "line": "四个字，一句总结。",
         "quote": "（传）「大为宋患，",
         "note": "果。", "hi": True},
        {"t": "秋", "head": "宠向魋故也",
         "line": "五个字，把一年的乱归到一个宠字。",
         "quote": "（传）「宠向魋故也。」",
         "note": "因。", "hi": True},
        {"t": "冬", "head": "及郑平",
         "line": "与晋之仇讲和。",
         "quote": "（经）冬，及郑平。（传）冬，及郑平，",
         "note": "转。", "hi": True},
        {"t": "冬", "head": "始叛晋也",
         "line": "三个字，重于千军。",
         "quote": "（传）「始叛晋也。」",
         "note": "离。", "hi": True},
        {"t": "冬", "head": "叔还如郑莅盟",
         "line": "不是虚言，有实事落地。",
         "quote": "（经）叔还如郑莅盟。",
         "note": "实。", "hi": True},
        {"t": "冬", "head": "夏四月，经存时月",
         "line": "有月无事，史家存其例。",
         "quote": "（经）夏四月。",
         "note": "阙。", "hi": True},
    ],
}


def build_svg():
    f = Fig("宠、叛、离", "cj224b-chong-xiang-tui")

    f.t(60, 86, "一 宋乱之成", 10.5, LG, "start")
    a = [("辰等自陈入于萧以叛", "据"), ("乐大心自曹入于萧", "导"),
         ("大为宋患", "果"), ("宠向魋故也", "因")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.6, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二 鲁郑之平", 10.5, LG, "start")
    b = [("冬，及郑平", "转"), ("始叛晋也", "离"),
         ("叔还如郑莅盟", "实"), ("宋乐大心出奔曹", "外")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        och = (i == 1)
        f.rect(x, 190, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if och else BR))

    f.t(60, 272, "三 前因回望（上年之事）", 10.5, LG, "start")
    c = [("取白马，朱其尾鬣", "私"), ("公闭门而泣，目尽肿", "溺"),
         ("是我迋吾兄也", "愧"), ("四马既失，四人皆奔", "散")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        och = (i == 1)
        f.rect(x, 284, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if och else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 377, "此年经传皆简：经五条（入萧以叛、夏四月、乐大心入萧、及郑平、叔还莅盟），传仅二段。简处最见大势：", 5.6, BR, "start")
    f.t(76, 389, "宋乱在内，鲁叛在外。郑为晋仇，平郑即去晋；鲁之去晋，自此始。", 5.6, BR, "start")

    f.concl("宠向魋故也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj224a",
                     kicker="CJ224　图一 · 故事图",
                     nav='<a href="../ch/cj223.html">← 上一篇</a>｜<a href="../ch/cj224.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
