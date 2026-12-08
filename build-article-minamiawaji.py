#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='minamiawaji-sauna-rooms'
TITLE='南あわじ市のサウナ付きの宿4軒｜24時間バレルの湯導、福良の高台、プールで冷ます2棟と湊の室内サウナ'
DESC='兵庫県南あわじ市でサウナ付きが確認できた4軒を紹介。松帆西路の湯導-yudo-は全3棟に24時間使えるバレルサウナと専用水風呂と露天風呂、福良のVilla LUARは福良湾を見下ろす高台の一棟貸し、津井のTANIIKE SOと湊の淡凪はプールやテラスで冷ます棟。水風呂が確認できているのは湯導だけで、その点も先に書いています。'
H1='南あわじ市のサウナ付きの宿4軒 — 鳴門に近い島の南で、水の置き方が分かれる'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"南あわじ市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 南あわじ市のサウナ付きの宿</p>
<h1>南あわじ市のサウナ付きの宿4軒 — 鳴門に近い島の南で、水の置き方が分かれる</h1>
<p class="meta">掲載は、兵庫県南あわじ市でサウナ付きが確認できた4軒だけです（2026年12月8日時点）。淡路島全体の宿は<a href="awaji-sauna-rooms.html">淡路島の特集</a>、島の中央は<a href="sumoto-sauna-rooms.html">洲本市の特集</a>にあります。先に書いておくと、専用の水風呂が公式に確認できているのは湯導だけで、他の3軒はプールが冷ます側の中心です。</p>
<p class="lead">西淡三原インターを降りて数分、夜になってもバレルサウナに入れる棟に着き、水風呂のあとテラスで風を受ける。福良では高台から湾を見下ろし、別の棟では塀に囲われたプールへそのまま滑り込む。島の南側は、熱のあとの水の置き方で宿が分かれる🌊</p>
<h2>🛢️ 24時間バレル、水風呂と露天風呂まで各棟に — 湯導-yudo-</h2>
<p><a href="../hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a>（南あわじ市松帆西路）は、全3棟のアウトドアキャビンに棟専用のバレルサウナがあり、滞在中は24時間使える。各棟に専用の水風呂があり、外気浴はプライベートテラスで、露天風呂も各棟にある。南あわじ市の4軒の中で熱→水→休が棟の中でそろうのはここだけだ。定員は1棟あたり最大3名で、1日3組限定。ロウリュは確認中のため、蒸気の作り方は予約時に確かめたい。</p>
<h2>⛵ 福良湾を見下ろす高台の1棟 — Villa LUAR</h2>
<p><a href="../hotel/villa-luar-awaji.html">Villa LUAR -ルアール-</a>（南あわじ市福良）は、福良湾を見下ろす高台に建つ1日1組の一棟貸しで、棟専用のサウナとプライベートプールがある。定員は最大6名まで。うずしおクルーズの発着する福良港のエリアで、眺めがこの棟の個性になっている。専用水風呂とロウリュは確認中のため、水風呂の冷たさで選ぶなら湯導と比べてほしい。</p>
<h2>🏊 塀の中の大きなプールで冷ます — TANIIKE SO</h2>
<p><a href="../hotel/taniike-so.html">Private Pool &amp; Sauna Villa TANIIKE SO -谷池荘-</a>（南あわじ市津井）は、敷地内に本格サウナと大型プライベートプール、屋外シャワーがある一棟貸しだ。敷地は塀に囲われていて、駐車場では21時まで花火ができる。定員は最大8名。冷ます手段はプールと屋外シャワーが公式の中心で、専用水風呂は確認中としている。最寄りの海水浴場までは車で約7分という近さも記録しておく。</p>
<h2>🏠 室内サウナとテラスの棟 — 淡凪 -Awana-</h2>
<p><a href="../hotel/awana-awaji.html">淡凪 -Awana-</a>（南あわじ市湊）は、室内サウナがあり、水風呂があり、外気浴はテラスでできるヴィラである。1日1組・最大10名で、南あわじ市の4軒の中でいちばん大人数で泊まれる。料金は運営発表で1泊160,000円〜（1棟・2名利用／税込）と当サイトの施設ページに記録している。ロウリュは確認中のため、水風呂がある点と人数の大きさで読む棟だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>専用の水風呂が棟ごとに確認できているのは湯導です。淡凪にも水風呂の案内がありますが、LUARとTANIIKE SOはプールが中心で専用水風呂は確認中です。</li>
<li>24時間使えることが公式に確認できているのは湯導のバレルサウナだけです。</li>
<li>定員は湯導が1棟最大3名、LUAR最大6名、TANIIKE SO最大8名、淡凪最大10名と幅があります。人数で先に絞ると選びやすくなります。</li>
<li>淡路島全体は<a href="awaji-sauna-rooms.html">淡路島の特集</a>、島の中央は<a href="sumoto-sauna-rooms.html">洲本市の特集</a>にあります。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。南あわじ市でサウナ付きが確認できた4軒だけを集めました。24時間バレルと水風呂の湯導、福良湾の高台のLUAR、塀の中のプールのTANIIKE SO、水風呂のある淡凪。水風呂が確認中なのは2軒で先に書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/sumoto-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="sumoto-sauna-rooms.html">'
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
