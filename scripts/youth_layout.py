#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""统一篇目布局：十三 双卡 → 十四 少年读 → 双图（故事图、义理图）。

幂等：每次运行都按 youth1/2/3 的文本重排，删除旧占位与旧少年读节。
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import youth1
import youth2
import youth3

YOUTH = {}
YOUTH.update(youth1.YOUTH)
YOUTH.update(youth2.YOUTH)
YOUTH.update(youth3.YOUTH)

HEAD = "## 十四　少年读"
PLACE = re.compile(r"^[ \t]*\{\{(?:story|fig):[^}]*\}\}[ \t]*\n?", re.M)


CAP = json.load(open(os.path.join(ROOT, "scripts", "fig_captions.json"), encoding="utf-8"))


def verdict(s):
    m = re.search(r"断语[：:]\s*([^\n。]+)", s)
    if not m:
        return ""
    return m.group(1).replace("*", "").strip(" 　—·")


def layout(path, body):
    s = open(path, encoding="utf-8").read()
    title = os.path.basename(path).split("-", 1)[1].replace(".md", "")
    cid = os.path.basename(path)[:5].lower()
    # 1. 去旧占位
    s = PLACE.sub("", s)
    # 2. 去旧少年读（至文末）
    s = re.sub(r"\n*## 十四　少年读\n.*", "", s, flags=re.S)
    s = s.rstrip("\n")
    # 3. 追加
    v = verdict(s)
    cap = CAP.get(os.path.basename(path)[:5], "") or v
    caption_fig = "义理图 · " + cap if cap else "义理图"
    tail = "\n\n%s\n\n%s\n\n{{story:%sa|故事图 · %s}}\n\n{{fig:%sb|%s}}\n" % (
        HEAD, body.strip(), cid, title, cid, caption_fig)
    open(path, "w", encoding="utf-8").write(s + tail)


if __name__ == "__main__":
    for cid in sorted(YOUTH):
        hits = glob.glob("book/%s-*.md" % cid)
        if not hits:
            print("%-6s 缺篇" % cid)
            continue
        layout(hits[0], YOUTH[cid])
        print("%-6s ok" % cid)
