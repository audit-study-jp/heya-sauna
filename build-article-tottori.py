#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='tottori-sauna-rooms'
TITLE='鳥取で客室サウナ付きの宿を選ぶ｜浦富海岸の一棟貸しと皆生温泉の完全貸切'
DESC='鳥取県内のサウナ掲載2軒（岩美町・浦富海岸前の一棟貸しINDIGO GEO HOUSE #DS1＝海見えプライベートサウナ、米子市・皆生温泉のおーゆホテル＝サウナ・温泉・水風呂・外気浴まで完全貸切の90分制）を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"鳥取で客室サウナ付きの宿を選ぶ — 浦富海岸の一棟貸しと皆生温泉の完全貸切","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"鳥取で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 鳥取で客室サウナ付きの宿を選ぶ</p>
<h1>鳥取で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中国地方全体の全軒は<a href="../area/chugoku.html">中国地方の宿一覧</a>にあります。</p>
<p class="lead">鳥取県内の掲載は<strong>2軒</strong>です。県東部・浦富海岸の目の前で泊まる一棟貸しと、県西部・皆生温泉で温泉ごと貸し切る90分。県を横断する2軒で、使い方も旅の組み立てもまったく違います。</p>
<h2>岩美町で: INDIGO GEO HOUSE #DS1は浦富海岸前の海見えサウナ</h2>
<p><a href="../hotel/indigo-geo-house.html">INDIGO GEO HOUSE #DS1</a>は、浦富海岸の目の前に立つ一棟貸しです。運営者の公式予約ページに、オーシャンビューのプライベートサウナが見出しとして明記されています。棟に着いて荷物を置いたら、目の前の海を見ながら熱に入る時間が始まります。定員は最大5名。水風呂・ロウリュ・外気浴については、#DS1の公式明記を確認できていないため、この記事でも確認中として扱います。対象は棟番号「#DS1」だけです。同シリーズの別棟は公式本体の確認が取れていないため対象外で、予約の際は棟番号まで照らしてください。冬の日本海を見に行く旅の拠点にもなる立地です。</p>
<h2>皆生温泉で: おーゆホテルは温泉・水風呂・外気浴まで完全貸切の90分</h2>
<p><a href="../hotel/oyu-kaike.html">おーゆホテル</a>のサウナは客室ではなく、館内の貸切風呂に付くプライベートサウナです。「サウナ、温泉、水風呂、外気浴まで、すべてを完全貸切」と公式が掲げる90分制で、サウナは鳥取県産の智頭杉と県内採取のレッドシリカを使い、セルフロウリュができます。水風呂はかけ流し、飲み物の持ち込みも可能と案内されています。貸切風呂の料金は大人2名6,500円〜と公式表示がありますが、これは貸切利用料で、宿泊料は別です。皆生温泉に泊まって、夕食前か朝のどちらかで90分を押さえる使い方が自然です。客室サウナではない点だけ、予約前に押さえてください。</p>
<h2>選び方: 海の前で泊まるか、温泉地で90分貸し切るか</h2>
<ul class="check">
<li>浦富海岸の前で一棟を押さえて、海を見ながら入りたいなら INDIGO GEO HOUSE #DS1。対象は#DS1のみ、水風呂等は公式確認中です。</li>
<li>皆生温泉の宿泊とセットで、温泉まで含めて貸し切りたいなら おーゆホテル。サウナは客室ではなく貸切風呂型です。</li>
<li>おーゆの6,500円〜は貸切風呂の利用料です。宿泊の総額は日程を入れて予約画面で確認してください。</li>
</ul>
<p>鳥取県内の一覧は<a href="../area/chugoku/tottori.html">鳥取県の宿一覧</a>、中国地方全体は<a href="../area/chugoku.html">中国地方の宿一覧</a>へ。隣県は<a href="shimane-sauna-rooms.html">島根で客室サウナ付きの宿を選ぶ</a>、岡山側は<a href="okayama-sauna-rooms.html">岡山で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">鳥取で客室サウナ付きの宿を選ぶ — 浦富海岸の一棟貸しと皆生温泉の完全貸切</a></h3><p>エリア深掘り。鳥取県内の掲載2軒を比べました。浦富海岸前の海見えサウナがある一棟貸しINDIGO GEO HOUSE #DS1と、皆生温泉で温泉まで完全貸切のおーゆホテルです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/saitama-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
