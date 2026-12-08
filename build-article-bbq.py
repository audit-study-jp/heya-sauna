#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='bbq-sauna-rooms'
TITLE='BBQができるサウナ付きの宿16軒｜焼いて、入って、また焼く'
DESC='BBQ設備・食材プラン・機材レンタルを各施設ページで確認できたサウナ付きの宿16軒。食材を持ち込む棟、淡路牛のケータリングがある棟、機材だけ借りる棟まで、夕食の作り方の違いで選びました。BBQ禁止の宿は載せていません。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"BBQができるサウナ付きの宿16軒 — 焼いて、入って、また焼く","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"BBQができるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ BBQができるサウナ付きの宿</p>
<h1>BBQができるサウナ付きの宿16軒 — 焼いて、入って、また焼く</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象の棟・客室でBBQ設備、食材プラン、機材レンタルのいずれかを各施設ページで確認できた宿だけです（2026年12月7日確認）。食材の有無、火器の持ち込み可否、利用時間は施設ごとに違います。敷地内でBBQが禁止されている宿は、設備の有無にかかわらず載せていません。</p>
<p class="lead">夕方、炭に火を入れる前に一度サウナへ入る。焼き上がる頃には体が温まっていて、食べてから夜にもう一度入る。外食の予約に合わせる夜ではなく、火と熱のペースで進む夜は、BBQができる一棟貸しでしか作れません。掲載265軒のうちBBQを確認できた16軒を、夕食の作り方で並べました。</p>
<h2>淡路島 — 食材を持ち込むか、淡路牛を頼むか</h2>
<p><a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（兵庫・洲本 厚浜）は、夕食を淡路牛のBBQ食材ケータリングか淡路牛のすき焼きセットから選べる棟です。買い出しをしなくても淡路牛で夕食が組めます。BARとプールは到着日の11時から翌11時まで使えるため、夕食前の早い時間からサウナとプールに入れます。</p>
<p><a href="../hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a>（兵庫・南あわじ）は全3棟にキッチンとBBQガーデンがある。淡路牛などのBBQ食材プランも用意されているので、持ち込む量は減らせる。24時間使えるバレルサウナと人工ラドン温泉の露天風呂が各棟に付くため、焼き終わったあとの夜の一汗も、棟の中でそのまま決められます。</p>
<p><a href="../hotel/scene88-awaji.html">SCENE88</a>（兵庫・淡路市佐野）は食材の持ち込みが自由で、雨の日も使える屋外ウッドデッキにBBQスペースがあります。中庭にはプライベートプールと屋外温水ジャグジーがあり、バレルサウナは24時間使えます。天気に左右されず夕食を外で作れることが、この棟の選びどころです。</p>
<p><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（兵庫・淡路市岩屋）は屋根付きのBBQスペースが棟に付く。ヒノキのバレルサウナ、専用の水風呂、ジャグジー付きプールがあり、風呂には岩屋温泉が配湯される。明石海峡大橋を正面に見ながら焼いて、入って、湯に浸かる——その流れが敷地の中で完結します。</p>
<p><a href="../hotel/j-island-awaji.html">ジェイアイランド</a>（兵庫・淡路市岩屋）のBBQは冷暖房付きのグラスガーデンで、プロ仕様のガスグリルを使います。深さ1.1mの屋外大型プールと国産ヒノキのバレルサウナ、ジャグジーが庭に揃います。専用の水風呂は公式に出ていないため、サウナのあとはプールへ入る流れの棟です。</p>
<p><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>（兵庫・淡路市殿内）は海岸の目の前の一棟貸しで、広いバルコニーの屋外テーブルスペースでBBQができます。キッチンはありますが食事の提供はないため、食材は事前に用意する前提です。中庭のバレルサウナと合わせて、海を見ながら夕食を作る棟として選んでください。</p>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路市郡家）は、BBQとイタリアンのディナーコースがプラン予約制です。全プランにバスケットスタイルの朝食が付きます。自分で焼くか、コースに任せるかを予約の段階で決める棟です。</p>
<p><a href="../hotel/taniike-so.html">谷池荘 TANIIKE SO</a>（兵庫・南あわじ）はテラスのBBQで備え付けのガスグリルのみ使用でき、火器類の持ち込みは禁止、食材の提供もありません。ルールがはっきりしている分、買い出しを済ませてから向かう必要があります。キッズルームとアイランドキッチンがある4ベッドルームの棟です。</p>
<p><a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（兵庫・淡路市楠本）は冷暖房完備のオールグラステラスにガス式BBQコンロが2台あります。サウナが付くのは寝室3室のうちRoom101だけなので、サウナを使う人は客室の割り当てまで予約時に確認してください。</p>
<p><a href="../hotel/villa-luar-awaji.html">Villa LUAR</a>（兵庫・南あわじ 福良）は福良湾を見下ろす高台の1日1組の一棟貸しで、BBQ設備とカラオケルーム、プライベートプールがあります。併設の民宿「瀬登」では夏は鱧、冬はふぐなど淡路島の食材の食事が案内されています。専用の水風呂は確認できていないため、冷まし先はプールが中心です。</p>
<h2>瀬戸内・四国地方 — セットで借りるか、プランで付けるか</h2>
<p><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>（香川・高松 庵治）は1階に屋外BBQスペースがあり、BBQセットが2セット用意されています。2階に寝室・浴室・サウナがあり、砂浜まで徒歩1分です。サウナは2階の海側にあり、熱くなったらテラスに出て海風で冷ますのがこの棟の過ごし方。ドッグラン付きで小型・中型犬2頭まで同伴できますが、宿泊前日までにワクチン証明書の提出が必要です。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松 庵治）はBBQセットと焚き火が手ぶらで使える案内がある棟です。瀬戸内海を望むジャグジー付き浴室と薪ストーブがあり、砂浜まで徒歩30秒から1分です。冷まし先は屋外プールで、専用の水風呂とは扱いません。</p>
<p><a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>（香川・さぬき）はセルフクッキング型のヴィラで、BBQ付き・すき焼き付きなどの食事付きプランが掲載されています。ヴィラから海まで3秒という大串半島の立地で、夕食をプランに含めるかどうかで買い出しの量が変わります。</p>
<p><a href="../hotel/rosh-nankoku.html">ROSH</a>（高知・南国）はBBQ機材レンタルが3,000円です。機材だけを借りて食材は自分で用意する形で、布団セットの追加も1セット3,000円と料金が明記されています。高知龍馬空港から車で約5分のため、到着日に買い出しをしてから入る動きが組みやすい立地です。</p>
<h2>山と南の島 — 設備で焼く2軒</h2>
<p><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>（山梨・北杜）は屋外BBQ設備と大画面シアター、ドラム式洗濯機を備えた棟です。サウナに隣接するのは展望バスで、専用の水風呂は確認できていません。焼いて、映画を見て、湯に浸かる夜の作り方ができる棟として選んでください。</p>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（沖縄・今帰仁）は電気式のBBQグリルがあり、焚き火もできます。ただし林野火災警報・注意報の発令時は焚き火は禁止です。最大12名の平屋3LDKで、ととのい用チェアと外気浴スペースが公式に案内されています。推奨は6名とされているため、大人数のときは寝室の割り当てを先に決めてください。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>食材が含まれるかどうかは施設で大きく違います。ケータリングや食材プランがあるのはCORAL RESORT atsuhama、湯導-yudo-、KAMOME SLOW HOTEL POOL HOUSE、SAND BEIGEなど一部だけで、MARINE BASE AWAJIと谷池荘は食材の提供がありません。</li>
<li>火器の持ち込みが禁止されている宿があります。谷池荘は備え付けのガスグリルのみ使用可です。炭やコンロを持ち込む前に、各施設ページの注意点を確認してください。</li>
<li>BBQができる場所でも、サウナの形は棟ごとに違います。水風呂の有無は各施設ページで別に確認してください。自炊の道具まで見たい人は<a href="kitchen-sauna-rooms.html">キッチンの特集</a>へ、大人数で泊まりたい人は<a href="large-group-sauna-rooms.html">大人数の特集</a>へ。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">BBQができるサウナ付きの宿16軒 — 焼いて、入って、また焼く</a></h3><p>特集。BBQ設備・食材プラン・機材レンタルを確認できた16軒だけを集めました。食材を持ち込む棟、淡路牛のケータリングがある棟、機材だけ借りる棟まで、夕食の作り方の違いで選んでいます。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/jacuzzi-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
