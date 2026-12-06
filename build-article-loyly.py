#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
TITLE='客室サウナのロウリュガイド｜セルフロウリュ可の宿の選び方と、蒸気の立て方'
DESC='客室サウナのロウリュを、方式（セルフ／ボタン式／よもぎパック／薪）で整理。掲載施設の公式確認ベースで、セルフロウリュ可の宿の実例と、部屋で蒸気を立てるときの作法・注意点を解説します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"客室サウナのロウリュガイド — セルフロウリュ可の宿の選び方と、蒸気の立て方","url":"https://saunaoyado.com/articles/loyly-guide.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"客室サウナのロウリュガイド","item":"https://saunaoyado.com/articles/loyly-guide.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/loyly-guide.html"><meta property="og:url" content="https://saunaoyado.com/articles/loyly-guide.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>客室サウナのロウリュガイド — セルフロウリュ可の宿の選び方と、蒸気の立て方</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<figure class="article-hero"><img src="../assets/hero-sauna.jpg" alt="客室に備えられた木のサウナブースのイラスト"><figcaption>イラストはイメージです（当サイト制作）</figcaption></figure>
<p>ロウリュは、熱したサウナストーンに水をかけて蒸気を立てる、フィンランド式サウナの作法です。共用サウナでは係の人が行う施設もありますが、客室サウナの良さは、自分のタイミングで、自分の好みの量だけ蒸気を立てられることにあります。この記事では、当サイトの掲載施設で公式確認できた事実だけを使い、ロウリュの方式の違いと、部屋での蒸気の立て方を整理します。</p>
<h2>先に結論</h2>
<div class="conclusion">ロウリュで選ぶなら、まず施設ページのスペック表で「セルフロウリュ」の行を見てください。「可」と明記がある宿と、確認が取れず「確認中」としている宿があります。方式は大きく、ひしゃくで水をかけるセルフ式、ボタン式、そしてよもぎパックや薪のような、その宿だけの形に分かれます。</div>
<h2>方式1：セルフロウリュ — 自分の間合いで蒸気を立てる</h2>
<p>最も一般的な形です。水の量とタイミングを自分で決められるため、熱の強さをその日の体調に合わせられます。掲載施設では、次の宿でセルフロウリュ可を公式確認しています。</p>
<ul class="check">
<li><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然（長野市）</a>：HARVIA製の客室サウナでセルフロウリュ可。24時間利用できるため、蒸気を立てる時刻も自由です。</li>
<li><a href="../hotel/il-azzurri.html">Il Azzurri（西伊豆）</a>：バレルサウナ付き客室でセルフロウリュ可。丸い樽の中では蒸気の回りが速く、少量の水でも体感が変わります。</li>
<li><a href="../hotel/tsumugi-kawaguchiko.html">天空の温泉ヴィラ紬 河口湖</a>：全5棟のプライベートサウナがロウリュ対応。仕上げに天然温泉の露天風呂へ入れます。</li>
<li><a href="../hotel/ohtaya-toba.html">旅館大田家 HEALING STAY（鳥羽・相差）</a>：プライベートサウナ付き客室7室がフィンランド式でセルフロウリュ可。旅館型では本格派の仕様です。</li>
</ul>
<h2>方式2：その宿だけの形 — よもぎパックと、薪の熱</h2>
<p>水をかける以外の形もあります。ここは施設の個性が一番出るところです。</p>
<ul class="check">
<li>よもぎパックの例：<a href="../hotel/hotel-soboku.html">HOTEL SOBOKU（妙高）</a>のセルフロウリュは、アロマ水ではなくよもぎパックを使います。蒸気に山の香りが乗る、妙高らしい方式です。</li>
<li>薪サウナの例：<a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>はヴィラ専用の薪サウナでセルフロウリュ可。薪ストーブは熱の立ち上がりも余韻も電気式と違い、火の管理ごと体験になります。</li>
<li>ボタン式の例：<a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>はHarvia製のボタン式ロウリュストーブ（運営発表）。水の量を間違えにくく、初めての人に向く方式です。</li>
</ul>
<h2>部屋で蒸気を立てるときの作法</h2>
<ul class="check">
<li>水は少しずつ。ストーン全体に回しかけるようにし、一度に大量にかけないのが基本です。蒸気が強すぎると感じたら、無理をせず室を出てください。</li>
<li>アロマオイル等を持ち込む場合は、施設のルールを先に確認してください。客室設備への使用を禁じている宿もあります。</li>
<li>ロウリュの可否が公式に出ていない宿では、勝手に水をかけないでください。ドライ専用ストーブでは故障の原因になります。当サイトで「確認中」としている宿は、予約時に可否を確かめるのが確実です。</li>
<li>飲酒のあとのロウリュは控えめに。熱と蒸気で体への負担が増えます。</li>
</ul>
<h2>ロウリュで選ぶなら、この順で見る</h2>
<ol>
<li>施設ページのスペック表で「セルフロウリュ」の行を確認する</li>
<li>方式（セルフ／ボタン式／よもぎパック／薪）で好みを絞る</li>
<li>水風呂の仕様も合わせて見る（<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>）</li>
<li>選び方の全体像は<a href="how-to-choose-sauna-room.html">サウナ付き客室の選び方</a>で復習する</li>
</ol>
<p class="meta">掲載情報は各施設ページ記載の公式確認日時点のものです。最新の仕様と利用ルールは各施設の公式サイトと現地案内でご確認ください。</p>
</main>
"""
open(BASE+'articles/loyly-guide.html','w',encoding='utf-8').write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
# index card + sitemap
idx=open(BASE+'index.html',encoding='utf-8').read()
card='<div class="card rv"><h3><a href="articles/loyly-guide.html">客室サウナのロウリュガイド — セルフロウリュ可の宿の選び方と、蒸気の立て方</a></h3><p>特集。セルフ／ボタン式／よもぎパック／薪の4方式を、掲載施設の公式確認できた事実で整理しました。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/cold-water-bath-guide.html">'
assert anchor in idx
idx=idx.replace(anchor, card+anchor,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
sm=sm.replace('</urlset>','<url><loc>https://saunaoyado.com/articles/loyly-guide.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('index+sitemap updated')
