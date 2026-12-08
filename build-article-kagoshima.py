#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kagoshima-sauna-rooms'
TITLE='鹿児島で客室サウナ付きの宿を選ぶ｜天文館のホテル1軒と、霧島の温泉3軒'
DESC='鹿児島県内の客室サウナ掲載4軒（鹿児島市・天文館のFAV LUX 鹿児島天文館、霧島の霞燦、霧の里、こしかの温泉グランピング棟）を公式確認できた事実だけで比べます。スタンダードクイーンにも搭載されるSAUNAGE®、駅から徒歩1分の全5室のうち1階2室、地下200mの天然水の水風呂、棟専用の源泉かけ流し露天風呂。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"鹿児島で客室サウナ付きの宿を選ぶ — 天文館1軒・霧島3軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"鹿児島で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>鹿児島で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。九州地方全体の全軒は<a href="../area/kyushu.html">九州地方の宿一覧</a>にあります。</p>
<p class="lead">鹿児島県内で客室サウナを確認できた掲載は<strong>4軒</strong>。鹿児島市の繁華街・天文館のホテルが1軒、霧島の温泉地に3軒です。街で飲んで、部屋に戻ってそのまま熱に入る夜と、温泉の湯とサウナを同じ棟・同じ部屋で行き来する滞在。泊まる場所で、サウナの位置づけが変わります。霧島の3軒は「駅前の小さな宿」「特別室2室の温泉宿」「温泉施設のグランピング棟」と形がばらばらなので、その違いで書き分けます。</p>
<h2>天文館の1軒: スタンダードな部屋にもサウナがある</h2>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島市山之口町・天文館）は、客室サウナ「SAUNAGE®」を備えるホテルです。運営発表では、スタンダードクイーン（19.8㎡）にもサウナが搭載されると案内されています。客室にはチラー付きのオーバーヘッドシャワーがあり、熱のあとは冷たいシャワーで体を冷やせます。最上階のサウナ付きスイート3室は、セルフロウリュとベンチ下ヒーターを組み合わせたハイブリッド仕様です。天文館で夕食を済ませ、ホテルに戻り、部屋着のまま熱に入る。街の夜の続きにサウナがある形です。館内1階には水風呂（15℃・深さ90cm）と外気浴テラスを備えた貸切サウナも2室ありますが、こちらは別料金（平日7,000円／休日9,000円・2時間、開業時発表）です。客室サウナのロウリュ可否は確認中とします。</p>
<h2>霧島の3軒: 駅前か、特別室か、グランピング棟か</h2>
<p><a href="../hotel/kasan-kirishima.html">ただよう宿 霞燦 -kasan-</a>（霧島市・霧島神宮駅から徒歩1分）は、全5室の小さな宿です。サウナと水風呂が部屋に備わるのは1階の2室（定員2名）だけで、部屋には霧島の天然温泉の浴槽もあります。電車を降りて1分で部屋に着き、荷物を置いたら熱と水と湯を部屋の中で行き来する。2階の客室は敷地内の別棟浴室を使う形なので、予約は「1階のサウナ付き客室」の指定が前提です。ロウリュの可否と外気浴スペースは公式発表で確認できなかったため確認中です。</p>
<p><a href="../hotel/kirinosato.html">霧島雲海の森 銘水の宿 霧の里</a>（霧島温泉郷）は全8室の宿で、客室サウナが付くのは特別室「天降川」「霧島川」（各65㎡・定員2〜3名）の2室だけです。サウナはメトス社の「ジール」、水風呂は地下200mの天然水に製氷機を組み合わせた「飲める天然水風呂」で、部屋には源泉かけ流しの露天風呂もあります。熱に入り、天然水で冷やし、源泉の露天で休むまでが特別室の中で完結します。客室サウナのロウリュ可否は公式に記載がないため未確認です。館内には有料の貸切バレルサウナ（HARVIA SPIRIT9）もあります。</p>
<p><a href="../hotel/koshikano-onsen-glamping.html">美肌の湯 こしかの温泉</a>（霧島市隼人町）は、温泉施設に併設されたグランピング棟が対象です。サウナ付きは温泉旅館グランピングとスイートグランピングの2タイプ（44,000円〜／1室2名・夕朝食付・税込、公式客室ページ）で、棟専用のサウナと水風呂、源泉かけ流しの露天風呂が付きます。本館の客室は対象ではないため、予約は棟のタイプ指定が前提です。ロウリュと外気浴は確認中とします。</p>
<h2>選び方: 街の夜か、霧島の湯か</h2>
<ul class="check">
<li>天文館で食事や飲み歩きと組み合わせたいならFAV LUX 鹿児島天文館。スタンダードクイーンにもサウナが搭載される案内があります。</li>
<li>電車で霧島神宮へ行き、駅前の部屋で静かに入りたいなら霞燦。対象は1階の2室だけ、定員2名です。</li>
<li>水風呂の水そのものにこだわりたいなら霧の里。地下200mの天然水と製氷機の水風呂は特別室2室だけの仕様です。</li>
<li>温泉施設の棟で、湯とサウナを専用に使いたいならこしかの温泉のグランピング棟。料金は公式客室ページで44,000円〜（1室2名・夕朝食付・税込）です。</li>
</ul>
<p>鹿児島県内の一覧は<a href="../area/kyushu/kagoshima.html">鹿児島県の宿一覧</a>、九州地方全体は<a href="../area/kyushu.html">九州地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="kumamoto-sauna-rooms.html">熊本で客室サウナ付きの宿を選ぶ</a>、<a href="oita-sauna-rooms.html">大分で客室サウナ付きの宿を選ぶ</a>、九州地方・沖縄をまとめた<a href="kyushu-okinawa-sauna-rooms.html">九州地方・沖縄で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">鹿児島で客室サウナ付きの宿を選ぶ — 天文館のホテル1軒と、霧島の温泉3軒</a></h3><p>エリア深掘り。鹿児島県内の掲載4軒を比べました。スタンダードクイーンにもサウナが搭載されるFAV LUX 鹿児島天文館、霧島神宮駅から徒歩1分で1階2室だけにサウナと水風呂がある霞燦、地下200mの天然水の水風呂がある霧の里の特別室2室、棟専用サウナのこしかの温泉グランピング棟です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kumamoto-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
