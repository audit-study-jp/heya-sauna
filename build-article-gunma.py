#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='gunma-sauna-rooms'
TITLE='群馬で客室サウナ付きの宿を選ぶ｜草津温泉の2軒、みなかみのゲレンデとデッキ、北軽井沢の高原ヴィラ'
DESC='群馬県内の客室サウナ掲載7軒（草津温泉の草津ナウリゾートホテルとRakuten STAY VILLA 草津温泉、みなかみのCOCO VILLA みなかみとEarthboat2拠点、北軽井沢のCOCO VILLA 北軽井沢01とEarthboat Kitakaruizawa）を、公式確認できた事実だけで町ごとに分けて比べます。水風呂の冬季制限やサウナなしタイプの注意もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"群馬で客室サウナ付きの宿を選ぶ — 草津温泉の2軒、みなかみのゲレンデとデッキ、北軽井沢の高原ヴィラ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"群馬で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>群馬で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。関東地方全体のまとめは<a href="../area/kanto.html">関東地方の客室サウナ付きホテル一覧</a>にもあります。</p>
<p class="lead">群馬県内で客室サウナを確認できた掲載は<strong>7軒</strong>で、行き先は3つの町に集まっています。草津温泉はホテルの客室とヴィラ型の2軒、みなかみはデッキに水風呂が並ぶ一棟貸しと、ゲレンデの中に立つEarthboatの2拠点、北軽井沢は最大10名の一棟貸しと、池を囲むEarthboatです。温泉街で湯と組み合わせるのか、標高のある山の空気で外気浴をするのかで、選ぶ町が決まります。</p>
<h2>草津温泉: バルコニーのバレルサウナと、タイプで分かれるヴィラ</h2>
<p><a href="../hotel/kusatsu-now.html">草津ナウリゾートホテル</a>でサウナが付くのは「バレルサウナ＆露天風呂付」の3タイプ計4室だけです。専用バルコニーにバレルサウナと水風呂があり、源泉掛け流しの露天風呂まで同じバルコニー側に揃うので、湯畑を歩いた夜も、部屋着のまま熱→水→標高1,200mの外気浴までをバルコニーで終えられます。全138室中の4室なので、客室タイプ名で取るのが前提です。もう1軒の<a href="../hotel/rakuten-villa-kusatsu.html">Rakuten STAY VILLA 草津温泉</a>は一棟型で、サウナがあるのはA〜Dタイプ（客室専用の高温サウナ・セルフロウリュ可、定員6〜12名）。Eタイプにはサウナがないことと、価格がC・Dタイプ50,000円〜／B 75,000円〜／A 125,000円〜と運営発表に出ていることを先に押さえてください。水風呂の公式明記は確認できていないため、当サイトでは確認中としています。</p>
<h2>みなかみ: デッキで熱→水→湯が完結する一棟と、ゲレンデのEarthboat2拠点</h2>
<p><a href="../hotel/coco-villa-minakami.html">COCO VILLA みなかみ</a>は最大10名の一棟貸しで、室内のHARVIA製電気サウナはセルフロウリュ可、デッキには水風呂と露天風呂が並びます。熱から水、温かい湯までがデッキの数歩で終わる動線です。ただし水風呂は冬季利用不可と公式に出ているので、冬に水風呂を目的にする場合は季節をずらすか、次の一棟を見てください。Earthboatの拠点は町内に2つ。<a href="../hotel/earthboat-minakami-fujiwara.html">Earthboat Minakami Fujiwara</a>はゲレンデ中腹の客室（定員3名）に薪サウナと温泉露天風呂と水風呂が揃い、<a href="../hotel/earthboat-minakami-hodaigi.html">Earthboat Minakami Hodaigi</a>は宝台樹スキー場の標高1,000m超のゲレンデに立つ客室（定員3名）で、薪サウナと水風呂、見渡す山並みが外気浴の景色になります。宝台樹は運営発表で44,000円〜（2名利用時）と出ています。湯が欲しいなら藤原、開けた景色と標高なら宝台樹、という分け方です。どちらの拠点もロウリュ可否の公式明記は確認中です。</p>
<h2>北軽井沢: チラー付き水風呂の一棟貸しと、熱源で部屋を選べるEarthboat</h2>
<p><a href="../hotel/coco-villa-kitakaruizawa.html">COCO VILLA 北軽井沢01</a>は最大10名の一棟貸しで、室内サウナはHARVIA製、水風呂はチラー付きで温度管理ができます。高原でも水の冷たさが一定というのがこの棟の強みです。ただし水風呂は、公式の明記どおり冬季（11〜3月）は使えません。<a href="../hotel/earthboat-kitakaruizawa.html">Earthboat Kitakaruizawa</a>は池を囲む敷地に客室スタイルが4つあり（定員2〜4名）、薪サウナのHutと電気サウナのNomad／Nomad Deckが選べます。水風呂とインフィニティチェアがあり、露天風呂は一部客室が温泉です。火の世話を楽しみたい夜か、スイッチひとつで熱へ入りたい夜かで部屋が変わります。Earthboat全体の拠点の違いは<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>にもまとめています。</p>
<h2>選び方: 町で分け、季節とタイプ名を確認する</h2>
<ul class="check">
<li>温泉街の滞在が主役なら草津の2軒。ホテルの4室をタイプ名で取るか、ヴィラのA〜Dタイプで人数に合わせるかです。</li>
<li>冬に水風呂を使いたいなら、COCO VILLAの2棟（北軽井沢・みなかみ）は冬季不可が公式明記です。Earthboatの拠点側で組み立ててください。</li>
<li>みなかみのEarthboatは、温泉露天風呂のある藤原と、標高と眺望の宝台樹。同じ薪サウナでも夜の過ごし方が違います。</li>
<li>大人数で1棟を丸ごと使うならCOCO VILLAの2棟（各最大10名）か、草津のRakuten STAY VILLA（定員6〜12名）です。</li>
</ul>
<p>群馬県内の一覧は<a href="../area/kanto/gunma.html">群馬県の宿一覧</a>、関東地方全体は<a href="../area/kanto.html">関東地方の客室サウナ付きホテル一覧</a>へ。雪の季節の使い方は<a href="winter-sauna-rooms.html">冬の客室サウナの楽しみ方</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">群馬で客室サウナ付きの宿を選ぶ — 草津温泉の2軒、みなかみのゲレンデとデッキ、北軽井沢の高原ヴィラ</a></h3><p>エリア深掘り。群馬県内の掲載7軒を、草津温泉・みなかみ・北軽井沢の3つの町に分けて比べました。水風呂の冬季制限と、サウナなしタイプの注意もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/niigata-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
