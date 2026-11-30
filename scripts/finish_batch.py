#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批次收尾：把已落的篇并入少年读文本源、图题、元数据、卷表、README，并升版本构建。"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "book")

ids = sys.argv[1].split(",")
ver = sys.argv[2]
readme_line = sys.argv[3] if len(sys.argv) > 3 else None

caps = json.load(open(os.path.join(ROOT, "scripts", "fig_captions.json"), encoding="utf-8"))

# 少年读：截取「十四　少年读」段至 {{story: 之前
y3 = open(os.path.join(ROOT, "scripts", "youth3.py"), encoding="utf-8").read()
for cid in ids:
    f = [x for x in os.listdir(BOOK) if x.startswith(cid) and x.endswith(".md")][0]
    md = open(os.path.join(BOOK, f), encoding="utf-8").read()
    if 'YOUTH["%s"]' % cid in y3:
        continue
    body = md.split("## 十四　少年读")[1].split("{{story:")[0].strip()
    with open(os.path.join(ROOT, "scripts", "youth3.py"), "a", encoding="utf-8") as fh:
        fh.write('\n\nYOUTH["%s"] = """%s\n"""\n' % (cid, body))
    y3 += body

# 图题：从 md 的「本篇题目」取
for cid in ids:
    f = [x for x in os.listdir(BOOK) if x.startswith(cid) and x.endswith(".md")][0]
    md = open(os.path.join(BOOK, f), encoding="utf-8").read()
    m = re.search(r"本篇题目：\*\*(.+?)。\*\*", md)
    title = m.group(1).rstrip("。") if m else caps.get(cid, "")
    caps[cid] = title
json.dump(caps, open(os.path.join(ROOT, "scripts", "fig_captions.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

# 元数据
d = json.load(open(os.path.join(BOOK, "chapters.json"), encoding="utf-8"))
done = []
for ch in d["chapters"]:
    if os.path.exists(BOOK) and any(x.startswith(ch["id"] + "-") for x in os.listdir(BOOK)):
        ch["state"] = "已成"
        done.append(ch["id"])
d["version"] = ver
json.dump(d, open(os.path.join(BOOK, "chapters.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 卷表
lines = ["# 篇目表", "", "全书十二公、二百五十五年，合二百五十五篇。一年一篇，以年为断，不并年、不跨年。", "",
         "| 公 | 年数 | 篇号 | 元年 | 已成 |", "| --- | --- | --- | --- | --- |"]
for g in d["dukes"]:
    cs = [x for x in d["chapters"] if x["公"] == g["公"]]
    lines.append("| %s | %d | %s–%s | %s | %d/%d |" % (
        g["公"], g["年数"], cs[0]["id"], cs[-1]["id"], cs[0]["章题"],
        sum(1 for x in cs if x["state"] == "已成"), len(cs)))
lines += ["", "## 已成篇目", ""]
lines += ["- %s　%s　`ch/%s.html`" % (x["id"], x["章题"], x["id"].lower())
          for x in d["chapters"] if x["state"] == "已成"]
lines += ["", "## 说明", "", "篇号连排，不因成稿先后跳号；未成之篇在站上不出页、不给链，故目录只列已成。"]
open(os.path.join(BOOK, "卷表.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

# README
n = len(done)
last = done[-1]
r = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
r = re.sub(r"- 当前：\*\*v[0-9.]+\*\*，已成 \d+/255 篇（CJ001–CJ\d+）(.*)",
           lambda m: "- 当前：**v%s**，已成 %d/255 篇（CJ001–%s）；%s" % (
               ver, n, last, readme_line if readme_line else m.group(1).strip()),
           r, count=1)
r = re.sub(r"\| \*\*春秋\*\* \| (.*?) \| \*\*\d+/255\*\* \|",
           lambda m: "| **春秋** | %s | **%d/255** |" % (m.group(1), n), r, count=1)
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(r)

open(os.path.join(ROOT, "VERSION"), "w", encoding="utf-8").write(ver + "\n")
print("meta ok　已成 %d/255　最新 %s" % (n, last))
