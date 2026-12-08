#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='aomori-akita-sauna-rooms'
TITLE='青森・秋田で客室サウナ付きの宿を選ぶ｜深浦の蔵サウナと横手の蔵の宿、北東北地方の1日1組2軒'
DESC='青森県と秋田県の掲載は各1軒。深浦町の桜楽 Moana（日本海を望む1日1組の貸切宿・蔵サウナ・最大8名）と、横手市十文字町のMUSIRO STAY＆SAUNA（蔵を改修した1日1組の一棟貸切・定員4名）を、公式確認できた事実だけで紹介します。どちらも蔵のサウナで、どちらも1日1組です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"青森・秋田で客室サウナ付きの宿を選ぶ — 深浦の蔵サウナと横手の蔵の宿","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"青森・秋田で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 青森・秋田で客室サウナ付きの宿を選ぶ</p>
<h1>青森・秋田で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。東北地方全体の全軒は<a href="../area/tohoku.html">東北地方の宿一覧</a>にあります。</p>
<p class="lead">青森県と秋田県の掲載は<strong>各1軒</strong>です。どちらも1日1組の一棟貸しで、サウナはどちらも蔵の中。片方は日本海に面した深浦の宿、もう片方は雪の町の横手の宿です。県ごとに1軒しかないからこそ、2軒を並べて書きます。</p>
<h2>深浦で: 桜楽 Moanaは日本海を望む貸切宿の蔵サウナ</h2>
<p><a href="../hotel/sakura-moana.html">桜楽 Moana</a>は、2025年4月に青森県深浦町にオープンした1日1組限定の貸切宿です。サウナは宿の蔵にあり、浴室は蔵サウナから直接アクセスできる1階にあります。夕日が沈む日本海を眺めてから蔵の扉を開け、熱に入って、すぐ隣の浴室の湯へ。その往復に、ほかの宿泊客はいません。寝室は3室（ベッドタイプの2人部屋／布団タイプの3人部屋／二段ベッドの部屋）で最大8名まで泊まれるため、二人旅でも家族やグループの滞在でも受け止めます。JR五能線「十二湖駅」から車で約3分、十二湖・青池と不老ふ死温泉へはどちらも車で約10分です。ロウリュの可否と水風呂の有無は公式サイトで明記を確認できていないため、この記事でも確認中として扱います。チェックイン15:00／チェックアウト10:00です。</p>
<h2>横手で: MUSIRO STAY＆SAUNAは蔵を改修した宿そのもの</h2>
<p><a href="../hotel/musiro-yokote.html">MUSIRO STAY＆SAUNA</a>は、秋田県横手市十文字町で蔵を改修した1日1組の一棟貸切宿です。深浦の宿が「宿の中に蔵サウナがある」のに対して、こちらは蔵そのものが宿になっています。土蔵の厚い壁に囲まれたプライベートサウナで熱を浴び、蔵の静けさの中で休む。定員は4名です。料金は公式予約で24,000円〜／名（2名利用時は35,000円〜）と確認できています。水風呂・ロウリュ・外気浴の仕様は、公式で明記を確認できていないため確認中のまま。横手は雪と蔵の町で、冬に蔵の熱へ入る場面は、この宿がいちばん映える使い方だと思います。</p>
<h2>選び方: 海の夕日か、雪の町の蔵か</h2>
<ul class="check">
<li>日本海の夕日と、十二湖・白神山地方面の観光を組み合わせたいなら桜楽 Moana。最大8名まで泊まれます。</li>
<li>蔵という建物そのものに泊まり、料金の目安まで先に押さえたいなら MUSIRO STAY＆SAUNA。定員は4名です。</li>
<li>どちらもロウリュ・水風呂は公式確認中です。サウナの仕様を重視する場合は、予約前に各宿の公式サイトで確認してください。</li>
</ul>
<p>県別の一覧は<a href="../area/tohoku/aomori.html">青森県の宿一覧</a>と<a href="../area/tohoku/akita.html">秋田県の宿一覧</a>、東北地方全体は<a href="../area/tohoku.html">東北地方の宿一覧</a>へ。隣県は<a href="iwate-sauna-rooms.html">岩手で客室サウナ付きの宿を選ぶ</a>、東北地方全体の俯瞰は<a href="hokkaido-tohoku-sauna-rooms.html">北海道地方・東北地方で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">青森・秋田で客室サウナ付きの宿を選ぶ — 深浦の蔵サウナと横手の蔵の宿</a></h3><p>エリア深掘り。青森・秋田は掲載各1軒、どちらも1日1組の蔵のサウナです。日本海を望む深浦の桜楽 Moanaと、蔵を改修した横手のMUSIRO STAY＆SAUNAを比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/tottori-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
