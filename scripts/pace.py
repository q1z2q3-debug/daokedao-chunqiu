#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""春秋推进器：取下一篇 / 记时 / 台账 / 生成可复用指令。

用法：
  python3 scripts/pace.py next      # 打印下一篇的完整指令（可直接作为提示词）
  python3 scripts/pace.py start ID  # 记开工时间
  python3 scripts/pace.py done  ID   # 记完工时间，写台账与节拍统计
  python3 scripts/pace.py status    # 进度、节拍、剩余
"""
import json
import os
import sys
import time
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "book", "chapters.json")
LEDGER = os.path.join(ROOT, "book", "推进台账.json")
PACE_MIN = 10  # 一节十分钟

TEMPLATE = """【春秋·第 {n}/255 篇】{cid}　{year}
仓库：{root}
按 book/体例.md 十三节写 book/{cid}-{year}.md，出双图：
  图一 故事图　assets/story/{low}a.html（storylib.render_story，八幕，零外链）
  图二 义理图　assets/fig/{low}b-*.svg（figkit，760×540，赭色≤3处，断语压底）
再：升 VERSION、改 chapters.json 的 state、重生成 卷表、改 README 与 CHANGELOG
→ build_book.py、build_site.py → 截篇页目检 → commit/tag/push → curl 核验 200
→ 总站 runze-daokedao 的 build.py 改 ver 与「已刊」区间 → 重建推送。
收工：python3 scripts/pace.py done {cid}"""


def load():
    with open(BOOK, encoding="utf-8") as f:
        return json.load(f)


def ledger():
    if os.path.exists(LEDGER):
        with open(LEDGER, encoding="utf-8") as f:
            return json.load(f)
    return {"runs": []}


def save_ledger(d):
    with open(LEDGER, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def next_chapter():
    d = load()
    for c in d["chapters"]:
        if c["state"] != "已成":
            return c
    return None


def cmd_next():
    c = next_chapter()
    if not c:
        print("全书二百五十五篇已收尽。")
        return 0
    n = int(c["id"][2:])
    print(TEMPLATE.format(n=n, cid=c["id"], year=c["章题"],
                          low=c["id"].lower(), root=ROOT))
    return 0


def cmd_start(cid):
    d = ledger()
    d["runs"].append({"id": cid, "start": now(), "done": None})
    save_ledger(d)
    print("开工：%s %s" % (cid, now()))


def cmd_done(cid):
    d = ledger()
    for r in reversed(d["runs"]):
        if r["id"] == cid and not r["done"]:
            r["done"] = now()
            break
    else:
        d["runs"].append({"id": cid, "start": None, "done": now()})
    save_ledger(d)
    cmd_status()


def cmd_status():
    d = load()
    led = ledger()
    done = [c for c in d["chapters"] if c["state"] == "已成"]
    total = len(d["chapters"])
    last = done[-1] if done else None
    rec = [r for r in led["runs"] if r["done"] and r["start"]]
    gaps = []
    for a, b in zip(rec, rec[1:]):
        t1 = datetime.strptime(a["done"], "%Y-%m-%d %H:%M:%S")
        t2 = datetime.strptime(b["done"], "%Y-%m-%d %H:%M:%S")
        gaps.append((t2 - t1).total_seconds() / 60)
    print("已成 %d/%d　剩余 %d" % (len(done), total, total - len(done)))
    if last:
        print("最近一篇：%s %s（%s）" % (last["id"], last["章题"], last["state"]))
    if rec[-1:]:
        print("最近完工：%s　%s" % (rec[-1]["id"], rec[-1]["done"]))
    if gaps:
        avg = sum(gaps) / len(gaps)
        print("节拍：实测平均 %.1f 分钟/篇（目标 %d 分钟）" % (avg, PACE_MIN))
    nxt = next_chapter()
    if nxt:
        print("下一篇：%s %s" % (nxt["id"], nxt["章题"]))
    else:
        print("全书收尽。")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "next":
        sys.exit(cmd_next())
    elif cmd == "start":
        cmd_start(sys.argv[2])
    elif cmd == "done":
        cmd_done(sys.argv[2])
    else:
        cmd_status()
