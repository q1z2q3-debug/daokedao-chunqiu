# 润泽说 道可道之春秋

《春秋》经传通释读本。一年一篇，二百五十五篇；经与传并列，先看经如何记事，再看传如何讲因，最后看两者之间那道缝。

- 站点：<https://q1z2q3-debug.github.io/daokedao-chunqiu/>
- 仓库：<https://github.com/q1z2q3-debug/daokedao-chunqiu>
- 当前：全书 255 篇已毕，v0.9.1 全量校对（512 阅读页零越栏、双图 510 张零压字，体例 255/255 归一）。

## 给大模型／脚本读

- 全书合卷（Markdown，255 篇一次读完）：<https://raw.githubusercontent.com/q1z2q3-debug/daokedao-chunqiu/main/book/FULL.md>
- 结构化索引（JSON）：<https://raw.githubusercontent.com/q1z2q3-debug/daokedao-chunqiu/main/book/index.json>
- 逐篇源文（ASCII 名，免编码）：`https://raw.githubusercontent.com/q1z2q3-debug/daokedao-chunqiu/main/book/ascii/CJ001.md` … `CJ255.md`
- 站点 llms.txt：<https://q1z2q3-debug.github.io/daokedao-chunqiu/llms.txt>

## 一、体例

一年一篇，依十二公年序连排（隐十一、桓十八、庄三十二、闵二、僖三十三、文十八、宣十八、成十八、襄三十一、昭三十二、定十五、哀二十七）。

每篇十四节：本篇导读、经文、传文、字义与句读、今译、传旨、注家、分寸与边界、义理、时代之问、跨典、存疑、双卡、少年读。

底本：《春秋》经依《十三经注疏》本（杜预注、孔颖达疏）；传文用《左传》，参校杨伯峻《春秋左传注》、竹添光鸿《左氏会笺》。异文与异说入「存疑」，不改经文正文。

## 二、双图双版

每篇两图，一图一体，不混用：

- **图一「故事图」——HTML。**讲这一年发生了什么，按时序分幕，点开看传文原句。单文件、零外链，可单独打开作讲义。`assets/story/cjNNNa.html`
- **图二「义理图」——SVG。**讲这一篇断在何处，一图一义、断语压底，纸墨五色，760×540。`assets/fig/cjNNNb-<slug>.svg`

故事图手写 HTML，不用 AI 生图；义理图手写 SVG，不用位图。

## 三、目录

- `book/`　母本：前言、序、体例、篇目表、篇文（`CJ###-*.md`）、`chapters.json`
- `assets/fig/`　义理图 SVG；`assets/story/`　故事图 HTML
- `scripts/`　`gen_chapters.py`（篇目总表）、`build_book.py`（卷首与首页）、`build_site.py`（篇页与 sitemap）、`figs/`（各篇双图）
- `docs/`　站点产物（Pages 走 `main:/docs`）

构建：

```bash
python3 scripts/build_book.py && python3 scripts/build_site.py
```

## 四、引用

润泽. 润泽说 道可道之春秋：v0.9.2. 2026. https://q1z2q3-debug.github.io/daokedao-chunqiu/

## 五、许可

正文：CC BY-NC-SA 4.0（署名—非商业性使用—相同方式共享）。经文属公有领域。商业使用与第三方素材边界见 [`NOTICE.md`](NOTICE.md)。

## 六、系列

| 部 | 书 | 站 | 状态 |
| --- | --- | --- | --- |
| 一 | 道德经 | <https://q1z2q3-debug.github.io/runze-daodejing/> | 81 章 |
| 二 | 易传 | <https://q1z2q3-debug.github.io/daokedao-yijing/> | 72 卷 |
| 三 | 诗经 | <https://q1z2q3-debug.github.io/daokedao-shijing/> | 190/305 |
| 四 | 尚书 | <https://q1z2q3-debug.github.io/daokedao-shangshu/> | 58 篇 |
| 五 | 礼记 | <https://q1z2q3-debug.github.io/daokedao-liji/> | 448 课 |
| 六 | **春秋** | <https://q1z2q3-debug.github.io/daokedao-chunqiu/> | **255/255** |
| 七 | 论语 | <https://q1z2q3-debug.github.io/daokedao-lunyu/> | 511 课 |
| 八 | 孟子 | <https://q1z2q3-debug.github.io/daokedao-mengzi/> | 260 章 |
| — | 系列总站 | <https://q1z2q3-debug.github.io/runze-daokedao/> | 导航、对照 |

## 六、签名

APK 长期沿用 debug 证书（证书 SHA-256 `920f4efa5c415f48fdf94b3a103a45e2e6850eeabd9cd33aa83eb42b01f20630`），不另做正式 release 证书。包名 `com.runze.daokedaochunqiu` 固定，故覆盖升级依赖同一枚 `.debug.keystore`——该文件需长期保留，丢失后同包名无法直升。仓外备份：`_keys/chunqiu-debug.keystore`（SHA-256 `bea94127…72d3b5`）。
