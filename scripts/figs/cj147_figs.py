#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CJ147 双图：故事图（HTML·跑掉的那个人）、义理图（SVG·圣达节）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "figs"))
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")

from figkit import Fig, INK, OCH, BR, LG  # noqa: E402
from storylib import render_story  # noqa: E402

STORY = {
    "title": "成公十五年：跑掉的那个人",
    "sub": "子臧辞位 · 华元去职 · 伯宗之死",
    "hint": "点一幕，展开《左传》原句",
    "acts": [
        {"t": "春", "head": "会于戚，讨曹成公",
         "line": "诸侯在戚相会，讨曹成公，执而送京师。",
         "quote": "（传）十五年春，会于戚，讨曹成公也。执而归诸京师。",
         "note": "讨。", "hi": False},
        {"t": "春", "head": "不及其民也",
         "line": "《春秋》书「晋侯执曹伯」，因其罪未及于民——书法有分寸。",
         "quote": "（传）书曰「晋侯执曹伯」，不及其民也。凡君不道于其民，诸侯讨而执之，则曰某人执某侯。",
         "note": "笔法。", "hi": True},
        {"t": "春", "head": "将见子臧于王而立之",
         "line": "诸侯欲使子臧朝王而立为曹君。",
         "quote": "（传）诸侯将见子臧于王而立之。",
         "note": "逼。", "hi": False},
        {"t": "春", "head": "圣达节，次守节，下失节",
         "line": "子臧引前志：圣人达节，次者守节，下者失节。",
         "quote": "（传）子臧辞曰：「前志有之，曰：『圣达节，次守节，下失节。』」",
         "note": "纲。", "hi": True},
        {"t": "春", "head": "为君，非吾节也",
         "line": "做国君不在我的节里；虽不能圣，岂敢失守。",
         "quote": "（传）「为君，非吾节也。虽不能圣，敢失守乎？」",
         "note": "断。", "hi": True},
        {"t": "春", "head": "遂逃，奔宋",
         "line": "不推辞，不周旋，直接逃到宋国。",
         "quote": "（传）遂逃，奔宋。",
         "note": "决。", "hi": True},
        {"t": "夏", "head": "敌利则进，何盟之有",
         "line": "楚将北侵，子囊以为背晋盟不可，子反答：有利则进，何盟之有。",
         "quote": "（传）子反曰：「敌利则进，何盟之有？」",
         "note": "无信。", "hi": False},
        {"t": "夏", "head": "信以守礼，礼以庇身",
         "line": "申叔时老居申，闻而断：信礼既亡，欲免得乎。",
         "quote": "（传）申叔时……曰：「信以守礼，礼以庇身，信礼之亡，欲免得乎？」",
         "note": "戒。", "hi": True},
        {"t": "秋", "head": "荡泽弱公室，杀公子肥",
         "line": "宋共公葬后，六卿并在；荡泽削弱公室，杀公子肥。",
         "quote": "（传）荡泽弱公室，杀公子肥。",
         "note": "乱。", "hi": True},
        {"t": "秋", "head": "不能治官，敢赖宠乎",
         "line": "华元以「公室卑而不能正」为罪，出奔晋。",
         "quote": "（传）华元曰：「今公室卑而不能正，吾罪大矣。不能治官，敢赖宠乎？」乃出奔晋。",
         "note": "守职。", "hi": True},
        {"t": "秋", "head": "鱼石止华元于河上",
         "line": "鱼石在黄河边拦下他，许其讨；华元请讨，乃反，杀子山。",
         "quote": "（传）鱼石自止华元于河上。请讨，许之，乃反。使华喜、公孙师帅国人攻荡氏，杀子山。",
         "note": "拦与正。", "hi": True},
        {"t": "冬", "head": "出舍于睢上",
         "line": "五大夫出居睢水边，华元两劝不听。",
         "quote": "（传）鱼石、向为人、鳞朱、向带、鱼府出舍于睢上。华元使止之，不可。",
         "note": "分。", "hi": False},
        {"t": "冬", "head": "视速而言疾，有异志焉",
         "line": "鱼府看华元眼快语急：另有打算，现在就要跑。",
         "quote": "（传）鱼府曰：「右师视速而言疾，有异志焉。若不我纳，今将驰矣。」",
         "note": "察人。", "hi": True},
        {"t": "冬", "head": "决睢澨，闭门登陴",
         "line": "登丘望之果驰；追到城下，他已决堤、闭门、登城。",
         "quote": "（传）登丘而望之，则驰。骋而从之，则决睢澨，闭门登陴矣。",
         "note": "决断。", "hi": True},
        {"t": "冬", "head": "五大夫奔楚，向戌为左师",
         "line": "左师、二司寇、二宰奔楚；华元以向戌、老佐、乐裔靖国人。",
         "quote": "（传）左师、二司寇、二宰遂出奔楚。华元使向戌为左师……以靖国人。",
         "note": "压舱。", "hi": False},
        {"t": "冬", "head": "三郤谮杀伯宗",
         "line": "晋三郤诬陷伯宗而杀之，并及栾弗忌；伯州犁奔楚。",
         "quote": "（传）晋三郤害伯宗，谮而杀之，及栾弗忌。伯州犁奔楚。",
         "note": "断纪。", "hi": True},
        {"t": "冬", "head": "善人，天地之纪也",
         "line": "韩献子断：善人是天地的纲纪，屡绝之，不亡何待。",
         "quote": "（传）韩献子曰：「郤氏其不免乎！善人，天地之纪也，而骤绝之，不亡何待？」",
         "note": "重。", "hi": True},
        {"t": "冬", "head": "子好直言，必及于难",
         "line": "伯宗妻每朝必戒：盗憎主人，民恶其上。",
         "quote": "（传）其妻必戒之曰：「『盗憎主人，民恶其上。』子好直言，必及于难。」",
         "note": "家言。", "hi": True},
        {"t": "冬", "head": "会吴于钟离，始通吴也",
         "line": "叔孙侨如会诸侯之大夫与吴会于钟离，始通吴。",
         "quote": "（传）十一月，会吴于钟离，始通吴也。",
         "note": "开南。", "hi": True},
        {"t": "冬", "head": "许迁于叶",
         "line": "许灵公畏郑之逼，请迁于楚；楚公子申迁许于叶。",
         "quote": "（传）许灵公畏逼于郑，请迁于楚。辛丑，楚公子申迁许于叶。",
         "note": "迁。", "hi": False},
    ],
}


def build_svg():
    f = Fig("节：三等之分与三处守", "cj147b-sheng-da-jie")

    f.t(60, 86, "一　辞：节的三种", 10.5, LG, "start")
    a = [("圣达节", "上"), ("次守节", "中"),
         ("下失节", "下"), ("为君非吾节", "断")]
    for i, (h, n) in enumerate(a):
        x = 60 + i * 158
        f.rect(x, 98, 143, 62, stroke=(OCH if i == 3 else BR),
               fill=("#FBF3EC" if i == 3 else "#FCFAF6"))
        f.t(x + 71, 122, h, 5.8, (OCH if i == 3 else INK))
        f.t(x + 71, 146, n, 6.0, (OCH if i == 3 else BR))

    f.t(60, 178, "二　去：华元之职", 10.5, LG, "start")
    b = [("荡泽弱公室", "乱"), ("不能正", "罪"),
         ("不能治官", "守"), ("敢赖宠乎", "断")]
    for i, (h, n) in enumerate(b):
        x = 60 + i * 158
        f.rect(x, 190, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 214, h, 5.8, INK)
        f.t(x + 71, 238, n, 6.0, BR)

    f.t(60, 272, "三　纪：善人与直言", 10.5, LG, "start")
    c = [("谮杀伯宗", "断纪"), ("天地之纪", "重"),
         ("子好直言", "戒"), ("会吴钟离", "开")]
    for i, (h, n) in enumerate(c):
        x = 60 + i * 158
        f.rect(x, 284, 143, 62, stroke=BR, fill="#FCFAF6")
        f.t(x + 71, 308, h, 5.8, INK)
        f.t(x + 71, 332, n, 6.0, BR)

    f.rect(60, 362, 640, 32, stroke=BR, fill="#FCFAF6")
    f.t(76, 383, "同年余事：戚之会讨曹成公而执归京师、书「不及其民」；楚背晋盟北侵郑卫，子反「敌利则进」、申叔时「信礼之亡」；鱼石五人出舍睢上、华元决睢澨而五大夫奔楚；许畏郑而迁于叶", 5.6, BR, "start")

    f.concl("圣达节，次守节，下失节")
    return f.save(os.path.join(ROOT, "assets", "fig"))


if __name__ == "__main__":
    p = render_story(STORY, os.path.join(ROOT, "assets", "story"), "cj147a",
                     kicker="CJ147　图一 · 故事图",
                     nav='<a href="../ch/cj146.html">← 上一篇</a>｜<a href="../ch/cj147.html">回本篇</a>')
    print("story:", p)
    print("svg:", build_svg())
