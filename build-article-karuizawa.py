#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='karuizawa-sauna-rooms'
TITLE='軽井沢・北軽井沢のサウナ付きの宿3軒｜全室サウナ、池の薪、一棟貸し'
DESC='軽井沢・北軽井沢で客室サウナを確認できた宿3軒を紹介。全室プライベートサウナのESSENCE軽井沢、池を囲むEarthboat北軽井沢（薪のHutと電気のNomad）、チラー付き水風呂のある一棟貸しCOCO VILLA北軽井沢。水風呂が確認中の宿と、冬に水風呂が止まる宿は、そのまま書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"軽井沢・北軽井沢のサウナ付きの宿3軒 — 全室サウナ、池の薪、一棟貸し","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"軽井沢・北軽井沢のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 軽井沢・北軽井沢のサウナ付きの宿</p>
<h1>軽井沢・北軽井沢のサウナ付きの宿3軒 — 全室サウナ、池の薪、一棟貸し</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、軽井沢（長野県）と北軽井沢（群馬県嬬恋村）で客室・棟のサウナが公式情報で確認できた3軒だけです（2026年12月8日時点）。長野県側の全体像は<a href="nagano-sauna-rooms.html">長野で客室サウナ付きの宿を選ぶ</a>、群馬県側は<a href="gunma-sauna-rooms.html">群馬で客室サウナ付きの宿を選ぶ</a>にもあります。水風呂やロウリュが確認できていない宿は、その都度正直に書いてある。</p>
<p class="lead">浅間山の冷たい空気の土地で、部屋を出ずに熱に入る。夕方に着いて、夕食の前に一回、寝る前にもう一回。軽井沢・北軽井沢の3軒は形がまったく違う。全室にサウナのあるホテル、池のほとりで薪をくべる小屋、水風呂の温度まで管理できる一棟貸し。泊まり方から選んでほしい。</p>
<h2>🏨 どの部屋を選んでもサウナがある、ESSENCE軽井沢</h2>
<p><a href="../hotel/essence-karuizawa.html">ESSENCE軽井沢</a>（長野県・軽井沢）は、全12室すべてにプライベートサウナが備えられたスモールラグジュアリーだ。部屋は comfort suite（66㎡）と essence suite（84㎡）の2種で、どちらもテラスが付く。「サウナ付きの部屋が空いているか」を探す必要がなく、部屋の広さだけで選べるのがこの宿の強さである。ただし水風呂とセルフロウリュは、公式客室ページに明記を確認できなかったため確認中としている。熱のあとの冷まし方を大事にしたい人は、予約前に宿へ確かめてほしい。テラスで浅間山側の空気に当たる外気浴が、この宿の休み方になる。</p>
<h2>🔥 池のほとりで、薪か電気かを選べる Earthboat北軽井沢</h2>
<p><a href="../hotel/earthboat-kitakaruizawa.html">Earthboat Kitakaruizawa</a>（群馬県吾妻郡嬬恋村・北軽井沢）は、木々を映す池を囲む敷地に、客室スタイルが4つある拠点だ。Hutは薪サウナ、NomadとNomad Deckは電気サウナで、同じ敷地の中で「火を育てたい夜」と「スイッチひとつで熱へ入りたい夜」を部屋で選び分けられる。全室プライベートサウナ付きで、水風呂があり、外気浴はインフィニティチェアだ。一部の客室には露天風呂（温泉のタイプもある）も付く。定員は2〜4名。ロウリュは設備に柄杓があるものの、可否の明記は確認中としている。浅間山の火山活動が生んだ石の空間に囲まれて、ペット同伴も種類・大きさ・頭数の制限なしでできる。チェックイン15:00、チェックアウト10:00だ。</p>
<h2>🏡 10名までの一棟貸しで、水の温度まで決められる COCO VILLA北軽井沢</h2>
<p><a href="../hotel/coco-villa-kitakaruizawa.html">COCO VILLA 北軽井沢01</a>（群馬県吾妻郡嬬恋村鎌原）は、最大10名まで泊まれる一棟貸しのヴィラだ。室内サウナはHARVIA製で、水風呂にはチラーが付いていて温度管理ができる。外気浴はウッドデッキでする。大家族やグループで棟を借りて、熱と水の順番を自分たちで回す泊まり方に向く。ここで大事な注意がひとつ。水風呂は冬季（11〜3月）は利用不可と公式に出ている。雪の軽井沢で水風呂まで通したいなら、この棟ではなく上の2軒から選んでほしい。セルフロウリュの可否も公式で確認できていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水の条件は3軒でまったく違います。ESSENCE軽井沢は水風呂そのものが確認中、COCO VILLA北軽井沢はチラー付きでも冬季（11〜3月）は利用不可、Earthboat北軽井沢は水風呂ありです。冬に行く場合はここから先に潰してください。</li>
<li>ロウリュは3軒とも公式の明記が確認できていません。柄杓の設備があるEarthboatも、可否は確認中として扱っています。</li>
<li>人数の幅も分かれます。Earthboatは2〜4名、COCO VILLAは最大10名の一棟貸し、ESSENCEは66㎡／84㎡のスイートです。</li>
<li>所在地は県をまたぎます。ESSENCEは長野県軽井沢町、残り2軒は群馬県嬬恋村（北軽井沢）です。駅からの動き方は宿ごとに公式で確かめてください。</li>
<li>長野県のほかの宿は<a href="nagano-sauna-rooms.html">長野で客室サウナ付きの宿を選ぶ</a>、雪の季節の宿は<a href="snow-season-sauna-rooms.html">雪の季節に行きたいサウナ付きの宿7軒</a>にもまとめています。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">軽井沢・北軽井沢のサウナ付きの宿3軒 — 全室サウナ、池の薪、一棟貸し</a></h3><p>エリア深掘り。軽井沢・北軽井沢で客室サウナが確認できた3軒だけを集めました。全室プライベートサウナのESSENCE軽井沢、池を囲むEarthboat北軽井沢は薪のHutと電気のNomadを選べます。COCO VILLA北軽井沢はチラー付き水風呂のある最大10名の一棟貸しですが、冬季は水風呂が止まる点もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/aroma-loyly-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
