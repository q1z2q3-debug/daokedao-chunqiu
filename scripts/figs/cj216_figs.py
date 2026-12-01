#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ216 双图：故事图（HTML·一根棍子两件皮衣一匹马）、义理图（SVG·执玉而沉）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "定公三年：一根棍子，两件皮衣，一匹马",
    "sub": "夺之杖以敲之（上年） · 邾子在门台临廷 · 阍以瓶水沃廷 · 夷射姑旋焉 · 命执之弗得 · 滋怒自投于床 · 废于炉炭烂遂卒 · 车五乘殉五人 · 卞急而好洁故及是 · 鲜虞败晋师于平中 · 获晋观虎恃其勇也 · 盟于郯修邾好 · 蔡昭侯两佩两裘 · 献一佩一裘于昭王 · 昭王服之以享蔡侯 · 子常欲之弗与三年止之 · 唐成公两肃爽马 · 唐人窃马而献之子常 · 自拘于司败 · 君以弄马之故隐君身弃国家 · 二三子无辱 · 皆赏之 · 固请而献佩于子常 · 官不共也 · 明日礼不毕将死 · 及汉执玉而沉 · 有若大川 · 以子元为质请伐楚",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公如晋，至河乃复",
         "line": "定公欲朝晋，至河而不得入，故书「乃复」。",
         "quote": "（经）三年春，王正月，公如晋，至河乃复。",
         "note": "复。", "hi": True},
        {"t": "春", "head": "邾子在门台，临廷",
         "line": "一个爱干净的国君，站在门楼上往下看。",
         "quote": "（传）三年春二月辛卯，邾子在门台，临廷。",
         "note": "望。", "hi": True},
        {"t": "春", "head": "阍以瓶水沃廷",
         "line": "上年被夺杖的那个守门人，拎来一瓶水。",
         "quote": "（传）阍以瓶水沃廷。",
         "note": "报。", "hi": True},
        {"t": "春", "head": "邾子望见之，怒",
         "line": "洁癖遇上湿地面，火气先起。",
         "quote": "（传）邾子望见之，怒。",
         "note": "怒。", "hi": True},
        {"t": "春", "head": "阍曰：夷射姑旋焉",
         "line": "一句话，把去年那根杖连本带利讨回。",
         "quote": "（传）阍曰：「夷射姑旋焉。」",
         "note": "诬。", "hi": True},
        {"t": "春", "head": "命执之。弗得，滋怒",
         "line": "抓不到人，怒上加怒。",
         "quote": "（传）命执之。弗得，滋怒，",
         "note": "躁。", "hi": True},
        {"t": "春", "head": "自投于床，废于炉炭，烂，遂卒",
         "line": "四个动作连写，一句比一句近死。",
         "quote": "（传）自投于床，废于炉炭，烂，遂卒。",
         "note": "死。", "hi": True},
        {"t": "春", "head": "先葬以车五乘，殉五人",
         "line": "死得荒唐，葬得酷烈。",
         "quote": "（传）先葬以车五乘，殉五人。",
         "note": "殉。", "hi": True},
        {"t": "春", "head": "庄公卞急而好洁，故及是",
         "line": "六个字，判尽一生。",
         "quote": "（传）庄公卞急而好洁，故及是。",
         "note": "判。", "hi": True},
        {"t": "秋", "head": "鲜虞人败晋师于平中",
         "line": "北方的鲜虞，一战败晋。",
         "quote": "（传）秋九月，鲜虞人败晋师于平中，",
         "note": "兵。", "hi": True},
        {"t": "秋", "head": "获晋观虎，恃其勇也",
         "line": "四字判一将：他太信自己的勇。",
         "quote": "（传）「获晋观虎，恃其勇也。」",
         "note": "勇。", "hi": True},
        {"t": "秋", "head": "秋，葬邾庄公",
         "line": "《经》书葬，而《传》记其殉。",
         "quote": "（经）秋，葬邾庄公。",
         "note": "葬。", "hi": True},
        {"t": "冬", "head": "盟于郯，修邾好也",
         "line": "邾君既死，鲁与新君结好。",
         "quote": "（传）冬，盟于郯，修邾好也。",
         "note": "盟。", "hi": True},
        {"t": "冬", "head": "蔡昭侯为两佩与两裘，以如楚",
         "line": "两副佩、两件皮衣，成了三年的祸根。",
         "quote": "（传）蔡昭侯为两佩与两裘，以如楚，献一佩一裘于昭王。",
         "note": "礼。", "hi": True},
        {"t": "冬", "head": "昭王服之，以享蔡侯",
         "line": "楚王穿戴起来，设享礼宴蔡侯。",
         "quote": "（传）昭王服之，以享蔡侯。",
         "note": "荣。", "hi": True},
        {"t": "冬", "head": "蔡侯亦服其一",
         "line": "他也穿戴了另一套——这一笔，正是祸根。",
         "quote": "（传）蔡侯亦服其一。",
         "note": "伏。", "hi": True},
        {"t": "冬", "head": "子常欲之，弗与，三年止之",
         "line": "令尹索贿不成，就把国君扣了三年。",
         "quote": "（传）子常欲之，弗与。三年止之。",
         "note": "贪。", "hi": True},
        {"t": "冬", "head": "唐成公有两肃爽马，亦三年止之",
         "line": "又一位国君，因两匹马被扣三年。",
         "quote": "（传）唐成公如楚，有两肃爽马，子常欲之，弗与，亦三年止之。",
         "note": "贪二。", "hi": True},
        {"t": "冬", "head": "请代先从者，饮醉而窃马",
         "line": "唐人的谋划：换人、灌醉、偷马。",
         "quote": "（传）唐人或相与谋，请代先从者，许之。饮先从者酒，醉之，窃马而献之子常。",
         "note": "谋。", "hi": True},
        {"t": "冬", "head": "子常归唐侯",
         "line": "马到手，人就放了。",
         "quote": "（传）子常归唐侯。",
         "note": "放。", "hi": True},
        {"t": "冬", "head": "自拘于司败",
         "line": "偷马的人，回过头自己走进司法官那里。",
         "quote": "（传）自拘于司败，",
         "note": "经。", "hi": True},
        {"t": "冬", "head": "君以弄马之故，隐君身，弃国家",
         "line": "臣责君，只九字，而不失礼。",
         "quote": "（传）曰：「君以弄马之故，隐君身，弃国家，群臣请相夫人以偿马，必如之。」",
         "note": "责。", "hi": True},
        {"t": "冬", "head": "寡人之过也，二三子无辱",
         "line": "君认错，只八字，而不失尊。",
         "quote": "（传）唐侯曰：「寡人之过也，二三子无辱。」皆赏之。",
         "note": "恕。", "hi": True},
        {"t": "冬", "head": "蔡人闻之，固请而献佩于子常",
         "line": "同样的路，蔡国也走了一遍。",
         "quote": "（传）蔡人闻之，固请而献佩于子常。",
         "note": "效。", "hi": True},
        {"t": "冬", "head": "官不共也。明日，礼不毕，将死",
         "line": "把「我要」说成「你没办好」，是索贿的雅言。",
         "quote": "（传）子常朝，见蔡侯之徒，命有司曰：「蔡君之久也，官不共也。明日，礼不毕，将死。」",
         "note": "胁。", "hi": True},
        {"t": "冬", "head": "及汉，执玉而沉",
         "line": "出了楚境，到汉水边，把玉沉下去。",
         "quote": "（传）蔡侯归，及汉，执玉而沉，",
         "note": "誓。", "hi": True},
        {"t": "冬", "head": "余所有济汉而南者，有若大川",
         "line": "以大川为证：此生不再南渡。",
         "quote": "（传）曰：「余所有济汉而南者，有若大川！」",
         "note": "证。", "hi": True},
        {"t": "冬", "head": "以其子元与其大夫之子为质，而请伐楚",
         "line": "一国之君，质子于晋，只为伐楚。",
         "quote": "（传）蔡侯如晋，以其子元与其大夫之子为质焉，而请伐楚。",
         "note": "端。", "hi": True},
    ],
}


def build_svg():
    f = Fig("洁、贪、誓", "cj216b-zhi-yu-er-chen")

    f.t(60, 86, "一 一根杖的报", 10.5, LG, "start")
    a = [("门台临廷，瓶水沃廷", "报"), ("夷射姑旋焉", "诬"),
         ("自投于床，废于炉炭", "死"), ("卞急而好洁，故及是", "判")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        och = (i == 3)
        f.rect(x, 98, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if och else BR))

    f.t(60, 178, "二 两君之止", 10.5, LG, "start")
    b = [("两佩两裘，蔡侯亦服其一", "礼"), ("子常欲之，三年止之", "贪"),
         ("肃爽二马，唐侯亦三年", "贪二"), ("窃马自拘，二三子无辱", "经")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        och = (i == 1)
        f.rect(x, 190, 143, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.6, (OCH if och else INK))
        f.t(x + 71, 238, n, 6.0, (OCH if och else BR))

    f.t(60, 272, "三 一誓", 10.5, LG, "start")
    c = [("官不共也，礼毕则死", "胁"), ("及汉，执玉而沉", "誓"),
         ("有若大川", "证"), ("质子于晋，而请伐楚", "端")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.6, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 377, "同年余事：定公如晋至河而复；鲜虞败晋师于平中，获观虎，「恃其勇也」；邾庄公葬以车五乘、殉五人；冬盟于郯，修邾好；", 5.6, BR, "start")
    f.t(76, 389, "蔡侯既归，沉玉誓汉，质子于晋请伐楚——三年后吴入郢，即自此誓起。", 5.6, BR, "start")

    f.concl("执玉而沉，有若大川")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj216a",
                     kicker="CJ216　图一 · 故事图",
                     nav='<a href="../ch/cj215.html">← 上一篇</a>｜<a href="../ch/cj216.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
