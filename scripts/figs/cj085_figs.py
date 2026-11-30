#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ085 双图：故事图（HTML·不肯过河的那一天）、义理图（SVG·君未知战）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "僖公二十二年：不肯过河的那一天",
    "sub": "礼有其地，战有其时",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "公伐邾，取须句，反其君焉",
         "line": "夺了地，把人送回去。",
         "quote": "（传）二十二年春，伐邾，取须句，反其君焉，礼也。",
         "note": "礼不是不争，是争完留一个位。", "hi": True},
        {"t": "春", "head": "不及百年，此其戎乎",
         "line": "辛有看见披发祭野的人。",
         "quote": "（传）辛有适伊川，见被发而祭于野者，曰：不及百年，此其戎乎！其礼先亡矣。",
         "note": "地还在，人先变了。", "hi": True},
        {"t": "秋", "head": "秦、晋迁陆浑之戎于伊川",
         "line": "把戎搬进王畿。",
         "quote": "（传）秋，秦、晋迁陆浑之戎于伊川。",
         "note": "百年之叹，成了实事。", "hi": True},
        {"t": "夏", "head": "子圉将逃归，嬴氏不与",
         "line": "不敢从，亦不敢言。",
         "quote": "（传）对曰：从子而归，弃君命也。不敢从，亦不敢言。",
         "note": "不替别人做决定。", "hi": True},
        {"t": "秋", "head": "公卑邾，不设备而御之",
         "line": "瞧不起对手，就不设防。",
         "quote": "（传）邾人以须句故出师。公卑邾，不设备而御之。",
         "note": "轻慢先失防。", "hi": True},
        {"t": "秋", "head": "蜂虿有毒，而况国乎",
         "line": "臧文仲先引诗，再举虫。",
         "quote": "（传）臧文仲曰：国无小，不可易也。无备，虽众不可恃也。",
         "note": "用小物证大道理。", "hi": True},
        {"t": "秋", "head": "我师败绩。邾人获公胄，县诸鱼门",
         "line": "国君的头盔挂在城门上。",
         "quote": "（传）八月丁未，公及邾师战于升陉，我师败绩。邾人获公胄，县诸鱼门。",
         "note": "败到什么地步，一件器物就说清。", "hi": True},
        {"t": "冬", "head": "宋人既成列，楚人未既济",
         "line": "司马请击半渡。",
         "quote": "（传）宋人既成列，楚人未既济。司马曰：彼众我寡，及其未既济也，请击之。",
         "note": "战机就在这一瞬。", "hi": True},
        {"t": "冬", "head": "公曰：不可。既济而未成列，公曰：未可",
         "line": "两次让，一次都没打。",
         "quote": "（传）公曰：不可。既济而未成列，又以告。公曰：未可。",
         "note": "让的不是礼，是命。", "hi": True},
        {"t": "冬", "head": "既陈而后击之。宋师败绩，公伤股",
         "line": "等人家排好，才动手。",
         "quote": "（传）既陈而后击之。宋师败绩。公伤股，门官歼焉。",
         "note": "门官尽歼，亲兵全没。", "hi": True},
        {"t": "冬", "head": "寡人虽亡国之余，不鼓不成列",
         "line": "他有一套完整的战争礼。",
         "quote": "（传）公曰：君子不重伤，不禽二毛。古之为军也，不以阻隘也。寡人虽亡国之余，不鼓不成列。",
         "note": "三条，都是真的古礼。", "hi": True},
        {"t": "冬", "head": "君未知战。三军以利用也，金鼓以声气也",
         "line": "四字定谳。",
         "quote": "（传）子鱼曰：君未知战。……三军以利用也，金鼓以声气也。",
         "note": "礼不能替代判断。", "hi": True},
    ],
}


def build_svg():
    f = Fig("君未知战", "cj085b-jun-wei-zhi-zhan")

    f.t(60, 86, "一　两败：一败于卑，一败于迂", 10.5, LG, "start")
    a = [("公卑邾，不设备", "轻慢先失防"), ("获公胄，县诸鱼门", "升陉之耻"),
         ("不鼓不成列", "古军礼的残"), ("公伤股，门官歼", "泓之败绩")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 6.0, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.4, (OCH if i == 3 else BR))

    f.t(60, 178, "二　宋襄的三条军礼：真的，但用错了地方", 10.5, LG, "start")
    b = [("不重伤", "不再伤已伤者"), ("不禽二毛", "不擒斑白者"),
         ("不以阻隘", "不凭险要"), ("不鼓不成列", "不打未列阵者")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 6.3, INK)
        f.t(x + 71, 238, n, 6.4, BR)

    f.t(60, 272, "三　子鱼之驳：一层一层，全是常识", 10.5, LG, "start")
    c = [("勍敌隘而不列", "天赞我也"), ("爱重伤则如勿伤", "推到尽头是荒唐"),
         ("爱二毛则如服焉", "推到尽头是投降"), ("三军以利用", "军因利动")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 6.0, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.4, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "礼有其地，战有其时：把朝聘之礼搬到阵前，是让士兵替自己的名声还账", 7.7, BR, "start")

    f.concl("君未知战")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj085a",
                     kicker="CJ085　图一 · 故事图",
                     nav='<a href="../ch/cj084.html">← 上一篇</a>｜<a href="../ch/cj085.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
