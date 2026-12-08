#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='toyama-sauna-rooms'
TITLE='富山で客室サウナ付きの宿を選ぶ｜滑川・富山市・立山の3軒'
DESC='富山県内のサウナ掲載3軒（滑川のバレルサウナ付きグランヴィラGrappa、富山市の1棟貸しOLL、立山の土の中のサウナホテルThe Hive）を、公式確認できた事実だけで比べます。海辺・市内・山あいで借り方が違う3軒の選び方です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"富山で客室サウナ付きの宿を選ぶ — 滑川・富山市・立山の3軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"富山で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 富山で客室サウナ付きの宿を選ぶ</p>
<h1>富山で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中部地方全体の全軒は<a href="../area/chubu.html">中部地方の宿一覧</a>にあります。</p>
<p class="lead">富山県内の掲載は<strong>3軒</strong>で、海・市内・山に1軒ずつあります。富山湾に面した滑川のグランヴィラ、富山市の1棟貸しヴィラ、立山の山あいに埋まるように建つサウナホテル。3軒とも「部屋で入れる」点は同じでも、サウナの置かれ方も、水の確認状況も違います。確認できていない項目は、そのまま書きます。</p>
<h2>滑川で: 全室にバレルサウナと水風呂、24時間使えるグランヴィラ</h2>
<p><a href="../hotel/grappa-namerikawa.html">Namerikawa Granvilla Grappa</a>（滑川市）は、公式サイトが「全室客室サウナ付き」と案内するグランヴィラです。バレルサウナと水風呂の組み合わせで、利用は24時間可能（別途料金）。チェックインの時刻に縛られず、夕食のあとにひと汗、朝の光の中でまたひと汗——海辺の滞在のリズムに、熱を何度でも差し込めます。料金は運営発表で素泊まり24,800円から（1名）と出ています。セルフロウリュの可否と外気浴スペースの明記は公式で確認できていないので、その2点は予約時に聞いてください。</p>
<h2>富山市で: 棟ごと借りる、本格サウナ付きのヴィラ</h2>
<p><a href="../hotel/oll-toyama.html">OLL GUESTHOUSE and SAUNA</a>（富山市）は、1棟貸しのヴィラホテルで、公式サイトで棟内に本格サウナがあることを確認しています。棟の扉を閉めれば、サウナに入る順番も間隔も同行者と自分たちだけで決められます。水風呂やロウリュの仕様は公式で確認できていないため、この記事では形を断定しません。市内側の拠点で、棟ごと借りる形を取りたい人向けの1軒です。</p>
<h2>立山で: 土の中につくられた、1組1棟のサウナホテル</h2>
<p><a href="../hotel/the-hive-tateyama.html">The Hive</a>（中新川郡立山町）は、公式が「特別なサウナ体験のためだけにつくられた土の中の貸切サウナホテル」「1組に対し1棟を貸し出す宿泊施設」と明記する一棟貸しです。予約は電話のみで、デイユース枠もあります。定員や水風呂・ロウリュの仕様は公式トップでは確認できていないので、人数と水の条件は電話で聞くのが前提になります。山あいで、サウナそのものを目的に1棟を借りる形です。</p>
<h2>選び方: 海辺の全室型か、市内の棟貸しか、山のサウナホテルか</h2>
<ul class="check">
<li>水風呂まで確認できていて、24時間いつでも入りたいならGrappa。サウナは別途料金、ロウリュと外気浴は未確認です。</li>
<li>富山市内で棟ごと借りて、自分たちの順番で入りたいならOLL。水まわりの仕様は公式で未確認です。</li>
<li>立山の山あいで1組1棟、サウナ目的の滞在ならThe Hive。予約は電話のみ、定員は未確認です。</li>
</ul>
<p>富山県内の一覧は<a href="../area/chubu/toyama.html">富山県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の宿一覧</a>へ。近県は<a href="niigata-sauna-rooms.html">新潟で客室サウナ付きの宿を選ぶ</a>、<a href="nagano-sauna-rooms.html">長野で客室サウナ付きの宿を選ぶ</a>、<a href="gifu-sauna-rooms.html">岐阜で客室サウナ付きの宿を選ぶ</a>にまとめています。石川・福井の宿は<a href="../area/chubu.html">中部地方の宿一覧</a>から県別ページで見られます。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">富山で客室サウナ付きの宿を選ぶ — 滑川・富山市・立山の3軒</a></h3><p>エリア深掘り。富山県内の掲載3軒を比べました。全室バレルサウナ＋水風呂で24時間使えるGrappa、富山市の1棟貸しOLL、立山の土の中のサウナホテルThe Hiveです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/yamagata-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
