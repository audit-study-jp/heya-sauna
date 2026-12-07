#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='under-30000-sauna-rooms'
TITLE='3万円未満で泊まれるサウナ付きの宿8軒｜公式料金で確認できた分だけ'
DESC='公式の料金表・料金ページで1泊3万円未満を確認できたサウナ付きの宿8軒。1名あたり表示は2名利用時の合計に直し、平日限定・素泊まりなどの条件もそのまま併記しました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"3万円未満で泊まれるサウナ付きの宿8軒 — 公式料金で確認できた分だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"3万円未満で泊まれるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 3万円未満で泊まれるサウナ付きの宿</p>
<h1>3万円未満で泊まれるサウナ付きの宿8軒 — 公式料金で確認できた分だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、公式の料金表・料金ページ・公式予約のプラン一覧で金額と単位を確認できた施設だけです（2026年12月7日確認）。掲載265軒のうち、この条件で3万円未満と言えるのは8軒でした。残りの多くは公式が日程で変わる料金しか出しておらず、「安い」とは書けません。</p>
<p class="lead">夕方に着いて、荷物を置いたらまずサウナの電源を入れる。温まるまでの間に近くの店で夕食を済ませ、部屋に戻ればちょうどいい熱さになっている。水風呂で冷まして、椅子に座って、もう一度入る。この一連が、誰の予約枠にも割り込まれず、3万円未満で買える宿が8軒あります。金額は「1名あたり」表示のものは2名利用時の合計に直し、平日限定や素泊まりの条件は落とさず書きました。</p>
<h2>1万円台 — 部屋付きサウナがこの価格で</h2>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>（岩手・岩泉）は5,500円〜／名（素泊まり）。2016年の台風で被災した「ふれあいランド岩泉」が2025年4月に生まれ変わった体験型リゾートで、サウナは客室「andtime」の室内サウナと、グランピング2タイプのバレルサウナに付きます。全室共通ではないので、予約時はタイプ名まで確認してください。2名なら11,000円〜が目安です。</p>
<p><a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort &amp; Spa Residence</a>（大阪・南港）は13,950円〜／室（基本室料・税込、人数加算と宿泊税は別）。全16室に専用サウナと水風呂、キッチンまで付くレジデンス型で、この価格は「部屋にサウナがある」ことへの対価としてはかなり割り切った設定です。</p>
<p><a href="../hotel/hotel-hoqa.html">HOTEL HOQA 花色の湯</a>（名古屋）は15,980円〜／室（税込・公式料金表、月〜木）。竹炭高温のプライベートサウナはセルフロウリュ可で、個室露天風呂と岩盤浴も付きます。平日限定の価格なので、週末は公式料金表で変わります。</p>
<p><a href="../hotel/hotel-nuqu.html">HOTEL NUQU</a>（愛知・弥富）はサウナスイートが平日（月〜木）15,990円〜（税込、入湯税150円別）。バレルサウナはロウリュ可で、水風呂の代わりに「ととのいシャワー」、仕上げはリクライニングチェアでの外気浴という構成です。</p>
<h2>2万円台 — 一棟貸しでも届く価格</h2>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形・米沢 滑川温泉）は10,000円〜／名（税込・素泊まり、N棟。S棟は14,000円〜／名）。一棟貸しの両棟にHARVIA製サウナ（ロウリュ可）と水風呂があり、2名なら20,000円〜で棟ごと使えます。一棟貸しでこの価格帯は、掲載中でもここだけです。</p>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（滋賀・高島）は14,300円〜／名（税込・素泊まり、2名〜）で、2名利用時は28,600円〜。約200〜222㎡・寝室3室の一棟貸切別荘で、専用の水風呂槽はなく、公式は琵琶湖を水風呂として泳ぐ案内を出しています。湖に入る前提の宿なので、季節は選んでください。</p>
<p><a href="../hotel/mitoyotsuru-toji.html">三豊鶴TOJI</a>（香川・三豊）は基本プラン29,700円／2名〜。旧酒蔵の完全一棟貸しで、本格フィンランド式サウナ（セルフロウリュ可）と、酒の仕込み水100％の寝湯水風呂があります。蔵の中で熱と水を往復する体験に、追加の入場料はいりません。</p>
<p><a href="../hotel/villa-matilda.html">ヴィラマチルダ</a>（広島・廿日市 吉和）は1棟貸切29,800円〜（サウナ付き最安棟は別邸「秘湯」「五感」）。各棟にプライベートサウナと露天風呂があり、山あいの集落で棟ごとに完結します。3万円未満の一棟貸しとしては、条件の素直さで選びやすい1軒です。</p>
<h2>金額を読むときの注意</h2>
<ul class="check">
<li>「／名」表示は人数で合計が変わります。この記事では2名利用時の合計に直してありますが、3名以上では公式の単価で再計算してください。</li>
<li>平日価格が最安の宿が2軒（HOQA／NUQU）あります。週末・繁忙期の金額は公式料金表と予約画面で必ず変わります。</li>
<li>この8軒以外にも実際には安く泊まれる日があるはずですが、公式が静かな金額を出していない宿は「安い」と書かないのがこのサイトの決めです。予算で絞りたい人は<a href="budget-under-30000.html">予算ハブ</a>と<a href="../search/">宿を探す</a>もどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">3万円未満で泊まれるサウナ付きの宿8軒 — 公式料金で確認できた分だけ</a></h3><p>特集。公式の料金表・料金ページで1泊3万円未満を確認できた8軒だけを集めました。1名あたり表示は2名の合計に直し、平日限定・素泊まりの条件もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/large-group-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
