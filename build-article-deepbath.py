#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='deep-cold-bath-sauna-rooms'
TITLE='深い水風呂のあるサウナ付きの宿9軒｜肩まで浸かれる深さで選ぶ'
DESC='水風呂の深さが公式情報で確認できたサウナ付きの宿9軒。水深1mのDANDAN横瀬、湧水80cmの奥多摩、冬季に110cmの露天が水風呂になる本部と、深さは館内の貸切・大浴場にある3軒を分けました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"深い水風呂のあるサウナ付きの宿9軒 — 肩まで浸かれる深さで選ぶ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"深い水風呂のあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 深い水風呂のあるサウナ付きの宿</p>
<h1>深い水風呂のあるサウナ付きの宿9軒 — 肩まで浸かれる深さで選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、水風呂の深さ（水深・深さの数値、または「深め」「深さがある」という公式の表現）が公式情報で確認できた宿だけです（2026年12月8日時点）。数値が出ていない宿は、そのことを隠さず書きました。深さが館内の貸切サウナや大浴場の側にある宿は、最後に分けています。</p>
<p class="lead">熱で開いた体を、冷たい水に肩まで沈める。足先だけ浸かる水風呂と、体ごと沈む水風呂では、冷まし方がまるで違う。ところが深さを公式に出している宿は驚くほど少なく、掲載265軒のうち確認できたのは9軒だけだった。</p>
<h2>🌊 数字で深さが分かる宿</h2>
<p><a href="../hotel/dandan-yokoze.html">DANDAN</a>（埼玉・横瀬）は、1日1組の3LDK一棟貸し。水風呂は水深1mと、この特集でいちばん深さの数字がはっきりしている。サウナはTylö製のフィンランド式でスチームジェネレーター付き、ロウリュ用のアロマも用意されている。熱のあとに立つように浸かるのではなく、沈むように入る水風呂だ。</p>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京 奥多摩</a>（東京・奥多摩）は、古民家一棟の貸切で、水風呂は湧水・水深80cm。サウナは薪ストーブで100℃を超え、セルフロウリュもできる。山の湧き水に80cm沈む冷たさは、チラーの数字の冷たさとは別物で、外気浴はウッドデッキが受け持つ。</p>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄・本部）は条件付きの1軒として載せる。通常の水風呂はチラー付きで2名同時に入れる広さだが、水深110cmのインフィニティ露天風呂は、冬季に常温水を張って深い水風呂としても使える、と公式に出ている。冬の沖縄で、露天の深さごと冷ましに使う。季節が合うかどうかを先に確かめてほしい。</p>
<h2>🛁 深さは言葉で出ている宿</h2>
<p>ここからの3軒は、深さの数値ではなく「深め」「深さがある」という公式の表現が根拠だ。数字にできない以上、数字のように書かない。</p>
<p><a href="../hotel/rusutsu-resort-wellness.html">ルスツリゾートホテル ウェルネスルーム</a>（北海道・留寿都）の水風呂は、五右衛門風呂スタイル。施設側が「深さがありクールダウン用」と明記している。サウナは客室のバレルサウナで、HARVIAのストーブにアロマオイルのロウリュができる。湯船の形をした水風呂に、座って沈む冷まし方になる。</p>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜・高山）のサウナスイートは、深めのバイブラ機能付き水風呂を備える。フィンランド式とモリス式のハイブリッドサウナ（ケルケスストーン使用）のあとで、泡の出る深めの槽に沈む。1日1組限定・83㎡の客室で、JR高山駅から徒歩約3分という立地も含めて都市型とは違う形だ。</p>
<p><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>（長崎）は、サウナスイートの水風呂が「深め」と運営発表に出ている。加えて館内のBath＆Saunaには深さ90cmの水風呂があり、こちらはセルフロウリュ可能なフィンランド式サウナと外気浴テラスが付く。部屋の深めと館内の90cm、2つの沈み方が選べる宿だ。</p>
<h2>🔑 深さは館内の貸切・大浴場の側にある宿</h2>
<p>最後の3軒は、深い水風呂が客室ではなく館内側にある。客室の水風呂の深さと取り違えないように分けた。</p>
<p><a href="../hotel/edit-seven-gotemba.html">EDIT SEVEN 御殿場</a>（静岡・御殿場）は、客室にも水風呂があるが、深さの数字があるのは1階の貸切サウナの側で、15℃・水深90cm。貸切は最大8名まで、料金は平日12,000円／休日14,000円（2名まで・2時間、公式サウナページ表示）。外気浴は富士山ビューのバルコニーだ。</p>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島）の客室側はチラー付きシャワーで冷ます形で、深さ90cm・15℃の水風呂は館内の貸切サウナにある。客室で完結させたい人はシャワー、沈みたい人は貸切を取る、と使い分けが最初から決まっている。</p>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（北海道・札幌）は、宿泊者専用の大浴場に深さ90cmの水風呂とととのいスペースがある。客室のスイートにも水風呂はあるが、90cmという数字は大浴場側のものだ。部屋の熱と大浴場の深さを行き来する滞在になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>深さの数字は公式案内の表記です。水深は槽の深さで、実際に浸かれる深さは体格や座り方で変わります。足を着いて座る形か、立って入る形かは各施設ページの水風呂の説明を見てください。</li>
<li>MERIVASの110cmは冬季に常温水を張った場合の使い方です。実施時期と条件は予約前に公式で確かめてください。</li>
<li>水温で選びたい場合は<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かる宿</a>、チラーの有無で選びたい場合は<a href="chiller-cold-bath-rooms.html">チラー付きの客室サウナ</a>の特集もあわせてどうぞ。深さと水温の両方が数字で出ている宿は、まだほとんどありません。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">深い水風呂のあるサウナ付きの宿9軒 — 肩まで浸かれる深さで選ぶ</a></h3><p>特集。水風呂の深さが公式に確認できた9軒だけを集めました。水深1mのDANDAN横瀬、湧水80cmの奥多摩、冬季に110cmの露天が水風呂になる本部。深さが館内側にある3軒は分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
