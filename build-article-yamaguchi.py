#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='yamaguchi-sauna-rooms'
TITLE='山口で客室サウナ付きの宿を選ぶ｜下関・萩・長門湯本の3軒'
DESC='山口県内のサウナ掲載3軒（下関のバレルサウナ付きグランピング3棟、萩の一棟貸しはぎうみ、長門湯本温泉・大谷山荘のサウナ付きスイート）を、公式確認できた事実だけで比べます。海峡・城下町・温泉街で借り方が違う3軒の選び方です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"山口で客室サウナ付きの宿を選ぶ — 下関・萩・長門湯本の3軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"山口で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 山口で客室サウナ付きの宿を選ぶ</p>
<h1>山口で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中国地方全体の全軒は<a href="../area/chugoku.html">中国地方の宿一覧</a>にあります。</p>
<p class="lead">山口県内の掲載は<strong>3軒</strong>で、下関・萩・長門湯本に1軒ずつあります。関門海峡に近いグランピングのドーム、萩の城下町の一棟貸し、温泉街の老舗旅館のスイート。県を西から東へ横切る並びで、サウナの置かれ方も、泊まり方も、まるで違います。確認できていない項目は、そのまま書きます。</p>
<h2>下関で: 全10棟のうち3棟だけに、バレルサウナと水風呂</h2>
<p><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（下関市前田町）は、グランピング型の宿です。サウナが付くのは全10棟のうち3棟だけで、その3棟にはプライベートバレルサウナに加えて水風呂と「ととのいチェア」まで備え付けだと公式に明記されています。夕方の光の中でドームの扉を開け、熱に入って、水に浸かって、チェアに沈む——その流れが棟の中で完結します。定員は5〜10名、料金は運営の公式予約サイトで素泊まり16,800円から（1名あたり・税込・4名で1棟利用時）。予約のときは、必ずサウナ付きの3棟を選んでください。セルフロウリュの可否は公式で確認できていないので、その点は予約時に聞くのが確実です。</p>
<h2>萩で: 離れの浴室に、地元のヒノキで作ったサウナ</h2>
<p><a href="../hotel/hagiumi.html">渚の一棟貸しホテル はぎうみ</a>（萩市今魚店町）は、最大6名の一棟貸しです。公式予約ページに、離れの浴室と萩産ヒノキ製サウナが明記されています。母屋で過ごし、入るときだけ離れへ移る——泊まる場所と入る場所が分かれているのが、この宿の形です。城下町の史跡歩きのあと、夜の静かな時間にヒノキの香りの熱へ入る場面が浮かびます。水風呂・ロウリュ・外気浴の有無と料金は公式で確認できていないため、この記事では断定しません。予約前に公式予約ページで確かめてください。</p>
<h2>長門湯本で: 源泉の露天風呂とロウリュウサウナが揃うスイート</h2>
<p><a href="../hotel/otanisanso.html">大谷山荘</a>（長門市・長門湯本温泉）でサウナが付くのは「大谷山荘スイート」の2室だけです。約120㎡の部屋に、源泉かけ流しの露天風呂、ロウリュウサウナ（セルフロウリュ可）、水風呂、テラスが揃い、館内で唯一サウナ・露天風呂・水風呂を備えたスイートだと公式に明記されています。湯上がりの体でテラスに出て、川沿いの温泉街の空気に触れる——熱と水と休みが、部屋の外へ出ずにひと続きになります。定員は2〜4名、料金は公式客室比較表で99,000円から156,200円です。</p>
<h2>選び方: グループのグランピングか、城下町の一棟貸しか、温泉旅館のスイートか</h2>
<ul class="check">
<li>5名以上のグループで、水風呂とチェアまで揃った形で入りたいならグランドーム下関。対象は3棟のみ、ロウリュは未確認です。</li>
<li>萩の城下町歩きとセットで、棟ごと借りて静かに過ごしたいならはぎうみ。水風呂と料金は公式で未確認です。</li>
<li>温泉も含めて部屋の中で完結させたいなら大谷山荘スイート。対象は2室のみで、価格帯は県内3軒で最も上です。</li>
</ul>
<p>山口県内の一覧は<a href="../area/chugoku/yamaguchi.html">山口県の宿一覧</a>、中国地方全体は<a href="../area/chugoku.html">中国地方の宿一覧</a>へ。近県は<a href="hiroshima-sauna-rooms.html">広島で客室サウナ付きの宿を選ぶ</a>、<a href="shimane-sauna-rooms.html">島根で客室サウナ付きの宿を選ぶ</a>、<a href="okayama-sauna-rooms.html">岡山で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">山口で客室サウナ付きの宿を選ぶ — 下関・萩・長門湯本の3軒</a></h3><p>エリア深掘り。山口県内の掲載3軒を比べました。全10棟中3棟にバレルサウナ＋水風呂のグランドーム下関、萩の城下町の一棟貸しはぎうみ、長門湯本温泉・大谷山荘のサウナ付きスイートです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/toyama-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
