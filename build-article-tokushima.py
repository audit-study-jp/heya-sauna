#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='tokushima-sauna-rooms'
TITLE='徳島で客室サウナ付きの宿を選ぶ｜鳴門2軒と阿南1軒'
DESC='徳島県内のサウナ掲載3軒（鳴門の全室サウナ付きホテル モアナコースト、海辺のテントサウナを足せるOcean Retreat NARUTO、阿南の1日1組ヴィラBAYFRONT VILLA TAMATE）を、公式確認できた事実だけで比べます。部屋に付いているか、棟に付いているか、オプションで足すかで選びます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"徳島で客室サウナ付きの宿を選ぶ — 鳴門2軒と阿南1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"徳島で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 徳島で客室サウナ付きの宿を選ぶ</p>
<h1>徳島で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。四国地方全体の全軒は<a href="../area/shikoku.html">四国地方の宿一覧</a>にあります。</p>
<p class="lead">徳島県内の掲載は<strong>3軒</strong>です。鳴門に2軒、阿南に1軒。ただし3軒ともサウナの付き方が違います。全室に付いているホテル、棟の敷地にバレルが立つ1日1組のヴィラ、海辺のテントサウナを予約で足す貸切宿。どこで熱に入るかから選ぶ3軒です。</p>
<h2>鳴門で全室サウナ付き: モアナコーストは16室すべてメゾネット＋プライベートサウナ</h2>
<p><a href="../hotel/moana-coast.html">リゾートホテル モアナコースト</a>（鳴門市）は、全16室すべてがメゾネットタイプで、全室にプライベートサウナが付きます。棟で仕様が分かれていて、モアナ棟オーシャンルーム（全8室）は露天風呂とサウナルーム、ヴィラ棟リトリートルーム（全8室）は半露天風呂とサウナに水風呂まで付く構成です。セルフロウリュは可能と公式に出ています。チェックインして部屋の階段を上がり、夕食の前にも、朝起きてすぐにも、部屋の中で熱と風呂を往復する——水風呂まで部屋で完結させたいならヴィラ棟側です。モアナ棟側の水風呂は公式表記を確認できていないので、そこは予約時に聞いてください。定員は2〜5名です。</p>
<h2>同じ鳴門で、サウナを「足す」形: Ocean Retreat NARUTO</h2>
<p><a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>（鳴門市鳴門町）は、建物の2階ワンフロアを1日1組で貸し切る宿です。サウナは客室付きではなく、海辺のテントサウナを事前予約で足す有料オプション（宿泊とは別枠の予約）。設営も火起こしも片付けもスタッフが担い、持っていくのは水着と着替えだけです。目の前は鳴門の海と大鳴門橋で、水風呂の設備表記はない代わりに温水シャワーと更衣室が無料で使えます。初日は海と部屋で過ごし、2日目だけサウナを入れる、といった組み立てもできます。サウナ目的の日を1日だけ作りたい組に向く形です。</p>
<h2>阿南で1日1組: BAYFRONT VILLA TAMATEの国産ヒノキバレル</h2>
<p><a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE</a>（阿南市橘町）は1日1組の一棟貸切で、定員6名。国産ヒノキのバレルサウナと水風呂があり、外気浴は海辺のととのいチェアでできます。到着して棟の鍵を開け、夕方の海を見ながらバレルに入り、水風呂に浸かって、海辺のチェアに座る——熱→水→海辺の休憩が棟の敷地の中で完結します。ロウリュの可否は公式で確認できていないため、この記事では書きません。agodaの予約リンクは準備中のため、空室と総額は公式サイトで確認してください。</p>
<h2>選び方: 部屋で完結か、棟で完結か、1日だけ足すか</h2>
<ul class="check">
<li>部屋の中でサウナと水風呂まで完結させたいならモアナコーストのヴィラ棟リトリートルーム。全室サウナ付きなので、対象客室の取り違えが起きません。</li>
<li>グループで棟ごと借りて、海辺のチェアで外気浴したいならBAYFRONT VILLA TAMATE。ロウリュ可否は予約前に公式へ確認を。</li>
<li>サウナは旅のうち1日だけでいいならOcean Retreat NARUTO。テントサウナは宿泊とは別枠の事前予約が必要です。</li>
<li>3軒とも、料金は公式の静的表示を確認できていません。日程を入れて公式・予約画面で総額を見てください。</li>
</ul>
<p>徳島県内の一覧は<a href="../area/shikoku/tokushima.html">徳島県の宿一覧</a>、四国地方全体は<a href="../area/shikoku.html">四国地方の宿一覧</a>へ。近県は<a href="kagawa-sauna-rooms.html">香川で客室サウナ付きの宿を選ぶ</a>、<a href="ehime-sauna-rooms.html">愛媛で客室サウナ付きの宿を選ぶ</a>、<a href="shikoku-sauna-rooms.html">四国地方で客室・貸切サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">徳島で客室サウナ付きの宿を選ぶ — 鳴門2軒と阿南1軒</a></h3><p>エリア深掘り。徳島県内の掲載3軒を比べました。全室サウナ付きのモアナコースト、海辺のテントサウナを足せるOcean Retreat NARUTO、阿南の1日1組ヴィラBAYFRONT VILLA TAMATEです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/miyazaki-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
