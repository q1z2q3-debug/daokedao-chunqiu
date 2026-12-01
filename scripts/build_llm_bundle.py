# -*- coding: utf-8 -*-
"""生成机器可读入口：全书合卷 book/FULL.md、索引 book/index.json、docs/llms.txt。"""
import json, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

meta = json.load(open('book/chapters.json', encoding='utf-8'))
ver = open('VERSION', encoding='utf-8').read().strip()
chs = meta['chapters']
RAW = 'https://raw.githubusercontent.com/q1z2q3-debug/daokedao-chunqiu/main/'
SITE = 'https://q1z2q3-debug.github.io/daokedao-chunqiu/'

def fig_slug(cid):
    hits = sorted(glob.glob(os.path.join('assets/fig', cid.lower() + 'b-*.svg')))
    return os.path.basename(hits[0]) if hits else ''

# 全书合卷：一年一篇，按十二公顺序
parts = ['# 润泽说 道可道之春秋', '',
         '> 全本合卷（机器可读）。v%s，十二公二百五十五年，二百五十五篇。' % ver,
         '> 每篇十四节：导读、经文、传文、字义与句读、今译、注家、分寸、义理、时代之问、存疑、双卡、少年读、本篇题目。',
         '> 许可：正文 CC BY-NC-SA 4.0；经文公有领域。作者：润泽（Runze）。', '']
index = []
for c in chs:
    files = glob.glob('book/%s-*.md' % c['id'])
    if not files:
        continue
    body = open(files[0], encoding='utf-8').read()
    body = re.sub(r'^# .*?\n', '', body, count=1)   # 去篇名一级标题，改由合卷标题分级
    # 图占位换成站点直链，避免模板符进合卷
    body = re.sub(r'\{\{story:(\w+)\|([^}]*)\}\}',
                  lambda m: '**图一 · 故事图**：%s　链接：%sfig/%s.html' % (m.group(2), SITE, m.group(1)), body)
    def _fig(m):
        cid = m.group(1)
        slug = ''
        for f in sorted(glob.glob(os.path.join('assets/fig', cid + '-*.svg'))):
            slug = os.path.basename(f)
        link = (SITE + 'assets/fig/' + slug) if slug else '（图缺）'
        return '**图二 · 义理图**：%s　链接：%s' % (m.group(2), link)
    body = re.sub(r'\{\{fig:(\w+)\|([^}]*)\}\}', _fig, body)
    dm = re.search(r'本篇题目：\*\*(.*?)\*\*', body)
    parts += ['', '---', '', '## %s　%s' % (c['id'], c['章题']), '', body.strip(), '']
    index.append({
        'id': c['id'], 'duke': c['公'], 'year': c['年'], 'title': c['章题'],
        '题目': dm.group(1) if dm else '',
        'md': RAW + 'book/ascii/%s.md' % c['id'],
        'page': SITE + c['page'],
        'story': SITE + 'fig/%sa.html' % c['id'].lower(),
        'fig': SITE + 'assets/fig/' + fig_slug(c['id']) if fig_slug(c['id']) else '',
    })

open('book/FULL.md', 'w', encoding='utf-8').write('\n'.join(parts).rstrip() + '\n')
json.dump({'book': '润泽说 道可道之春秋', 'version': ver, 'count': len(index),
           'license': 'CC BY-NC-SA 4.0', 'full': RAW + 'book/FULL.md', 'chapters': index},
          open('book/index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# llms.txt：给模型的最短入口 + 逐篇直链
lines = ['# 润泽说 道可道之春秋', '',
         '> 《春秋》经传通释读本：十二公、二百五十五年、二百五十五篇；每篇十四节。'
         '经文依《十三经注疏》本，传用《左传》，异说入「存疑」。图一为手写 HTML 故事图，图二为手写 SVG 义理图。',
         '', '## 一次读全（推荐给大模型）', '',
         '- 全书合卷（Markdown，%s 篇全）：%sbook/FULL.md' % (len(index), RAW),
         '- 结构化索引（JSON，逐篇标题、断语、直链）：%sbook/index.json' % RAW,
         '- 逐篇源文（纯 ASCII 路径，免编码）：' + RAW + 'book/ascii/CJ001.md … CJ255.md',
         '', '## 站点', '',
         '- 卷首与目录：%sbook.html' % SITE,
         '- 全书目录（255 篇）：%sbook.html' % SITE,
         '- 版本：v%s　许可：正文 CC BY-NC-SA 4.0；经文公有领域' % ver,
         '', '## 逐篇直链（源文 / 章页）', '']
cur = ''
for it in index:
    if it['duke'] != cur:
        cur = it['duke']
        lines += ['', '### %s' % cur, '']
    lines.append('- %s %s — %s' % (it['id'], it['title'], it['md']))
    lines.append('  页：%s' % it['page'])
open('docs/llms.txt', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

print('FULL.md %.1f MB / %d 篇；index.json %.0f KB；llms.txt %.0f KB' % (
    os.path.getsize('book/FULL.md') / 1048576, len(index),
    os.path.getsize('book/index.json') / 1024, os.path.getsize('docs/llms.txt') / 1024))
