#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='rooftop-sauna-rooms'
TITLE='屋上で入るサウナ付きの宿6軒｜熱の置き場所が一番高い宿'
DESC='サウナが屋上にある宿6軒。屋上にプールとサウナの南城、冷水浴まで屋上の読谷、北欧式ドライとスチームの2つの熱を持つ宮古島、ルーフトップのバレルがある糸島。屋上の貸切テントと時間枠制の屋外型2軒は分けて書きました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"屋上で入るサウナ付きの宿6軒 — 熱の置き場所が一番高い宿","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"屋上で入るサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 屋上で入るサウナ付きの宿</p>
<h1>屋上で入るサウナ付きの宿6軒 — 熱の置き場所が一番高い宿</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、サウナの置き場所が屋上であることを、各宿の施設ページに載せた公式確認済みの事実で確かめられた宿だけです（2026年12月8日時点）。屋上の施設が貸切テント型と時間枠制の屋外型の2軒は、本文の後半で分けて書きました。</p>
<p class="lead">階段を上がりきった先にサウナ室がある。扉を開ければ、冷ましも休憩も同じ屋上の風の中で済んでいく。掲載265軒のうち、熱の置き場所が屋上だと確かめられたのは6軒だけだった。</p>
<h2>🏢 屋上がそのまま一巡になる4軒</h2>
<p><a href="../hotel/celevi-yomitan.html">CELEVI OKINAWA YOMITAN</a>（沖縄・読谷村長浜）は、屋上にサウナと cold plunge bath（冷水浴）があると公式の施設ページに明記されたヴィラだ。熱と冷ましの両方が屋上に揃うため、階段の上だけで一巡が閉じる。外気浴の設備は公式で確認できていないので、休憩の置き場所は予約時に聞いておきたい。南城市の CELEVI NANJO とは別施設である点も、名前が似ているぶん先に書いておく。</p>
<p><a href="../hotel/celevi-nanjo.html">CELEVI OKINAWA NANJO</a>（沖縄・南城市知念安座真）は、屋上にプライベートプールとサウナを完備すると公式に出ている1軒。冷ましは水風呂ではなく屋上のプールが受け持つ組み立てで、水風呂そのものは公式確認が取れていない。住所まで公式に載っているので、知念のどのあたりかは地図で先に確かめられる。</p>
<p><a href="../hotel/panipani-miyako.html">PANIPANI</a>（沖縄・宮古島市平良）は宮古島の1日1組ヴィラで、熱の種類が2つある。屋上に北欧式ドライサウナがあり、露天風呂を水風呂として使える。さらにバスルームにはスチームサウナまで入っていて、乾いた熱と湿った熱を同じ滞在で入れ替えられる宿は掲載中でも限られる。</p>
<p><a href="../hotel/star-seven-itoshima.html">Star-Seven</a>（福岡・糸島市志摩芥屋）は、2階のルーフトップにフィンランド式のバレルサウナを置く1日1組のヴィラ。セルフロウリュができ、外気浴もルーフトップで取れることが公式に出ている。水風呂は公式の明記がなかったため確認中のままにしてある。丸い室で蒸気が回る熱の入り方と、上がりきった場所で受ける海側の風が、この宿の組になっている。</p>
<h2>屋上でも形が違う2軒</h2>
<p><a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（大阪・大阪港）は、屋上の貸切テントサウナを使う宿で、客室や棟に専用のサウナがある形ではない。宿泊者限定・事前予約制で、屋外ジャグジーは最大4名。水風呂はなく、クールダウンはヘッドシャワーという公式案内だ。屋上テラスからは大阪湾のウォーターフロントを一望できる。</p>
<p><a href="../hotel/ume-yamazoe.html">ume, yamazoe</a>（奈良・山添村片平）のサウナは屋外の「ume,sauna」で、宿泊者は4つの時間枠からグループ貸切で使う。休憩は屋上のデッキチェアで取る形だ。1枠目は宿泊料金に含まれ、2枠目は6,600円（税込）。水着の着用が必要で、無料レンタルは数に限りがあると公式にある。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>屋上型は天候の影響をそのまま受けます。風の強い日や雨の日は、外気浴の心地よさも動線も変わる前提で予定を組んでください。</li>
<li>冷まし方は宿ごとに別です。読谷は屋上の冷水浴、宮古島は露天風呂の転用、南城は屋上プール、糸島は水風呂が確認中です。</li>
<li>利用条件の読み違いに注意してください。大阪港は貸切テントの事前予約制、山添村は時間枠制で水着が必要です。テラスで休む軸で広く見たい場合は<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できるサウナ付きの宿</a>、景色の軸では<a href="view-from-sauna-rooms.html">サウナ室から景色が見える宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">屋上で入るサウナ付きの宿6軒 — 熱の置き場所が一番高い宿</a></h3><p>特集。サウナが屋上にある6軒だけを集めました。冷水浴まで屋上の読谷、プールと並ぶ南城、熱が2種類ある宮古島、ルーフトップのバレルがある糸島。貸切テントと時間枠制の2軒は分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
