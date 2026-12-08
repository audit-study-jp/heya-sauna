#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='shiga-sauna-rooms'
TITLE='滋賀で客室サウナ付きの宿を選ぶ｜琵琶湖の西岸3軒・近江舞子・彦根'
DESC='滋賀県内の客室サウナ掲載5軒（高島市3軒、大津市・近江舞子1軒、彦根市1軒）を、公式確認できた事実だけで比べます。琵琶湖を水風呂にする宿、30℃の温水プール直結の宿など、水の扱いの違いもそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"滋賀で客室サウナ付きの宿を選ぶ — 琵琶湖の西岸・近江舞子・彦根","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"滋賀で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>滋賀で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。関西地方全体は<a href="kansai-sauna-rooms.html">関西地方で客室サウナ付きの宿を選ぶ</a>にもまとめがあります。</p>
<p class="lead">滋賀県内で客室サウナを確認できた掲載は<strong>5軒</strong>で、全軒が琵琶湖のほとりです。内訳は高島市が3軒、大津市（近江舞子）と彦根市が各1軒。ホテル型は1軒もなく、全て一棟貸し・貸切ヴィラです。分かれ目は「熱のあとの水をどうするか」で、湖そのもの、温水プール、冷水として使えるプールと、5軒とも答えが違います。</p>
<h2>高島市: 湖西の3軒は水の扱いが三者三様</h2>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（勝野）は約200〜222㎡・寝室3室の一棟貸切別荘で、公式タイトルが「プライベートサウナ付き、一棟貸切別荘」。水風呂の槽はなく、公式の案内は「琵琶湖を水風呂として泳ぐ」です。サウナで温まったら、そのまま湖へ入る。季節と安全に配慮は要りますが、この入り方ができるのは湖岸のこの立地だけです。</p>
<p><a href="../hotel/nest-biwako.html">NEST琵琶湖</a>（マキノ町）は定員2〜5名の一棟貸しで、サウナは屋内プールに直結しています。ただしそのプールは30℃の温水なので、水風呂としては数えていません。冷たさで締めるのではなく、熱い→ぬるい水→また熱い、と行き来する使い方の棟です。</p>
<p><a href="../hotel/villa-makino.html">VILLA MAKINO</a>（マキノ町）は1日1組・定員8名で、琵琶湖を眺めながら入る客室サウナ（フィンランド式・ロウリュ可）に、自家源泉の客室温泉とプライベートプールが付きます。熱のあとはプールか源泉の湯か、その日の気分で選べる作り。愛犬と泊まれるドッグリゾート型でもあります。料金はルームチャージ162,000円から／棟（運営の予約サイト表示）です。</p>
<h2>近江舞子: 棟ごとにサウナの形が違う</h2>
<p><a href="../hotel/iza-omimaiko.html">IZA近江舞子</a>（大津市南小松）は貸切ヴィラ2棟の宿で、「凪-nagi-」はバレルサウナ、「波-nami-」はカーサウナと、棟ごとにサウナの形そのものが違います。それぞれ専用テラスにプライベートサウナとジャグジーを備える、と運営発表にあります。水風呂は運営発表では確認できなかったため、当サイトでは確認中のままにしている。車の形のサウナに入れる宿は、当サイトの掲載でもここだけです。</p>
<h2>彦根: 東岸の1軒はプールが水風呂になる</h2>
<p><a href="../hotel/lake-villa-chitose.html">LAKE villa CHITOSE</a>（彦根市松原）は182㎡・最大14名の一棟貸切で、公式ページにプライベートサウナの記載があり、プライベートプールはサウナ利用時に水風呂（cold bath）としても使えると公式が明記しています。西岸のNEST琵琶湖の温水プールとは逆で、こちらは冷やすためのプールです。琵琶湖の東岸で大人数を受けられる貸切はここです。</p>
<h2>選び方: 水をどうしたいかで決まる</h2>
<ul class="check">
<li>湖に入る体験そのものが目的ならACOA Takashima。専用の水風呂槽はない前提で選んでください。</li>
<li>冷たい水で締めたいならLAKE villa CHITOSE（プールを水風呂として使えると公式明記）。NEST琵琶湖のプールは30℃の温水で、水風呂の代わりにはなりません。</li>
<li>温泉も部屋で済ませたいならVILLA MAKINO（自家源泉の客室温泉＋ロウリュ可の客室サウナ）。犬連れもここです。</li>
<li>サウナの形で選ぶならIZA近江舞子。バレル（凪）かカーサウナ（波）か、予約時に棟名まで確認してください。</li>
</ul>
<p>滋賀県内の一覧は<a href="../area/kansai/shiga.html">滋賀県の宿一覧</a>、関西地方全体は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>へ。隣の京都は<a href="kyoto-sauna-rooms.html">京都で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">滋賀で客室サウナ付きの宿を選ぶ — 琵琶湖の西岸3軒・近江舞子・彦根</a></h3><p>エリア深掘り。滋賀県内の掲載5軒は全て琵琶湖岸の一棟貸し。湖を水風呂にする宿、30℃の温水プール直結の宿、プールを水風呂に使う宿と、水の扱いの違いで比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/hyogo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
