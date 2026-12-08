#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kawaguchiko-town-sauna-rooms'
TITLE='富士河口湖町のサウナ付きの宿4軒｜湖畔の町の中で、熱と水のそろい方が4軒とも違う'
H1='富士河口湖町のサウナ付きの宿4軒 — 同じ町の4軒で、水の確かさが段階になる'
DESC='山梨県富士河口湖町で客室・棟のサウナが公式に確認できた4軒を紹介。全16棟にヒノキのロウリュサウナがあるAWAUMI、パノラマガラス越しに富士山を見るバレルの郷-GO-、全室ドライサウナのRakuten STAY VILLA、全5棟にロウリュ対応サウナと天然温泉露天がある紬。水風呂が確認できるのは2軒だけという違いも書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"富士河口湖町のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 富士河口湖町のサウナ付きの宿</p>
<h1>富士河口湖町のサウナ付きの宿4軒 — 同じ町の4軒で、水の確かさが段階になる</h1>
<p class="meta">掲載は、富士河口湖町でサウナが公式に確認できた4軒だけです（2026年12月9日時点）。湖ごとに比べたい場合は<a href="fujigoko-sauna-rooms.html">富士五湖で客室サウナ付きの宿を選ぶ</a>にも同じ4軒が入っています。この記事は町の中だけで並べ替えたものです。先に断っておくと、水風呂まで公式に確認できるのは4軒中2軒。残る2軒は熱と湯は確かでも、水は確認中と明記しています。</p>
<p class="lead">河口湖のほとりに着いて、荷物を置いたら、もう湖を見ながら熱の前。町の中の4軒は、湖への近さではなく「熱のあとに何が待っているか」で分かれます。水風呂用バスタブがテラスにある棟、屋外の水風呂とジェットバスが並ぶ一棟、水が確認できない代わりに全室へ熱を入れたヴィラ、湯で温め直す全5棟。順番の組み立て方が、4軒で4通りある。</p>
<h2>🌲 全16棟にヒノキの独立サウナ、テラスに水風呂用バスタブ — AWAUMI富士河口湖リゾート</h2>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>は、全16棟のすべてに天然ヒノキの独立サウナがあり、フィンランド式のセルフロウリュができる。テラスには水風呂用のバスタブが置かれ、外気浴もテラスのままだ。料金が公式に確認できたのもこの宿だけで、プライベートキャビンは21,000円〜／名（税込・2名1棟利用時）で、2名の合計は42,000円〜になる。定員は棟により2〜5名。熱・水・休と料金まで、町の4軒でいちばん情報がそろっている。</p>
<h2>🛢️ パノラマガラスの向こうに富士山、屋外に水風呂とジェットバス — Fuji Private Villa 郷-GO-</h2>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（大石）は、1日1組・最大7名の二階建て一棟貸しで、屋外にエストニア産のプライベートバレルサウナを置く。サウナ室のパノラマガラスからは富士山が見える。屋外には宿泊者専用の水風呂があり、ジェットバスも併設されている。チェックイン15時・チェックアウト11時という運営発表の時間も、朝にもう一回入る余白になる。ロウリュの可否だけは公式に明記がなく、確認中のままだ。</p>
<h2>🏠 全室ドライサウナのメゾネット、定員は最大10名 — Rakuten STAY VILLA 富士河口湖の森</h2>
<p><a href="../hotel/rakuten-stay-villa-kawaguchiko-mori.html">Rakuten STAY VILLA 富士河口湖の森</a>は、全室にドライサウナが付くメゾネット型で、定員は最大10名と町の4軒でいちばん大きい。大家族やグループで「全員が部屋の熱を使える」ことが、この宿の分かりやすい強みになる。ただし水風呂・ロウリュ・外気浴の専用スペースは、いずれも公式で明記を確認できていない。熱のあとの冷まし方を重視するなら、予約前に施設へ確かめたい軒だ。</p>
<h2>♨️ 全5棟にロウリュ対応サウナと天然温泉の露天 — 天空の温泉ヴィラ紬 河口湖</h2>
<p><a href="../hotel/tsumugi-kawaguchiko.html">天空の温泉ヴィラ紬 河口湖</a>は、全5棟にプライベートサウナがあり、ロウリュ対応と公式に出ている。棟には天然温泉の露天風呂もあるので、熱のあとは冷やすより先に湯で温め直す順番が作れる。定員は最大6名。水風呂の明記は公式で確認できていないため、この宿は「水で締める宿」ではなく「湯と熱を往復する宿」として読むのが正確だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂が公式に確認できるのはAWAUMI（テラスのバスタブ）と郷-GO-（屋外の専用水風呂）の2軒です。</li>
<li>ロウリュ可の明記があるのはAWAUMIと紬。郷-GO-とRakuten STAY VILLAは確認中です。</li>
<li>料金が公式に確認できたのはAWAUMIだけ（21,000円〜／名・2名利用時、合計42,000円〜）。</li>
<li>富士山をサウナ室から見る形が公式に出ているのは郷-GO-のパノラマガラスだけです。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。富士河口湖町でサウナが確認できた4軒だけを集めました。全16棟にヒノキのロウリュサウナがあるAWAUMI、パノラマガラス越しに富士山を見るバレルの一棟貸し、全室ドライサウナで最大10名のヴィラ、全5棟に温泉露天がある紬。水風呂が確認できるのは2軒だけという違いも開示しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kobe-city-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="kobe-city-sauna-rooms.html">'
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
