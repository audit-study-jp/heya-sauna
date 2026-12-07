#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='harvia-sauna-rooms'
TITLE='HARVIAのストーブがあるサウナ付きの宿19軒｜機種と組み合わせで選ぶ'
DESC='フィンランドのサウナストーブメーカーHARVIA（ハルビア）の採用を各施設ページで確認できた宿19軒。Cilindro 6を使う古民家と郡上の一棟、LEGEND125の本部、約80℃で調整できる都心の客室サウナ、チラー付き水風呂と組むCOCO VILLA各棟まで、機種名と水風呂・ロウリュの組み合わせで並べました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"HARVIAのストーブがあるサウナ付きの宿19軒 — 機種と組み合わせで選ぶ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"HARVIAのストーブがある宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ HARVIAのストーブがある宿</p>
<h1>HARVIAのストーブがあるサウナ付きの宿19軒 — 機種と組み合わせで選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、ストーブ／ヒーターがHARVIA製であることを各施設ページで確認できた宿だけです（2026年12月7日確認）。メーカー名の記載があっても公式本文で確認できなかった宿（草津ナウリゾートホテル）は載せていません。石橋邸のようにサウナが宿泊オプションの宿は、その旨を明記しています。</p>
<p class="lead">サウナ室に入って、まずストーブを見る。円柱型のCilindro、石を積むLEGEND、壁掛けの小型機。HARVIAはフィンランドのストーブメーカーで、客室サウナの採用例がいちばん多いブランドです。掲載265軒のうち採用を確認できた19軒を、機種が分かる宿、水風呂との組み合わせが強い宿、部屋の中で完結する宿に分けて並べました。</p>
<h2>機種名まで分かる宿</h2>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎）は、築約400年の移築古民家を再生した1日1組の一棟貸しで、ストーブは Harvia Cilindro 6。円柱の本体の周りに石を積むタイプで、ベンチは手づくりの檜、冷まし先はタイル張りの水風呂（暖かい季節は約15℃）です。古い梁の下で新しいストーブが湯気を上げる組み合わせは、この棟だけのものです。</p>
<p><a href="../hotel/higenos-gujo.html">sauna &amp; villa Higenos</a>（岐阜・郡上）も同じ Cilindro 6 で、こちらはロウリュ可、水風呂は川の水を引いた天然の水風呂です。同じ機種でも、水の出どころが違うとセットの印象は変わります。</p>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄・本部）は HARVIA LEGEND125。石を大量に積むタイプで、ロウリュ可、チラー付き水風呂と水深110cmのインフィニティ露天風呂が続きます。1日1組・3階建て105㎡の棟で、美ら海水族館まで車で約5分です。</p>
<h2>チラー付き水風呂と組む一棟貸し</h2>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（沖縄・今帰仁）は室内サウナ（3〜4名・セルフロウリュ可）にチラー付き水風呂（1名用）とプライベートプール。ストーブの素性と冷まし先の両方が仕様表で読める棟です。</p>
<p><a href="../hotel/coco-villa-kitakaruizawa.html">COCO VILLA 北軽井沢01</a>（群馬・嬬恋）は室内サウナとチラー付き水風呂、ウッドデッキの外気浴で最大10名。ただし水風呂は冬季（11〜3月）利用不可で、冬に行く場合は条件が変わります。</p>
<p><a href="../hotel/coco-villa-minakami.html">COCO VILLA みなかみ</a>（群馬・みなかみ）は電気式でセルフロウリュ可、デッキに水風呂と露天風呂が並びます。水風呂は冬季利用不可です。</p>
<p><a href="../hotel/coco-villa-itoshima.html">COCO VILLA 糸島</a>（福岡・糸島）は公式の仕様表にHARVIA・チラーあり・セルフロウリュあり・外気浴あり・水風呂1名用と項目ごとに書かれている、情報の読みやすい1棟です。</p>
<h2>部屋と棟の中で完結する宿</h2>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>（沖縄・那覇）のサウナ付プレミアツインは最上階の1室だけで、HARVIA製ストーブは約80℃で調整可、専用バスタブにはチラーの冷水口（16.5℃）があります。扉を閉めれば、部屋を出ない静けさの中で熱と冷たさを往復できる。冷ましたあとはドライエリアのととのいチェアに座るまでが、部屋の中だけで完結する都市型の代表です。</p>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>（北海道・札幌）も同じ作りで、客室と13階の貸切個室サウナの両方がHARVIA製・約80℃調整可です。</p>
<p><a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>（東京・渋谷 千駄ヶ谷）は1日1組の貸切スイート（50㎡・最大4名）で、セルフロウリュ可、水風呂は約15℃、専用屋外デッキで外気浴までが1組の範囲に収まります。</p>
<p><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>（長野・長野）のスイート／ジュニアスイートは客室サウナ（セルフロウリュ可）と水風呂、外気浴デッキを備え、24時間使えます。時間を気にせず入れる条件は<a href="anytime-sauna-rooms.html">24時間の特集</a>でも扱っています。</p>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形・米沢 滑川温泉）は一棟貸しのN棟・S棟の両棟にHARVIA製サウナ（ロウリュ可）と水風呂があり、どちらの棟を選んでも条件が同じです。</p>
<p><a href="../hotel/hakone-fuga.html">箱根風雅</a>（神奈川・箱根 仙石原）はバレルサウナ＋露天風呂付き客室が2室、テラスにととのいチェア2脚。バレルの熱源がHARVIA製です。</p>
<p><a href="../hotel/rusutsu-resort-wellness.html">ルスツリゾートホテル ウェルネスルーム</a>（北海道・留寿都）はプライベートバレルサウナでアロマロウリュ可、冷まし先は五右衛門風呂スタイルの水風呂です。</p>
<p><a href="../hotel/erusa-rusutsu.html">Erusa Rusutsu</a>（北海道・留寿都）は3LDK・120㎡の一棟ヴィラ（定員6名）で、洗面所の奥にHARVIAストーブのプライベートサウナがあります。</p>
<p><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>（山梨・北杜）はガラス張りの三角屋根の一棟で、浴室にHARVIA製ヒーターのプライベートサウナと展望バスがあり、八ヶ岳の山並みを望みます。</p>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路島）はヒノキのサウナ室にHARVIAヒーター（ロウリュ可）、温まったあとはプールへ。専用の水風呂の案内は公式に出ていないため、水の冷たさで選ぶ宿ではありません。</p>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫・洲本 由良）は独立型のサウナルームと岩盤浴、室内ジャグジーを持つ1日1組の棟で、プライベート桟橋に船が横付けできます。</p>
<p><a href="../hotel/hitaru-ishibashitei.html">hitaru 石橋邸</a>（広島・北広島町）は築100年超の蔵を改装した蔵サウナ（セルフロウリュ可）で、蔵内に水風呂があります。ただしサウナ利用は宿泊オプション（55,000円・税込）で、宿泊料に含まれない点は他の18軒と違います。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>同じHARVIAでも機種と出力で熱の立ち上がりは変わります。機種名が公式に出ているのは Cilindro 6（韮崎・郡上）と LEGEND125（本部）の3軒で、残りはメーカー名までの確認です。</li>
<li>水風呂の冬季休止に注意してください。北軽井沢とみなかみのCOCO VILLAは冬季に水風呂が使えません。チラー付きかどうかは<a href="chiller-cold-bath-rooms.html">チラーの特集</a>、温度で選びたい人は<a href="hot-sauna-rooms.html">90℃の特集</a>も合わせてどうぞ。</li>
<li>対象の限定を確認してください。那覇・札幌のアンドルームスはサウナ付きが最上階の1室だけ、箱根風雅は2室だけです。石橋邸はオプション料金が別にかかります。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">HARVIAのストーブがあるサウナ付きの宿19軒 — 機種と組み合わせで選ぶ</a></h3><p>特集。フィンランドのストーブメーカーHARVIAの採用を確認できた19軒だけを集めました。Cilindro 6の古民家、LEGEND125の本部、チラー付き水風呂と組む一棟貸しまで、機種名と冷まし方で並べています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/view-from-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
