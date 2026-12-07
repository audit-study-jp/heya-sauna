#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='water-temperature-sauna-rooms'
TITLE='水風呂の水温が数字で分かるサウナ付きの宿13軒｜10℃台前半から17℃台まで'
DESC='水風呂の水温を公式情報で数字まで確認できたサウナ付きの宿13軒。10℃以下に設定できる木更津、常時12℃の仙台、地下水13〜15℃の那須、約16℃を保つ月岡、夏期16〜17℃の十日町まで、水温の出どころ（チラー／地下水／季節）も併記して並べました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"水風呂の水温が数字で分かるサウナ付きの宿13軒 — 10℃台前半から17℃台まで","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"水温が数字で分かる宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 水温が数字で分かる宿</p>
<h1>水風呂の水温が数字で分かるサウナ付きの宿13軒 — 10℃台前半から17℃台まで</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、水風呂の水温を公式情報で数字まで確認できた宿だけです（2026年12月7日確認）。水温は季節や設定で変わるため、公式が季節条件を付けている宿はその条件も併記しています。「水風呂あり」とだけ書かれていて数字の取れない宿は載せていません。</p>
<p class="lead">サウナ室を出て、かけ水をして、水風呂に肩まで入る。この数十秒の冷たさがどのくらいかは、入ってみるまで分からない宿が大半です。掲載265軒のうち、水温を数字で公表している13軒だけを集めました。冷たい順に並べると、冷やし方もチラーで保つ宿と、地下水そのままの宿に分かれます。</p>
<h2>12℃以下 — 設定でここまで冷たくできる宿</h2>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉・木更津）は、チラー付き水風呂を10℃以下まで設定できます。全10室にサウナが付くホテルで、水温の下限まで公式が数字を出しているのはこの宿くらいです。冷たさを求める人は、まずここが物差しになります。</p>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）は、全Saunaルームの水風呂がチラーで常時12℃。花京院・晩翠のタイプは湯船も別にあり、12℃の水と湯を行き来できます。駅前のホテルの客室で、この水温が常時保たれている点が選ぶ理由です。</p>
<h2>13〜15℃ — 地下水と、街なかの一室</h2>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回</a>（栃木・那須）の其の十は、地下水13〜15℃の水風呂が内風呂にあります。チラーで作る冷たさではなく、汲み上げた水そのものの温度です。季節で大きく振れにくいのが地下水の側の言い分です。</p>
<p><a href="../hotel/dotonbori-crystal2-bekkan.html">道頓堀クリスタルホテルⅡ 別館</a>（大阪・道頓堀）は、公式LPの対象プランで水風呂15℃。通常プランとは仕様が違うため、予約時は対象プランかどうかを先に確認してください。</p>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎）はタイル張りの水風呂で、暖かい季節は約15℃、冬は山の水道水そのままの冷たさになります。数字が季節で動くことを公式が隠さず書いている宿です。冬に行くなら、表示より冷たい前提で考えてください。</p>
<p><a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>（東京・北参道）は1日1組貸切のスイート50㎡で、水風呂は約15℃。冷ましたあとは屋外デッキで外気浴です。都内で水温まで公表している貸切型は限られます。</p>
<p><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（愛知・名古屋）は、ホテル内の貸切サウナの水風呂が13℃。客室の水風呂ではなく貸切利用の数字なので、客室サウナと分けて載せます。錦の街なかで13℃まで冷えた水に入れる貸切型です。</p>
<h2>16〜18℃ — 保たれた16℃と、季節で動く16℃</h2>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（三重・伊勢志摩）はチラー付きコールドバスで、棟のMIHARASHIは16℃と公式が明記しています。棟ごとに仕様が違うヴィラなので、水温の数字も棟で読む必要があります。冷えた体は、MIHARASHIなら17㎡のテラスで英虞湾の海風に当てて休ませる。数字の冷たさの先に、入り江の景色までが一続きになっています。</p>
<p><a href="../hotel/kahou-tsukioka.html">白玉の湯 華鳳</a>（新潟・月岡温泉）は、チラー完備で約16℃を常時維持。対象は和ベッドルームと離れ（貴賓室）タイプで、露天風呂・サウナ・水風呂が客室側に揃います。「常時維持」と書けるのはチラー側の強みです。</p>
<p><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita</a>（大分・日田）はチラーで16.5℃。0.5℃刻みの数字を出している宿は珍しく、水温への意識がそのまま表記に出ています。かぼすの香りのロウリュで温まってから16.5℃の水へ入り、冷ました体はサンルームで休ませる。香りと水温と休む場所まで、日田の部屋の中で順番が組めます。</p>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟・十日町）は地下水かけ流しで、夏期は約16〜17℃。建物内と屋外の2か所のサウナそれぞれに水風呂が付きます。夏の数字なので、冬はもう一段冷たくなる読みでいてください。</p>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川・新横浜）は貸切型で、水風呂は約17〜18℃、氷で調整もできます。13軒の中ではいちばん穏やかな帯で、冷たさが苦手な人が数字を見て選べる側の宿です。</p>
<h2>幅で出ている宿 — チラーなしの15〜20℃</h2>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓）の特別室は、テラスの水風呂が15〜20℃でチラー不使用。渓谷の外気と水の条件で幅が出るため、公式も範囲で示しています。冷まし切るより、景色のなかでゆっくり冷ます側の水風呂です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水温の数字は「設定値」「夏期」「約」のどれなのかで意味が変わります。この記事では公式の条件をそのまま併記しました。同じ15℃でも、チラーの常時15℃と地下水の季節変動ありの15℃は別物です。</li>
<li>チラー付きかどうかで選びたい人は<a href="chiller-cold-bath-rooms.html">チラー付きの特集</a>、水風呂そのものの入り方や選び方は<a href="cold-water-bath-guide.html">水風呂ガイド</a>にまとめています。</li>
<li>対象客室が限定される宿があります。華鳳は和ベッドルームと離れタイプ、COVA KAKUDAは棟ごと、道頓堀クリスタルⅡ別館は対象プランのみです。予約画面で客室名を確認してから進んでください。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">水風呂の水温が数字で分かるサウナ付きの宿13軒 — 10℃台前半から17℃台まで</a></h3><p>特集。水風呂の水温を公式情報で数字まで確認できた13軒だけを集めました。10℃以下に設定できる木更津、常時12℃の仙台、地下水13〜15℃の那須まで、チラーと地下水の違いも併記しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/terrace-gaiki-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
