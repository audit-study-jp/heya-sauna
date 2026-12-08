#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='ehime-sauna-rooms'
TITLE='愛媛で客室サウナ付きの宿を選ぶ｜松山2軒・東温1軒'
DESC='愛媛県内の客室サウナ掲載3軒（松山三越内のHOTEL LEPO CHAHAL、東道後のそらともり、東温市の近藤家別邸 Glamping KASUMI 花澄）を公式確認できた事実だけで比べます。全室ロウリュサウナの都市型ホテル、温泉露天風呂とサウナスイートの宿、薪サウナ小屋とドラム缶水風呂の貸切グランピング。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"愛媛で客室サウナ付きの宿を選ぶ — 松山2軒・東温1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"愛媛で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>愛媛で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。四国地方全体の全軒は<a href="../area/shikoku.html">四国地方の宿一覧</a>にあります。</p>
<p class="lead">愛媛県内で客室サウナを確認できた掲載は<strong>3軒</strong>。松山に2軒、東温市に1軒です。百貨店の中にある全室サウナ付きホテル、温泉郷のサウナスイート、山あいの貸切グランピングと、同じ県内でも泊まり方がまるで違います。3軒を「街で入るか、温泉郷で入るか、自然の中で入るか」で書き分けます。</p>
<h2>松山の街中で: 全室にロウリュサウナがあるホテル</h2>
<p><a href="../hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a>（松山市・松山三越内）は、3タイプ・11部屋の客室すべてにフィンランド式ロウリュウサウナが付くホテルです。客室は約54.2〜70.8㎡と都市型としては広く、定員は1〜4名。買い物や食事を終えて部屋に戻り、誰にも会わずに自分のペースでロウリュして、そのままベッドへ入る。移動も着替えもいらない、街のホテルならではの形です。先に書いておくと、専用水風呂の公式記載は確認できていません。水風呂が必須の人は次のそらともりを見てください。</p>
<h2>東道後温泉郷で: 温泉露天風呂とサウナスイート</h2>
<p><a href="../hotel/soratomori.html">東道後のそらともり</a>（松山市・東道後温泉郷）は、全30室に温泉露天風呂が付き、そのうちサウナが付くのはサウナスイート135「ARCH」（50㎡）・131「MERI」（42㎡）と、2室限定のスーペリアサウナ（28㎡）です。スイート側は水風呂と外気浴チェア、アロマ水、音響サウナまで揃い、熱→水→外気浴を部屋の前で回せます。スーペリアサウナはメトス監修でセルフロウリュができますが、冷やす設備は水風呂ではなく冷水シャワーです。タイプで水の形が違うので、予約のときにここだけは間違えないでください。</p>
<h2>東温の山あいで: 薪サウナ小屋とドラム缶の水風呂</h2>
<p><a href="../hotel/kasumi-hanazumi.html">近藤家別邸 Glamping KASUMI 花澄</a>（東温市河之内）は、全施設を1組だけで使う貸切グランピングです。ドームからウッドデッキを渡ると専用のサウナ小屋（薪サウナ）が直結し、水風呂はドラム缶、外気浴はデッキで。薪の熱で温まって、ドラム缶に全身を沈めて、デッキで山の空気を吸う流れが、敷地の中で完結します。料金は公式料金ページで通常日40,000円〜／泊（税抜、土曜・特日は60,000円〜）。サウナは事前予約制で、薪代1,000円／回が別途かかります。両テントあわせて最大4名までです。</p>
<h2>選び方: 街の便利さか、温泉郷の水か、山の貸切か</h2>
<ul class="check">
<li>松山市街に泊まって、全室サウナ付きの確実さで選びたいならHOTEL LEPO CHAHAL。ただし専用水風呂は未確認です。</li>
<li>水風呂まで部屋の前で揃えたいなら、そらともりのサウナスイート「ARCH」「MERI」。スーペリアサウナは冷水シャワーです。</li>
<li>温泉も部屋で済ませたいならそらともり。全30室に温泉露天風呂が付きます。</li>
<li>1組貸切で薪サウナを楽しみたいなら花澄。サウナは事前予約制、薪代1,000円／回が別途必要です。</li>
</ul>
<p>愛媛県内の一覧は<a href="../area/shikoku/ehime.html">愛媛県の宿一覧</a>、四国地方全体は<a href="../area/shikoku.html">四国地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="kagawa-sauna-rooms.html">香川で客室サウナ付きの宿を選ぶ</a>、四国地方をまとめた<a href="shikoku-sauna-rooms.html">四国地方で客室・貸切サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">愛媛で客室サウナ付きの宿を選ぶ — 松山2軒・東温1軒</a></h3><p>エリア深掘り。愛媛県内の掲載3軒を比べました。全室にフィンランド式ロウリュウサウナが付く松山三越内のHOTEL LEPO CHAHAL、サウナスイートと温泉露天風呂のある東道後のそらともり、薪サウナ小屋とドラム缶水風呂の貸切グランピング花澄です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kagoshima-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
