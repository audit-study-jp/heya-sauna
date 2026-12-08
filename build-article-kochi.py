#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kochi-sauna-rooms'
TITLE='高知で客室サウナ付きの宿を選ぶ｜市街地のスイートと南国の古民家'
DESC='高知県内のサウナ掲載2軒（高知市の全33室中1室だけサウナ付きのhotel nansui Premium Sauna Suite、南国市の古民家を1日1組で貸し切るROSHの四国地方初アースバッグサウナ）を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"高知で客室サウナ付きの宿を選ぶ — 市街地のスイートと南国の古民家","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"高知で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 高知で客室サウナ付きの宿を選ぶ</p>
<h1>高知で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。四国地方全体の全軒は<a href="../area/shikoku.html">四国地方の宿一覧</a>にあります。</p>
<p class="lead">高知県内の掲載は<strong>2軒</strong>です。高知市街地のホテルで「全33室中1室だけ」サウナが付くスイートと、南国市の古民家の庭に立つ土のサウナ。ホテルのバスルームで入るのか、庭で入るのか——場所の作りが対照的な2軒です。</p>
<h2>高知市で: hotel nansuiのPremium Sauna Suiteは全33室中1室だけ</h2>
<p><a href="../hotel/hotel-nansui.html">hotel nansui</a>（高知市上町）は、坂本龍馬の生誕地に建つオールインクルーシブ型のホテルです。サウナが付くのは「Premium Sauna Suite」1室のみで、86㎡・定員2名。バスルームにサウナとリラックススペースを備えます。市街地を歩いて戻り、部屋のバスルームで熱に入って、そのままリラックススペースに横になる——移動は部屋の中で済みます。料金は75,000円〜／泊（1室2名・開業時発表）です。水風呂の有無とロウリュの可否は公式サイトで確認できていないので、必要な人は予約時に聞いてください。1室だけの客室タイプなので、日程が決まったら早めの確認が無難です。</p>
<h2>南国で: ROSHの庭に立つ、四国地方初のアースバッグサウナ</h2>
<p><a href="../hotel/rosh-nankoku.html">ROSH</a>（南国市）は、古民家を1日1組で貸し切る宿で、庭に土嚢を積んで作るアースバッグサウナが立っています。四国地方初と宿が案内する工法で、音楽を聴く・瞑想の部屋としても使えるとされています。高知龍馬空港から車で約5分、高知市中心部へも約22分。飛行機を降りて、夕方には庭のサウナに入れる距離です。定員は最大6名。ただし風呂はシャワーだけで浴槽はなく、サウナ利用時は水着の着用が必要（レンタルはないため持参）です。ロウリュの可否と水風呂の有無は掲載情報で確認できていません。なおROSHの掲載情報はAirbnbのホスト提供情報に基づくもので、公式サイトの静的料金は確認できていません。agodaの予約リンクも準備中です。</p>
<h2>選び方: 2人で市街地のスイートか、グループで古民家を借りるか</h2>
<ul class="check">
<li>2人で泊まり、部屋のバスルームでサウナまで完結させたいならhotel nansuiのPremium Sauna Suite。対象は全33室中1室のみです。</li>
<li>最大6名で古民家を借りて、庭の土のサウナを囲みたいならROSH。浴槽がないことと、水着の持参が条件です。</li>
<li>hotel nansuiの料金75,000円〜は開業時発表（1室2名）のものです。ROSHは公式の静的料金を確認できていません。どちらも日程を入れて予約画面で総額を見てください。</li>
</ul>
<p>高知県内の一覧は<a href="../area/shikoku/kochi.html">高知県の宿一覧</a>、四国地方全体は<a href="../area/shikoku.html">四国地方の宿一覧</a>へ。近県は<a href="tokushima-sauna-rooms.html">徳島で客室サウナ付きの宿を選ぶ</a>、<a href="ehime-sauna-rooms.html">愛媛で客室サウナ付きの宿を選ぶ</a>、<a href="kagawa-sauna-rooms.html">香川で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">高知で客室サウナ付きの宿を選ぶ — 市街地のスイートと南国の古民家</a></h3><p>エリア深掘り。高知県内の掲載2軒を比べました。全33室中1室だけサウナ付きのhotel nansui Premium Sauna Suiteと、南国市の古民家に四国地方初のアースバッグサウナがあるROSHです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/tokushima-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found (run tokushima first)'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
