#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kitchen-sauna-rooms'
TITLE='キッチンのあるサウナ付きの宿14軒｜自炊して、入って、また食べる'
DESC='キッチン設備を公式確認できたサウナ付きの宿14軒。夕食を作る前にサウナを温め、食後にもう一度入る。連泊・大人数・子連れで効いてくる「自炊できる」条件で選びました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"キッチンのあるサウナ付きの宿14軒 — 自炊して、入って、また食べる","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"キッチンのあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ キッチンのあるサウナ付きの宿</p>
<h1>キッチンのあるサウナ付きの宿14軒 — 自炊して、入って、また食べる</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、各施設ページでキッチン設備を公式確認できた宿だけです（2026年12月7日確認）。調理器具・調味料の範囲は施設ごとに違うため、細部は各施設ページと公式サイトで確認してください。</p>
<p class="lead">チェックインしたら、まず地元のスーパーで買った食材を冷蔵庫に入れて、サウナの電源を入れる。温まるまでの間に夕食の下ごしらえをして、一度入ってから火にかける。食べて、片付けて、夜にもう一度入る。外食の予約時間に縛られない夜は、キッチンのある宿でしか作れません。掲載265軒のうち、キッチンを確認できた14軒を、使い方の違いで並べました。</p>
<h2>棟の中で全部終わる — 一棟貸し・ヴィラ型</h2>
<p><a href="../hotel/annex-umine.html">別館うみね</a>（大分・別府 鉄輪温泉）は全23棟の完全独立型ヴィラで、源泉かけ流しの温泉、ウッドデッキ、プライベートガーデン、キッチンが棟ごとに付きます。買い出しさえ済ませれば、夕食も朝食も棟の中で完結します。</p>
<p><a href="../hotel/arkwood-terrace-zao.html">アークウッドテラス</a>（宮城・蔵王 遠刈田温泉）はキッチン（IH）と洗濯乾燥機まで備えた棟貸し。専用の水風呂はなく、冷まし方は天然温泉の内風呂と大型ウッドデッキの外気浴が中心です。連泊して自炊する作りが最初から入っています。</p>
<p><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>（香川・高松 庵治）は1階がリビング・ダイニング・キッチンと屋外BBQスペース、2階に寝室・浴室という一棟貸し。砂浜まで徒歩1分で、サウナの後の冷まし方はテラスの海風と目の前の海です。近くのスーパーまで車で約6分と、買い出しの距離も現実的です。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松 庵治）も砂浜まで徒歩30秒〜1分。キッチンとドラム式洗濯乾燥機、BBQセットと焚き火（手ぶら可の案内）があり、冷まし先は屋外プールです。無人運営で荷物の事前受取はできないので、食材は到着後に揃える前提で。</p>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎）は標高約500mのぶどう畑の丘にある一棟貸し。キッチン設備は一通り揃い、夕食は1人5,500円のオプションも選べます。サウナはHarvia Cilindro、水風呂はタイル張りで、暖かい季節は約15℃、冬は山の水道水そのままの冷たさです。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海）は92㎡・3DK、1953年築の建物を改修した一棟貸しで、キッチンはガス。駅から徒歩約10分なので、車がなくても買い出しが成立します。水風呂はサウナ室の隣の陶器製の浴槽、夕方からは熱海温泉を引いた露天風呂も貸切で使えます。</p>
<h2>淡路島 — BBQとキッチンがセットの棟</h2>
<p><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（兵庫・淡路市岩屋）はバレルサウナ、水風呂、屋根付きBBQスペース、キッチンの組み合わせ。雨でも焼ける屋根付きBBQは、天気が読みにくい季節の保険になります。</p>
<p><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>（兵庫・淡路市）は海岸が目の前の一棟貸し（中庭にバレルサウナ）で、BBQ設備とキッチンを備えます。スタッフ常駐なしで、到着時に鍵渡しと説明を受ける形です。</p>
<p><a href="../hotel/scene88-awaji.html">SCENE88</a>（兵庫・淡路市佐野）は食材の持ち込み自由で、キッチン設備と雨の日も使える屋外ウッドデッキがあります。専用の水風呂はなく、プライベートプールを水風呂代わりに使う案内です。</p>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫・洲本市由良）はキッチンとランドリールームまで揃った棟で、室内ジャグジーとアウトドアリビング付き。洗濯まで回せるので、連泊の2日目の夜も同じペースで入れます。</p>
<p><a href="../hotel/taniike-so.html">TANIIKE SO -谷池荘-</a>（兵庫・南あわじ）はアイランドキッチン（IHコンロ・冷蔵庫）に、ヴィラでは珍しいキッズルーム付き。テラスでBBQができ、冷ます手段はプールと屋外シャワーです。子連れで外食の時間を気にせず済ませたい組に向きます。</p>
<p><a href="../hotel/yudo-awaji.html">湯導-yudo-</a>（兵庫・南あわじ）は各棟にキッチンとBBQガーデン、専用の水風呂があり、サウナの後は各棟の露天風呂（人工ラドン温泉）へ。西淡三原ICから車で2分と、島内でも到着が早い立地です。</p>
<h2>街のホテルで自炊する — レジデンス型</h2>
<p><a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort &amp; Spa Residence</a>（大阪・南港）は全16室に専用サウナと水風呂、キッチンが付くレジデンス型。ホテルの部屋で、朝食だけ自分で作る、という使い方もできます。</p>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>はサウナ付きスイート（70㎡・68㎡）にキッチン付き。すすきの駅から徒歩約10分で、夜は外で食べて、朝だけ部屋で済ませる半自炊の滞在が組めます。水風呂は深さ90cmのものと冷水シャワーです。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>「キッチンあり」の中身は施設で差があります。コンロの種別（IH／ガス）、冷蔵庫の有無までは各施設ページに書きましたが、鍋・包丁・調味料の範囲は公式サイトで確認してください。</li>
<li>食材の買い出し距離は立地で決まります。車前提の棟が多いので、最寄りのスーパーまでの距離は施設ページの所在地欄で見てください。</li>
<li>BBQができる棟でも、炭や食材が含まれるかは別です。手ぶら可の案内があるのは Sunset SPA Resort AJI など一部だけです。</li>
<li>自炊できることと、サウナの形は別の話です。水風呂の有無や冷まし方は各施設ページのスペック欄で確かめてください。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">キッチンのあるサウナ付きの宿14軒 — 自炊して、入って、また食べる</a></h3><p>特集。キッチン設備を確認できた14軒だけを集めました。夕食を作る前にサウナを温め、食後にもう一度入る。連泊・大人数・子連れで効いてくる「自炊できる」条件で選んでいます。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/large-group-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
