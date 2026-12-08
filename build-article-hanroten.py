#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='hanroten-sauna-rooms'
TITLE='半露天風呂のあるサウナ付きの宿7軒｜屋根のある外の湯'
DESC='対象客室に半露天風呂があることを公式情報で確認できたサウナ付きの宿7軒を紹介。ジャグジーを水浴にも使う熱海、半露天の石風呂で外気浴する由布院、日本庭園を望む奈良の町家、棟で湯の形が違う鳴門、朝日向きの淡路、半露天付き7室のうち2室だけが対象の伊豆高原、タイプで湯と熱の組み合わせが変わる上山。半露天が何の役割なのかは宿ごとに違います。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"半露天風呂のあるサウナ付きの宿7軒 — 屋根のある外の湯","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"半露天風呂のあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 半露天風呂のあるサウナ付きの宿</p>
<h1>半露天風呂のあるサウナ付きの宿7軒 — 屋根のある外の湯</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室・棟に半露天風呂があることを公式情報で確認できた宿だけです（2026年12月8日時点）。掲載265軒を精査すると、半露天と明記できるのは7軒だけだった。しかも役割は1軒も同じではない。水風呂の代わりになる宿、温泉そのものが半露天の宿、外気浴の場になる宿。湯が温泉ではない宿と、半露天が一部の棟・タイプだけの宿は、その旨を宿ごとに書いています。</p>
<p class="lead">露天ほど空に開けていない代わりに、雨の日も、風の強い夜も使える。半露天は、サウナのあとの動線に入ると性格が変わる。熱海では水浴の受け皿になり、由布院では湯に浸かったまま外の空気に触れる場所になる。7軒を、半露天が担う役割で分けて並べた。</p>
<h2>♨️ 半露天が水と湯の両方を受け持つ宿</h2>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>（静岡・熱海）で対象になるのは、2026年8月に開いた「サウナ・半露天風呂付ツイン」2室だけだ。客室内のバレルサウナでロウリュができ、隣のジャグジー付き半露天風呂は温浴にもクールダウンにも使える。専用の水風呂はない。その代わり、熱のあとにそのままジャグジーへ滑り込める近さがある。ただし半露天の湯は温泉ではなく、この部屋に眺望もない。熱海の温泉は大浴場で入る割り切りが要る。</p>
<p><a href="../hotel/moana-coast.html">リゾートホテル モアナコースト</a>（徳島・鳴門）は全16室がメゾネットで、全室にプライベートサウナが付く。湯の形は棟で分かれる。モアナ棟オーシャンルームは露天風呂、ヴィラ棟リトリートルームは半露天風呂で、こちらには水風呂も付く。セルフロウリュもできる。同じ宿の中で、半露天と水風呂がそろうのはヴィラ棟だけ。部屋を選ぶことは、冷まし方を選ぶことでもある。</p>
<h2>🌿 半露天で外の空気に触れる宿</h2>
<p><a href="../hotel/gekkoju-yufuin.html">月洸樹 由布院</a>（大分・由布院）は全5棟のオールスイートヴィラで、全棟に室内サウナがある。半露天なのは棟の一つ「琥珀」の石風呂で、湯に浸かりながらの外気浴ができると公式に出ている。水風呂とロウリュの明記は取れていない。雨を気にせず熱を持てる室内サウナと、石風呂で受ける由布院の空気。その往復がこの棟の過ごし方になる。半露天があるのは「琥珀」だけなので、棟の指名が前提だ。</p>
<p><a href="../hotel/konjakuso-nara.html">今昔荘 奈良 ならまち -蒸風呂邸-</a>（奈良・ならまち）は、最大16名・4寝室の一棟貸しだ。完全貸切の個室サウナと半露天風呂が同じ棟にあり、運営発表には「しっかり冷えた水風呂で冷ました後、日本庭園を望みながらととのう」動線が書かれている。熱、水、庭。半露天の湯は、その流れの前後に戻ってくる場所になる。ロウリュの扱いは確認中としている。大阪・通天閣の同名施設とは別施設なので、予約先の取り違えにも注意したい。</p>
<p><a href="../hotel/sanu-awajishima-1st.html">SANU 2nd Home 淡路島1st</a>（兵庫・淡路市）は、東向きの高台に立つキャビンの宿だ。公式発表では、水平線からの朝日が見える立地として紹介されている。半露天風呂があるのは Medium タイプで、Large には海を望む室内風呂が付く。テラスは Medium が5.6㎡、Large が14.7㎡だ。朝の光の中で湯に浸かる半露天は、夜の熱とは別の顔を持つ。水風呂とロウリュの明記は公式で取れていない。</p>
<h2>🏨 半露天付きの部屋のうち、サウナがあるのは一部だけの宿</h2>
<p><a href="../hotel/sky-hill-izukogen.html">SKY-HILL HOTEL伊豆高原</a>（静岡・伊東）は2026年7月18日に開業した宿で、半露天付き客室は7室ある。そのうちサウナ付きは2室だけだ。運営発表では大室山を望む外気浴が案内されている。半露天の湯で温まり、大室山を前に外の空気で冷ます。部屋の数え方がそのまま選び方になる宿で、「半露天付き」で予約を済ませると熱のない5室側に当たる。水風呂とロウリュは確認中としている。</p>
<p><a href="../hotel/koyo-kaminoyama.html">上山温泉 古窯</a>（山形・かみのやま温泉）の主対象は、竹の蔵の露天風呂付きプレミアムスイート1室だ。檜造りのプライベートサウナは最大5名で入れて、セルフロウリュもできる。もう1タイプ、2024年12月にリニューアルした古窯スイート和洋室（102㎡）にも半露天風呂とサウナが付いている。和洋室側のサウナ仕様の詳しい明記はプレミアムスイートほど出ていない。湯と熱の組み合わせがタイプで変わるので、どちらの部屋で予約したかを最後に確かめたい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>半露天風呂は水風呂ではありません。専用の水風呂があるのは、この7軒ではモアナコーストのヴィラ棟と今昔荘 奈良です。熱海風雅はジャグジー半露天をクールダウンにも使う形で、冷たさの強さは専用槽とは別に考えてください。</li>
<li>湯が温泉とは限りません。熱海風雅の客室半露天は温泉ではなく、温泉は大浴場です。温泉の半露天を求める日は、宿ごとの湯の出どころを先に確かめてください。</li>
<li>半露天が一部の棟・タイプだけの宿が大半です。月洸樹は「琥珀」、SANUは Medium、SKY-HILLは半露天付き7室のうち2室、古窯は対象2タイプ。予約画面で棟名・部屋名まで選んでください。</li>
<li>水風呂・ロウリュが確認中の宿（月洸樹／SANU／SKY-HILL）は、冷まし方と熱の入れ方を予約前に公式へ確かめてください。</li>
<li>部屋に露天風呂がある宿は<a href="onsen-roten-sauna-rooms.html">サウナのあと温泉で温め直せる宿</a>、水の冷たさで選びたい日は<a href="chiller-cold-bath-rooms.html">水風呂が冷たい宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">半露天風呂のあるサウナ付きの宿7軒 — 屋根のある外の湯</a></h3><p>特集。対象客室に半露天風呂があることを公式に確認できた宿だけを集めました。ジャグジーを水浴にも使う熱海、半露天の石風呂で外気浴する由布院、日本庭園を望む奈良の町家、棟で湯の形が違う鳴門、朝日向きの淡路、半露天付き7室のうち2室だけが対象の伊豆高原、タイプで組み合わせが変わる上山。半露天の役割は宿ごとに違います。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/seven-person-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
