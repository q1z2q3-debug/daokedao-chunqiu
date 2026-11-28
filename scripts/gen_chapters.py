#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 book/chapters.json：十二公、二百五十五篇，一篇一年。

隐十一、桓十八、庄三十二、闵二、僖三十三、文十八、宣十八、成十八、
襄三十一、昭三十二、定十五、哀二十七，合二百五十五篇。
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUKES = [("隐公", 11), ("桓公", 18), ("庄公", 32), ("闵公", 2), ("僖公", 33),
         ("文公", 18), ("宣公", 18), ("成公", 18), ("襄公", 31), ("昭公", 32),
         ("定公", 15), ("哀公", 27)]
NUM = {1: "元", 2: "二", 3: "三", 4: "四", 5: "五", 6: "六", 7: "七", 8: "八",
       9: "九", 10: "十", 11: "十一", 12: "十二", 13: "十三", 14: "十四",
       15: "十五", 16: "十六", 17: "十七", 18: "十八", 19: "十九", 20: "二十",
       21: "二十一", 22: "二十二", 23: "二十三", 24: "二十四", 25: "二十五",
       26: "二十六", 27: "二十七", 28: "二十八", 29: "二十九", 30: "三十",
       31: "三十一", 32: "三十二", 33: "三十三"}

chapters = []
n = 0
for duke, years in DUKES:
    for y in range(1, years + 1):
        n += 1
        cid = "CJ%03d" % n
        chapters.append({
            "id": cid,
            "公": duke,
            "年": y,
            "章题": "%s%s年" % (duke, NUM[y]),
            "page": "ch/%s.html" % cid.lower(),
            "state": "待成",
        })

d = {"book": "润泽说 道可道之春秋", "version": "0.1.0",
     "count": len(chapters), "dukes": [{"公": k, "年数": v} for k, v in DUKES],
     "chapters": chapters}
out = os.path.join(ROOT, "book", "chapters.json")
json.dump(d, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote %s：%d 篇" % (out, len(chapters)))
