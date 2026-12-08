#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='osaka-city-sauna-rooms'
TITLE='大阪市のサウナ付きの宿8軒｜繁華街の部屋サウナから一軒家・屋上テントまで'
H1='大阪市のサウナ付きの宿8軒 — 街の真ん中で、熱の置き場所が8通りある'
DESC='大阪市内で客室・棟・館内のサウナが公式に確認できた8軒を紹介。全室サウナの南港リゾート、15℃の水風呂がある道頓堀の客室サウナ、最大16名の一軒家、137㎡の一棟貸し、USJ近くのヴィラ。客室にない2軒（屋上テント／館内別室）は形の違いを分けて書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"大阪市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 大阪市のサウナ付きの宿</p>
<h1>大阪市のサウナ付きの宿8軒 — 街の真ん中で、熱の置き場所が8通りある</h1>
<p class="meta">掲載は、大阪市内でサウナが公式に確認できた8軒だけです（2026年12月9日時点）。大阪府全体の宿は<a href="osaka-sauna-rooms.html">大阪で客室サウナ付きの宿を選ぶ</a>にもあります。先に線を引いておくと、客室の中にサウナがあるのは6軒。残る2軒は、屋上のテントサウナと館内の別室サウナで、部屋を出る形です。その2軒は最後に分けて紹介します。</p>
<p class="lead">道頓堀で夕食を終えて、エレベーターを上がればもう熱の前。温泉地へ移動しなくても、大阪市内では「部屋に戻る」と「サウナに入る」が同じ動作になる宿が6軒あります。残りの2軒も、屋上と館内という別の形で街の中に熱を持っています。</p>
<h2>🌆 全16室に専用サウナ、水風呂も全室 — CANALIS Baycourt Resort &amp; Spa Residence（南港）</h2>
<p><a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort &amp; Spa Residence</a>（住之江区・南港）は、全16室・5タイプの全てに専用サウナがあり、水風呂も全室にある。客室タイプを選ぶ段階でサウナの有無を考えなくていいのが、この宿の分かりやすさだ。公式の客室一覧で確認した料金は13,950円〜／室（基本室料・税込、人数加算・宿泊税別）。ロウリュの可否は公式で確認できていない。ベイエリアの大きな建物の中で、熱と水が部屋の設備として最初からそろっている。</p>
<h2>🌡️ 水風呂15℃とロウリュの明記 — 道頓堀クリスタルホテルⅡ 別館</h2>
<p><a href="../hotel/dotonbori-crystal2-bekkan.html">道頓堀クリスタルホテルⅡ 別館</a>（中央区・道頓堀）のサウナ付き客室プランは、客室サウナにロウリュの明記があり、水風呂は15℃と数字まで公式に出ている。最大4名まで泊まれる客室で、繁華街の宿としては熱・水の情報が具体的な部類に入る。道頓堀の食事のあと、移動なしで部屋の熱へ入れる距離感が売りになる。</p>
<h2>🛢️ バレルのスイートと「人間洗濯機」ルーム — 道頓堀クリスタルホテルⅢ</h2>
<p><a href="../hotel/dotonbori-crystal3.html">道頓堀クリスタルホテルⅢ</a>（中央区・道頓堀）の対象は「サウナ＆人間洗濯機ルーム」。客室にバレルサウナが入り、ロウリュの明記がある。定員は1〜8名と幅広く、スイートルームとしての広さが前提のタイプだ。水風呂の明記は公式で確認できていない——15℃と数字が出ているのはⅡ別館だけなので、取り違えないようにしたい。同じ道頓堀で、Ⅱは水の数字、Ⅲはバレルと広さ、と選ぶ理由が分かれる。</p>
<h2>🏠 最大16名・4LDKの一軒家にプライベートサウナ — eni.suite tennoji（天王寺）</h2>
<p><a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a>（阿倍野区・天王寺エリア）は、一軒家全体（4LDK・最大16名）にプライベートサウナがある貸し方で、ホテルの客室とは滞在の形が違う。水風呂があり、製氷機で氷を入れられる。公式料金は40,000円／泊〜。ロウリュの可否は確認中だ。大人数で家ごと借りて、熱と水をグループの中で回す滞在になる。</p>
<h2>🏯 137㎡・3階建ての一棟全体が蒸風呂邸 — 今昔荘 大阪 通天閣 －蒸風呂邸－</h2>
<p><a href="../hotel/konjakuso-tsutenkaku.html">今昔荘 大阪 通天閣 －蒸風呂邸－</a>（西成区・通天閣エリア）は、137㎡・3階建ての一棟全体（最大12名）に宿泊者専用の貸切サウナがある。水風呂もあり、と公式に出ている。ロウリュの可否は確認中。通天閣のふもとで、町家のような一棟を丸ごと使い、熱は棟の中に置く形だ。</p>
<h2>🎢 USJ近くの桜島、一棟貸しに棟専用サウナ — Universal front villa Sanrriott（SOUTH Villa）</h2>
<p><a href="../hotel/sanrriott-south-villa.html">Universal front villa Sanrriott（SOUTH Villa）</a>（此花区・桜島）は、一棟貸切のSOUTH Villaに棟専用サウナがある。最大12名。水風呂とロウリュの可否は公式で確認できていない。パークで一日遊んだあと、移動の疲れを棟の中の熱でほどく使い方が合う立地だ。</p>
<h2>⛺ 部屋にはない2軒 — 屋上テントと館内別室</h2>
<p><a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（港区・大阪港）のサウナは屋上のテントサウナで、宿泊者限定・貸し切り・事前予約制（予約は電話）。水風呂はなく、公式ではクールダウン用にヘッドシャワーを案内している。<a href="../hotel/sakura-garden-hotel-osaka.html">SAKURA GARDEN HOTEL</a>（都島区・桜ノ宮）は館内の別室にある宿泊者限定のプライベートサウナで、客室にサウナがある宿ではない。どちらも「部屋を出て入る」形なので、客室型と比べるときはこの違いを先に押さえたい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>客室・棟の中にサウナがあるのは6軒です。HOTEL SAILSは屋上テント（予約は電話）、SAKURA GARDEN HOTELは館内別室です。</li>
<li>水風呂の数字まで確認できるのは道頓堀クリスタルホテルⅡ別館の15℃だけ。Ⅲの水風呂は確認中です。</li>
<li>ロウリュ可の明記があるのは道頓堀の2軒だけ。他の軒は確認中と施設ページに書いています。</li>
<li>料金が公式に確認できたのはCANALIS（13,950円〜／室）とeni.suite tennoji（40,000円／泊〜）だけです。単位が違うので単純比較はできません。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。大阪市内でサウナが確認できた8軒だけを集めました。全室サウナで水風呂も全室の南港、15℃の水風呂がある道頓堀の客室、最大16名の一軒家、137㎡の一棟貸し、USJ近くのヴィラ。客室にない屋上テントと館内別室の2軒は形の違いを分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/niseko-rusutsu-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="niseko-rusutsu-sauna-rooms.html">'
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
