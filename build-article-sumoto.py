#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='sumoto-sauna-rooms'
TITLE='洲本市のサウナ付きの宿4軒｜由良のヴィラ3軒と厚浜の4ルーム、冷ます手段の違いで選ぶ'
DESC='兵庫県洲本市でサウナ付きが確認できた4軒を紹介。由良のResidence Villa Awaji Mareはcold plunge付きのプライベートサウナ、HOUS_AGALは海まで数歩のプールヴィラとドッグヴィラ、Lentementは独立型サウナルームのHARVIAでセルフロウリュ可、厚浜のCORAL RESORT atsuhamaは全4ルームに専用サウナがある。水風呂が確認中なのは3軒で、その点も先に書いています。'
H1='洲本市のサウナ付きの宿4軒 — 由良の海辺と厚浜で、冷まし方が分かれる'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"洲本市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 洲本市のサウナ付きの宿</p>
<h1>洲本市のサウナ付きの宿4軒 — 由良の海辺と厚浜で、冷まし方が分かれる</h1>
<p class="meta">掲載は、兵庫県洲本市でサウナ付きが確認できた4軒だけです（2026年12月8日時点）。淡路島全体の宿は<a href="awaji-sauna-rooms.html">淡路島の特集</a>、島の南側は<a href="minamiawaji-sauna-rooms.html">南あわじ市の特集</a>にあります。先に書いておくと、専用の水風呂まで公式に確認できているのはAwaji Mareだけで、残る3軒はプールやジャグジーが冷ます側の中心です。</p>
<p class="lead">由良の海沿いに着いた夕方、ヴィラの扉を閉めてプライベートサウナで汗を流し、cold plungeに沈む。別の棟では海まで数歩のプールへ出て、独立したサウナルームではHARVIAの熱にアロマ水をかける。同じ洲本市でも、熱のあとの行き先が4軒とも違う🏝️</p>
<h2>💧 cold plungeまでそろう — Residence Villa Awaji Mare</h2>
<p><a href="../hotel/awaji-mare.html">Residence Villa Awaji Mare</a>（洲本市由良）は、2024年4月に完成した一棟貸しヴィラ「Mare」にプライベートサウナがある宿だ。水風呂はcold plungeとして案内されており、洲本市の4軒の中で熱→水の流れが名前まで付いて確認できるのはここだけである。定員は最大10名。ロウリュと外気浴は確認中のため、蒸気を立てる楽しさまで求めるならLentementと比べてほしい。</p>
<h2>🌊 海まで数歩、プールと露天風呂の棟 — HOUS_AGAL</h2>
<p><a href="../hotel/hous-agal-awaji.html">HOUS_AGAL Beach Club &amp; Villa 淡路</a>（洲本市由良町内田）は、Pool VillaとDog Villaの2棟に棟専用サウナと露天風呂がある。各棟1日1組で、定員は最大8名まで。海まで数歩という立地がこの棟の個性で、サウナのあとはプールや露天風呂へ短い動線で移れる。水風呂の専用設備は確認中なので、水の冷たさにこだわる人はAwaji Mareが比べやすい。</p>
<h2>🌿 独立したサウナルームでセルフロウリュ — Lentement</h2>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（洲本市由良町由良）は、母屋と別棟の独立型サウナルームにHARVIAのサウナがあり、セルフロウリュができる。敷地989㎡・建物195㎡の2LDKを1日1組で使い、定員は最大6名だ。冷ます側は室内ジャグジーが案内されていて、専用水風呂は確認中。チェックインは15時から19時、チェックアウトは11時で、延長は1時間5,000円と施設情報にある。</p>
<h2>🏖️ 4ルーム全てに専用サウナ — CORAL RESORT atsuhama</h2>
<p><a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（洲本市中川原町厚浜）は、ヴィラスタイル2棟4ルーム（SANGO／HOSHI／NAMI／SORA）の全てに専用サウナがある。SANGOは「本格サウナ」、SORAは屋外サウナと公式の客室ページが案内していて、部屋ごとに熱の置き場が違う。宿泊者専用プールCORAL POOLがあり、専用水風呂は確認中。料金は運営予約ポータルの表示で21,175円〜／名（5名利用時・税込）と当サイトの施設ページに記録している。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>専用の水風呂（cold plunge）が公式に確認できているのはAwaji Mareだけです。他の3軒はプール・ジャグジーが中心で、水風呂は確認中と明記しています。</li>
<li>セルフロウリュが確認できているのはLentementだけです。他の3軒はロウリュ確認中です。</li>
<li>4軒とも一棟貸し型です。定員はAwaji Mare最大10名、HOUS_AGAL最大8名、Lentement最大6名、CORALはルームにより異なります。</li>
<li>淡路島全体は<a href="awaji-sauna-rooms.html">淡路島の特集</a>、島の北側は淡路市の宿も含めてそちらで確認してください。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)

def bump(s, pat):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。洲本市でサウナ付きが確認できた4軒だけを集めました。cold plungeのあるAwaji Mare、海まで数歩のHOUS_AGAL、HARVIAでセルフロウリュができるLentement、全4ルームに専用サウナがあるCORAL。水風呂が確認中の3軒も先に書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/fukuoka-city-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="fukuoka-city-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'エリア深掘り（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
