#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='infinity-chair-sauna-rooms'
TITLE='インフィニティチェアのあるサウナ付きの宿12軒｜深く倒れる椅子で受ける外気浴'
DESC='外気浴にインフィニティチェアがあることを公式情報で確認できたサウナ付きの宿12軒を紹介。チラー12℃の水風呂のあとに椅子が2台ある仙台、90℃の客室サウナを備えた熱海、川の水の水風呂がある郡上の一棟貸し、そして全拠点にこの椅子を置くEarthboatの9拠点。リクライニングチェアはあるがインフィニティチェアとは明記されていない3軒も、違いを開示して並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"インフィニティチェアのあるサウナ付きの宿12軒 — 深く倒れる椅子で受ける外気浴","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"インフィニティチェアのあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ インフィニティチェアのあるサウナ付きの宿</p>
<h1>インフィニティチェアのあるサウナ付きの宿12軒 — 深く倒れる椅子で受ける外気浴</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、外気浴にインフィニティチェアがあることを公式情報で確認できたサウナ付きの宿だけです（2026年12月8日時点）。掲載265軒の施設ページを精査すると、この椅子の名前が出てくるのは12軒。そのうち9軒はEarthboatの拠点で、残る3軒は仙台・熱海・郡上の宿だった。椅子の置かれ方も、水風呂との距離も、宿ごとに違う。</p>
<p class="lead">熱い部屋を出て、水に浸かって、濡れたまま椅子へ倒れ込む。インフィニティチェアは脚が心臓よりやや高くなる姿勢で深く倒れるリクライニングチェアで、座るというより、体を預ける道具に近い。客室にサウナがある宿なら、その数歩の移動すら自分の部屋の中で終わる。椅子の先にある景色で、12軒を並べた。</p>
<h2>🪑 街と温泉地で、この椅子に倒れ込める3軒</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）は、2025年4月に新設されたプライベートサウナ付き客室が3タイプ9室ある駅前のホテルだ。水風呂はチラーで常時12℃に保たれ、隣には湯船もある2槽構成。冷たい水と温かい湯を行き来したあと、インフィニティチェアは2台並んでいる。サウナ室内からテレビが見える作りで、熱の中の時間まで部屋の外に出ない。</p>
<p><a href="../hotel/ishinoya-atami.html">熱海風雅</a>（静岡・熱海）の対象は、63㎡のサウナ・温泉付ジュニアスイート。客室サウナは90℃まで上がり、水風呂のあとに待つのがこの椅子だ。温泉の湯と冷たい水と、深く倒れる椅子。海に近い熱海の夜でも、休む場所は部屋の中に閉じている。セルフロウリュの可否は公式で確認できていない点だけ、先に書いておく。</p>
<p><a href="../hotel/higenos-gujo.html">Higenos</a>（岐阜・郡上）は1日1組の一棟貸しで、サウナはHARVIA CILINDRO 6、ロウリュもできる。水風呂には川の水を引いていて、温冷可の浴槽も別にあるそうだ。川の冷たさを受けた体を、無料のインフィニティチェアへ預ける。定員は4名、椅子の台数は公式に書かれていない。</p>
<h2>🌲 全拠点にこの椅子を置く、Earthboatの9拠点</h2>
<p>薪の熱が中心の拠点から並べる。<a href="../hotel/earthboat-kurohime.html">黒姫</a>（長野・信濃町）はため池を囲む敷地で、アロマオイルと柄杓が備わる。<a href="../hotel/earthboat-shirakabako.html">白樺湖</a>（長野・茅野）は壁一面の窓から湖を望む客棟で、水風呂は温水にも切り替えられる。<a href="../hotel/earthboat-togakushi.html">戸隠</a>（長野・長野市）はスキー場の中、<a href="../hotel/earthboat-nojiriko.html">野尻湖</a>（長野・信濃町）はゲストハウスLAMPの敷地の中にある。山の空気の中で倒れ込む椅子、という点は4拠点に共通している。</p>
<p>群馬の2拠点は温泉が近い。<a href="../hotel/earthboat-minakami-fujiwara.html">みなかみ藤原</a>は水風呂に温泉露天風呂も備わり、冬期はペット同伴に制限がある。<a href="../hotel/earthboat-minakami-hodaigi.html">みなかみ宝台樹</a>は標高1,000m超のゲレンデに立ち、定員3名の客室から空と山並みが広がる。<a href="../hotel/earthboat-kitakaruizawa.html">北軽井沢</a>（群馬・嬬恋村）は形で熱が分かれ、Hutは薪サウナ、Nomad系は電気サウナだ。池を囲む石の空間で、椅子はその外周に置かれている。</p>
<p>残る2拠点は熱の作り方が違う。<a href="../hotel/earthboat-saitama-kawajima.html">埼玉川島</a>は電気ストーブのサウナで、水風呂は温水利用もでき、ドッグランが併設される関東地方の拠点である。<a href="../hotel/earthboat-ueda-onsen.html">上田温泉</a>（長野・上田）は標高1,000mのからまつ林にあり、水風呂は冷水専用ではなく温泉露天風呂の兼用だ。冷たさの締め方より、湯と外気の緩やかさを取る拠点として読んでほしい。Earthboat全体の違いは<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>にもまとめている。</p>
<h2>⚠️ リクライニングチェアはあるが、インフィニティとは書かれていない3軒</h2>
<p><a href="../hotel/milione-jozankei.html">ホテルミリオーネ定山渓</a>（北海道・札幌）の特別室には、テラスにリクライニングチェアが2台ある。サウナ室のガラス窓から朝日岳と渓谷を望み、水風呂は15〜20℃。景色と台数だけ見れば本編に近いが、椅子の種類は「リクライニングチェア」とまでしか公式に出ていないため、ここに分けた。</p>
<p><a href="../hotel/hotel-nuqu.html">HOTEL NUQU</a>（愛知・弥富）はバレルサウナ付きのサウナスイートに、ととのいシャワーとリクライニングチェアを備える。水風呂の独立槽は公式に明記されていない。<a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（大阪・大阪港）は屋上テラスの貸切テントサウナにリクライニングチェアがあり、利用は別料金の屋上施設として扱われる。どちらも椅子で休める宿ではあるけれど、名前の確認が取れていない以上、本編の12軒とは分けておく。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>椅子の台数は、公式に書かれている宿と書かれていない宿があります。仙台は2台と確認できていますが、郡上のHigenosなど台数不明の宿では、2人で同時に使えるかを予約前に確かめてください。</li>
<li>Earthboatは拠点ごとに熱と水が違います。薪か電気か、水風呂が冷水専用か温泉兼用かは、拠点ページで選ぶ前に見比べてください。</li>
<li>ロウリュの可否が確認中とされている宿があります。Earthboat各拠点は柄杓やアロマオイルの備えは確認できていますが、ロウリュ可否の明記までは取れていません。</li>
<li>外で休む場面そのものを広く探す日は<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できるサウナ付きの宿</a>、冷たさで選びたい日は<a href="deep-cold-bath-sauna-rooms.html">深い水風呂のあるサウナ付きの宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">インフィニティチェアのあるサウナ付きの宿12軒 — 深く倒れる椅子で受ける外気浴</a></h3><p>特集。外気浴にインフィニティチェアがあることを公式に確認できたサウナ付きの宿だけを集めました。チラー12℃の水風呂のあとに椅子が2台ある仙台、90℃の客室サウナを備えた熱海、川の水の水風呂がある郡上の一棟貸し、全拠点にこの椅子を置くEarthboatの9拠点。リクライニングチェアはあるが名前の確認が取れていない3軒も、違いを開示して並べています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/ganbanyoku-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
