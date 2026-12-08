#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='nara-city-sauna-rooms'
TITLE='奈良市のサウナ付きの宿3軒｜駅5分のスイートと一棟貸し2軒'
DESC='奈良市内で客室・棟のサウナが確認できた3軒を紹介。JR奈良駅徒歩5分でセルフロウリュと水風呂があるHOTEL MAI SAKURA MIYABI.のスイート、徒歩7分の一棟貸しで壺型水風呂と檜風呂が出口側に並ぶえにし奈良三条（最大14名）、ならまちの町家で日本庭園を望む今昔荘 奈良（最大16名）。ロウリュが確認できているのは1軒だけと先に書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"奈良市のサウナ付きの宿3軒 — 駅5分のスイート、14名と16名の一棟貸し","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"奈良市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 奈良市のサウナ付きの宿</p>
<h1>奈良市のサウナ付きの宿3軒 — 駅5分のスイート、14名と16名の一棟貸し</h1>
<p class="meta">掲載は、奈良市内で客室・棟のサウナが確認できた3軒だけです（2026年12月8日時点）。奈良県全体の宿は<a href="nara-sauna-rooms.html">奈良で客室サウナ付きの宿を選ぶ</a>にもあります（山添村の ume, yamazoe はそちらに）。形は駅近ホテルのスイート1軒と、一棟貸し2軒に分かれる。</p>
<p class="lead">奈良に着いた夕方、大仏殿の帰りに駅前のホテルへ戻り、部屋の扉の内側でロウリュの水をかける。あるいは三条通りの一棟を借り切り、サウナを出た数歩先で壺型の水風呂に沈む。古都の夜の入り方は、この3軒でまるで違う。熱のあとの動線の短さが、3軒に共通する設計だ。</p>
<h2>🚶 駅徒歩5分、部屋でロウリュ — HOTEL MAI SAKURA MIYABI.</h2>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（JR奈良駅徒歩5分）は2026年8月29日にグランドオープンした全42室のホテルで、全室に人工ラドン温泉「雅の湯」を備える（天然温泉ではない点は公式表記のまま書いておく）。サウナ付きはロイヤルキングスイートルーム（8F）などのサウナスイートで、145㎡超の最上位には露天風呂・ロウリュサウナ・水風呂・岩盤浴・寝ころび湯・足湯までが入り、部屋の中で一巡が完結する。定員は8名。チェックインは18:00からと遅めで、チェックアウトは12:00まで。夜に着いて朝ゆっくり出る旅程と相性がいい。宿泊料は公式で確認できていない。</p>
<h2>🏠 徒歩7分の一棟貸し、出口の先に水と湯 — えにし 奈良三条</h2>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（三条町、JR奈良駅から徒歩7分）は最大14名・寝室4室の一棟貸しで、2026年5月3日に開業した新しい宿になる。木のプライベートサウナを出た先に、壺型の水風呂と檜風呂を並べて配置した導線が運営会社の公式発表で具体的に説明されていて、熱・冷・湯の移動が短く済む。料金は40,000円から（公式発表）。ロウリュできるかどうかは発表で確認できなかったため、この記事でも確認中としておく。三世代やグループで奈良に集まるなら、規模と駅からの近さでまず候補になる1軒だ。</p>
<h2>🌿 ならまちの町家、庭を見て休む — 今昔荘 奈良 ならまち -蒸風呂邸-</h2>
<p><a href="../hotel/konjakuso-nara.html">今昔荘 奈良 ならまち -蒸風呂邸-</a>（福智院町・ならまち）は最大16名・4寝室の一棟全体を借りる形で、完全貸切の個室サウナと半露天風呂が同じ棟にある。運営発表には「しっかり冷えた水風呂で冷ました後、日本庭園を望みながらととのう」という動線が明記されていて、休む場所が庭に面しているのがこの宿の個性になる。ロウリュは確認中、宿泊料も公式では確認できていない。大阪・通天閣にも同じ今昔荘の蒸風呂邸があるが、そちらとは別施設なので取り違えに注意してほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>ロウリュが公式に確認できているのは MAI SAKURA MIYABI. だけです。一棟貸し2軒は確認中なので、必要な場合は予約時に施設へ確かめてください。</li>
<li>人数の規模が違います。スイートは定員8名、一棟貸しは14名と16名です。</li>
<li>MAI SAKURA MIYABI. はチェックイン18:00からと遅めです。到着時刻と熱に入る時刻を先に逆算してください。湯は人工ラドン温泉で、天然温泉ではありません。</li>
<li>価格が読めるのは えにし の公式発表40,000円からだけです。他の2軒は予約画面で総額を確かめてください。</li>
<li>奈良県のほかの宿は<a href="nara-sauna-rooms.html">奈良の県別記事</a>、12時チェックアウトの朝の使い方は<a href="late-checkout-sauna-rooms.html">チェックアウト11時以降の特集</a>、岩盤浴まで部屋にある宿は<a href="ganbanyoku-sauna-rooms.html">岩盤浴の特集</a>にもあります。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">奈良市のサウナ付きの宿3軒 — 駅5分のスイート、14名と16名の一棟貸し</a></h3><p>エリア深掘り。奈良市内で客室サウナが確認できた3軒だけを集めました。駅徒歩5分でロウリュと水風呂があるMAI SAKURA MIYABI.のスイート、壺型水風呂と檜風呂が出口側に並ぶえにし奈良三条、日本庭園を望む今昔荘 奈良。ロウリュ確認済みは1軒だけとそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/karuizawa-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=s.replace('エリア深掘り（59本）','エリア深掘り（60本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
