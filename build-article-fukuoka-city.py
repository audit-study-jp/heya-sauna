#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='fukuoka-city-sauna-rooms'
TITLE='福岡市のサウナ付きの宿3軒｜天神の温度調整できる客室、博多の岩盤スイート、水風呂のあるSAUNAタイプ'
DESC='福岡県福岡市で客室サウナが確認できた3軒を紹介。天神／中洲の9HOTEL TENJINは温度調整可能な客室サウナ（デラックスツイン／クイーン）、博多のHOTEL GREAT MORNINGは60㎡スイートの個室岩盤サウナ、Hotel Meiは26.56㎡の客室タイプ「SAUNA」に水風呂とととのい椅子がある。水風呂が確認中なのは天神と博多の2軒で、その点も先に書いています。'
H1='福岡市のサウナ付きの宿3軒 — 天神と博多で、熱の形が3つに分かれる'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"福岡市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 福岡市のサウナ付きの宿</p>
<h1>福岡市のサウナ付きの宿3軒 — 天神と博多で、熱の形が3つに分かれる</h1>
<p class="meta">掲載は、福岡県福岡市で客室サウナが確認できた3軒だけです（2026年12月8日時点）。福岡県全体の宿は<a href="fukuoka-sauna-rooms.html">福岡で客室サウナ付きの宿を選ぶ</a>、糸島の4軒は<a href="itoshima-sauna-rooms.html">糸島の特集</a>にあります。先に書いておくと、水風呂が公式に確認できているのはHotel Meiだけで、天神と博多の2軒は水風呂・ロウリュとも確認中です。</p>
<p class="lead">天神で買い物の袋を置いて部屋に戻る夕方、温度を自分で調整できる室で汗を流し、博多では60㎡のスイートで岩盤の熱に横になり、もう1軒では水風呂のあと椅子に沈む。歩ける距離の中で、熱の入れ方が3軒とも違う。</p>
<h2>🌡️ 温度を自分で調整できる — 9HOTEL TENJIN</h2>
<p><a href="../hotel/9hotel-tenjin.html">9HOTEL TENJIN</a>（福岡市・天神／中洲）は、デラックスツイン／デラックスクイーンに温度調整可能な客室サウナがあるホテルだ。熱さを自分の体調に寄せられるのが個性で、初めて客室サウナを使う人にも入り方が想像しやすい。定員は1〜2名。水風呂・ロウリュ・外気浴は公式で明記を確認できていないため確認中としており、水で締める流れまで含めて選びたい人はHotel Meiと比べたい。</p>
<h2>🪨 ドライではなく岩盤の熱 — HOTEL GREAT MORNING</h2>
<p><a href="../hotel/hotel-great-morning.html">HOTEL GREAT MORNING</a>（福岡市博多区店屋町6-3）は、60㎡のSuiteに個室岩盤サウナ（公式表記）があるホテルである。座って蒸されるドライサウナとは熱の伝わり方が違い、横になってじわじわ温まる側の入り方ができる。定員は最大3名で、3軒の中でいちばん広く泊まれる。水風呂・ロウリュ・外気浴は確認中のため、岩盤の熱そのものを目的にする宿として読んでほしい。</p>
<h2>💧 水風呂と椅子までそろう — Hotel Mei</h2>
<p><a href="../hotel/hotel-mei-fukuoka.html">Hotel Mei</a>（福岡市中央区）は、客室タイプ「SAUNA」（26.56㎡・2名）に客室サウナがあり、水風呂があり、ととのい椅子もある。福岡市の3軒の中で熱→水→休の流れが公式にそろっているのはここだけだ。外気浴の公式明記は確認中で、ロウリュも確認中だが、水風呂のあと椅子に座るまでの動線が部屋の中で完結する。春吉の飲食店が近い立地で、夕食のあとにもう1回入る使い方が似合う。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂が公式に確認できているのはHotel Meiだけです。天神・博多の2軒は水風呂確認中と明記しています。</li>
<li>熱の形が3軒で違います。天神＝温度調整可能なドライ、博多＝個室岩盤、Mei＝水風呂付きの客室サウナです。</li>
<li>3軒とも料金は公式の静的表示を確認できていないため、当サイトでは価格を載せていません。総額は予約画面で確認してください。</li>
<li>福岡県全体は<a href="fukuoka-sauna-rooms.html">福岡の県別記事</a>、海側の4軒は<a href="itoshima-sauna-rooms.html">糸島の特集</a>にあります。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。福岡市で客室サウナが確認できた3軒だけを集めました。温度調整できる天神の客室、博多の岩盤スイート、水風呂と椅子のあるHotel Mei。水風呂が確認中の2軒も先に書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/minato-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="minato-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'エリア深掘り（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
