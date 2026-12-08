#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 中国地方・四国地方深掘り（施設追加第8便と連動）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/loyly-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
TITLE='中国地方・四国地方で客室サウナ付きの宿を選ぶ — 蔵と酒蔵、島の一棟貸し、仕込み水の水風呂'
DESC='中国地方20軒・四国地方10軒まで増えた客室サウナ付きの宿を、公式確認できた事実だけで整理します。広島の蔵サウナと三豊の酒蔵サウナ、瀬戸内海の島の一棟貸し、最高65℃の低温サウナや「泊まれる個室サウナ」まで。宿泊とサウナが別予約の宿も、その形のまま紹介します。'
SLUG='chugoku-shikoku-sauna-rooms'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":TITLE,"item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">中国地方・四国地方で客室サウナ付きの宿を選ぶ</span></nav>
<h1>{TITLE}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">中国地方は<strong>20軒</strong>、四国地方は<strong>10軒</strong>まで増えました。この2エリアの共通点は「建物の履歴がサウナになっている」ことです。築100年の蔵、旧酒蔵、築150年の古民家。もう一つの軸は島で、生口島・佐木島・大根島・小豆島と、瀬戸内海と中海の島々に貸切型が点在します。形が特殊な宿（別予約・オプション・個室サウナ施設）も、特殊なまま書きました。</p>
<h2>「蔵」の熱が2つある</h2>
<ul>
<li><a href="../hotel/hitaru-ishibashitei.html">hitaru 石橋邸（北広島町）</a> — 築100年超の蔵を改装した蔵サウナ（HARVIA・セルフロウリュ）。蔵内に水風呂、デッキで外気浴。ただしサウナは宿泊オプションで55,000円／日。使うかどうかは先に決める宿です。</li>
<li><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI（香川・三豊）</a> — 旧酒蔵の一棟貸し。水風呂は酒の仕込み水100％の寝湯で、基本プラン29,700円／2名〜（公式）。蔵の熱と酒蔵の水、対で覚えたい2軒です。</li>
<li><a href="../hotel/jp-house-obusa.html">JP HOUSE obusa（岡山・美作）</a> — 蔵ではありませんが築150年の古民家。ヒノキ製の「卵型サウナ」が棟の顔です。</li>
</ul>
<h2>島に渡るサウナ</h2>
<ul>
<li><a href="../hotel/lemon-farm-glamping.html">LEMON FARM GLAMPINGしまなみ（生口島）</a> — 全8棟中、専用テントサウナ付きは2棟だけ。棟名に「サウナ」と付く方を選んでください。</li>
<li><a href="../hotel/infinity-setouchi.html">INFINITY SETOUCHI（佐木島）</a> — 1日1組のバレルサウナ付きゲストハウス。三原から船で渡る島の静けさが売りです。</li>
<li><a href="../hotel/namiji-notta.html">古宿 なみ路／サウナ Notta（大根島）</a> — 注意点を先に。宿泊と薪サウナは<strong>別々に予約が必要</strong>と公式に明記されています。両方を予約して初めて「サウナ付きの滞在」になります。</li>
<li><a href="../hotel/tou-shodoshima.html">tou（小豆島）</a> — 以前から掲載の小豆島の1軒。瀬戸内海の島のサウナは4島まで増えました。</li>
</ul>
<h2>温度と形の「割り切り」が面白い中国地方</h2>
<ul>
<li><a href="../hotel/rakuten-stay-izumo.html">Rakuten STAY 出雲</a> — 全室のサウナは最高65℃の低温で、ロウリュ不可と公式明記。熱さが苦手な人には、むしろ選びやすい条件です。</li>
<li><a href="../hotel/dd-sauna-okayama.html">THE DD SAUNA（岡山市）</a> — ホテルではなく「泊まれる完全個室サウナ」。全5室に水風呂と外気浴スペース、漢方薬草水のセルフロウリュがあります。サウナ自体が目的の日の宿です。</li>
<li><a href="../hotel/totonoi-base-hiroshima.html">TOTONOI BASE HIROSHIMA</a> — 広島駅徒歩圏・全10室のアパートメントホテル。出張の夜に部屋の熱がある実用派です。</li>
<li><a href="../hotel/sepia-hiruzen.html">SEPIA（蒜山）</a> — 高原の一棟貸しコテージに棟専用バレルサウナと屋外ジャグジー。公式料金表は平日1棟54,000円〜です。</li>
<li><a href="../hotel/indigo-geo-house.html">INDIGO GEO HOUSE #DS1（岩美）</a> — 鳥取県で公式確認できた最初の1軒。浦富海岸の目の前で、オーシャンビューのプライベートサウナです。</li>
</ul>
<h2>四国地方は「水の出どころ」で選ぶ</h2>
<ul>
<li><a href="../hotel/tsumunagi-kitaken.html">積凪 KITAKEN棟（三豊）</a> — フィンランド式の洞窟サウナから、プールの水風呂へ。75,000円〜／2名（公式）。</li>
<li><a href="../hotel/kasumi-hanazumi.html">近藤家別邸 Glamping KASUMI 花澄（東温）</a> — 薪サウナ小屋の水風呂はドラム缶。要事前予約で薪代1,000円／回と、追加費用まで公式に出ています。</li>
<li><a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE（阿南）</a> — 国産ヒノキのバレルサウナと水風呂、外気浴は海辺のととのいチェア。1日1組です。</li>
<li><a href="../hotel/gokan-kotohira.html">GOKAN KOTOHIRA — WOOD棟（琴平）</a> — 1名用のヒノキ製サウナ（セルフロウリュ可）。檜風呂は温浴なので、水風呂とは数えていません。その区別も施設ページに書きました。</li>
</ul>
<h2>中国地方・四国地方での予約の順番</h2>
<ol>
<li>まず形を確認する。客室一体型か、棟専用か、別予約（なみ路）・オプション（石橋邸）・個室サウナ施設（DD SAUNA）か</li>
<li>対象の棟・客室を特定する。LEMON FARMは2棟だけ、グランドーム下関は3棟だけ、積凪はKITAKEN棟だけがサウナ付きです</li>
<li>水風呂の形を見る。仕込み水・プール・ドラム缶・浴槽兼用（FUMAI）など、この2エリアは水の個性が強い分、合う合わないが分かれます</li>
</ol>
<p>一覧は<a href="../area/chugoku.html">中国地方の客室サウナ付きホテル一覧</a>と<a href="../area/shikoku.html">四国地方の客室サウナ付きホテル一覧</a>にあります。水風呂の読み方は<a href="cold-water-bath-guide.html">水風呂ガイド</a>もどうぞ。</p>
</main>
"""
with io.open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8') as fh: fh.write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
idx=open(BASE+'index.html',encoding='utf-8').read()
card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">中国地方・四国地方で客室サウナ付きの宿を選ぶ — 蔵と酒蔵、島の一棟貸し、仕込み水の水風呂</a></h3><p>エリア深掘り。中国地方20軒・四国地方10軒を、蔵サウナと酒蔵サウナ、島の貸切、水の出どころで整理しました。別予約・オプションの宿も形のまま紹介。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/kansai-sauna-rooms.html">'
assert anchor in idx
idx=idx.replace(anchor, card+anchor,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('index+sitemap updated')
