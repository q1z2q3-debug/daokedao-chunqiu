#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ166 双图：故事图（HTML·一首唱错的诗）、义理图（SVG·歌诗必类）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公十六年：一首唱错的诗",
    "sub": "歌诗必类 · 同讨不庭 · 引领西望",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "葬悼公，平公即位",
         "line": "悼公既葬，平公嗣位——一个时代交接。",
         "quote": "（传）十六年春，葬晋悼公。平公即位。",
         "note": "嗣。", "hi": False},
        {"t": "春", "head": "羊舌肸为傅，改服修官",
         "line": "叔向为太傅，四人为公族大夫；改服、修官、燕于曲沃。",
         "quote": "（传）羊舌肸为傅，张君臣为中军司马，祁奚、韩襄、栾盈、士鞅为公族大夫。改服修官，燕于曲沃。",
         "note": "新政。", "hi": True},
        {"t": "春", "head": "警守而下，会于湨梁",
         "line": "布守备而后出，会诸侯于湨梁。",
         "quote": "（传）警守而下，会于湨梁。",
         "note": "会。", "hi": False},
        {"t": "春", "head": "命归侵田",
         "line": "新君第一令：还所侵之田，先修界而后立威。",
         "quote": "（传）命归侵田。",
         "note": "令一。", "hi": True},
        {"t": "春", "head": "执莒子、邾子以归",
         "line": "以鲁之故执二君，责其通齐、楚之使。",
         "quote": "（传）以我故，执邾宣公、莒犂比公，且曰：「通齐、楚之使。」",
         "note": "威。", "hi": True},
        {"t": "春", "head": "宴于温，使诸大夫舞",
         "line": "诸侯宴饮，令大夫起舞。",
         "quote": "（传）晋侯与诸侯宴于温，使诸大夫舞，曰：「歌诗必类！」",
         "note": "宴。", "hi": False},
        {"t": "春", "head": "齐高厚之诗不类",
         "line": "一首诗配不上舞——同盟的心事照了出来。",
         "quote": "（传）齐高厚之诗不类。",
         "note": "失类。", "hi": True},
        {"t": "春", "head": "诸侯有异志矣",
         "line": "荀偃借一首诗判出离心，逼全场立盟。",
         "quote": "（传）荀偃怒，且曰：「诸侯有异志矣！」",
         "note": "判。", "hi": True},
        {"t": "春", "head": "高厚逃归",
         "line": "逼盟之下，高厚遁归齐国——礼的试探即被验证。",
         "quote": "（传）使诸大夫盟高厚，高厚逃归。",
         "note": "验。", "hi": True},
        {"t": "春", "head": "同讨不庭",
         "line": "六国之大夫立誓，盟辞只五字：同盟成了共讨的契约。",
         "quote": "（传）盟曰：「同讨不庭。」",
         "note": "盟辞。", "hi": True},
        {"t": "春", "head": "许男请迁于晋",
         "line": "许灵公欲离楚托晋，诸侯助迁，许大夫不从。",
         "quote": "（传）许男请迁于晋，诸侯遂迁许。许大夫不可，晋人归诸侯。",
         "note": "弱。", "hi": False},
        {"t": "春", "head": "书曰会郑伯，为夷故也",
         "line": "郑伯列于晋卿之上，左氏特为书法作解。",
         "quote": "（传）书曰：「会郑伯。」为夷故也。",
         "note": "序。", "hi": True},
        {"t": "夏", "head": "伐许，次于函氏",
         "line": "六月次棫林，庚寅伐许，次函氏。",
         "quote": "（传）夏六月，次于棫林。庚寅，伐许，次于函氏。",
         "note": "伐。", "hi": False},
        {"t": "夏", "head": "战于湛阪，楚师败绩",
         "line": "荀偃、栾黡伐楚报杨梁之役；楚公子格大败。",
         "quote": "（传）楚公子格帅师及晋师战于湛阪，楚师败绩。",
         "note": "胜。", "hi": True},
        {"t": "夏", "head": "侵方城之外，复伐许而还",
         "line": "晋势至此极盛，亦至此而止。",
         "quote": "（传）晋师遂侵方城之外，复伐许而还。",
         "note": "势。", "hi": True},
        {"t": "秋", "head": "齐侯围成，孟孺子速徼之",
         "line": "齐再围成，鲁孟庄子拦击。",
         "quote": "（传）秋，齐侯围成，孟孺子速徼之。",
         "note": "截。", "hi": False},
        {"t": "秋", "head": "是好勇，去之以为之名",
         "line": "齐侯避之，说是成全其名——强者退得体面。",
         "quote": "（传）齐侯曰：「是好勇，去之以为之名。」",
         "note": "退。", "hi": True},
        {"t": "秋", "head": "塞海陉而还",
         "line": "速塞要道而回，守亦不亏。",
         "quote": "（传）速遂塞海陉而还。",
         "note": "守。", "hi": False},
        {"t": "冬", "head": "穆叔如晋聘，且言齐故",
         "line": "鲁使叔孙豹赴晋求援，并陈齐患。",
         "quote": "（传）冬，穆叔如晋聘，且言齐故。",
         "note": "请。", "hi": True},
        {"t": "冬", "head": "未禘祀，与民之未息",
         "line": "晋以祭祀未举、民未休息相推。",
         "quote": "（传）晋人曰：「以寡君之未禘祀，与民之未息。不然，不敢忘。」",
         "note": "推。", "hi": True},
        {"t": "冬", "head": "朝不及夕，引领西望",
         "line": "穆叔不诉苦，只摆出一个国家的姿势。",
         "quote": "（传）「敝邑之急，朝不及夕，引领西望曰：『庶几乎！』」",
         "note": "急。", "hi": True},
        {"t": "冬", "head": "比执事之间，恐无及也",
         "line": "等到你们有空，恐怕已来不及——弱者的施压。",
         "quote": "（传）「比执事之间，恐无及也！」",
         "note": "迫。", "hi": True},
        {"t": "冬", "head": "赋《圻父》，偃知罪矣",
         "line": "责爪牙不职；荀偃当场认罪，愿同恤社稷。",
         "quote": "（传）见中行献子，赋《圻父》。献子曰：「偃知罪矣！」",
         "note": "认。", "hi": True},
        {"t": "冬", "head": "赋《鸿雁》卒章，敢使鲁无鸠",
         "line": "以鸿雁哀鸣自比；范宣子许以安集。",
         "quote": "（传）见范宣子，赋《鸿雁》之卒章。宣子曰：「匄在此，敢使鲁无鸠乎？」",
         "note": "诺。", "hi": True},
    ],
}


def build_svg():
    f = Fig("测心、立威、求救", "cj166b-ge-shi-bi-lei")

    f.t(60, 86, "一　新君立政", 10.5, LG, "start")
    a = [("改服修官", "政一"), ("燕于曲沃", "政二"),
         ("命归侵田", "令一"), ("执二君以归", "威")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.8, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　以礼测心", 10.5, LG, "start")
    b = [("歌诗必类", "测一"), ("高厚诗不类", "测二"),
         ("诸侯有异志", "判"), ("高厚逃归", "验")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (1, 3) else BR),
               fill=("#FBEAE6" if i in (1, 3) else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, (OCH if i in (1, 3) else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if i in (1, 3) else BR))

    f.t(60, 272, "三　胜与求救", 10.5, LG, "start")
    c = [("湛阪败楚", "胜"), ("同讨不庭", "盟辞"),
         ("引领西望", "姿势"), ("偃知罪矣·鲁无鸠", "诺")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 3 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：葬悼公；平公即位、叔向为傅；诸侯会湨梁、归侵田、执莒邾二君；许请迁晋而许大夫不可；郑伯列晋卿上「为夷故也」；齐围成、孟庄子塞海陉；鲁求救而晋以禘祀民息相推", 5.6, BR, "start")

    f.concl("歌诗必类")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj166a",
                     kicker="CJ166　图一 · 故事图",
                     nav='<a href="../ch/cj165.html">← 上一篇</a>｜<a href="../ch/cj166.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
