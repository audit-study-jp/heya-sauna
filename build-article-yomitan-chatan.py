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

SLUG1='yomitan-chatan-sauna-rooms'
TITLE1='読谷村・北谷町のサウナ付きの宿2軒｜屋上サウナの一棟貸しCELEVI読谷と、テラスのバレルサウナがあるレクー沖縄北谷のゴールドスイート'
H1_1='読谷村・北谷町のサウナ付きの宿2軒 — 屋上の一棟貸しと、テラスのバレルがあるスイート'
DESC1='沖縄県中頭郡の読谷村と北谷町で客室サウナが公式確認できた2軒だけを紹介。CELEVI YOMITANは一棟貸しのヴィラで屋上にサウナとコールドプランジがある。レクー沖縄北谷スパ＆リゾートはプレミア棟6階のゴールドスイート全4室のテラスにバレルサウナがあり、プライベートプールを水風呂として使う。'
BODY1="""<p class="meta">掲載は、沖縄県中頭郡の読谷村と北谷町で、客室や棟にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。村の静けさの中で棟ごと借りる形と、アメリカンビレッジのホテルのスイートで入る形で、滞在の温度が違います。</p>
<p class="lead">夕方の海沿いを歩いて宿に戻り、屋上へ上がって熱に入る。冷たい水に潜って、開けた空の下で風を受ける。読谷ではその一巡が棟の中で完結し、北谷ではテラスの樽とプールの間を行き来する。</p>
<h2>CELEVI YOMITAN — 一棟貸しのヴィラ、屋上にサウナとコールドプランジ</h2>
<p><a href="../hotel/celevi-yomitan.html">CELEVI YOMITAN</a>は、読谷村長浜の一棟貸しヴィラで、サウナは屋上に置かれている。熱のあとの水はコールドプランジ（冷水浴槽）が用意されており、屋上の開けた場所で熱と水を往復できる組み立てだ。寝室にはセミダブルが6台並ぶつくりで、グループで棟ごと借りる滞在に向く。ロウリュと外気浴の専用スペースは公式の明記を確認できていないため確認中とし、料金も公式の静的金額が取れていないため書かない。屋上という置き場所そのものが特徴なので、<a href="rooftop-sauna-rooms.html">屋上で入るサウナ付きの宿</a>の特集にも入れている。</p>
<h2>レクー沖縄北谷スパ＆リゾート — ゴールドスイート全4室、テラスのバレルサウナとプールで冷ます形</h2>
<p><a href="../hotel/lequ-okinawa-chatan.html">レクー沖縄北谷スパ＆リゾート</a>は、北谷町美浜のアメリカンビレッジ内にあるホテルで、サウナが付くのはプレミア棟6階のゴールドスイート全4室だけだ。客室テラスにウェスタンレッドシダー製のバレルサウナが置かれ、独立した水風呂ではなくプライベートプールを水風呂として使う形が運営会社の公式発表で確認できる。外気浴はそのままテラスで取れる。対象は全室ではなくゴールドスイートに限られるため、予約では客室名まで選ぶことが前提になる。ロウリュは確認中、料金は公式の静的金額が取れていないため書かない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>レクーのサウナはゴールドスイート（プレミア棟6階・全4室）だけです。他の客室タイプには付きません。</li>
<li>レクーに独立した水風呂はありません。熱のあとはプライベートプールで冷ます形です。水槽の水風呂が必須ならCELEVI読谷のコールドプランジが合います。</li>
<li>ロウリュは両軒とも確認中です。蒸気が必須なら、予約前に宿へ確認してください。</li>
<li>沖縄県内の他の宿は<a href="okinawa-sauna-rooms.html">沖縄で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'読谷村・北谷町のサウナ付きの宿',BODY1)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [(SLUG1,H1_1,'エリア深掘り。読谷村と北谷町で客室サウナが公式確認できた2軒だけを集めました。屋上サウナとコールドプランジのある一棟貸しCELEVI読谷と、テラスのバレルサウナがあるレクー沖縄北谷のゴールドスイートです。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'エリア深掘り（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)
