#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='jacuzzi-sauna-rooms'
TITLE='ジャグジーのあるサウナ付きの宿18軒｜熱のあと、泡の湯でほどく'
DESC='対象の部屋・棟にジャグジーを公式確認できたサウナ付きの宿18軒。温浴として使う棟、サウナ後の水浴に使う部屋、プールと並ぶ庭まで、ジャグジーの役割の違いで選びました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"ジャグジーのあるサウナ付きの宿18軒 — 熱のあと、泡の湯でほどく","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"ジャグジーのあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ ジャグジーのあるサウナ付きの宿</p>
<h1>ジャグジーのあるサウナ付きの宿18軒 — 熱のあと、泡の湯でほどく</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象の部屋・棟にジャグジーがあることを各施設ページで公式確認できた宿だけです（2026年12月7日確認）。ジャグジーは水風呂ではありません。冷ます役割を担う宿は、その旨を本文に明記しました。</p>
<p class="lead">サウナを出て、水で締めて、最後は泡の湯に沈む。ジャグジーがある宿では、滞在の最後の10分が変わります。温めるための湯として置かれた棟、サウナ後の水浴そのものに使う部屋、プールの脇に並ぶ庭。掲載265軒のうちジャグジーを確認できた18軒を、役割の違いで並べました。</p>
<h2>白浜・南城 — プールとジャグジーが棟に揃うヴィラ群</h2>
<p><a href="../hotel/crystal-villa-shirahama.html">クリスタルヴィラ白浜</a>（和歌山・白浜）は全12棟のうち、公式の客室一覧で「サウナ付き」と絞り込めるa・b・c・h・i・k・mの7棟が対象です。各棟に露天風呂・ジャグジー・プールが併設されている。サウナで温まったら庭のプールで冷まし、最後はジャグジーの泡に沈む。その往復が棟の外に出ずに済むのが、この7棟の過ごし方だ。棟ごとに仕様が違うので、予約時は棟名まで確認してください。</p>
<p><a href="../hotel/crystal-villa-shirarahama.html">クリスタルヴィラ白良浜ビーチ</a>（和歌山・白浜）は全5棟が1棟貸し切りで、プール、露天温泉、サウナ、ジャグジーが全棟に付く。白良浜のビーチに近い側の施設で、冷ます先と温める先が庭の中で完結する。浜で過ごした一日の終わりに、庭のサウナで汗を流して露天温泉とジャグジーで締める。海の近さが、そのまま夜の過ごし方になる棟だ。</p>
<p><a href="../hotel/crystal-villa-shirahama-parkside.html">クリスタルヴィラ白浜パークサイド</a>（和歌山・白浜）は全5棟にプライベートプール、ジャグジー、天然温泉、サウナが揃い、サウナではロウリュウ体験もできる。ロウリュの蒸気を浴びたあとはプールで体を冷まし、温泉で温め直す。その流れが庭の中にそろっている。堅田の本館群とは住所・棟構成が異なる別施設です。</p>
<p><a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城</a>（沖縄・南城）は棟によって設備が分かれます。ジャグジーはB・C・E・G棟、プライベートプールはB〜G棟、バレルサウナはA〜D・F棟です。水風呂の明記は確認できていないため、ジャグジーを「冷ます設備」とは扱いません。棟選びがそのまま設備選びになります。</p>
<h2>淡路・瀬戸内・蒜山 — 庭と海のそばのジャグジー</h2>
<p><a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（兵庫・洲本 厚浜）はヴィラスタイルの4ルーム全てに専用サウナとプライベートプール、ジャグジー付きのバスルームが付きます。共用のBARとプールは到着日の11時から翌11時まで使える24時間滞在型で、夜更けのサウナのあとも部屋の湯に戻れます。</p>
<p><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（兵庫・淡路市岩屋）は明石海峡大橋を正面に見る1棟貸し。ジャグジー付きプール、ヒノキのバレルサウナ、専用の水風呂が棟に揃い、風呂には岩屋温泉が配湯されます。サウナ→水風呂→温泉の3段が橋を見ながら回ります。</p>
<p><a href="../hotel/j-island-awaji.html">ジェイアイランド</a>（兵庫・淡路市岩屋）は深さ1.1mの屋外大型プールと国産ヒノキのバレルサウナ、ジャグジーが庭に揃う1棟貸しです。専用の水風呂は公式に出ていないので、サウナのあとはプールへ、という流れの宿として書きます。</p>
<p><a href="../hotel/scene88-awaji.html">SCENE88</a>（兵庫・淡路市佐野）は中庭のプライベートプールと屋外温水ジャグジーを持つ1日1組の棟。専用の水風呂はなく、プールを水風呂代わりに使える案内が公式にあります。バレルサウナは24時間使えるので、夜は温水ジャグジー、朝はプール、と冷まし方を替えられます。</p>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫・洲本 由良）は室内ジャグジーと岩盤浴を備えた棟で、サウナは母屋と別棟の独立型サウナルーム（HARVIA）です。専用の水風呂の明記は確認できていないため、ここもジャグジーは温浴側として扱います。プライベート桟橋を持つ、海に開いた棟です。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松 庵治）は瀬戸内海を望むジャグジー付き浴室が特徴です。砂浜まで徒歩30秒〜1分で、冷まし先は屋外プール。海とプールと泡の湯が、歩く距離の中に収まります。</p>
<p><a href="../hotel/sepia-hiruzen.html">SEPIA</a>（岡山・蒜山）は一棟貸しコテージ専用のバレルサウナと屋外ジャグジー、外気浴が公式に明記された棟です。山の高原で、夜の冷えた空気と温かいジャグジーの落差がそのまま滞在の軸になります。</p>
<h2>客室・ホテル型 — 部屋の中で泡まで終わる</h2>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>（静岡・熱海）の「サウナ・半露天風呂付ツイン」（2室限定）は、客室内バレルサウナの隣のジャグジー半露天風呂が温浴にもクールダウンにも使える両用型です。ただし半露天風呂は温泉ではありません。熱海の温泉は大浴場で、部屋はサウナのために取る客室です。</p>
<p><a href="../hotel/hotel-h365.html">HOTEL h365</a>（茨城・結城）のDeluxeルームは、国産桧100%のバレルサウナと屋外ジャグジーの組み合わせ。専用の水風呂ではなく、ジャグジーを「サウナ後の水浴」にも使う形です。その違いを含めて選ぶ客室です。</p>
<p><a href="../hotel/fushio-kaku-yuzen.html">伏尾温泉 不死王閣 別邸 悠然</a>（大阪・池田）は一棟貸切の別邸に専用バレルサウナとシルキージャグジー、温泉露天風呂が入ります。水風呂の明記はないため、冷ます設備ではなく「温め直す設備が棟の中にある」宿として選びます。</p>
<p><a href="../hotel/iza-omimaiko.html">IZA近江舞子</a>（滋賀・大津）は貸切ヴィラ2棟で、凪はバレルサウナ、波はカーサウナと棟ごとに形が違い、それぞれ専用テラスにジャグジーを備えます。琵琶湖岸で、サウナの形式から選べる2棟です。</p>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>のサウナ付きスイート（70㎡・68㎡）は、水風呂とジャグジーを備えるスイートとして運営発表に案内されています。すすきので夜を過ごして、部屋に戻ってから入る。街のホテルのジャグジーは、移動ゼロで使えることが価値です。</p>
<p><a href="../hotel/new-akan-hotel.html">ニュー阿寒ホテル</a>（北海道・阿寒湖温泉）のシャングリラ館「貴賓室」（120㎡）はプライベートサウナにジャグジーバスが併設されます。公式に水風呂の記載はないため、ジャグジーバスは水風呂ではありません。オリジナルアロマウォーターでのセルフロウリュと合わせて、部屋の中で滞在が完結する最上級室です。</p>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>（岩手・岩泉）はタイプで風呂の形が変わります。グランピング2タイプは人工温泉のジャグジーバス付き、最上位のandtimeは人工温泉露天風呂付き。サウナポンチョとサウナマットがアメニティに入っている、サウナ利用を前提にした宿です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>ジャグジーは水風呂ではありません。この記事で「水浴にも使う」と書いたのは熱海風雅とHOTEL h365だけです。他の宿で冷ましたい人は、各施設ページの水風呂・プールの欄を必ず見てください。冷たさで選びたい人は<a href="chiller-cold-bath-rooms.html">チラー付きの特集</a>へ。</li>
<li>棟で設備が分かれる宿（クリスタルヴィラ南城など）は、ジャグジーの有無が棟選びで決まります。予約画面で棟名まで確認してください。</li>
<li>屋上の貸切施設にジャグジーがある<a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（大阪・大阪港）は、客室・棟の設備ではないため18軒には数えていません。水風呂はなく、クールダウンはヘッドシャワーという宿です。</li>
<li>プールと合わせて選びたい人は<a href="pool-after-sauna.html">プールの特集</a>、湯で温め直す流れで選びたい人は<a href="onsen-roten-sauna-rooms.html">温泉露天の特集</a>もどうぞ。他の条件で探す人は<a href="../search/">宿を探す</a>から。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">ジャグジーのあるサウナ付きの宿18軒 — 熱のあと、泡の湯でほどく</a></h3><p>特集。対象の部屋・棟にジャグジーを確認できた18軒だけを集めました。温浴として使う棟、サウナ後の水浴に使う部屋、プールと並ぶ庭まで、役割の違いで選んでいます。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/large-group-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
