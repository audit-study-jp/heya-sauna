#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='niigata-sauna-rooms'
TITLE='新潟で客室サウナ付きの宿を選ぶ｜月岡温泉の旅館、妙高の全棟サウナ、十日町の古民家、市内のヴィラ'
DESC='新潟県内の客室サウナ掲載5軒（月岡温泉の華鳳、妙高のHOTEL SOBOKUとサウナイン新潟妙高高原、十日町の里山十帖 THE HOUSE SEN、新潟市内のTOVILLA STAY 新潟本町）を、公式確認できた事実だけで場所と形で分けて比べます。対象客室が限られる宿や水風呂の確認状況もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"新潟で客室サウナ付きの宿を選ぶ — 月岡温泉の旅館、妙高の全棟サウナ、十日町の古民家、市内のヴィラ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"新潟で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>新潟で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。中部地方全体のまとめは<a href="../area/chubu.html">中部地方の客室サウナ付きホテル一覧</a>にもあります。</p>
<p class="lead">新潟県内で客室サウナを確認できた掲載は<strong>5軒</strong>です。並べると形がばらばらで、まず行き先の町で分けるのが早いです。月岡温泉は旅館の客室（<a href="../hotel/kahou-tsukioka.html">白玉の湯 華鳳</a>）、妙高は全棟サウナ付きのヴィラ（<a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>）と2室限定の専門宿（<a href="../hotel/sauna-in-myoko.html">サウナイン新潟妙高高原</a>）、十日町はサウナが2つある古民家（<a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>）、新潟市内は10名定員のヴィラ型（<a href="../hotel/tovilla-niigata-honcho.html">TOVILLA STAY 新潟本町</a>）。温泉地で湯とセットにするか、山の冷たい空気で外気浴をするか、市内で食事と組み合わせるかで選んでください。</p>
<h2>月岡温泉: 旅館の客室に、チラー付き水風呂まで揃う1軒</h2>
<p><a href="../hotel/kahou-tsukioka.html">白玉の湯 華鳳</a>の対象は「露天風呂・サウナ水風呂付和ベッドルーム」（2025年8月リニューアル・約63㎡）と、同仕様の離れ（貴賓室）タイプです。セルフロウリュができるドライサウナに、チラー完備で約16℃を常時維持する水風呂、展望露天風呂までが客室側に揃います。温泉地の旅館なので、夕食後に大浴場へ降りる必要はなく、部屋着のまま熱へ入って、冷たい槽で締めて、そのまま布団へ行けます。サウナの定員は3名です。他の客室にはサウナは付かないので、予約は客室タイプ名で確認してください。</p>
<h2>妙高: 全9棟サウナ付きのSOBOKUと、2室だけのサウナイン</h2>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>は全9棟すべてにプライベートサウナがあり、棟選びでサウナの有無を悩まなくて済みます。水風呂には氷が入り、セルフロウリュにはよもぎパックを使うという、妙高の山らしい仕様です。外気浴はテラスで、雪国の冷えた空気に当たれます。広さ・定員は公式確認が取れていないため、予約時に確認してください。もう1軒の<a href="../hotel/sauna-in-myoko.html">サウナイン新潟妙高高原</a>は対照的で、客室サウナがあるのは「永久」と「永遠」の2室だけと公式FAQが明記しています。水風呂・ロウリュ・外気浴の仕様は公式明記を確認できていないため、当サイトでは確認中として載せている。同じ妙高でも、全棟完備で選ぶか、2室を狙って取るかで予約の組み立てが変わります。</p>
<h2>十日町: 古民家1棟にサウナが2つ、地下水の水風呂</h2>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>は1日1組の古民家一棟貸しで、サウナは建物内と屋外の2か所、それぞれに地下水かけ流しの水風呂（夏期約16〜17℃）が付きます。セルフロウリュも可能です。室内の熱と屋外の熱を行き来して、かけ流しで温まりにくい水に浸かる——都市型の客室サウナとはまるで別の体験です。価格は運営発表で4名利用時1名17,069円〜と出ていますが、人数と季節で変わります。外気浴専用スペースの公式明記は確認できていないため、確認中としています。</p>
<h2>新潟市内: 本町通のヴィラ型、スイートは定員10名</h2>
<p><a href="../hotel/tovilla-niigata-honcho.html">TOVILLA STAY 新潟本町</a>は新潟市中央区・本町通の全6室のヴィラ型宿で、サウナがあるのはスイートルーム（room E・F）です。各定員10名の部屋にプライベートサウナと外気浴があり、2026年5月30日にグランドオープンした新しい施設です（運営発表）。商店街の残る本町にあり、食事は街で済ませて、締めを部屋のサウナにする組み立てができます。水風呂とロウリュの仕様は公式確認が取れていないため確認中です。サウナ付きはE・Fの2室だけなので、他の客室では確認が取れていません。</p>
<h2>選び方: 町で分け、対象客室を名指しで確認する</h2>
<ul class="check">
<li>温泉と旅館の夕食まで含めて1泊にしたいなら月岡温泉の華鳳。対象は和ベッドルームと離れ（貴賓室）のみです。</li>
<li>妙高で棟選びに迷いたくないなら全9棟完備のHOTEL SOBOKU。氷入りの水風呂とよもぎパックのロウリュが目印です。</li>
<li>サウナイン新潟妙高高原は「永久」「永遠」の2室だけが対象です。この部屋名で予約してください。</li>
<li>グループで1棟を丸ごと使うなら十日町のTHE HOUSE SEN（サウナ2か所）か、市内のTOVILLA（定員10名）。人数と水の仕様で分けてください。</li>
</ul>
<p>新潟県内の一覧は<a href="../area/chubu/niigata.html">新潟県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の客室サウナ付きホテル一覧</a>へ。雪の季節の使い方は<a href="winter-sauna-rooms.html">冬の客室サウナの楽しみ方</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">新潟で客室サウナ付きの宿を選ぶ — 月岡温泉の旅館、妙高の全棟サウナ、十日町の古民家、市内のヴィラ</a></h3><p>エリア深掘り。新潟県内の掲載5軒を、温泉地の旅館・妙高の2軒・十日町の古民家・市内のヴィラに分けて比べました。対象客室が限られる宿と、水風呂の確認状況もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/miyagi-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
