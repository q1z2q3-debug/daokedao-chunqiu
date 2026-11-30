#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ167 双图：故事图（HTML·一只疯狗与一首被压下去的歌）、义理图（SVG·不如盖之）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公十七年：一只疯狗，一首歌",
    "sub": "不如盖之 · 有诅有祝，祸之本也 · 唯卿为大夫",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "宋庄朝伐陈，获司徒卬",
         "line": "陈轻宋不备，故败。",
         "quote": "（传）十七年春，宋庄朝伐陈，获司徒卬，卑宋也。",
         "note": "伐。", "hi": False},
        {"t": "春", "head": "毁其瓶，重丘人闭门而訽之",
         "line": "孙蒯饮马打坏汲瓶，被关起门来痛骂。",
         "quote": "（传）卫孙蒯田于曹隧，饮马于重丘，毁其瓶。重丘人闭门而訽之。",
         "note": "詈一。", "hi": True},
        {"t": "春", "head": "亲逐而君，尔父为厉",
         "line": "一句骂，把卫国之乱钉在孙氏父子身上。",
         "quote": "（传）「亲逐而君，尔父为厉。是之不忧，而何以田为？」",
         "note": "詈二。", "hi": True},
        {"t": "春", "head": "取重丘，曹人愬于晋",
         "line": "石买、孙蒯伐曹取重丘，曹诉于晋——私怨转成国事。",
         "quote": "（传）夏，卫石买、孙蒯伐曹，取重丘。曹人愬于晋。",
         "note": "报。", "hi": False},
        {"t": "秋", "head": "齐侯围桃，高厚围防",
         "line": "齐以未得志于鲁，再伐北鄙，二军并进。",
         "quote": "（传）秋，齐侯伐我北鄙，围桃。高厚围臧纥于防。",
         "note": "围。", "hi": False},
        {"t": "秋", "head": "宵犯齐师，送之而复",
         "line": "郰叔纥、臧畴、臧贾帅甲三百夜袭齐营，救出臧纥。",
         "quote": "（传）郰叔纥、臧畴、臧贾帅甲三百，宵犯齐师，送之而复。",
         "note": "救。", "hi": True},
        {"t": "秋", "head": "使夙沙卫唁之，且曰无死",
         "line": "齐获臧坚，齐侯遣宦者慰问，又不许其死。",
         "quote": "（传）齐人获臧坚。齐侯使夙沙卫唁之，且曰：「无死！」",
         "note": "礼一。", "hi": True},
        {"t": "秋", "head": "姑又使其刑臣礼于士",
         "line": "君赐不终，却派刑余之臣来慰士——这个礼受不得。",
         "quote": "（传）坚稽首曰：「抑君赐不终，姑又使其刑臣礼于士。」",
         "note": "礼二。", "hi": True},
        {"t": "秋", "head": "以杙抉其伤而死",
         "line": "宁死不受不当之礼，士之节。",
         "quote": "（传）以杙抉其伤而死。",
         "note": "节。", "hi": True},
        {"t": "冬", "head": "邾人伐我南鄙，为齐故也",
         "line": "邾之来，是齐的授意——小国之兵，大国之手。",
         "quote": "（传）冬，邾人伐我南鄙，为齐故也。",
         "note": "附。", "hi": False},
        {"t": "冬", "head": "六人以铍杀诸卢门",
         "line": "华臣欺皋比家弱，使贼杀其宰华吴于向戌之后。",
         "quote": "（传）宋华阅卒。华臣弱皋比之室，使贼杀其宰华吴。贼六人以铍杀诸卢门合左师之后。",
         "note": "乱一。", "hi": True},
        {"t": "冬", "head": "畀余而大璧",
         "line": "囚其妻而索其璧——杀人不为仇，为财。",
         "quote": "（传）遂幽其妻，曰：「畀余而大璧。」",
         "note": "贪。", "hi": True},
        {"t": "冬", "head": "大乱宋国之政，必逐之",
         "line": "宋公看得清楚：这不只是家事，是国政。",
         "quote": "（传）宋公闻之，曰：「臣也不唯其宗室是暴，大乱宋国之政，必逐之！」",
         "note": "断。", "hi": True},
        {"t": "冬", "head": "大臣不顺，国之耻也，不如盖之",
         "line": "向戌以国体为言，把一件凶案盖了下去。",
         "quote": "（传）左师曰：「臣也，亦卿也。大臣不顺，国之耻也。不如盖之。」乃舍之。",
         "note": "纲一。", "hi": True},
        {"t": "冬", "head": "过华臣之门，必骋",
         "line": "替人掩盖者，自己过其门要抽马快跑。",
         "quote": "（传）左师为己短策，苟过华臣之门，必骋。",
         "note": "心。", "hi": True},
        {"t": "冬", "head": "国人逐瘈狗，入于华臣氏",
         "line": "国人不敢逐卿，狗敢；狗入其门，人随之入。",
         "quote": "（传）十一月甲午，国人逐瘈狗，瘈狗入于华臣氏，国人从之。",
         "note": "验。", "hi": True},
        {"t": "冬", "head": "华臣惧，遂奔陈",
         "line": "一只疯狗，替宋国做完了不敢做的事。",
         "quote": "（传）华臣惧，遂奔陈。",
         "note": "果。", "hi": True},
        {"t": "冬", "head": "为平公筑台，妨于农收",
         "line": "皇国父筑台夺农时，子罕请俟农功之毕而公不许。",
         "quote": "（传）宋皇国父为大宰，为平公筑台，妨于农收。子罕请俟农功之毕，公弗许。",
         "note": "役。", "hi": False},
        {"t": "冬", "head": "泽门之晳，实兴我役",
         "line": "筑者作歌颂子罕而诅皇国父——民心分成两半。",
         "quote": "（传）筑者讴曰：「泽门之晳，实兴我役。邑中之黔，实慰我心。」",
         "note": "歌。", "hi": True},
        {"t": "冬", "head": "亲执扑，抶其不勉者",
         "line": "子罕反去打那些不出力的人，把颂歌压下去。",
         "quote": "（传）子罕闻之，亲执扑，以行筑者，而抶其不勉者。",
         "note": "止。", "hi": True},
        {"t": "冬", "head": "有诅有祝，祸之本也",
         "line": "他要的不是民心向己，是民心不要分裂。",
         "quote": "（传）子罕曰：「宋国区区，而有诅有祝，祸之本也。」",
         "note": "纲二。", "hi": True},
        {"t": "冬", "head": "粗缞斩，苴绖、带、杖",
         "line": "晏桓子卒，晏婴服粗麻斩衰，居倚庐、寝苫、枕草。",
         "quote": "（传）齐晏桓子卒。晏婴粗缞斩，苴绖、带、杖，菅屦，食鬻，居倚庐，寝苫，枕草。",
         "note": "服。", "hi": False},
        {"t": "冬", "head": "非大夫之礼也",
         "line": "家臣以为太薄，不合大夫之制。",
         "quote": "（传）其老曰：「非大夫之礼也。」",
         "note": "疑。", "hi": False},
        {"t": "冬", "head": "唯卿为大夫",
         "line": "我不是卿，就不敢用卿之礼——礼从「我也配」开始崩。",
         "quote": "（传）曰：「唯卿为大夫。」",
         "note": "守。", "hi": True},
    ],
}


def build_svg():
    f = Fig("五件小事，一个国本", "cj167b-bu-ru-gai-zhi")

    f.t(60, 86, "一　詈与节", 10.5, LG, "start")
    a = [("亲逐而君", "詈一"), ("尔父为厉", "詈二"),
         ("刑臣礼于士", "礼失"), ("以杙抉伤", "死节")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　盖与心", 10.5, LG, "start")
    b = [("铍杀于卢门", "凶"), ("畀余而大璧", "贪"),
         ("不如盖之", "掩"), ("过门必骋", "心")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBEAE6" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i == 2 else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i == 2 else BR))

    f.t(60, 272, "三　狗、歌与服", 10.5, LG, "start")
    c = [("瘈狗入其门", "替天"), ("有诅有祝", "祸本"),
         ("抶其不勉者", "止讴"), ("唯卿为大夫", "守礼")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：宋庄朝伐陈获司徒卬；孙蒯取重丘而曹愬于晋；齐围桃、高厚围防，郰叔纥等宵犯齐师救臧纥；邾伐鲁南鄙「为齐故也」；国人逐瘈狗而华臣奔陈", 5.6, BR, "start")

    f.concl("不如盖之")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj167a",
                     kicker="CJ167　图一 · 故事图",
                     nav='<a href="../ch/cj166.html">← 上一篇</a>｜<a href="../ch/cj167.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
