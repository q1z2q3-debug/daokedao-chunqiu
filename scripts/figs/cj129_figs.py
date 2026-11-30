#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ129 双图：故事图（HTML·鞭子再长也打不到马肚子）、义理图（SVG·国君含垢）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "宣公十五年：鞭子再长，也打不到马肚子",
    "sub": "忍、信、约：三个人各自守住了一样东西",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "虽鞭之长，不及马腹",
         "line": "宋告急，晋欲救，伯宗说：够不到。",
         "quote": "（传）伯宗曰：「不可。古人有言曰：『虽鞭之长，不及马腹。』天方授楚，未可与争。」",
         "note": "力之界。", "hi": True},
        {"t": "春", "head": "国君含垢，天之道也",
         "line": "四句排比，把「忍」说成了天道。",
         "quote": "（传）「川泽纳污，山薮藏疾，瑾瑜匿瑕，国君含垢，天之道也，君其待之。」",
         "note": "容。", "hi": True},
        {"t": "春", "head": "楚子厚赂之，使反其言",
         "line": "解扬被献于楚，楚王拿钱买他的嘴。",
         "quote": "（传）郑人囚而献诸楚，楚子厚赂之，使反其言，不许，三而许之。",
         "note": "三许。", "hi": True},
        {"t": "春", "head": "登诸楼车，遂致其君命",
         "line": "登上高车，喊出来的仍是原话。",
         "quote": "（传）登诸楼车，使呼宋人而告之，遂致其君命。",
         "note": "使命。", "hi": True},
        {"t": "春", "head": "义无二信，信无二命",
         "line": "他把「忠」讲成了一条逻辑。",
         "quote": "（传）「义无二信，信无二命。君之赂臣，不知命也。受命以出，有死无霣，又可赂乎？」",
         "note": "不可买。", "hi": True},
        {"t": "夏", "head": "死而成命，臣之禄也",
         "line": "楚王听完，放他回家。",
         "quote": "（传）「寡君有信臣，下臣获考死，又何求？」楚子舍之以归。",
         "note": "忠之报。", "hi": False},
        {"t": "夏", "head": "毋畏知死而不敢废王命",
         "line": "死去的使者的儿子，跪在马前讨一个说法。",
         "quote": "（传）申犀稽首于王之马前，曰：「毋畏知死而不敢废王命，王弃言焉。」",
         "note": "父亲死成了国家的债。", "hi": True},
        {"t": "夏", "head": "筑室反耕者，宋必听命",
         "line": "盖房、召农回来，让对方看见不走的决心。",
         "quote": "（传）申叔时仆，曰：「筑室反耕者，宋必听命。」从之。",
         "note": "决心可见。", "hi": True},
        {"t": "夏", "head": "登子反之床",
         "line": "半夜进敌营，爬上主将的床把他摇醒。",
         "quote": "（传）使华元夜入楚师，登子反之床，起之曰：「寡君使元以病告……」",
         "note": "胆。", "hi": True},
        {"t": "夏", "head": "易子而食，析骸以爨",
         "line": "把最惨的实情，说到对方心里去。",
         "quote": "（传）「敝邑易子而食，析骸以爨。虽然，城下之盟，有以国毙，不能从也。」",
         "note": "底线。", "hi": True},
        {"t": "夏", "head": "我无尔诈，尔无我虞",
         "line": "退三十里，宋楚平，盟书只有八个字。",
         "quote": "（传）退三十里。宋及楚平，华元为质。盟曰：「我无尔诈，尔无我虞。」",
         "note": "和之定义。", "hi": True},
        {"t": "秋", "head": "结草之报",
         "line": "魏颗从父之治命而嫁妾，老人结草绊敌。",
         "quote": "（传）颗嫁之，曰：「疾病则乱，吾从其治也。」……老人结草以亢杜回，杜回踬而颠。",
         "note": "小善有回响。", "hi": True},
    ],
}


def build_svg():
    f = Fig("含垢·二命·尔虞：三把尺", "cj129b-guo-jun-han-gou")

    f.t(60, 86, "一　含垢：强者要能装脏", 10.5, LG, "start")
    a = [("虽鞭之长不及马腹", "力之界"), ("川泽纳污山薮藏疾", "容"),
         ("瑾瑜匿瑕", "藏"), ("国君含垢，天之道", "断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 122, h, 5.4, INK)
        f.t(x + 71, 146, n, 6.0, BR)

    f.t(60, 178, "二　信无二命：买不动的人", 10.5, LG, "start")
    b = [("三而许之", "伪许"), ("登楼车致君命", "成命"),
         ("义无二信", "一命一信"), ("死而成命，臣之禄", "忠")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　与平：什么能让，什么不能让", 10.5, LG, "start")
    c = [("筑室反耕", "决心可见"), ("易子而食析骸以爨", "实情"),
         ("有以国毙", "底线"), ("我无尔诈尔无我虞", "和之定义")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.2, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：伯宗陈狄五罪而荀林父灭潞「恃才与众亡之道也」；王孙苏争政杀召戴公毛伯卫；魏颗败秦师于辅氏获杜回而结草；晋赏桓子狄臣千室与士伯瓜衍之县「庸庸祗祗」；赵同献俘不敬而天夺之魄；初税亩非礼；冬蝝生而饥", 5.4, BR, "start")

    f.concl("国君含垢")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj129a",
                     kicker="CJ129　图一 · 故事图",
                     nav='<a href="../ch/cj128.html">← 上一篇</a>｜<a href="../ch/cj129.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
