#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='shirahama-sauna-rooms'
TITLE='白浜のサウナ付きの宿3軒｜系列3施設の違いを棟構成で比べる'
DESC='南紀白浜で棟のサウナが確認できた3軒を紹介。12棟中7棟がサウナ付きのクリスタルヴィラ白浜（100,100円〜／棟）、白良浜に寄った全5棟貸し切りの白良浜ビーチ（124,998円〜／棟）、全棟サウナ完備でロウリュもできる白浜パークサイド。3軒とも水風呂の公式明記は確認できていない点も先に書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"白浜のサウナ付きの宿3軒 — 同じ系列、違う3つの棟の形","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"白浜のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 白浜のサウナ付きの宿</p>
<h1>白浜のサウナ付きの宿3軒 — 同じ系列、違う3つの棟の形</h1>
<p class="meta">掲載は、和歌山県白浜町で棟・敷地内のサウナが確認できた3軒だけです（2026年12月8日時点）。3軒ともクリスタルヴィラ系列で、違いは棟構成と「どの棟にサウナがあるか」の分かりやすさに出ます。和歌山県全体の宿は<a href="wakayama-sauna-rooms.html">和歌山で客室サウナ付きの宿を選ぶ</a>にもあります。先に書いておくと、3軒とも水風呂の公式明記は確認できていません。</p>
<p class="lead">白浜に着いた夕方、白良浜の砂を踏んでから宿へ戻り、棟の扉を閉める。外のざわめきが遠くなった先に、自分の棟だけの熱がある。冷ます水の置き場はプールと露天の湯で、入り方は3軒とも「棟の中で一巡を組む」形だ。系列が同じでも、棟の選び方はまるで違う。</p>
<h2>🏠 棟を選んでサウナ付きにする — クリスタルヴィラ白浜</h2>
<p><a href="../hotel/crystal-villa-shirahama.html">クリスタルヴィラ白浜</a>（白浜町堅田）は全12棟のうち、サウナ付きとして公式の客室一覧に表示されるのが a・b・c・h・i・k・m の7棟になる。各棟に露天風呂・ジャグジー・プールが併設され、価格は100,100円〜／棟（素泊まり・税込、運営予約ポータルの棟別料金表で確認。最安は h・i 棟）。a棟は定員10名だ。ここは「棟名まで決めて初めてサウナ付きになる」施設で、予約画面で棟名を確認する手間が、そのまま失敗しないための手順になる。</p>
<h2>🌊 白良浜にいちばん寄った全棟貸し切り — クリスタルヴィラ白良浜ビーチ</h2>
<p><a href="../hotel/crystal-villa-shirarahama.html">クリスタルヴィラ白良浜ビーチ</a>は全5棟（A〜E棟）が1棟貸し切りで、どの棟にもプール・露天温泉・サウナ・ジャグジーがあると運営会社の公式発表にある。価格は124,998円〜／棟（素泊まり・税込、棟別料金表で確認。最安はE棟）で、A〜C棟の定員は14名。白浜の中心の浜に寄った立地がこの施設の個性で、朝に浜まで歩いて戻り、そのまま棟の熱に入る使い方が似合う。確認の根拠が運営発表ベースである点と、同敷地系の「白良浜ビーチ別邸」はこのページに含めていない点は、施設ページにも明記してある。</p>
<h2>♨️ 全棟サウナ完備でロウリュもできる — クリスタルヴィラ白浜パークサイド</h2>
<p><a href="../hotel/crystal-villa-shirahama-parkside.html">クリスタルヴィラ白浜パークサイド</a>（白浜町堅田）は全5棟（A〜E棟）の一棟貸しで、全棟にプライベートプール・ジャグジー・天然温泉・サウナが完備し、サウナではロウリュウ体験もできると運営発表に明記されている。3軒の中で、ロウリュ可否まで言葉で確認できるのはここだけだ。各棟の定員は12名。価格は200,000円〜／棟と読めるが、これは開業発表の「約20〜30万円・時期により異なる」という目安で、他の2軒のような棟別料金表の数字ではない。金額の性格の違いは、比べるときに先に押さえてほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂は3軒とも公式明記を確認できていません。冷まし方はプールと露天の湯との行き来が中心になると考えて計画してください。</li>
<li>クリスタルヴィラ白浜は12棟中7棟だけがサウナ付きです。棟名（a・b・c・h・i・k・m）まで選んで予約してください。</li>
<li>価格の出どころが3軒で違います。白浜と白良浜ビーチは棟別料金表の数字、パークサイドは開業発表の目安です。</li>
<li>3軒は系列でも別施設です。住所と棟構成が異なるので、予約先の施設名を取り違えないでください。</li>
<li>プール併設の宿は<a href="private-pool-sauna-rooms.html">プライベートプールの特集</a>、部屋に温泉露天がある宿は<a href="onsen-roten-sauna-rooms.html">温泉露天の特集</a>、和歌山県の残り1軒（和歌山市・かなたのさと）は<a href="wakayama-sauna-rooms.html">和歌山の県別記事</a>にあります。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">白浜のサウナ付きの宿3軒 — 同じ系列、違う3つの棟の形</a></h3><p>エリア深掘り。白浜で棟のサウナが確認できた3軒だけを集めました。12棟中7棟がサウナ付きの白浜、白良浜に寄った全5棟貸し切りの白良浜ビーチ、全棟完備でロウリュもできるパークサイド。3軒とも水風呂は確認中とそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/karuizawa-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=s.replace('エリア深掘り（58本）','エリア深掘り（59本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
