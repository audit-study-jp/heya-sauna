#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kura-sauna-rooms'
TITLE='蔵で入るサウナ付きの宿5軒｜米も酒も眠っていた建物で蒸される'
DESC='蔵そのものがサウナになった宿5軒。築100年超の蔵を改装した広島・石橋邸、蔵を改修した一棟貸しの秋田・MUSIRO、蔵サウナのある青森・桜楽Moana、旧酒蔵で仕込み水の水風呂がある香川・三豊鶴。蔵の名を持つ客室の山形・古窯は分けて書きました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"蔵で入るサウナ付きの宿5軒 — 米も酒も眠っていた建物で蒸される","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"蔵で入るサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 蔵で入るサウナ付きの宿</p>
<h1>蔵で入るサウナ付きの宿5軒 — 米も酒も眠っていた建物で蒸される</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、蔵そのもの・旧酒蔵にサウナがあることを、各宿の施設ページに載せた公式確認済みの事実で確かめられた宿だけです（2026年12月8日時点）。「蔵」の名が客室名に入るだけの1軒は、本文の後半で分けて書きました。</p>
<p class="lead">重い扉を開けると、中はもう蒸気の熱。もともと米や酒を静かに眠らせるための厚い壁が、今度は熱を逃がさない壁になっている。掲載265軒のうち、蔵で蒸される宿は4軒だけだった。</p>
<h2>🏯 蔵そのものがサウナの4軒</h2>
<p><a href="../hotel/hitaru-ishibashitei.html">hitaru 石橋邸</a>（広島・北広島町大朝）は、築100年を超える蔵を改装した専用蔵サウナを持つ1日1組の一棟貸しだ。ストーブはHARVIAでセルフロウリュができ、水風呂は蔵の中にある。汗を流したら寒曳山を望む外気浴デッキへ出る流れまで、蔵を出入りしながら一巡が組まれている。ただしサウナは宿泊とは別のオプションで、利用は55,000円／日（税込）。使うかどうかを先に決めてから予約したい。</p>
<p><a href="../hotel/musiro-yokote.html">MUSIRO STAY＆SAUNA</a>（秋田・横手市十文字町）は、蔵を改修した一棟貸切の宿そのものにプライベートサウナが付く。定員は4名で、運営会社の公式案内と秋田県の公式活用事例の両方で確認できた掲載だ。水風呂・ロウリュ・外気浴の仕様は公式で明記が取れていないため、当サイトでは確認中のままにしてある。横手は雪の町でもある。冬の蔵の中で蒸される場面は、この宿がいちばん濃くなる季節の使い方だろう。</p>
<p><a href="../hotel/sakura-moana.html">桜楽 Moana</a>（青森・深浦町）は、2025年4月に開いた1日1組の貸切宿で、サウナは宿の蔵サウナだ。浴室は蔵サウナから直接入れるよう1階に置かれていて、熱と湯の行き来に外へ出る必要がない。最大8名まで泊まれるため、家族やグループで蔵の熱を分け合う滞在も組める。ロウリュの可否と水風呂の有無は公式で確認できていない。仕様を重視するなら、予約前に公式サイトで確かめてほしい。</p>
<p><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>（香川・三豊市詫間町）は、旧酒蔵の完全一棟貸し。フィンランド式サウナでセルフロウリュができ、冷ましは酒の仕込み水100％の寝湯水風呂という、その場所でしか作れない組み立てになっている。寝転んで入る水風呂は、座って浸かる形とは冷え方が違う。基本プランは29,700円／2名〜（公式）で、定員は最大11名。外気浴の設備は確認中としてある。</p>
<h2>蔵の名を持つ客室の1軒</h2>
<p><a href="../hotel/koyo-kaminoyama.html">日本の宿 古窯</a>（山形・かみのやま温泉）のサウナ付き客室は「竹の蔵露天風呂付客室 プレミアムスイート」という名前だ。蔵を改装したサウナではなく、檜造りのプライベートサウナが客室に付く形で、セルフロウリュ・水風呂・外気浴スペースが揃う。104.5㎡・定員2〜6名の1室だけのスイートであり、名前の由来と中身は分けて読んでほしい。もう1タイプの古窯スイート和洋室（102㎡）にもサウナが付く。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>蔵サウナは「どこまで公式に分かっているか」が宿ごとに違います。石橋邸と三豊鶴は仕様まで明記がありますが、MUSIROとMoanaは水風呂・ロウリュが確認中です。</li>
<li>料金の形も別です。石橋邸のサウナは宿泊と別のオプション（55,000円／日・税込）、三豊鶴は基本プラン29,700円／2名〜が公式に出ています。</li>
<li>建物の形で広く見たい場合は<a href="kominka-sauna-rooms.html">古民家に泊まってサウナに入る宿</a>、1日1組の軸では<a href="one-group-per-day-sauna-rooms.html">1日1組のサウナ付きの宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">蔵で入るサウナ付きの宿5軒 — 米も酒も眠っていた建物で蒸される</a></h3><p>特集。蔵そのものがサウナになった4軒だけを集めました。築100年超の蔵の広島、蔵を改修した一棟貸しの秋田、蔵サウナのある青森、仕込み水の水風呂がある旧酒蔵の香川。蔵の名を持つ客室の山形は分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
