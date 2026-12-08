#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]

def make(slug,title,h1,desc,crumb,main_body):
    ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":h1,"url":f"https://saunaoyado.com/articles/{slug}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":crumb,"item":f"https://saunaoyado.com/articles/{slug}.html"}]},ensure_ascii=False)
    head=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
    main=f"""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ {crumb}</p>
<h1>{h1}</h1>
{main_body}
</main>
"""
    html=head+HEADER+main+FOOTER
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote article',slug)

SLUG1='hiroshima-city-sauna-rooms'
TITLE1='広島市のサウナ付きの宿2軒｜駅徒歩圏の全10室と、対象2室だけの無料プライベートサウナ'
H1_1='広島市のサウナ付きの宿2軒 — 全室型の駅近アパートメントと、部屋番号で決まる2室'
DESC1='広島市内で客室のサウナが公式に確認できた2軒を紹介。広島駅徒歩圏のTOTONOI BASE HIROSHIMAは全10室に客室備え付けのプライベートサウナ。Y-HOTELはRoom.51とRoom.54の2室だけが対象で、宿泊するとプライベートサウナを無料で使えます。どちらもロウリュと水風呂は公式で確認できていない点まで、そのまま書いています。'
BODY1="""<p class="meta">掲載は、広島市内で客室のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。広島駅から歩ける全10室のアパートメントホテルと、対象が部屋番号で決まっているホテル。広島の2軒は、どちらも「どの部屋でも入れるか」が選び方の分かれ目になる。</p>
<p class="lead">広島駅に着いて、歩いて部屋までたどり着く。荷物を置いたら、もう熱の中だ。駅の近さと部屋の熱が地続きになるのが、TOTONOI BASEの気持ちよさだろう。もう1軒は逆で、部屋番号を間違えなければ、無料のプライベートサウナが待っている。広島ではまず、部屋の選び方から始まる。</p>
<h2>全10室、駅から歩いてそのまま熱へ — TOTONOI BASE HIROSHIMA</h2>
<p><a href="../hotel/totonoi-base-hiroshima.html">TOTONOI BASE HIROSHIMA</a>（南区京橋町、広島駅徒歩圏）は、全10室のアパートメントホテルで、公式タイトルからして「プライベートサウナ付の駅近アパートメントホテル」。客室備え付けのプライベートサウナが全室に明記されているから、タイプ選びで外れることがない。連泊や暮らすような滞在と相性の良い形式で、全10室という小ささも大規模ホテルにはない静けさにつながっている。ただし、セルフロウリュと水風呂、外気浴の場所は公式で明記を確認できていない。熱は部屋に確実にあるが、水の形は予約前に確かめてほしい。料金も公式で静的に確認できていないため、この記事では金額を書いていない。</p>
<h2>対象はRoom.51とRoom.54、使うのは無料 — Y-HOTEL</h2>
<p><a href="../hotel/y-hotel-hiroshima.html">Y-HOTEL</a>は、公式のSpecial Service欄に「プライベートサウナ（Room.51, 54）」と客室番号まで出ている宿だ。対象の2室に泊まれば、プライベートサウナを無料で使える。時間制プランが主体で24時間チェックインができるため、到着が夜にずれても熱の予定を崩しにくい作りになっている。裏返せば、対象外の部屋ではサウナは使えない。予約のときにRoom.51かRoom.54を選ぶことが、この宿ではすべてに先立つ。ロウリュの可否と水風呂は公式に記載がなく、ここも未確認のまま書いておく。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>Y-HOTELでサウナが使えるのはRoom.51とRoom.54だけです。予約画面で客室名（部屋番号）まで確認してください。</li>
<li>2軒とも、セルフロウリュと水風呂は公式で確認できていません。水風呂が必須なら、予約前に施設へ直接確かめてください。</li>
<li>2軒とも料金は公式で静的に確認できていません。金額は予約画面で、日程と人数を指定して総額を確認してください。</li>
<li>広島県の他の宿は<a href="../area/chugoku.html">中国地方エリア</a>と<a href="hiroshima-sauna-rooms.html">広島の特集</a>からも探せます。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'広島市のサウナ付きの宿',BODY1)

SLUG2='miyazaki-city-sauna-rooms'
TITLE2='宮崎市のサウナ付きの宿2軒｜大淀川沿いの「サウナージュ」と、青島の1日1組バレルサウナ'
H1_2='宮崎市のサウナ付きの宿2軒 — 川沿いのホテルと、青島の1日1組ヴィラ'
DESC2='宮崎市内で客室・棟のサウナが公式に確認できた2軒を紹介。大淀川沿い・全室リバービューのFAV LUX 宮崎は、笹野美紀恵氏プロデュースの客室サウナ「サウナージュ」付き客室があり、運営発表の客室価格29,000円〜。青島のCORAL RESORT VILLA aoshimaは1日1組のヴィラで、テラスにHarviaのバレルサウナ、18,000円〜／名（2〜4名時）。客室の水風呂はどちらも確認中と明記しています。'
BODY2="""<p class="meta">掲載は、宮崎市内で客室または棟専用のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。大淀川沿いのホテルと、青島の1日1組ヴィラ。同じ市内でも、川のそばの部屋で入る熱と、海岸のテラスで入る熱は別物だ。</p>
<p class="lead">夕方、大淀川の水面が光る部屋で、自分のタイミングで熱に入る。もう1軒では、青島のテラスに置かれた丸いバレルサウナの扉を開け、南国の空の下で汗を流す。宮崎の2軒は、どちらも「水の景色のそばで入る」点では似ていて、規模と過ごし方は正反対である。</p>
<h2>全室リバービュー、客室サウナは「サウナージュ」 — FAV LUX 宮崎</h2>
<p><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>（大淀川沿い、全室リバービュー、2026年7月開業）は、サウナしきじの笹野美紀恵氏プロデュースの客室サウナ「サウナージュ」を備える客室タイプがあるホテルだ。公式の客室一覧では、40㎡キング（定員2名）や83㎡（定員6名）など、サウナ室用スピーカーを備えるタイプを確認できる。客室の水風呂は確認中だが、館内スパには15℃と9度の2種のチラー付き水風呂とオートロウリュのハイブリッドサウナ、ととのいテラスがそろう（運営発表）。部屋で入って、物足りなければスパで水まで行く使い方ができる。料金は運営発表の客室価格で29,000円〜。サウナ付きは一部のタイプだけなので、予約ではタイプ名の確認が欠かせない。</p>
<h2>1日1組、テラスのバレルはHarvia — CORAL RESORT VILLA aoshima</h2>
<p><a href="../hotel/coral-resort-aoshima.html">CORAL RESORT VILLA aoshima</a>（青島）は、1日1組・2〜4名のヴィラで、テラスにLOGS SAUNAのバレルサウナ（Harvia製）が置かれている。鬼の洗濯板で知られる海岸のそばで、その日その棟は自分たちだけ。誰の時間にも合わせず、熱くなったらテラスへ出る間隔も自分で決められる。料金は公式で18,000円〜／名（2〜4名時）と人数単位で出ていて、総額を計算しやすい。水風呂とセルフロウリュ、外気浴の場所は公式で明記を確認できていない。海のそばの熱は確実にあるが、水の形は予約前に確かめてほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>FAV LUX 宮崎のサウナ付きは一部の客室タイプだけです。29,000円〜は運営発表時点の客室価格で、日程とタイプで変わります。</li>
<li>FAV LUXの15℃／9度の水風呂は館内スパの設備です。客室の水風呂は確認中です。</li>
<li>CORAL RESORT VILLA aoshimaは1日1組です。18,000円〜／名は2〜4名時の金額で、総額は人数で変わります。</li>
<li>宮崎県の他の宿は<a href="../area/kyushu.html">九州地方エリア</a>と<a href="miyazaki-sauna-rooms.html">宮崎の特集</a>からも探せます。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'宮崎市のサウナ付きの宿',BODY2)

def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 (SLUG1, H1_1, 'エリア深掘り。広島市内で客室のサウナが確認できた2軒だけを集めました。広島駅徒歩圏で全10室に客室備え付けのプライベートサウナがあるTOTONOI BASE HIROSHIMAと、対象がRoom.51とRoom.54の2室だけで無料利用できるY-HOTEL。ロウリュと水風呂が未確認な点まで開示しています。'),
 (SLUG2, H1_2, 'エリア深掘り。宮崎市内で客室・棟のサウナが確認できた2軒だけを集めました。大淀川沿い・全室リバービューで「サウナージュ」付き客室のあるFAV LUX 宮崎と、青島の1日1組ヴィラでテラスにHarviaのバレルサウナがあるCORAL RESORT VILLA aoshima。水風呂の確認状況もそのまま書いています。'),
]
added=0
for slug,h1,desc in cards:
    if slug in s: continue
    card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
    sec=s.find('エリア深掘り（')
    assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]; added+=1
if added:
    s=bump(s, r'エリア深掘り（(\d+)本）', added)
    io.open(p,'w',encoding='utf-8').write(s)
print('top cards added:', added)
