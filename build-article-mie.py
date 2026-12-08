#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='mie-sauna-rooms'
TITLE='三重で客室サウナ付きの宿を選ぶ｜志摩2軒・鳥羽1軒'
DESC='三重県内の客室サウナ掲載3軒（志摩のCOVA KAKUDA、鳥羽・相差の旅館大田家、志摩のOthers アザーズ伊勢志摩）を公式確認できた事実だけで比べます。チラー付きコールドバスのある入り江のヴィラ、サウナ付き客室を7室そろえた老舗旅館、24時間使える棟専用サウナとプールのヴィラ。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"三重で客室サウナ付きの宿を選ぶ — 志摩2軒・鳥羽1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"三重で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 三重で客室サウナ付きの宿を選ぶ</p>
<h1>三重で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。中部地方全体の全軒は<a href="../area/chubu.html">中部地方の宿一覧</a>にあります。</p>
<p class="lead">三重県内で客室サウナを確認できた掲載は<strong>3軒</strong>で、すべて伊勢志摩に集まっています。入り江を望むヴィラ、鳥羽の老舗旅館、プール付きの一棟ヴィラと、半島の南側で泊まり方の形がそろいました。3軒を「水の冷やし方」と「滞在の形」で書き分けます。</p>
<h2>志摩・片田の入り江で: チラー付きコールドバスのあるヴィラ</h2>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（志摩市志摩町片田、伊勢志摩国立公園内）は、真珠養殖場の跡地に建つヴィラです。客室サウナがあるのはHAMAAGE（106㎡）とMIHARASHI（85㎡）の2棟で、どちらも電気式ストーブのプライベートサウナでセルフロウリュができます。熱のあとはチラー付きのコールドバスへ。MIHARASHIは16℃と温度まで公式に出ていて、HAMAAGEは海に面したウッドデッキ、MIHARASHIは17㎡のテラスで外気浴まで続きます。夕方、入り江の光が落ちる時間にロウリュして、デッキで海風に当たる流れがこの宿の絵です。先に書いておくと、客室サウナの明記があるのはこの2棟だけです。他の棟（OKI・TAKA）には明記がなく、施設には共用の薪ストーブサウナが別にあります。</p>
<h2>鳥羽・相差で: サウナ付き客室を7室そろえた旅館</h2>
<p><a href="../hotel/ohtaya-toba.html">旅館大田家 HEALING STAY</a>（鳥羽市相差町）は、海女と石神さんで知られる相差の老舗旅館です。プライベートサウナ付き客室が7室あり、フィンランド式でセルフロウリュもできます。1室だけの試験導入ではなく7室展開というところに、この旅館の本気度が出ています。価格は1泊2食24,500円／人〜と公式に出ているので、予算を立ててから検討できる。相差の海の幸の夕食を食べて、部屋に戻って自分のタイミングで蒸気を立てる。旅館の夕食と客室サウナが同じ滞在に収まる形です。ただし水風呂と外気浴の公式明記は確認できていません。水の設備で選びたい人は、ここは合わないかもしれません。</p>
<h2>志摩で一棟借りるなら: 24時間使える棟専用サウナとプール</h2>
<p><a href="../hotel/others-iseshima.html">Others アザーズ伊勢志摩</a>（志摩市）は、ヴィラ棟に専用のプライベートサウナが付く一棟貸しです。利用は24時間可で、定員は10名。チェックイン直後でも深夜でも、棟のサウナを自分の時間で使えます。水風呂の独立槽はなく、熱のあとはプールでクールダウンする設計です。志摩の温暖な気候ならプールの冷たさで足りる場面も多く、水温の数字にこだわらないグループにはこの割り切りが合います。ロウリュの公式明記は確認できていないため「確認中」としています。なお、この宿のagoda予約リンクは準備中です。予約は公式サイトで対象のヴィラ棟を確認してください。</p>
<h2>選び方: 水の温度か、旅館の夕食か、棟の自由か</h2>
<ul class="check">
<li>チラーの効いた水風呂まで部屋でそろえたいならCOVA KAKUDA。対象はHAMAAGE・MIHARASHIの2棟だけです。</li>
<li>1泊2食の旅館滞在に客室サウナを足したいなら大田家。価格は24,500円／人〜（公式）。水風呂・外気浴は未確認です。</li>
<li>大人数で24時間サウナを使いたいならOthers アザーズ伊勢志摩。水風呂ではなくプールで冷やす形です。</li>
<li>伊勢神宮への参拝と組み合わせるなら、3軒とも志摩半島側なので、参拝は行きか帰りに寄る行程が組みやすい立地です。</li>
</ul>
<p>三重県内の一覧は<a href="../area/chubu/mie.html">三重県の宿一覧</a>、中部地方全体は<a href="../area/chubu.html">中部地方の客室サウナ付きホテル一覧</a>へ。近県は<a href="aichi-sauna-rooms.html">愛知で客室サウナ付きの宿を選ぶ</a>、<a href="gifu-sauna-rooms.html">岐阜で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">三重で客室サウナ付きの宿を選ぶ — 志摩2軒・鳥羽1軒</a></h3><p>エリア深掘り。三重県内の掲載3軒を比べました。チラー付きコールドバスのある入り江のヴィラCOVA KAKUDA、サウナ付き客室7室の旅館大田家、24時間使える棟専用サウナとプールのOthers アザーズ伊勢志摩です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/ehime-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
