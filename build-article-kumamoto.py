#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kumamoto-sauna-rooms'
TITLE='熊本で客室サウナ付きの宿を選ぶ｜黒川温泉2軒・天草2軒、山の湯と海の前'
DESC='熊本県内の客室サウナ掲載4軒（黒川温泉の湯本荘とRakuten STAY VILLA 阿蘇黒川、天草の天ノ寂とRakuten STAY HOUSE 天草）を公式確認できた事実だけで比べます。セルフロウリュと水風呂が揃う特別室2室、24時間入れる全5棟のヴィラ、最上階スイート4室の熱・冷・湯、海に面した全5棟のバレルサウナ。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"熊本で客室サウナ付きの宿を選ぶ — 黒川温泉2軒・天草2軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"熊本で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>熊本で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。九州地方全体の全軒は<a href="../area/kyushu.html">九州地方の宿一覧</a>にあります。</p>
<p class="lead">熊本県内で客室サウナを確認できた掲載は<strong>4軒</strong>。阿蘇の山あいの黒川温泉に2軒、天草の海の前に2軒です。同じ県でも、湯治場の路地を歩いて部屋に戻る滞在と、波の音を聞きながら棟のバレルに入る滞在では、熱の感じ方がまるで違います。黒川の2軒は「旅館の特別室」と「無人ヴィラ」という泊まり方の違い、天草の2軒は「最上階のスイート」と「全棟オーシャンフロント」という眺めの取り方の違いで書き分けます。</p>
<h2>黒川温泉の2軒: 特別室か、全棟ヴィラか</h2>
<p><a href="../hotel/yumotoso-kurokawa.html">黒川温泉 旅館 湯本荘</a>（南小国町・黒川温泉）は、サウナ付き特別室「かえで」「さくら」の2室限定です。公式サウナページに「黒川温泉初のサウナ付き特別室」と明記され、セルフロウリュウは選べるフレグランス付き、水風呂と外気浴スペースが揃い、サウナハットやポンチョの専用アメニティまで用意されています。温泉街を歩いて、夕食のあと部屋に戻り、フレグランスを選んで蒸気を上げる。旅館の夕べの流れの中にサウナが収まる形です。対象はこの2室だけなので、予約は客室名の指定が前提になります。</p>
<p><a href="../hotel/rakuten-stay-villa-aso-kurokawa.html">Rakuten STAY VILLA 阿蘇黒川</a>（南小国町・黒川温泉エリア）は、全5棟にプライベートサウナと天然温泉が付く無人ヴィラです。公式に24時間利用可とあり、夜中に目が覚めても、朝の出発前でも、棟の中で好きな時間に熱に入れます。一方でロウリュは電気式のため不可と公式が明記しています。水風呂と外気浴は公式で明記を確認できていないため確認中です。蒸気の演出より「いつでも入れる自由さ」で選ぶ1軒で、定員は6名です。</p>
<h2>天草の2軒: 最上階のスイートか、海の前の全棟か</h2>
<p><a href="../hotel/tennojaku-amakusa.html">天ノ寂</a>（上天草市松島町）は全11室のスイート宿で、対象は5〜6階の最上階スイート4室だけです。室内115㎡にテラス59.2㎡、内風呂の側にサウナと水風呂、テラスに天草松島温泉の露天風呂とソファー。熱で温まり、水風呂で冷やし、テラスのソファーで海を見ながら休むまでが、部屋の中とその続きで完結します。定員は2名。サウナは下の階の客室には付いていないため、予約はスイート指定が前提です。なお、この施設は当サイトからの予約リンクが準備中のため、空室と総額は公式サイトで確認してください。</p>
<p><a href="../hotel/rakuten-stay-house-amakusa.html">Rakuten STAY HOUSE 天草</a>（上天草市）は、全5棟が海に面した一棟貸しです。Rakuten STAY公式の施設紹介に、客室専用のバレルサウナと水風呂の導入が明記されています。どの棟を選んでも海が前という条件で、定員は6名。昼に天草の海で過ごして、夕方に棟へ戻り、バレルの熱と水風呂を行き来する。ロウリュと外気浴は公式で明記を確認できていないため確認中として書きます。</p>
<h2>選び方: 温泉街か海か、蒸気か自由な時間か</h2>
<ul class="check">
<li>セルフロウリュと水風呂まで部屋で揃えたいなら湯本荘（黒川温泉）。フレグランスが選べる特別室2室限定です。</li>
<li>時間を気にせず何度も入りたいならRakuten STAY VILLA 阿蘇黒川（黒川温泉エリア）。全5棟24時間利用可、ただしロウリュは公式明記で不可です。</li>
<li>2人で広いスイートに泊まりたいなら天ノ寂（天草・松島）。対象は最上階スイート4室のみ、予約は公式サイトで。</li>
<li>海の前の一棟貸しでグループでも使いたいならRakuten STAY HOUSE 天草（上天草）。全5棟オーシャンフロント、定員6名です。</li>
</ul>
<p>熊本県内の一覧は<a href="../area/kyushu/kumamoto.html">熊本県の宿一覧</a>、九州地方全体は<a href="../area/kyushu.html">九州地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="oita-sauna-rooms.html">大分で客室サウナ付きの宿を選ぶ</a>、<a href="saga-sauna-rooms.html">佐賀で客室サウナ付きの宿を選ぶ</a>、九州地方・沖縄をまとめた<a href="kyushu-okinawa-sauna-rooms.html">九州地方・沖縄で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">熊本で客室サウナ付きの宿を選ぶ — 黒川温泉2軒・天草2軒、山の湯と海の前</a></h3><p>エリア深掘り。熊本県内の掲載4軒を比べました。セルフロウリュと水風呂が揃う湯本荘の特別室2室、24時間入れるRakuten STAY VILLA 阿蘇黒川の全5棟、最上階スイート4室の天ノ寂、海に面した全5棟のRakuten STAY HOUSE 天草です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/wakayama-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
