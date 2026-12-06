#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='awaji-sauna-rooms'
TITLE='淡路島でサウナ付きの宿を選ぶ｜北東の高台、南の温泉地、洲本の海辺で形が違う'
DESC='淡路島のサウナ付きの宿は、島の北東・洲本の東海岸・南あわじで形が分かれます。全室サウナ付きのSANU淡路島1st、海まで数歩のHOUS_AGAL、1室限定スイートのホテルアナガまで、公式確認できた掲載施設だけで選び方を整理します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"淡路島でサウナ付きの宿を選ぶ — 北東の高台、南の温泉地、洲本の海辺","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"淡路島でサウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>淡路島でサウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト・運営会社の公式発表で確認できた施設だけです（2026年12月6日確認）。</p>
<div class="conclusion">淡路島は1つの島の中に、サウナの形が3つあります。<strong>北東・淡路市の高台は「全室サウナ付き」の新しい拠点型、洲本の東海岸は海の前の一棟貸し、南あわじは温泉地のホテル型と一棟型</strong>。島のどこに泊まるかで、サウナの入り方まで変わります。</div>
<h2>北東の高台: SANU 2nd Home 淡路島1st</h2>
<p>2026年10月に開業した<a href="../hotel/sanu-awajishima-1st.html">SANU 2nd Home 淡路島1st</a>は、会員制セカンドホームの拠点です。全室にプライベートサウナと半露天風呂があり、棟は定員4名のMedium（全5棟）と6名のLarge（全2棟）。会員登録なしで1泊から泊まれるStayプランがあるので、「通う家」ではなく1泊の宿としても選べます。淡路市生穂は大阪湾側で、朝日の方角です。</p>
<h2>洲本の東海岸: 海まで数歩の一棟貸し</h2>
<p>洲本市由良の<a href="../hotel/hous-agal-awaji.html">HOUS_AGAL Beach Club &amp; Villa 淡路</a>は、Pool VillaとDog Villaの2棟だけの一棟貸し。各棟1日1組・最大8名で、サウナと露天風呂が付きます。海まで数歩という立地なので、サウナは「海で遊んだ日の締め」に置かれます。同じ洲本では<a href="../hotel/awaji-mare.html">Residence Villa Awaji Mare</a>も掲載しています。由良側と市街側で、海との距離が違います。</p>
<h2>南あわじ: 温泉地のホテル型と、静かな一棟型</h2>
<p>島の南では、<a href="../hotel/hotel-anaga-totonou.html">ホテルアナガの「TOTONOUスイート ～澄～」</a>が客室型の代表です。1室限定のスイートに専用サウナがあり、ホテルの食事と組み合わさります。一棟型では<a href="../hotel/awana-awaji.html">淡凪 -Awana-</a>、島の入口寄りでは<a href="../hotel/sasasauna-awaji.html">サササウナ</a>と<a href="../hotel/boxy-awaji.html">THE BOXY AWAJI</a>を掲載しています。</p>
<h2>選び方: 島の「どこ」と「誰と」で決める</h2>
<ul class="check">
<li>朝日と新しい建物で選ぶなら北東の高台（SANU）。ただし予約はセカンドホームの仕組みの中です。</li>
<li>グループで海の前に泊まるなら洲本・由良（HOUS_AGAL）。プールか愛犬かで棟が決まります。</li>
<li>温泉地の食事まで含めて1泊を組み立てるなら南あわじ（ホテルアナガ）。客室は1室だけなので日程は早めに。</li>
<li>水風呂の有無は宿ごとに確認状況が違います。各施設ページで「確認中」と書いた項目は、予約前に公式で確かめてください。</li>
</ul>
<p>淡路島全体の一覧は<a href="../area/kansai.html">関西の客室サウナ付きホテル一覧</a>にあります。形の違いから選びたい場合は<a href="private-sauna-types.html">貸切サウナと客室サウナの選び方</a>も参考にどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
# index card + sitemap
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">淡路島でサウナ付きの宿を選ぶ — 北東の高台、南の温泉地、洲本の海辺</a></h3><p>エリア深掘り。全室サウナ付きのSANU淡路島1st、海まで数歩のHOUS_AGAL、1室限定スイートのホテルアナガまで、島の中での形の違いで整理しました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kansai-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0; s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
