#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='ishikawa-sauna-rooms'
TITLE='石川・金沢で客室サウナ付きの宿を選ぶ｜ホテルのスイートと旅館の2つの形'
DESC='石川県内のサウナ掲載2軒はいずれも金沢市内（HOTEL AO KANAZAWAのフィンランド式プライベートサウナ付きスイート2タイプ、旅館つる幸の露天風呂内サウナ「幸聚」と客内スチームサウナの離れ「慈白」）を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"石川・金沢で客室サウナ付きの宿を選ぶ — ホテルのスイートと旅館の2つの形","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"石川・金沢で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 石川・金沢で客室サウナ付きの宿を選ぶ</p>
<h1>石川・金沢で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中部地方全体の全軒は<a href="../area/chubu.html">中部地方の宿一覧</a>にあります。</p>
<p class="lead">石川県内の掲載は<strong>2軒</strong>、どちらも金沢市内です。全15室のホテルのフィンランド式スイートと、老舗旅館の「露天風呂の中のサウナ」と「客内のスチームサウナ」。同じ金沢でも、熱の形がまったく違う2軒です。</p>
<h2>ホテルで: HOTEL AO KANAZAWAのサウナ付きスイートは2タイプ</h2>
<p><a href="../hotel/hotel-ao-kanazawa.html">HOTEL AO KANAZAWA</a>は全15室・7タイプのホテルで、サウナが付くのは「青スイート」（61㎡）と「兼六スイート」（56㎡）の2タイプです。どちらもフィンランド式プライベートサウナ付きスイートとして公式に明記されています。街を歩いて戻り、部屋のサウナに自分の間隔で入る——都市型ホテルの滞在にサウナが組み込まれた形です。料金の目安は67,800円〜／室（1室2名・朝食付き、運営会社の公式発表の開業2周年記念プラン、宿泊対象期間2027年2月28日まで）です。セルフロウリュの可否と水風呂の有無は公式客室ページに表記がなく確認できていません。</p>
<h2>旅館で: つる幸は「幸聚」と「慈白」で熱の形が違う</h2>
<p><a href="../hotel/tsuruko-kanazawa.html">旅館 つる幸</a>は、サウナの形が客室で分かれます。スイート「幸聚」は露天風呂の中にサウナがあり、離れ「慈白」は客内にスチームサウナがあります。どちらも定員4名です。湯に浸かる空間の中にサウナがある幸聚の構成は例が少なく、乾いた熱が苦手な人には蒸気の慈白という選び方もできます。水風呂の公式明記は確認できていないため「確認中」としています。公式の静的料金も確認できていないので、総額は予約画面で見てください。</p>
<h2>選び方: フィンランド式のスイートか、旅館の2つの形か</h2>
<ul class="check">
<li>ホテルのスイートでフィンランド式サウナに入りたいならHOTEL AO KANAZAWAの青スイート／兼六スイート。ロウリュと水風呂は公式未確認です。</li>
<li>露天風呂と一体のサウナ、またはスチームサウナを旅館の食事と一緒に楽しみたいなら、つる幸の幸聚／慈白です。</li>
<li>HOTEL AOの67,800円〜は期間限定プランの発表値です。つる幸は公式の静的料金を確認できていません。どちらも日程を入れて予約画面で総額を見てください。</li>
</ul>
<p>石川県内の一覧は<a href="../area/chubu/ishikawa.html">石川県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の宿一覧</a>へ。近県は<a href="fukui-sauna-rooms.html">福井で客室サウナ付きの宿を選ぶ</a>、<a href="toyama-sauna-rooms.html">富山で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">石川・金沢で客室サウナ付きの宿を選ぶ — ホテルのスイートと旅館の2つの形</a></h3><p>エリア深掘り。石川県内の掲載2軒（いずれも金沢市内）を比べました。HOTEL AO KANAZAWAのフィンランド式スイートと、旅館つる幸の露天風呂内サウナ／スチームサウナです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/fukui-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found (run fukui first)'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
