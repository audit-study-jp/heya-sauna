#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='yamagata-sauna-rooms'
TITLE='山形で客室サウナ付きの宿を選ぶ｜米沢・かみのやま・戸沢の3軒'
DESC='山形県内のサウナ掲載3軒（滑川温泉の一棟貸しECHō、かみのやま温泉・古窯のプレミアムスイート、最上川沿いのR;MOGAMI）を、公式確認できた事実だけで比べます。形も水の条件も違う3軒の選び方です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"山形で客室サウナ付きの宿を選ぶ — 米沢・かみのやま・戸沢の3軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"山形で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 山形で客室サウナ付きの宿を選ぶ</p>
<h1>山形で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。東北地方全体の全軒は<a href="../area/tohoku.html">東北地方の宿一覧</a>にあります。</p>
<p class="lead">山形県内の掲載は<strong>3軒</strong>で、置賜・村山・最上に1軒ずつ散らばっています。滑川温泉の山あいに建つ一棟貸し、かみのやま温泉の老舗旅館の最上位スイート、最上川沿いの小さな宿。共通するのは「温泉地の宿にサウナが付いた」ことだけで、借り方も水の条件も違います。3軒とも、確認できていない項目はそのまま書きます。</p>
<h2>滑川温泉で: HARVIAのサウナと水風呂がある一棟貸し</h2>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（米沢市・滑川温泉）は、滑川温泉の福島屋が開業した一棟貸しで、N棟（110㎡）とS棟（79.5㎡）の両棟にHARVIA製のサウナ（ロウリュ可能）と水風呂が付きます。山あいの温泉地で、棟の扉を閉めれば、ロウリュで蒸気を立てて水風呂に浸かるまでを誰にも合わせずに繰り返せます。料金は公式予約のプラン一覧で確認できていて、N棟が10,000円から（1名・税込・素泊まり）、S棟が14,000円から（1名）です。外気浴スペースの明記は公式で確認できていないので、外で休みたい人は予約時に聞いてください。</p>
<h2>かみのやま温泉で: 檜のサウナが付く老舗旅館のプレミアムスイート</h2>
<p><a href="../hotel/koyo-kaminoyama.html">日本の宿 古窯</a>（上山市・かみのやま温泉）でサウナが付くのは、「竹の蔵露天風呂付客室 プレミアムスイート」（1室・104.5㎡・定員2〜6名）です。檜造りのプライベートサウナはセルフロウリュ可能で、水風呂と外気浴スペースまで客室側に揃っています。夕食前にひと汗、食後に露天風呂とサウナをもう一巡——旅館の夕食のリズムの中に、自分の熱を差し込める作りです。古窯スイート和洋室（102㎡）にもサウナ付きの部屋があるので、予約画面では客室名を確認してください。</p>
<h2>戸沢村で: 最上川沿いの宿、タイプ別の確認が要る1軒</h2>
<p><a href="../hotel/rmogami-tozawa.html">R;MOGAMI</a>（最上郡戸沢村）は、公式客室ページに「プライベートサウナもついている」と明記された宿で、客室タイプAは定員最大6名です。公式の料金表ではタイプAが13,000〜22,000円（1名・朝食付）と出ています。ただし、タイプごとにサウナの有無がどう違うかは公式だけでは切り分けられず、水風呂やロウリュの明記も確認できていません。金額の読みやすさは3軒の中でいちばん先に立ちますが、サウナ付きのタイプを予約時に必ず指名確認してください。</p>
<h2>選び方: 棟で借りるか、旅館のスイートか、川沿いの小さな宿か</h2>
<ul class="check">
<li>一棟を借りて、ロウリュと水風呂を自分のペースで回したいならECHō。外気浴の明記だけ未確認です。</li>
<li>温泉旅館の食事と最上位客室の作りが目的なら古窯のプレミアムスイート。対象は限定客室です。</li>
<li>最上川沿いの小さな宿で、金額を先に読みたいならR;MOGAMI。タイプ別のサウナ有無は予約時の確認が前提です。</li>
</ul>
<p>山形県内の一覧は<a href="../area/tohoku/yamagata.html">山形県の宿一覧</a>、東北地方全体は<a href="../area/tohoku.html">東北地方の宿一覧</a>へ。近県は<a href="miyagi-sauna-rooms.html">宮城で客室サウナ付きの宿を選ぶ</a>、<a href="fukushima-sauna-rooms.html">福島で客室サウナ付きの宿を選ぶ</a>、<a href="iwate-sauna-rooms.html">岩手で客室サウナ付きの宿を選ぶ</a>、<a href="hokkaido-tohoku-sauna-rooms.html">北海道地方・東北地方で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">山形で客室サウナ付きの宿を選ぶ — 米沢・かみのやま・戸沢の3軒</a></h3><p>エリア深掘り。山形県内の掲載3軒を比べました。HARVIAのサウナと水風呂がある一棟貸しECHō、檜のプライベートサウナ付きプレミアムスイートの古窯、最上川沿いのR;MOGAMIです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/nara-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
