#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='minakami-sauna-rooms'
TITLE='みなかみのサウナ付きの宿3軒｜HARVIAの棟貸し、ゲレンデの薪サウナ2拠点'
DESC='みなかみ（群馬県利根郡みなかみ町）で客室・棟のサウナが公式情報で確認できた宿3軒を紹介。HARVIAの電気式サウナとデッキの水風呂がある最大10名のCOCO VILLA みなかみ、藤原と宝台樹のゲレンデに立つ薪ストーブのEarthboat 2拠点。水風呂が冬に止まる条件や、ロウリュ確認中の点もそのまま書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"みなかみのサウナ付きの宿3軒 — HARVIAの棟貸し、ゲレンデの薪サウナ2拠点","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"みなかみのサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ みなかみのサウナ付きの宿</p>
<h1>みなかみのサウナ付きの宿3軒 — HARVIAの棟貸し、ゲレンデの薪サウナ2拠点</h1>
<p class="meta">掲載は、群馬県利根郡みなかみ町で客室・棟のサウナが公式情報で確認できた3軒だけです（2026年12月8日時点）。群馬県全体の宿は<a href="gunma-sauna-rooms.html">群馬で客室サウナ付きの宿を選ぶ</a>にもあります。条件に季節の限りがある宿は、そのまま書いてある。</p>
<p class="lead">みなかみに着いた夕方、谷川の山並みが暗くなる前に、まず熱へ入る。電気のスイッチで立つ棟貸しの熱と、ゲレンデの脇で薪を焚く熱。同じ町の中に、始め方の違うサウナが3軒ある。水はデッキの水風呂か、温泉の露天かで分かれる。</p>
<h2>🏠 最大10名の棟貸し、COCO VILLA みなかみ</h2>
<p><a href="../hotel/coco-villa-minakami.html">COCO VILLA みなかみ</a>（みなかみ町上牧）は一棟貸しのヴィラ全体が対象で、定員は最大10名になる。室内の電気式サウナはHARVIA製でロウリュもできる。デッキには水風呂と露天風呂が並び、熱→水→デッキで休む一巡が棟の中で閉じる形だ。ただし水風呂は冬季は使えない。雪の季節に行くなら、この一点を先に受け止めてから予約してほしい。3軒の中で、大人数とロウリュの両方が立つのはここだけである。</p>
<h2>🎿 ゲレンデ中腹の薪、Earthboat Minakami Fujiwara</h2>
<p><a href="../hotel/earthboat-minakami-fujiwara.html">Earthboat Minakami Fujiwara</a>（みなかみ町藤原）は、ゲレンデ中腹に立つ定員3名の独立した客室で、全室に薪ストーブのフィンランド式サウナが付く。水風呂に加えて温泉の露天風呂まであるのが、この拠点の他との違いだ。冷ましてから温泉で温め直す順番が組める。外気浴はインフィニティチェア。設備にアロマオイルと柄杓はあるが、ロウリュできるかどうかの明記は確認中なので、そこは断定しない。</p>
<h2>🔥 宝台樹スキー場の薪、Earthboat Minakami Hodaigi</h2>
<p><a href="../hotel/earthboat-minakami-hodaigi.html">Earthboat Minakami Hodaigi</a>（宝台樹スキー場）は、藤原と同じく定員3名・全室プライベートサウナ付きの薪ストーブ型になる。こちらは水風呂とインフィニティチェアの組み合わせで、温泉露天は付かない。料金は44,000円〜（2名利用時・運営発表）を確認済みで、3軒の中で唯一、金額まで先に読める宿だ。スキー場に立つ2拠点の選び分けは、温泉で温め直したいか、金額を先に固めたいか、になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂の季節条件はCOCO VILLAだけにあります（冬季不可）。冬のみなかみで水まで完結させたいなら、Earthboat 2拠点が候補です。</li>
<li>ロウリュが公式に確認できているのはCOCO VILLAだけです。Earthboat 2拠点はアロマオイルと柄杓の設備はありますが、可否の明記は確認中です。</li>
<li>定員の桁が違います。COCO VILLAは最大10名の棟貸し、Earthboat 2拠点は各3名の独立した客室です。</li>
<li>料金が確認できているのは宝台樹だけ（44,000円〜／2名利用時・運営発表）。他の2軒は予約画面で確かめてください。</li>
<li>群馬県のほかの宿は<a href="gunma-sauna-rooms.html">群馬で客室サウナ付きの宿を選ぶ</a>、薪の宿は<a href="wood-fired-sauna-rooms.html">薪サウナのある宿</a>、Earthboat 全拠点は<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>にもまとめています。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">みなかみのサウナ付きの宿3軒 — HARVIAの棟貸し、ゲレンデの薪サウナ2拠点</a></h3><p>エリア深掘り。みなかみで客室サウナが確認できた3軒だけを集めました。HARVIAの電気式とデッキの水風呂がある最大10名のCOCO VILLA みなかみ、藤原と宝台樹のゲレンデに立つ薪ストーブのEarthboat 2拠点。水風呂が冬に止まる条件もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/karuizawa-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=s.replace('エリア深掘り（57本）','エリア深掘り（58本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
