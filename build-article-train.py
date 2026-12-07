#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='train-access-sauna-rooms'
TITLE='電車で行けるサウナ付きの宿13軒｜駅から歩いて着く、車なしのサウナ旅'
DESC='最寄り駅から徒歩で着くサウナ付きの宿13軒。霧島神宮駅1分の霞燦、池袋駅2分のhisoca、高山駅3分のFAV LUX飛騨高山、奈良・仙台・熱海・神戸・目黒・広島の駅近の宿と、駅近の貸切サウナ型3軒を分けました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"電車で行けるサウナ付きの宿13軒 — 駅から歩いて着く、車なしのサウナ旅","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"電車で行けるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 電車で行けるサウナ付きの宿</p>
<h1>電車で行けるサウナ付きの宿13軒 — 駅から歩いて着く、車なしのサウナ旅</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、最寄り駅からの徒歩分数が公式情報で確認できた宿だけです（2026年12月8日時点）。「徒歩圏」「徒歩数分」とだけ出ている宿は、その表記のまま分かるように分けました。サウナが館内の貸切型の宿は最後に分離しています。</p>
<p class="lead">電車を降りて、改札を出て、歩くこと数分。荷物は片手で済み、チェックインの手続きが終わればもう部屋のサウナに火が入る——車を持たない旅でも、熱と水の時間は削らなくていい。掲載265軒のうち、駅から徒歩で着くことが公式に確認できたのは13軒だった。</p>
<h2>🚶 駅から徒歩5分まで</h2>
<p><a href="../hotel/kasan-kirishima.html">ただよう宿 霞燦 -kasan-</a>（鹿児島・霧島）は、JR霧島神宮駅から徒歩1分。全5室のうち1階の2室に、霧島の天然温泉とサウナ、水風呂が入っている。駅を出てほぼ歩かないまま、温泉と熱の両方に手が届く立地だ。参拝のついでに泊まる、という組み立てもできる。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は池袋駅から徒歩2分、全32室にドライサウナブース（檜造り）かミストサウナブースがある。水風呂は大型バスでの冷水浴で、冷水浴用の氷の提供もあるのが街なか型らしい工夫。サウナハットとポンチョの貸し出しまで用意されている。</p>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜・高山）は、JR高山駅から徒歩約3分の1日1組限定サウナスイート。83㎡にフィンランド式×モリス式のハイブリッドサウナ（ケルケスストーン使用）と深めのバイブラ機能付き水風呂が入る。駅近でありながら貸し切りという、都市型と一棟貸しの間の形だ。</p>
<p><a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>（兵庫・神戸）は、地下鉄三宮駅から徒歩約5分、JR三ノ宮・阪急・阪神の各三宮駅からは徒歩約7分。対象はSAUNA QUEEN ROOM（37㎡・定員2名）で、ボタン式ロウリュのプライベートサウナと客室内の水風呂を備える。駐車場はないと公式に出ているので、最初から電車前提の宿である。</p>
<h2>🚃 徒歩7〜10分、街歩きの途中にある宿</h2>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（奈良）はJR奈良駅から徒歩7分、三条通りに面した最大14名の一棟貸し。1階にプライベートサウナと壺型水風呂、檜風呂があり、奈良公園や東大寺へも歩いて行ける。観光の徒歩と宿までの徒歩が同じ方向に続く立地だ。</p>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）はJR仙台駅から徒歩約8分。サウナ付き客室は3タイプ計9室で、水風呂は常時12℃のチラー管理、サウナ室内からテレビが見え、ととのいイスは2台ある。出張の夜に駅から歩いて着き、そのまま部屋で熱に入れる。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海）はJR熱海駅から徒歩約10分の一棟貸しで、サウナメーカーVanwavesの直営。HUUMのストーブで85〜90℃、セルフロウリュ可、温泉の露天風呂まで貸し切りだ。熱海の坂を10分歩く価値は、着いた先の設備で返ってくる。</p>
<h2>🕛 表記は「徒歩圏・数分」、そして少し歩く宿</h2>
<p><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXRホテルズ＆リゾーツ</a>（東京・目黒）は、公式案内では目黒駅から「徒歩数分」。リニューアル客室11室（全室70㎡以上）に客室内プライベートサウナがあり、チェックアウトは12時と遅い。朝に1回熱に入ってからゆっくり出られるのが、駅近以上に効く条件かもしれない。</p>
<p><a href="../hotel/totonoi-base-hiroshima.html">TOTONOI BASE HIROSHIMA</a>（広島）は広島駅徒歩圏のアパートメントホテルで、全10室に客室備え付けのプライベートサウナがある。ロウリュや水風呂の仕様は公式で明記を確認できていないため、この記事でも距離と「全室サウナ付き」の2点だけを根拠に載せている。仕様は予約前に公式で確かめてほしい。</p>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>（兵庫・豊岡）は、JR城崎温泉駅から徒歩約15分とこの特集ではいちばん歩く。その代わり、12:30〜18:00到着の特急に合わせた共同送迎バスがある。対象は特別室22号室のスチームサウナで、温泉街を歩いて着く時間も含めて城崎の滞在になる。</p>
<h2>🔑 駅近でも、サウナは館内の貸切型の宿</h2>
<p>ここからの3軒は、サウナが客室ではなく館内の貸切・プライベート利用の形だ。距離の近さは同じでも、予約の取り方と使い勝手は上の10軒と違う。</p>
<p><a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（大阪）は大阪メトロ大阪港駅から徒歩1分。屋上に宿泊者限定・事前予約制の貸切テントサウナと屋外ジャグジーがある。駅から最速で着いて、熱は屋上で受ける形だ。</p>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良）はJR奈良駅から徒歩5分。全42室に人工ラドン温泉があり、サウナはロウリュできる貸切型で水風呂も備える。えにしと同じ奈良駅圏で、一棟貸しとホテル型を選べる。</p>
<p><a href="../hotel/sakura-garden-hotel-osaka.html">SAKURA GARDEN HOTEL</a>（大阪）はJR桜ノ宮駅から徒歩6分、JR大阪駅から桜ノ宮駅まで2駅5分の距離にある。サウナは宿泊者限定のプライベートサウナだ。大阪駅圏の用事のついでに、夜の1枠を熱に使う使い方が向く。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>徒歩分数は公式案内の表記です。大きな荷物がある日や雨の日は、同じ分数でも体感が変わります。送迎の有無（三木屋のように特急接続のバスがある宿もあります）は予約時に確かめてください。</li>
<li>貸切型の3軒は、着いてすぐ入れる客室サウナとは仕組みが違います。事前予約制かどうか、当日の空き枠の取り方を先に確認するのが確実です。</li>
<li>駅から歩ける宿をエリアで探す場合は、<a href="../search/">施設検索</a>でエリアを絞り、各施設ページの「所在地・アクセス」を見てください。週末の組み立ては<a href="weekend-sauna-trip-guide.html">週末サウナ旅ガイド</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">電車で行けるサウナ付きの宿13軒 — 駅から歩いて着く、車なしのサウナ旅</a></h3><p>特集。最寄り駅から徒歩で着く13軒だけを集めました。霧島神宮駅1分の霞燦、池袋駅2分のhisoca、高山駅3分のFAV LUX。貸切型の3軒は分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
