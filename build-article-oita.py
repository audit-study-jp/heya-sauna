#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='oita-sauna-rooms'
TITLE='大分で客室サウナ付きの宿を選ぶ｜別府の全棟・全室型、由布院の全棟スイート、日田の16.5℃'
DESC='大分県内の客室サウナ掲載4軒（別府鉄輪の別館うみね、別府扇山の春燈庵、由布院の月洸樹、日田のYorozuya）を、公式確認できた事実だけで温泉地ごとに比べます。全棟・全室に付く2軒と、水風呂16.5℃・かぼすアロマロウリュの日田、未確認の項目もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"大分で客室サウナ付きの宿を選ぶ — 別府の全棟・全室型、由布院の全棟スイート、日田の16.5℃","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"大分で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>大分で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。九州地方全体のまとめは<a href="../area/kyushu.html">九州地方の客室サウナ付きホテル一覧</a>にもあります。</p>
<p class="lead">大分県内で客室サウナを確認できた掲載は<strong>4軒</strong>で、別府に2軒、由布院と日田に1軒ずつです。別府の2軒はどちらも「選んだ部屋にサウナが付いていない」という外れがない形で、鉄輪は全23棟、扇山は全14室に付きます。由布院は全5棟のスイートヴィラ、日田は水風呂の温度まで数字で読める旅館です。温泉地ごとに性格が違うので、まず行き先の温泉地から決めるのが早い4軒です。</p>
<h2>別府・鉄輪: 全23棟に低温サウナと水風呂</h2>
<p><a href="../hotel/annex-umine.html">別館うみね</a>は2025年9月開業で、全23棟が完全独立型ヴィラです。全棟に露天風呂、内湯、低温サウナ、水風呂、ウッドデッキ、プライベートガーデン、キッチンが付き、源泉かけ流し温泉付きのオールインクルーシブ形式です。湯けむりの立つ鉄輪で、棟の外に出ずに熱と水と湯を行き来できます。注意点はサウナの仕様で、最高70℃前後の低温サウナで中学生以上が対象です。高温で一気に汗をかくタイプではないので、そこを承知で選んでください。ロウリュ可は公式予約導線のプラン説明での確認です。</p>
<h2>別府・扇山: 全14室が離れ、天然水の水風呂</h2>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>は別府・扇山の全14室が離れで、全室にプライベートサウナ、天然水の水風呂、源泉かけ流し温泉が備わります。中庭付きの9室にはととのい椅子もあります。うみねとの違いは水風呂が天然水であることと、サウナが低温型ではないプライベートサウナであることです。ただし、ととのい椅子は全室ではなく中庭付きの9室だけです。椅子で外気浴まで部屋側で完結させたい場合は、中庭付きの部屋を選んでください。ロウリュは確認中としています。</p>
<h2>由布院: 全5棟のオールスイートヴィラ</h2>
<p><a href="../hotel/gekkoju-yufuin.html">月洸樹 由布院</a>は全5棟のオールスイートヴィラで、全棟に室内サウナがあります。棟の一つ「琥珀」は半露天の石風呂で外気浴も可能です。室内サウナなので天候を気にせず入れる一方、水風呂とロウリュは公式の明記が取れていないため確認中のままにしています。由布院で静かに過ごす滞在が主役で、水風呂の冷たさにこだわる場合は、予約前に公式サイトで確認してください。</p>
<h2>日田: 水風呂16.5℃、かぼすアロマのロウリュ</h2>
<p><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita</a>は全8室がサウナスイートの旅館です。水風呂はチラーで16.5℃、ロウリュは大分のかぼすアロマ、サウナはHarvia製、外気浴はサンルームと、仕様が数字と固有名詞で読めます。着いた夜に部屋のサウナで汗をかき、16.5℃の水で締めて、サンルームで休む流れが予約前に具体的に描けるのが、この旅館の分かりやすさです。4軒の中で仕様の具体性はここが際立っています。</p>
<h2>選び方: 温泉地を先に決め、仕様の違いで絞る</h2>
<ul class="check">
<li>別府で棟ごとの独立感とオールインクルーシブなら鉄輪のうみね。ただしサウナは最高70℃前後の低温型です。</li>
<li>別府で天然水の水風呂と源泉かけ流しを部屋で行き来したいなら扇山の春燈庵。ととのい椅子は中庭付き9室だけです。</li>
<li>由布院の静けさが主役なら月洸樹。水風呂・ロウリュは未確認なので、重視する場合は公式で確認してください。</li>
<li>水温や香りまで決めて入りたいなら日田のYorozuya。16.5℃・かぼすアロマ・Harvia製と仕様が明示されています。</li>
<li>4軒とも全棟・全室・全室スイート型で、客室タイプを間違えてサウナなしになる心配が小さい構成です。</li>
</ul>
<p>大分県内の一覧は<a href="../area/kyushu/oita.html">大分県の宿一覧</a>、九州地方全体は<a href="../area/kyushu.html">九州地方の客室サウナ付きホテル一覧</a>へ。県をまたぐまとめは<a href="kyushu-okinawa-sauna-rooms.html">九州地方・沖縄で客室サウナ付きの宿を選ぶ</a>と<a href="fukuoka-sauna-rooms.html">福岡で客室サウナ付きの宿を選ぶ</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">大分で客室サウナ付きの宿を選ぶ — 別府の全棟・全室型、由布院の全棟スイート、日田の16.5℃</a></h3><p>エリア深掘り。大分県内の掲載4軒を別府2軒・由布院・日田に分けて比べました。低温サウナや中庭付きだけの椅子など、条件の違いもそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/hiroshima-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
