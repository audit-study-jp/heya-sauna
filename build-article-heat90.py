#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='hot-sauna-rooms'
TITLE='90℃に届くサウナ付きの宿13軒｜熱さで選ぶ客室サウナ'
DESC='サウナ室の最高温度が90℃以上に届くことを各施設ページで確認できた宿13軒。100℃を超える薪ストーブと特注アイスバス、ダイヤルで100℃まで上げられる仙台の客室、湖の水をかけ流す洞爺湖の水風呂まで、熱の作り方と冷まし方で選びました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"90℃に届くサウナ付きの宿13軒 — 熱さで選ぶ客室サウナ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"90℃に届くサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 90℃に届くサウナ付きの宿</p>
<h1>90℃に届くサウナ付きの宿13軒 — 熱さで選ぶ客室サウナ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、サウナ室の最高温度が90℃以上に届くことを各施設ページで確認できた宿だけです（2026年12月7日確認）。温度は設定や当日の条件で変わる表示であり、到達を保証するものではありません。対象が一部の客室・棟・貸切サウナに限られる宿は、その条件を本文に書いています。</p>
<p class="lead">扉を開けた瞬間に熱が顔に当たる。温度計の針は100の手前で止まらず、ロウリュの蒸気が天井から降りてくる。ぬるめの熱で長く入る夜もいいけれど、短く、強く熱くなりたい夜がある。掲載265軒のうち、室温が90℃以上に届くことを確認できた13軒を、熱の作り方で並べました。</p>
<h2>100℃に届く、超える — 上限まで熱くできる宿</h2>
<p><a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>（福岡・糸島）は100℃超のスクエア型サウナに、特注のアイスバスが対になっています。熱の上限が高いだけでなく、冷まし先も氷の側に寄せた構成です。1〜6名のヴィラ全体の貸切で、犬と一緒に泊まれる棟でもあります。</p>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>（東京・奥多摩）は古民家一棟貸切の薪ストーブサウナで100℃超。水風呂は湧水で水深80cmです。電気ではなく薪で上限まで持っていく熱で、ウッドデッキの外気浴までが敷地の中で続きます。最大6名。</p>
<p><a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a>（北海道・富良野）のプライベートサウナは最大100℃でセルフロウリュができます。ただしサウナ付きの明記があるのはEタイプ、水風呂があるのはAタイプと、タイプごとに対象が分かれます。100㎡超のヴィラ各タイプから、サウナを優先するならEタイプを選んでください。</p>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川・新横浜）のプライベートサウナ付き客室は14室あり、室温は約70〜100℃の幅で示されています。水風呂は約17〜18℃で、氷で温度を調整できます。チェックイン時にサウナアロマを選べるため、熱くした室内に香りを重ねる入り方もできます。</p>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）のSaunaツイン〜晩翠〜は、温度ダイヤルで80／90／100℃に調整できます。自分で上限を選べる客室で、水風呂はチラー付きで常時12℃、湯船も別にあります。サウナ室内からはスピーカーを通じてテレビの音声が聞けるため、熱い室内でも番組を聞きながら入っていられます。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松 庵治）の屋外サウナは、ホストの案内で適温が80〜100℃とされています。冷まし先は専用の水風呂ではなくL字型の屋外プールで、砂浜まで徒歩30秒の1日1組の一棟貸しです。温度の出どころがホスト案内である点は、他の施設の公式スペック表示と分けて読んでください。</p>
<h2>90℃まで — ダイヤルと設計で上限が決まる宿</h2>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>（静岡・熱海）のサウナ・温泉付ジュニアスイートは24／25階の63㎡で、客室サウナは90℃、定員2名。水風呂と客室温泉が同じ部屋にあり、高層階のオーシャンビューと熱を両方取る客室です。</p>
<p><a href="../hotel/toya-manseikaku.html">洞爺湖万世閣ホテルレイクサイドテラス</a>（北海道・洞爺湖）の特別室サウナ付客室は西館7階の90㎡で、展望サウナは90℃まで調節でき、セルフロウリュもできます。テラスの水風呂は洞爺湖の水のかけ流しで、湖を見渡す位置に熱と冷たさが並びます。</p>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>（静岡・御殿場）は、客室のIn-room Saunaに加えて1階に90℃の貸切サウナがあります。貸切側の水風呂は15℃・水深90cmで、外気浴は富士山ビューのバルコニーです。貸切は最大8名、料金は平日12,000円／休日14,000円（2名まで・2時間）です。</p>
<p><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（愛知・名古屋）の宿泊者専用プライベートサウナはサウナ室90℃、水風呂13℃、ボタン式ロウリュで、7:00〜00:30まで予約制で使えます。客室サウナ付きの客室もあるホテルですが、この90℃は貸切側の数字です。錦の街中で、熱と冷たさの両方に数字が付いた貸切として選んでください。</p>
<p><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a>（神奈川・湯河原）は部屋ごとに熱の作り方が違います。ドライサウナは80〜90℃、ロウリュサウナは70〜80℃で、対象は「漱石」「藤村」「東雲」の3室。水風呂は東雲にはあり、藤村にはなく、漱石は内風呂で代用する構成です。上限の熱を求めるならドライ側の部屋を選んでください。</p>
<h2>約90℃ — バレルとメーカー直営の上限</h2>
<p><a href="../hotel/seaside-terrace-kamogawa.html">シーサイドテラス千葉鴨川</a>（千葉・鴨川）のヴィラ棟2棟には国産ヒノキのバレルサウナがあり、約90℃でセルフロウリュができます。専用の水風呂の明記はなく、冷まし先は客室プールです。海沿いのヴィラで、バレルの上限まで熱くする入り方ができます。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海）はサウナの設計・製造・施工を行うVanwavesの直営の一棟貸しで、ストーブはHUUM、室温は85〜90℃と発表されています。メーカー自身が作ったサウナ室の上限が90℃で、隣には陶器製の浴槽の水風呂があります。利用時間は7:00〜21:00です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>表示温度は上限や設定幅であり、当日の到達温度を保証するものではありません。熱くしたい人は、ロウリュができるかどうかも合わせて見てください。ロウリュは体感を上げるため、上限が同じでも入り方が変わります。</li>
<li>対象の限定に注意してください。富良野はサウナ付きの明記がEタイプ、白雲荘は部屋ごとにサウナの種類と水風呂の有無が違い、名古屋の90℃は客室ではなく予約制の貸切サウナの数字です。</li>
<li>熱さだけで選ぶと冷まし先で差が出ます。チラーで12℃を保つ仙台、氷で調整できる新横浜、湖の水のかけ流しの洞爺湖、プールで冷ます鴨川と庵治まで、各施設ページで水風呂の条件を合わせて確認してください。冷たさで選びたい人は<a href="chiller-cold-bath-rooms.html">チラー付きの特集</a>へ、形で選びたい人は<a href="barrel-sauna-rooms.html">バレルサウナの特集</a>へ。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">90℃に届くサウナ付きの宿13軒 — 熱さで選ぶ客室サウナ</a></h3><p>特集。室温が90℃以上に届くことを確認できた13軒だけを集めました。100℃を超える薪ストーブ、ダイヤルで100℃まで上げられる客室、湖の水をかけ流す水風呂まで、熱の作り方と冷まし方で選んでいます。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/bbq-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
