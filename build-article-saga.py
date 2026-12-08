#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='saga-sauna-rooms'
TITLE='佐賀で客室サウナ付きの宿を選ぶ｜武雄2軒・嬉野1軒、温泉街で部屋でもととのう'
DESC='佐賀県内の客室サウナ掲載3軒（武雄温泉の御船山楽園ホテルとOND HOTEL、嬉野温泉の嬉野八十八）を公式確認できた事実だけで比べます。滞在中いつでも使える部屋のサウナ、館内サウナも多彩な「ととのう」がテーマのホテル、茶アロマのセルフロウリュまで、温泉街の3軒です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"佐賀で客室サウナ付きの宿を選ぶ — 武雄2軒・嬉野1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"佐賀で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>佐賀で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。九州地方全体の全軒は<a href="../area/kyushu.html">九州地方の宿一覧</a>にあります。</p>
<p class="lead">佐賀県内で客室サウナを確認できた掲載は<strong>3軒</strong>で、武雄温泉に2軒、嬉野温泉に1軒。どちらも古くからの温泉街です。大浴場の湯で温まるのが前提の土地で、部屋の中にもう一つの熱がある。その二重構造が佐賀の3軒に共通しています。</p>
<h2>武雄温泉の2軒: 庭園の老舗と、ととのうがテーマのホテル</h2>
<p><a href="../hotel/mifuneyama-rakuen.html">御船山楽園ホテル</a>（武雄市）は、対象が本館のサウナルーム客室です。公式FAQには、その客室のサウナは滞在中いつでも利用できると書かれています。朝食の前に一巡、夜に大浴場「らかんの湯」の名物サウナへ行き、部屋に戻ってからもう一巡。時間に縛られない使い方ができるのは、FAQに「いつでも」と明記されたこの部屋だけです。サウナ付新客室205・206は定員2名で、部屋付きのプライベートサウナと水風呂があります。価格は公式FAQの施設全体の目安で約20,000〜50,000円／泊です。</p>
<p><a href="../hotel/ond-hotel.html">OND HOTEL</a>（武雄市）は「ととのう」をテーマにしたホテルで、公式サイトの客室案内に「サウナや水風呂を備えた特別な客室」が明記されています。部屋の中でサウナから水風呂まで一巡できる構成です。館内にも薪サウナ、セルフロウリュ、スチームサウナ、プライベートサウナがあり、部屋の熱と館内の熱を行き来できます。室内サウナ付き客室の定員は2〜4名です。</p>
<h2>嬉野温泉の1軒: お茶の香りで蒸気を作る</h2>
<p><a href="../hotel/ureshino88.html">嬉野八十八</a>（嬉野市）の対象は別邸ラグジュアリースイートです。公式に、茶のアロマでセルフロウリュができるプライベートサウナと水風呂、庭での外気浴が明記されています。嬉野はお茶の産地で、その土地の香りをロウリュの蒸気に使う。熱のあとは庭に出て、緑の中で体を冷まします。定員は4名。価格は離れ棟全体の運営発表で81,900円〜／名、対象スイート単体の価格は未確認です。このページからはagodaの予約リンクがまだないため、予約は公式サイトで確認してください。</p>
<h2>選び方: 熱の使い方で決める</h2>
<ul class="check">
<li>時間を気にせず部屋のサウナを回したいなら御船山楽園ホテル（武雄）。対象は本館のサウナルーム客室だけです。</li>
<li>館内のサウナの種類まで楽しみたいならOND HOTEL（武雄）。客室タイプ別の広さ・定員は公式で確認中です。</li>
<li>お茶の香りと庭の外気浴なら嬉野八十八（嬉野）。離れ棟の価格表示である点は予約前に確認を。</li>
</ul>
<p>佐賀県内の一覧は<a href="../area/kyushu/saga.html">佐賀県の宿一覧</a>、九州地方全体は<a href="../area/kyushu.html">九州地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="fukuoka-sauna-rooms.html">福岡で客室サウナ付きの宿を選ぶ</a>、<a href="oita-sauna-rooms.html">大分で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">佐賀で客室サウナ付きの宿を選ぶ — 武雄2軒・嬉野1軒、温泉街で部屋でもととのう</a></h3><p>エリア深掘り。佐賀県内の掲載3軒を比べました。滞在中いつでも使える部屋のサウナがある御船山楽園、館内サウナも多彩なOND HOTEL、茶アロマのセルフロウリュの嬉野八十八まで、温泉街の二重構造で書き分けています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/gifu-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
