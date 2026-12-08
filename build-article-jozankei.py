#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='jozankei-sauna-rooms'
TITLE='定山渓のサウナ付きの宿5軒｜地上45mの展望サウナから122㎡の料理宿まで'
DESC='定山渓温泉（札幌市南区）で客室サウナが公式情報で確認できた宿5軒を紹介。最上階13階・地上45mの展望サウナと水風呂15〜20℃があるミリオーネ、122㎡の檜内風呂付き特別客室の厨翠山、110㎡スイートの翠山亭倶楽部、75㎡の展望風呂付き洋室の翠山亭、101・102号室の翠巌 本館。水風呂やロウリュが確認できていない宿は、そのまま書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定山渓のサウナ付きの宿5軒 — 地上45mの展望サウナから122㎡の料理宿まで","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定山渓のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定山渓のサウナ付きの宿</p>
<h1>定山渓のサウナ付きの宿5軒 — 地上45mの展望サウナから122㎡の料理宿まで</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、北海道札幌市南区・定山渓温泉で客室サウナが公式情報で確認できた5軒だけです（2026年12月8日時点）。北海道全体の宿は<a href="hokkaido-tohoku-sauna-rooms.html">北海道・東北で客室サウナ付きの宿を選ぶ</a>にもあります。水の数字まで出ている宿は1軒だけで、残りは確認中と正直に書いてある。</p>
<p class="lead">札幌から車で足を延ばす渓谷の温泉地で、部屋の中に熱がある。夕方、渓谷に影が落ちる頃に一度入り、夕食のあと、湯の熱が抜ける前にもう一度。定山渓の5軒は、大型ホテルの最上階と、客室数を絞った料理宿・倶楽部型とで、同じ温泉地でも泊まり方の温度が違う。</p>
<h2>🏔️ 地上45m、ガラス窓の向こうに朝日岳 — ミリオーネ</h2>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>の対象は、最上階13階・地上45mの特別室2室だけだ。1302号室（72㎡）は展望サウナ付き、1304号室（114㎡）は展望貸切サウナ「saunoa room」付きである。サウナ室の大きなガラス窓から朝日岳と渓谷が見え、セルフロウリュはフィンランド式で最大85℃、rentoのフレグランスが数種類用意される。水風呂はテラスに15〜20℃（チラー不使用）で、リクライニングチェアは2台。5軒の中で、熱・水・休・景色の数字がここまで揃うのはこの宿だけだと思う。</p>
<h2>🍽️ 122㎡の檜内風呂と料理で選ぶ、厨翠山</h2>
<p><a href="../hotel/kuriya-suizan.html">厨翠山</a>の対象は、檜内風呂＆サウナ付特別客室（122㎡、定員最大6名）である。「厨」の字を冠する料理宿で、面積は定山渓のサウナ付き客室でも大きい部類に入る。夕食に軸足のある旅行で、食前のひと汗まで部屋の中で組めるのがこの宿の使い方だ。水風呂・外気浴・ロウリュは公式で確認できていない。熱のあとの冷まし方を最優先する人は、ミリオーネ側から先に見るほうが合う。</p>
<h2>🛋️ スパリビングという発想、翠山亭倶楽部定山渓</h2>
<p><a href="../hotel/club-jozankei.html">翠山亭倶楽部定山渓</a>の対象は2タイプ。温泉＆個室サウナ付スイート（110㎡、定員4名まで）と、スパリビング＆個室サウナ付（90㎡、定員2名まで）だ。リビング自体をスパとして使う90㎡の考え方は、滞在の中心を湯と熱に寄せる人に向く。大規模ホテルの定山渓で静けさを優先するなら、この倶楽部型が候補になる。水風呂とロウリュは確認中のままなので、予約前に宿へ確かめてほしい。</p>
<h2>♨️ 本家の75㎡、展望風呂と並ぶ翠山亭</h2>
<p><a href="../hotel/suizan-tei-jozankei.html">定山渓第一寶亭留 翠山亭</a>の対象は、サウナ＆展望風呂付洋室（75㎡、定員4名）のみである。熱のあとに展望風呂の湯へ移る動線が、部屋の中で組める。和室が苦手な人にも選びやすい洋室タイプだ。外気浴の公式明記はなく、水風呂も確認中としている。同じグループの4軒で迷ったら、まず名前が挙がる本家から比べる、という選び方ができる。</p>
<h2>📄 公式が見出しで打ち出す、翠巌 本館</h2>
<p><a href="../hotel/suigan-honkan.html">翠巌 本館</a>は、公式客室ページに「サウナ付きの客室」と明記があり、対象は露天風呂＆サウナ付客室101・102号室（定員1〜4名）だ。公式の温泉ページも「客室の温泉とサウナ」を見出しに掲げている。料金は公式予約で45,100円〜／名（2名1室・朝食のみ、101号室）を確認済みである。ただし広さや水風呂の仕様は公式で数字が取れていない。仕様の細部を詰めてから決めたい人は、予約前に公式で対象客室を確かめる前提で読んでほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水の数字が出ているのはミリオーネだけ（テラス水風呂15〜20℃）。残り4軒は水風呂そのものが確認中です。</li>
<li>ロウリュの明記があるのもミリオーネだけ（セルフロウリュ可・最大85℃）。ほか4軒は確認中として扱っています。</li>
<li>対象客室は5軒とも一部だけです。ミリオーネは特別室2室、厨翠山は特別客室、倶楽部は2タイプ、翠山亭は75㎡洋室、翠巌は101・102号室に限ります。</li>
<li>広さの幅は75㎡から122㎡まであります。人数は厨翠山が最大6名、ほかは4名までが中心です。</li>
<li>北海道のほかの宿は<a href="hokkaido-tohoku-sauna-rooms.html">北海道・東北で客室サウナ付きの宿を選ぶ</a>、景色が見える宿は<a href="view-from-sauna-rooms.html">サウナ室から景色が見える宿12軒</a>にもまとめています。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定山渓のサウナ付きの宿5軒 — 地上45mの展望サウナから122㎡の料理宿まで</a></h3><p>エリア深掘り。定山渓温泉で客室サウナが確認できた5軒だけを集めました。最上階13階・地上45mの展望サウナと水風呂15〜20℃があるミリオーネ、122㎡の檜内風呂付き特別客室の厨翠山、110㎡スイートの翠山亭倶楽部、75㎡の展望風呂付き洋室の翠山亭、101・102号室の翠巌 本館。水の数字が出ている宿は1軒だけと、そのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/nasu-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found (run nasu builder first)'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
