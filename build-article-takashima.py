#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='takashima-sauna-rooms'
TITLE='高島市のサウナ付きの宿3軒｜琵琶湖に飛び込む一棟貸し、温水プール直結のヴィラ、源泉と湖を見る1日1組'
DESC='滋賀県高島市で棟・ヴィラのサウナが確認できた3軒を紹介。琵琶湖を水風呂として泳ぐ案内がある200㎡超の一棟貸しACOA Takashima（14,300円〜／名）、屋内30℃温水プール直結のNEST琵琶湖（68,000円〜／棟）、自家源泉の客室温泉とロウリュ可の客室サウナがある1日1組のVILLA MAKINO（162,000円〜／棟）。3軒とも専用の冷水槽ではない点も先に書いています。'
H1='高島市のサウナ付きの宿3軒 — 冷ます水は、湖か、温水プールか'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"高島市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 高島市のサウナ付きの宿</p>
<h1>高島市のサウナ付きの宿3軒 — 冷ます水は、湖か、温水プールか</h1>
<p class="meta">掲載は、滋賀県高島市で棟・ヴィラのサウナが確認できた3軒だけです（2026年12月8日時点）。滋賀県全体の宿は<a href="shiga-sauna-rooms.html">滋賀で客室サウナ付きの宿を選ぶ</a>にもあります。先に書いておくと、3軒とも専用の冷水の水風呂槽がある宿ではありません。冷まし方が湖と温水プールに分かれる土地で、その違いこそが選ぶ理由になります。</p>
<p class="lead">琵琶湖の西岸、高島に着いた夕方。200㎡を超える別荘では熱のあとに湖へ歩いて入り、マキノのヴィラではサウナの扉の先に温水プールが続き、もう1棟では湖を見ながらロウリュの蒸気を上げたあと源泉の湯へ戻る。同じ市内でも、水との付き合い方が3軒でまるで違う。</p>
<h2>🌊 熱のあと、琵琶湖そのものへ — ACOA Takashima</h2>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（高島市勝野）は約200〜222㎡・寝室3室の一棟貸し別荘で、公式ページのタイトルが「プライベートサウナ付き、一棟貸切別荘」だ。個性は水の側にあって、琵琶湖を水風呂として泳ぐ案内が公式にある。専用の水風呂槽はない形で、季節と安全への配慮は要るものの、湖へそのまま入る入り方はこの立地でしかできない。ベッドは計8名分あり、料金は14,300円〜／名（税込・素泊まり、宿泊は2名から）と公式料金ページに出ている。ロウリュと外気浴は確認中としている。</p>
<h2>🏊 サウナの先に30℃の温水プール — NEST琵琶湖</h2>
<p><a href="../hotel/nest-biwako.html">NEST琵琶湖</a>（高島市マキノ町）は定員2〜5名のヴィラ全体が対象で、プライベートサウナが屋内の温水プールに直結する配置が売りになる。ただしプールは30℃の温水なので、当サイトでは水風呂としては扱っていない。冷たい水で締めたい人の宿ではなく、季節を問わず水に入れることを優先する人の宿だ。料金は1棟1泊68,000円〜（素泊まり・税込）と運営予約ポータルの料金表で確認できた。ロウリュ・外気浴は確認中としている。マキノの静かな湖西で、熱と水を屋内で完結させたい夜に向く。</p>
<h2>♨️ 湖を見るロウリュと、自家源泉の湯 — VILLA MAKINO</h2>
<p><a href="../hotel/villa-makino.html">VILLA MAKINO</a>（高島市マキノ町）は1日1組・定員8名のヴィラで、部屋にはフィンランド式の客室サウナがあり、琵琶湖を眺めながらロウリュができると運営会社の公式発表にある。湯の側は自家源泉の客室温泉（弱アルカリ性の単純温泉）で、熱のあとに源泉へ戻る流れが棟の中で完結する。レイクビューのテラスもあり、愛犬と泊まれるドッグラン付きの設計だ。価格はルームチャージ162,000円〜／棟と運営の予約サイトに出ている。水風呂の明記は公式発表になかったため確認中とし、プライベートプールは水風呂専用ではない点も併せて書いておく。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>3軒とも専用の冷水の水風呂槽は確認できていません。ACOAは湖、NESTは30℃の温水プール、MAKINOは水風呂確認中（プールあり）です。</li>
<li>価格の単位が3軒で違います。ACOAは1名あたり、NESTとMAKINOは1棟あたりの表示です。</li>
<li>湖で泳ぐ形のACOAは季節・天候・安全面の条件を受けます。冬場の利用可否は予約時に確認してください。</li>
<li>滋賀県全体は<a href="shiga-sauna-rooms.html">滋賀の県別記事</a>、湖のそばの宿は<a href="lakeside-sauna-rooms.html">湖畔の特集</a>にあります。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。高島市で棟・ヴィラのサウナが確認できた3軒だけを集めました。琵琶湖を水風呂として泳ぐACOA、温水プール直結のNEST琵琶湖、自家源泉と湖を見るロウリュのVILLA MAKINO。専用の冷水槽ではない点も先に書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/jozankei-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>滋賀県高島市で棟・ヴィラのサウナが確認できた3軒を紹介。琵琶湖を水風呂として泳ぐ案内がある200㎡超の一棟貸しACOA Takashima（14,300円〜／名）、屋内30℃温水プール直結のNEST琵琶湖（68,000円〜／棟）、自家源泉の客室温泉とロウリュ可の客室サウナがある1日1組のVILLA MAKINO（162,000円〜／棟）。3軒とも専用の冷水槽ではない点も先に書いています。</p></div>'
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
