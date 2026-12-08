#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='tochigi-sauna-rooms'
TITLE='栃木で客室サウナ付きの宿を選ぶ｜那須3軒・日光2軒、薪か温泉かで分かれる'
DESC='栃木県内の客室サウナ掲載5軒（那須町3軒、日光市2軒）を公式確認できた事実だけで比べます。薪ストーブのトレーラーハウス型、地下水13〜15℃の水風呂がある一棟、天然温泉と組み合わさる日光の2軒など、熱の作り方が5軒とも違います。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"栃木で客室サウナ付きの宿を選ぶ — 那須3軒・日光2軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"栃木で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>栃木で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。関東地方全体の全軒は<a href="../area/kanto.html">関東地方の宿一覧</a>にあります。</p>
<p class="lead">栃木県内で客室サウナを確認できた掲載は<strong>5軒</strong>で、那須町に3軒、日光市に2軒。那須の3軒は「薪で熱を作る」「地下水で冷やす」「棟で貸し切る」と狙いが分かれ、日光の2軒はどちらも天然温泉が部屋側に付きます。県内で選ぶというより、那須で過ごすか日光で過ごすかを先に決める構成です。</p>
<h2>那須: 薪の19棟か、地下水の一棟か</h2>
<p><a href="../hotel/earthboat-nasu.html">Earthboat Nasu</a>（那須町湯本）は全19棟がトレーラーハウス型で、全棟にフィンランド式サウナ（薪ストーブ）と水風呂が付きます。電気式と違い、火を育てる時間から始まるのがこの宿の過ごし方です。定員は3名。ロウリュと外気浴は公式の明記を確認できていないため、当サイトでは確認中としています。</p>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回／其の十</a>（那須町湯本）は、サウナがあるのは戸建て客室「其の十」だけです。130㎡＋テラス40㎡・1日1組で、専用サウナの名前は八溝杉で作った「サ房」。水風呂は内風呂に地下水を張って13〜15℃と、水の温度と素性まで公式に出ています。料金は127,500円〜（1泊2食・1名／2名1室利用時・公式予約表示）と那須の上位帯で、静けさと水の冷たさに振った一棟です。</p>
<p><a href="../hotel/nasu-utopia.html">那須ユートピア</a>（那須町）はプライベートサウナ付きヴィラが5棟。公式確認では専用バレルサウナと水風呂があり、サウナルームの定員は最大4名です。施設内には客室サウナではない貸切サウナもありますが、予約のときに混同しないよう、対象はヴィラ5棟と分けて書いています。</p>
<h2>日光: 温泉が部屋に付く2軒、熱の形は正反対</h2>
<p><a href="../hotel/rakuten-stay-villa-nikko.html">Rakuten STAY VILLA 日光</a>は一棟貸しヴィラ全21棟すべてに専用プライベートサウナがあり、全棟100㎡以上・定員6〜10名。日光の天然温泉のプライベート風呂と外気浴デッキまで棟ごとに付きます。ただし水風呂があるのはA棟・B棟・アクセシブルルームだけで、C棟・D棟にはありません。冷たい水で締めたい人は棟の指定が要ります。</p>
<p><a href="../hotel/rakuten-villa-kinugawa.html">Rakuten STAY VILLA 鬼怒川リバーサイド</a>（鬼怒川温泉）は全16室に天然温泉の浴室があり、外気浴デッキも全室側の設備です。ただし熱の設備はタイプで分かれ、通常サウナの部屋と石サウナ（岩盤浴ベッド）の部屋があります。全室が通常サウナではないので、「サウナ付き」で予約して岩盤浴ベッドだった、という取り違えだけは避けてください。Eタイプは岩盤浴のみです。</p>
<h2>選び方: 熱の作り方と、水がある棟かどうか</h2>
<ul class="check">
<li>薪ストーブの火入れから楽しみたいならEarthboat Nasu。那須で全棟サウナ付きの規模はここだけです。</li>
<li>水の冷たさにこだわるなら那須別邸 回（地下水13〜15℃）。1日1組のため、候補日は早めに押さえる前提で。</li>
<li>大人数の貸切ならRakuten STAY VILLA 日光（定員6〜10名）。水風呂が必要ならA・B棟側を選んでください。</li>
<li>鬼怒川は予約前に客室タイプの熱設備を必ず確認。通常サウナか石サウナかで滞在の質が変わります。</li>
</ul>
<p>栃木県内の一覧は<a href="../area/kanto/tochigi.html">栃木県の宿一覧</a>、関東地方全体は<a href="../area/kanto.html">関東地方の客室サウナ付きホテル一覧</a>へ。隣の群馬は<a href="gunma-sauna-rooms.html">群馬で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">栃木で客室サウナ付きの宿を選ぶ — 那須3軒・日光2軒、薪か温泉かで分かれる</a></h3><p>エリア深掘り。栃木県内の掲載5軒を那須と日光に分けて比べました。薪ストーブの19棟、地下水13〜15℃の水風呂がある一棟、水風呂のない棟がある日光の貸切まで、条件をそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/shiga-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
