#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ251 双图：故事图（HTML·马受惊了他为什么往前冲）、义理图（SVG·辞为凭据）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公二十三年：马受惊了，他为什么往前冲",
    "sub": "二十三年春宋景曹卒 · 季康子使冉有吊且送葬 · 使肥之有职竞焉 · 使求从舆人 · 先人之产马荐诸夫人之宰 · 夏六月晋荀瑶伐齐 · 知伯视齐师马骇遂驱之 · 齐人知余旗其谓余畏而反也 · 及垒而还 · 长武子请卜 · 以辞伐罪足矣何必卜 · 壬辰战于犁丘 · 齐师败绩禽颜庚 · 叔青如越始使越 · 越诸鞅来聘",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "吊", "head": "二十三年春，宋景曹卒",
         "line": "宋元公夫人去世，鲁国要去一个人。",
         "quote": "（传）二十三年春，宋景曹卒。",
         "note": "丧。", "hi": True},
        {"t": "吊", "head": "季康子使冉有吊，且送葬",
         "line": "本人不到，派家宰去；人不到，礼要到。",
         "quote": "（传）季康子使冉有吊，且送葬，",
         "note": "代。", "hi": True},
        {"t": "吊", "head": "使肥之有职竞焉，是以不得助执绋",
         "line": "第一层压低：不是不来，是国事缠身。",
         "quote": "（传）曰：「敝邑有社稷之事，使肥之有职竞焉，是以不得助执绋，",
         "note": "辞。", "hi": True},
        {"t": "吊", "head": "使求从舆人 · 先人之产马荐诸夫人之宰",
         "line": "再把家宰降为仆役，把一匹马说成微物。",
         "quote": "（传）使求从舆人。曰：『以肥之得备弥甥也，有不腆先人之产马，使求荐诸夫人之宰，其可以称旌繁乎？』」",
         "note": "抑。", "hi": True},
        {"t": "战", "head": "夏六月，晋荀瑶伐齐",
         "line": "知伯第一次单独出场。",
         "quote": "（传）夏六月，晋荀瑶伐齐。高无㔻帅师御之。",
         "note": "起。", "hi": True},
        {"t": "战", "head": "知伯视齐师，马骇，遂驱之",
         "line": "马惊了，本该勒住；他反而往前冲。",
         "quote": "（传）知伯视齐师，马骇，遂驱之，",
         "note": "险。", "hi": True},
        {"t": "战", "head": "齐人知余旗，其谓余畏而反也",
         "line": "一句话，把意外改写成了示威。",
         "quote": "（传）曰：「齐人知余旗，其谓余畏而反也。」及垒而还。",
         "note": "辞。", "hi": True},
        {"t": "战", "head": "长武子请卜 · 以辞伐罪足矣，何必卜",
         "line": "名义已正，就不必再问龟甲。",
         "quote": "（传）将战，长武子请卜。知伯曰：「君告于天子，而卜之以守龟于宗祧，吉矣，吾又何卜焉？……以辞伐罪足矣，何必卜？」",
         "note": "凭。", "hi": True},
        {"t": "战", "head": "壬辰，战于犁丘。齐师败绩，知伯亲禽颜庚",
         "line": "他赢了——自信是对的，可自信也会变成听不进话。",
         "quote": "（传）壬辰，战于犁丘。齐师败绩，知伯亲禽颜庚。",
         "note": "胜。", "hi": True},
        {"t": "使", "head": "秋八月，叔青如越，始使越也",
         "line": "一个中原旧邦，向海边的新强国派出第一个使者。",
         "quote": "（传）秋八月，叔青如越，始使越也。越诸鞅来聘，报叔青也。",
         "note": "通。", "hi": True},
    ],
}


def build_svg():
    f = Fig("吊、犁、使", "cj251b-yi-ci-fa-zui-zu-yi")

    def band(y0, items, hi_idx=(), w=153, step=161, hs=7.6, ns=9.4):
        for i, (h, n) in enumerate(items):
            x = 60 + i * step
            och = (i in hi_idx)
            f.rect(x, y0, w, 56, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
            f.t(x + w / 2, y0 + 25, h, hs, (OCH if och else INK))
            f.t(x + w / 2, y0 + 45, n, ns, (OCH if och else BR))

    f.t(60, 84, "一 吊：四层自抑", 10.5, LG, "start")
    band(94, [("宋景曹卒", "丧"), ("使冉有吊葬", "代"),
              ("社稷之事", "辞"), ("产马荐宰", "抑")])

    f.t(60, 172, "二 战：不必问天", 10.5, LG, "start")
    band(182, [("视师马骇", "险"), ("遂驱及垒", "示"),
               ("长武子请卜", "卜"), ("以辞伐罪", "凭"),
               ("犁丘禽颜庚", "胜")], (3,), w=121, step=129, hs=7.2, ns=9.4)

    f.t(60, 260, "三 使：始通于越", 10.5, LG, "start")
    band(270, [("叔青如越", "往"), ("始使越也", "始"),
              ("诸鞅来聘", "报"), ("礼依旧走", "节")], (1,))

    f.rect(60, 336, 640, 36, stroke=BR, fill="#FCFAF6")
    f.t(76, 351, "上年的「辞」是拒绝（孤老矣），本年的「辞」是凭据（以辞伐罪）——同一字，两种力气。", 5.6, BR, "start")
    f.t(76, 364, "季康子句句压低，知伯句句抬高：说圆的人走得远，说满的人走得快。", 5.6, BR, "start")

    f.concl("以辞伐罪足矣，何必卜")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj251a",
                     kicker="CJ251　图一 · 故事图",
                     nav='<a href="../ch/cj250.html">← 上一篇</a>｜<a href="../ch/cj251.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
