#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kominka-sauna-rooms'
TITLE='古民家に泊まってサウナに入る宿9軒｜築150年の棟から、庭のサウナ小屋まで'
DESC='古民家の一棟貸しでサウナに入れる宿9軒。築150年の棟のヒノキ製「卵型サウナ」、約400年の移築古民家を再生した棟のHarvia、古民家に2つのサウナがある里山十帖SENまで。庭のサウナ小屋や別料金の体験は、形の違いを分けて掲載しています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"古民家に泊まってサウナに入る宿9軒 — 築150年の棟から、庭のサウナ小屋まで","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"古民家のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 古民家のサウナ付きの宿</p>
<h1>古民家に泊まってサウナに入る宿9軒 — 築150年の棟から、庭のサウナ小屋まで</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、建物が古民家であることと、サウナの置き場所が公式情報（ROSHのみホスト提供情報）で確認できた宿だけです（2026年12月8日確認）。サウナが庭の小屋にある宿と、体験が別料金の宿は、最後の節に分けてあります。</p>
<p class="lead">夕方、古い梁のある棟に戻ってくる。靴を脱いで、まずサウナに火を入れる。熱くなったら水風呂へ、冷めた体で縁側やデッキに座る——古民家の宿では、サウナが「設備」ではなく、その家の過ごし方の一部になる。掲載265軒のうち、建物そのものが古民家の一棟貸しは9軒だけでした。</p>
<h2>🏠 棟と一緒にサウナを使う古民家 — 7軒</h2>
<p><a href="../hotel/jp-house-obusa.html">JP HOUSE obusa</a>（岡山・美作）は、築150年の古民家の一棟貸しで、ヒノキ製の「卵型サウナ」が棟専用。丸い形のサウナが古い家のなかに置かれている対比が、この棟の顔になっている。</p>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎）は、約400年の歴史を持つ移築古民家を再生した1日1組の一棟貸し。Harvia Cilindro 6と手づくりの檜ベンチの貸切サウナがあり、タイル張りの水風呂は暖かい季節で約15℃だ。熱のあと、外気浴デッキで韮崎の空気に当たるまでが一続きになる。</p>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟・十日町）は、1日1組の古民家に建物内と屋外の計2つのサウナを持つ、掲載中でも珍しい棟。各サウナに地下水かけ流しの水風呂（夏期約16〜17℃）が付いている。どちらのサウナから入るかで、夜の過ごし方が変わる。</p>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>（東京・奥多摩）は、古民家の一棟貸切（最大6名）で、薪ストーブサウナが100℃超。セルフロウリュで熱を上げたら、水深80cmの湧水の水風呂へ沈み、ウッドデッキで休む。都内にいながら、薪と湧水で回る夜が作れる棟だ。</p>
<p><a href="../hotel/kurashi-ine-ohara.html">くらし伊根大原</a>（京都・伊根）は、築100年超の古民家で1日1組限定の一棟貸し。舟屋の町・伊根で、プライベートな空間でバレルサウナを満喫できるという。古民家の静けさと、丸いバレルの熱の組み合わせが選ぶ理由になる。</p>
<p><a href="../hotel/kumo-lodge-hanamaki.html">Kumo Lodge</a>（岩手・花巻）は、湖畔の古民家の一棟貸しで最大10名まで泊まれる。公式のSTAYページには独立した「Sauna」の項があり、プライベートサウナ完備と明記されている。大人数で古民家を借りて、順番にサウナへ入る使い方ができる棟は少ない。</p>
<p><a href="../hotel/rosh-nankoku.html">ROSH</a>（高知・南国）は、1日1組・最大6名の古民家一棟貸しで、土で作られた四国地方初のアースバッグサウナがある。サウナは水着で入り、タオル・サンダル・ポンチョは用意あり。高知龍馬空港から車で約5分という近さも、古民家としては異色だ。なお、この1軒だけはホスト提供情報をもとに掲載している。</p>
<h2>🌲 庭のサウナ小屋・別料金の体験 — 分けて掲載する2軒</h2>
<p><a href="../hotel/sasasauna-awaji.html">サササウナ</a>（兵庫・淡路）は、1日1組貸切の古民家一棟で、サウナは庭の完全プライベートなサウナ小屋（最大6名・薪ストーブ・セルフロウリュ可）。公式明記で水風呂はなく、冷まし方は地下水シャワーだけになる。その割り切りを受け入れて、薪の熱とシャワーで回す宿だ。</p>
<p><a href="../hotel/lien-tono.html">Lien遠野</a>（岩手・遠野）は、築70年の古民家・1日1組の宿で、サウナ小屋の体験が別料金で用意されている。客室内のサウナではない。古民家に泊まることが主で、サウナは滞在中の一つの体験として足す形になる点は、先に知っておいてほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>「古民家」でもサウナの置き場所は棟専用・庭の小屋・別料金の体験と分かれます。この記事では形の違う2軒を最後の節に分けたので、予約前に自分の想定と合うかを見比べてください。</li>
<li>水風呂がない棟（サササウナは地下水シャワーのみ）もあります。水の冷まし方まで含めて選びたい人は、<a href="natural-water-cold-bath-rooms.html">水風呂の水が天然の宿の特集</a>もあわせてどうぞ。</li>
<li>築年数やサウナの仕様は、公式情報で確認できた範囲だけを書いています。古民家以外の形も含めて探す人は<a href="../search/">宿を探す</a>から条件で絞れます。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">古民家に泊まってサウナに入る宿9軒 — 築150年の棟から、庭のサウナ小屋まで</a></h3><p>特集。建物が古民家の一棟貸しでサウナに入れる9軒だけを集めました。築150年の棟のヒノキ製「卵型サウナ」、約400年の移築古民家を再生した棟、古民家に2つのサウナがある里山十帖SENまで。庭のサウナ小屋と別料金の体験は分けて掲載しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
