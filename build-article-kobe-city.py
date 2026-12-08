#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kobe-city-sauna-rooms'
TITLE='神戸市のサウナ付きの宿3軒｜三宮のボタン式ロウリュ、舞子のチラー、有馬の全6室'
H1='神戸市のサウナ付きの宿3軒 — 港町・海辺・温泉地で、熱の形が3つに分かれる'
DESC='兵庫県神戸市で客室・棟のサウナが公式に確認できた3軒を紹介。三宮のSAUNA QUEEN ROOMはボタン式ロウリュと客室内の水風呂、舞子ビラはチラー付き水風呂とHARVIA製ストーブ、有馬温泉nebiは全6室にプライベートサウナ。水の冷やし方の違いも書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"神戸市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 神戸市のサウナ付きの宿</p>
<h1>神戸市のサウナ付きの宿3軒 — 港町・海辺・温泉地で、熱の形が3つに分かれる</h1>
<p class="meta">掲載は、兵庫県神戸市で客室・棟のサウナが公式に確認できた3軒だけです（2026年12月9日時点）。兵庫県全体の宿は<a href="hyogo-sauna-rooms.html">兵庫で客室サウナ付きの宿を選ぶ</a>にもあります。3軒ともプライベートサウナですが、置かれている場所が三宮の街なか、海辺の舞子、山側の有馬温泉と全く違います。</p>
<p class="lead">神戸の夜景を見てホテルへ戻り、エレベーターを降りたらもう部屋の熱の前。神戸市では、その動線が作れる宿は3軒だけでした。街・海・山という神戸の3つの顔に、1軒ずつ熱が置かれています。</p>
<h2>🔘 ボタン式ロウリュと客室内の水風呂 — BASE LAYER HOTEL KOBE SANNOMIYA（三宮）</h2>
<p><a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>（中央区・トアロード沿い）の対象は、客室タイプの1つ「SAUNA QUEEN ROOM」だけだ。公式の客室ページに「ボタン式ロウリュで楽しめるプライベートサウナ」と明記があり、客室内に水風呂とシャワーもある。定員は2名。JR三ノ宮・阪急神戸三宮・阪神三宮から徒歩約7分、地下鉄三宮から徒歩約5分で、駐車場はない。街のホテルの一室で、熱・水・シャワーまでが部屋の中だけで完結する。</p>
<h2>🌊 チラー付き水風呂とHARVIA製ストーブ — シーサイドホテル舞子ビラ神戸（舞子）</h2>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>（垂水区・舞子）の対象は、新館SPAタワーのプライベートサウナ設置客室。ストーブはハルビア社製でロウリュ可、水風呂はチラー付きと公式に出ている。3軒の中で、水の冷やし方が機械式とはっきり書かれているのはここだけだ。定員は3名。明石海峡を望む海辺のリゾートホテルで、部屋の熱と水が設備としてそろっている。</p>
<h2>♨️ 全6室にプライベートサウナ、冷ましは内湯の冷水 — 有馬温泉 nebi（有馬温泉）</h2>
<p><a href="../hotel/arima-nebi.html">有馬温泉 nebi</a>（北区・有馬温泉）は、全6室にプライベートサウナがある。冷まし方は専用の水風呂槽ではなく、内湯に冷水を張って使う方式で、公式FAQにその案内がある。ロウリュの可否は公式で確認できていない。最大4名まで泊まれる客室で、温泉地の宿らしく「湯がある前提」で熱が設計されている点が、街なかの2軒と違う。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>三宮のBASE LAYERは対象がSAUNA QUEEN ROOMだけです。他の客室タイプには客室サウナがありません。</li>
<li>水の冷やし方は3軒で違います。チラー付きは舞子ビラ、客室内の水風呂はBASE LAYER、有馬nebiは内湯に冷水を張る方式です。</li>
<li>ロウリュ可の明記があるのはBASE LAYER（ボタン式）と舞子ビラ。有馬nebiは確認中です。</li>
<li>料金は3軒とも公式の静的表示を確認できていないため、この記事では扱っていません。日程を入れた予約画面で総額を確認してください。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。神戸市で客室・棟のサウナが確認できた3軒だけを集めました。三宮のボタン式ロウリュと客室内の水風呂、舞子のチラー付き水風呂とHARVIA製ストーブ、有馬温泉の全6室プライベートサウナ。水の冷やし方が3軒とも違います。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/osaka-city-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="osaka-city-sauna-rooms.html">'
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
