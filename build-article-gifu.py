#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='gifu-sauna-rooms'
TITLE='岐阜で客室サウナ付きの宿を選ぶ｜下呂・高山・郡上・養老の4軒、水の出どころが違う'
DESC='岐阜県内の客室サウナ掲載4軒（下呂温泉、高山、郡上、養老）を公式確認できた事実だけで比べます。川の水を引いた水風呂、養老の地下水、下呂の名湯と部屋のサウナ、高山駅徒歩3分のハイブリッドサウナまで、水と熱の組み合わせが4軒とも違います。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"岐阜で客室サウナ付きの宿を選ぶ — 下呂・高山・郡上・養老の4軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"岐阜で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>岐阜で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。中部地方全体の全軒は<a href="../area/chubu.html">中部地方の宿一覧</a>にあります。</p>
<p class="lead">岐阜県内で客室サウナを確認できた掲載は<strong>4軒</strong>で、下呂温泉、高山、郡上、養老に1軒ずつ散らばっています。共通点は「水の出どころ」がはっきりしていることです。川の水、地下水、温泉。熱のあとに何で冷やすかで選ぶと、4軒の違いが見えてきます。</p>
<h2>郡上と養老: 水が土地のものになっている2軒</h2>
<p><a href="../hotel/higenos-gujo.html">一棟貸し sauna &amp; villa Higenos</a>（郡上市）は1日1組限定・定員4名の一棟貸し。棟専用のプライベートサウナはHARVIA CILINDRO 6でロウリュができ、水風呂は川の水を引いた天然の水風呂です。温まった体を、すぐそばを流れる川の水で冷やす。ポンチョやハット、インフィニティチェアまで無料で揃い、料金は50,000円〜／2名（公式予約表示）です。</p>
<p><a href="../hotel/sauna-villa-tamayura.html">サウナヴィラ玉響</a>（養老町）は1日1組の貸切ヴィラ全体が対象で、公式サイトは「サウナ・地下水の水風呂・外気浴がつながる設計」と説明しています。養老の地下水を引いた水風呂は、機械で冷やす水とは冷たさの質が違います。定員は2〜5名、平日総額88,000円（公式サイト）。サウナから水風呂、外気浴まで移動が短く、熱が冷めないうちに次へ移れる動線がこの宿の形です。</p>
<h2>下呂と高山: 温泉地と駅前、対照的な2軒</h2>
<p><a href="../hotel/armeria-rozeo.html">ホテルくさかべアルメリア「ロゼオ」</a>（下呂温泉）は、大型ホテルの中の1室だけが対象です。公式サイトは「プライベートサウナ＆温泉露天風呂付き客室」と案内し、室内設備にサウナと水風呂を挙げています。日本三名泉の大浴場で湯を楽しんで、締めは部屋のサウナで静かに、という使い方ができるのはこの構成だけです。定員は2〜4名。ロウリュの公式明記は確認できていないため、当サイトでは確認中としています。</p>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>はJR高山駅から徒歩約3分。サウナが付くのは1日1組限定の「サウナスイート」で、83㎡・最大8名の客室にフィンランド式とモリス式のハイブリッドサウナ（ケルケスストーン使用）と、深めのバイブラ機能付き水風呂が付きます。セルフロウリュも可能（いずれも運営会社発表）。山の宿が続く岐阜県内で、駅前の都市型で大人数にも対応できるのはここだけです。</p>
<h2>選び方: 冷やす水で決める</h2>
<ul class="check">
<li>川の水で冷やしたいならHigenos（郡上）。1日1組のため、候補日は早めに。</li>
<li>地下水と動線の短さなら玉響（養老）。名古屋方面からも近い側の1軒です。</li>
<li>名湯の大浴場も外せないならロゼオ（下呂）。対象はロゼオ1室だけなので客室名を間違えないこと。</li>
<li>駅近・大人数・グループ利用ならFAV LUX 飛騨高山のサウナスイート（最大8名）。</li>
</ul>
<p>岐阜県内の一覧は<a href="../area/chubu/gifu.html">岐阜県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の客室サウナ付きホテル一覧</a>へ。隣の長野は<a href="nagano-sauna-rooms.html">長野で客室サウナ付きの宿を選ぶ</a>、山梨は<a href="yamanashi-sauna-rooms.html">山梨で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">岐阜で客室サウナ付きの宿を選ぶ — 下呂・高山・郡上・養老の4軒、水の出どころが違う</a></h3><p>エリア深掘り。岐阜県内の掲載4軒を比べました。川の水を引いた水風呂の郡上、地下水の養老、下呂の名湯と部屋のサウナ、駅徒歩3分のハイブリッドサウナまで、冷やす水で書き分けています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/tochigi-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
