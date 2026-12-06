#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kobe-sauna-rooms'
TITLE='神戸で客室サウナ付きの宿を選ぶ｜三宮の街なか型、舞子の海側、有馬の温泉地型——同じ神戸市内の3軒'
DESC='神戸市内で客室サウナを確認できた掲載は3軒。三宮のBASE LAYER HOTEL（SAUNA QUEEN ROOM）、舞子ビラ神戸、有馬温泉 nebiを、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"神戸で客室サウナ付きの宿を選ぶ — 三宮・舞子・有馬の3軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"神戸で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>神戸で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。</p>
<div class="conclusion">神戸市内で客室サウナを確認できた掲載は<strong>3軒</strong>です。しかも性格がまったく違います。三宮の街なかで部屋に水風呂まで入ったホテル型（BASE LAYER HOTEL）、明石海峡を望む舞子のリゾート型（舞子ビラ神戸）、温泉地・有馬の型（有馬温泉 nebi）。「神戸でサウナ付きの部屋」と一括りにせず、旅の拠点をどこに置くかで選ぶのが先です。</div>
<h2>三宮: BASE LAYER HOTELのSAUNA QUEEN ROOM</h2>
<p>2026年11月10日にトアロード沿いへ開業した<a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>は、全82室・11タイプのうち「SAUNA QUEEN ROOM」（37㎡・定員2名）だけに客室サウナがあります。ボタン式ロウリュのサウナに水風呂とシャワーまで客室内。三宮駅から徒歩圏で、温泉はありません。出張や遠征の夜に、共用スパの時間を気にせず部屋で済ませたい人向けの1タイプです。通常のQUEEN ROOM（19㎡）とは別タイプなので、予約時の名称確認が要ります。</p>
<h2>舞子: シーサイドホテル舞子ビラ神戸</h2>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>は垂水区・舞子の海側にある大型ホテルで、サウナ付きの客室タイプを備えます。三宮型とは逆に、海と明石海峡大橋の眺めが滞在の中心に来るタイプです。神戸観光の拠点というより、ホテル自体を滞在先にする日に向きます。サウナ付きは一部タイプだけなので、プランで部屋タイプが確約されるかを確認してください。</p>
<h2>有馬: 有馬温泉 nebi</h2>
<p><a href="../hotel/arima-nebi.html">有馬温泉 nebi</a>は北区の有馬温泉にある宿で、温泉地の中で客室サウナを選べる側の掲載です。三宮から電車で約30分の温泉地なので、市内観光の拠点にするより、湯治に寄せた1泊として組むほうが合います。部屋の温泉とサウナの両方を求めるなら、3軒の中ではこの有馬側が候補になります。</p>
<h2>選び方: 拠点の置き方でほぼ決まる</h2>
<ul class="check">
<li>夜まで三宮・元町で予定がある日はBASE LAYER。ただしサウナ付きは1タイプだけなので、部屋タイプから押さえる順番になります。</li>
<li>海の眺めとホテル滞在そのものが目的の日は舞子ビラ神戸。市街地への移動時間は見込んでおいてください。</li>
<li>温泉も部屋で入りたい日は有馬温泉 nebi。神戸市内とはいえ山側の温泉地で、旅程の組み方が変わります。</li>
<li>3軒とも価格は公式の客室ページだけでは確定できないため、この記事では価格帯を断定していません。総額は予約画面で確認してください。</li>
</ul>
<p>兵庫県全体では城崎温泉・三木屋のスチームサウナや淡路島の一棟貸しまで広がります。一覧は<a href="../area/kansai.html">関西の客室サウナ付きホテル一覧</a>、関西全体の見取り図は<a href="kansai-sauna-rooms.html">関西で客室サウナ付きの宿を選ぶ</a>へ。淡路島だけを掘るなら<a href="awaji-sauna-rooms.html">淡路島の記事</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">神戸で客室サウナ付きの宿を選ぶ — 三宮・舞子・有馬の3軒</a></h3><p>エリア深掘り。同じ神戸市内の3軒を、拠点の置き方（三宮／海側／温泉地）で比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/atami-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'atami card anchor missing'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
