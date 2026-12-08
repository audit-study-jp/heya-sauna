#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 一棟貸しヴィラのサウナの選び方（テーマローテーション: 入り方・使い方系）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='private-villa-sauna-guide'
TITLE='一棟貸しヴィラのサウナの選び方｜人数・水風呂・ロウリュで見分ける'
DESC='一棟貸しヴィラのサウナは、棟ごとに設備がまったく違います。人数に合う棟の大きさ、水風呂の有無、ロウリュの可否の3点を、掲載施設の公式確認ベースで整理します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"一棟貸しヴィラのサウナの選び方 — 人数・水風呂・ロウリュで見分ける","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"一棟貸しヴィラのサウナの選び方","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>一棟貸しヴィラのサウナの選び方 — 人数・水風呂・ロウリュで見分ける</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<figure class="article-hero"><img src="../assets/hero-sauna.jpg" alt="客室に備えられた木のサウナブースのイラスト"><figcaption>イラストはイメージです（当サイト制作）</figcaption></figure>
<p>ホテルの客室サウナは「付いている部屋を選ぶ」話ですが、一棟貸しヴィラは違います。棟ごとにサウナの形も、水風呂の有無も、入れる人数もばらばらで、同じ施設の中でも棟を間違えると条件が変わります。この記事では、当サイトの掲載施設で公式確認できた範囲から、ヴィラ選びで外さないための3つの見方を整理する。</p>
<p class="lead">見る順番は、①人数（定員とサウナの対象範囲。棟の一部だけが対象の施設もあります）②水風呂（専用の水風呂があるか、プールで兼ねる形か、公式に確認できないか）③ロウリュの可否（公式に「可」と書かれているか）の3つです。写真の印象ではなく、各施設ページのスペック表のこの3行で判断してください。</p>
<h2>見方1：人数は「棟の定員」と「サウナの対象」を別に見る</h2>
<p>大人数で泊まれる棟でも、サウナが付くのは一部の棟だけ、という施設があります。反対に、<a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城（沖縄・南城）</a>のようにA棟からG棟までの全7棟にサウナがあり、4名のD棟から12名のA・E棟まで人数で選べる施設もあります。グループの人数が決まっているなら、まず「その人数の棟にサウナがあるか」から確認するのが順序です。棟の数だけ入り方を選べるのが、この施設のポイントだ。</p>
<p>1組限定のヴィラは、人数よりも「他の組と分け合わない」ことが価値になります。<a href="../hotel/iluvio-motobu.html">ILUVIO Resort Motobu（沖縄・本部）</a>は243㎡の1タイプだけで、サウナもプールもその1組のものです。時間を気にせず、自分たちの間合いで熱と水を往復できます。</p>
<h2>見方2：水風呂は「専用か、兼用か、未確認か」</h2>
<ul class="check">
<li>専用の水風呂あり：ILUVIO Resort Motobuは公式予約ページに「水風呂付サウナ」と明記されています。冷たさを求めるなら、この表記がある施設が確実です（<a href="cold-water-bath-guide.html">水風呂ガイド</a>も参照）。</li>
<li>プール兼用型：プール付きヴィラでは、プールが冷やす役割を兼ねる形が多くあります。クリスタルヴィラ南城はB〜G棟にプライベートプールがありますが、水風呂の公式表記は確認できていません。プールと水風呂は冷たさが違うので、同じものとは考えないでください。</li>
<li>未確認のまま書く理由：公式に書かれていない設備は、このサイトでは「確認中」と正直に残しています。予約の決め手になる場合は、施設へ直接確認するのが確実です。</li>
</ul>
<h2>見方3：ロウリュは「可」の明記があるか</h2>
<p>バレルサウナの写真があっても、ロウリュができるかどうかは別の話です。ILUVIO Resort Motobuは公式予約ページに「自分のペースでロウリュが愉しめる」と明記があり、熱の強さを自分で調整できます。クリスタルヴィラ南城は5棟がバレルサウナですが、ロウリュの可否は公式で確認中です。蒸気で熱を立てたい人は、<a href="loyly-guide.html">ロウリュガイド</a>と合わせて、施設ページの「セルフロウリュ」の行を見てください。</p>
<h2>ヴィラ型で失敗しないための手順</h2>
<ol>
<li>人数を決め、その人数の棟・客室タイプにサウナがあるか確認する</li>
<li>水風呂が専用か、プール兼用か、確認中かをスペック表で見る</li>
<li>ロウリュの可否を確認する（「可」の明記がない施設は確認中として扱う）</li>
<li>エリア全体の比較は<a href="kyushu-okinawa-sauna-rooms.html">九州地方・沖縄で客室サウナ付きの宿を選ぶ</a>、基本の選び方は<a href="how-to-choose-sauna-room.html">サウナ付き客室の選び方</a>で見る</li>
</ol>
<p class="meta">掲載情報は各施設ページ記載の公式確認日時点のものです。最新の仕様と利用ルールは各施設の公式サイトと現地案内でご確認ください。</p>
</main>
"""
open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8').write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
idx=io.open(BASE+'index.html',encoding='utf-8').read()
card='<div class="card rv"><h3><a href="articles/private-villa-sauna-guide.html">一棟貸しヴィラのサウナの選び方 — 人数・水風呂・ロウリュで見分ける</a></h3><p>棟ごとに設備が違うヴィラ型の見分け方を、人数・水風呂・ロウリュの3点で整理しました。新掲載の本部・南城のヴィラからリンクしています。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/hisoca-ikebukuro.html">'
assert anchor in idx
if SLUG not in idx:
    idx=idx.replace(anchor, card+anchor,1)
    io.open(BASE+'index.html','w',encoding='utf-8').write(idx); print('index card added')
sm=io.open(BASE+'sitemap.xml',encoding='utf-8').read()
add=f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n'
if SLUG not in sm:
    sm=sm.replace('</urlset>', add+'</urlset>')
    io.open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm); print('sitemap updated')
