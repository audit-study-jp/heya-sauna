#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='fukui-sauna-rooms'
TITLE='福井で客室サウナ付きの宿を選ぶ｜最上階貸切スイートとあわら温泉の新客室'
DESC='福井県内のサウナ掲載2軒（福井市の最上階貸切216㎡「Sauna Suite」がある足羽川リトアート asunowa、あわら温泉の老舗グランディア芳泉の新客室「瑠璃」＝客室内ロウリュサウナ＋水風呂）を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"福井で客室サウナ付きの宿を選ぶ — 最上階貸切スイートとあわら温泉の新客室","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"福井で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 福井で客室サウナ付きの宿を選ぶ</p>
<h1>福井で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中部地方全体の全軒は<a href="../area/chubu.html">中部地方の宿一覧</a>にあります。</p>
<p class="lead">福井県内の掲載は<strong>2軒</strong>です。福井市で最上階を丸ごと貸し切る216㎡のスイートと、あわら温泉の老舗旅館が2025年12月に開けたばかりの新客室。人数の多い貸切か、2人で部屋の中で熱と水を往復するか——使い方がはっきり分かれる2軒です。</p>
<h2>福井市で: 足羽川リトアート asunowaの「Sauna Suite」は最上階貸切216㎡</h2>
<p><a href="../hotel/asunowa-fukui.html">足羽川リトアート asunowa</a>は、公式サイト自体が「福井の貸切サウナ付ホテル」を掲げる宿です。サウナが付くのは最上階貸切のプライベートスイート「Sauna Suite」だけで、216㎡・最大10名。メインエリアの浴室にサウナがあります。着いて扉を閉めれば、あとはフロアごと自分たちの時間で、浴室のサウナへ好きな間隔で入りに行けます。セルフロウリュの可否と水風呂の有無は公式表記がなく確認できていないので、そこを重視する人は予約前に宿へ聞いてください。対象はこの1タイプだけなので、予約画面では客室名「Sauna Suite」を選ぶことが前提です。</p>
<h2>あわら温泉で: グランディア芳泉「瑠璃」はロウリュと水風呂が部屋の中</h2>
<p><a href="../hotel/housen-ruri.html">グランディア芳泉「瑠璃」</a>は、あわら温泉の老舗旅館グランディア芳泉が2025年12月1日に開けた新客室で、11階の2室だけです。客室内にロウリュサウナと水風呂を備えると運営発表にあり、部屋の中で熱に入って、すぐ水風呂へ移る一巡が閉じます。料金の目安は41,800円／名（1泊2食・2名利用時、運営発表）です。外気浴スペースの公式明記は確認できていないため、この記事でも「確認中」として扱います。老舗旅館の食事と接客の上に客室サウナが乗る形なので、サウナ目的でない同行者とも泊まりやすい構成です。</p>
<h2>選び方: 大人数の貸切か、温泉旅館の新客室か</h2>
<ul class="check">
<li>最大10名でフロアごと貸し切り、浴室のサウナを囲みたいなら asunowa の Sauna Suite。ロウリュと水風呂は公式未確認です。</li>
<li>2人で泊まり、ロウリュと水風呂まで部屋で完結させたいならグランディア芳泉「瑠璃」。対象は2室のみです。</li>
<li>「瑠璃」の41,800円／名は運営発表の目安です。asunowa は公式の静的料金を確認できていません。どちらも日程を入れて予約画面で総額を見てください。</li>
</ul>
<p>福井県内の一覧は<a href="../area/chubu/fukui.html">福井県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の宿一覧</a>へ。近県は<a href="toyama-sauna-rooms.html">富山で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">福井で客室サウナ付きの宿を選ぶ — 最上階貸切スイートとあわら温泉の新客室</a></h3><p>エリア深掘り。福井県内の掲載2軒を比べました。最上階貸切216㎡のSauna Suiteがあるasunowaと、あわら温泉の老舗の新客室「瑠璃」（ロウリュ＋水風呂）です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/toyama-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
