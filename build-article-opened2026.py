#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='opened-2026-sauna-rooms'
TITLE='2026年に開業したサウナ付きの宿21軒｜今年生まれた新しい宿だけ'
DESC='2026年に開業したサウナ付きの宿21軒を、一棟貸し・ヴィラ13軒とホテル8軒に分けて紹介。12月5日開業の池袋hisoca、11月開業の神戸BASE LAYERと韮崎ohm、10月開業の河口湖 郷-GO-ほか。あわせて2026年に新しい客室が生まれた3軒も分けて載せました。水風呂やロウリュが未確認の宿は、その旨を書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"2026年に開業したサウナ付きの宿21軒 — 今年生まれた新しい宿だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"2026年に開業したサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 2026年に開業したサウナ付きの宿</p>
<h1>2026年に開業したサウナ付きの宿21軒 — 今年生まれた新しい宿だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、各宿の施設ページに載せた公式確認済みの開業時期で確かめられた宿だけです（2026年12月8日時点）。開業ではなくリニューアルや新客室で生まれた宿は、最後の節に分けて書きました。水風呂やロウリュの可否が公式で取れていない宿は、確認中と明記しています。</p>
<p class="lead">新しい宿には、まだ誰の癖も付いていない熱がある。掲載265軒のうち、2026年に開業したことが公式に確かめられたのは21軒だった。いちばん新しいのは12月5日に開いたばかりの池袋の1軒で、開業からまだ3日しか経っていない。</p>
<h2>🏡 一棟貸しとヴィラの新顔、13軒</h2>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄・本部町）は、2026年2月の一般予約開始で出てきた1日1組のサウナ専業ヴィラだ。3階建て105㎡を6名で貸し切り、サウナはHARVIAのLEGEND125にヒノキのコの字ベンチ、水風呂はチラー付きで2名が同時に入れる。水深110cmのインフィニティ露天風呂は、冬には常温水を張って深い水風呂としても使える作りになっている。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松市庵治）は2026年2月開業で、砂浜まで歩いて30秒の場所に立つ。屋外サウナの適温は80〜100℃とホストが案内し、出たら隣のL字型プールに腰まで浸かって波の音を聞きながら冷ます。専用の水風呂ではなくプールで冷ます設計なので、冬は海辺の水の冷たさがそのまま来る点は先に書いておく。</p>
<p><a href="../hotel/taniike-so.html">谷池荘 TANIIKE SO</a>（兵庫・南あわじ）は2026年4月に開業した一棟貸しで、主役はテラスの大型プール、その脇に広々とした本格サウナが付く。敷地は塀に囲われていて、プールもサウナも同行者だけのものになる。水風呂の有無は公式に出ていないため、冷まし方はプールと屋外シャワーが前提の宿だ。</p>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路市）は、2026年4月10日オープンの1日1組ヴィラで、563坪の敷地ごと借りる形になる。ヒノキのサウナ室はHARVIAのヒーターでロウリュができ、温まったあとはプールとデッキの外気浴へ進む。専用の水風呂の案内は公式に出ていないので、水の冷たさで選ぶ宿ではない。</p>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（奈良・奈良市）は2026年5月開業の一棟貸しで、最大14名・寝室4室、JR奈良駅から徒歩7分の街なかにある。木のプライベートサウナを出た先に壺型の水風呂と檜風呂が並び、熱・冷・休息の移動が短く済む導線だと運営発表にある。ロウリュの可否は公式発表で取れていない。</p>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（沖縄・今帰仁村）は2026年6月12日開業の平屋1棟で、東シナ海へ夕日が沈む高台に立つ。公式サイト自身が「サウナでととのったままプールへ、そのまま飛び込める動線にこだわりました」と書く宿で、水風呂にはチラーが付き、サウナはHARVIAの電気式で3〜4名が入れる。美ら海水族館まで車で約15分という北部観光の拠点にもなる。</p>
<p><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>（山梨・北杜市）は2026年7月に開いた、三角窓のガラス張り一棟貸しである。サウナは浴室の中のプライベートサウナでヒーターはHARVIA製、窓の向こうには八ヶ岳の山並みが広がる。専用水風呂の明記は発表で取れておらず、隣の展望バスと景色を分け合う形だ。</p>
<p><a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>（兵庫・淡路市）は2026年7月開業で、オリーブ園の中に立つ4棟すべてにプライベートプールと専用サウナが付く。ロウリュのアロマは園のオリーブそのもので、サウナの香りまで土地の産物で閉じる宿は淡路の掲載でもここだけだろう。水風呂の明記は運営ページで取れていない。</p>
<p><a href="../hotel/scene88-awaji.html">SCENE88</a>（兵庫・淡路市佐野）は2026年のゴールデンウィークに開業した1日1組のヴィラだ。プールサイドのバレルサウナは24時間使えてセルフロウリュもでき、温まったあとはプールへ入るのが公式の想定ルートになっている。冷やす場所がプールであることを、最初から設計に入れた1棟である。</p>
<p><a href="../hotel/yudo-awaji.html">湯導-yudo-</a>（兵庫・南あわじ）は2026年10月23日開業の全3棟で、全棟にバレルサウナと専用水風呂が付き、サウナは24時間いつでも使える。締めは人工ラドン温泉の露天風呂で、サウナ→水風呂→露天風呂の全部が棟の中で閉じる。西淡三原ICから車で2分という近さも、週末の移動を軽くする。</p>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（山梨・河口湖町大石）は2026年10月24日開業の1日1組・最大7名の一棟貸しになる。屋外のバレルサウナはエストニア産で、室内のパノラマガラスの向こうに富士山が見える。屋外には専用の水風呂とジェットバスも並び、バルコニーまで含めて「富士山を見るため」に並んだ配置だ。ロウリュの可否は公式に明記がない。</p>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎市）は2026年11月21日開業で、約400年の古民家を再生した1日1組の宿だ。サウナはHarvia Cilindro 6に手づくりの檜ベンチ、隣にタイルの水風呂、外には南アルプスを向く外気浴デッキが付く。水風呂は暖かい季節で約15℃、冬は山の水道水そのままの冷たさになるという。標高約500mのぶどう畑の丘で、窓の端に八ヶ岳がのぞく。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海）は2026年11月に開業した最大8名の一棟貸しで、作っているのがサウナメーカーVanwavesの直営という点が他と違う。サウナ室はサーモウッドのヒノキ、ストーブはHUUMで室温85〜90℃、セルフロウリュもできる。利用時間は7:00〜21:00で、水風呂は隣の陶器製の浴槽、温泉の露天風呂まで貸切になる。熱海駅から徒歩約10分だ。</p>
<h2>🏙 ホテルの新顔、8軒</h2>
<p><a href="../hotel/sky-hill-izukogen.html">SKY-HILL HOTEL伊豆高原</a>（静岡・伊東市）は2026年7月18日開業で、サウナ付きは半露天付き客室7室のうち2室だけに限られる。運営発表では大室山を望む外気浴も案内されている。水風呂とロウリュの可否は公式で明記が取れていないため、熱のあとの冷まし方は予約時に確かめたい宿だ。</p>
<p><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>（宮崎・宮崎市）は2026年7月開業で、サウナが付くのは笹野美紀恵氏プロデュースの「サウナージュ」付き客室である。客室一覧ではサウナ室用スピーカーを備える40㎡キング（定員2名）などが確認でき、全室が大淀川沿いのリバービューに面する。客室の水風呂は確認中で、15℃と9度の2種のチラー付き水風呂は館内スパ側の設備だ。</p>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>（静岡・熱海）は、2026年8月に開いた「サウナ・半露天風呂付ツイン」2室だけが対象になる。客室内のバレルサウナでロウリュができ、隣のジャグジー半露天風呂は温浴にもクールダウンにも使える。ただし半露天風呂は温泉ではなく部屋に眺望もないので、熱海の温泉は大浴場で、部屋はサウナのために取る割り切りが要る。</p>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良・奈良市）は2026年8月29日にグランドオープンした全42室で、JR奈良駅から徒歩5分に立つ。サウナが付くのはロイヤルキングスイートなどのサウナスイートで、145㎡超のロイヤルキングには露天風呂・ロウリュサウナ・水風呂・岩盤浴まで揃う。全室に人工ラドン温泉がある構成だ。</p>
<p><a href="../hotel/sanu-awajishima-1st.html">SANU 2nd Home 淡路島1st</a>（兵庫・淡路市）は2026年10月1日開業の会員制セカンドホーム拠点で、会員でなくても1泊から泊まれる。全室にプライベートサウナがあり、棟は定員4名のMediumと6名のLargeの2サイズから選ぶ。大阪湾を望む東向きの高台で、朝日側に建っている。水風呂とロウリュの方式は公式発表で取れていない。</p>
<p><a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>（兵庫・神戸）は2026年11月10日開業の全82室で、客室サウナがあるのは11タイプのうち「SAUNA QUEEN ROOM」だけだ。37㎡の部屋の中にボタン式ロウリュのサウナと水風呂が入り、三宮の各駅から徒歩5〜7分の街歩きの拠点になる。温泉はない代わりに、街の予定の合間に部屋の熱へ戻れる距離感がこの宿の売りになる。</p>
<p><a href="../hotel/tovilla-niigata-honcho.html">TOVILLA STAY 新潟本町</a>（新潟・新潟市）は2026年5月30日開業の全6室で、サウナがあるのは各定員10名のスイートルーム（room E・F）だ。運営発表では外気浴まで含めた体験ができるとあり、本町通の街なかで10名規模の部屋に熱を持ち込んだ形になる。水風呂とロウリュの可否は公式で取れていない。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は2026年12月5日開業で、この記事の時点で開業から3日しか経っていない。全32室にサウナが付き、檜造りのドライサウナ（セルフロウリュ対応）かミストサウナかは客室タイプで決まる。水風呂の代わりは大型バスでの冷水浴で、冷水浴用の氷の提供もある。池袋駅から徒歩2分という立地で、客室は平均37㎡だ。</p>
<h2>✨ 開業ではなく、2026年に新しい客室が生まれた3軒</h2>
<p><a href="../hotel/onesuite-the-grand.html">One Suite THE GRAND</a>（沖縄・古宇利島）は、2026年10月8日に新客室プールヴィラスイート（全4室）が生まれた美食宿である。洞窟を思わせるフィンランド式サウナはセルフロウリュに対応し、その奥に水風呂がある。室内54.2㎡にサウナ15.9㎡、定員3名という配分は、部屋の面積の3割近くを熱に割いた新客室らしい数字だ。</p>
<p><a href="../hotel/okuyugawara-yui.html">奥湯河原 結唯 -YUI-</a>（神奈川・湯河原）は、2026年5月にリニューアルした本館の3室が対象になる。客室露天風呂に加えて、ロウリュ付きのプライベートサウナと水風呂が部屋に揃った。奥湯河原の谷あいの静けさの中で、湯と熱と水が部屋から出ずに一巡する。</p>
<p><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXR</a>（東京・目黒）は、2026年12月3日にリニューアルで生まれ変わった11室だけにプライベートサウナが付く。いちばん小さい部屋でも70㎡、最大のスイートは120㎡ある。水風呂やロウリュの仕様は公式に出ていないので、サウナの作り込みではなく、約100年続く館内の空気と部屋の広さで選ぶ宿だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>開業したばかりの宿は、料金や利用条件が開業記念の形で出ている場合があります。One Suite THE GRANDの新客室も、料金は開業記念プランの発表値で、通常料金は予約時の確認が必要です。</li>
<li>「2026年開業」と「2026年に新しい客室ができた」は分けて書きました。雅叙園東京と結唯はリニューアル、One Suite THE GRANDは新客室の追加です。</li>
<li>水風呂が確認中の宿（A-Frame八ヶ岳／谷池荘／SKY-HILL／SANU淡路島／TOVILLA新潟ほか）は、冷まし方を予約前に公式へ確かめてください。プールで冷ます設計の宿（庵治／SCENE88／谷池荘）も、水風呂とは分けて読んでください。</li>
<li>部屋選び全体の確認手順は<a href="booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a>、部屋の取り違えを避けたい場合は<a href="all-rooms-sauna-hotels.html">どの部屋を選んでもサウナがある宿18軒</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">2026年に開業したサウナ付きの宿21軒 — 今年生まれた新しい宿だけ</a></h3><p>特集。今年開業したばかりの宿だけを集めました。12月5日開業の池袋hisoca、11月開業の神戸BASE LAYERと韮崎ohm、10月開業の河口湖 郷-GO-ほか一棟貸し13軒とホテル8軒。リニューアルや新客室で生まれた3軒は分けて載せています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
