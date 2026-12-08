#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='minato-sauna-rooms'
TITLE='港区のサウナ付きの宿4軒｜全室サウナの「みなと」3軒と、スチームのオークラ'
DESC='東京都港区で客室・プライベートサウナが確認できた4軒を紹介。全室プライベートサウナのHOTEL みなと麻布十番、最高110℃・アロマ水ロウリュ可で水風呂と外気浴がある西麻布、全室に水風呂とロウリュ可のサウナがある虎ノ門、ヘリテージウイング全室にプライベートスチームサウナとジェットバスがあるThe Okura Tokyo。水風呂が確認中なのは麻布十番とオークラで、その点も先に書いています。'
H1='港区のサウナ付きの宿4軒 — 全室に熱がある街で、蒸気の立て方が違う'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"港区のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 港区のサウナ付きの宿</p>
<h1>港区のサウナ付きの宿4軒 — 全室に熱がある街で、蒸気の立て方が違う</h1>
<p class="meta">掲載は、東京都港区で客室・プライベートサウナが確認できた4軒だけです（2026年12月8日時点）。東京都全体の宿は<a href="tokyo-sauna-rooms.html">東京で客室サウナ付きの宿を選ぶ</a>にもあります。先に書いておくと、水風呂まで公式に確認できているのは西麻布と虎ノ門の2軒で、麻布十番とオークラは水風呂が確認中です。4軒とも「どの部屋を選んでもサウナがある」全室型なのは共通しています。</p>
<p class="lead">麻布の路地を抜けて部屋に戻る夜、西麻布では110℃まで上がる室でアロマ水をかけて蒸気を立て、虎ノ門では水風呂まで部屋の中で完結し、オークラではドライではなくスチームの蒸気に包まれる。同じ港区でも、熱の質が1軒ずつ違う。</p>
<h2>🌃 路地の先の全室サウナ — HOTEL みなと 麻布十番</h2>
<p><a href="../hotel/hotel-minato-azabujuban.html">HOTEL みなと 麻布十番</a>（港区東麻布2-26-9）は全室にプライベートサウナがあるホテルで、定員は1〜2名だ。部屋を選ぶ段階でサウナの有無を迷わないのが、この系列の分かりやすさである。水風呂・ロウリュ・外気浴は公式で明記を確認できていないため確認中としており、水の冷たさまで含めて選びたい人は次の西麻布と比べたい。東麻布の静かな側で、街の用事の続きにそのまま熱へ入れる立地だ。</p>
<h2>🔥 110℃とアロマ水のロウリュ — HOTEL みなと 西麻布</h2>
<p><a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布</a>（港区西麻布1-13-17）は全11室にプライベートサウナ（ドライ・最高110℃）があり、アロマ水でのロウリュができ、水風呂と外気浴も確認できている。港区の4軒の中で、熱→水→休の3つが公式にそろっているのはここだけだ。自分のタイミングで蒸気を立てられるので、夜に1回、朝にもう1回と、部屋の中で回数を重ねる使い方ができる。定員は1〜2名である。</p>
<h2>💧 全室に水風呂までそろう — HOTEL みなと 虎ノ門</h2>
<p><a href="../hotel/minato-toranomon.html">HOTEL みなと 虎ノ門</a>（港区・新橋／虎ノ門）は全室・全タイプにプライベートサウナがあり、全室に水風呂があり、ロウリュも可能と公式に表記されている。外気浴の専用スペースは確認中だが、熱と水が部屋の中で往復できる点は西麻布と並んで強い。新橋・虎ノ門の仕事の動線の上にあり、出張の夜に大浴場へ降りずに済むのが客室サウナの差分そのものだ。定員は1〜2名である。</p>
<h2>♨️ ドライではなくスチームで — The Okura Tokyo</h2>
<p><a href="../hotel/okura-tokyo-heritage.html">The Okura Tokyo</a>（港区虎ノ門2-10-4）は、ヘリテージウイングの全客室（60〜63㎡）にプライベートスチームサウナがあり、ジェットバスも併設されている。熱の質は他の3軒のドライとは別物で、蒸気に包まれる側の入り方がしたい夜の選択肢だ。水風呂と外気浴の専用スペースは確認中なので、冷水で締める前提では選ばないほうがいい。定員は1〜3名で、4軒の中でいちばん広い。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂が公式に確認できているのは西麻布と虎ノ門の2軒だけです。麻布十番とオークラは確認中と明記しています。</li>
<li>ロウリュができるのは西麻布（アロマ水）と虎ノ門です。オークラはスチームサウナのためロウリュの対象ではありません。</li>
<li>4軒とも料金は公式の静的表示を確認できていないため、当サイトでは価格を載せていません。総額は予約画面で確認してください。</li>
<li>東京都全体は<a href="tokyo-sauna-rooms.html">東京の県別記事</a>、全室型だけの特集は<a href="all-rooms-sauna-hotels.html">どの部屋を選んでもサウナがある宿</a>にあります。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。港区で客室・プライベートサウナが確認できた4軒だけを集めました。全室サウナのみなと麻布十番、110℃とアロマ水ロウリュの西麻布、水風呂まで全室にある虎ノ門、スチームのオークラ。水風呂が確認中の2軒も先に書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/sapporo-city-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="sapporo-city-sauna-rooms.html">'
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
