#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='top-floor-sauna-rooms'
TITLE='最上階のサウナ付き客室9軒｜いちばん上の階にだけ、熱がある'
DESC='サウナ付き客室が建物の最上階（ペントハウス、最上階側を含む）にある宿9軒を紹介。最上階13階・地上45mから渓谷を望む定山渓、5〜6階のテラスに温泉露天を持つ天草、最上階に1室だけの那覇と札幌のツイン、最上階貸切216㎡の福井、ペントハウスの御殿場ほか。対象が最上階の一部客室だけであること、水風呂が確認中の宿も開示して並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"最上階のサウナ付き客室9軒 — いちばん上の階にだけ、熱がある","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"最上階のサウナ付き客室","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 最上階のサウナ付き客室</p>
<h1>最上階のサウナ付き客室9軒 — いちばん上の階にだけ、熱がある</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、サウナ付き客室が建物の最上階にあることが公式情報で確認できる宿だけです（2026年12月8日時点）。掲載265軒の施設ページを精査すると、最上階と明記されているのは8軒、ペントハウスの御殿場を加えて9軒だった。ルスツは公式の表現が「最上階側」のため、その旨を明記して入れています。どの宿も、サウナが付くのは最上階の一部客室だけです。</p>
<p class="lead">エレベーターでいちばん上まで上がり、廊下の突き当たりの扉を開ける。部屋の奥にサウナがあり、熱から出れば、窓の外はもう街や谷より高い場所だ。最上階の客室は、ホテルの中でも数が少なく、眺めがいちばん開ける階でもある。そこに自分の熱まである宿は、全国でも9軒しか確認できなかった。高さが景色に変わる宿、1室だけの宿、フロアごと貸し切る宿に分けて並べる。</p>
<h2>🏔 高さが、そのまま景色になる宿</h2>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓温泉）のサウナ付特別室は、最上階13階・地上45mにある。72㎡と114㎡の2タイプで、サウナ室は大きなガラス窓に面し、汗をかきながら朝日岳と渓谷を望む作りだ。フィンランド式のセルフロウリュは最大85℃、rentoのフレグランスを数種類用意し、水風呂はテラスに15〜20℃、リクライニングチェアも2台ある。熱と水と外気と景色が、45mの高さで完結する部屋である。</p>
<p><a href="../hotel/tennojaku-amakusa.html">天ノ寂</a>（熊本・上天草）は、全11室のスイート宿で、サウナが付くのは5〜6階の最上階スイート4室だけになる。室内115㎡にテラス59.2㎡、テラスには天草松島温泉の露天風呂、内風呂の側にサウナと水風呂が併設されている。セルフロウリュの可否は公式で確認できていない。海に面した建物のいちばん上で、湯と熱と水を同じテラスの高さで回す滞在だ。</p>
<p><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>（長崎）のサウナスイートは、最上階スイート3タイプの1つで、83㎡・定員6名。サウナはフィンランド式とモリス式のハイブリッドと運営発表に出ていて、深めの水風呂がある。最上階スイートの宿泊者はルーフトップラウンジも使えるそうだ。客室サウナのロウリュ可否は確認中で、館内のBath＆Sauna側はセルフロウリュ可と公式に出ている。階の話と館内の話は、分けて確かめてほしい。</p>
<h2>🔑 最上階に、1室だけ</h2>
<p><a href="../hotel/androoms-naha.html">&amp;ROOMS 那覇ポート</a>（沖縄・那覇）のサウナ付プレミアツインは、最上階に1室だけの50㎡・定員3名だ。HARVIA製ストーブは約80℃で調整ができ、セルフロウリュにも対応する。水風呂は独立した槽ではなく、専用バスタブにチラー設備の冷水口があり、水温は16.5℃と出ている。港の街のいちばん上の1室で、湯船ごと冷やす方式の熱だ。</p>
<p><a href="../hotel/androoms-sapporo.html">&amp;ROOMS 札幌すすきの</a>（北海道・札幌）も、最上階にサウナ付プレミアツインが1室だけある。50㎡・定員2名、HARVIA製ストーブ約80℃でセルフロウリュができる。客室の水風呂は公式で確認できていない。加えて13階には宿泊者専用の貸切個室サウナ（4,000円／2時間）もあり、部屋の熱と貸切の熱、2つの入り方が同じ建物に用意されている。</p>
<p><a href="../hotel/edit-seven-gotemba.html">EDIT SEVEN 御殿場</a>（静岡・御殿場）は、ペントハウス150㎡とサウナスイート120㎡にSAUNAGE®のIn-room Saunaを備える。客室に水風呂があり、外気浴は富士山ビューのバルコニーやテラスで取る。1階には最大8名の貸切サウナ（15℃・水深90cm）もあるが、ここで数えているのは最上階側の客室のほうだ。御殿場で富士山を見ながら外気浴ができる高さは、この建物の上がいちばんだろう。</p>
<h2>🏢 フロアやスイート群ごと、最上階にある宿</h2>
<p><a href="../hotel/asunowa-fukui.html">足羽川リトアート asunowa</a>（福井）のSauna Suiteは、最上階貸切の216㎡・最大10名という、今回の9軒でいちばん大きな単位になる。メインエリアの浴室にプライベートサウナが付く。ロウリュ・水風呂・外気浴の詳細は公式で確認できていないので、この宿は広さと貸切の形で選ぶ宿として読んでほしい。最上階を1組で使う、という贅沢の形がここにある。</p>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島）には、最上階のサウナ付きスイートが3室あり、笹野美紀恵氏監修のSAUNAGE®付き客室も用意されている。客室にはチラー付きオーバーヘッドシャワーがあり、水風呂は館内の貸切サウナ側（15℃・深さ90cm）になる。客室サウナのロウリュ可否は確認中だ。スイートにはバルコニーも付く。天文館の街の上で、シャワーの冷たさで締めるタイプの熱である。</p>
<p><a href="../hotel/rusutsu-resort-wellness.html">ルスツリゾートホテル ウェルネスルーム</a>（北海道・留寿都）は、大きなリゾートホテルの最上階側にある客室バレルサウナのスイートだ。HARVIAのストーブでアロマオイルのロウリュができ、水風呂は深さのある五右衛門風呂スタイル、外気浴は屋外ソファとスイングベンチになる。対象はウェルネスルームの客室タイプのみで、16歳以上の大人を対象に設計されている。「最上階」と断定せず「最上階側」と書くのは、公式の表現に合わせたためだ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>9軒とも、サウナが付くのは最上階の一部客室だけです。那覇・札幌は各1室、天草は4室、長崎はスイート3タイプの1つと、部屋の名前で選ばないと最上階でもサウナなしの部屋になります。</li>
<li>水風呂の形は宿で大きく違います。那覇はバスタブの冷水口方式、鹿児島は客室がチラー付きシャワーで水風呂は館内側、札幌の客室は水風呂が確認中です。熱のあとの受け先まで含めて選んでください。</li>
<li>ロウリュの可否が確認中の宿があります（天草・長崎の客室・鹿児島の客室・福井）。香りや蒸気まで含めて選びたい日は、可否が公式に出ている定山渓・那覇・札幌・御殿場・ルスツが確実です。</li>
<li>景色の軸で選び直したい日は<a href="view-from-sauna-rooms.html">サウナ室から景色が見える宿</a>、広さの軸は<a href="over-100sqm-sauna-rooms.html">100㎡以上のサウナ付きの宿</a>もあわせてどうぞ。定山渓と天草は、どちらの特集にも顔を出します。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">最上階のサウナ付き客室9軒 — いちばん上の階にだけ、熱がある</a></h3><p>特集。サウナ付き客室が建物の最上階にある宿だけを集めました。最上階13階・地上45mから渓谷を望む定山渓、5〜6階のテラスに温泉露天を持つ天草、最上階に1室だけの那覇と札幌のツイン、最上階貸切216㎡の福井、ペントハウスの御殿場。対象が最上階の一部客室だけであること、水風呂が確認中の宿も開示して並べています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/swimsuit-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
