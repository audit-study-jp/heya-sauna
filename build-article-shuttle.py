#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='shuttle-sauna-rooms'
TITLE='送迎があるサウナ付きの宿4軒｜駅・バス停からの最後の移動を、宿が引き受ける'
H1='送迎があるサウナ付きの宿4軒 — 着いた先で、もう歩かなくていい宿'
DESC='送迎が公式に確認できたサウナ付きの宿4軒を紹介。来宮駅から無料送迎（要予約）の熱海風雅、ルスツリゾートまで無料送迎のErusa Rusutsu、特急に合わせた共同送迎バスがある城崎温泉 三木屋、バス停への迎えが13時〜14時だけのヴィラバージンバレー淡路。無料・要予約・時間限定の条件差を分けて書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"送迎があるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 送迎があるサウナ付きの宿</p>
<h1>送迎があるサウナ付きの宿4軒 — 着いた先で、もう歩かなくていい宿</h1>
<p class="meta">掲載は、送迎が公式情報で確認できた4軒だけです（2026年12月9日時点）。ただし条件は4軒とも違う。無料でも予約が要る宿、特急の到着時刻に合わせる共同バス、迎えの時間帯が1時間だけの宿。その違いを隠さずに並べています。駅から歩ける宿は<a href="train-access-sauna-rooms.html">電車で行けるサウナ付きの宿</a>にまとめました。</p>
<p class="lead">電車を降りて、改札を出て、送迎車のドアが開く。荷物を積んだら、あとは座っているだけで宿の玄関に着く。客室サウナの旅は、部屋に着く前のこの最後の移動が短いほど、熱に入るまでの気持ちが切れない。送迎がある宿は掲載265軒の中でも少なく、公式に確かめられたのは4軒だけだった。</p>
<h2>🚐 来宮駅から無料送迎、ただし予約が要る — 熱海風雅</h2>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>（静岡県熱海市梅園町）は、熱海駅から車で約15分、来宮駅からは無料送迎があり、要予約と公式に出ている。サウナがあるのは2026年8月に開いた「サウナ・半露天風呂付ツイン」2室だけで、客室内のバレルサウナでロウリュができる。隣のジャグジー付き半露天風呂は温浴にもクールダウンにも使える形で、専用の水風呂ではない。半露天の湯は温泉でもないので、熱海の温泉は大浴場で入る前提で部屋を選ぶ宿だ。</p>
<h2>🚌 リゾートまでの数分を、無料送迎がつなぐ — Erusa Rusutsu</h2>
<p><a href="../hotel/erusa-rusutsu.html">Erusa Rusutsu</a>（北海道虻田郡留寿都村）は、ルスツリゾートまで車で約2〜4分の場所にあり、無料送迎が公式案内にある。2025年5月に3棟同時に開いた一棟貸しで、3LDK・120㎡に定員6名。洗面所の奥にフィンランドHARVIA製ストーブのプライベートサウナが入っている。ゲレンデ側の宿ではないぶん、リゾートと棟の往復を送迎が埋める形だ。ロウリュと水風呂は公式発表で明記を確認できていない。</p>
<h2>🚃 特急の到着に合わせる共同バス — 城崎温泉 三木屋</h2>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>（兵庫県豊岡市城崎町湯島）はJR城崎温泉駅から徒歩約15分。そのうえで、12:30〜18:00到着の特急に合わせた共同送迎バスがあると公式の交通案内に出ている。サウナがあるのは全16室のうち特別室22号室だけで、106㎡の和洋室に青森ヒバの浴槽とスチームサウナルームが付く。ドライではなく蒸気の熱で、部屋の湯は温泉水ではなく沸かし湯。城崎の外湯巡りの合間に部屋へ戻って蒸される、という使い方がこの宿の形になる。</p>
<h2>🫒 迎えは13時〜14時だけ、それでも島では効く — ヴィラバージンバレー淡路</h2>
<p><a href="../hotel/villa-virgin-valley-awaji.html">美食とオリーブの宿 ヴィラバージンバレー淡路</a>（兵庫県淡路市楠本）は、大磯港と淡路ICのバス停への送迎が13時〜14時の迎えのみと、運営ページに条件まで書かれている。帰りの送りはない。チェックインは園内のレストランで受け付け、全4棟に専用サウナとプライベートプールがあり、ロウリュのアロマは園のオリーブを使う。料金は90,000円〜／棟（1名あたり22,500円〜・4名利用時の換算）を確認済みだ。迎えの1時間に旅程を合わせられるかどうかが、この宿を選ぶ分かれ目になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>熱海風雅の無料送迎は要予約です。予約なしで来宮駅に行っても、車は来ません。</li>
<li>三木屋の共同送迎バスは12:30〜18:00到着の特急に合わせた運行です。それ以外の時刻は徒歩約15分が前提になります。</li>
<li>ヴィラバージンバレー淡路の送迎は13時〜14時の迎えのみで、帰路の送りはありません。</li>
<li>Erusa Rusutsuの送迎はルスツリゾートとの往復が案内の中心です。駅からの送迎とは読み替えないでください。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。送迎が公式に確認できた4軒だけを集めました。来宮駅から無料送迎（要予約）の熱海風雅、ルスツリゾートまで無料送迎の一棟貸し、特急に合わせた共同バスがある城崎の旅館、バス停への迎えが13時〜14時だけの淡路のヴィラ。無料・要予約・時間限定の条件差を開示しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/full-trio-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="late-checkout-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'特集（(\d+)本）')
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
