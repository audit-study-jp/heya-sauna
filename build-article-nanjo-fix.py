#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pair記事の重複取り下げ + 南城市記事の追加 + trio記事へ既存17軒特集との基準差を明記"""
import json, io, re, os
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
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(head+HEADER+main+FOOTER)
    print('wrote article',slug)

# 1) pair記事を取り下げ (既存 pair-sauna-rooms.html と同一4軒の重複のため)
p=BASE+'articles/pair-simultaneous-sauna-rooms.html'
if os.path.exists(p): os.remove(p); print('removed duplicate pair article')

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

# top index: pairカード除去 + ガイド件数 -1 / nanjoカード追加 + エリア件数 +1
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
s=re.sub(r'<div class="card rv"><h3><a href="articles/pair-simultaneous-sauna-rooms\.html">.*?</div>\n', '', s, flags=re.S)
s=bump(s, r'選び方・入り方ガイド（(\d+)本）', -1)
if 'nanjo-city-sauna-rooms' not in s:
    card='<div class="card rv"><h3><a href="articles/nanjo-city-sauna-rooms.html">南城市のサウナ付きの宿2軒 — 屋上の熱と、全7棟の専用サウナ</a></h3><p>エリア深掘り。沖縄本島南部の南城市知念にある2軒だけを比べました。屋上にサウナがある一棟と、全7棟それぞれに専用サウナがある一棟。どちらも水風呂は確認中で、その点も隠さず書いています。</p></div>\n'
    sec=s.find('エリア深掘り（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）', 1)
    print('top area card added')
io.open(p,'w',encoding='utf-8').write(s)

# articles/index: pairカード除去 (sync が件数を再計算する)
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
s=re.sub(r'<div class="card"><h3><a href="pair-simultaneous-sauna-rooms\.html">.*?</div>', '', s, flags=re.S)
io.open(p,'w',encoding='utf-8').write(s)
print('articles/index pair card removed')

# sitemap: pair除去
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
s=re.sub(r'<url><loc>https://saunaoyado\.com/articles/pair-simultaneous-sauna-rooms\.html</loc>.*?</url>', '', s, flags=re.S)
io.open(p,'w',encoding='utf-8').write(s)

# 2) trio記事へ基準差の明記を追加
p=BASE+'articles/trio-confirmed-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
if 'full-trio-sauna-rooms' not in s:
    note='<li>似た名前の<a href="full-trio-sauna-rooms.html">熱・水・休が全部そろう特集（17軒）</a>とは基準が違います。あちらは「休む場所」が室内でも可で対象客室タイプ単位の判定、こちらは外気浴が屋外で確認できていることを施設単位で数えた42軒です。</li>\n'
    s=s.replace('<li>3点のうち外気浴だけ確認中の宿も多くあります。', note+'<li>3点のうち外気浴だけ確認中の宿も多くあります。')
    io.open(p,'w',encoding='utf-8').write(s)
    print('trio distinction note added')

BODY="""<p class="meta">沖縄本島の南部、南城市でサウナ付きの宿は2軒だけです（2026年12月9日時点）。どちらも知念エリアの一棟貸しで、片方は屋上にサウナ、もう片方は全7棟に専用サウナという対照的な形をしています。水風呂は2軒とも確認中で、その点は最後まで隠さず書きます。</p>
<p class="lead">那覇から車で南へ下ると、知念の丘の向こうに海が開ける。斎場御嶽の森に近いこの土地で、熱に入る場所は2軒とも「棟の中」ではなく、棟そのものに付いている。屋上に上がるか、7棟から1棟を選ぶか。南城市の選択肢は、この2つに絞られる。</p>
<h2>屋上にサウナがある一棟 — CELEVI NANJO</h2>
<p><a href="../hotel/celevi-nanjo.html">CELEVI NANJO</a>（南城市知念安座真）は、ヴィラ全体が対象でサウナは屋上に置かれている。屋上の熱から降りてくる動線がこの宿の個性で、空に近い場所で蒸される感覚は客室型にはない。水風呂・ロウリュ・外気浴の3点は公式に確認が取れておらず、冷まし方は現地で確かめる前提で読んでほしい。2名の宿泊は確認できている。</p>
<h2>全7棟に専用サウナ — クリスタルヴィラ南城</h2>
<p><a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城</a>（南城市知念、あざまサンサンビーチまで徒歩圏）は全7棟それぞれに棟専用サウナがあり、外気浴はテラスでできることが確認できている。棟の幅が広く、D棟は68㎡で定員4名、A棟は190㎡で12名までと、人数で選ぶ宿だ。水風呂とロウリュは確認中のため、熱のあとの冷まし方は予約前に宿へ聞くのが確実になる。</p>
<h2>南城市で選ぶときの注意</h2>
<ul class="check">
<li>2軒とも一棟貸しで、対象は「部屋」ではなく棟全体です。予約画面では棟のタイプ名を確かめてください。</li>
<li>水風呂は2軒とも確認中です。水の冷たさにこだわる場合は、同じ沖縄本島で水風呂まで確認できている宿と比べてから決めるのがおすすめです。入口は<a href="okinawa-sauna-rooms.html">沖縄の特集</a>です。</li>
<li>知念は那覇市街から離れた静かなエリアです。夕食の調達は到着前に済ませる前提で計画すると、夜の熱に集中できます。</li>
</ul>"""
make('nanjo-city-sauna-rooms','南城市のサウナ付きの宿2軒｜屋上のサウナと全7棟の専用サウナ','南城市のサウナ付きの宿2軒 — 屋上の熱と、全7棟の専用サウナ','沖縄県南城市でサウナ付きの宿は2軒だけ。知念安座真の屋上サウナがある一棟CELEVI NANJOと、あざまサンサンビーチ徒歩圏で全7棟に専用サウナがあるクリスタルヴィラ南城を比べました。どちらも水風呂は確認中で、その点も明記しています。','南城市のサウナ付きの宿',BODY)
print('done')
