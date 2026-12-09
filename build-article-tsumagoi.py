#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]

def make(slug,title,h1,desc,crumb,main_body):
    ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":h1,"url":f"https://saunaoyado.com/articles/{slug}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":crumb,"item":f"https://saunaoyado.com/articles/{slug}.html"}]},ensure_ascii=False)
    head=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
    main=f"""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ {crumb}</p>
<h1>{h1}</h1>
{main_body}
</main>
"""
    html=head+HEADER+main+FOOTER
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote article',slug)


SLUG1='tsumagoi-sauna-rooms'
TITLE1='嬬恋村のサウナ付きの宿2軒｜最大10名のCOCO VILLA北軽井沢と、薪と電気が選べるEarthboat北軽井沢'
H1_1='嬬恋村のサウナ付きの宿2軒 — 最大10名の一棟貸しと、池を囲む村型のEarthboat'
DESC1='群馬県吾妻郡嬬恋村（北軽井沢）で客室サウナが公式確認できた2軒だけを紹介。COCO VILLA北軽井沢01は一棟貸し最大10名、HARVIA室内サウナとチラー付き水風呂（冬季11〜3月は利用不可）。Earthboat Kitakaruizawaは池を囲む4つの客室スタイルで、Hutは薪サウナ、Nomad系は電気サウナ、定員2〜4名。'
BODY1="""<p class="meta">掲載は、嬬恋村内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。どちらも北軽井沢ですが、最大10名で借りる一棟型と、池を囲む小さな客室が集まる村型で、滞在の形が違います。</p>
<p class="lead">浅間山の麓の高原を歩いて宿に戻る。扉を閉めれば自分の棟だけの熱に入り、冷たい水で締めて、ウッドデッキや池のほとりで高原の風に当たる。北軽井沢の一巡は、標高のある土地の空気まで含めて成立する。</p>
<h2>COCO VILLA 北軽井沢01 — 一棟貸し最大10名、HARVIA室内サウナとチラー付き水風呂</h2>
<p><a href="../hotel/coco-villa-kitakaruizawa.html">COCO VILLA 北軽井沢01</a>は、ヴィラ全体を借りる一棟貸しで定員は最大10名だ。室内サウナはHARVIA製、水風呂はチラー付きで温度管理ができる。外気浴はウッドデッキで取る。グループや三世代の貸切でも、熱と水が棟の中にそろう組み立てである。ただし水風呂は冬季（11〜3月）は利用できないと公式が明記している。冬に水風呂を目的にする場合は、この制限を先に受け入れるかどうかが判断になる。セルフロウリュは公式の明記を確認できていないため確認中とし、料金も公式の静的金額が取れていないため書かない。</p>
<h2>Earthboat Kitakaruizawa — 池を囲む4つの客室スタイル、Hutは薪・Nomad系は電気</h2>
<p><a href="../hotel/earthboat-kitakaruizawa.html">Earthboat Kitakaruizawa</a>は、池を囲む敷地に4つの客室スタイルが集まる村型の拠点で、全室にプライベートサウナが付く。定員は2〜4名と小さく、熱源が部屋で分かれるのが特徴だ。Hutは薪サウナで火を育てる時間ごと楽しめ、Nomad／Nomad Deckは電気サウナで手軽に入れる。専用の水風呂があり、外気浴はインフィニティチェア、露天風呂は一部客室が温泉になる。温泉付きを狙うなら客室名での選択が前提だ。ロウリュは柄杓の設備はあるが可否の明記は確認中のため確認中とし、料金は公式予約で変動するため書かない。ペット同伴可（種類・大きさ・頭数の制限なし）と公式にある点も、犬連れには判断材料になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>COCO VILLAの水風呂は冬季（11〜3月）利用不可です。冬の予約ではサウナとデッキの外気浴が中心になります。</li>
<li>Earthboatは熱源が客室スタイルで分かれます。薪がよければHut、電気がよければNomad系を選んでください。温泉の露天風呂は一部客室だけです。</li>
<li>ロウリュは両軒とも確認中です。蒸気が必須なら、予約前に宿へ確認してください。</li>
<li>群馬県内の他の宿は<a href="gunma-sauna-rooms.html">群馬で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'嬬恋村のサウナ付きの宿',BODY1)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [(SLUG1,H1_1,'エリア深掘り。嬬恋村（北軽井沢）で客室サウナが公式確認できた2軒だけを集めました。最大10名のCOCO VILLA北軽井沢と、薪と電気が選べるEarthboat北軽井沢です。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'エリア深掘り（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)
