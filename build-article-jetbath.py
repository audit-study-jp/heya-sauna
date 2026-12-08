#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='jet-bath-sauna-rooms'
TITLE='ジェットバスのあるサウナ付きの宿7軒｜熱のあと、泡の湯へ'
DESC='公式情報でジェットバスの記載を確認できたサウナ付きの宿7軒を紹介。郡山の特別室はジェットバス付きの風呂にサウナが併設、オークラ東京はスチームサウナと並び、河口湖の棟は屋外にバレルサウナと並ぶ。館内の大浴場側にある1軒は取り違え防止で分けて載せています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"ジェットバスのあるサウナ付きの宿7軒 — 熱のあと、泡の湯へ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"ジェットバスのあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ ジェットバスのあるサウナ付きの宿</p>
<h1>ジェットバスのあるサウナ付きの宿7軒 — 熱のあと、泡の湯へ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、公式情報に「ジェットバス」の記載を確認できたサウナ付きの宿7軒だけです（2026年12月8日時点）。うち6軒は部屋や棟の側にあり、1軒は館内の大浴場側にあるため分けて載せています。似た言葉のジャグジーとは公式の表記が違うため、<a href="jacuzzi-sauna-rooms.html">ジャグジーのあるサウナ付きの宿18軒</a>とは別の特集にしました。掲載7軒とジャグジー特集18軒に重なりはありません。水風呂やロウリュが確認できていない宿は、その都度書いています。</p>
<p class="lead">サウナから出て、湯船に肩までつかる。水の勢いが背中を押して、熱で重くなった体が少しずつほぐれていく。ジェットバスは水風呂の代わりにはならないけれど、冷まし終えたあとの「もう一度温まる」場所として、部屋にあると滞在の終わり方が変わる。風呂に併設の3軒と、屋外や景色と一緒の3軒に分けた。</p>
<h2>🛁 部屋の風呂にジェットバス、3軒</h2>
<p><a href="../hotel/ci-koriyama.html">郡山シティホテル（CI）</a>（福島県郡山市）の対象は、52.6㎡・定員2名の特別室（2タイプ）だ。ジェットバス付きの風呂に客室サウナが併設され、湯は100%天然温泉「あさかの湯」の源泉かけ流しになる。熱のあと、温泉のジェットバスにそのまま沈める作りである。一方で、ロウリュの可否と水風呂は公式に確認できていない。冷ます場所は予約前に確かめてほしい。</p>
<p><a href="../hotel/okura-tokyo-heritage.html">The Okura Tokyo（オークラ東京）</a>（東京都港区・虎ノ門）のヘリテージウイングは、全客室（60〜63㎡・定員1〜3名）にプライベートスチームサウナとジェットバスが備わる。ドライではなく蒸気の熱で、ロウリュは対象外だ。水風呂の明記は公式で取れていない。蒸気に包まれたあと、泡の湯で体を伸ばす。都心のホテルらしい、静かな温まり方である。</p>
<p><a href="../hotel/gajoen-tokyo-lxr.html">ホテル雅叙園東京 LXR</a>（東京都目黒区）は、2026年12月3日に開いたリニューアル客室11室（70〜120㎡）の全室にプライベートサウナがあり、公式案内は「ジェットバスやサウナなどのプライベートなウェルネスアメニティ」と書く。水風呂やロウリュの仕様は公式に出ていないので、サウナの作り込みで選ぶ宿ではない。部屋の中で熱と湯を済ませる、滞在の道具が揃った11室だ。</p>
<h2>🌅 屋外と景色のそばにジェットバス、3軒</h2>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（山梨県・河口湖）の屋外には、エストニア産のプライベートバレルサウナと水風呂、そしてジェットバスが並ぶ。バレルのパノラマガラスからは富士山が見える。熱→水風呂→ジェットバスと、屋外で温冷を往復できる配置だ。セルフロウリュの可否は公式に明記がなく確認中。富士山を望む大型バルコニーも付く。</p>
<p><a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（兵庫県・淡路島）は、76㎡のメインベッドルーム Room101 に本格的なプライベートサウナと、海が見えるジェットバスがある。屋外には水深1.1mのプライベートプールと、ジェットバス付きのオープンエアバスも備わる。サウナは寝室3室のうち Room101 の中だけなので、予約はこの部屋を選ぶこと。専用の水風呂とロウリュの明記は公式で確認できていない。</p>
<p><a href="../hotel/boxy-awaji.html">BOXY淡路</a>（兵庫県・淡路島）は、1日1組・最大8名の一棟貸しで、公式にプール・サウナ・ジェットバスが楽しめる一棟貸切とあり、運営発表ではテラスのバレルサウナが明記されている。プールは水風呂専用槽ではないため、水風呂は確認中としている。ロウリュも確認中だ。熱の置き場がテラスの樽で、水まわりがプールとジェットバスに分かれる、屋外中心の1棟である。</p>
<h2>♨️ ジェットバスが館内の大浴場側にある1軒（分離掲載）</h2>
<p><a href="../hotel/hokkaido-hotel.html">北海道ホテル</a>（北海道・帯広市）のジェットバスは、館内のモール温泉の大浴場側にある。客室サウナ付きの対象はサウナツイン「ととのえ」（31㎡・定員1〜3名・2室のみ）で、こちらはセルフロウリュ可、バスタブを水風呂として使い、テラスで外気浴ができる。部屋の流れと大浴場のジェットバスは別物として読んでほしい。両方使える、というのが正確なところだ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>ジェットバスは温水の設備です。水風呂の代わりにはなりません。この7軒でも水風呂が確認できているのは郷-GO-と北海道ホテルの客室側（バスタブ利用）で、残りは確認中と明記しています。</li>
<li>熱の種類が分かれます。オークラ東京はスチームサウナでロウリュ対象外、郡山は風呂併設の客室サウナ、郷-GO-とBOXYは屋外のバレルサウナです。</li>
<li>対象の部屋が限られる宿があります。Mon Temps は Room101 のみ、北海道ホテルは「ととのえ」2室のみ、郡山は特別室2タイプのみです。</li>
<li>公式の表記が「ジャグジー」の宿はこの特集に入れていません。泡の湯の特集としては<a href="jacuzzi-sauna-rooms.html">ジャグジーのあるサウナ付きの宿18軒</a>とあわせて見てください。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">ジェットバスのあるサウナ付きの宿7軒 — 熱のあと、泡の湯へ</a></h3><p>特集。公式情報にジェットバスの記載を確認できたサウナ付きの宿7軒だけを集めました。郡山の特別室はジェットバス付きの風呂にサウナが併設、オークラ東京はスチームサウナと並び、河口湖の棟は屋外にバレルサウナと並びます。館内の大浴場側にある1軒は分けて載せ、ジャグジー特集18軒との重なりはありません。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/top-floor-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
