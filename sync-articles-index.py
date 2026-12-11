#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事一覧 (articles/index.html) と sitemap.xml の恒常同期 (2026-12-09 新設)。

対象は「自己 canonical を持つ記事」だけ。県別記事など47本は agy SEOパス
(2026-12-08) で正本ページへ canonical 統合済みのため、一覧・sitemap へ
載せないのが正しい (validate_site.py round6 検査 1c と同基準)。
articles/ 配下の自己 canonical 記事を走査し、
 1. articles/index.html の該当カテゴリ section へ未掲載カードを追加
 2. ItemList (JSON-LD) へ未掲載項目を追加し numberOfItems / 全N本 / カテゴリ件数を実数化
 3. sitemap.xml へ未掲載記事 URL を追加
を冪等に行う。新規記事の生成器は今後このスクリプトを最後に実行すること。
"""
import glob, io, json, os, re

BASE = os.path.dirname(os.path.abspath(__file__)) + '/'

GUIDE = {'hisoca-ikebukuro.html'}
FEATURE = {'pool-after-sauna.html', 'under-30000-sauna-rooms.html', 'winter-sauna-rooms.html', 'loyly-yes-water-unconfirmed-sauna-rooms.html', 'outdoor-yes-water-unconfirmed-sauna-rooms.html', 'fav-lux-sauna-rooms-guide.html', 'hokuriku-koshinetsu-loyly-coldbath-sauna-rooms.html', 'official-photo-sauna-rooms-guide.html'}

def title_desc(path):
    t = io.open(path, encoding='utf-8').read()
    title = re.search(r'<title>(.*?)</title>', t, re.S).group(1)
    title = title.replace('｜サウなお宿', '').strip()
    m = re.search(r'<meta name="description" content="(.*?)"', t, re.S)
    desc = m.group(1).strip() if m else title
    return title, desc

def category(fname):
    if fname in GUIDE:
        return '選び方・入り方ガイド'
    if fname in FEATURE:
        return '特集'
    return 'エリア深掘り'

def main():
    arts = []
    for p in glob.glob(BASE + 'articles/*.html'):
        fname = os.path.basename(p)
        if fname == 'index.html':
            continue
        t = io.open(p, encoding='utf-8').read()
        m = re.search(r'rel="canonical" href="([^"]+)"', t) or re.search(r'href="([^"]+)" rel="canonical"', t)
        if m and m.group(1) == f'https://saunaoyado.com/articles/{fname}':
            arts.append(fname)
    arts = sorted(arts)
    # --- articles/index.html ---
    p = BASE + 'articles/index.html'
    s = io.open(p, encoding='utf-8').read()
    listed = set(re.findall(r'href="([a-z0-9-]+\.html)"', s))
    missing = [a for a in arts if a not in listed]
    for fname in missing:
        title, desc = title_desc(BASE + 'articles/' + fname)
        card = f'<div class="card"><h3><a href="{fname}">{title}</a></h3><p>{desc}</p></div>'
        cat = category(fname)
        # section の末尾 (</section> の直前) へ追加
        sec = re.search(r'(<section aria-label="' + re.escape(cat if cat != '特集' else '特集') + r'">.*?)(\n?</section>)', s, re.S)
        if not sec:
            # aria-label がカテゴリ名と一致しない場合は見出しで探す
            sec = re.search(r'(<section[^>]*>\s*<h2 class="read-cat">' + re.escape(cat) + r'（\d+本）</h2>.*?)(\n?</section>)', s, re.S)
        assert sec, f'section not found: {cat}'
        s = s[:sec.start(2)] + '\n' + card + s[sec.start(2):]
        print('card added:', cat, fname)
    # 件数の実数化: カテゴリ別カード数を数え直す (置換は sub のコールバックで原子的行う)
    counts = []
    def _recount(m):
        n = len(re.findall(r'<div class="card">', m.group(3)))
        counts.append(n)
        return m.group(0)[:m.start(2) - m.start(0)] + str(n) + m.group(0)[m.end(2) - m.start(0):]
    s = re.sub(r'<section[^>]*>\s*<h2 class="read-cat">(.+?)（(\d+)本）</h2>(.*?)</section>', _recount, s, flags=re.S)
    total = sum(counts)
    assert total == len(arts), f'category total {total} != articles {len(arts)}'
    s = re.sub(r'全\d+本', f'全{total}本', s)
    # ItemList: 既存項目を保持し、欠落分を末尾へ追加
    titles = {}
    for fname in arts:
        titles[fname] = title_desc(BASE + 'articles/' + fname)[0]
    m = re.search(r'"numberOfItems": (\d+)', s)
    n_old = int(m.group(1))
    existing = set(re.findall(r'"(?:url|item)": "https://saunaoyado\.com/articles/([a-z0-9-]+\.html)"', s))
    add = [a for a in arts if a not in existing]
    if add:
        items = ', '.join(json.dumps({"@type": "ListItem", "position": n_old + i + 1, "name": titles[a],
                                      "item": f"https://saunaoyado.com/articles/{a}"}, ensure_ascii=False)
                          for i, a in enumerate(add))
        base = s.find('"numberOfItems"')
        tail = s.find(']}</script>', base)
        assert tail >= 0
        s = s[:tail] + ', ' + items + s[tail:]
        print('itemlist added:', len(add))
    s = re.sub(r'"numberOfItems": \d+', f'"numberOfItems": {total}', s, count=1)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('articles/index synced: total', total)
    # --- sitemap.xml ---
    p = BASE + 'sitemap.xml'
    s = io.open(p, encoding='utf-8').read()
    added = 0
    for fname in arts:
        loc = f'https://saunaoyado.com/articles/{fname}'
        if loc not in s:
            t = io.open(BASE + 'articles/' + fname, encoding='utf-8').read()
            dm = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})"', t)
            lastmod = dm.group(1) if dm else '2026-12-09'
            s = s.replace('</urlset>', f'<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>\n</urlset>')
            added += 1
    if added:
        io.open(p, 'w', encoding='utf-8').write(s)
    print('sitemap added:', added)

if __name__ == '__main__':
    main()
