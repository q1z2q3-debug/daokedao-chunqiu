#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ169 双图：故事图（HTML·一个死了不肯闭眼的人）、义理图（SVG·有如河）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公十九年：一个死了不肯闭眼的人",
    "sub": "有如河 · 吾浅之为丈夫也 · 在我而已",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "盟于督扬，曰大毋侵小",
         "line": "诸侯还自沂上，立盟辞五个字。",
         "quote": "（传）十九年春，诸侯还自沂上，盟于督扬，曰：「大毋侵小。」",
         "note": "盟辞。", "hi": True},
        {"t": "春", "head": "执邾悼公，取邾田自漷水",
         "line": "同一年，口号在盟上，土地在车上。",
         "quote": "（传）执邾悼公，以其伐我故。遂次于泗上，疆我田。取邾田，自漷水归之于我。",
         "note": "实。", "hi": True},
        {"t": "春", "head": "赐三命之服，贿荀偃束锦",
         "line": "蒲圃之享，赐六卿三命之服，赏荀偃锦璧马与吴鼎。",
         "quote": "（传）公享晋六卿于蒲圃，赐之三命之服。……贿荀偃束锦，加璧，乘马，先吴寿梦之鼎。",
         "note": "赏。", "hi": False},
        {"t": "春", "head": "瘅疽生疡于头，病，目出",
         "line": "荀偃头上生痈，济河至著雍而病重。",
         "quote": "（传）荀偃瘅疽，生疡于头。济河，及著雍，病，目出。",
         "note": "病。", "hi": True},
        {"t": "春", "head": "请后，曰郑甥可",
         "line": "士匄请见不得，问后嗣，只答三字。",
         "quote": "（传）士匄请见，弗内。请后，曰：「郑甥可。」",
         "note": "托。", "hi": True},
        {"t": "春", "head": "卒，而视，不可含",
         "line": "眼不闭、口不开，玉塞不进去——志未竟。",
         "quote": "（传）二月甲寅，卒，而视，不可含。",
         "note": "志一。", "hi": True},
        {"t": "春", "head": "事吴，敢不如事主",
         "line": "士匄洗手抚尸，许以事嗣——犹视。",
         "quote": "（传）宣子盥而抚之，曰：「事吴，敢不如事主！」犹视。",
         "note": "誓一。", "hi": True},
        {"t": "春", "head": "其为未卒事于齐故也乎",
         "line": "栾盈猜到：他放不下的是那场没打完的仗。",
         "quote": "（传）栾怀子曰：「其为未卒事于齐故也乎？」",
         "note": "猜。", "hi": True},
        {"t": "春", "head": "有如河！乃瞑",
         "line": "一句河誓，让他闭眼受含。",
         "quote": "（传）乃复抚之曰：「主苟终，所不嗣事于齐者，有如河！」乃瞑，受含。",
         "note": "纲。", "hi": True},
        {"t": "春", "head": "吾浅之为丈夫也",
         "line": "士匄出门自省：我把这位大丈夫看得太浅。",
         "quote": "（传）宣子出，曰：「吾浅之为丈夫也。」",
         "note": "省。", "hi": True},
        {"t": "春", "head": "赋《黍苗》，小国仰大国",
         "line": "季武子如晋拜师，喻鲁仰晋如百谷仰膏雨。",
         "quote": "（传）范宣子为政，赋《黍苗》。季武子……曰：「小国之仰大国也，如百谷之仰膏雨焉！」",
         "note": "辞。", "hi": False},
        {"t": "春", "head": "作林钟而铭鲁功",
         "line": "熔齐兵为钟，刻鲁战功——虚名之始。",
         "quote": "（传）季武子以所得于齐之兵，作林钟而铭鲁功焉。",
         "note": "虚。", "hi": True},
        {"t": "春", "head": "昭所获以怒之，亡之道也",
         "line": "臧武仲三问其铭：借人力、妨民时、激大国。",
         "quote": "（传）「小国幸于大国，而昭所获焉以怒之，亡之道也。」",
         "note": "戒。", "hi": True},
        {"t": "春", "head": "废常，不祥；间诸侯，难",
         "line": "齐欲废嫡立庶，仲子三层谏。",
         "quote": "（传）仲子曰：「不可。废常，不祥，间诸侯，难。」",
         "note": "礼。", "hi": True},
        {"t": "春", "head": "在我而已",
         "line": "灵公四字作答：国事化作一人之事。",
         "quote": "（传）公曰：「在我而已。」遂东大子光。",
         "note": "亡音。", "hi": True},
        {"t": "夏", "head": "崔杼微逆光，光杀戎子尸诸朝",
         "line": "密迎故太子，立之；光杀戎子而陈尸于朝，非礼。",
         "quote": "（传）齐侯疾，崔杼微逆光。疾病，而立之。光杀戎子，尸诸朝，非礼也。",
         "note": "变。", "hi": True},
        {"t": "夏", "head": "齐灵公卒，庄公即位",
         "line": "五月壬辰晦灵公卒；执公子牙，夙沙卫奔高唐以叛。",
         "quote": "（传）夏五月壬辰晦，齐灵公卒。庄公即位，执公子牙于句渎之丘。",
         "note": "代。", "hi": False},
        {"t": "秋", "head": "崔杼杀高厚而兼其室",
         "line": "书「齐杀其大夫」，以其从君于昏。",
         "quote": "（传）秋八月，齐崔杼杀高厚于洒蓝而兼其室。书曰：「齐杀其大夫。」从君于昏也。",
         "note": "兼。", "hi": True},
        {"t": "秋", "head": "国人伐子孔，立子产为卿",
         "line": "子孔以专死；子展当国、子西听政、子产为卿。",
         "quote": "（传）子展、子西率国人伐之，杀子孔而分其室。……立子产为卿。",
         "note": "转。", "hi": True},
        {"t": "冬", "head": "见卫在城上，号之，乃下",
         "line": "齐侯围高唐，呼夙沙卫，卫下城相见，答以「无备」。",
         "quote": "（传）冬十一月，齐侯围之，见卫在城上，号之，乃下。问守备焉，以无备告。",
         "note": "奇。", "hi": True},
        {"t": "冬", "head": "夜缒纳师，醢卫于军",
         "line": "殖绰、工偻会夜缒齐师入城，夙沙卫为肉酱。",
         "quote": "（传）殖绰、工偻会夜缒纳师，醢卫于军。",
         "note": "报。", "hi": True},
        {"t": "冬", "head": "齐犹未也，不可以不惧",
         "line": "穆叔赋《载驰》求救，归而城武城——胜后之惧。",
         "quote": "（传）穆叔归曰：「齐犹未也，不可以不惧。」乃城武城。",
         "note": "惧。", "hi": True},
        {"t": "冬", "head": "蹷其本，必不有其宗",
         "line": "石共子卒而其子不哀，孔成子断其必亡宗。",
         "quote": "（传）卫石共子卒，悼子不哀。孔成子曰：「是谓蹷其本，必不有其宗。」",
         "note": "凶。", "hi": False},
    ],
}


def build_svg():
    f = Fig("一死、一铭、一废立", "cj169b-you-ru-he")

    f.t(60, 86, "一　未竟之志", 10.5, LG, "start")
    a = [("卒而视，不可含", "志一"), ("事吴如事主", "誓一"),
         ("犹视", "志二"), ("有如河，乃瞑", "终")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　虚名与亡音", 10.5, LG, "start")
    b = [("林钟铭鲁功", "虚一"), ("借人力·妨民时", "虚二"),
         ("昭所获以怒之", "亡道"), ("在我而已", "亡音")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (2, 3) else BR),
               fill=("#FBEAE6" if i in (2, 3) else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i in (2, 3) else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i in (2, 3) else BR))

    f.t(60, 272, "三　专、变与惧", 10.5, LG, "start")
    c = [("子孔专政而被杀", "罪"), ("立子产为卿", "转"),
         ("杀高厚兼其室", "篡"), ("齐犹未也不可不惧", "戒")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 1 else BR),
               fill=("#FBF3EC" if i == 1 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 1 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 1 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：督扬盟「大毋侵小」而取邾田自漷水；蒲圃享六卿赐三命之服；崔杼微逆光、光杀戎子尸诸朝；士匄侵齐至穀闻丧而还；追赐公孙虿大路；齐晋盟于大隧、穆叔赋《载驰》；石恶不哀而蹷其本", 5.6, BR, "start")

    f.concl("有如河")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj169a",
                     kicker="CJ169　图一 · 故事图",
                     nav='<a href="../ch/cj168.html">← 上一篇</a>｜<a href="../ch/cj169.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
