#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='miyazaki-sauna-rooms'
TITLE='宮崎で客室サウナ付きの宿を選ぶ｜市街地ホテルと青島ヴィラの2軒'
DESC='宮崎県内のサウナ掲載2軒（大淀川沿い・全室リバービューのFAV LUX 宮崎の「サウナージュ」付き客室、青島の1日1組ヴィラCORAL RESORT VILLA aoshimaのテラスのバレルサウナ）を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"宮崎で客室サウナ付きの宿を選ぶ — 市街地ホテルと青島ヴィラの2軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"宮崎で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 宮崎で客室サウナ付きの宿を選ぶ</p>
<h1>宮崎で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。九州地方全体の全軒は<a href="../area/kyushu.html">九州地方の宿一覧</a>にあります。</p>
<p class="lead">宮崎県内の掲載は<strong>2軒</strong>です。宮崎市の川沿いのホテルと、青島の海辺の1日1組ヴィラ。ホテルは客室のサウナに加えて館内スパの水風呂が2種類あり、ヴィラはテラスにバレルサウナが置かれています。街に泊まるか、海のそばで棟ごと借りるかで選びます。</p>
<h2>宮崎市で: 「サウナージュ」付き客室と、15℃と9度の水風呂がある館内スパ</h2>
<p><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>は大淀川沿いに立ち、全室リバービューです。サウナが付くのは、笹野美紀恵氏プロデュースの客室サウナ「サウナージュ（SAUNAGE®）」を備えた客室タイプ（40㎡キング・定員2名、83㎡・定員6名など）で、公式客室一覧ではサウナ室用スピーカーを備えるタイプを確認できます。客室の水風呂とロウリュ可否は確認中ですが、館内スパには15℃と9度のチラー付き水風呂2種、オートロウリュ搭載のハイブリッドサウナ、ととのいテラスがあります（運営発表）。川を望む部屋で熱に入り、冷たさの違う2つの水風呂を館内で使い分ける——客室と館内の両方に熱と水があるのが、このホテルの形です。料金は運営発表の客室価格で29,000円から。発表時点の価格なので、日程とタイプで変わります。</p>
<h2>青島で: 1日1組のヴィラのテラスに、Harvia製バレルサウナ</h2>
<p><a href="../hotel/coral-resort-aoshima.html">CORAL RESORT VILLA aoshima</a>（宮崎市青島）は、鬼の洗濯板で知られる海岸のそばにある1日1組のヴィラ（2〜4名）です。テラスにはLOGS SAUNAのバレルサウナ（Harvia製）が置かれています。海沿いを歩いて戻り、テラスで熱に入る——外の空気と近い場所にサウナがあるのが、室内型とは違う点です。価格は公式表示で18,000円から（1名あたり・2〜4名利用時）。水風呂・ロウリュ・外気浴の設備は公式で確認できていないため、この記事では書きません。予約前に公式サイトで確かめてください。なお、この施設ページにはagodaの予約リンクがまだありません。</p>
<h2>選び方: 館内スパまで使うホテルか、海辺の1棟貸しか</h2>
<ul class="check">
<li>市街地に泊まり、客室サウナと館内スパの2種の水風呂の両方を使いたいならFAV LUX 宮崎。サウナ付きは一部の客室タイプのみです。</li>
<li>青島で棟ごと借りて、テラスのバレルサウナに入りたいならCORAL RESORT VILLA aoshima。水風呂などは未確認、予約は公式サイトからです。</li>
<li>料金の出どころは2軒で違います。FAV LUX 宮崎は運営発表の客室価格29,000円から、青島は公式表示の1名あたり18,000円からです。</li>
</ul>
<p>宮崎県内の一覧は<a href="../area/kyushu/miyazaki.html">宮崎県の宿一覧</a>、九州地方全体は<a href="../area/kyushu.html">九州地方の宿一覧</a>へ。近県は<a href="kagoshima-sauna-rooms.html">鹿児島で客室サウナ付きの宿を選ぶ</a>、<a href="oita-sauna-rooms.html">大分で客室サウナ付きの宿を選ぶ</a>、<a href="nagasaki-sauna-rooms.html">長崎で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">宮崎で客室サウナ付きの宿を選ぶ — 市街地ホテルと青島ヴィラの2軒</a></h3><p>エリア深掘り。宮崎県内の掲載2軒を比べました。「サウナージュ」付き客室と館内スパに2種の水風呂があるFAV LUX 宮崎と、青島の1日1組ヴィラのテラスのバレルサウナです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/nagasaki-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
