#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='atami-sauna-rooms'
TITLE='熱海で客室サウナ付きの宿を選ぶ｜高層階のホテル型、梅園町の2室限定、ヴィラ型の3軒だけ'
DESC='熱海市内で客室サウナを確認できた掲載は3軒。ISHINOYA 熱海の高層階型、熱海風雅の2室限定バレルサウナ、The Moon and Sun 熱海のヴィラ型を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"熱海で客室サウナ付きの宿を選ぶ — 高層階型、2室限定、ヴィラ型","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"熱海で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>熱海で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。</p>
<div class="conclusion">熱海市内で客室サウナを確認できた掲載は、いまのところ<strong>3軒だけ</strong>です。高層階から海を見るホテル型（ISHINOYA 熱海）、梅園町の2室限定（熱海風雅）、全棟フィンランド式のヴィラ型（The Moon and Sun 熱海）。軒数が少ないぶん、違いははっきりしています。</div>
<h2>梅園町: 熱海風雅の2室限定バレルサウナ</h2>
<p>2026年8月に開いた<a href="../hotel/atami-fuga.html">熱海風雅の「サウナ・半露天風呂付ツイン」</a>は、36.5㎡・定員3名・2室だけの客室です。客室内のバレルサウナでロウリュができ、ジャグジー付き半露天風呂は温浴にもクールダウンにも使えます。半露天風呂は温泉ではなく眺望もないので、部屋はサウナのため、温泉は大浴場で、と分けて考える宿です。来宮駅からの無料送迎（要予約）があるので、車なしでも組み立てられます。</p>
<h2>高層階: ISHINOYA 熱海</h2>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>は全室に温泉が引かれた高層階の宿で、サウナ付きの客室タイプが用意されています。梅園町の風雅とは逆に、こちらは眺望と部屋の温泉が前面に出るタイプです。サウナ付きのタイプは数が限られるので、プラン名で部屋タイプが確約されるかどうかを先に確認してください。</p>
<h2>ヴィラ型: The Moon and Sun 熱海</h2>
<p><a href="../hotel/moon-and-sun-atami.html">The Moon and Sun 熱海</a>は全4ヴィラにフィンランド式プライベートサウナがある一棟型で、一部ヴィラには冷水バスもあります。ホテルの大浴場や食事の仕組みではなく、棟の中で滞在が完結する形です。人数がまとまる旅や、チェックイン後の移動を減らしたい日はこちら側になります。</p>
<h2>選び方: 部屋タイプの確約が先、日程は後</h2>
<ul class="check">
<li>3軒とも、サウナは全室ではなく一部の客室・棟だけです。「部屋タイプおまかせ」のプランでは外れる場合があります。</li>
<li>ロウリュとはっきり公式に書いてあるのは熱海風雅。水の冷たさまで求めるなら、冷水バスのあるMoon and Sunの一部ヴィラが候補です。</li>
<li>部屋で温泉にも入りたいならISHINOYA 熱海かMoon and Sun。熱海風雅の半露天風呂は温泉ではありません。</li>
<li>熱海海上花火大会の日は、サウナ付きの部屋から先に埋まります。日程が花火に重なる場合は部屋タイプから押さえてください。</li>
</ul>
<p>伊豆方面まで広げると<a href="../hotel/il-azzurri.html">Il Azzurri（西伊豆）</a>のようにサウナ付き客室を増やした宿もあります。中部全体の一覧は<a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a>へ。近くの温泉地同士の違いは<a href="hakone-yugawara-sauna-rooms.html">箱根・湯河原の記事</a>も参考にどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">熱海で客室サウナ付きの宿を選ぶ — 高層階型、2室限定、ヴィラ型</a></h3><p>エリア深掘り。熱海市内の掲載3軒だけを、ロウリュの可否と部屋の温泉の有無で比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/awaji-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0; s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
