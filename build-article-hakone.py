#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 箱根・湯河原エリア深掘り"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/loyly-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
TITLE='箱根・湯河原で客室サウナ付きの宿を選ぶ — 温泉地で「部屋の熱」を持つ7軒の見分け方'
DESC='箱根・湯河原エリアで客室サウナ付きの宿7軒を、公式確認ベースで整理。全室型・タイプ限定型・バレル型など形の違いと、温泉地ならではの選び方（湯と熱の配分、水風呂の有無の見分け方）を解説します。'
SLUG='hakone-yugawara-sauna-rooms'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":TITLE,"item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">箱根・湯河原で客室サウナ付きの宿を選ぶ</span></nav>
<h1>{TITLE}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">箱根・湯河原で客室サウナ付きの宿は<strong>7軒</strong>まで増えました。選び方のコツは3つだけです。①「全室型」か「タイプ限定型」かを見分ける ②水風呂はタイプごとに有無が違うので、施設単位ではなく<strong>客室タイプ単位</strong>で確認する ③温泉地では「大浴場の湯」と「部屋の熱」の配分を先に決める。この記事は掲載7軒の公式確認できた事実だけで整理しています。</p>
<h2>まず地図感覚：箱根は「西・中央・東」、湯河原は谷あい</h2>
<p>箱根の7軒のうち湯河原の2軒を除く5軒は、芦ノ湖側の桃源台、中央の強羅・小涌谷、高原の仙石原に分かれます。桃源台は湖とロープウェイ、強羅・小涌谷は美術館と登山鉄道、仙石原はすすき草原と静けさ。サウナの形も場所ごとに違い、湖側は全室型のヴィラ、仙石原は室数の少ない個性型、という大まかな傾向があります。</p>
<h2>全室・全棟型：部屋選びで外さない2軒</h2>
<ul>
<li><a href="../hotel/rakuten-villa-hakone-togendai.html">Rakuten STAY VILLA 箱根桃源台</a> — 全10室にプライベートサウナ＋セルフロウリュ可。Aタイプはマグマスパ式サウナにチラー付き水風呂と外気浴デッキまで付きます。「全室サウナ、水風呂はAで指名」がこの宿の読み方です。</li>
<li><a href="../hotel/rakuten-terrace-hakone-kowakudani.html">Rakuten STAY TERRACE 箱根小涌谷</a> — Gタイプを除く全客室にサウナ。ただしA/Bはドライサウナ＋水風呂、その他は低温サウナと、熱の質がタイプで分かれます。全室型でも「どの熱か」はタイプ表で見る必要があります。</li>
</ul>
<h2>タイプ限定型：狙って取る3軒</h2>
<ul>
<li><a href="../hotel/rakuten-villa-hakone-gora.html">Rakuten STAY VILLA 箱根強羅</a> — サウナはBタイプ（B02〜B06）のみ。その代わり天然温泉・サウナ・水風呂・外気浴スペースの四点セットで定員8名。グループで「全部入り」を取る宿です。</li>
<li><a href="../hotel/hakone-fuga.html">箱根風雅</a> — バレルサウナ＋露天風呂付き客室は2室。HARVIA製のバレルと、テラスのととのいチェア2脚。記念プラン35,640円〜（1名・運営発表）という目安も出ています。</li>
<li><a href="../hotel/sengokuhara-cocon.html">仙石原古今</a> — 全5室の小規模宿で、水風呂は温度調整可（掲載ページで確認）。室数が少ない分、仙石原の静けさと部屋の熱が濃く結びついた1軒です。</li>
</ul>
<h2>湯河原：谷あいの2軒は「タイプごとの正直さ」が共通点</h2>
<ul>
<li><a href="../hotel/okuyugawara-yui.html">奥湯河原 結唯 -YUI-</a> — 2026年5月リニューアルの本館3室に、客室露天風呂＋ロウリュ付きサウナ＋水風呂。湯河原で「全部部屋で完結」を狙うならここです。</li>
<li><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a> — サウナ付きは「漱石」「藤村」「東雲」。水風呂は東雲＝あり、藤村＝なし、漱石＝内風呂で代用と、公式が部屋ごとに分けています。水風呂必須なら東雲、と指名できる宿です。</li>
</ul>
<h2>温泉地での配分の考え方</h2>
<p>箱根・湯河原は大浴場や客室の温泉そのものが強いエリアです。編集部の組み立て方は、到着日は温泉を主役にして部屋のサウナは軽く1回、翌朝はチェックアウト前に部屋のサウナで締める、という配分です。客室サウナは「いつでも入れる」ことが価値なので、大浴場の混む時間帯を避ける道具としても使えます。逆に、部屋に温泉・サウナ・水風呂が全部ある宿（結唯や強羅Bタイプ）なら、外に出ない滞在も成立する。どちらを求めるかで、選ぶ宿は変わります。</p>
<h2>予約前に見る順番</h2>
<ol>
<li>この記事で形（全室型／タイプ限定型）を決める</li>
<li>施設ページのスペック表で、対象客室と水風呂の有無をタイプ単位で確認する</li>
<li>公式サイトで対象タイプの空室を見て、agodaリンク設置済みの宿はそのまま総額確認へ進む</li>
</ol>
<p>エリア全体の一覧は<a href="../area/kanto.html">関東地方の客室サウナ付きホテル一覧</a>にあります。水風呂の考え方を先に固めたい人は<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>、蒸気の立て方は<a href="loyly-guide.html">ロウリュガイド</a>もどうぞ。</p>
</main>
"""
with io.open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8') as fh: fh.write(HEAD+HEADER+MAIN+FOOTER)
print('article written')

idx=open(BASE+'index.html',encoding='utf-8').read()
card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">箱根・湯河原で客室サウナ付きの宿を選ぶ — 7軒の見分け方</a></h3><p>エリア深掘り。全室型とタイプ限定型の見分け方、水風呂をタイプ単位で確認する理由を、掲載7軒の公式確認ベースで整理しました。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/loyly-guide.html">'
assert anchor in idx
idx=idx.replace(anchor, card+anchor,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('index/sitemap updated')
