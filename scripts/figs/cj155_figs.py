#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ155 双图：故事图（HTML·一间空屋子）、义理图（SVG·成允成功）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公五年：一间空屋子",
    "sub": "成允成功 · 四个无 · 书名罪贪",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "王叔愬戎于晋",
         "line": "周王派卿士王叔陈生到晋国控诉戎人侵陵王室。",
         "quote": "（传）王使王叔陈生愬戎于晋，晋人执之。",
         "note": "讼。", "hi": False},
        {"t": "春", "head": "晋人执之",
         "line": "晋人不理戎人，反把告状的人扣下。",
         "quote": "（传）王使王叔陈生愬戎于晋，晋人执之。",
         "note": "反坐。", "hi": True},
        {"t": "春", "head": "王叔之贰于戎",
         "line": "士鲂如京师，说明王叔两边下注的情状。",
         "quote": "（传）士鲂如京师，言王叔之贰于戎也。",
         "note": "伪信。", "hi": True},
        {"t": "夏", "head": "郑子国来聘，通嗣君",
         "line": "郑僖公新即位，使公子发来鲁聘问。",
         "quote": "（传）夏，郑子国来聘，通嗣君也。",
         "note": "聘。", "hi": False},
        {"t": "夏", "head": "觌鄫大子，以成属鄫",
         "line": "穆叔带鄫太子巫赴晋，办成鄫为鲁属国。",
         "quote": "（传）穆叔觌鄫大子于晋，以成属鄫。",
         "note": "成属。", "hi": True},
        {"t": "夏", "head": "不加「及」字，比诸鲁大夫",
         "line": "书「叔孙豹、鄫大子巫如晋」——一字之省，即降其位。",
         "quote": "（传）书曰：「叔孙豹、鄫大子巫如晋。」言比诸鲁大夫也。",
         "note": "书法。", "hi": True},
        {"t": "夏", "head": "辞不会鸡泽，请听诸侯之好",
         "line": "吴王寿梦使寿越赴晋，补前年不至之歉，请列于诸侯之好。",
         "quote": "（传）吴子使寿越如晋，辞不会于鸡泽之故，且请听诸侯之好。",
         "note": "补信。", "hi": True},
        {"t": "夏", "head": "孟献子、孙文子会吴于善道",
         "line": "晋将为吴合诸侯，使鲁、卫先与吴相见，且告会期。",
         "quote": "（传）晋人将为之合诸侯，使鲁、卫先会吴，且告会期。故孟献子、孙文子会吴于善道。",
         "note": "通。", "hi": False},
        {"t": "秋", "head": "大雩，旱也",
         "line": "秋行求雨之祭，因旱。",
         "quote": "（传）秋，大雩，旱也。",
         "note": "恤。", "hi": False},
        {"t": "秋", "head": "由令尹子辛实侵欲焉",
         "line": "楚人追陈之叛，归罪于令尹不断索取，杀之。",
         "quote": "（传）楚人讨陈叛故，曰：「由令尹子辛实侵欲焉。」乃杀之。",
         "note": "贪。", "hi": True},
        {"t": "秋", "head": "书名，罪其贪",
         "line": "书「楚杀其大夫公子壬夫」——直斥其名。",
         "quote": "（传）书曰：「楚杀其大夫公子壬夫。」贪也。",
         "note": "贬。", "hi": True},
        {"t": "秋", "head": "楚共王于是不刑",
         "line": "君子断：罚不得其正。",
         "quote": "（传）君子谓：「楚共王于是不刑。」",
         "note": "失正。", "hi": True},
        {"t": "秋", "head": "周道挺挺，我心扃扃",
         "line": "逸诗：大路平直，我心明察；谋事不善，当集贤共定。",
         "quote": "（传）《诗》曰：『周道挺挺，我心扃扃，讲事不令，集人来定。』",
         "note": "诗。", "hi": True},
        {"t": "秋", "head": "己则无信，杀人以逞",
         "line": "自己不守信，却杀人来逞快——难乎哉。",
         "quote": "（传）己则无信，而杀人以逞，不亦难乎？",
         "note": "纲。", "hi": True},
        {"t": "秋", "head": "成允成功",
         "line": "《夏书》：先成其信，功乃可成。",
         "quote": "（传）《夏书》曰：『成允成功。』",
         "note": "本。", "hi": True},
        {"t": "秋", "head": "盟于戚，会吴且命戍陈",
         "line": "九月丙午诸侯盟于戚；穆叔以属鄫为不利，使鄫大夫听命于会。",
         "quote": "（传）九月丙午，盟于戚，会吴，且命戍陈也。穆叔以属鄫为不利，使鄫大夫听命于会。",
         "note": "变。", "hi": True},
        {"t": "冬", "head": "我丧陈矣",
         "line": "子囊为令尹，范宣子断晋必失陈。",
         "quote": "（传）范宣子曰：「我丧陈矣！楚人讨贰而立子囊，必改行而疾讨陈。」",
         "note": "断。", "hi": True},
        {"t": "冬", "head": "有陈，非吾事也",
         "line": "陈近于楚，民朝夕急；保有陈国非晋所能，无之而后可。",
         "quote": "（传）陈近于楚，民朝夕急，能无往乎？有陈，非吾事也，无之而后可。",
         "note": "限。", "hi": True},
        {"t": "冬", "head": "戍陈、伐陈、城棣救陈",
         "line": "诸侯戍陈，子囊伐陈，十一月甲午会于城棣以救之。",
         "quote": "（传）冬，诸侯戍陈。子囊伐陈。十一月甲午，会于城棣以救之。",
         "note": "力。", "hi": False},
        {"t": "冬", "head": "宰庀家器为葬备",
         "line": "季文子卒，大夫入敛公在位；家宰收拢家器充葬具。",
         "quote": "（传）季文子卒。大夫入敛，公在位。宰庀家器为葬备。",
         "note": "贫。", "hi": True},
        {"t": "冬", "head": "无衣帛之妾，无食粟之马",
         "line": "四个「无」，从妾到马，从金玉到器备。",
         "quote": "（传）无衣帛之妾，无食粟之马，无藏金玉，无重器备。",
         "note": "证。", "hi": True},
        {"t": "冬", "head": "相三君矣，而无私积",
         "line": "辅佐三代国君而无私人积蓄——可不谓忠乎。",
         "quote": "（传）君子是以知季文子之忠于公室也。相三君矣，而无私积，可不谓忠乎？",
         "note": "忠。", "hi": True},
    ],
}


def build_svg():
    f = Fig("四个无、一笔名、两次属鄫", "cj155b-cheng-yun-cheng-gong")

    f.t(60, 86, "一　伪：信之两假", 10.5, LG, "start")
    a = [("愬戎于晋", "告"), ("晋人执之", "反坐"),
         ("贰于戎", "两头"), ("杀人以逞", "代信")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　变：一年两笔", 10.5, LG, "start")
    b = [("以成属鄫", "办"), ("不加及字", "降"),
         ("以属鄫为不利", "改"), ("听命于会", "还")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　验：四个无", 10.5, LG, "start")
    c = [("无衣帛之妾", "人"), ("无食粟之马", "畜"),
         ("无藏金玉", "财"), ("无私积", "忠")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：郑子国来聘通嗣君；吴寿越辞鸡泽之不会、请听诸侯之好，鲁卫先会吴于善道；大雩因旱；盟戚命戍陈；子囊伐陈，城棣之会救之", 5.6, BR, "start")

    f.concl("成允成功")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj155a",
                     kicker="CJ155　图一 · 故事图",
                     nav='<a href="../ch/cj154.html">← 上一篇</a>｜<a href="../ch/cj155.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
