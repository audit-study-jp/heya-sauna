#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='beppu-yufuin-sauna-rooms'
TITLE='別府・由布院のサウナ付きの宿3軒｜低温の棟、天然水の離れ、室内サウナの全5棟'
H1='別府・由布院のサウナ付きの宿3軒 — 湯の町の熱は、部屋にもある'
DESC='大分県別府市と由布市で、棟・客室のサウナが公式に確認できた3軒を紹介。鉄輪温泉の全23棟に最高70℃前後の低温サウナと源泉かけ流しが付く独立型ヴィラ、扇山の全14室に天然水の水風呂がある離れの宿、由布院の全5棟に室内サウナがあるオールスイート。水風呂の確認状況は宿ごとに分けて書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"別府・由布院のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 別府・由布院のサウナ付きの宿</p>
<h1>別府・由布院のサウナ付きの宿3軒 — 湯の町の熱は、部屋にもある</h1>
<p class="meta">掲載は、大分県別府市と由布市で棟・客室のサウナが公式に確認できた3軒だけです（2026年12月9日時点）。大分県全体の宿は<a href="oita-sauna-rooms.html">大分で客室サウナ付きの宿を選ぶ</a>にもあります。温泉地の宿らしく、3軒とも湯の扱いが先に立ちます。サウナの温度と水の出どころは宿ごとにまるで違うので、そこを軸に並べました。</p>
<p class="lead">湯けむりの立つ町に着いて、共同浴場を巡る前に、まず自分の棟の熱へ入る。低温の蒸気で長く座り、源泉の露天で温め直し、天然水で冷ます。温泉地で客室にサウナがある意味は、大浴場の代わりではなく、湯と熱の順番を自分で組み立て直せることにある。</p>
<h2>♨️ 鉄輪の全23棟、低温サウナと源泉かけ流しが同じ棟に — 別館うみね</h2>
<p><a href="../hotel/annex-umine.html">別館うみね</a>（別府・鉄輪温泉）は2025年9月開業で、全23棟すべてが完全独立型ヴィラだ。全棟に露天風呂、内湯、低温サウナ、水風呂、ウッドデッキ、プライベートガーデン、キッチンが付く。サウナは最高70℃前後の低温型で、対象は中学生以上。セルフロウリュも公式のプラン説明で確認できている。温泉は源泉かけ流し。熱くしすぎない熱、冷たい水、源泉の湯——その3つが1棟の中で順番を待っている構成で、長く座りたい人に向く。鉄輪の湯けむりを眺めるウッドデッキで休む時間まで、棟の外に出る必要がない。</p>
<h2>🌿 扇山の離れ全14室、天然水の水風呂と中庭の椅子 — 春燈庵</h2>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（別府・扇山）は全14室が離れの宿で、宿名に「ととのい」と付くだけの設備構成になっている。全室にプライベートサウナ、天然水の水風呂、源泉かけ流し温泉が備わり、中庭付きの9室にはととのい椅子もあるそうです。水が天然水であることは、この特集の3軒の中でここだけの明記だ。ロウリュの可否は公式で確認できていない。離れごとに庭と熱と水が閉じているので、他の客と動線が重ならない滞在になる。</p>
<h2>🏡 由布院の全5棟に室内サウナ、水風呂は確認中 — 月洸樹 由布院</h2>
<p><a href="../hotel/gekkoju-yufuin.html">月洸樹 由布院</a>（由布市・由布院温泉）は全5棟のオールスイートヴィラで、全棟に室内サウナがある。棟の一つ「琥珀」は半露天の石風呂で、外気浴も可能と公式に出ている。一方で水風呂の公式明記はないため、確認中として扱う。熱のあとの冷まし方を水風呂に求める人は、この点だけ先に知っておいてほしい。由布院の静かな側で、室内の熱と半露天の湯を行き来する滞在がこの宿の形である。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>温度の性格が違います。うみねは最高70℃前後の低温型で中学生以上が対象。高温の熱を求める日は向きません。</li>
<li>水風呂が公式に確認できるのはうみねと春燈庵の2軒です。月洸樹は水風呂の明記が確認中です。</li>
<li>ロウリュ可が確認できるのはうみねだけ。春燈庵と月洸樹は確認中と施設ページに書いています。</li>
<li>源泉の湯が部屋・棟にある宿は<a href="gensen-kakenagashi-sauna-rooms.html">源泉かけ流しの特集</a>、離れの宿は<a href="hanare-sauna-rooms.html">離れの特集</a>、サウナのあと温泉で温め直せる宿は<a href="onsen-roten-sauna-rooms.html">温泉露天の特集</a>にあります。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。別府市と由布市で棟・客室のサウナが確認できた3軒だけを集めました。鉄輪の全23棟に低温サウナと源泉かけ流しが付く独立型ヴィラ、扇山の全14室に天然水の水風呂がある離れ、由布院の全5棟に室内サウナがあるオールスイート。水風呂の確認状況は宿ごとに分けています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/motobu-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="motobu-sauna-rooms.html">'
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
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-09</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
