#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ063 双图：故事图（HTML·鹤坐上了大夫的车）、义理图（SVG·四者乱之本）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "闵公二年：鹤坐上了大夫的车",
    "sub": "一岁五国，乱皆从「名分重叠」起",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "无德而禄，殃也",
         "line": "虢败犬戎，舟之侨先走。",
         "quote": "（传）舟之侨曰：无德而禄，殃也。殃将至矣。遂奔晋。",
         "note": "识殃者先救自己。", "hi": True},
        {"t": "夏", "head": "吉禘于庄公，速也",
         "line": "丧未毕而大祭。",
         "quote": "（传）夏，吉禘于庄公，速也。",
         "note": "礼未及而先之。", "hi": True},
        {"t": "秋八月", "head": "共仲使卜齮贼公于武闱",
         "line": "被夺田的人，成了刀。",
         "quote": "（传）共仲使卜齮贼公于武闱。",
         "note": "君不禁其傅。", "hi": True},
        {"t": "秋", "head": "成季以僖公适邾；共仲奔莒，乃入立之",
         "line": "乱者去，然后立君。",
         "quote": "（传）成季以僖公适邾。共仲奔莒，乃入，立之。",
         "note": "「乃」字见次序。", "hi": True},
        {"t": "秋", "head": "及密，使公子鱼请，不许；闻声乃缢",
         "line": "一声哭，断了一个乱臣。",
         "quote": "（传）哭而往，共仲曰：奚斯之声也。乃缢。",
         "note": "鲁不受其归。", "hi": True},
        {"t": "秋", "head": "哀姜孙于邾；齐人杀之于夷",
         "line": "齐杀之，鲁请其尸而葬。",
         "quote": "（传）齐人取而杀之于夷，以其尸归，僖公请而葬之。",
         "note": "名分上仍归鲁。", "hi": True},
        {"t": "秋", "head": "成季之将生：为公室辅",
         "line": "卜曰「季氏亡则鲁不昌」，筮遇大有之乾。",
         "quote": "（传）间于两社，为公室辅。季氏亡，则鲁不昌。",
         "note": "家族之命，写在出生前。", "hi": True},
        {"t": "冬十二月", "head": "狄伐卫；懿公好鹤，鹤有乘轩者",
         "line": "鹤坐上了大夫的车。",
         "quote": "（传）卫懿公好鹤，鹤有乘轩者。",
         "note": "禄位给了非人。", "hi": True},
        {"t": "冬", "head": "使鹤，鹤实有禄位",
         "line": "受甲者不肯战。",
         "quote": "（传）国人受甲者皆曰：使鹤，鹤实有禄位，余焉能战！",
         "note": "怨不在敌，在分配。", "hi": True},
        {"t": "冬", "head": "战于荧泽，遂灭卫",
         "line": "卫侯不去其旗，是以甚败。",
         "quote": "（传）卫师败绩，遂灭卫。卫侯不去其旗，是以甚败。",
         "note": "死于名，亦败于名。", "hi": True},
        {"t": "冬", "head": "庐于曹；许穆夫人赋《载驰》",
         "line": "五千遗民、草庐之君、一首诗。",
         "quote": "（传）立戴公以庐于曹。许穆夫人赋《载驰》。",
         "note": "国可灭，诗不可灭。", "hi": True},
        {"t": "冬", "head": "偏衣金玦：尨凉冬杀，金寒玦离",
         "line": "晋之太子，一步一兆；郑亦弃其师。",
         "quote": "（传）衣之偏衣，佩之金玦……君有心矣。",
         "note": "不言废，而衣佩尽言。", "hi": True},
    ],
}


def build_svg():
    f = Fig("四者，乱之本", "cj063b-si-zhe-luan-zhi-ben")

    f.t(60, 86, "一　辛伯四言：名分的重叠", 10.5, LG, "start")
    a = [("内宠并后", "两个「后」"), ("外宠二政", "两套政令"),
         ("嬖子配適", "两个「嫡」"), ("大都耦国", "两个「都」")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 7.4, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 7.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　本年四案", 10.5, LG, "start")
    b = [("鲁：共仲通哀姜", "嬖子配適"), ("卫：鹤有禄位", "禄位错置"),
         ("郑：恶高克而弃师", "外宠二政"), ("晋：偏衣金玦", "大都耦国")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 214, h, 6.8, (OCH if i == 1 else INK))
        f.t(x + 71, 238, n, 6.6, (OCH if i == 1 else BR))

    f.t(60, 272, "三　两句判词，一条自全之道", 10.5, LG, "start")
    c = [("无德而禄，殃也", "舟之侨奔晋"), ("使鹤，鹤实有禄位", "兵甲即空"),
         ("修己不责人，则免于难", "里克答太子")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 212
        f.rect(x, 284, 196, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 98, 308, h, 7.0, INK)
        f.t(x + 98, 332, n, 7.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "卫亡而礼不亡：太史以掌祭先入，齐先赠祭服，许穆夫人赋《载驰》——国可灭，诗不可灭", 7.6, BR, "start")

    f.concl("乱之本也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj063a",
                     kicker="CJ063　图一 · 故事图",
                     nav='<a href="../ch/cj062.html">← 上一篇</a>｜<a href="../ch/cj063.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
