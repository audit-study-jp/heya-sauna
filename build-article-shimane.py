#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='shimane-sauna-rooms'
TITLE='島根で客室サウナ付きの宿を選ぶ｜松江3軒・出雲1軒・津和野1軒'
DESC='島根県内の客室サウナ掲載5軒（松江の皆美館スパ・スイート3室とFUMAI SAUNA&INN、大根島の古宿 なみ路、出雲のRakuten STAY 出雲、津和野の若槻「壱乃庵」）を公式確認できた事実だけで比べます。1888年創業の老舗の新しいスイート、全室遠赤外線の小さな宿、別予約の薪サウナ、最高65℃の低温サウナ、専有庭のある貸切棟。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"島根で客室サウナ付きの宿を選ぶ — 松江3軒・出雲1軒・津和野1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"島根で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>島根で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中国地方全体の全軒は<a href="../area/chugoku.html">中国地方の宿一覧</a>にあります。</p>
<p class="lead">島根県内で客室サウナを確認できた掲載は<strong>5軒</strong>。松江に3軒、出雲と津和野に1軒ずつです。松江の3軒だけでも、老舗旅館の新しいスイート、全室に遠赤外線サウナが付く小さな宿、宿泊とは別予約の薪サウナと、形がまったく違います。「島根でサウナ付きの部屋」とひとことで探すと混ざってしまう5軒を、泊まり方で書き分けます。</p>
<h2>松江の3軒: 老舗のスイート、全室サウナの小宿、別予約の薪サウナ</h2>
<p><a href="../hotel/minamikan-matsue.html">皆美館</a>（松江市・しんじ湖温泉）は1888年創業の旅館で、サウナが付くのは2024年7月に開いた露天風呂付客室「スパ・スイート」3室（207 爽々 約91㎡／208 滔々 約68.5㎡／209 悠々 約65㎡）だけです。公式に「セルフロウリュも楽しめる、プライベートサウナ付」と明記され、水風呂も備わります。夕食を終えて部屋に戻り、自分のタイミングでロウリュして、水風呂と露天風呂を行き来する。老舗の夕食と部屋の熱が同じ夜に収まる形です。料金は公式予約の表示例で「滔々」朝食付1名 ¥28,160〜（2026年12月5日確認）が出ています。</p>
<p><a href="../hotel/fumai-sauna-inn.html">FUMAI SAUNA&amp;INN</a>（松江市末次本町）は、全室に中低温・遠赤外線サウナが付く市街地の小規模宿です。「雪羽」「蘭室」の2室は浴槽を水風呂としても使えると公式に書かれており、専用の水風呂槽ではない代わりに、熱と水が部屋の中で完結します。しんじ湖温泉の皆美館が「温泉地の老舗」なら、こちらは「街に泊まって部屋で温まる」側の選択肢です。ロウリュと外気浴は公式で明記を確認できなかったため確認中とします。</p>
<p><a href="../hotel/namiji-notta.html">古宿 なみ路／サウナ Notta</a>（松江市八束町・大根島）は形が特殊で、先に正直に書きます。宿泊とサウナは別々に予約が必要と公式に明記された、一棟貸しの宿＋専用貸切薪サウナの組み合わせです。サウナ「Notta」はロウリュ可のフィンランド式で、料金は1名3,000円（公式）。中海の島・大根島で、薪の熱に入る滞在になります。両方の予約を揃える段取りだけ踏めば、サウナ付きの滞在が確実に組めます。水風呂・外気浴は確認中です。</p>
<h2>出雲の1軒: 最高65℃の低温サウナ、全室デッキ付き</h2>
<p><a href="../hotel/rakuten-stay-izumo.html">Rakuten STAY 出雲</a>（出雲市大社町）は全室にプライベートサウナが付くタイプで、公式によると最高65℃の低温サウナ、ロウリュは不可と明記されています。全室に外気浴デッキがあり、価格は運営発表で30,000円〜／室です。出雲大社への参拝を終えて宿に戻り、熱すぎない熱に長く入って、デッキで夜風に当たる。強い熱を求める人には向きませんが、その割り切りが公式に出ているので、合う・合わないを予約前に判断できます。水風呂は確認中とします。</p>
<h2>津和野の1軒: 専有庭のある貸切棟</h2>
<p><a href="../hotel/wakatsuki-tsuwano.html">若槻 津和野「壱乃庵」</a>（鹿足郡津和野町後田）の対象は貸切棟「離・壱乃庵」で、運営会社の発表によると建物内にプライベートサウナがあり、専有の庭が付きます。定員3名、価格は発表で43,000円〜／室です。城下町を歩いた夕方、棟に戻って熱に入り、冷えたら自分の庭で休む。確認したのは運営会社のプレスリリースのため、水風呂・ロウリュは確認中とします。</p>
<h2>選び方: 松江の夜か、出雲の参拝か、津和野の城下町か</h2>
<ul class="check">
<li>老舗旅館の夕食と、セルフロウリュできる部屋のサウナを両方ほしいなら皆美館。対象はスパ・スイート3室だけです。</li>
<li>松江市街に泊まって、全室サウナ付きの気軽さで選びたいならFUMAI SAUNA&amp;INN。水風呂として浴槽を使えるのは「雪羽」「蘭室」です。</li>
<li>薪サウナそのものを目的にするなら古宿 なみ路。ただし宿泊とサウナは別予約です。</li>
<li>熱さが苦手で、長くゆっくり入りたいならRakuten STAY 出雲。最高65℃・ロウリュ不可が公式の明記です。</li>
<li>城下町歩きと貸切棟の静けさを組み合わせたいなら若槻「壱乃庵」。専有庭付き、定員3名です。</li>
</ul>
<p>島根県内の一覧は<a href="../area/chugoku/shimane.html">島根県の宿一覧</a>、中国地方全体は<a href="../area/chugoku.html">中国地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="hiroshima-sauna-rooms.html">広島で客室サウナ付きの宿を選ぶ</a>、中国地方・四国地方をまとめた<a href="chugoku-shikoku-sauna-rooms.html">中国地方・四国地方で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">島根で客室サウナ付きの宿を選ぶ — 松江3軒・出雲1軒・津和野1軒</a></h3><p>エリア深掘り。島根県内の掲載5軒を比べました。2024年に開いたスパ・スイート3室にセルフロウリュ可のサウナが付く皆美館、全室遠赤外線サウナのFUMAI SAUNA&amp;INN、宿泊と別予約の薪サウナがある古宿 なみ路、最高65℃の低温サウナのRakuten STAY 出雲、専有庭のある貸切棟の若槻「壱乃庵」です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kagoshima-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
