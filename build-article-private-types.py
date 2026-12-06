#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='private-sauna-types'
TITLE='貸切サウナ付きの宿と客室サウナ付きの宿、どう選ぶか｜枠を取るか、部屋で入るか'
DESC='サウナ付きの宿には、部屋の中にある客室型と、館内や屋上のサウナを貸し切る貸切型があります。予約枠の要否、朝に入れるか、水着の要否など、公式確認できた掲載施設の違いで選び方を整理します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"貸切サウナ付きの宿と客室サウナ付きの宿、どう選ぶか — 枠を取るか、部屋で入るか","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"貸切サウナと客室サウナの選び方","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>貸切サウナ付きの宿と客室サウナ付きの宿、どう選ぶか — 枠を取るか、部屋で入るか</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<figure class="article-hero"><img src="../assets/hero-sauna.jpg" alt="サウナのある宿のイラスト"><figcaption>イラストはイメージです（当サイト制作）</figcaption></figure>
<p>「プライベートサウナ付き」と書かれた宿でも、中身は2つに分かれます。部屋の中にサウナがある客室型と、館内・屋上・庭にあるサウナを決まった時間だけ貸し切る貸切型です。どちらが上という話ではなく、夜の過ごし方が変わります。このサイトでは貸切型も掲載していますが、施設ページの最初に「客室ではありません」と書いて区別しています。</p>
<h2>先に結論</h2>
<div class="conclusion">思い立ったときに入りたい、朝起きてすぐ入りたいなら客室型。サウナの設備そのもの（薪・屋外・大きな水風呂）を目当てに行くなら、貸切型にも良い宿があります。貸切型を選ぶときは、予約枠の数と、1枠が宿泊料金に含まれるかどうかを先に確認してください。</div>
<h2>違いは「枠」があるかどうか</h2>
<ul class="check">
<li>客室型: 部屋の設備なので、利用時間の範囲で自分のタイミングで入れます。着替えも移動も部屋の中で完結します。</li>
<li>貸切型: 時間枠を予約して使うため、先着順や事前予約が前提になります。例えば <a href="../hotel/ume-yamazoe.html">ume, yamazoe（奈良・山添村）</a> は宿泊者が4枠からグループ貸切で使い、1枠目は宿泊料金に含まれ、2枠目は6,600円（税込）と公式に明記されています。</li>
<li>場所も違います。屋上のテントサウナを宿泊者が貸し切る <a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS（大阪・港区）</a>、館内の別室を宿泊者限定で案内する <a href="../hotel/sakura-garden-hotel-osaka.html">SAKURA GARDEN HOTEL（大阪・桜ノ宮）</a> のように、部屋を出て使う形が貸切型です。</li>
</ul>
<h2>貸切型で先に見る3点</h2>
<ol>
<li>枠の取り方: 電話予約か、チェックイン時か、先着順か。人気の夕方の枠は、宿泊予約と同時に押さえられるかが分かれ目です。</li>
<li>料金に含まれるか: 1枠無料で2枠目から有料、という宿もあれば、全枠有料の宿もあります。施設ページの「料金」の行で確認できます。</li>
<li>持ち物: 屋外型では水着着用が必要な宿があります。ume, yamazoe は公式に水着着用と案内し、無料レンタルは数に限りがあるとしています。</li>
</ol>
<h2>客室型で先に見る3点</h2>
<ol>
<li>対象客室: 全室か、一部の客室だけか。タイプ限定の宿は、予約する部屋名まで確認が必要です（<a href="how-to-choose-sauna-room.html">サウナ付き客室の選び方</a>）。</li>
<li>水風呂の方式: 冷水専用か、浴槽に水を張る兼用型か（<a href="cold-water-bath-guide.html">水風呂ガイド</a>）。</li>
<li>利用時間: 24時間と書かれた宿と、時間が決まった宿があります。朝に入りたい人はここが決め手になります（<a href="how-to-totonou.html">入り方・ととのい方</a>）。</li>
</ol>
<h2>迷ったら、旅の主役で決める</h2>
<p>食事や観光が主役で、サウナは夜の仕上げに1回入ればいい旅なら、立地の良いホテルの貸切型が組み立てやすいです。逆に、宿から出る予定がほとんどない旅なら、客室型の「いつでも」が効きます。関西の掲載は <a href="kansai-sauna-rooms.html">関西で客室サウナ付きの宿を選ぶ</a> と <a href="../area/kansai.html">関西一覧</a> で、型ごとに施設ページへ進めます。</p>
<p class="meta">掲載情報は各施設ページ記載の公式確認日時点のものです。枠の空きや料金は予約時に公式サイトで再確認してください。</p>
</main>
"""
open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8').write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
idx=io.open(BASE+'index.html',encoding='utf-8').read()
if SLUG not in idx:
    card='<div class="card rv"><h3><a href="articles/private-sauna-types.html">貸切サウナ付きの宿と客室サウナ付きの宿、どう選ぶか — 枠を取るか、部屋で入るか</a></h3><p>特集。客室型と貸切型の違いを、枠の取り方・料金に含まれるか・水着の要否で整理しました。新掲載の山添村と桜ノ宮の宿からリンクしています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/hisoca-ikebukuro.html">'
    assert anchor in idx; idx=idx.replace(anchor, card+anchor,1)
    io.open(BASE+'index.html','w',encoding='utf-8').write(idx); print('index card added')
sm=io.open(BASE+'sitemap.xml',encoding='utf-8').read()
if SLUG not in sm:
    add=f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n'
    sm=sm.replace('</urlset>', add+'</urlset>'); io.open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm); print('sitemap updated')
