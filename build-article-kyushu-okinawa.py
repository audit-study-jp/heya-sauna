#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 九州地方・沖縄エリア深掘り（施設追加第9便と連動）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/loyly-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
TITLE='九州地方・沖縄で客室サウナ付きの宿を選ぶ — 糸島の貸切群、温泉地の数字、島の薪と湧き水'
DESC='九州地方25軒・沖縄13軒まで増えた客室サウナ付きの宿を、公式確認できた事実だけで整理します。糸島の貸切ヴィラ5軒、16.5℃や茶アロマなど数字と素材で読める大分・佐賀、宮古島の薪サウナと湧き水の水風呂、棟番号で決まる沖縄の水風呂事情まで。'
SLUG='kyushu-okinawa-sauna-rooms'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":TITLE,"item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">九州地方・沖縄で客室サウナ付きの宿を選ぶ</span></nav>
<h1>{TITLE}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">九州地方は<strong>25軒</strong>、沖縄は<strong>13軒</strong>になりました。九州地方の見どころは「数字と素材で選べる」ことです。水温16.5℃、100℃超のサウナ、茶とかぼすのアロマ。沖縄は逆に「棟と住所で見分ける」エリアで、水風呂がある棟が限られる宿、同名に近い別施設が同じ町にある宿を、区別の仕方ごと書きました。</p>
<h2>糸島に貸切ヴィラが5軒並んだ</h2>
<ul>
<li><a href="../hotel/star-seven-itoshima.html">Star-Seven糸島</a> — 1日1組、2階ルーフトップのバレルサウナ。水風呂の公式明記はないため、当サイトでは確認中としています。</li>
<li><a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a> — 100℃超のスクエア型サウナと特注アイスバス。犬連れで本格サウナという珍しい組み合わせ。66,000円〜／棟（公式・素泊まり）。</li>
<li><a href="../hotel/coco-villa-itoshima.html">COCO VILLA 糸島</a> — 公式の仕様表にHARVIA・チラー・ロウリュ・外気浴が項目で並びます。設備を数字で確かめたい人向け。</li>
<li><a href="../hotel/code-rooms-itoshima.html">CODE ROOMS ITOSHIMA</a> — テラスのバレルサウナと水風呂、ウッドデッキの外気浴。動線が外で完結します。</li>
<li>福岡市内では<a href="../hotel/hotel-mei-fukuoka.html">Hotel Mei</a>の客室タイプ「SAUNA」（26.56㎡）も加わりました。半島へ出るか、街で済ませるかから選べます。</li>
</ul>
<h2>大分・佐賀は「土地の素材」が香りと水に出る</h2>
<ul>
<li><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita（日田）</a> — 全8室サウナスイート。水風呂はチラーで16.5℃、ロウリュは大分のかぼすアロマ。今回の新規掲載で最も仕様が具体的な1軒です。</li>
<li><a href="../hotel/ureshino88.html">嬉野八十八（嬉野）</a> — ロウリュのアロマは嬉野の茶。別邸ラグジュアリースイートに水風呂と庭の外気浴があります。</li>
<li><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵（別府）</a> — 全14室の離れにサウナ・天然水の水風呂・源泉かけ流し。中庭付き9室だけにととのい椅子がある点も、施設ページに分けて書きました。</li>
<li><a href="../hotel/gekkoju-yufuin.html">月洸樹 由布院</a> — 全5棟に室内サウナ。外気浴が公式に確認できるのは半露天石風呂の「琥珀」だけです。</li>
<li><a href="../hotel/mifuneyama-rakuen.html">御船山楽園ホテル（武雄）</a> — 公式FAQに「部屋のサウナは滞在中いつでも利用可」。大浴場らかんの湯とは別物です。</li>
</ul>
<h2>「不可」を隠さない宿が2軒ある</h2>
<ul>
<li><a href="../hotel/rakuten-stay-villa-aso-kurokawa.html">Rakuten STAY VILLA 阿蘇黒川</a> — 全5棟にサウナと天然温泉、24時間利用可。ただしロウリュは電気式のため不可と公式明記。</li>
<li><a href="../hotel/koshikano-onsen-glamping.html">美肌の湯 こしかの温泉（霧島）</a> — サウナがあるのはグランピング棟だけ。本館の部屋では使えません。棟の種別を見て予約する宿です。</li>
<li><a href="../hotel/unzen-kyushu-hanare.html">雲仙九州ホテル「雲仙邸 離れ」</a> — 約90㎡の離れに温泉・サウナ・水風呂、デッキのソファで外気浴。雲仙の山側の「全部入り」です。</li>
</ul>
<h2>沖縄は「棟番号」と「住所」で見分ける</h2>
<ul>
<li><a href="../hotel/miratio-onna.html">MIRATIO（恩納村）</a> — 全11棟にサウナ（24時間・セルフロウリュ可）。ただしチラー付き水風呂は<strong>4号棟のみ</strong>。水まで欲しい人は棟番号まで指定を。</li>
<li><a href="../hotel/the-panali-miyako.html">THE PANALI（宮古島）</a> — 薪のバレルサウナと天然湧き水の水風呂。沖縄全体でもこの組み合わせはここだけです。</li>
<li><a href="../hotel/panipani-miyako.html">J&amp;M RESORT PaniPani（宮古島）</a> — 屋上のドライサウナとバスルームのスチームサウナ。熱が2種類ある1日1組です。</li>
<li><a href="../hotel/privatepool-villa-motobu.html">プライベートプールヴィラもとぶ</a> — 本部町<strong>山川</strong>の2棟限定。既掲載のThe Pool &amp; Sauna Villa MOTOBUは本部町<strong>新里</strong>で、別の施設です。予約時は住所で確認してください。</li>
<li><a href="../hotel/celevi-yomitan.html">CELEVI YOMITAN（読谷）</a>と<a href="../hotel/celevi-nanjo.html">CELEVI NANJO（南城）</a> — 同じブランドの別施設。読谷は屋上にcold plunge（冷水浴）があります。</li>
<li><a href="../hotel/mizutokaze-kumejima.html">水と風（久米島）</a> — 公式予約ページに「Sauna」の明記があることだけを確認済み。仕様詳細は確認中と正直に書いて載せています。</li>
</ul>
<h2>九州地方・沖縄での予約の順番</h2>
<ol>
<li>対象を特定する。客室タイプ（Hotel Mei）・棟（こしかの温泉のグランピング棟、MIRATIOの4号棟）まで見る</li>
<li>「不可」と「のみ」を先に読む。ロウリュ不可、水風呂は一部棟のみ、といった条件は施設ページに太字で書きました</li>
<li>同名・同ブランドの取り違えを避ける。本部町の2施設とCELEVIの2施設は、住所と地域で見分けてください</li>
</ol>
<p>一覧は<a href="../area/kyushu.html">九州地方の客室サウナ付きホテル一覧</a>と<a href="../area/okinawa.html">沖縄の客室サウナ付きホテル一覧</a>にあります。ロウリュの読み方は<a href="loyly-guide.html">ロウリュガイド</a>もどうぞ。なお、長崎のBASE LAYER HOTEL NAGASAKIは2027年2月開業予定のため、開業後に確認してから掲載します。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
# sitemap + トップの読みもの導線へ追加
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
io.open(p,'w',encoding='utf-8').write(s)
print('article written', SLUG)
