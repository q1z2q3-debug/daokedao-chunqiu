#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为各篇追加「十四　少年读」栏目（幂等：已有则整节替换至文末）。"""
import glob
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


def upsert(cid, body):
    hits = glob.glob("book/%s-*.md" % cid)
    if not hits:
        return "%-6s 缺篇" % cid
    path = hits[0]
    s = open(path, encoding="utf-8").read().rstrip("\n")
    section = HEAD + "\n\n" + body.strip() + "\n"
    if HEAD in s:
        s = re.sub(r"\n*## 十四　少年读\n.*", "\n\n" + section, s, flags=re.S)
        action = "改"
    else:
        s = s + "\n\n" + section
        action = "加"
    open(path, "w", encoding="utf-8").write(s.rstrip("\n") + "\n")
    return "%-6s %s %d 字" % (cid, action, len(body))


if __name__ == "__main__":
    for cid in sorted(YOUTH):
        print(upsert(cid, YOUTH[cid]))
