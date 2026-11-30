#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ135 双图：故事图（HTML·一个俘虏四句回答）、义理图（SVG·以尽臣礼）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公三年：一个俘虏，四句回答",
    "sub": "知罃归晋 · 两个座位 · 一只空口袋",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "覆诸鄤，败诸丘舆",
         "line": "诸侯伐郑，郑人把伏兵埋在鄤，在丘舆把联军打了。",
         "quote": "（传）郑公子偃帅师御之，使东鄙覆诸鄤，败诸丘舆。皇戌如楚献捷。",
         "note": "以伏取胜。", "hi": False},
        {"t": "春", "head": "许恃楚而不事郑",
         "line": "许国以为有楚国撑腰，便不事奉郑国；郑子良来伐。",
         "quote": "（传）许恃楚而不事郑，郑子良伐许。",
         "note": "恃而招伐。", "hi": False},
        {"t": "春", "head": "归二尸以求知罃",
         "line": "晋国送回两具尸骨，换一个人回来。",
         "quote": "（传）晋人归公子穀臣与连尹襄老之尸于楚，以求知罃。于是荀首佐中军矣，故楚人许之。",
         "note": "以尸易人。", "hi": False},
        {"t": "春", "head": "子其怨我乎",
         "line": "楚王第一问，先探他心里有没有恨。",
         "quote": "（传）王送知罃，曰：「子其怨我乎？」对曰：「……执事不以衅鼓，使归即戮，君之惠也。臣实不才，又谁敢怨？」",
         "note": "不认怨。", "hi": True},
        {"t": "春", "head": "然则德我乎",
         "line": "第二问换了方向：那你感激我吗？",
         "quote": "（传）王曰：「然则德我乎？」对曰：「二国图其社稷……两释累囚以成其好。二国有好，臣不与及，其谁敢德？」",
         "note": "不认德。", "hi": True},
        {"t": "春", "head": "无怨无德，不知所报",
         "line": "第三问「何以报我」，他答：两不相欠，无从报答。",
         "quote": "（传）对曰：「臣不任受怨，君亦不任受德，无怨无德，不知所报。」",
         "note": "断私。", "hi": True},
        {"t": "春", "head": "以尽臣礼，所以报也",
         "line": "逼到最后，他说：回国后若在疆场相遇，不敢避让，竭力致死，无有二心。",
         "quote": "（传）对曰：「……虽遇执事，其弗敢违。其竭力致死，无有二心，以尽臣礼，所以报也。」",
         "note": "归公。", "hi": True},
        {"t": "春", "head": "晋未可与争",
         "line": "楚王听完，只说这一句，厚礼送他回去。",
         "quote": "（传）王曰：「晋未可与争。」重为之礼而归之。",
         "note": "敌服。", "hi": True},
        {"t": "秋", "head": "围棘，大雩",
         "line": "汶阳之田已取，棘人不服，叔孙侨如围之；天旱，大雩。",
         "quote": "（经）秋，叔孙侨如帅师围棘。大雩。",
         "note": "田不服。", "hi": False},
        {"t": "秋", "head": "廧咎如溃，上失民也",
         "line": "晋卫伐赤狄之余，廧咎如自溃——传只给四个字的解释。",
         "quote": "（传）晋郤克、卫孙良夫伐廧咎如，讨赤狄之余焉。廧咎如溃，上失民也。",
         "note": "溃因失民。", "hi": False},
        {"t": "冬", "head": "将谁先",
         "line": "晋卿位第三，卫卿为上卿，鲁公问臧宣叔先盟谁。",
         "quote": "（传）公问诸臧宣叔曰：「中行伯之于晋也，其位在三。孙子之于卫也，位为上卿，将谁先？」",
         "note": "座位之难。", "hi": True},
        {"t": "冬", "head": "上下如是，古之制也",
         "line": "臧宣叔按次国、小国的等第折算，末言晋为盟主当先。",
         "quote": "（传）对曰：「次国之上卿当大国之中……上下如是，古之制也。卫在晋，不得为次国。晋为盟主，其将先之。」",
         "note": "以制代数。", "hi": True},
        {"t": "冬", "head": "晋作六军",
         "line": "十二月，晋增设三军，六卿皆赏鞌之功。",
         "quote": "（传）十二月甲戌，晋作六军。韩厥、赵括、巩朔、韩穿、荀骓、赵旃皆为卿，赏鞌之功也。",
         "note": "赏即分权。", "hi": False},
        {"t": "冬", "head": "君为妇人之笑辱也",
         "line": "齐侯朝晋将授玉，郤克快步上前，把旧辱当面提了。",
         "quote": "（传）齐侯朝于晋，将授玉。郤克趋进曰：「此行也，君为妇人之笑辱也，寡君未之敢任。」",
         "note": "补刀。", "hi": True},
        {"t": "冬", "head": "为两君之在此堂也",
         "line": "韩厥登阶举爵，把这一场尴尬收成一句体面话。",
         "quote": "（传）韩厥登，举爵曰：「臣之不敢爱死，为两君之在此堂也。」",
         "note": "补救。", "hi": True},
        {"t": "冬", "head": "吾无其功，敢有其实乎",
         "line": "郑贾人曾谋以衣囊载知罃出楚，未行而人已归；他不肯领这份情。",
         "quote": "（传）贾人曰：「吾无其功，敢有其实乎？吾小人，不可以厚诬君子。」遂适齐。",
         "note": "不冒功。", "hi": True},
    ],
}


def build_svg():
    f = Fig("无怨·无德·尽职：一条公私之界", "cj135b-yi-jin-chen-li")

    f.t(60, 86, "一　四问：一步步逼到私恩上", 10.5, LG, "start")
    a = [("子其怨我乎", "不认怨"), ("然则德我乎", "不认德"),
         ("何以报我", "无怨无德"), ("必告不穀", "以尽臣礼")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　报：三死与一职", 10.5, LG, "start")
    b = [("寡君以为戮", "死且不朽"), ("戮于宗", "亦不朽"),
         ("帅偏师修封疆", "不敢避"), ("竭力致死无二心", "臣礼")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.6, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　位与功：公器不可私", 10.5, LG, "start")
    c = [("晋未可与争", "辞气胜"), ("上下如是古之制", "按制排位"),
         ("晋作六军赏鞌功", "赏即分权"), ("吾无其功敢有其实", "不冒功")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.6, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：诸侯伐郑而败于丘舆，皇戌如楚献捷；许恃楚而不事郑，郑子良伐许；取汶阳之田而棘不服，叔孙侨如围棘；大雩；廧咎如溃「上失民也」；齐侯朝晋，郤克提妇人之笑，韩厥举爵补之", 5.6, BR, "start")

    f.concl("以尽臣礼")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj135a",
                     kicker="CJ135　图一 · 故事图",
                     nav='<a href="../ch/cj134.html">← 上一篇</a>｜<a href="../ch/cj135.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
