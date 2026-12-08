#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='seven-person-sauna-rooms'
TITLE='定員7名のサウナ付きの部屋5軒｜7人で泊まれる宿だけ'
DESC='対象客室の定員が最大7名と公式に確認できたサウナ付きの宿5軒を紹介。富士山を望むバレルサウナの河口湖、サウナが2か所ある十日町の古民家、屋上ドライと浴室スチームの2種を持つ宮古島、客室直結テラスのバレルがある姫路、軽井沢のスイート。7名という人数は、棟を借り切る形とホテルの客室で意味が変わります。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員7名のサウナ付きの部屋5軒 — 7人で泊まれる宿だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員7名のサウナ付きの部屋","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員7名のサウナ付きの部屋</p>
<h1>定員7名のサウナ付きの部屋5軒 — 7人で泊まれる宿だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室・棟の定員が最大7名であることを公式情報で確認できた宿だけです（2026年12月8日時点）。7名ちょうどで区切ると、掲載265軒のうち残るのは5軒だけだった。棟を借り切る4軒と、ホテルの客室に収まる1軒。水風呂やロウリュが公式で取れていない宿は、確認中と書いています。</p>
<p class="lead">三世代の家族旅行、友人3組と子ども1人。6名部屋では1人あふれ、8名以上の棟では広さを持て余す。ちょうど7名で泊まれるサウナ付きの宿は、意外なほど少ない。残った5軒は、熱の置き方が1軒も重ならない。</p>
<h2>🏡 棟を借り切る7名、4軒</h2>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（山梨・富士河口湖町大石）は、2026年10月に開業したばかりの1日1組・2階建ての一棟貸しで、最大7名まで泊まれる。サウナは屋外のプライベートバレルサウナで、本場エストニア産。室内のパノラマガラス越しに富士山が見える。水風呂も屋外にあり、ジェットバスが隣に付く。バルコニーから富士山を眺める昼と、熱のあとに屋外の水へ沈む夜。ロウリュの可否は公式で明記が取れていない。</p>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟・十日町）は、古民家を一棟借りる1日1組の宿で、定員は7名だ。サウナは建物の中と屋外の2か所にあり、どちらも棟専用になる。セルフロウリュができ、水風呂は地下水のかけ流しで、夏は約16〜17℃まで下がる。雪国の古民家で、屋外の熱から地下水へ。2か所あるから、7人が順番待ちで固まらない作りだ。</p>
<p><a href="../hotel/panipani-miyako.html">J&amp;M RESORT PaniPani</a>（沖縄・宮古島）は、ヴィラ全体を1日1組で借りる宿で、定員は7名になる。熱は2種類ある。屋上の北欧式ドライサウナと、バスルームのスチームサウナだ。水風呂は露天風呂をそのまま使う形で、宮古島の夜空の下で冷ます。ロウリュと外気浴の扱いは公式で明記が取れていない。屋上で汗をかき、露天の水に浸かる流れがこの棟の組み立てである。</p>
<p><a href="../hotel/glamday-yamanofumoto.html">GLAMDAY STYLE HOTEL SUITE 山ノ麓</a>（長野・軽井沢）の対象は、スイートタイプの「CEDAR」で、定員は2〜7名だ。客室設備としてプライベートサウナが付き、外気浴スペースも用意されている。水風呂とロウリュの扱いは公式で明記が取れていない。軽井沢の森の空気で冷ます前提の部屋なので、水の冷まし方は予約前に確かめたい。棟ではなくホテルのスイートに7名が収まる、5軒の中でいちばん都市型に近い1軒だ。</p>
<h2>🏨 客室に熱が直結する7名、1軒</h2>
<p><a href="../hotel/setre-himeji.html">セトレハイランドヴィラ姫路「TOTONOI」</a>（兵庫・姫路）は、2ベッドルームの客室そのものが対象で、最大7名まで泊まれる。客室に直結したテラスに、宮崎杉で作ったバレルサウナが置かれている。収容は6〜8名程度と公式発表に出ているから、7人全員が一度に入れる計算になる。水風呂の明記は公式で取れていない。部屋を出ずにテラスへ一歩、そこに熱がある。5軒の中で、サウナ室の定員と部屋の定員がほぼ重なる唯一の宿だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この特集の「定員7名」は対象客室・棟の最大定員です。GLAMDAY山ノ麓は「CEDAR」のタイプだけが2〜7名で、同じ宿の別タイプは定員が違います。予約画面で対象の部屋名を選んでください。</li>
<li>部屋の定員とサウナ室の定員は別です。姫路のTOTONOIはバレルサウナの収容が6〜8名程度と出ていますが、ほかの4軒にサウナ室の収容人数の明記はありません。7人同時ではなく、順番に入る前提で組んでください。</li>
<li>水風呂が確認中の宿（GLAMDAY山ノ麓／セトレハイランドヴィラ姫路）と、ロウリュが確認中の宿（郷-GO-／PaniPaniほか）は、冷まし方と熱の入れ方を予約前に公式へ確かめてください。</li>
<li>6名までの部屋は<a href="five-person-sauna-rooms.html">定員5名のサウナ付きの部屋16軒</a>、8名以上の棟は<a href="large-group-sauna-rooms.html">大人数で入るサウナは、貸し切りの棟で</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員7名のサウナ付きの部屋5軒 — 7人で泊まれる宿だけ</a></h3><p>特集。対象客室の定員が最大7名と公式に確認できた宿だけを集めました。富士山を望むバレルサウナの河口湖、サウナが2か所ある十日町の古民家、屋上ドライと浴室スチームの宮古島、客室直結テラスのバレルがある姫路、軽井沢のスイート。7名ちょうどで区切ると5軒だけが残りました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/five-person-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
