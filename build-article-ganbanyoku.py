#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='ganbanyoku-sauna-rooms'
TITLE='岩盤浴もあるサウナ付きの宿3軒｜熱の入れ方が2つある部屋'
DESC='対象客室・棟に岩盤浴があることを公式情報で確認できたサウナ付きの宿3軒を紹介。客室ごとに鉱石が違う名古屋、145㎡超のスイートに岩盤浴までそろう奈良駅前、独立したサウナルームと岩盤浴が同じ敷地にある淡路の一棟貸し。あわせて、岩盤浴ベッドだけのタイプや岩盤浴付きの別棟と取り違えやすい3軒も、違いを開示して並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"岩盤浴もあるサウナ付きの宿3軒 — 熱の入れ方が2つある部屋","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"岩盤浴もあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 岩盤浴もあるサウナ付きの宿</p>
<h1>岩盤浴もあるサウナ付きの宿3軒 — 熱の入れ方が2つある部屋</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室・棟に岩盤浴があることを公式情報で確認できたサウナ付きの宿だけです（2026年12月8日時点）。掲載265軒の施設ページを「岩盤浴」で精査すると、言葉が出てくるのは6軒。そのうち、対象の部屋・棟でサウナと岩盤浴の両方を使えるのは3軒だけだった。残り3軒は、岩盤浴ベッドだけのタイプ、岩盤浴の別棟、岩盤浴付きの別の棟が混ざる宿で、取り違えやすいため後半に分けて書いています。</p>
<p class="lead">サウナの熱は一気に上げて、水で締める。岩盤浴の熱は、寝たままじわりと体に入ってくる。この2つが同じ部屋にあると、夜の過ごし方が変わる。まず岩盤浴で下地を温めてからサウナへ入る日もあれば、サウナで汗をかいたあと、岩盤浴の上でそのまま横になる日もある。3軒を、岩盤浴が部屋のどこにあるかで並べた。</p>
<h2>🪨 岩盤浴が部屋の中にある宿</h2>
<p><a href="../hotel/hotel-hoqa.html">HOTEL HOQA 花色の湯</a>（愛知・名古屋）は、全29室に竹炭高温のプライベートサウナがあり、セルフロウリュができる。岩盤浴は客室ごとに異なる天然鉱石で用意され、個室露天風呂にはゲルマニウム・ラドンを取り入れた温泉成分が使われている。食事を部屋まで届ける「おこもり」型なので、熱、水、岩盤浴、食事までが部屋の外に出ずにそろう。公式サイト自ら、日本ガイシホールやバンテリンドーム ナゴヤなどへの遠征時の宿泊に便利と案内している宿でもある。</p>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良・奈良市）は、JR奈良駅から徒歩5分、2026年8月29日に開いたホテルだ。サウナが付くのはロイヤルキングスイートルームなどのサウナスイートで、145㎡超のロイヤルキングスイートには露天風呂・ロウリュサウナ・水風呂に加えて岩盤浴、寝ころび湯、足湯まで入っている。熱い部屋、水、寝て温まる石。1室の中で温まり方の順番を自分で組める作りだ。全42室には人工ラドン温泉があり、天然温泉ではない点は宿側も明記している。チェックインは18時からと遅めなので、岩盤浴まで使う夜は到着時刻から逆算したい。</p>
<h2>🌊 岩盤浴が同じ敷地にある一棟貸し</h2>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫・洲本市由良）は、敷地989㎡・建物195㎡、1日1組だけの一棟貸しだ。サウナは母屋の中ではなく独立したサウナルームにあり、中身はHARVIAでセルフロウリュができる。岩盤浴（リラクゼーションロック）は同じ敷地の設備として案内され、室内ジャグジーも付く。専用の水風呂の明記は確認できていない。船を着けられるプライベート桟橋があり、クルーズチェックインに対応する到着の仕方も、この棟だけの話だ。確認元はTOMARIBIと一休.comの施設情報で、独立した公式サイトは見つかっていない。</p>
<h2>⚠️ 岩盤浴だけのタイプ・別棟と取り違えやすい宿</h2>
<p><a href="../hotel/rakuten-villa-kinugawa.html">Rakuten STAY VILLA 鬼怒川リバーサイド</a>（栃木・日光）は、全16室に天然温泉の浴室があるが、熱の設備はタイプで分かれる。通常サウナのタイプと、石サウナ（岩盤浴ベッド）のタイプがあり、Eタイプは岩盤浴のみと公式に出ている。外気浴デッキは全室側の設備だ。「全室に熱がある」ことと「全室が通常サウナ」は別の話で、岩盤浴ベッドを狙う日はむしろこのタイプ分けが選びやすさになる。水風呂とロウリュは確認中としている。</p>
<p><a href="../hotel/sanrriott-south-villa.html">Universal front villa Sanrriott（SOUTH Villa）</a>（大阪・桜島）は、棟で設備がはっきり分かれる。対象のSOUTH Villaにはサウナとエアブローバスがあり、NORTH Villaは岩盤浴のため当サイトの対象外だ。USJ周辺の一棟貸しで、パークで歩いた夜に棟の熱で締められる立地にある。予約で選ぶのは棟名そのもので、NORTHを選ぶと熱の種類が変わる。水風呂・外気浴・ロウリュは確認中としている。</p>
<p><a href="../hotel/yuluumu-mito.html">SPA＆ごはん ゆるうむ</a>（茨城・水戸）は、全10棟のうちサウナ付きコテージが3棟で、残りは岩盤浴付きの棟などに分かれる。サウナ付きの3棟は8畳和室＋薬石風呂の構成で、宿泊料には本館「ゆるうむコース」の料金が含まれ、本館と行き来自由だ。岩盤浴のある棟に泊まりたい日と、コテージ内サウナに泊まりたい日では、選ぶ棟が違う。ロウリュの可否と水風呂は公式に確認できていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>岩盤浴はサウナではありません。寝て温まる岩盤浴と、高温のサウナ室は熱の入り方も時間のかけ方も違います。この記事の本編3軒は、対象の部屋・棟で両方を使える宿だけです。</li>
<li>タイプ・棟で熱が変わる宿が半数です。鬼怒川はタイプ、Sanrriottは棟、ゆるうむは棟の種類で、岩盤浴だけになる場合があります。予約画面でタイプ名・棟名まで確かめてください。</li>
<li>水風呂が確認できていない宿があります。Lentementは専用水風呂の明記がなく、鬼怒川・Sanrriott・ゆるうむも確認中です。熱のあとの冷まし方を決めてから行く日は、予約前に公式へ確かめてください。</li>
<li>湯の種類も宿ごとに違います。HOQAの個室露天風呂は温泉成分を取り入れた湯、MAI SAKURA MIYABI.は人工ラドン温泉で天然温泉ではありません。</li>
<li>高温の熱そのもので選びたい日は<a href="hot-sauna-rooms.html">90℃に届くサウナ付きの宿</a>、石の熱とは違う木の熱は<a href="hinoki-sauna-rooms.html">ヒノキのサウナがある宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">岩盤浴もあるサウナ付きの宿3軒 — 熱の入れ方が2つある部屋</a></h3><p>特集。対象客室・棟に岩盤浴があることを公式に確認できたサウナ付きの宿だけを集めました。客室ごとに鉱石が違う名古屋、145㎡超のスイートに岩盤浴までそろう奈良駅前、独立したサウナルームと岩盤浴が同じ敷地にある淡路の一棟貸し。岩盤浴ベッドだけのタイプや別棟と取り違えやすい3軒も、違いを開示して並べています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/hanroten-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
