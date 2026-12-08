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

SLUG1='matsuyama-city-sauna-rooms'
TITLE1='松山のサウナ付きの宿2軒｜松山三越内の全室ロウリュと、東道後温泉郷のサウナスイート'
H1_1='松山のサウナ付きの宿2軒 — 百貨店の中のホテルと、温泉郷のスイート'
DESC1='松山市内で客室のサウナが公式に確認できた2軒を紹介。松山三越内のHOTEL LEPO CHAHALは全室（3タイプ・11部屋、約54.2〜70.8㎡）にフィンランド式ロウリュウサウナ。東道後のそらともりは水風呂付きスイート「ARCH」「MERI」と、メトス監修・冷水シャワーのスーペリアサウナがあり、スーペリアは19,700円〜／名（2名1室・素泊まり）。水風呂の有無が客室タイプで変わる点まで書いています。'
BODY1="""<p class="meta">掲載は、松山市内で客室のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。1軒は松山三越の中、もう1軒は東道後温泉郷。買い物と食事の真ん中で入るか、温泉郷で湯と並べて入るかで、選び方が分かれます。</p>
<p class="lead">松山三越で買い物を終えて、そのままエレベーターで部屋へ戻る。扉の内側ではフィンランド式の熱が待っていて、自分で水をかける音が静かに響く。もう1軒では、温泉郷の夜にスイートの水風呂へ沈む。街の中心と温泉郷、松山の2軒は距離以上に過ごし方が違う。</p>
<h2>全室にロウリュウサウナ、約54〜71㎡の広さ — HOTEL LEPO CHAHAL</h2>
<p><a href="../hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a>（松山三越内）は、客室すべてにフィンランド式ロウリュウサウナが完備されたホテルだ。対象は全室で、3タイプ・11部屋、広さは約54.2〜70.8㎡と都市型としては広い。タイプを選ばずに「部屋にサウナがある」ことが保証されるのは、松山ではこのホテルだけの分かりやすさだ。一方で、専用水風呂の公式明記は確認できていない。ロウリュの熱は確実に部屋にあるが、水の形は予約前に確かめてほしい。料金も公式で静的に確認できていないため、この記事では金額を書いていない。</p>
<h2>水風呂があるのはスイート、スーペリアは冷水シャワー — 東道後のそらともり</h2>
<p><a href="../hotel/soratomori.html">東道後のそらともり</a>（東道後温泉郷）は、客室タイプでサウナの形がはっきり分かれる。サウナスイート「ARCH」（50㎡）と「MERI」（42㎡）は水風呂と外気浴スペース、アロマ水がそろう。スーペリアサウナ（2室）はメトス監修でセルフロウリュができるが、冷まし先は水風呂ではなく冷水シャワーだ。ここを取り違えると現地で落差が出る。料金は公式予約エンジンの客室別プラン一覧で、スーペリアサウナが19,700円〜／名（2名1室利用時・素泊まり、1室では39,400円〜）と確認できている。温泉郷で湯に入り、部屋に戻って熱に入り直す使い方ができるのも、この宿ならではだ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>そらともりは、水風呂があるのはスイート「ARCH」「MERI」だけです。スーペリアサウナは冷水シャワーです。予約時は客室タイプ名まで確認してください。</li>
<li>HOTEL LEPO CHAHALは専用水風呂の公式明記が確認できていません。水風呂が必須なら、予約前に施設へ直接確かめてください。</li>
<li>そらともりの19,700円〜／名はスーペリアサウナ・素泊まりの金額です。スイートの金額とは別に、予約画面で総額を確認してください。</li>
<li>愛媛県の他の宿は<a href="../area/shikoku.html">四国エリア</a>と<a href="ehime-sauna-rooms.html">愛媛の特集</a>からも探せます。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'松山のサウナ付きの宿',BODY1)

SLUG2='nagoya-city-sauna-rooms'
TITLE2='名古屋のサウナ付きの宿2軒｜錦の90℃客室サウナと、南区の竹炭プライベートサウナ15,980円〜'
H1_2='名古屋のサウナ付きの宿2軒 — 錦の新しいホテルと、部屋で完結する「おこもり」型'
DESC2='名古屋市内で客室・棟のサウナが公式に確認できた2軒を紹介。錦のBASE LAYER HOTEL NAGOYA NISHIKIは客室サウナ90℃・セルフロウリュ可に加え、宿泊者専用の予約制貸切サウナ（水風呂13℃・ボタン式ロウリュ）。南区のHOTEL HOQA 花色の湯は全29室に竹炭高温のプライベートサウナと個室露天風呂・岩盤浴があり、15,980円〜／室（税込・公式料金表、月〜木）。形の違いをそのまま書いています。'
BODY2="""<p class="meta">掲載は、名古屋市内で客室または棟専用のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。錦の全186室の新しいホテルと、南区の全29室の小さなホテル。規模も、熱の使い方も対照的です。</p>
<p class="lead">錦の夜、部屋に戻って90℃の熱に入り、自分でロウリュをする。足りなければ、宿泊者だけの貸切サウナで13℃の水まで行ける。もう1軒では、食事まで部屋に届いて、外に出ないまま竹炭の熱と露天風呂を行き来する。名古屋の2軒は、「街で使うサウナ」と「部屋にこもるサウナ」にきれいに分かれる。</p>
<h2>客室90℃＋貸切13℃の二層構成 — BASE LAYER HOTEL NAGOYA NISHIKI</h2>
<p><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（錦、2025年7月開業・全186室）は、サウナ付き客室（サウナキングルーム等）でセルフロウリュができ、客室のサウナ室は90℃と公式に出ている。それだけでも都市型として強いが、このホテルにはもう一層ある。宿泊者専用の予約制プライベートサウナで、水風呂は13℃、ロウリュはボタン式だ。客室で軽く入る日と、貸切で水までそろえる日を使い分けられる。料金は公式で静的に確認できていないため、この記事では金額を書いていない。貸切は予約制なので、使いたい時間があるなら宿泊予約と合わせて早めに押さえたい。</p>
<h2>全29室、食事まで部屋に届く — HOTEL HOQA 花色の湯</h2>
<p><a href="../hotel/hotel-hoqa.html">HOTEL HOQA 花色の湯</a>（南区千竃通1丁目46-3、全29室）は、竹炭高温のプライベートサウナでセルフロウリュができ、個室露天風呂と客室ごとの岩盤浴まで1室にそろう。食事を部屋まで届ける「おこもり」型で、部屋の外に出ずに滞在が完結する作りだ。料金は公式料金表で15,980円〜／室（税込・宿泊料金、月〜木）と確認できていて、名古屋市内の2軒では唯一、金額まで先に読める。公式サイト自身が、日本ガイシホールやバンテリンドームナゴヤ、IGアリーナへの遠征時の宿泊に便利と案内している点も、この宿の性格をよく表している。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>BASE LAYERの貸切サウナは宿泊者専用・予約制です。客室サウナとは別に、利用したい時間枠を事前に確認してください。</li>
<li>HOQAの15,980円〜／室は公式料金表の月〜木の金額です。曜日と客室タイプで変わるため、総額は予約画面で確認してください。</li>
<li>BASE LAYERの料金は公式で静的に確認できていません。金額は予約画面で確認してください。</li>
<li>愛知県の他の宿は<a href="../area/chubu.html">中部エリア</a>と<a href="aichi-sauna-rooms.html">愛知の特集</a>からも探せます。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'名古屋のサウナ付きの宿',BODY2)

def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 (SLUG1, H1_1, 'エリア深掘り。松山市内で客室のサウナが確認できた2軒だけを集めました。松山三越内の全室ロウリュウサウナのHOTEL LEPO CHAHALと、水風呂付きスイートと冷水シャワーのスーペリアで形が分かれる東道後のそらともり。水風呂の有無がタイプで変わる点まで開示しています。'),
 (SLUG2, H1_2, 'エリア深掘り。名古屋市内で客室・棟のサウナが確認できた2軒だけを集めました。錦の90℃客室サウナと13℃の貸切を持つBASE LAYER HOTELと、全29室に竹炭サウナと個室露天風呂があり15,980円〜／室のHOTEL HOQA。街で使う形と部屋にこもる形で書き分けています。'),
]
added=0
for slug,h1,desc in cards:
    if slug in s: continue
    card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
    sec=s.find('エリア深掘り（')
    assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]; added+=1
if added:
    s=bump(s, r'エリア深掘り（(\d+)本）', added)
    io.open(p,'w',encoding='utf-8').write(s)
print('top cards added:', added)
