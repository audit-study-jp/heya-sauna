#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='nara-sauna-rooms'
TITLE='奈良で客室サウナ付きの宿を選ぶ｜奈良市3軒・山添村1軒'
DESC='奈良県内のサウナ掲載4軒（JR奈良駅徒歩5分のロウリュサウナ付きスイートHOTEL MAI SAKURA MIYABI.、駅徒歩7分の一棟貸し えにし 奈良三条、ならまちの今昔荘 -蒸風呂邸-、山添村の薪サウナ ume, yamazoe）を公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"奈良で客室サウナ付きの宿を選ぶ — 奈良市3軒・山添村1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"奈良で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 奈良で客室サウナ付きの宿を選ぶ</p>
<h1>奈良で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。関西地方全体の全軒は<a href="../area/kansai.html">関西地方の宿一覧</a>にあります。</p>
<p class="lead">奈良県内の掲載は<strong>4軒</strong>で、奈良市に3軒、山添村に1軒。奈良市の3軒はどれもJR奈良駅から歩ける範囲にありますが、形はばらばらです。ホテルの最上位スイートに付くロウリュサウナ、1階にサウナと壺型水風呂を置いた一棟貸し、ならまちの町家一棟に付く完全貸切の個室サウナ。山添村の1軒は客室付きではなく、屋外の薪サウナを時間枠で貸し切る形です。先に形の違いから書きます。</p>
<h2>駅近のホテルで: ロウリュできるスイート</h2>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良市三条本町）は、JR奈良駅から徒歩5分、2026年8月に開業したホテルです。サウナが付くのはロイヤルキングスイートなどのサウナスイートで、145㎡超のロイヤルキングスイートには露天風呂・ロウリュサウナ・水風呂・岩盤浴まで入ります。夜、ロウリュで蒸気を立てて水風呂に沈み、岩盤浴で横になるまでが一部屋の中で完結します。全42室に人工ラドン温泉があるので、サウナのない部屋に泊まる同行者とも組み合わせやすい形です。対象はスイート限定なので、予約画面では客室名を必ず確認してください。</p>
<h2>大人数で1棟借りるなら: サウナの先に壺型水風呂と檜風呂</h2>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（奈良市三条町）は、最大14名・寝室4室の一棟貸しで、JR奈良駅から徒歩7分です。運営会社の公式発表では、木のプライベートサウナを出た先に壺型の水風呂と檜風呂を並べた配置で、熱・冷・湯の移動が短く済みます。料金は40,000円からと公式発表に出ているので、人数で割る計算が先に立つ宿です。セルフロウリュの明記は公式発表で確認できなかったため、ロウリュ目的の人は予約時に聞いてください。</p>
<h2>ならまちの町家で: 庭を見ながらととのう一棟貸し</h2>
<p><a href="../hotel/konjakuso-nara.html">今昔荘 奈良 ならまち -蒸風呂邸-</a>（奈良市福智院町）は、最大16名・4寝室の一棟貸しです。運営発表に「完全貸切の個室サウナと半露天風呂」、そして「水風呂で冷ました後、日本庭園を望みながらととのう」という動線が明記されています。蒸し上がって水風呂に入り、庭の見える場所で座る——ならまちの町家の庭が、そのまま休憩場所になっています。セルフロウリュの明記は確認できていません。大阪・通天閣の今昔荘とは別施設なので、予約先を取り違えないようにしてください。</p>
<h2>山添村で: 薪の屋外サウナを時間枠で貸し切る</h2>
<p><a href="../hotel/ume-yamazoe.html">ume, yamazoe</a>（山辺郡山添村片平）は、1日3組限定の小さな宿です。ここは客室にサウナが付く形ではなく、屋外の薪のフィンランド式サウナを、宿泊者が4つの時間枠から選んでグループ貸切で使う形です。1枠目は宿泊料金に含まれ、2枠目は6,600円（税込）。朝の枠（7:00〜と9:00〜）があるので、薪の火で温まって水風呂に入り、屋上デッキで村の朝の空気を吸う、という始まり方ができます。「部屋にサウナ」が条件の人は、ここは形が違う宿として読んでください。</p>
<h2>選び方: 部屋で完結か、棟で借りるか、枠で借りるか</h2>
<ul class="check">
<li>ホテルの部屋の中でロウリュから岩盤浴まで済ませたいならHOTEL MAI SAKURA MIYABI.のサウナスイート。対象客室は限定されます。</li>
<li>大人数で1棟借りて、金額を先に読みたいならえにし 奈良三条。公式発表で40,000円からです。</li>
<li>町家の庭と一棟の静けさが目的なら今昔荘 ならまち -蒸風呂邸-。ロウリュの明記は未確認です。</li>
<li>薪サウナそのものと朝の枠が目的ならume, yamazoe。客室付きではなく時間枠の貸切です。</li>
</ul>
<p>奈良県内の一覧は<a href="../area/kansai/nara.html">奈良県の宿一覧</a>、関西地方全体は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="kyoto-sauna-rooms.html">京都で客室サウナ付きの宿を選ぶ</a>、<a href="osaka-sauna-rooms.html">大阪で客室サウナ付きの宿を選ぶ</a>、<a href="shiga-sauna-rooms.html">滋賀で客室サウナ付きの宿を選ぶ</a>、<a href="hyogo-sauna-rooms.html">兵庫で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">奈良で客室サウナ付きの宿を選ぶ — 奈良市3軒・山添村1軒</a></h3><p>エリア深掘り。奈良県内の掲載4軒を比べました。ロウリュサウナ付きスイートのHOTEL MAI SAKURA MIYABI.、壺型水風呂のある一棟貸し えにし 奈良三条、ならまちの今昔荘 -蒸風呂邸-、薪サウナを時間枠で貸し切るume, yamazoeです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/okayama-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
