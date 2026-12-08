#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='aichi-sauna-rooms'
TITLE='愛知で客室サウナ付きの宿を選ぶ｜名古屋2軒・弥富1軒'
DESC='愛知県内の客室サウナ掲載3軒（名古屋・錦のBASE LAYER HOTEL NAGOYA NISHIKI、南区のHOTEL HOQA 花色の湯、弥富のHOTEL NUQU）を公式確認できた事実だけで比べます。客室＋貸切の二層構成の大規模ホテル、個室露天風呂と岩盤浴まで部屋で揃うおこもり宿、バレルサウナとととのいシャワーのスイート。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"愛知で客室サウナ付きの宿を選ぶ — 名古屋2軒・弥富1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"愛知で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>愛知で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中部地方全体の全軒は<a href="../area/chubu.html">中部地方の宿一覧</a>にあります。</p>
<p class="lead">愛知県内で客室サウナを確認できた掲載は<strong>3軒</strong>。名古屋市内に2軒、弥富市に1軒です。2025年開業の大規模ホテル、部屋の外に出ないおこもり型の小宿、郊外のバレルサウナスイートと、同じ「名古屋でサウナ」でも中身が違います。3軒を「ホテルの規模で選ぶか、部屋の完結度で選ぶか、熱の形で選ぶか」で書き分けます。</p>
<h2>名古屋・錦: 客室サウナと貸切サウナの二層構成</h2>
<p><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（名古屋市・錦）は、2025年7月開業・全186室のホテルです。客室でセルフロウリュができるサウナ付き客室（サウナキングルーム等）に加えて、宿泊者専用の予約制プライベートサウナがあり、貸切側はサウナ室90℃／水風呂13℃、ボタン式ロウリュ、利用は7:00〜00:30まで。夜、部屋でひと汗かいて、翌朝は貸切で水風呂13℃まで使う、という二段構えができるのは県内ではここだけです。サウナキングは定員2名、サウナツインは定員4名。先に書いておくと、客室側の水風呂の公式記載は確認できていません。水風呂は貸切側で使う前提で考えてください。</p>
<h2>名古屋市南区: サウナも露天風呂も岩盤浴も、部屋の中</h2>
<p><a href="../hotel/hotel-hoqa.html">HOTEL HOQA 花色の湯</a>（名古屋市南区千竃通）は全29室の小規模な宿です。竹炭高温のプライベートサウナはセルフロウリュができ、個室露天風呂、客室ごとに鉱石の違う岩盤浴までが部屋に揃います。食事は部屋まで届ける形で、チェックインしたら外に出ずに滞在が完結する「おこもり」型です。301号室「よめいり」は定員最大2名（大人2名・添い寝6歳以下1名）。料金は公式料金表で15,980円〜／室（税込、月〜木。金曜16,980円、土曜・祝前日19,980円）。agodaには掲載がないため、空室と総額は公式サイトで確認してください。公式サイト自身が日本ガイシホールやバンテリンドーム ナゴヤへの遠征時の宿泊に便利と案内している宿でもあります。</p>
<h2>弥富: バレルサウナと「ととのいシャワー」のスイート</h2>
<p><a href="../hotel/hotel-nuqu.html">HOTEL NUQU</a>（弥富市）のサウナスイート Room101 は定員2名。バレルサウナでロウリュして、熱のあとは水風呂の槽ではなく「ととのいシャワー」で冷やし、リクライニングチェアで外気浴する流れが運営発表に明記されています。名古屋市内の2軒と比べると郊外の静かな立地で、部屋の前で熱→冷→休憩が一巡します。料金は公式料金表でサウナスイート平日（月〜木）15,990円〜（税込、入湯税150円別）。水風呂の深さや水温にこだわる人には向きませんが、バレルの熱とロウリュの蒸気を主役にしたい人には割り切りの効いた1軒です。</p>
<h2>選び方: 規模か、完結度か、熱の形か</h2>
<ul class="check">
<li>客室サウナと水風呂13℃の貸切サウナ、両方を使いたいならBASE LAYER HOTEL NAGOYA NISHIKI。客室側の水風呂は未確認です。</li>
<li>部屋の外に出ずにサウナ・露天風呂・岩盤浴まで済ませたいならHOTEL HOQA 花色の湯。予約は公式サイトからです。</li>
<li>15,000円台から探したいなら、HOQA（15,980円〜／室）とNUQU（15,990円〜）が公式料金表のある2軒です。</li>
<li>バレルサウナの熱が好きで、水はシャワーで十分という人にはHOTEL NUQU。独立した水風呂はありません。</li>
</ul>
<p>愛知県内の一覧は<a href="../area/chubu/aichi.html">愛知県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="gifu-sauna-rooms.html">岐阜で客室サウナ付きの宿を選ぶ</a>、温泉地の熱海・伊豆は<a href="izu-sauna-rooms.html">伊豆で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">愛知で客室サウナ付きの宿を選ぶ — 名古屋2軒・弥富1軒</a></h3><p>エリア深掘り。愛知県内の掲載3軒を比べました。客室サウナと水風呂13℃の貸切サウナを持つBASE LAYER HOTEL NAGOYA NISHIKI、個室露天風呂と岩盤浴まで部屋で揃うHOTEL HOQA 花色の湯、バレルサウナとととのいシャワーのHOTEL NUQUです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/ehime-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
