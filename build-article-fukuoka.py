#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='fukuoka-sauna-rooms'
TITLE='福岡で客室サウナ付きの宿を選ぶ｜天神・博多・中洲の都市型4軒と、糸島の貸切ヴィラ4軒'
DESC='福岡県内の客室サウナ掲載8軒（福岡市内の都市型4軒と糸島の貸切ヴィラ4軒）を、公式確認できた事実だけで場所と形で分けて比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"福岡で客室サウナ付きの宿を選ぶ — 天神・博多・中洲の都市型4軒と糸島の貸切ヴィラ4軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"福岡で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>福岡で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。九州全体のまとめは<a href="kyushu-okinawa-sauna-rooms.html">九州・沖縄で客室サウナ付きの宿を選ぶ</a>にもあります。</p>
<div class="conclusion">福岡県内で客室サウナを確認できた掲載は<strong>8軒</strong>です。内訳は二つに分かれます。福岡市内は、天神の9HOTEL TENJIN、博多のHOTEL GREAT MORNING、中央区のHotel Mei、中洲のhotel Giraffe Nakasu 白の4軒で、街に泊まって部屋の中で完結する都市型。もう一方は糸島の貸切ヴィラ4軒で、海側へ出て一棟を丸ごと使う形です。まず「市内で済ませるか、糸島まで出るか」で分けるのが順番です。</div>
<h2>天神・博多・中央区: 街のホテルで部屋の中に熱がある3軒</h2>
<p><a href="../hotel/9hotel-tenjin.html">9HOTEL TENJIN</a>は全10室・5タイプの小さなホテルで、サウナが付くのはデラックスツイン／デラックスクイーン（各24㎡）。公式に「好きな時間に好きなだけ、温度調整可能」とあり、夜に天神で食事をして戻ってから、もうひと汗かけるのがこの部屋の使い方です。別途1階に予約制のプライベートサウナ（宿泊者1時間3,000円）もあります。ロウリュと水風呂は公式記載がなく未確認です。</p>
<p><a href="../hotel/hotel-mei-fukuoka.html">Hotel Mei</a>は客室タイプ名がそのまま「SAUNA」（26.56㎡・2名）で、公式の設備欄にサウナ・水風呂・ととのい椅子が並びます。市内の掲載では、熱と水と椅子の3点が最初から揃っているのがここだけです。ロウリュと外気浴は確認中としています。</p>
<p><a href="../hotel/hotel-great-morning.html">HOTEL GREAT MORNING</a>は博多区店屋町のSuite（60㎡）に個室岩盤サウナが付きます。高温のドライサウナとは別物なので、熱さの種類で選ぶならここは「岩盤でじっくり」の側です。無風の冷暖システム「F-CON」など、眠る環境側に寄せた設計が公式の主軸になっています。</p>
<h2>中洲: 客室ではなく館内貸切という形の1軒</h2>
<p><a href="../hotel/giraffe-nakasu-haku.html">hotel Giraffe Nakasu 白</a>は、サウナが客室ではなく館内の完全予約制プライベートサウナ（宿泊とは別料金）です。その代わり水風呂は天然地下水。中洲で夜を過ごして、予約した時間だけ貸切で入る、という組み立てになります。客室サウナそのものを探している人は、上の3軒が対象です。</p>
<h2>糸島: 一棟貸しで、熱の置き場所が4軒とも違う</h2>
<p>糸島の4軒は全て貸切ヴィラですが、サウナの置き場所がばらばらです。<a href="../hotel/star-seven-itoshima.html">Star-Seven糸島</a>は志摩芥屋の1日1組ヴィラで、2階ルーフトップにフィンランド式バレルサウナがあり、セルフロウリュと外気浴ができます（水風呂は公式明記がなく確認中）。<a href="../hotel/code-rooms-itoshima.html">CODE ROOMS ITOSHIMA</a>はテラスにバレルサウナと水風呂が並び、ウッドデッキで外気浴まで、動線が外で完結します。</p>
<p><a href="../hotel/coco-villa-itoshima.html">COCO VILLA 糸島</a>は公式の仕様表で中身が全部読める棟で、HARVIA製サウナ・チラー付き水風呂（1名用）・セルフロウリュ・外気浴が項目ごとに明記されています。水の冷たさが機械で保たれる仕様です。<a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>は犬と泊まれる貸切で、100℃を超えるスクエア型サウナと特注のアイスバス、外気浴チェアを備え、価格は66,000円〜／棟（素泊まり・1〜6名、公式表示）。糸島4軒の中で、犬連れという条件と価格の明示が両方あるのはここです。</p>
<h2>選び方: 「街で完結」か「海側で一棟」か、水の作り方も見る</h2>
<ul class="check">
<li>市内3軒は移動ゼロで部屋の中で完結する形。出張や遠征の夜に組み込むならこちらです。</li>
<li>水風呂まで公式確認できる市内の掲載はHotel Meiのみ。9HOTEL TENJINは水風呂・ロウリュとも未確認なので、重視する人は予約前に施設へ確認を。</li>
<li>糸島では水の作り方が分かれます。チラー付きはCOCO VILLA、アイスバスは愛犬と貸切サウナヴィラ、CODE ROOMSはテラスの水風呂。Star-Sevenは水風呂が確認中です。</li>
<li>岩盤サウナ（GREAT MORNING）と高温ドライは熱の種類が違います。温度で選ぶ人はここを取り違えないように。</li>
</ul>
<p>福岡県内の一覧は<a href="../area/kyushu/fukuoka.html">福岡県の宿一覧</a>、九州全体は<a href="../area/kyushu.html">九州の客室サウナ付きホテル一覧</a>へ。犬と泊まれる掲載だけを集めた<a href="pet-friendly-sauna-rooms.html">犬と泊まれる客室サウナ付きの宿</a>もあります。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">福岡で客室サウナ付きの宿を選ぶ — 天神・博多・中洲の都市型4軒と糸島の貸切4軒</a></h3><p>エリア深掘り。福岡県内の掲載8軒を、市内の都市型と糸島の貸切ヴィラに分けて比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/nagano-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
