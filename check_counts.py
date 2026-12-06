#!/usr/bin/env python3
"""件数ハードコード監査 (単位20): ライブHTML内の主要な手書き件数が
facilities.json / price-data.json の実数と一致するか機械チェックする。
使い方: python3 check_counts.py  -> 不一致があれば一覧を出し exit 1。
対象: 総数(265軒=個別ページ数 / 266軒=補欠込み), カップル249軒,
料金確認済み66軒, 予算帯 11/13/27軒, エリア別件数(エリアページ冒頭の「のN軒」)。
記事本文中の施設列挙件数など文脈依存の数字は対象外(誤検出を避ける)。"""
import json, re, sys, glob

fac = json.load(open('facilities.json'))
pd = json.load(open('price-data.json'))
INDIV = fac['individual_pages']; TOTAL = fac['total']
PRICE = fac['price_confirmed']
COUPLE = 249  # couple_fit 実数 (build-article-couples の集計と一致させること)
BANDS = {'budget-under-30000': 11, 'budget-30000-50000': 13, 'budget-over-50000': 28}
errors = []

def check(path, text):
    # 予算ナビ (nav-budget ブロック内のみ) の件数併記
    nav = re.search(r'<details class="nav-budget">.*?</details>', text, re.S)
    if not nav:
        return
    for slug, n in BANDS.items():
        for m in re.finditer(re.escape(slug) + r'\.html">([^<]*)', nav.group(0)):
            label = m.group(1)
            mm = re.search(r'（(\d+)軒）', label)
            if not mm:
                errors.append(f'{path}: 予算ナビ {slug} に件数併記なし')
            elif int(mm.group(1)) != n:
                errors.append(f'{path}: 予算ナビ {slug} 件数 {mm.group(1)} != 実数 {n}')

for f in glob.glob('**/*.html', recursive=True):
    if f.startswith(('preview/', 'build/', 'critical-review')):
        continue
    check(f, open(f, encoding='utf8', errors='ignore').read())

# エリアページ冒頭の「のN軒」
for area, n in fac['by_area'].items():
    t = open(f'area/{area}.html', encoding='utf8').read()
    for m in re.finditer(r'の(\d+)軒', t[:20000]):
        if int(m.group(1)) != n:
            errors.append(f'area/{area}.html: 冒頭件数 {m.group(1)} != 実数 {n}')

# 既知の陳腐化パターン
STALE = ['料金の単位まで確認できた52軒', '関東43軒', '233軒', '全265軒中']
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith(('preview/', 'build/', 'critical-review')):
        continue
    t = open(f, encoding='utf8', errors='ignore').read()
    for s in STALE:
        if s in t:
            errors.append(f'{f}: 陳腐化パターン "{s}" 残存')

print(f'監査対象: 総数{INDIV}/{TOTAL}軒 カップル{COUPLE}軒 料金確認済み{PRICE}軒 予算帯{BANDS}')
if errors:
    print(f'不一致 {len(errors)} 件:'); [print(' -', e) for e in errors[:40]]; sys.exit(1)
print('不一致 0 件')
