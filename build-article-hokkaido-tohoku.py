#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 北海道地方・東北地方深掘り（施設追加第6便と連動）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/loyly-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
TITLE='北海道地方・東北地方で客室サウナ付きの宿を選ぶ — 定山渓の集中と、東北地方の一棟貸し'
DESC='北海道地方17軒・東北地方14軒まで増えた客室サウナ付きの宿を、公式確認ベースで整理。定山渓に第一寶亭留グループ4軒が集中する理由、湖の水・湧き水・地下水という「水の出どころ」の違い、東北地方の一棟貸し型の選び方を解説します。'
SLUG='hokkaido-tohoku-sauna-rooms'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":TITLE,"item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">北海道地方・東北地方で客室サウナ付きの宿を選ぶ</span></nav>
<h1>{TITLE}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">北海道地方は<strong>17軒</strong>、東北地方は<strong>14軒</strong>まで増えました。北のエリアの選び方は、本州の都市型とは少し違います。合言葉は「水の出どころ」と「建物の形」。洞爺湖の水、利府の湧き水、蔵や古民家という建物の個性が、そのままサウナの個性になっています。この記事は掲載31軒の公式確認できた事実だけで整理しています。</p>
<h2>定山渓に4軒が集中する理由</h2>
<p>今回の追加で、札幌の奥座敷・定山渓には第一寶亭留グループの4軒が並びました。<a href="../hotel/suizan-tei-jozankei.html">翠山亭</a>（サウナ＆展望風呂付洋室75㎡）、<a href="../hotel/club-jozankei.html">翠山亭倶楽部定山渓</a>（個室サウナ付スイート110㎡）、<a href="../hotel/kuriya-suizan.html">厨翠山</a>（檜内風呂＆サウナ付特別客室122㎡）、<a href="../hotel/suigan-honkan.html">翠巌 本館</a>（公式に「サウナ付きの客室」と明記）。同じグループ・同じ温泉地で比べられるため、「本家か、倶楽部の静けさか、料理宿の広さか」という選び方ができます。大型の<a href="../hotel/milione-jozankei.html">万世閣ミリオーネ</a>（最上階・テラスに水風呂）を加えると、定山渓だけで5軒の比較が成立します。</p>
<h2>「水の出どころ」で選ぶ北海道地方</h2>
<ul>
<li><a href="../hotel/toya-manseikaku.html">洞爺湖万世閣</a> — テラスの水風呂は洞爺湖の水のかけ流し。展望サウナは90℃まで調節可・セルフロウリュ可です。</li>
<li><a href="../hotel/yumoto-noboribetsu.html">ホテルゆもと登別</a> — 水風呂ではなく湯の側が主役。掛け流しの硫黄泉とセルフロウリュの特別室（70㎡）で、運営発表は「登別エリア初」と説明しています。</li>
<li><a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a> — 最大100℃・セルフロウリュ可。ただしサウナ付の明記はEタイプ、水風呂はAタイプと、タイプで設備が分かれます。</li>
<li><a href="../hotel/classe-hotel-otaru.html">小樽朝里クラッセホテル</a> — ［fooga］2室限定の低温サウナ（1〜2人用）＋室内温泉。強い熱ではなく、長く入る熱を選ぶ人向けです。</li>
<li><a href="../hotel/niseko-northern-annupuri.html">ニセコノーザンリゾート・アンヌプリ</a> — 2025年12月新設のサウナ付きスイート（60㎡）。水風呂は専用槽ではなくバスタブの利用です。</li>
</ul>
<h2>東北地方は「一棟貸し」と「蔵・古民家」が主役</h2>
<ul>
<li><a href="../hotel/musiro-yokote.html">MUSIRO STAY＆SAUNA（横手）</a> — 蔵を改修した1日1組の一棟貸切。この1軒で秋田県の空白が解け、当サイトの空白県は和歌山のみになりました。</li>
<li><a href="../hotel/kumo-lodge-hanamaki.html">Kumo Lodge（花巻）</a> — 湖畔の古民家一棟貸し（最大10名）。公式がSaunaを独立項目で案内しています。</li>
<li><a href="../hotel/lien-tono.html">Lien遠野</a> — 注意点をはっきり書きます。サウナは客室内ではなく、敷地のサウナ小屋の体験（別料金）です。築70年の古民家と焚き火・星空が主役の宿として選んでください。</li>
<li><a href="../hotel/sou-rifu.html">SOU. -SAUNA&HOTEL-（利府）</a> — 薪サウナに湧き水の水風呂。サウナ棟と宿泊棟が分かれた1日1組です。</li>
<li><a href="../hotel/sauna-cottage-akiu.html">サウナコテージ秋保</a> — フィンランド式約80℃・ロウリュ可、チラー付き水風呂。ただし水風呂は12〜3月に休止します。行く季節で判断が変わる宿です。</li>
<li><a href="../hotel/echo-yonezawa.html">ECHō（米沢）</a> — 一棟貸しの両棟にHARVIAサウナと水風呂。棟選びで外さない設計です。</li>
<li><a href="../hotel/kanon-soma.html">碧ノ音（相馬）</a> — 全8室にサウナ・露天風呂・陶器風呂。陶器風呂は水風呂にも使えます。</li>
<li><a href="../hotel/lakehide-konan.html">Lakehide Konan（猪苗代湖畔）</a> — 最大12名・定員5名のサウナ。グループの湖畔滞在向けです。</li>
<li><a href="../hotel/rmogami-tozawa.html">R;MOGAMI（戸沢村）</a> — 公式料金は9,000円台からと入口が広い一方、タイプ別のサウナ有無は個別確認が必要です。分からない点は分からないと書くのが、この宿の正しい紹介です。</li>
</ul>
<h2>北のエリアでの予約の順番</h2>
<ol>
<li>温泉地（定山渓・登別・洞爺）か、一棟貸し（東北地方型）かを先に決める</li>
<li>施設ページのスペック表で、水風呂の形（湖の水／湧き水／チラー／バスタブ代用／休止期間）を確認する</li>
<li>タイプ限定の宿は、対象客室の名前までメモして公式サイトで空室を見る</li>
</ol>
<p>一覧は<a href="../area/hokkaido.html">北海道地方の客室サウナ付きホテル一覧</a>と<a href="../area/tohoku.html">東北地方の客室サウナ付きホテル一覧</a>にあります。水風呂の見方を先に固めたい人は<a href="cold-water-bath-guide.html">水風呂ガイド</a>もどうぞ。</p>
</main>
"""
with io.open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8') as fh: fh.write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
idx=open(BASE+'index.html',encoding='utf-8').read()
card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">北海道地方・東北地方で客室サウナ付きの宿を選ぶ — 定山渓の集中と、東北地方の一棟貸し</a></h3><p>エリア深掘り。北海道地方17軒・東北地方14軒を、湖の水・湧き水という「水の出どころ」と、蔵・古民家の一棟貸しという建物の形で整理しました。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/hakone-yugawara-sauna-rooms.html">'
assert anchor in idx
idx=idx.replace(anchor, card+anchor,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('index+sitemap updated')
