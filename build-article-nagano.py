#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='nagano-sauna-rooms'
TITLE='長野で客室サウナ付きの宿を選ぶ｜Earthboat6拠点、軽井沢3軒、白馬・長野市の11軒を場所で分ける'
DESC='長野県内の客室サウナ掲載11軒（Earthboatの長野6拠点、軽井沢のESSENCEとGLAMDAY2軒、白馬のSUI、長野市のSAUNA VILLA 然）を、公式確認できた事実だけで場所ごとに比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"長野で客室サウナ付きの宿を選ぶ — Earthboat6拠点、軽井沢3軒、白馬・長野市","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"長野で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>長野で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。Earthboat全拠点の比較は<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>にもまとめています。</p>
<div class="conclusion">長野県内で客室サウナを確認できた掲載は<strong>11軒</strong>です。内訳は、トレーラーハウス型のEarthboatが県内に6拠点（白馬・黒姫・野尻湖・白樺湖・戸隠・上田）、軽井沢に3軒（ESSENCE KARUIZAWAとGLAMDAYの2軒）、白馬エリアの大町市にSUI、長野市にSAUNA VILLA 然。県が南北に長いので、まず「北信か、軽井沢か」で分けてから選ぶのが順番です。</div>
<h2>白馬・大町: 薪の熱と、湖のそばの2軒＋1拠点</h2>
<p><a href="../hotel/earthboat-hakuba.html">Earthboat Hakuba</a>は、白馬の森の中に立つ拠点で、水風呂に名前が付いているのが特徴です。薪サウナの熱の受け先として樽の水風呂が最初から設計に入っています。同じ白馬エリアの大町市には<a href="../hotel/sui-hakuba.html">Lakeside villa SUI HAKUBA</a>があり、全3棟すべてに定員4名・ロウリュ対応のプライベートサウナが付きます。青木湖のほとりで、トレーラーハウスではなくヴィラで泊まりたい人はこちらです。</p>
<h2>黒姫・野尻湖・戸隠: 北信の森と湖に3拠点</h2>
<p><a href="../hotel/earthboat-kurohime.html">Earthboat Village Kurohime</a>は、ため池を囲んで10台が集まる「村」型で、2棟セットの最大6名利用ができます。薪サウナと水風呂は各棟付きです。<a href="../hotel/earthboat-nojiriko.html">Earthboat Nojiriko</a>は野尻湖畔のゲストハウスLAMP野尻湖の敷地内にあり、レストランがある数少ない拠点で、食の心配を外せます。<a href="../hotel/earthboat-togakushi.html">Earthboat Togakushi</a>は戸隠高原のスキー場の中に立ち、チェックイン14:00と他拠点より1時間早い入りができます。</p>
<h2>白樺湖・上田: 湖の窓と、温泉付きの1拠点</h2>
<p><a href="../hotel/earthboat-shirakabako.html">Earthboat Shirakabako</a>は、客棟の壁一面の窓が白樺湖を向いています。薪サウナと湖畔のアウトドアリビングが同じ棟に収まります。<a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>は標高約1,000mのからまつ林に立つ温泉付きで、全独立客室に薪ストーブのプライベートサウナ（セルフロウリュ可）があり、隣の水は水風呂ではなく源泉の露天風呂で、それを水風呂としても使える二役の造りです。</p>
<h2>軽井沢: 全室サウナ付きと、ホテルスイート型の3軒</h2>
<p><a href="../hotel/essence-karuizawa.html">ESSENCE KARUIZAWA</a>は全12室がプライベートサウナ付きで、comfort suite（66㎡）・essence suite（84㎡）はいずれもサウナ＋テラス完備です。<a href="../hotel/glamday-kawanone.html">GLAMDAY 川ノ音</a>は全室のバスルームにサウナがあり、隣のテラスへそのまま外気浴に移れます。<a href="../hotel/glamday-yamanofumoto.html">GLAMDAY 山ノ麓</a>は客室設備にプライベートサウナと外気浴スペースが並ぶホテルスイート型です。軽井沢の3軒は「部屋の中で熱→水→休が完結する」造りで、Earthboatの屋外型とは過ごし方が変わります。</p>
<h2>長野市: SAUNA VILLA 然は24時間入れる客室サウナ</h2>
<p><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>は、サウナがあるのがスイートとジュニアスイートです。HARVIA製の客室サウナはセルフロウリュができ、水風呂と外気浴デッキまで部屋の設備として揃い、24時間いつでも入れます。長野市街地側で客室サウナ付きを探すなら、現状はここが受け皿です。</p>
<h2>選び方: 熱源と「水の正体」で分かれる</h2>
<ul class="check">
<li>薪サウナはEarthboatの6拠点だけ。火の熱で入りたい人は拠点の場所で選ぶことになります。</li>
<li>水風呂の代わりに源泉露天風呂が隣にあるのは上田温泉拠点だけ。水の冷たさにこだわる人は白馬拠点の樽の水風呂が基準です。</li>
<li>全室・全棟が対象なのはESSENCE KARUIZAWA（全12室）とSUI HAKUBA（全3棟）。SAUNA VILLA 然はスイート系のみです。</li>
<li>グループ利用は黒姫の2棟セット（最大6名）が唯一の形。野尻湖は食事付きにできる拠点です。</li>
</ul>
<p>長野県内の一覧は<a href="../area/chubu/nagano.html">長野県の宿一覧</a>、中部全体は<a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a>へ。カップル・夫婦向けの絞り込みは<a href="couples-sauna-rooms.html">カップル・夫婦で入れる客室サウナ</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">長野で客室サウナ付きの宿を選ぶ — Earthboat6拠点、軽井沢3軒、白馬・長野市</a></h3><p>エリア深掘り。長野県内の掲載11軒を、北信・軽井沢・白馬で分けて比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/izu-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
