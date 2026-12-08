#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='pair-sauna-rooms'
TITLE='2人で一緒に入れるサウナ付きの宿4軒｜サウナ室の定員まで公式に確認できた宿だけ'
H1='2人で一緒に入れるサウナ付きの宿4軒 — 「2名で泊まれる」とは別に、サウナ室の2名を確かめた宿'
DESC='サウナ室そのものの定員・同時利用が公式に確認できた4軒を紹介。サウナ定員2名・90℃・水風呂ありのISHINOYA熱海、客室と貸切の両方で2名の札幌アンドルームス、全12室のバレルが定員2名推奨のZUMI TERRACE宮古島、2人用個室サウナ「KUHAKU」の神保町MANGA ART ROOM。2名宿泊可の宿とは分けて書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"2人で一緒に入れるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
MAIN="""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 2人で一緒に入れるサウナ付きの宿</p>
<h1>2人で一緒に入れるサウナ付きの宿4軒 — 「2名で泊まれる」とは別に、サウナ室の2名を確かめた宿</h1>
<p class="meta">掲載は、サウナ室の定員や2人用であることが公式情報で確認できた4軒だけです（2026年12月9日時点）。部屋に2名で泊まれる宿は<a href="couples-sauna-rooms.html">カップル特集</a>に249軒ありますが、サウナ室に2人で同時に入れることまで公式に出ている宿は、この4軒に絞られます。混同しやすいので、この記事では分けて数えました。</p>
<p class="lead">ふつうのサウナは男女別で、二人で来ても熱の中では別々になる。客室のサウナなら、扉を閉めたら二人の時間のまま、並んで座って、同じタイミングで水へ出られる。その「一緒に入れる」ことが公式の数字で裏付けられる宿は、まだ少ない。だからこそ、確認できた4軒だけをここに置く。</p>
<h2>🌊 サウナ定員2名・90℃・水風呂まで部屋の中 — ISHINOYA 熱海</h2>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>の「サウナ・温泉付ジュニアスイート」は24・25階の63㎡で、客室サウナは定員2名・90℃と公式に出ている。水風呂も客室にあり、外気浴はインフィニティチェアだ。熱・水・休の全部が部屋の中で、二人分そろっている。料金は素泊まり26,400円〜（1名・2名1室、公式予約表示）を確認済み。ロウリュの可否だけは公式の明記を確認できていない。</p>
<h2>🏙️ 客室でも貸切でも、2名の熱が2つある — ホテル・アンドルームス札幌すすきの</h2>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>は、最上階に1室だけあるサウナ付プレミアツイン（50㎡・定員2名）が客室側の一席で、HARVIA製ストーブは約80℃で調整でき、セルフロウリュもできる。もう一席は13階の貸切個室サウナで、こちらも定員2名・宿泊者専用・4,000円／2時間と料金まで公式に出ている。二人で入る場所を、部屋と貸切で選べる宿だ。客室側の水風呂は公式の明記を確認できていない点は、先に書いておく。</p>
<h2>🛢️ 全12室のバレルが、2名推奨でそろっている — ZUMI TERRACE うちなーみやリゾート宮古島</h2>
<p><a href="../hotel/zumi-terrace-miyako.html">ZUMI TERRACE うちなーみやリゾート宮古島</a>は全12室にバレルサウナがあり、運営発表でバレルは定員2名推奨とされている。どの部屋を選んでも、二人で入る前提の樽が付いてくる。外にはデッキスペースと露天テラスバスがある一方で、独立した水風呂の明記は公式になく、ロウリュも確認中だ。宮古空港から車で15分という立地で、熱のあとは島の風で冷ます形になる。</p>
<h2>📚 2人用の個室サウナに名前が付いている — MANGA ART ROOM, JIMBOCHO</h2>
<p><a href="../hotel/manga-art-room-jimbocho.html">MANGA ART ROOM, JIMBOCHO</a>（東京・神田神保町）の客室サウナは「KUHAKU」という名前の付いた2人用の個室サウナだ。客室は35㎡・最大5名まで泊まれるが、サウナの席は2人分と決まっている。マンガとアートの主題のホテルで、本の街の夜に二人で熱に入る。水風呂と外気浴スペースは公式の明記を確認できていないため、冷まし方はシャワー等を前提に読んでほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この4軒以外は「サウナ室の同時利用人数」が公式に出ていないだけです。入れないと決まったわけではありません。2人同時が必須なら、予約前に施設へ直接確かめてください。</li>
<li>水風呂まで客室で確認できるのはISHINOYA熱海だけです。他の3軒は水風呂が確認中と明記しています。</li>
<li>ロウリュが公式に確認できるのはアンドルームス札幌（客室・貸切とも可）だけです。</li>
<li>2名で泊まれる宿を広く探す場合は<a href="couples-sauna-rooms.html">カップル特集（249軒）</a>へ。この記事は「サウナ室の2名」だけを数えた絞り込みです。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)

def bump(s, pat):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。サウナ室の定員・同時利用まで公式に確認できた4軒だけを集めました。サウナ定員2名・90℃・水風呂ありの熱海、客室と貸切の両方で2名の札幌、全室バレルが2名推奨の宮古島、2人用個室サウナの神保町。2名宿泊可の249軒とは分けて数えています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/shuttle-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="shuttle-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'特集（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-09</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
