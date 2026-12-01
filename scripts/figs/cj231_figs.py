#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ231 双图：故事图（HTML·先抢什么）、义理图（SVG·旧章不可亡也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "哀公三年：先抢什么",
    "sub": "齐卫围戚求援于中山 · 司铎火逾公宫桓僖灾 · 救火者皆曰顾府 · 南宫敬叔出御书庀女而不在死 · 子服景伯出礼书命不共有常刑 · 校人乘马巾车脂辖 · 济濡帷幕郁攸从之蒙葺公屋 · 自大庙始外内以悛 · 有不用命则有常刑无赦 · 公父文伯驾乘车 · 季桓子御公立于象魏之外 · 伤人则止财可为也 · 命藏象魏旧章不可亡也 · 无备而官办者犹拾瀋也 · 去表之槀道还公宫 · 孔子在陈闻火曰其桓僖乎 · 周人杀苌弘 · 季孙命正常无死 · 男也则以告而立之 · 正常载以如朝遂奔卫 · 康子请退 · 则或杀之矣 · 召正常正常不反 · 赵鞅围朝歌荀寅犯师而出奔邯郸 · 杀士皋夷",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "火", "head": "司铎火，逾公宫，桓、僖灾",
         "line": "火从宫署烧到两座祖庙。",
         "quote": "（传）夏五月辛卯，司铎火。火逾公宫，桓、僖灾。",
         "note": "灾。", "hi": True},
        {"t": "火", "head": "救火者皆曰：顾府",
         "line": "众人之见：先抢财物。",
         "quote": "（传）救火者皆曰：「顾府。」",
         "note": "常。", "hi": True},
        {"t": "火", "head": "南宫敬叔出御书：庀女而不在，死",
         "line": "第一道令，钉在一个人身上。",
         "quote": "（传）南宫敬叔至，命周人出御书，俟于宫，曰：「庀女而不在，死。」",
         "note": "书。", "hi": True},
        {"t": "火", "head": "子服景伯出礼书：有常刑",
         "line": "第二道令，先书而后法。",
         "quote": "（传）子服景伯至，命宰人出礼书，以待命，命不共，有常刑。",
         "note": "礼。", "hi": True},
        {"t": "火", "head": "校人乘马，巾车脂辖",
         "line": "一切备好，随时能动。",
         "quote": "（传）校人乘马，巾车脂辖。百官官备，府库慎守，官人肃给。",
         "note": "备。", "hi": True},
        {"t": "火", "head": "济濡帷幕，郁攸从之",
         "line": "湿帷幕盖屋，救火具随行。",
         "quote": "（传）济濡帷幕，郁攸从之，蒙葺公屋。",
         "note": "器。", "hi": True},
        {"t": "火", "head": "自大庙始，外内以悛",
         "line": "从最重要的地方起，一处一处救。",
         "quote": "（传）自大庙始，外内以悛，助所不给。有不用命，则有常刑，无赦。",
         "note": "序。", "hi": True},
        {"t": "火", "head": "公父文伯命驾乘车",
         "line": "先给国君备好一辆车。",
         "quote": "（传）公父文伯至，命校人驾乘车。",
         "note": "君。", "hi": True},
        {"t": "火", "head": "御公立于象魏之外",
         "line": "执政亲自驾车，把国君送到阙门。",
         "quote": "（传）季桓子至，御公立于象魏之外。",
         "note": "安。", "hi": True},
        {"t": "火", "head": "伤人则止，财可为也",
         "line": "火场上最高的一句。",
         "quote": "（传）命救火者伤人则止，财可为也。",
         "note": "人。", "hi": True},
        {"t": "火", "head": "命藏象魏：旧章不可亡也",
         "line": "典章比宫殿更该保住。",
         "quote": "（传）命藏《象魏》，曰：「旧章不可亡也。」",
         "note": "本。", "hi": True},
        {"t": "火", "head": "无备而官办者，犹拾瀋也",
         "line": "临时张皇，等于没有。",
         "quote": "（传）富父槐至，曰：「无备而官办者，犹拾瀋也。」",
         "note": "讥。", "hi": True},
        {"t": "火", "head": "去表之槀，道还公宫",
         "line": "把话变成工程：清枯草、开隔道。",
         "quote": "（传）于是乎去表之槀，道还公宫。",
         "note": "工。", "hi": True},
        {"t": "火", "head": "孔子在陈，闻火，曰：其桓、僖乎",
         "line": "不在其位，而识其政。",
         "quote": "（传）孔子在陈，闻火，曰：「其桓、僖乎！」",
         "note": "识。", "hi": True},
        {"t": "周", "head": "刘、范世为婚姻，苌弘事刘文公",
         "line": "一个人的立场，成了一个王室的代价。",
         "quote": "（传）刘氏、范氏世为婚姻，苌弘事刘文公，故周与范氏。",
         "note": "党。", "hi": True},
        {"t": "周", "head": "赵鞅以为讨，周人杀苌弘",
         "line": "王室杀自己的大夫，以谢诸侯。",
         "quote": "（传）赵鞅以为讨，六月癸卯，周人杀苌弘。",
         "note": "谢。", "hi": True},
        {"t": "嗣", "head": "季孙命正常曰：无死",
         "line": "最好的交代：你别为我死，去办事。",
         "quote": "（传）秋，季孙有疾，命正常曰：「无死。",
         "note": "命。", "hi": True},
        {"t": "嗣", "head": "男也则以告而立之，女也则肥也可",
         "line": "一道最清楚的继承程序。",
         "quote": "（传）「南孺子之子，男也，则以告而立之。女也，则肥也可。」",
         "note": "程。", "hi": True},
        {"t": "嗣", "head": "季孙卒，康子即位",
         "line": "程序走完了第一步。",
         "quote": "（传）季孙卒，康子即位。",
         "note": "立。", "hi": True},
        {"t": "嗣", "head": "南氏生男，正常载以如朝",
         "line": "把孩子装上車，拉到朝堂上。",
         "quote": "（传）既葬，康子在朝，南氏生男，正常载以如朝，告曰：「……今生矣，男也，敢告。」",
         "note": "报。", "hi": True},
        {"t": "嗣", "head": "遂奔卫",
         "line": "报而不居功，报完就走。",
         "quote": "（传）遂奔卫。",
         "note": "退。", "hi": True},
        {"t": "嗣", "head": "康子请退",
         "line": "他也懂程序，先请让位。",
         "quote": "（传）康子请退。",
         "note": "让。", "hi": True},
        {"t": "嗣", "head": "公使共刘视之，则或杀之矣",
         "line": "去看孩子，孩子已死。",
         "quote": "（传）公使共刘视之，则或杀之矣，乃讨之。",
         "note": "破。", "hi": True},
        {"t": "嗣", "head": "召正常，正常不反",
         "line": "召他不回，因事已不可为。",
         "quote": "（传）召正常，正常不反。",
         "note": "知。", "hi": True},
        {"t": "晋", "head": "赵鞅围朝歌，荀寅伐其郛",
         "line": "被围的人，攻自己的外城。",
         "quote": "（传）冬十月，晋赵鞅围朝歌，师于其南。荀寅伐其郛，",
         "note": "困。", "hi": True},
        {"t": "晋", "head": "使其徒自北门入，己犯师而出",
         "line": "里应外合，突围走了。",
         "quote": "（传）「使其徒自北门入，己犯师而出。癸丑，奔邯郸。",
         "note": "出。", "hi": True},
        {"t": "晋", "head": "赵鞅杀士皋夷，恶范氏也",
         "line": "晋乱已到「杀其族」。",
         "quote": "（传）十一月，赵鞅杀士皋夷，恶范氏也。",
         "note": "族。", "hi": True},
        {"t": "余", "head": "城启阳、伐曹、围邾",
         "line": "鲁宋亦各用兵。",
         "quote": "（经）季孙斯、叔孙州仇帅师城启阳。（经）宋乐髡帅师伐曹。（经）叔孙州仇、仲孙何忌帅师围邾。",
         "note": "兵。", "hi": True},
    ],
}


def build_svg():
    f = Fig("书、人、章", "cj231b-jiu-zhang-bu-ke-wang")

    f.t(60, 86, "一 火场上的次序", 10.5, LG, "start")
    a = [("皆曰顾府", "众"), ("出御书", "南宫"), ("出礼书", "景伯"),
         ("驾乘车", "文伯"), ("立于象魏之外", "桓子"),
         ("伤人则止", "财可为也"), ("命藏象魏", "章")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 92
        och = (i == 5)
        f.rect(x, 98, 84, 64, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 42, 118, h[:8], 5.0, (OCH if och else INK))
        if len(h) > 8:
            f.t(x + 42, 132, h[8:], 5.0, (OCH if och else INK))
        f.t(x + 42, 152, n, 5.8, (OCH if och else BR))

    f.t(60, 182, "二 旧章与遗孤", 10.5, LG, "start")
    b = [("旧章不可亡也", "法存"), ("无备而官办，犹拾瀋", "讥"),
         ("去表之槀，道还公宫", "工"), ("男也则以告而立之", "程"),
         ("则或杀之矣", "人亡")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 130
        och = (i == 4)
        f.rect(x, 194, 118, 62, stroke=(OCH if och else BR), fill=("#FBEAE6" if och else "#FCFAF6"))
        f.t(x + 59, 216, h[:9], 5.4, (OCH if och else INK))
        if len(h) > 9:
            f.t(x + 59, 230, h[9:], 5.4, (OCH if och else INK))
        f.t(x + 59, 248, n, 5.8, (OCH if och else BR))

    f.t(60, 276, "三 周与晋", 10.5, LG, "start")
    c = [("苌弘事刘文公，周与范氏", "党"), ("赵鞅以为讨，周人杀苌弘", "谢"),
         ("荀寅犯师而出，奔邯郸", "出"), ("赵鞅杀士皋夷", "族")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 288, 143, 58, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 313, h, 5.3, INK)
        f.t(x + 71, 333, n, 5.6, BR)

    f.rect(60, 358, 640, 34, stroke=BR, fill="#FCFAF6")
    f.t(76, 373, "一场火是一道考题：先救什么，就露出什么。众人先抢府库，士先抢书，执政先救人与藏法；", 5.6, BR, "start")
    f.t(76, 386, "而同一国之内，遗孤却被人杀死——旧章存而人亡，是此年最痛的一笔。", 5.6, BR, "start")

    f.concl("旧章不可亡也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj231a",
                     kicker="CJ231　图一 · 故事图",
                     nav='<a href="../ch/cj230.html">← 上一篇</a>｜<a href="../ch/cj231.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
