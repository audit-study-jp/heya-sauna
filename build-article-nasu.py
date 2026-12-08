#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='nasu-sauna-rooms'
TITLE='那須のサウナ付きの宿3軒｜全棟薪サウナ、八溝杉の「サ房」、ヴィラ5棟'
DESC='那須（栃木県那須町湯本）で客室・棟のサウナが公式情報で確認できた宿3軒を紹介。全19棟が薪ストーブのフィンランド式サウナというEarthboat Nasu、八溝杉のプライベートサウナ「サ房」と地下水13〜15℃の水風呂がある那須別邸 回 其の十、プライベートサウナヴィラ5棟の那須ユートピア。水風呂やロウリュが確認できていない宿は、そのまま書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"那須のサウナ付きの宿3軒 — 全棟薪サウナ、八溝杉の「サ房」、ヴィラ5棟","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"那須のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 那須のサウナ付きの宿</p>
<h1>那須のサウナ付きの宿3軒 — 全棟薪サウナ、八溝杉の「サ房」、ヴィラ5棟</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、栃木県那須郡那須町で客室・棟のサウナが公式情報で確認できた3軒だけです（2026年12月8日時点）。栃木県全体の宿は<a href="tochigi-sauna-rooms.html">栃木で客室サウナ付きの宿を選ぶ</a>にもあります。水風呂やロウリュが確認できていない宿は、その都度正直に書いてある。</p>
<p class="lead">那須高原の夕方は冷える。到着して荷物を置いたら、まず薪に火を入れる。夕食の前に熱と水を一巡し、夜が更けてからもう一度入る。那須の3軒は、熱の作り方がまるで違う。全棟が薪、杉で組んだ小さなサウナ室、そしてヴィラ5棟という数の選び方だ。</p>
<h2>🔥 19棟ぜんぶ薪ストーブ、Earthboat Nasu</h2>
<p><a href="../hotel/earthboat-nasu.html">Earthboat Nasu</a>（栃木県那須郡那須町湯本）は、船のような形の宿泊棟が19棟並ぶ拠点で、全室にフィンランド式サウナ（薪ストーブ）と専用水風呂がある。電気のスイッチではなく、火を育てる時間から始まるのがこの宿の泊まり方になる。定員は3名。火入れの手間を面倒と見るか、楽しみと見るかで評価が分かれる宿だと思う。セルフロウリュと外気浴は、公式で明記を確認できなかったため確認中としている。那須で「全棟薪サウナ」と言えるのは、掲載中ではここだけだ。</p>
<h2>🌲 八溝杉の「サ房」と地下水13〜15℃、那須別邸 回 其の十</h2>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回</a>の対象は、1日1組の戸建て「其の十」（130㎡＋テラス40㎡、定員2〜6名）だけである。プライベートサウナには「サ房」という名前が付いていて、素材は地元の八溝杉。水風呂は内風呂に地下水を張る形で13〜15℃と数字が出ている。外気浴はテラスだ。料金は公式予約で127,500円〜／名（1泊2食・2名1室利用時）を確認済みで、3軒の中ではっきり高級旅館の側に立つ。ロウリュの明記は確認中なので、そこを目的にする人は予約前に聞いてほしい。</p>
<h2>🏡 ヴィラ5棟という選び方、那須ユートピア</h2>
<p><a href="../hotel/nasu-utopia.html">那須ユートピア</a>（栃木県那須郡那須町）は、公式トップで「プライベートサウナ付きの宿泊施設」と名乗り、対象はプライベートサウナヴィラの5棟に限られる。施設内の教室ルームの貸切サウナは客室サウナではないので、この記事でも分けて扱う。水風呂・外気浴・ロウリュは公式本文で確認できていない。仕様の数字はまだ薄い宿だが、棟を選ぶ形で熱を持てる点は那須の3軒目として実在の選択肢になる。熱のあとの水まで自分の棟で完結させたい人は、予約前に公式で水風呂の有無を確かめるのが確実だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>熱の作り方が3軒で分かれます。Earthboatは全棟薪ストーブ、回は八溝杉の「サ房」、ユートピアはプライベートサウナヴィラ5棟という形です。</li>
<li>水の数字が出ているのは回だけ（地下水13〜15℃）。Earthboatは専用水風呂あり、ユートピアは水風呂そのものが確認中です。</li>
<li>ロウリュは3軒とも公式の明記が確認できていません。柄杓や設備の有無だけで判断しないでください。</li>
<li>対象の取り違えに注意してください。回は「其の十」のみ、ユートピアはヴィラ5棟のみが対象で、宿全体の客室にサウナがあるわけではありません。</li>
<li>栃木県のほかの宿は<a href="tochigi-sauna-rooms.html">栃木で客室サウナ付きの宿を選ぶ</a>、薪の宿は<a href="wood-fired-sauna-rooms.html">薪サウナのある宿</a>にもまとめています。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">那須のサウナ付きの宿3軒 — 全棟薪サウナ、八溝杉の「サ房」、ヴィラ5棟</a></h3><p>エリア深掘り。那須で客室サウナが確認できた3軒だけを集めました。全19棟が薪ストーブのフィンランド式サウナというEarthboat Nasu、八溝杉のプライベートサウナ「サ房」と地下水13〜15℃の水風呂がある那須別邸 回 其の十、プライベートサウナヴィラ5棟の那須ユートピア。水風呂やロウリュが確認できていない宿は、そのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/karuizawa-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
