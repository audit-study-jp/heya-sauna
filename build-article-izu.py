#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='izu-sauna-rooms'
TITLE='伊豆で客室サウナ付きの宿を選ぶ｜西伊豆2軒、伊豆高原、御殿場、静岡市の5軒を場所で分ける'
DESC='熱海を除く静岡県内の客室サウナ掲載5軒（沼津・戸田の富士青藍、西伊豆のIl Azzurri、伊豆高原のSKY-HILL、御殿場のedit x seven、静岡市の和楽 別邸）を、公式確認できた事実だけで場所ごとに比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"伊豆で客室サウナ付きの宿を選ぶ — 西伊豆2軒、伊豆高原、御殿場、静岡市","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"伊豆で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>伊豆で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。熱海の3軒は<a href="atami-sauna-rooms.html">熱海の記事</a>に分けました。</p>
<div class="conclusion">熱海を除く静岡県内で客室サウナを確認できた掲載は<strong>5軒</strong>です。半島の西側に2軒（戸田の富士青藍、西伊豆町のIl Azzurri）、東側の伊豆高原に1軒（SKY-HILL）、半島の付け根に御殿場のedit x seven、県の西寄りに静岡市の和楽 別邸。伊豆は移動に時間がかかるので、まず泊まる場所を決めてから宿を選ぶのが順番です。</div>
<h2>西伊豆・戸田: 富士青藍は全5室がスイート</h2>
<p><a href="../hotel/fuji-seiran.html">富士青藍</a>は沼津市戸田の全5室の宿で、全室スイートに露天風呂とサウナがあります。熱のあと部屋の露天風呂へ入る流れが客室の中で完結し、駿河湾と富士山がその背景です。水風呂とロウリュの公式明記はまだ確認できていないので、冷水の温度まで条件に入れる人は予約前に公式サイトで確かめてください。戸田は漁港の町で、にぎわいより静けさを取りに行く場所です。</p>
<h2>西伊豆町: Il Azzurriは水風呂と温泉露天まで客室に</h2>
<p><a href="../hotel/il-azzurri.html">Il Azzurri</a>の「プライベートサウナ＋温泉露天付客室」は、サウナと水風呂、温泉露天風呂が客室に揃います。熱、水、外気浴の一巡のあと、仕上げに温泉へ入れる構成です。バレルサウナ付きの2室はセルフロウリュ可。駿河湾に夕日が沈む町なので、外気浴は夕方の時間帯に合わせると景色まで含めて一巡になります。</p>
<h2>伊豆高原: SKY-HILLは半露天付き7室のうち2室だけ</h2>
<p><a href="../hotel/sky-hill-izukogen.html">SKY-HILL HOTEL伊豆高原</a>は2026年7月開業で、半露天付き客室7室のうちサウナ付きは2室。外気浴の正面に大室山が入ります。対象が2室しかないので、伊豆高原で探すなら日程より先にこの2室の空きを見てください。水風呂とロウリュの公式明記は確認中です。</p>
<h2>御殿場: edit x sevenは客室と貸切の二段構え</h2>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>の客室サウナは、SAUNAGE®プロデュースのIn-room Saunaで、対象はペントハウス・サウナスイート等です。客室には水風呂と外気浴バルコニーがあり、富士山を望めます。別に1階の貸切サウナ（90℃、水風呂15℃・水深90cm、最大8名・要予約）もあるので、グループで熱を共有したい日はこちらが効きます。伊豆半島ではなく御殿場なので、東名高速側の行程に組み込む宿です。</p>
<h2>静岡市: 和楽 別邸は5棟ともサウナ付き</h2>
<p><a href="../hotel/waraku-bettei.html">工芸ノ宿 和楽 別邸</a>は、別邸5棟すべてにプライベートサウナがあります。棟ごとに工芸のテーマが違い、サウナの有無ではなく設えの好みで選べるのがこの宿の組み立て方です。水風呂・ロウリュ・外気浴の公式明記は確認中のため、熱のあとの動線を重視する人は事前確認を。静岡市街地の近郊で一棟貸しのサウナ付きは、県内でもここだけです。</p>
<h2>選び方: 半島のどちら側かで、まず2軒に絞れる</h2>
<ul class="check">
<li>西伊豆側（戸田・西伊豆町）は夕景と静けさ、東伊豆側は熱海と伊豆高原。同じ週末でも移動時間は大きく変わります。</li>
<li>水風呂の公式明記があるのはIl Azzurriとedit x seven。富士青藍・SKY-HILL・和楽 別邸は確認中と正直に書いてあります。</li>
<li>ロウリュ可が公式に明記されているのはIl Azzurriのバレルサウナ付き2室。蒸気で熱を調整したい人はここが基準です。</li>
<li>全室・全棟が対象なのは富士青藍（全5室）と和楽 別邸（全5棟）。SKY-HILLは2室、edit x sevenは一部客室のみです。</li>
</ul>
<p>静岡県内の一覧は<a href="../area/chubu/shizuoka.html">静岡県の宿一覧</a>、中部全体は<a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a>へ。予算の目安から逆に探す場合は<a href="budget-30000-50000.html">30,000〜50,000円の予算ハブ</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">伊豆で客室サウナ付きの宿を選ぶ — 西伊豆2軒、伊豆高原、御殿場、静岡市</a></h3><p>エリア深掘り。熱海を除く静岡県内の掲載5軒を、半島の西と東で分けて比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/atami-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
