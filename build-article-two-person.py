#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='two-person-sauna-rooms'
TITLE='定員2名のサウナ付きの部屋18軒｜2人でちょうどいい広さだけ'
DESC='対象客室の定員が最大2名と公式に確認できたサウナ付きの宿18軒を、街のホテル7軒・温泉地の宿6軒・スイートとヴィラ5軒に分けて紹介。24㎡の天神、37㎡の三宮、86㎡で定員2名の高知など、広さと人数の釣り合いが宿ごとに違います。水風呂やロウリュが未確認の宿は、その旨を書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員2名のサウナ付きの部屋18軒 — 2人でちょうどいい広さだけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員2名のサウナ付きの部屋","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員2名のサウナ付きの部屋</p>
<h1>定員2名のサウナ付きの部屋18軒 — 2人でちょうどいい広さだけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室の定員が最大2名であることを公式情報で確認できた宿だけです（2026年12月8日時点）。「2名から利用可」のように下限だけが示された部屋や、サウナ自体の定員が2名という部屋は数に入れていません。水風呂やロウリュの可否が公式で取れていない宿は、確認中と明記しています。</p>
<p class="lead">大人数の棟ではなく、2人で閉じる部屋がいい夜がある。掲載265軒のうち、対象客室の定員が最大2名と確かめられたのは29軒ほどで、その中から形の違う18軒を選んだ。24㎡の割り切ったツインもあれば、86㎡あって定員は2名という贅沢なスイートもある。</p>
<h2>🏙 街のホテルの2名部屋、7軒</h2>
<p><a href="../hotel/9hotel-tenjin.html">9HOTEL TENJIN</a>（福岡・天神）は、全10室の小さなホテルで、サウナ付きのデラックスツイン／クイーンは各24㎡・定員1〜2名だ。客室サウナは時間の制約なく使える旨が公式に出ていて、1階には宿泊者向けの予約制プライベートサウナ（1時間3,000円）も別にある。水風呂とロウリュの可否は公式で取れていない。</p>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>は、最上階のサウナ付プレミアツイン1室が50㎡・定員2名という取り方である。HARVIA製ストーブは約80℃で調整が利き、セルフロウリュは客室でも可能と公式に出ている。その部屋が取れなくても、13階の貸切個室サウナ（定員2名・2時間4,000円）が受け皿になる二段構えだ。熱を入れたあとは外気浴スペースで夜の空気に触れる流れまで、客室側に用意されている。</p>
<p><a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>（神戸・三宮）のSAUNA QUEEN ROOMは37㎡・クイーンベッド1台・定員2名で、全82室のうち客室サウナがあるのはこのタイプだけになる。ボタン式ロウリュのサウナと水風呂が部屋の中に収まり、三宮の各駅から徒歩5〜7分という立地で、街の予定の合間に熱へ戻れる。夕食を済ませた足で部屋に戻り、ボタンひとつで蒸気を上げる。そんな夜の組み立てができる部屋だ。</p>
<p><a href="../hotel/hotel-mei-fukuoka.html">Hotel Mei</a>（福岡・中央区）の客室タイプ「SAUNA」は26.56㎡・定員2名で、サウナと水風呂、ととのい椅子までが公式の設備欄に並ぶ。広さが小数点まで出ているので、2人で過ごす部屋の大きさを数字で判断しやすい。ロウリュと外気浴の扱いは確認中とされている。</p>
<p><a href="../hotel/hotel-mazarium.html">HOTEL MAZARIUM</a>（盛岡）のサウナツインは、客室25㎡に16㎡のプライベート外気浴テラスが付いて定員2名という配分だ。フィンランド式サウナはセルフロウリュができ、水風呂も部屋側に備わる。盛岡バスセンター直結で、館内の大浴場にも地下水の水風呂があるため、部屋と大浴場の二段で熱を回せる。</p>
<p><a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort &amp; Spa Residence</a>（大阪・南港）は全16室すべてに専用サウナと水風呂が付くレジデンス型で、サウナ付きキングスタジオの定員が2名と確認できた。サウナは宿泊料金に含まれ、滞在中の利用予約も要らないと公式に書かれている。全室キッチン付きなので、熱の合間の食事も部屋で済ませられる作りだ。</p>
<p><a href="../hotel/dansetsu-sapporo.html">暖雪 札幌</a>は、サウナ付きプレミアツイン（39㎡・定員2名）が12室もある点が街のホテルでは珍しい。フィンランド式でセルフロウリュができ、対象客室の宿泊者は専用ラウンジを無料で使える。なおチラー付き水風呂が客室に備わるのは定員4名のスイート側で、ツインとは設備が違う点は先に書いておく。</p>
<h2>♨️ 温泉地の2名部屋、6軒</h2>
<p><a href="../hotel/ci-koriyama.html">HOTEL C&amp;I KORIYAMA</a>（郡山）の特別室は52.6㎡・各定員2名で、ジェットバス付きの風呂に客室サウナが併設される。郡山市内で唯一の100%天然温泉「あさかの湯」（源泉かけ流し）を持つホテルと公式に掲げていて、熱のあとに温泉で締める流れが部屋と館内でつながる。水風呂とロウリュの可否は公式で取れていない。</p>
<p><a href="../hotel/kusatsu-now.html">草津ナウリゾートホテル</a>（草津温泉）のバレルサウナ＆露天風呂付ツインは定員2名で、全138室のうちサウナ付きは3タイプ計4室だけだ。専用バルコニーにバレルサウナと水風呂が並び、標高1,200mの空気で外気浴まで済む。対象客室には源泉掛け流しの露天風呂も付いている。</p>
<p><a href="../hotel/yumoto-noboribetsu.html">ホテルゆもと登別</a>（登別温泉）の特別室は70㎡・2名1室で、客室内の天然温泉とセルフロウリュのサウナが組になっている。登別の硫黄泉のかけ流しと部屋の熱という、温泉地らしい組み合わせだ。価格は2023年3月の運営発表で1名35,000円〜（2名1室・1泊2食）と出ていたが、現在の価格は予約時の確認が要る。</p>
<p><a href="../hotel/housen-ruri.html">グランディア芳泉「瑠璃」</a>（福井・あわら温泉）は、11階の2室だけがサウナ・水風呂付きで、1室2名利用と公式客室ページに出ている。客室内のロウリュサウナで熱を入れて水風呂へ、という一巡が老舗旅館の新客室で完結する。運営発表では1泊2食41,800円／名（2名利用時）という目安も示されていた。</p>
<p><a href="../hotel/kasan-kirishima.html">ただよう宿 霞燦 -kasan-</a>（鹿児島・霧島）は全5室のうち1階の101・102だけが対象で、定員2名・客室にサウナと水風呂、霧島の天然温泉の浴槽まで入る。JR霧島神宮駅から徒歩1分という立地で、参拝の前後に部屋の熱を挟める。2階の客室は別棟の浴室を使う形で、対象とは分かれている。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮「しおん」</a>（神奈川・箱根仙石原）は、2026年10月に新設された1室限定の客室で、2名1室の利用が公式発表に出ている。スカイテラスのサウナはロウリュができ、横に「キリッと冷えた」と発表にある専用水風呂、その先に大涌谷の白濁湯が並ぶ。熱と水と湯の移動がテラスの中で終わる配置だ。</p>
<h2>🛋 スイートとヴィラの2名部屋、5軒</h2>
<p><a href="../hotel/biaclyn-hakodate.html">HOTEL BIACLYN HAKODATE</a>（函館）は、ルレ・エ・シャトー加盟の全6室の宿で、ウェルネス棟スイートの定員が1〜2名と確認できた。エストニアHUUM社製のプライベート・ドライサウナと水風呂がスイートに備わり、熱と水が部屋の延長で一巡する。ロウリュの可否は公式で取れていない。</p>
<p><a href="../hotel/good-nature-kyoto.html">GOOD NATURE HOTEL KYOTO</a>（京都・四条河原町）のガーデンビューテラスルームは、客室35㎡＋テラス27㎡・定員2名で、サウナ付きはこの1日1室限定の部屋だけになる。バレルサウナの木材は鳥取県産のブランド杉「智頭杉」と公式に出ていて、水風呂も備わる。外気浴は客室とほぼ同じ広さのテラスで取る形だ。</p>
<p><a href="../hotel/hotel-nansui.html">hotel nansui</a>（高知）のPremium Sauna Suiteは86㎡・定員2名で、全33室のうちサウナ付きはこの1室だけである。バスルームにサウナとリラックススペースが入り、坂本龍馬の屋敷跡に建つホテルという立地も含めて、広さを2人で使い切る設計だ。86㎡を2人だけで使う配分そのものが、この部屋の贅沢になる。開業時発表では75,000円〜／泊（1室2名）と出ていた。</p>
<p><a href="../hotel/tennojaku-amakusa.html">天ノ寂</a>（熊本・上天草）のスイートは室内115㎡＋テラス59.2㎡・定員2名で、内風呂にサウナと水風呂が併設され、テラスには天草松島温泉の露天風呂がある。熱・冷・湯の3つが1室にそろい、移動は部屋の中だけで済む。全11室のうちスイートは5〜6階の4室という構成だ。</p>
<p><a href="../hotel/rusutsu-resort-wellness.html">ルスツリゾートホテル ウェルネスルーム</a>（北海道・留寿都）のスイートは最大定員2名で、客室にHARVIA製ストーブのプライベートバレルサウナが入る。アロマオイルを使ったロウリュが可能とプラン情報に出ていて、水風呂は深さのある五右衛門風呂スタイル、外にはソファとスイングベンチが置かれる。16歳以上の大人を対象に設計された客室という点も、この特集の並びには合っている。熱のあとは五右衛門風呂の深い水に浸かり、屋外のスイングベンチに身を預ける。部屋の外までが休む場所として用意されている。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この特集の「定員2名」は対象客室の最大定員です。同じ宿でも別の客室タイプは定員が違う場合があります（暖雪のスイートは定員4名、霞燦の2階客室は対象外）。予約画面で対象の部屋名を選んでください。</li>
<li>「2名から利用可」の宿（富士青藍／hisoca池袋／こしかの温泉など）は、最大定員が2名とは限らないため、この特集には入れていません。サウナ自体の定員が2名という宿（ISHINOYA熱海／ZUMI TERRACE宮古島）も同様に外しています。</li>
<li>水風呂が確認中の宿（9HOTEL TENJIN／C&amp;I郡山／ゆもと登別ほか）は、冷まし方を予約前に公式へ確かめてください。バスタブを水風呂として使う宿もあり、専用槽とは分けて読んでください。</li>
<li>2人での滞在全体の選び方は<a href="couples-sauna-rooms.html">カップル・夫婦で楽しむサウナ付き客室の特集</a>、部屋選びの確認手順は<a href="booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員2名のサウナ付きの部屋18軒 — 2人でちょうどいい広さだけ</a></h3><p>特集。対象客室の定員が最大2名と公式に確認できた部屋だけを集めました。24㎡の天神、37㎡の三宮、86㎡で定員2名の高知など、街のホテル7軒・温泉地6軒・スイートとヴィラ5軒。「2名から利用可」の部屋は数に入れていません。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/opened-2026-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
