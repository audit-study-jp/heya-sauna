#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='large-group-sauna-rooms'
TITLE='大人数で入るサウナは、貸し切りの棟で｜定員8名以上のサウナ付きの宿18軒'
DESC='定員8名以上を公式に確認できたサウナ付きの宿18軒。14名まで泊まれる一棟貸し、酒蔵のサウナ、全11棟にサウナが付くヴィラ群まで。家族や仲間内で順番待ちをしない貸し切りだけを集めました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"大人数で入るサウナは、貸し切りの棟で — 定員8名以上のサウナ付きの宿18軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員8名以上のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員8名以上のサウナ付きの宿</p>
<h1>大人数で入るサウナは、貸し切りの棟で — 定員8名以上のサウナ付きの宿18軒</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室・棟の定員8名以上を公式情報で確認できた施設だけです（2026年12月7日確認）。定員は「泊まれる人数」で、サウナ室に全員が同時に入れる人数とは限りません。</p>
<p class="lead">大人数の旅行でサウナが付いていると、たいてい順番待ちになります。貸し切りの棟なら、その調整自体がいりません。夜にリビングで集まって、入りたい人からサウナへ、水風呂のあとはデッキで涼んで、またリビングに戻る。その往復が、他の宿泊客の時間に左右されずに続きます。定員8名以上を確認できた18軒を、人数の大きい順ではなく、使い方の違いで並べました。</p>
<h2>10名を超える棟 — 三世代や仲間内の合宿に</h2>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（奈良市）は最大14名・寝室4室の一棟貸し。木のプライベートサウナを出た先に壺型の水風呂と檜風呂が並び、熱・冷・休息の移動が短く済みます。JR奈良駅から徒歩7分の街なかで、14名が1棟に収まる形です。</p>
<p><a href="../hotel/lake-villa-chitose.html">LAKE villa CHITOSE</a>（滋賀・彦根）は182㎡・最大12〜14名の一棟貸切。プライベートプールはサウナ利用時に水風呂としても使えると公式に出ています。人数が多いほど「水風呂の順番」が問題になるので、プールごと冷ます選択肢があるのは大きいです。</p>
<p><a href="../hotel/tsumunagi-kitaken.html">積凪 KITAKEN棟</a>（香川・三豊）は定員14名の一棟貸しで、土壁の洞窟のようなフィンランド式サウナと、プールを水風呂として使う案内があります。価格は75,000円（税込）〜／2名と公式に出ています。</p>
<p><a href="../hotel/crystal-villa-shirarahama.html">クリスタルヴィラ白良浜ビーチ</a>（和歌山・白浜）はA〜C棟が定員14名の全5棟の1棟貸し切りで、全棟にプール、露天温泉、サウナ、ジャグジーが付きます。白良浜のビーチに近い側の施設です。</p>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（沖縄・今帰仁）は最大12名の平屋1棟貸切。公式が「サウナでととのったままプールへ、そのまま飛び込める動線にこだわりました」と書く宿で、水風呂にはチラーが付き、サウナはSAUNAグリンピアのオーナーのフル監修です。美ら海水族館まで車で約15分。</p>
<p><a href="../hotel/konjakuso-tsutenkaku.html">今昔荘 大阪 通天閣 －蒸風呂邸－</a>（大阪・通天閣）は137㎡・3階建て、最大12名の一棟貸し。公式FAQに「宿泊者だけで使える貸切サウナと水風呂」と明記されています。観光の拠点とサウナが同じ棟で済む形です。</p>
<p><a href="../hotel/miratio-onna.html">MIRATIO</a>（沖縄・恩納村）は全11棟にサウナが付くヴィラ群で、定員12名。セルフロウリュ可で24時間使えます。ただしチラー付きの水風呂があるのは4号棟だけなので、水まで欲しい人は棟番号まで指定して予約してください。</p>
<p><a href="../hotel/mitoyotsuru-toji.html">三豊鶴TOJI</a>（香川・三豊）は旧酒蔵の完全一棟貸し、最大11名。本格フィンランド式サウナ（セルフロウリュ可）と、酒の仕込み水100％の寝湯水風呂があります。基本プランは29,700円／2名〜と公式に出ています。</p>
<h2>8〜10名の棟 — 家族2組や友人グループに</h2>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>（千葉・鴨川）は全16棟にサウナがあり、定員10〜12名。スイートはプライベートサウナ、B棟はドライサウナでロウリュ可、C・D棟はスチームサウナと、棟のグレードで熱の方式が分かれ、いずれも24時間利用できます。熱の好みで棟を選べるのが、この施設の面白さだ。夜中にふと熱がほしくなっても、24時間使える棟の中で順番を待つ人はいない。</p>
<p><a href="../hotel/asunowa-fukui.html">足羽川リトアート asunowa</a>（福井）は最上階貸切の216㎡プライベートスイート（〜10名）で、メインエリアの浴室にサウナが付きます。ホテルの最上階を丸ごと使う形なので、一棟貸しとは違う集まり方ができます。夜の集まりの合間に浴室のサウナへ抜ける、という使い方ができるのも最上階貸切ならでは。街の中のホテルで10名が同じフロアに泊まれる形は、探してもそう多くない。</p>
<p><a href="../hotel/others-iseshima.html">Others アザーズ伊勢志摩</a>（三重・志摩）は定員10名の1棟貸しヴィラで、棟専用のプライベートサウナは24時間利用可。熱のあとはプールでクールダウンする案内が公式にあります。</p>
<p><a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>（香川・さぬき）は大串半島の海岸に立つ1棟だけのヴィラで、漁船をリノベーションした舟形サウナが付きます。公式の予約では最大10名。食事はセルフクッキングが基本なので、買い出し込みで計画する宿です。</p>
<p><a href="../hotel/the-panali-miyako.html">THE PANALI</a>（沖縄・宮古島）は最大10名・1日1組のヴィラ。薪で焚くバレルサウナ（ロウリュ可）と、天然の湧き水を使う水風呂があり、島の素材で熱と水ができている宿です。</p>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>（宮城・蔵王）は定員9名のコテージで、庭に露天風呂とサウナ小屋、内風呂には天然温泉。ただしサウナは専用プランで予約した人だけが入れる仕組みなので、通常プランで予約すると現地で入れません。ここだけは予約前に必ず確認してください。</p>
<p><a href="../hotel/privatepool-villa-motobu.html">プライベートプールヴィラもとぶ</a>（沖縄・本部）は定員最大9名の2棟限定ヴィラで、プールサイドにバレルサウナ。なお本部町新里の同名に近い施設とは別施設です。施設ページで場所を確認してから選んでください。</p>
<p><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>（山梨・北杜）は最大8名の三角窓のガラス張り一棟貸し。浴室の中のプライベートサウナ（HARVIA製）も、隣の浴槽も、八ヶ岳の山並みに向いています。2026年7月に開いたばかりの新しい1棟です。</p>
<p><a href="../hotel/boxy-awaji.html">THE BOXY AWAJI</a>（兵庫・淡路島）は1日1組・最大8名の一棟貸しで、テラスにバレルサウナ、プールとジェットバスも使えます。価格は1棟1泊90,000円〜（2〜4名／運営発表）と出ています。</p>
<p><a href="../hotel/sasasauna-awaji.html">サササウナ</a>（兵庫・淡路島）は1日1組・定員8名の古民家一棟で、庭に最大6名の薪サウナ小屋（セルフロウリュ可）。先に正直に書くと、この宿に水風呂はなく、冷まし方は地下水シャワーのみと公式に明記されています。水風呂必須の人は選ばないでください。</p>
<h2>選ぶときの見方</h2>
<ul class="check">
<li>定員は宿泊の上限で、サウナ室の同時利用人数ではありません。全員で一度に入りたい場合は、施設ページのサウナの記述（例: サササウナは最大6名）まで確認してください。</li>
<li>水の形は棟で違います（MIRATIOは水風呂付きが4号棟のみ、アークウッドテラスは専用プランのみ）。「棟」と「プラン」の2つをセットで確認するのが、この規模の宿の選び方です。</li>
<li>人数が2人なら<a href="couples-sauna-rooms.html">カップル・夫婦向けの特集</a>、その日1組だけに絞るなら<a href="one-group-per-day-sauna-rooms.html">1日1組の特集</a>へ。全施設の人数絞り込みは<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">大人数で入るサウナは、貸し切りの棟で — 定員8名以上のサウナ付きの宿18軒</a></h3><p>特集。定員8名以上を公式に確認できた18軒だけを集めました。14名まで泊まれる一棟貸し、酒蔵のサウナ、全11棟にサウナが付くヴィラ群。家族や仲間内で順番待ちをしない貸し切りです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/one-group-per-day-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
