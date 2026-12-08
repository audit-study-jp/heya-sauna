#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='niseko-rusutsu-sauna-rooms'
TITLE='ニセコ・ルスツのサウナ付きの宿4軒｜ゲレンデのあと、部屋と棟で入る熱'
H1='ニセコ・ルスツのサウナ付きの宿4軒 — 雪のあとに、そのまま熱へ'
DESC='北海道のニセコ町と留寿都村で、客室・棟のサウナが公式に確認できた4軒を紹介。2025年12月に客室サウナを新設したニセコのスイート、ゲレンデ至近の会員制キャビン、ルスツリゾートから車で数分の一棟ヴィラ、最上階側スイートのバレルサウナ。水風呂とロウリュの確認状況は宿ごとに分けて書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"ニセコ・ルスツのサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ ニセコ・ルスツのサウナ付きの宿</p>
<h1>ニセコ・ルスツのサウナ付きの宿4軒 — 雪のあとに、そのまま熱へ</h1>
<p class="meta">掲載は、北海道虻田郡ニセコ町と留寿都村で客室・棟のサウナが公式に確認できた4軒だけです（2026年12月9日時点）。北海道全体の宿は<a href="hokkaido-tohoku-sauna-rooms.html">北海道・東北地方で客室サウナ付きの宿を選ぶ</a>にもあります。先に断っておくと、水風呂とロウリュまで文章で確認できたのはルスツリゾートのウェルネスルームだけ。残る3軒は「熱があること」は確かでも、冷まし方は確認中という宿です。</p>
<p class="lead">滑り終えてブーツを脱ぎ、濡れたウェアを乾かす前に、まず熱へ入る。ゲレンデの大浴場へ並び直す代わりに、部屋のドアと棟の玄関の内側で一巡が始まる——その形が、この2つのスキーエリアでは4軒だけ確認できました。</p>
<h2>🎿 2025年12月、客室にサウナが新しく入った — ニセコノーザンリゾート・アンヌプリ</h2>
<p><a href="../hotel/niseko-northern-annupuri.html">ニセコノーザンリゾート・アンヌプリ</a>（ニセコ町）のサウナ付きは、2025年12月のリニューアルで新設されたデラックススイートルーム（60㎡）に限る。運営発表では、水風呂として使える十分な大きさのバスタブを備えたバスルームと説明されている。専用の水風呂槽ではなく、湯船に水を張る方式だ。ロウリュと外気浴の明記は公式で確認できていない。アンヌプリのゲレンデを抱えるリゾートホテルで、滑って、部屋へ戻って、そのまま熱へ入れる動線がこの宿の芯になる。</p>
<h2>🌲 ゲレンデ至近に黒いキャビンが並ぶ会員制 — SANU 2nd Home ニセコ1st</h2>
<p><a href="../hotel/sanu-niseko-1st.html">SANU 2nd Home ニセコ1st</a>は、SANUが北海道に初めて出した拠点で、2025年11月30日に開業した。建物はSANU CABIN MOSS Largeの4室で、全室にプライベートサウナが付く。天窓付きの風呂とベランダは運営発表に出ている一方、熱源・方式と水風呂は確認中。ここは通常の宿泊施設ではなく会員制セカンドホームの拠点なので、利用の形そのものが他の3軒と違う。チェックインは15時から24時、チェックアウトは11時である。</p>
<h2>🏠 リゾートから車で2〜4分、120㎡を6名で使う — Erusa Rusutsu</h2>
<p><a href="../hotel/erusa-rusutsu.html">Erusa Rusutsu</a>（留寿都村）は、ルスツで初めてのサウナ付き一棟ヴィラとして2025年5月に3棟同時に開いた。3LDK・120㎡に最大6名が泊まれ、洗面所の奥にフィンランドHARVIA製ストーブのプライベートサウナが入る。ルスツリゾートまでは車で約2〜4分で、無料送迎もあるそうです。ロウリュ、水風呂、外気浴は公式発表と施設情報のどちらでも明記を確認できなかった。ゲレンデの宿ではなく別荘側に泊まる滞在で、熱は棟の中、雪遊びは車で数分先、と役割が分かれている。</p>
<h2>🛢️ バレルと五右衛門風呂スタイルの水風呂 — ルスツリゾートホテル ウェルネスルーム</h2>
<p><a href="../hotel/rusutsu-resort-wellness.html">ルスツリゾートホテル ウェルネスルーム</a>（留寿都村字泉川）は、同じ留寿都でも泊まり方が正反対だ。大きなリゾートホテルの客室にバレルサウナが入り、HARVIA製ストーブでアロマオイルのロウリュができる。冷ましは深さのある五右衛門風呂スタイルの水風呂で、休む場所は屋外ソファとスイングベンチ。4軒の中で、熱・水・休の3つが文章でそろって確認できるのはここだけである。対象はウェルネスルーム スイートという客室タイプに限られ、16歳以上の大人を対象に設計されている点も予約前に押さえたい。雪を見ながら屋外のベンチで冷ます時間は、この部屋でしか作れない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>専用の水風呂が確認できるのはルスツリゾートの五右衛門風呂スタイルだけです。ニセコノーザンはバスタブを水風呂として使う方式、SANUとErusaは水風呂の明記が確認中です。</li>
<li>ロウリュ可が確認できるのもルスツリゾートだけ（アロマオイル使用可）。他の3軒は確認中と施設ページに書いています。</li>
<li>SANUニセコ1stは会員制セカンドホームの拠点です。一般の宿泊予約とは利用の形が違います。</li>
<li>雪の季節の宿は<a href="snow-season-sauna-rooms.html">雪の季節に行きたいサウナ付きの宿</a>、札幌側の温泉地は<a href="jozankei-sauna-rooms.html">定山渓のサウナ付きの宿</a>にあります。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。ニセコ町と留寿都村で客室・棟のサウナが確認できた4軒だけを集めました。2025年12月に客室サウナを新設したニセコのスイート、ゲレンデ至近の会員制キャビン、リゾートから車で数分の一棟ヴィラ、バレルと五右衛門風呂スタイルの水風呂があるルスツのスイート。水風呂とロウリュの確認状況は宿ごとに分けています。</p></div>\n'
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
