#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='iwate-sauna-rooms'
TITLE='岩手で客室サウナ付きの宿を選ぶ｜盛岡・花巻・遠野・岩泉の4軒'
DESC='岩手県内の客室サウナ掲載4軒（盛岡のHOTEL MAZARIUM、花巻のKumo Lodge、遠野のLien遠野、岩泉のCYMBALS）を公式確認できた事実だけで比べます。水風呂と外気浴テラスまで客室で完結するサウナツイン、湖畔の古民家一棟貸し、サウナ小屋体験の古民家、タイプでサウナの形が変わる体験型リゾート。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"岩手で客室サウナ付きの宿を選ぶ — 盛岡・花巻・遠野・岩泉の4軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"岩手で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>岩手で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。東北地方全体の全軒は<a href="../area/tohoku.html">東北地方の宿一覧</a>にあります。</p>
<p class="lead">岩手県内で客室サウナを確認できた掲載は<strong>4軒</strong>。盛岡・花巻・遠野・岩泉に1軒ずつです。県庁所在地の駅前にして水風呂と外気浴テラスまで部屋で完結するホテル、湖畔の古民家の一棟貸し、サウナは小屋の体験として切り分けた古民家、部屋タイプでサウナの形そのものが変わるリゾート。同じ「岩手のサウナ付きの宿」でも、中身はかなり違います。</p>
<h2>盛岡の街中で: 熱・水・外気浴が客室とテラスで完結する</h2>
<p><a href="../hotel/hotel-mazarium.html">HOTEL MAZARIUM</a>（盛岡市・盛岡バスセンター直結）の対象は客室「サウナツイン」です。客室25㎡に、四方を壁で囲まれた吹き抜けのプライベート外気浴テラス16㎡が付きます。フィンランド式サウナはセルフロウリュができ、水風呂もあります。部屋で熱を受けて、水で締めて、テラスで風に当たって、また部屋に戻る。この宿では大浴場へ降りる必要がありません。サウナツインはドリンク無料の仕様で、館内の大浴場「KANAN SPA」にもセルフロウリュ式サウナと地下水の水風呂があるので、気分で使い分けることもできます。先に書いておくと、サウナが付くのはサウナツインだけです。他の客室タイプには付きません。</p>
<h2>岩泉で: 部屋タイプでサウナの形が変わる体験型リゾート</h2>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS（シンバルス）</a>（下閉伊郡岩泉町）は、2016年の台風で被災した「ふれあいランド岩泉」が2025年4月に生まれ変わった体験型リゾートで、道の駅いわいずみに隣接します。サウナ付きは2タイプ。客室「andtime」は室内サウナに人工温泉の露天風呂まで付く組み合わせで、グランピング2タイプはバレルサウナとジャグジーバスです。アメニティにはサウナポンチョとサウナマットが入っています。注意点は2つ。THE MOMENT・THE UREIRA・リノベコには公式のお部屋ページにサウナの記載がないこと、そしてロウリュと水風呂は公式ページで確認できていないことです。水風呂前提の人は、予約前に施設へ確認してください。岩泉は日本三大鍾乳洞・龍泉洞の町でもあります。</p>
<h2>花巻の湖畔で: 古民家を丸ごと借りる</h2>
<p><a href="../hotel/kumo-lodge-hanamaki.html">Kumo Lodge</a>（花巻市）は、湖畔の古民家の一棟貸しです。公式のSTAYページには「Sauna」の独立した項があり、プライベートサウナの完備が明記されています。新しいヴィラの均一な設備ではなく、建物に重なった時間ごと借りる滞在で、グループの拠点にもなります。ただし、水風呂・ロウリュ・外気浴の仕様は公式で確認できていません。熱のあとの冷やし方にこだわる人は、予約前に公式サイトで確認を。</p>
<h2>遠野で: サウナは部屋付きではなく、小屋の体験として</h2>
<p><a href="../hotel/lien-tono.html">Lien遠野</a>（遠野市）は、先に区別をはっきり書きます。この宿のサウナは客室内ではなく、敷地のサウナ小屋の体験で、宿泊とは別料金です。宿泊は築70年の古民家を1日1組で借りる形で、料金は公式の料金表で1泊2名まで26,000円（土曜・繁忙期28,000円）と明快です。焚き火と星空と熱を同じ夜にまとめられるのが、この宿らしさだ。部屋の中で完結するサウナを求めるなら、上の3軒から選んでください。</p>
<h2>選び方: 完結度か、タイプの選択肢か、貸切の広さか、体験の物語か</h2>
<ul class="check">
<li>熱・水・外気浴まで部屋とテラスで完結させたいなら、HOTEL MAZARIUMのサウナツイン。対象はこのタイプだけです。</li>
<li>室内サウナ＋露天風呂か、バレルサウナ＋ジャグジーかを選びたいならCYMBALS。ロウリュと水風呂は未確認です。</li>
<li>古民家を一棟で借りて、人数のある滞在の拠点にしたいならKumo Lodge。水まわりの仕様は事前確認を。</li>
<li>民話の里で焚き火と星空のある夜に熱を入れたいならLien遠野。サウナ小屋体験は別料金で、客室内サウナではありません。</li>
</ul>
<p>岩手県内の一覧は<a href="../area/tohoku/iwate.html">岩手県の宿一覧</a>、東北地方全体は<a href="../area/tohoku.html">東北地方の客室サウナ付きホテル一覧</a>へ。東北地方をまとめた<a href="hokkaido-tohoku-sauna-rooms.html">北海道地方・東北地方で客室サウナ付きの宿を選ぶ</a>、隣県は<a href="miyagi-sauna-rooms.html">宮城で客室サウナ付きの宿を選ぶ</a>と<a href="fukushima-sauna-rooms.html">福島で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">岩手で客室サウナ付きの宿を選ぶ — 盛岡・花巻・遠野・岩泉の4軒</a></h3><p>エリア深掘り。岩手県内の掲載4軒を比べました。水風呂と外気浴テラスまで客室で完結する盛岡のHOTEL MAZARIUM、タイプでサウナの形が変わる岩泉のCYMBALS、湖畔の古民家一棟貸しKumo Lodge、サウナ小屋体験のLien遠野です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/ehime-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
