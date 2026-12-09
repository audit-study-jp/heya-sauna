#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""黒川温泉エリアのエリア深掘り記事を追加 (温泉地クラスタ)"""
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]

def make(slug,title,h1,desc,crumb,main_body):
    ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":h1,"url":f"https://saunaoyado.com/articles/{slug}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":crumb,"item":f"https://saunaoyado.com/articles/{slug}.html"}]},ensure_ascii=False)
    head=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
    main=f"""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ {crumb}</p>
<h1>{h1}</h1>
{main_body}
</main>
"""
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(head+HEADER+main+FOOTER)
    print('wrote article',slug)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

BODY="""<p class="meta">熊本県・黒川温泉エリアでサウナ付きの宿は2軒です（2026年12月9日時点）。温泉街の旅館の特別室2室だけに付く形と、全5棟に付くヴィラ型で、熱の作りが対照的です。片方は香りを選べるロウリュと水風呂まで揃い、もう片方はロウリュができない代わりに24時間いつでも熱と天然温泉を往復できます。</p>
<p class="lead">夕方、黒川温泉の湯けむりの立つ路地を抜けて宿に入る。特別室のサウナで選んだフレグランスの蒸気を立て、水風呂で冷まして、外の空気で休む。もう1軒では、夜中に目が覚めても棟のサウナの扉を開けられ、熱のあとは天然温泉で温め直す。同じ温泉地でも、夜の回し方は2軒でまるで違う。</p>
<h2>特別室2室だけの旅館型 — 黒川温泉 旅館 湯本荘</h2>
<p><a href="../hotel/yumotoso-kurokawa.html">黒川温泉 旅館 湯本荘</a>は、サウナ付き特別室「かえで」「さくら」の2室限定でプライベートサウナが付く旅館だ。セルフロウリュは選べるフレグランス付きで、専用の水風呂と外気浴スペースまで公式に確認できている。熱・水・休の3点が特別室の中でそろう形で、定員は2〜6名。温泉街の中心で湯めぐりの拠点にしながら、部屋でも熱を回せるのがこの2室の位置づけになる。対象はこの2室だけなので、予約では客室名まで確かめてほしい。</p>
<h2>全5棟のヴィラ型 — Rakuten STAY VILLA 阿蘇黒川</h2>
<p><a href="../hotel/rakuten-stay-villa-aso-kurokawa.html">Rakuten STAY VILLA 阿蘇黒川</a>（南小国町・黒川温泉エリア）は、全5棟に電気式のプライベートサウナと天然温泉があり、24時間利用できる。定員は6名。締めは水風呂ではなく天然温泉で、熱で開いた体を湯で温め直す順番になる。ただしロウリュは電気式のため不可と公式に明記され、水風呂と外気浴の場所は公式で確認できていない。蒸気の楽しみはない代わりに、深夜でも朝でも時間を気にせず入れる自由がこの宿の形だ。時間を気にせず入れる条件は<a href="anytime-sauna-rooms.html">24時間使える客室サウナの特集（10軒）</a>でも扱っている。</p>
<h2>黒川温泉で選ぶときの注意</h2>
<ul class="check">
<li>湯本荘でサウナが付くのは特別室「かえで」「さくら」の2室だけです。他の客室には付かないため、客室名まで確認してください。</li>
<li>阿蘇黒川はロウリュ不可が公式明記です。蒸気を立てたい人は湯本荘の特別室が合います。</li>
<li>阿蘇黒川の水風呂・外気浴は公式で確認中です。水で冷ます前提では選ばず、天然温泉で締める滞在として読んでください。</li>
<li>熊本県内の他の選択肢は<a href="kumamoto-sauna-rooms.html">熊本で客室サウナ付きの宿を選ぶ</a>（黒川温泉2軒＋天草2軒）からどうぞ。</li>
</ul>"""
make('kurokawa-onsen-sauna-rooms','黒川温泉のサウナ付きの宿2軒｜特別室2室の旅館と、全5棟・24時間のヴィラ','黒川温泉のサウナ付きの宿2軒 — 2室だけの熱と、全5棟の熱','熊本県・黒川温泉エリアでサウナ付きの宿は2軒だけ。湯本荘は特別室「かえで」「さくら」2室限定で選べるフレグランスのロウリュ・水風呂・外気浴が揃い、Rakuten STAY VILLA阿蘇黒川は全5棟に電気式サウナと天然温泉があり24時間利用可・ロウリュ不可は公式明記。熱の作りの違いまで比べました。','黒川温泉のサウナ付きの宿',BODY)

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
slug='kurokawa-onsen-sauna-rooms'
if f'href="articles/{slug}.html"' not in s:
    card=f'<div class="card rv"><h3><a href="articles/{slug}.html">黒川温泉のサウナ付きの宿2軒 — 2室だけの熱と、全5棟の熱</a></h3><p>エリア深掘り。熊本県・黒川温泉エリアの2軒だけを比べました。湯本荘は特別室2室限定でロウリュ・水風呂・外気浴が揃い、阿蘇黒川は全5棟・24時間で締めは天然温泉（ロウリュ不可は公式明記）。熱の作りが対照的な2軒です。</p></div>\n'
    sec=s.find('エリア深掘り（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）', 1)
    io.open(p,'w',encoding='utf-8').write(s)
    print('top card added')
print('done')
