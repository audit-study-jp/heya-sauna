#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='okayama-sauna-rooms'
TITLE='岡山で客室サウナ付きの宿を選ぶ｜岡山市1軒・真庭2軒・美作1軒'
DESC='岡山県内のサウナ掲載4軒（岡山市の泊まれる個室サウナTHE DD SAUNA、湯原温泉 八景の貸切個室サウナ、蒜山の一棟貸しSEPIA、美作の古民家JP HOUSE obusa）を公式確認できた事実だけで比べます。客室そのものがサウナ室の宿、温泉旅館の貸切枠、棟専用バレルの一棟貸し、ヒノキの卵型サウナの古民家。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"岡山で客室サウナ付きの宿を選ぶ — 岡山市1軒・真庭2軒・美作1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"岡山で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 岡山で客室サウナ付きの宿を選ぶ</p>
<h1>岡山で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中国地方全体の全軒は<a href="../area/chugoku.html">中国地方の宿一覧</a>にあります。</p>
<p class="lead">岡山県内の掲載は<strong>4軒</strong>で、形が1軒ずつ違います。岡山市内では客室そのものがサウナ室、湯原温泉では旅館の3階に貸切の個室サウナ、蒜山では棟専用のバレルサウナがある一棟貸し、美作では築150年の古民家にヒノキの卵型サウナ。県北の温泉地と県南の市街地に分かれているので、旅の組み立て方から書きます。</p>
<h2>岡山市内で: 客室そのものがサウナ室の宿</h2>
<p><a href="../hotel/dd-sauna-okayama.html">THE DD SAUNA</a>（岡山市北区中山下）は、ホテルではなく「泊まれる完全個室サウナ」です。全5室が個室サウナ室でそのまま眠れて、各室に水風呂と外気浴スペース、漢方薬草水のセルフロウリュがあります。夜、薬草水をストーンにかけて蒸気を立て、水風呂に沈んで、同じ部屋のベッドに倒れ込む。移動がゼロという点では、県内どころか掲載全体でも一番割り切った形です。価格は3,000円〜40,000円と運営発表に出ていますが、幅が広いので日程ごとの金額は公式で確認してください。この宿のagoda予約リンクは準備中です。</p>
<h2>湯原温泉で: 旅館の3階にある貸切個室サウナ</h2>
<p><a href="../hotel/hakkei-yubara.html">湯原温泉 八景</a>（真庭市・湯原温泉）の対象は客室ではなく、3Fの1室を改装した完全予約制の貸切個室サウナ「風の湯」です。80分制・最大4名・中学生以上で、料金は宿泊者3,300円／日帰り5,500円（公式表示）。先に条件を書くと、セルフロウリュ・水風呂・外気浴の公式明記は確認できていません。温泉旅館に泊まって、決めた時間に3階へ上がって貸切で汗をかく使い方で、部屋にサウナが付く形とは別物として選んでください。</p>
<h2>蒜山で一棟借りるなら: 棟専用バレルと屋外ジャグジー</h2>
<p><a href="../hotel/sepia-hiruzen.html">SEPIA</a>（真庭市蒜山中福田）は、一棟貸しのコテージに棟専用のバレルサウナと屋外ジャグジー、外気浴スペースが付きます。料金は公式料金表で平日1棟54,000円〜、2名様特別プランは39,400円〜と、棟単位の金額が先に読める形です。蒜山高原の外気は夜になるとよく冷えるので、バレルで温まってデッキに出る落差がそのままこの宿の時間になります。水風呂の独立槽の公式明記はなく、屋外ジャグジーが熱と冷の受け皿です。ロウリュの明記も確認中としています。この宿のagoda予約リンクは準備中です。</p>
<h2>美作の古民家で: ヒノキの卵型サウナ</h2>
<p><a href="../hotel/jp-house-obusa.html">JP HOUSE obusa</a>（美作市小房）は、築150年の古民家の一棟貸しです。棟専用のサウナはヒノキ製の「卵型サウナ」で、丸い形がこの家の顔になっています。古い梁のある母屋で過ごして、熱くなったら卵型の小さな室に入る。設備の数字より先に、この絵が浮かぶ宿です。ただし水風呂・外気浴・ロウリュの公式明記はいずれも確認できていません。水の設備で選びたい人は、ここは情報が出そろってから判断してください。この宿のagoda予約リンクは準備中です。</p>
<h2>選び方: 市街地で寝るか、温泉地で借りるか</h2>
<ul class="check">
<li>岡山駅方面の予定と一緒に、部屋の中で全部済ませたいならTHE DD SAUNA。客室＝サウナ室の形です。</li>
<li>温泉旅館の滞在に貸切サウナの枠を足したいなら八景「風の湯」。客室付きではなく館内の貸切施設で、80分制です。</li>
<li>グループで棟ごとに借りて、金額を先に読みたいならSEPIA。公式料金表で平日1棟54,000円〜です。</li>
<li>古民家の雰囲気が目的の中心ならJP HOUSE obusa。水風呂などの明記は未確認です。</li>
</ul>
<p>岡山県内の一覧は<a href="../area/chugoku/okayama.html">岡山県の宿一覧</a>、中国地方全体は<a href="../area/chugoku.html">中国地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="hiroshima-sauna-rooms.html">広島で客室サウナ付きの宿を選ぶ</a>、<a href="shimane-sauna-rooms.html">島根で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">岡山で客室サウナ付きの宿を選ぶ — 岡山市1軒・真庭2軒・美作1軒</a></h3><p>エリア深掘り。岡山県内の掲載4軒を比べました。客室そのものがサウナ室のTHE DD SAUNA、湯原温泉 八景の貸切個室サウナ、蒜山の一棟貸しSEPIA、美作の古民家JP HOUSE obusaの卵型サウナです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/mie-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
