#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ163 双图：故事图（HTML·三个让位的人，一个自取恶名的人）、义理图（SVG·让，礼之主也）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "襄公十三年：三个让位的人，一个自取恶名的人",
    "sub": "让，礼之主也 · 自知其过 · 三覆诱吴",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "书劳于庙，礼也",
         "line": "公自晋归，孟献子记功于太庙——策勋之礼。",
         "quote": "（传）十三年春，公至自晋，孟献子书劳于庙，礼也。",
         "note": "礼一。", "hi": False},
        {"t": "夏", "head": "邿乱，分为三。师救邿，遂取之",
         "line": "救而取之，左氏借此立书法三例。",
         "quote": "（传）夏，邿乱，分为三。师救邿，遂取之。",
         "note": "取。", "hi": False},
        {"t": "夏", "head": "书取言易，用大师曰灭，弗地曰入",
         "line": "同样「打下来」，因费与占而分三等。",
         "quote": "（传）凡书「取」，言易也。用大师焉曰「灭」，弗地曰「入」。",
         "note": "法。", "hi": True},
        {"t": "夏", "head": "荀罃、士鲂卒，蒐于绵上以治兵",
         "line": "两帅相继而亡，晋侯在绵上重排四军之帅。",
         "quote": "（传）荀罃、士鲂卒。晋侯蒐于绵上以治兵。",
         "note": "起。", "hi": False},
        {"t": "夏", "head": "伯游长。非能贤也，请从伯游",
         "line": "士匄辞中军：先拆掉自己的资格，再让。",
         "quote": "（传）辞曰：「伯游长。昔臣习于知伯，是以佐之，非能贤也。请从伯游。」",
         "note": "让一。", "hi": True},
        {"t": "夏", "head": "使韩起将上军，辞以赵武",
         "line": "第二让：上军之帅，让给赵武。",
         "quote": "（传）使韩起将上军，辞以赵武。",
         "note": "让二。", "hi": False},
        {"t": "夏", "head": "臣不如韩起。君其听之",
         "line": "第三让：连骄侈的栾黡，也不敢违众让。",
         "quote": "（传）又使栾黡，辞曰：「臣不如韩起。韩起愿上赵武，君其听之！」",
         "note": "让三。", "hi": True},
        {"t": "夏", "head": "新军无帅，晋侯难其人",
         "line": "宁可虚一位，不肯滥一人；令什吏率属以下军。",
         "quote": "（传）新军无帅，晋侯难其人，使其什吏，率其卒乘官属，以从于下军，礼也。",
         "note": "度。", "hi": True},
        {"t": "夏", "head": "晋国之民，是以大和，诸侯遂睦",
         "line": "三让之果：民和、诸侯睦，八字而已。",
         "quote": "（传）晋国之民，是以大和，诸侯遂睦。",
         "note": "果。", "hi": True},
        {"t": "夏", "head": "让，礼之主也",
         "line": "礼之体在仪，其主在让。",
         "quote": "（传）君子曰：「让，礼之主也。」",
         "note": "纲。", "hi": True},
        {"t": "夏", "head": "栾黡为汰，弗敢违也",
         "line": "骄者亦不敢违——风气之力，大于个人之性。",
         "quote": "（传）「范宣子让，其下皆让。栾黡为汰，弗敢违也。」",
         "note": "证一。", "hi": False},
        {"t": "夏", "head": "一人刑善，百姓休和",
         "line": "一人效善，百官安和——风气由一具体的人示范。",
         "quote": "（传）「一人刑善，百姓休和，可不务乎？」",
         "note": "证二。", "hi": True},
        {"t": "夏", "head": "君子尚能而让其下，小人农力以事其上",
         "line": "治世：争的是事。",
         "quote": "（传）「世之治也，君子尚能而让其下，小人农力以事其上。」",
         "note": "治。", "hi": True},
        {"t": "夏", "head": "君子称其功，小人伐其技",
         "line": "乱世：争的是名。上下无礼，乱虐并生。",
         "quote": "（传）「及其乱也，君子称其功以加小人，小人伐其技以冯君子。」",
         "note": "乱。", "hi": True},
        {"t": "夏", "head": "国家之敝，恒必由之",
         "line": "七字落定：争名者，国必敝。",
         "quote": "（传）「国家之敝，恒必由之。」",
         "note": "断。", "hi": True},
        {"t": "秋", "head": "请为灵若厉，大夫择焉",
         "line": "楚共王自数鄢陵之罪，自请恶谥。",
         "quote": "（传）「请为『灵』若『厉』。大夫择焉！」",
         "note": "自知。", "hi": True},
        {"t": "秋", "head": "莫对。及五命乃许",
         "line": "无人敢答，五次命之乃许——见其为真。",
         "quote": "（传）莫对。及五命乃许。",
         "note": "诚。", "hi": True},
        {"t": "秋", "head": "而知其过，可不谓共乎",
         "line": "君自贬，臣予「共」——自知换来体面。",
         "quote": "（传）子囊曰：「……而知其过，可不谓共乎？请谥之『共』。」",
         "note": "谥。", "hi": True},
        {"t": "秋", "head": "吴乘我丧，必易我而不戒",
         "line": "养由基料敌：乘丧者必骄，骄则可诱。",
         "quote": "（传）养叔曰：「吴乘我丧，谓我不能师也，必易我而不戒。」",
         "note": "料。", "hi": False},
        {"t": "秋", "head": "子为三覆以待我，我请诱之",
         "line": "三处伏兵，一战而大败吴师于庸浦。",
         "quote": "（传）「子为三覆以待我，我请诱之。」子庚从之。战于庸浦，大败吴师。",
         "note": "术。", "hi": True},
        {"t": "秋", "head": "君子以吴为不吊",
         "line": "乘人之丧而取利，胜亦不祥。",
         "quote": "（传）君子以吴为不吊。《诗》曰：「不吊昊天，乱靡有定。」",
         "note": "讥。", "hi": True},
        {"t": "冬", "head": "城防，书事，时也",
         "line": "筑城合时令；欲早城，臧武仲请俟农事毕。",
         "quote": "（传）冬，城防，书事，时也。……臧武仲请俟毕农事，礼也。",
         "note": "时。", "hi": True},
        {"t": "冬", "head": "岁习其祥，祥习则行",
         "line": "石㚟引先王卜征之法：卜不是求答案，是求自省。",
         "quote": "（传）「先王卜征五年，而岁习其祥，祥习则行，不习则增修德而改卜。」",
         "note": "卜。", "hi": False},
        {"t": "冬", "head": "止郑一卿……焉用之",
         "line": "扣一人只使郑更固于晋；放一人反使其君臣相怨。",
         "quote": "（传）「止郑一卿，以除其偪，使睦而疾楚，以固于晋，焉用之？」",
         "note": "量。", "hi": True},
        {"t": "冬", "head": "楚人归之",
         "line": "一句「焉用之」，换来一次放归。",
         "quote": "（传）楚人归之。",
         "note": "果。", "hi": False},
    ],
}


def build_svg():
    f = Fig("三让、一谥、一诱", "cj163b-rang-li-zhi-zhu")

    f.t(60, 86, "一　让：三辞定四军", 10.5, LG, "start")
    a = [("伯游长", "辞一"), ("辞以赵武", "辞二"),
         ("臣不如韩起", "辞三"), ("新军虚帅", "度")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBEAE6" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　治：争事与争名", 10.5, LG, "start")
    b = [("尚能让其下", "治"), ("称功伐其技", "乱"),
         ("懿德·不争", "治之实"), ("昏德·争善", "乱之实")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=(OCH if i in (0, 2) else BR),
               fill=("#FBF3EC" if i in (0, 2) else "#FCFAF6"))
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, (OCH if i in (0, 2) else BR))

    f.t(60, 272, "三　自知与料敌", 10.5, LG, "start")
    c = [("请为灵若厉", "自知"), ("五命乃许", "其诚"),
         ("谥之共", "体面"), ("三覆诱吴", "术")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=(OCH if i == 2 else BR),
               fill=("#FBF3EC" if i == 2 else "#FCFAF6"))
        f.t(x + 71, 308, h, 5.8, (OCH if i == 2 else INK))
        f.t(x + 71, 332, n, 6.0, (OCH if i == 2 else BR))

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：书劳于庙；救邿遂取，「取／灭／入」三例；晋民大和而诸侯睦；吴乘丧而伐，君子以为不吊；城防俟农隙；石㚟说子囊放良霄「焉用之」", 5.6, BR, "start")

    f.concl("让，礼之主也")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj163a",
                     kicker="CJ163　图一 · 故事图",
                     nav='<a href="../ch/cj162.html">← 上一篇</a>｜<a href="../ch/cj163.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
