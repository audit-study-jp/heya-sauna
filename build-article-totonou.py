#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 客室サウナの入り方・ととのい方（使い方系ローテーション）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='how-to-totonou'
TITLE='客室サウナの入り方・ととのい方｜部屋の中で組み立てる、熱・水・休の3セット'
DESC='客室サウナは、館内の大浴場と違って「何分入るか」を自分で決められます。入る前の水分と温度確認、熱→水→休の1セットの組み立て方、セット数の目安、貸切型との違いを、掲載施設の公式確認ベースの設備（利用時間・水風呂の方式・ロウリュ可否）とつないで整理します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"客室サウナの入り方・ととのい方 — 部屋の中で組み立てる、熱・水・休の3セット","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"客室サウナの入り方・ととのい方","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>客室サウナの入り方・ととのい方 — 部屋の中で組み立てる、熱・水・休の3セット</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<figure class="article-hero"><img src="../assets/hero-sauna.jpg" alt="客室に備えられた木のサウナブースのイラスト"><figcaption>イラストはイメージです（当サイト制作）</figcaption></figure>
<p>大浴場のサウナと客室サウナで一番違うのは、順番待ちがないことではなく、「1セットの長さを自分で決められる」ことです。誰かの出入りに合わせて扉が開くことも、休憩の椅子が埋まっていることもありません。その代わり、温度が上がるまでの待ち時間も、水風呂が冷水専用かどうかも、宿ごとに違います。この記事では、部屋に入ってから寝るまでの組み立て方を、当サイトの施設ページで確認できる項目とつないで整理します。</p>
<h2>先に結論</h2>
<div class="conclusion">組み立ては3つだけです。①入る前に、施設ページの「利用時間」と「水風呂」の行を見て、その夜に入れる回数の上限を先に決める ②1セットは「熱（汗が出てから数分）→水（短く）→休（水気を拭いて座る）」で、時計より体の感覚で区切る ③初めての宿では2セットで止め、物足りなければ翌朝にもう1セット回す。客室サウナは「夜と朝に分けられる」のが、大浴場にはない使い方です。</div>
<h2>入る前：部屋でやる3つの確認</h2>
<ul class="check">
<li>温度が上がるまでの時間：客室サウナは電源を入れてから温まるまで時間がかかるタイプがあります。夕食前にスイッチを入れておくかどうかは、この待ち時間で決まります。施設ページに記載がない場合は、チェックイン時に宿へ確認してください。</li>
<li>水風呂の形：冷水専用の槽か、浴槽に水を張る兼用型かで、休み方が変わります。兼用型は入る前に水を張る手間が1つ増えます。方式の見分け方は<a href="cold-water-bath-guide.html">水風呂ガイド</a>にまとめています。</li>
<li>ロウリュできるか：セルフロウリュ可の宿では、水をかける分だけ体感が上がります。初めての宿では、まずロウリュなしで1セット目を終えてから、2セット目で少しだけ試す順番が無難です。方式の違いは<a href="loyly-guide.html">ロウリュガイド</a>で整理しています。</li>
</ul>
<h2>1セットの組み立て方</h2>
<ol>
<li>熱：汗が額と背中に出てきたら、あと数分で区切ります。「何分入るか」を先に決め打ちしないのは、客室サウナは宿ごとに温度の上がり方が違うためです。のぼせそうになったら、分数にかかわらず出てください。</li>
<li>水：シャワーで汗を流してから水風呂へ。冷水専用槽がある宿でも、最初は足先から。冬の天然水・湧き水は夏より冷たくなります（<a href="winter-sauna-rooms.html">冬の客室サウナの楽しみ方</a>）。長く入る必要はなく、呼吸が落ち着くまでで十分です。</li>
<li>休：体を拭いてから、テラスや部屋の椅子で座って休みます。水気を残したまま風に当たると冷えすぎます。外気浴の場所が屋外か屋内かは、施設ページの「外気浴・休憩」の行で確認できます。</li>
</ol>
<h2>セット数は「夜に全部使わない」</h2>
<p>チェックイン直後に詰め込むと、夕食の時間と重なります。おすすめの配分は、到着後に1〜2セット、夕食後に1セット、翌朝に1セット。24時間利用可と明記された宿ではこの分け方ができますが、利用時間が決まっている宿では、施設ページの利用時間の行が上限になります。一棟貸しのヴィラ型では、棟ごとに利用ルールが違うこともあります（<a href="private-villa-sauna-guide.html">一棟貸しヴィラのサウナの選び方</a>）。</p>
<h2>貸切型の宿では順番が逆になる</h2>
<p>館内のプライベートサウナを予約して使う貸切型では、先に予約枠を押さえてから、食事と入浴の順番を決めます。枠の長さが決まっている分、セット数は枠の中で組み立ててください。客室型か貸切型かの見分け方は<a href="how-to-choose-sauna-room.html">サウナ付き客室の選び方</a>の「客室サウナか貸切か」の軸が使えます。</p>
<h2>やらない方がいい入り方</h2>
<ul class="check">
<li>飲酒の直後に入る。判断が緩んだ状態で熱い部屋に長くいるのは避けてください。</li>
<li>水を飲まずに2セット目へ進む。冬は喉の渇きを感じにくいので、セット間にコップ1杯を挟む決め方にしておくと忘れません。</li>
<li>ロウリュの水を一度に多くかける。蒸気は少しずつ立てる方が、温度の上がり方を確認できます。</li>
<li>眠気を我慢して夜更けまで回す。客室サウナの良さは「明日の朝も入れる」ことです。</li>
</ul>
<p class="meta">この記事の入り方・組み立て方は当サイト編集部の整理です。体調に不安がある場合は無理をせず、各施設の利用ルールと現地案内を優先してください。掲載情報は各施設ページ記載の公式確認日時点のものです。</p>
</main>
"""
open(BASE+f'articles/{SLUG}.html','w',encoding='utf-8').write(HEAD+HEADER+MAIN+FOOTER)
print('article written')
idx=io.open(BASE+'index.html',encoding='utf-8').read()
card='<div class="card rv"><h3><a href="articles/how-to-totonou.html">客室サウナの入り方・ととのい方 — 部屋の中で組み立てる、熱・水・休の3セット</a></h3><p>使い方。夜と朝に分ける配分、兼用型水風呂の段取り、ロウリュを試す順番まで、施設ページの確認項目とつないで整理しました。</p></div>\n'
anchor='<div class="card rv"><h3><a href="articles/hisoca-ikebukuro.html">'
assert anchor in idx
idx=idx.replace(anchor, card+anchor,1)
io.open(BASE+'index.html','w',encoding='utf-8').write(idx); print('index card added')
sm=io.open(BASE+'sitemap.xml',encoding='utf-8').read()
add=f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod><priority>0.6</priority></url>\n'
sm=sm.replace('</urlset>', add+'</urlset>')
io.open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm); print('sitemap updated')
