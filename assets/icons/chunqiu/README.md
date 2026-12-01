# 春秋 · 应用图标（春印）

## 定稿

- 形：米色纸底（`#F7F4EE`），双细赭环（`#9A4B2A`，外 6px/50%、内 2px/42%），环内一方朱印（452 方），印内白文「春」，字 350 号加 8px 描边，取汉印白文之厚。
- 义：全书以「一字」为判，印即判；「春」为四时之首，亦为书名之半。纸、环、印三层，与《论语》圆环人物、《礼记》方印同族而异制。
- 48px 实拍可辨：印块为面、春字为骨，不散不糊。

## 三稿比选（见 `三稿并排_1024.png` / `三稿并排_48.png`）

1. **A 春印**（取）：双环 + 白文春印。48px 下印面成块、字口清楚。
2. **B 编年简**（弃）：三枚竖简加「元正」小字，1024 好看，48px 小字糊成一团。
3. **C 一字**（弃）：墨色大春加小「秋」印，主字可读，小印在 48px 成糊点。

## 文件

| 文件 | 用途 |
|---|---|
| `chunqiu_icon_master.svg` | 母版（矢量，1024 画布） |
| `ic_launcher_1024.png` | 母图 1024，供商店与站点 |
| `mipmap-mdpi…xxxhdpi/ic_launcher.png` | 48／72／96／144／192 legacy |
| `ic_launcher_foreground.svg/.png` | 自适应前景层（图形缩放 0.66，落 66% 安全区） |
| `mipmap-*/ic_launcher_foreground.png` | 108／162／216／324／432 前景层 |
| `mipmap-anydpi-v26/ic_launcher.xml`、`ic_launcher_round.xml` | adaptive-icon 声明 |
| `values/colors.xml` | 底色 `#F7F4EE` |
| `定稿预览_方_自适应_圆罩.png` | 方形／自适应合成／圆形遮罩 三态实拍 |

站点对应件：`docs/icon-192.png`、`icon-512.png`、`icon-1024.png`、`apple-touch-icon.png`、`og.png`（1200×630）、页内标签图（内联 SVG「春」）。

## 入包

`cp -r mipmap-* values dist/apk-chunqiu/app/src/main/res/`；图标原样并入，不二次抠图、不改纸墨色。
