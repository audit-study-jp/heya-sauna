#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='hiroshima-sauna-rooms'
TITLE='広島で客室サウナ付きの宿を選ぶ｜広島駅徒歩圏の全10室、瀬戸内の島2軒、蔵サウナと吉和のヴィラ'
DESC='広島県内の客室サウナ掲載6軒（広島市内のTOTONOI BASE HIROSHIMAとY-HOTEL、佐木島のINFINITY SETOUCHI、生口島のLEMON FARM GLAMPINGしまなみ、北広島町のhitaru 石橋邸、廿日市市吉和のヴィラマチルダ）を、公式確認できた事実だけで市内・島・山に分けて比べます。オプション料金や対象棟の条件、未確認の項目もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"広島で客室サウナ付きの宿を選ぶ — 広島駅徒歩圏の全10室、瀬戸内の島2軒、蔵サウナと吉和のヴィラ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"広島で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>広島で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。中国地方全体のまとめは<a href="chugoku-shikoku-sauna-rooms.html">中国地方・四国地方で客室サウナ付きの宿を選ぶ</a>にもあります。</p>
<p class="lead">広島県内で客室サウナを確認できた掲載は<strong>6軒</strong>です。広島市内に2軒、瀬戸内海の島に2軒、山側に2軒。市内の2軒は駅徒歩圏で全室・全10室に付くタイプと、対象が2室だけのタイプに分かれます。島の2軒はどちらも船で渡る前提で、1日1組と、レモン畑のグランピングです。山側には、築100年を超える蔵そのものがサウナになる1軒があります。まず「市内で済ませる夜」か「島や山まで行く旅」かで分けてください。</p>
<h2>広島駅徒歩圏: 全10室に客室備え付けのサウナ</h2>
<p><a href="../hotel/totonoi-base-hiroshima.html">TOTONOI BASE HIROSHIMA</a>は、広島市南区京橋町・広島駅徒歩圏のアパートメントホテルで、全10室に客室備え付けのプライベートサウナがあります。公式タイトルにも「プライベートサウナ付の駅近アパートメントホテル」とあります。新幹線で着いた夜、移動なしで部屋のサウナに入れるのがこの宿の形です。アパートメント型なので連泊にも向きます。水風呂・ロウリュ・外気浴は公式で明記を確認できていないため、当サイトでは確認中としています。</p>
<h2>広島市内もう1軒: 対象はRoom.51とRoom.54の2室だけ</h2>
<p><a href="../hotel/y-hotel-hiroshima.html">Y-HOTEL</a>は、公式のSpecial Service欄に「プライベートサウナ（Room.51, 54）」と客室番号まで明記されたホテルです。対象の2室ではプライベートサウナを無料で使えます。24時間チェックイン可能な時間制プランが主体の形式で、到着時間の自由度が高いのが特徴です。逆に言えば、サウナ付きはこの2室だけなので、予約は宿名ではなく客室番号で確認してください。定員・ロウリュ・水風呂は公式に記載がなく、未確認のままにしています。</p>
<h2>佐木島: 1日1組、バレルサウナ付きゲストハウス</h2>
<p><a href="../hotel/infinity-setouchi.html">INFINITY SETOUCHI</a>は、三原市・佐木島の1日1組・一棟貸しのゲストハウスです。公式トップに「バレルサウナ付きゲストハウス」と明記されています。島に渡って、その日は自分たちだけ。ウッドデッキテラスもあります。瀬戸田・尾道側のしまなみとは別の、静かな島の滞在です。水風呂・ロウリュと、外気浴としての明記は公式で確認できていないため確認中としています。</p>
<h2>生口島: レモン畑のグランピング、サウナ付きは8棟中2棟</h2>
<p><a href="../hotel/lemon-farm-glamping.html">LEMON FARM GLAMPINGしまなみ</a>は、尾道市瀬戸田町・生口島のグランピングです。全8棟のうち、棟専用のテントサウナが付くのはサウナスイートヴィラとサウナパノラマドームの2棟だけです。棟名に「サウナ」と付くため、対象の棟を取り違える心配は少ない。しまなみ海道のサイクリングの宿に、棟の熱が付いてきます。水風呂・ロウリュ・外気浴は確認中です。</p>
<h2>北広島町: 築100年超の蔵がサウナ。ただしオプション料金</h2>
<p><a href="../hotel/hitaru-ishibashitei.html">hitaru 石橋邸</a>は、山県郡北広島町大朝の1日1組・一棟貸しです。築100年を超える蔵を改装した専用蔵サウナ（HARVIA・セルフロウリュ）があり、蔵内に水風呂、寒曳山を望む外気浴デッキもあります。蔵の厚い壁の中の熱は、他では作れないものです。ここは条件を先に書きます。サウナ利用は宿泊とは別のオプションで、55,000円／日（税込）です。使うかどうかを先に決められるよう、料金がはっきり出ている形でもあります。</p>
<h2>廿日市・吉和: 各棟にサウナと露天風呂の一棟貸しヴィラ</h2>
<p><a href="../hotel/villa-matilda.html">ヴィラマチルダ</a>は、廿日市市吉和の一棟貸しヴィラです。公式ブログに、各棟が完全プライベートでサウナ・露天風呂を備える旨が明記されています。宮島口側とは違う、廿日市の山側の滞在です。確認できたのは公式ブログの記述までで、サウナの種別・水風呂などの仕様の細部は確認中としています。重視する場合は予約前に公式サイトで確認してください。</p>
<h2>選び方: 市内・島・山で先に分け、条件は先に押さえる</h2>
<ul class="check">
<li>市内で移動を減らしたいなら広島駅徒歩圏の全10室。部屋にサウナが備え付けです。</li>
<li>市内で対象室を狙うならY-HOTEL。サウナ付きはRoom.51／54の2室だけで、客室番号での確認が前提です。</li>
<li>島に渡るなら佐木島の1日1組か、生口島のグランピング。船と移動の時間を含めて旅程を組んでください。</li>
<li>蔵サウナは全国でも珍しい形ですが、55,000円／日のオプションです。総額で判断してください。</li>
<li>吉和のヴィラは各棟プライベートが公式ブログの確認範囲。仕様の細部は公式で確かめてから予約してください。</li>
</ul>
<p>広島県内の一覧は<a href="../area/chugoku/hiroshima.html">広島県の宿一覧</a>、中国地方全体は<a href="../area/chugoku.html">中国地方の客室サウナ付きホテル一覧</a>へ。近くの県では<a href="chugoku-shikoku-sauna-rooms.html">中国地方・四国地方で客室サウナ付きの宿を選ぶ</a>もまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">広島で客室サウナ付きの宿を選ぶ — 広島駅徒歩圏の全10室、瀬戸内の島2軒、蔵サウナと吉和のヴィラ</a></h3><p>エリア深掘り。広島県内の掲載6軒を、市内・島・山に分けて比べました。オプション料金や対象棟の条件、未確認の項目もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kyoto-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
