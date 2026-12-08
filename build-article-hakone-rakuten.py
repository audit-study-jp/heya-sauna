#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='hakone-rakuten-stay-sauna-rooms'
TITLE='箱根のRakuten STAY 3軒｜小涌谷・強羅・桃源台で、付くタイプと水の形が違う'
H1='箱根のRakuten STAY 3軒 — 同じブランドで、谷ごとに熱の入れ方が変わる'
DESC='箱根町にあるRakuten STAYのサウナ付き3軒を比べます。小涌谷のTERRACEはGタイプを除く全客室にサウナがあり、A/Bタイプはドライサウナと水風呂付き。強羅のVILLAはBタイプ限定、桃源台のVILLAは全10室でAタイプにマグマスパ式サウナとチラー付き水風呂。料金が公式に確認できたのは小涌谷だけです。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"箱根のRakuten STAY","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 箱根のRakuten STAY</p>
<h1>箱根のRakuten STAY 3軒 — 同じブランドで、谷ごとに熱の入れ方が変わる</h1>
<p class="meta">掲載は、箱根町でサウナ付きのRakuten STAY 3軒だけです（2026年12月9日時点）。箱根全体の選び方は<a href="hakone-yugawara-sauna-rooms.html">箱根・湯河原で客室サウナ付きの宿を選ぶ</a>にあります。この記事は同じブランドの3軒だけを、タイプの条件で比べたものです。3軒とも「どのタイプを選ぶか」でサウナと水風呂の有無が変わる点が共通しています。</p>
<p class="lead">箱根の谷をひとつ移るごとに、熱の入れ方が変わる。小涌谷ではタイプを選べばドライな熱と水がそろい、強羅ではBタイプの棟にだけ熱が入り、桃源台ではAタイプにマグマスパ式の熱とチラーの水が付く。ブランド名で選ぶのではなく、谷とタイプ名で選ぶのがこの3軒の読み方だ。</p>
<h2>♨️ Gタイプを除く全客室にサウナ、料金も確認できる — Rakuten STAY TERRACE 箱根小涌谷</h2>
<p><a href="../hotel/rakuten-terrace-hakone-kowakudani.html">Rakuten STAY TERRACE 箱根小涌谷</a>は、Gタイプを除く全客室にサウナがある。AタイプとBタイプはドライサウナで水風呂も付き、それ以外のタイプは低温サウナという分かれ方をする。テラスもある。定員は最大10名で、料金は46,000円〜（1室の目安）と、3軒の中で唯一公式に確認できた。「まず外したくない」なら、タイプ名まで見てAかBを選ぶ宿になる。</p>
<h2>🏡 Bタイプの5棟だけに熱が入る — Rakuten STAY VILLA 箱根強羅</h2>
<p><a href="../hotel/rakuten-villa-hakone-gora.html">Rakuten STAY VILLA 箱根強羅</a>のサウナは、Bタイプ（B02〜B06）のプライベートサウナだけだ。水風呂と外気浴スペースもBタイプに付く。定員は8名。つまり強羅は、施設名ではなく「Bタイプの棟を取るかどうか」が予約の分かれ目になる。ロウリュの可否は公式で確認できていない。強羅の坂の途中で一棟にこもる形は、ホテル型の小涌谷とは滞在の姿が違う。</p>
<h2>🌋 Aタイプはマグマスパ式、チラー付きの水風呂まで — Rakuten STAY VILLA 箱根桃源台</h2>
<p><a href="../hotel/rakuten-villa-hakone-togendai.html">Rakuten STAY VILLA 箱根桃源台</a>は全10室の宿で、Aタイプにマグマスパ式のプライベートサウナが入る。水風呂はチラー付きで、外気浴デッキもAタイプに付く。ロウリュ可の明記があるのも、3軒では桃源台だけだ。定員は最大10名。芦ノ湖に近い元箱根で、熱と水の両方を数字と方式で確かめたいなら、Aタイプを指定して選ぶ宿になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>3軒とも、サウナの有無はタイプで決まります。小涌谷はGタイプを除く全客室、強羅はBタイプ、桃源台はAタイプが水風呂まで付く形です。</li>
<li>水風呂の方式まで確認できるのは桃源台Aタイプのチラー付きだけ。小涌谷A/Bタイプは水風呂あり、強羅Bタイプも水風呂ありと公式に出ています。</li>
<li>ロウリュ可の明記があるのは桃源台だけです。他の2軒は確認中と施設ページに書いています。</li>
<li>料金が公式に確認できたのは小涌谷の46,000円〜（1室の目安）だけです。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。箱根町のRakuten STAY 3軒だけを比べました。小涌谷はGタイプを除く全客室、強羅はBタイプの棟、桃源台はAタイプにマグマスパ式とチラー付き水風呂。同じブランドでも、谷とタイプ名で熱と水のそろい方が変わります。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kawaguchiko-town-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="kawaguchiko-town-sauna-rooms.html">'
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
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-09</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
