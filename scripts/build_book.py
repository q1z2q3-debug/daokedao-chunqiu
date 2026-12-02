#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《润泽说 道可道之春秋》卷首页与站首页。

源：book/*.md（前言、序、体例、篇目表）；篇文件 book/CJ###-*.md（有则并入目录）
产出：docs/book.html（封面·扉页·前言·序·体例·篇目表）、docs/index.html（目录入口）
用法：python3 scripts/build_book.py
"""
from datetime import date
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import daokedao_book as kit  # noqa: E402

SITE = "https://q1z2q3-debug.github.io/daokedao-chunqiu"
REPO = "https://github.com/q1z2q3-debug/daokedao-chunqiu"
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
def _build_date():
    try:
        return subprocess.check_output(['git', 'log', '-1', '--format=%cd', '--date=short'],
                                       text=True).strip() or date.today().isoformat()
    except Exception:
        return date.today().isoformat()


DATE = _build_date()


def _apk_info():
    cands = sorted(glob.glob(os.path.join(ROOT, "dist", "daokedao-chunqiu-*.apk")),
                   key=lambda p: [int(x) for x in os.path.basename(p).split("-v")[1].split(".apk")[0].split(".")])
    if not cands:
        return "daokedao-chunqiu.apk", "—", "—"
    p = cands[-1]
    mb = os.path.getsize(p) / 1048576.0
    import hashlib
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return os.path.basename(p), ("%.1f MB" % mb), sha[:8]


APK_NAME, APK_SIZE, APK_SHA = _apk_info()
CSS = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
CSS += "\n.wrap table.t{width:100%;table-layout:fixed}\n.wrap table.t td,.wrap table.t th{word-break:break-word}\n"
book = os.path.join(ROOT, "book")
docs = os.path.join(ROOT, "docs")


def md2html(path):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight", path],
                          capture_output=True, text=True, check=True).stdout


COVER = kit.cover(
    title="春秋",
    sub="春秋 · 经传通释读本",
    tag="十 二 公 · 二 百 四 十 二 年",
    seal="春",
    gatha_first=("一字之褒", "荣于华衮"),
    gatha_second=("一字之贬", "严于斧钺"),
    meta=["底本　《春秋》经（杜预注、孔颖达疏本）", "传　《左传》（杨伯峻注参校）",
          "体例　一年一篇 · 每篇十三节 · 双图双版", "v" + VER + " · 二〇二六"],
)

FRONTIS = kit.frontis(
    title="润泽说 道可道之春秋",
    sub="春秋 · 经传通释读本",
    lines=[
        ("底本", "《春秋》经文，依《十三经注疏》本（杜预注、孔颖达疏）；传文用《左传》"),
        ("参校", "《公羊传》《穀梁传》异文、杨伯峻《春秋左传注》、竹添光鸿《左氏会笺》"),
        ("体例", "一年一篇，二百五十五篇；每篇十三节：经文、传文、字义、今译、传旨、注家、分寸、义理、时代之问、跨典、存疑、双卡、双图"),
        ("篇次", "CJ001–CJ255，依十二公年序连排（隐十一、桓十八、庄三十二、闵二、僖三十三、文十八、宣十八、成十八、襄三十一、昭三十二、定十五、哀二十七）"),
        ("图", "图一「故事图」单文件 HTML（可点、可读、可单独开），图二「义理图」手写 SVG（纸墨五色、断语压底）；两种体各出一版，不混用"),
        ("版本", "v%s · 二〇二六" % VER),
    ],
)

SECTIONS = [("前言", "前言-读春秋之前.md"), ("序", "序-为什么读春秋.md"),
            ("体例", "体例.md"), ("篇目表", "卷表.md")]
body = []
for name, fn in SECTIONS:
    p = os.path.join(book, fn)
    if os.path.exists(p):
        body.append('<section class="ch" id="%s">%s</section>' % (name, md2html(p)))

TPL = open(os.path.join(ROOT, "scripts/_shell_book.html"), encoding="utf-8").read()
SHELL = (TPL.replace("__COVER__", COVER).replace("__FRONTIS__", FRONTIS)
            .replace("__BODY__", "\n".join(body))
            .replace("__VER__", VER).replace("__DATE__", DATE)
            .replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE))
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, "book.html"), "w", encoding="utf-8").write(SHELL)

d = json.load(open(os.path.join(book, "chapters.json"), encoding="utf-8"))
done = sum(1 for c in d["chapters"] if glob.glob(os.path.join(book, c["id"] + "-*.md")))
total = len(d["chapters"])

groups = []
for c in d["chapters"]:
    if not glob.glob(os.path.join(book, c["id"] + "-*.md")):
        continue
    if not groups or groups[-1][0] != c["公"]:
        groups.append((c["公"], []))
    groups[-1][1].append(c)
grp_html = "".join(
    '<h3>%s</h3><ul class="list">%s</ul>' % (
        g, "".join('<li><a href="%s">%s　%s</a></li>'
                   % (c["page"], c["id"], c["章题"]) for c in cs))
    for g, cs in groups) or '<ul class="list"><li class="todo">正文尚未开笔。</li></ul>'

INDEX = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>润泽说 道可道之春秋</title>
<style>%s</style>
</head>
<body>
<div class="bar"><div></div><div><span class="bname">润 泽 说 · 道 可 道 之 春 秋</span></div></div>
<div class="wrap">
<h1 class="ch">润泽说 道可道之春秋</h1>
<p>《春秋》经文一万六千余字，记二百四十二年，二百五十五件大事。经文极简，一个字就是一次判决；《左传》极详，一件事的首尾因果、人物的心术、临事的分寸，都在传里。此本一年一篇，经与传并列：先看经如何记事，再看传如何讲因，最后看两者之间那道缝——那才是「义」。</p>
<p><a href="book.html">▸ 进入卷首（封面 · 扉页 · 前言 · 序 · 体例 · 篇目表）</a></p>
<p class="t">已成 %d 篇 / 共 %d 篇　·　v%s</p>
<!-- apk-dl:start -->
<div class="apk-dl"><p><a class="apk-btn" href="dl/__APK__">下载安卓安装包（APK）↓　__APKSZ__</a></p>
<p class="note">零权限、断网可读，含 255 篇全文与 510 张图；校验值见 <a href="dl/SHA256SUMS.txt">SHA256SUMS</a>（SHA-256 __APKSHA__…）。</p></div>
<!-- apk-dl:end -->
<h2>已成篇目</h2>
%s
<div class="foot"><div>润泽说 道可道之春秋　v%s　（%s）</div>
<div><a href="book.html">卷首</a><a href="%s">GitHub</a></div></div>
</div>
</body>
</html>
""" % (CSS, done, total, VER, grp_html, VER, DATE, REPO)

INDEX = (INDEX.replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE)
         .replace("__APKSHA__", APK_SHA))
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(INDEX)
open(os.path.join(docs, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("book.html / index.html 已出，已成 %d/%d 篇" % (done, total))
