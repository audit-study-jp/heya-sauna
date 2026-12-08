#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 関西地方深掘り（施設追加第7便と連動）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/loyly-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
TITLE='関西地方で客室サウナ付きの宿を選ぶ — 大阪の貸切、淡路島と琵琶湖の一棟貸し、白浜の全棟型'
DESC='関西地方の客室サウナ付きの宿は30軒まで増えました。大阪の水風呂15℃とチラー管理、淡路島のホテル型とヴィラ型、琵琶湖の「湖が水風呂」、白浜の全棟サウナ完備まで、公式確認できた事実だけで選び方を整理します。水風呂がないと明記する宿の正直さも含めて紹介。'
SLUG='kansai-sauna-rooms'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":TITLE,"item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">関西地方で客室サウナ付きの宿を選ぶ</span></nav>
<h1>{TITLE}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">関西地方は<strong>30軒</strong>まで増え、和歌山の掲載で当サイトの空白県は解消しました。関西地方の特徴は「形の多さ」です。大阪市内のホテル型、天王寺や通天閣の一棟貸し、淡路島と琵琶湖のヴィラ群、白浜の全棟型。この記事は掲載施設の公式確認できた事実だけで整理しています。</p>
<h2>大阪は「水風呂の温度」で選べる街になった</h2>
<ul>
<li><a href="../hotel/dotonbori-crystal2-bekkan.html">道頓堀クリスタルホテルⅡ 別館</a> — 公式LPに対象プランと「水風呂15℃」の明記。姉妹の<a href="../hotel/dotonbori-crystal3.html">Ⅲ</a>はバレルサウナ＋人間洗濯機という体験型です。</li>
<li><a href="../hotel/osakaya-en.html">Hotel＆Sauna 大坂屋 －縁－（貝塚）</a> — チラー付き水風呂は夏14℃設定／冬約8〜10℃と、季節別の温度まで公式に出ています。Harviaでロウリュ可、庭園の外気浴付きの一棟貸しです。</li>
<li><a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a> — 貸切一軒家（最大16名）。水風呂は製氷機で氷を入れられ、公式価格は40,000円／泊〜です。</li>
<li><a href="../hotel/konjakuso-tsutenkaku.html">今昔荘 大阪 通天閣 －蒸風呂邸－</a> — 137㎡・最大12名の一棟貸し。奈良のならまちにも<a href="../hotel/konjakuso-nara.html">姉妹の蒸風呂邸</a>があり、そちらは日本庭園を望む休憩が売りです。</li>
<li><a href="../hotel/sanrriott-south-villa.html">Sanrriott SOUTH Villa（桜島）</a> — USJ周辺の一棟貸切。対象はサウナのあるSOUTH棟のみで、NORTH棟は岩盤浴です。棟名の確認を忘れずに。</li>
<li><a href="../hotel/fushio-kaku-yuzen.html">不死王閣 別邸 悠然（池田）</a> — 伏尾温泉の別邸に専用バレルサウナ。市街地の貸切群とは違う、温泉地側の大阪です。</li>
</ul>
<h2>淡路島は、ホテル型とヴィラ型で選ぶ</h2>
<ul>
<li><a href="../hotel/hotel-anaga-totonou.html">HOTEL ANAGA TOTONOUスイート ～澄～</a> — 125号室だけのサウナ付きスイート。海を望むバルコニーで外気浴ができます。</li>
<li><a href="../hotel/awaji-mare.html">Residence Villa Awaji Mare（洲本）</a> — 天然温泉に隣接するサウナと cold plunge。対象はMare棟のみです。</li>
<li><a href="../hotel/awana-awaji.html">淡凪 -Awana-（南あわじ）</a> — 運営発表に「温めて、水風呂でリセットし、そのままテラスへ」という動線が明記された1棟貸し（1泊160,000円〜／運営発表）。</li>
<li><a href="../hotel/boxy-awaji.html">THE BOXY AWAJI</a> — テラスのバレルサウナとプール。人数別の価格が運営発表に出ています。</li>
<li><a href="../hotel/sasasauna-awaji.html">サササウナ</a> — 注意点を先に書きます。この宿に水風呂はありません（公式明記・地下水シャワーのみ）。庭の薪サウナ小屋（セルフロウリュ可）の質で選ぶ古民家です。無いものを無いと言う公式の姿勢は、選ぶ側の失敗を防いでくれます。</li>
</ul>
<h2>琵琶湖は「水の形」が3通りある</h2>
<ul>
<li><a href="../hotel/acoa-takashima.html">ACOA Takashima</a> — 専用の水風呂槽はなく、琵琶湖を水風呂として泳ぐ案内。湖そのものが水風呂です。</li>
<li><a href="../hotel/lake-villa-chitose.html">LAKE villa CHITOSE（彦根）</a> — プライベートプールを水風呂（cold bath）として使えると公式明記。東岸の大人数ヴィラです。</li>
<li><a href="../hotel/nest-biwako.html">NEST琵琶湖</a> — プール直結のサウナですが、そのプールは屋内30℃の温水です。水風呂としては扱わず、その区別を施設ページにも明記しました。</li>
<li><a href="../hotel/iza-omimaiko.html">IZA近江舞子</a> — 「凪」はバレルサウナ、「波」はカーサウナ。棟でサウナの形が違う貸切ヴィラです。</li>
</ul>
<h2>京都・奈良・白浜の押さえどころ</h2>
<ul>
<li><a href="../hotel/root2-hotel-kyoto.html">THE ROOT2 HOTEL</a> — 東寺近くの1日1組。水風呂は井戸水です。</li>
<li><a href="../hotel/marinetopia-suite.html">マリントピア・ザ・スイート（天橋立）</a> — 水風呂は銀温泉。管理棟の共用バレルサウナとは別に、客室側のサウナが対象です。</li>
<li><a href="../hotel/kurashi-ine-ohara.html">くらし伊根大原</a> — 築100年超の古民家とバレルサウナ。舟屋の町・伊根の1日1組です。</li>
<li><a href="../hotel/crystal-villa-shirahama-parkside.html">クリスタルヴィラ白浜パークサイド</a> — 全5棟にプール・天然温泉・サウナ完備（運営発表）。<a href="../hotel/crystal-villa-shirahama.html">白浜（12棟中7棟がサウナ付き）</a>、<a href="../hotel/crystal-villa-shirarahama.html">白良浜ビーチ</a>と系列3施設が揃いました。</li>
<li><a href="../hotel/kanatanosato-wakayama.html">かなたのさと（和歌山市）</a> — 四季の郷公園内、サウナ付きヴィラ10棟。白浜とは違う里山側の和歌山です。</li>
</ul>
<h2>関西地方での予約の順番</h2>
<ol>
<li>ホテル型（大阪市内・ANAGA）か、一棟貸し（淡路・琵琶湖・大阪の貸切群）かを先に決める</li>
<li>水風呂の形を確認する。温度明記（15℃／チラー管理）か、出どころ（井戸水・銀温泉・湖）か、そもそも無いのか</li>
<li>棟・客室で設備が分かれる宿（Sanrriott／クリスタルヴィラ白浜／Awaji Mare）は、対象の棟名までメモして公式で空室を見る</li>
</ol>
<p>一覧は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>にあります。水風呂の温度の読み方は<a href="cold-water-bath-guide.html">水風呂ガイド</a>も参考にどうぞ。</p>
</main>
"""
with io.open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8') as fh: fh.write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
idx=open(BASE+'index.html',encoding='utf-8').read()
card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">関西地方で客室サウナ付きの宿を選ぶ — 大阪の貸切、淡路島と琵琶湖の一棟貸し、白浜の全棟型</a></h3><p>エリア深掘り。関西地方30軒を、水風呂の温度と出どころ、棟ごとの設備の違いで整理しました。和歌山の掲載で空白県は解消です。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/hokkaido-tohoku-sauna-rooms.html">'
assert anchor in idx
idx=idx.replace(anchor, card+anchor,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('index+sitemap updated')
