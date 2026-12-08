#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='sapporo-city-sauna-rooms'
TITLE='札幌市街のサウナ付きの宿3軒｜最上階の1室、14室そろうホテル、6名で入れるスイート'
DESC='北海道札幌市の市街地（定山渓を除く）で客室サウナが確認できた3軒を紹介。最上階のプレミアツイン1室と貸切個室サウナがあるアンドルームス札幌すすきの、サウナ付き客室が2タイプ14室ある暖雪 札幌、70㎡・68㎡のスイートで4〜6名が泊まれるFAV LUX 札幌すすきの。水風呂の有無が部屋で違う点も先に書いています。'
H1='札幌市街のサウナ付きの宿3軒 — 温泉地ではなく、街の夜の続きで入る熱'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"札幌市街のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 札幌市街のサウナ付きの宿</p>
<h1>札幌市街のサウナ付きの宿3軒 — 温泉地ではなく、街の夜の続きで入る熱</h1>
<p class="meta">掲載は、札幌市の市街地で客室サウナが確認できた3軒だけです（2026年12月8日時点）。同じ札幌市でも温泉地の定山渓は<a href="jozankei-sauna-rooms.html">定山渓の特集</a>に分けました。市街の3軒は、すすきのの夜のあとに部屋で熱へ入る使い方を想定した顔ぶれです。</p>
<p class="lead">札幌に着いた夜、すすきので食事を終えてホテルへ戻り、着替えたらそのまま部屋の熱へ入る。最上階の1室ではHARVIAのストーブが静かに温まり、別のホテルではスイートのチラーが水を冷やし、グループ向けのスイートではボタンひとつで蒸気が上がる。温泉地へ移動しなくても、街の中にこの流れが作れるのが市街3軒の共通点だ。</p>
<h2>🏨 最上階の1室だけ、という特別感 — ホテル・アンドルームス札幌すすきの</h2>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>で客室サウナ付きなのは、最上階のサウナ付プレミアツイン（50㎡・定員2名）の1室だけである。HARVIA製ストーブで約80℃、温度の調整もでき、セルフロウリュも可能と公式に書かれている。埋まっていても受け皿はあって、13階には宿泊者専用の貸切個室サウナ（定員2名・4,000円／2時間・予約制）があり、こちらもセルフロウリュができる。注意したいのは水の側で、客室の水風呂は公式で確認できておらず、共用サウナはシャワーブースのみと明記されている。熱の確かさを取る宿、と割り切ると選びやすい。</p>
<h2>❄️ サウナ付きが14室、スイートにはチラー付き水風呂 — 暖雪 札幌</h2>
<p><a href="../hotel/dansetsu-sapporo.html">暖雪 札幌</a>は、サウナ付きスイート（63㎡・2室）とサウナ付きプレミアツイン（39㎡・12室）の2タイプ計14室が対象になる。1〜2室だけの施設が多い中で、この室数は予約の取りやすさに直結するはずだ。フィンランド式でセルフロウリュができ、上位のスイートにはチラー付き水風呂と客室内の「ととのいスペース」までそろう。対象客室の宿泊者は専用ラウンジを無料で使える。プレミアツイン側の水風呂は公式表記を確認できていないので、水の冷たさまで含めて選びたい人はスイートを選ぶのが確実である。</p>
<h2>👥 4〜6名のスイートで、夜の締めに部屋サウナ — FAV LUX 札幌すすきの</h2>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>の対象は70㎡（定員6名）と68㎡（定員4名）のサウナ付きスイートだ。Harvia製のボタン式ロウリュストーブ、水風呂とジャグジーを備えると運営発表にある。市営地下鉄すすきの駅から徒歩約10分、市電の東本願寺前駅からは徒歩約3分という立地で、キッチン付きだから連泊の拠点にもなる。館内には宿泊者専用の大浴場もあり、深さ90cmの水風呂とハイブリッドサウナが使える。友人同士の札幌旅で「部屋に戻ってからも、まだ一緒に温まれる」形は、この3軒ではここだけのものだ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>アンドルームスで客室サウナ付きは最上階のプレミアツイン1室だけです。貸切個室サウナは別料金（4,000円／2時間）・予約制です。</li>
<li>チラー付き水風呂が公式に明記されているのは暖雪のスイートです。プレミアツインとアンドルームスの客室は水風呂が確認中です。</li>
<li>FAV LUXで対象なのは70㎡・68㎡のスイートだけです。他の客室タイプは対象外です。</li>
<li>定山渓の宿は<a href="jozankei-sauna-rooms.html">定山渓の特集</a>、北海道全体は<a href="hokkaido-tohoku-sauna-rooms.html">北海道・東北の記事</a>にあります。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)

def bump(s, pat):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。札幌市の市街地で客室サウナが確認できた3軒だけを集めました。最上階のプレミアツイン1室と貸切個室サウナのアンドルームス、サウナ付き14室の暖雪、4〜6名スイートのFAV LUX。定山渓とは分けて紹介しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/jozankei-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>北海道札幌市の市街地で客室サウナが確認できた3軒を紹介。最上階のプレミアツイン1室と貸切個室サウナがあるアンドルームス札幌すすきの、サウナ付き客室が2タイプ14室ある暖雪 札幌、70㎡・68㎡のスイートで4〜6名が泊まれるFAV LUX 札幌すすきの。水風呂の有無が部屋で違う点も先に書いています。</p></div>'
    anchor='<div class="card"><h3><a href="kirishima-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'エリア深掘り（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
