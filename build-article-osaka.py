#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='osaka-sauna-rooms'
TITLE='大阪で客室サウナ付きの宿を選ぶ｜全16室の南港、道頓堀の水風呂15℃、天王寺の一軒家、貝塚のチラー水風呂'
DESC='大阪府内の客室サウナ掲載11軒（CANALIS南港、CINQSなんば、道頓堀クリスタルⅡ別館・Ⅲ、eni.suite天王寺、今昔荘通天閣、不死王閣別邸悠然、大坂屋縁、HOTEL SAILS、SAKURA GARDEN、Sanrriott USJ周辺）を、公式確認できた事実だけで比べます。客室型と館内・屋上型の区別もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"大阪で客室サウナ付きの宿を選ぶ — 全16室の南港、道頓堀の水風呂15℃、天王寺の一軒家、貝塚のチラー水風呂","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"大阪で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>大阪で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。</p>
<p class="lead">大阪府内で客室サウナを確認できた掲載は<strong>11軒</strong>です。並びは温泉地型とまるで違います。南港には全室サウナ付きのレジデンス、道頓堀には水風呂の温度まで公式に出ている都市型ホテル、天王寺と通天閣には一軒家まるごとの貸切があって、貝塚まで足を伸ばせばチラーで冷やす水風呂の一棟貸しがあります。もうひとつ大阪らしいのは、「客室の中」ではなく屋上や館内にある型が2軒混ざっていること。この記事ではその区別も隠さず書きます。</p>
<h2>南港と難波: 全室型と「2室だけ」型</h2>
<p><a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort &amp; Spa Residence</a>は南港のレジデンス型で、全16室・5タイプすべてに専用サウナ・水風呂・キッチンが付きます。「サウナは宿泊料金に含まれます。滞在中の利用予約は不要です」と公式に明記されていて、着いたらすぐ熱に入れる形です。取り違えの心配がないのは、この宿がいちばん分かりやすいところです。<a href="../hotel/cinqs-hotel.html">CINQS HOTEL</a>はなんば駅近くの対照的な型で、サウナが付くのは「SIGNATURE SAUNA ROOMS」の2室（Suite with sauna／Family Room with sauna）だけ。全室サウナ付きではないので、予約は客室名まで指定してください。</p>
<h2>道頓堀: 水風呂15℃と「人間洗濯機」の2軒</h2>
<p><a href="../hotel/dotonbori-crystal2-bekkan.html">道頓堀クリスタルホテルⅡ 別館</a>は、公式LP「SAUNA STAY OSAKA」の対象プランに挙がる宿で、設備としてサウナ／水風呂（15℃）／ロウリュウが明記されています。都市型ホテルで水風呂の温度まで公式に出ている例は多くありません。<a href="../hotel/dotonbori-crystal3.html">道頓堀クリスタルホテルⅢ</a>の対象は「サウナ＆人間洗濯機ルーム」。バレルサウナとミライ人間洗濯機を組み合わせた客室で、公式LPにサウナ／ロウリュウの明記があります。普通の客室サウナとは設備の組み立てが違う、道頓堀らしい変わり種です。</p>
<h2>天王寺と通天閣: 一軒家を丸ごと借りる2軒</h2>
<p><a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a>は天王寺エリアの貸切一軒家（最大16名・4LDK）で、プライベートサウナに加え、製氷機で氷を入れられる水風呂と、浴室直結テラスでの外気浴まで公式に明記されています。価格は40,000円／泊〜（公式確認済み）。大人数で熱を囲むなら大阪ではこの形が筆頭です。<a href="../hotel/konjakuso-tsutenkaku.html">今昔荘 大阪 通天閣 －蒸風呂邸－</a>は通天閣エリアの町家型で、137㎡・3階建ての一棟貸し（最大12名）。公式FAQに「宿泊者だけで使える貸切サウナと水風呂」とあります。下町の真ん中で一軒家ごと借りる、という体験自体がこの宿の個性です。</p>
<h2>池田と貝塚: 市外に出ると温泉とチラー水風呂</h2>
<p><a href="../hotel/fushio-kaku-yuzen.html">伏尾温泉 不死王閣 別邸 悠然</a>は池田市の伏尾温泉にある一棟貸切の別邸です。公式は専用バレルサウナを「プライベートサウナ」として紹介し、「ロウリュをはじめ自分スタイルで」と案内しています。棟内にはシルキージャグジーと温泉露天風呂もあり、サウナのあとに温泉へ移れる構成です。<a href="../hotel/osakaya-en.html">Hotel＆Sauna 大坂屋 －縁－</a>は貝塚市の一棟貸し（宿泊定員最大8名）で、屋外のチラー付き水風呂は夏14℃設定／冬は約8〜10℃と、温度設定まで公式に出ています。庭園を望む屋外の外気浴スペースと、Harviaヒーターでのロウリュも明記あり。日帰りの個室サウナも行う施設なので、宿泊は「一棟貸しでサウナと一体」の形だと理解して予約してください。</p>
<h2>客室の外にある2軒: 屋上と館内（区別して書きます）</h2>
<p><a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>は大阪港駅の目の前で、サウナは客室ではなく屋上にあります。宿泊者だけが屋上を貸し切れて、テントサウナと屋外ジャグジーが使えます。水風呂はなく、クールダウンはヘッドシャワーが公式の案内です。その割り切りでよければ、海遊館観光とサウナを同じ1日に収められます。<a href="../hotel/sakura-garden-hotel-osaka.html">SAKURA GARDEN HOTEL</a>は桜ノ宮駅から徒歩6分、大阪駅まで電車で5分の立地で、館内に宿泊者限定のプライベートサウナがあります。水風呂や料金は公式サイトのトップでは確認できなかったため、確認中として載せている。仕事や観光の拠点にサウナを1枠足す使い方の宿です。</p>
<h2>USJ周辺: 棟の取り違えに注意</h2>
<p><a href="../hotel/sanrriott-south-villa.html">Universal front villa Sanrriott SOUTH Villa</a>は桜島（USJ周辺）の一棟で、公式に「サウナ・エアブローバスを備えた」と明記されています。注意点は棟の区別で、NORTH Villaは岩盤浴のため対象外。予約時は SOUTH 側であることを必ず確認してください。</p>
<h2>選び方: 形の違いから入る</h2>
<ul class="check">
<li>取り違えなしで入りたいなら全室型のCANALIS（全16室）。CINQSは対象2室だけなので客室名の指定が前提です。</li>
<li>水の冷たさで選ぶなら、水風呂15℃明記の道頓堀クリスタルⅡ別館か、チラー設定（夏14℃／冬8〜10℃）の大坂屋縁。</li>
<li>大人数なら eni.suite天王寺（最大16名）か今昔荘通天閣（最大12名）。どちらも一軒家の一棟貸しです。</li>
<li>温泉と組み合わせたいなら伏尾温泉の不死王閣別邸悠然（温泉露天風呂が棟内）。</li>
<li>HOTEL SAILS（屋上）とSAKURA GARDEN（館内）は客室サウナではありません。その前提で選んでください。</li>
</ul>
<p>大阪府内の一覧は<a href="../area/kansai/osaka.html">大阪府の宿一覧</a>、関西地方全体は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>へ。関西地方の横断比較は<a href="kansai-sauna-rooms.html">関西地方で客室サウナ付きの宿を選ぶ</a>、客室にサウナがある宿の全国像は<a href="private-sauna-hotels.html">プライベートサウナのある宿 全国まとめ</a>にもあります。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">大阪で客室サウナ付きの宿を選ぶ — 全16室の南港、道頓堀の水風呂15℃、天王寺の一軒家、貝塚のチラー水風呂</a></h3><p>エリア深掘り。大阪府内の掲載11軒を、南港・難波の全室型と2室型、道頓堀の2軒、天王寺・通天閣の一軒家貸切、池田と貝塚の市外型、屋上・館内型の2軒、USJ周辺に分けて比べました。客室型と館内・屋上型の区別もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/tokyo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
