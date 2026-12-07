#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='terrace-gaiki-sauna-rooms'
TITLE='テラスで外気浴できるサウナ付きの宿29軒｜椅子と景色で選ぶ'
DESC='客室・棟に付いたテラスで外気浴できることを各施設ページで確認できた宿29軒。オホーツク海を望む知床、3階のととのいテラスの本部、189㎡のデッキの小豆島、リクライニングチェア2台の定山渓まで、テラスの広さ・椅子・景色が分かる宿から並べました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"テラスで外気浴できるサウナ付きの宿29軒 — 椅子と景色で選ぶ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"テラスで外気浴できる宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ テラスで外気浴できる宿</p>
<h1>テラスで外気浴できるサウナ付きの宿29軒 — 椅子と景色で選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、客室・棟に付いたテラスで外気浴できることを各施設ページで確認できた宿だけです（2026年12月7日確認）。館内スパの外気浴テラスだけの宿（FAV LUXの3軒など）と、テラスはあっても外気浴の明記を確認できなかった宿は載せていません。</p>
<p class="lead">サウナを出て、水風呂で冷まして、そのままテラスの椅子に座る。部屋着のまま外の空気に触れられるかどうかで、ととのいの最後の一段は変わります。掲載265軒のうち、テラスでの外気浴を確認できた29軒を、景色のあるテラス、広さや椅子が分かるテラス、棟に直結したテラスの順に並べました。</p>
<h2>景色のあるテラス</h2>
<p><a href="../hotel/kitakobushi-shiretoko.html">北こぶし知床 ホテル＆リゾート</a>（北海道・知床）は、テラスに「ととのいスペース」があり、オホーツク海を望みます。冬は流氷が視界に入る季節で、冷たい外気そのものが外気浴になります。</p>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄・本部）は3階のととのいテラスが北北東向きのオーシャンビュー。HARVIA LEGEND125のサウナとチラー付き水風呂のあと、階上に出て海風に当たります。</p>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>（静岡・御殿場）は外気浴バルコニー／テラスが富士山ビュー。熱と水のあとに、目の前の山を見ながら座れます。</p>
<p><a href="../hotel/ransui-kamogawa.html">プライベートオーシャンヴィラ藍水-Ransui-</a>（千葉・鴨川）は太平洋を望むテラス。海の音が届く距離で外気に当たる一棟貸しです。</p>
<p><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>（香川・高松 庵治）は、サウナのあとテラスで海風に当たる過ごし方をホストが案内している棟です。瀬戸内の海が近い立地とセットで読みたい1軒です。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI by SETO CLAS</a>（香川・高松 庵治）もテラスがあり、砂浜まで徒歩30秒（ホスト案内）。外気浴のあと、そのまま海辺へ出られます。</p>
<h2>広さと椅子が分かるテラス</h2>
<p><a href="../hotel/tou-shodoshima.html">小豆島メディテーションサウナヴィラ「tou」</a>（香川・小豆島）はテラス（デッキ）が189㎡。千年オリーブテラスの名のとおり、座る場所を選べる広さがあります。</p>
<p><a href="../hotel/hotel-mazarium.html">HOTEL MAZARIUM</a>（岩手・盛岡）は吹き抜けのプライベート外気浴テラスが16㎡。屋内側に開けた作りで、天候に左右されにくいテラスです。</p>
<p><a href="../hotel/good-nature-kyoto.html">GOOD NATURE HOTEL KYOTO</a>（京都・四条河原町）は27㎡のテラス付き。街なかのホテルでこの広さの外気浴スペースは限られます。</p>
<p><a href="../hotel/sanu-awajishima-1st.html">SANU 2nd Home 淡路島1st</a>（兵庫・淡路市）はテラスの広さが客室タイプで明記されています（Medium 5.6㎡／Large 14.7㎡）。座り方のイメージはLarge側が持ちやすい作りです。</p>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓）の特別室は、テラスにリクライニングチェア2台。水風呂15〜20℃のあと、渓谷側のテラスで2人並んで倒れられます。</p>
<p><a href="../hotel/hokkaido-hotel.html">森のスパリゾート 北海道ホテル</a>（北海道・帯広）はテラスで外気浴、ととのい椅子2脚。椅子の数が明記されているので、2人で交互に待つ場面がありません。</p>
<p><a href="../hotel/hakone-fuga.html">箱根風雅</a>（神奈川・箱根 仙石原）はテラスにととのいチェア2脚（運営発表）。バレルサウナ＋露天風呂付き客室2室だけの作りです。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮「しおん」</a>（神奈川・箱根）はテラスにサンラウンジャー。横になって休む前提の置き方です。</p>
<h2>棟と部屋に直結したテラス</h2>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路市）はデッキテラスのチェアでの外気浴と、森側の木陰での外気浴の2か所（公式サイト）。利用時は水着またはサウナウェア着用です。</p>
<p><a href="../hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a>（兵庫・南あわじ）はプライベートテラスで外気浴し、そのあと各棟の露天風呂（人工ラドン温泉）へ戻れます。冷ましてから温め直す往復が棟の中で完結します。</p>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（三重・伊勢志摩）は棟でテラスの形が違います。HAMAAGEは海に面したウッドデッキ、MIHARASHIは17㎡のテラス。棟選びがそのまま外気浴選びになります。</p>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>（宮城・蔵王）は大型ウッドデッキが看板。デッキ・テラスの利用は7:00〜20:00（近隣への配慮で静かに使う場合は除く）と時間が決まっているので、夕方までに入る組み立てが合います。</p>
<p><a href="../hotel/essence-karuizawa.html">ESSENCE KARUIZAWA</a>（長野・軽井沢）は両スイートともテラス完備。タイプを選んでも外気浴の条件が変わりません。</p>
<p><a href="../hotel/tennojaku-amakusa.html">天ノ寂</a>（熊本・上天草）はテラスにソファーあり。椅子ではなくソファーで休む置き方です。</p>
<p><a href="../hotel/glamday-kawanone.html">GLAMDAY STYLE HOTEL SUITE 川ノ音</a>（長野・軽井沢）は隣接テラス（運営発表）。サウナ室のすぐ隣で外気に当たれます。</p>
<h2>テラスありと確認できた宿（短く）</h2>
<p>次の8軒は、テラスの有無までを確認できた宿です。広さや椅子の内訳は公式で取れなかったため、短く並べます。<a href="../hotel/awana-awaji.html">淡凪 -Awana-</a>（兵庫・南あわじ）／<a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>（山梨・河口湖）／<a href="../hotel/otanisanso.html">大谷山荘</a>（山口・長門湯本温泉）／<a href="../hotel/nasu-bettei-kai.html">那須別邸 回</a>（栃木・那須）／<a href="../hotel/toya-manseikaku.html">洞爺湖万世閣ホテルレイクサイドテラス</a>（北海道・洞爺湖）／<a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟・妙高）／<a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城</a>（沖縄・南城、各棟にテラス）／<a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a>（大阪・天王寺、浴室直結テラス）。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>テラスの利用時間が決まっている宿があります。アークウッドテラス蔵王は7:00〜20:00です。夜に入りたい人は、24時間使える客室サウナの<a href="anytime-sauna-rooms.html">特集</a>と合わせて確認してください。</li>
<li>着衣の条件がある宿があります。KAMOME POOL HOUSEは水着またはサウナウェア着用です。共用部に出るテラスかどうかも、予約画面で確認してください。</li>
<li>景色の見え方は季節と天候で変わります。知床の流氷は冬の話で、通年見えるものではありません。サウナ室の中から景色が見える宿は<a href="view-from-sauna-rooms.html">景色の特集</a>、海が見える宿は<a href="sea-view-sauna-rooms.html">海の特集</a>で扱っています。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">テラスで外気浴できるサウナ付きの宿29軒 — 椅子と景色で選ぶ</a></h3><p>特集。客室・棟に付いたテラスで外気浴できる29軒だけを集めました。オホーツク海を望む知床、189㎡のデッキの小豆島、リクライニングチェア2台の定山渓まで、広さと椅子と景色で並べています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/harvia-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
