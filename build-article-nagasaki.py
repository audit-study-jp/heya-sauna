#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='nagasaki-sauna-rooms'
TITLE='長崎で客室サウナ付きの宿を選ぶ｜長崎市と雲仙の2軒'
DESC='長崎県内のサウナ掲載2軒（長崎市の最上階サウナスイートFAV LUX 長崎、雲仙温泉の離れに温泉・サウナ・水風呂が揃う雲仙九州ホテル雲仙邸 離れ）を、公式確認できた事実だけで比べます。街のホテルか、山の温泉地の離れかで選びます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"長崎で客室サウナ付きの宿を選ぶ — 長崎市と雲仙の2軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"長崎で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 長崎で客室サウナ付きの宿を選ぶ</p>
<h1>長崎で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。九州地方全体の全軒は<a href="../area/kyushu.html">九州地方の宿一覧</a>にあります。</p>
<p class="lead">長崎県内の掲載は<strong>2軒</strong>です。長崎市の最上階にあるスイートと、雲仙温泉の離れ。片方は83㎡の部屋で最大6名、片方は約90㎡の離れに温泉まで付いています。街歩きの夜に部屋で入るのか、山の温泉地で湯と熱を往復するのか——過ごし方から選ぶ2軒です。</p>
<h2>長崎市で: 最上階のスイートに、客室サウナとルーフトップラウンジ</h2>
<p><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>でサウナが付くのは、最上階スイート3タイプの1つ「サウナスイート」（83㎡・定員6名）だけです。客室サウナはフィンランド式とモリス式のハイブリッド（運営発表）で、深めの水風呂もあります。スイートの宿泊者は、長崎湾と稲佐山を臨むルーフトップラウンジも使えます。夜景の街を歩いて戻り、部屋の熱に入って、ラウンジで夜風に当たる——移動が最上階の中で済むのが、この部屋の形です。館内には別に、セルフロウリュ可能なフィンランド式サウナと深さ90cmの水風呂、外気浴テラスを備えたBath＆Sauna（2026年3月リニューアル、水着着用・男女共用、宿泊者は無料）もあります。客室サウナ自体のロウリュ可否は公式で確認できていないので、そこは予約時に聞いてください。料金も公式の静的表示を確認できていないため、この記事では書きません。</p>
<h2>雲仙で: 約90㎡の離れに、温泉・サウナ・水風呂とデッキのソファ</h2>
<p><a href="../hotel/unzen-kyushu-hanare.html">雲仙九州ホテル「雲仙邸 離れ」</a>（雲仙市・雲仙温泉）の対象は、離れA/B（各2室・約90㎡・定員4名）です。離れの中に温泉・サウナ・水風呂が備わり、外気浴はデッキのソファでできます。サウナはメトス製の屋外型で、セルフロウリュも可能（運営発表）。湯に浸かって、熱に入って、水に浸かって、デッキのソファに横になる——標高のある温泉地の涼しい空気の中で、その往復が離れの外へ出ずに続きます。サウナのメーカーとロウリュ可否は運営発表に基づく情報で、料金は公式の静的表示を確認できていません。</p>
<h2>選び方: 街のグループステイか、温泉地の離れか</h2>
<ul class="check">
<li>長崎市内に泊まり、家族や友人と最大6名で使いたいならFAV LUX 長崎のサウナスイート。対象は最上階スイートの1タイプのみです。</li>
<li>温泉とサウナを同じ離れで往復し、デッキのソファで休みたいなら雲仙邸 離れ。ロウリュ可否などの詳細は運営発表ベースです。</li>
<li>どちらの軒も、料金は公式の静的表示を確認できていません。日程を入れて公式・予約画面で総額を見てください。</li>
</ul>
<p>長崎県内の一覧は<a href="../area/kyushu/nagasaki.html">長崎県の宿一覧</a>、九州地方全体は<a href="../area/kyushu.html">九州地方の宿一覧</a>へ。近県は<a href="saga-sauna-rooms.html">佐賀で客室サウナ付きの宿を選ぶ</a>、<a href="kumamoto-sauna-rooms.html">熊本で客室サウナ付きの宿を選ぶ</a>、<a href="fukuoka-sauna-rooms.html">福岡で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">長崎で客室サウナ付きの宿を選ぶ — 長崎市と雲仙の2軒</a></h3><p>エリア深掘り。長崎県内の掲載2軒を比べました。最上階のサウナスイート（83㎡・定員6名）のFAV LUX 長崎と、雲仙温泉の離れに温泉・サウナ・水風呂が揃う雲仙九州ホテル雲仙邸 離れです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/yamaguchi-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
