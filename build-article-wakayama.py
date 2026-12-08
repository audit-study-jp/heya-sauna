#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='wakayama-sauna-rooms'
TITLE='和歌山で客室サウナ付きの宿を選ぶ｜白浜3軒・和歌山市1軒、海と里山の一棟貸し'
DESC='和歌山県内の客室サウナ掲載4軒（白浜のクリスタルヴィラ3施設と、和歌山市・四季の郷公園のかなたのさと）を公式確認できた事実だけで比べます。全棟サウナ完備、サウナ付き棟を選べる12棟のヴィラ群、白良浜のそばの全棟貸し切り、里山のサウナ付ヴィラ10棟。県内4軒はすべて一棟貸しです。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"和歌山で客室サウナ付きの宿を選ぶ — 白浜3軒・和歌山市1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"和歌山で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>和歌山で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。関西地方全体の全軒は<a href="../area/kansai.html">関西地方の宿一覧</a>にあります。</p>
<p class="lead">和歌山県内で客室サウナを確認できた掲載は<strong>4軒</strong>で、白浜町に3軒、和歌山市に1軒。4軒とも一棟貸しのヴィラです。チェックインしたら扉の向こうは自分たちだけ。白浜では海と温泉、和歌山市では里山の公園と、熱のそばにある景色が違います。なお4軒とも、水風呂とロウリュの可否は公式で明記を確認できていないため、この記事でも確認中として書きます。</p>
<h2>白浜の3軒: 同じ系列、違う選び方</h2>
<p><a href="../hotel/crystal-villa-shirahama-parkside.html">クリスタルヴィラ白浜パークサイド</a>（白浜町堅田）は、全5棟（A〜E棟）すべてにプライベートプール、ジャグジー、天然温泉、サウナが備わると運営会社の公式発表にあります。サウナではロウリュウ体験もできると明記された、県内で唯一ロウリュに触れた1軒です。各棟の定員は12名。棟を選ぶときにサウナの有無で迷わない、全棟完備の分かりやすさがこの施設の形です。着いて荷物を置いたら、棟の中で温泉とサウナを行き来する。外に出る用事がない滞在になります。</p>
<p><a href="../hotel/crystal-villa-shirahama.html">クリスタルヴィラ白浜</a>（白浜町堅田）は全12棟のヴィラ群で、対象は公式の客室一覧で「サウナ付き」と絞り込めるa・b・c・h・i・k・mの7棟だけです。各棟に露天風呂、ジャグジー、プールが併設されています。a棟の定員は10名。12棟すべてが対象ではないので、予約では棟名まで確認してください。棟ごとに仕様が違う分、人数と使い方に合わせて選べる幅があります。</p>
<p><a href="../hotel/crystal-villa-shirarahama.html">クリスタルヴィラ白良浜ビーチ</a>（白浜町）は、白良浜のビーチに寄った側の施設です。全5棟（A〜E棟）が1棟貸し切りで、プール、露天温泉、サウナ、ジャグジーを備えると運営発表にあります。A〜C棟の定員は14名。昼は白良浜で泳いで、夕方に棟へ戻り、露天温泉とサウナで温まり直す。海のそばの3軒の中では、浜からの近さで選ぶ1軒です。</p>
<h2>和歌山市の1軒: 里山の公園の中の10棟</h2>
<p><a href="../hotel/kanatanosato-wakayama.html">かなたのさと</a>（和歌山市矢田・四季の郷公園内）は、全20棟のうち10棟がプライベートサウナ付きヴィラです。公式トップに「すべての棟に専用の個室サウナをご用意」とあり、定員は1〜6名。白浜の3軒が大人数の一棟貸しなのに対して、こちらは少人数で里山に泊まる形です。公園の中の宿なので、朝は園内を歩いてから、棟のサウナで温まることもできます。和歌山市内から出かけられる距離で、遠出にしない週末にも向きます。</p>
<h2>選び方: 人数と、海か里山か</h2>
<ul class="check">
<li>棟選びで迷いたくないならクリスタルヴィラ白浜パークサイド（白浜）。全5棟サウナ完備で、ロウリュウ体験の明記もあります。</li>
<li>棟の仕様を比べて選びたいならクリスタルヴィラ白浜（白浜）。対象はサウナ付き7棟のみ、予約時に棟名の確認を。</li>
<li>白良浜のそばで過ごしたいならクリスタルヴィラ白良浜ビーチ（白浜）。全5棟貸し切り、定員は最大14名です。</li>
<li>少人数で静かな側がいいなら、かなたのさと（和歌山市）。四季の郷公園の中、定員1〜6名のサウナ付きヴィラ10棟です。</li>
</ul>
<p>和歌山県内の一覧は<a href="../area/kansai/wakayama.html">和歌山県の宿一覧</a>、関西地方全体は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="shiga-sauna-rooms.html">滋賀で客室サウナ付きの宿を選ぶ</a>、<a href="hyogo-sauna-rooms.html">兵庫で客室サウナ付きの宿を選ぶ</a>、関西地方をまとめた<a href="kansai-sauna-rooms.html">関西地方で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">和歌山で客室サウナ付きの宿を選ぶ — 白浜3軒・和歌山市1軒、海と里山の一棟貸し</a></h3><p>エリア深掘り。和歌山県内の掲載4軒を比べました。全棟サウナ完備のパークサイド、サウナ付き棟を選べる12棟のクリスタルヴィラ白浜、白良浜のそばの全棟貸し切り、里山の公園の中のサウナ付ヴィラ10棟まで、すべて一棟貸しの4軒です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/fukushima-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
