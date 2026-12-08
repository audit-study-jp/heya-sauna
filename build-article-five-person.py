#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='five-person-sauna-rooms'
TITLE='定員5名のサウナ付きの部屋16軒｜5人で泊まれる部屋だけ'
DESC='対象客室の定員が最大5名と公式に確認できたサウナ付きの宿16軒を、棟とヴィラ9軒・ホテルの客室7軒に分けて紹介。水深1mの水風呂がある横瀬、氷入りの水風呂がある妙高、106㎡の城崎の特別室など、5人で使う熱の置き方が宿ごとに違います。サウナ室が2人用の神保町、スチームの城崎など、形の違う2軒は明記して分けています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員5名のサウナ付きの部屋16軒 — 5人で泊まれる部屋だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員5名のサウナ付きの部屋","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員5名のサウナ付きの部屋</p>
<h1>定員5名のサウナ付きの部屋16軒 — 5人で泊まれる部屋だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室の定員が最大5名であることを公式情報で確認できた宿だけです（2026年12月8日時点）。タイプによって定員が変わる宿は、対象のタイプが分かる形で書いた。部屋は5名でもサウナ室自体は2人用の神保町と、ドライではなくスチームの城崎は、形の違いを明記して分けています。水風呂やロウリュが公式で取れていない宿は、確認中と書いています。</p>
<p class="lead">家族5人、あるいは友人5人。4名部屋では1人あふれ、大人数の棟では間が持たない夜がある。掲載265軒のうち、対象客室の定員が最大5名と確かめられたのは16軒だった。棟を借り切る9軒と、ホテルの客室に収まる7軒に分けて並べる。</p>
<h2>🏡 棟とヴィラを借り切る5名、9軒</h2>
<p><a href="../hotel/dandan-yokoze.html">DANDAN</a>（埼玉・横瀬町）は3LDKの一棟全体を1日1組で借りる宿で、利用定員は最大5名だ。サウナはTylö製のフィンランド式で、スチームジェネレーターとロウリュ用アロマが付く。水風呂は水深1mと深く、肩まで浸かれる作りだ。秩父の山あいで、深い水に5人が順番に潜る。公式の価格表示は32,000円〜110,000円の幅で出ている。</p>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟・妙高）は全9棟すべてにプライベートサウナが付く宿で、基本定員は1〜5名になる。セルフロウリュにはよもぎパックが用意され、水風呂には氷が入る。テラスで冷ます作りだ。妙高の空気の中で、氷の浮く水へ入る。棟ごとに暮らすように泊まれる9棟から、人数に合う棟を選ぶ宿である。</p>
<p><a href="../hotel/sauna-cottage-akiu.html">サウナコテージ秋保</a>（宮城・秋保温泉）は一棟貸しのコテージで、最大5名まで泊まれる。専用のバレルサウナはフィンランド式で約80℃、セルフロウリュもできる。水風呂はチラー付きだが、12月から3月は休止する点は先に書いておく。秋保の温泉街のそばで、冬は水風呂なしの前提で組むコテージだ。</p>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>のスイートヴィラは定員2〜5名で、全16棟に天然ヒノキの独立したフィンランド式ロウリュサウナが付く。水風呂はテラスのバスタブで、全棟に天然温泉風呂もある。熱のあとにテラスへ出て、河口湖の夜の空気に触れる流れだ。料金はプライベートキャビンで42,000円〜と運営予約ポータルの料金表に出ていた。</p>
<p><a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（兵庫・洲本市厚浜）で定員5名なのは、ヴィラスタイルのSANGOになる。ヴィラの各ルームに専用サウナがあり、SANGOは「本格サウナ」と公式の客室ページが案内している。専用水風呂の明記は公式で取れていない一方、宿泊者専用の共用プールがある。夕食は淡路牛のBBQ食材ケータリングか、すき焼きセットから選べる。海の近くの棟で、食べてから熱を入れる夜が組める。</p>
<p><a href="../hotel/indigo-geo-house.html">INDIGO GEO HOUSE #DS1</a>（鳥取・岩美町）は浦富海岸の前の一棟貸しで、最大5名まで泊まれる。海が見えるプライベートサウナが棟に付く。ロウリュと水風呂の扱いは公式で明記が取れていない。日本海を目の前にした棟で、熱のあとの冷まし方は予約前に確かめたい。海の景色そのものが外気浴の背景になる立地だ。</p>
<p><a href="../hotel/lemon-farm-glamping.html">LEMON FARM GLAMPINGしまなみ</a>（広島・尾道、生口島）でサウナが付くのは、サウナスイートヴィラとサウナパノラマドームの2棟で、定員は5名になる。サウナは棟専用のテントサウナだ。ロウリュと水風呂の扱いは運営予約サイトで明記が取れていない。瀬戸内の島のグランピングで、レモンの島の空気の中に熱を持ち込む2棟である。</p>
<p><a href="../hotel/nest-biwako.html">NEST琵琶湖</a>（滋賀・高島市マキノ町）はヴィラ全体を定員2〜5名で借りる一棟貸しで、プライベートサウナはプールに直結している。専用水風呂の明記はないが、屋内の30℃温水プールでクールダウンする案内がある。琵琶湖の北の静かな町で、サウナからプールへそのまま移動できる動線がこの棟の個性だ。</p>
<p><a href="../hotel/sauna-villa-tamayura.html">サウナヴィラ玉響</a>（岐阜・養老）は1日1組の完全貸切ヴィラで、定員は2〜5名になる。水風呂は地下水で、サウナと水風呂と休む場所が一続きに設計されている。ロウリュの可否は公式で明記が取れていない。平日の総額は88,000円と公式サイトに出ていた。養老の地下水の冷たさを、5人で順番に受ける棟だ。</p>
<h2>🏨 ホテルの客室に収まる5名、7軒</h2>
<p><a href="../hotel/classe-hotel-otaru.html">小樽朝里クラッセホテル</a>で対象になるのは、低温サウナと室内温泉が付いたプレミアム和洋室［fooga］で、68㎡・2室限定になる。客室の定員は2名が基本で、最大5名まで対応する。サウナ自体は1〜2人用の低温サウナなので、5人が一度に入る形ではない。水風呂とロウリュの扱いは公式で明記が取れていない。朝里川温泉の湯を部屋に持ちながら、順番に低温の熱へ入る部屋である。</p>
<p><a href="../hotel/moana-coast.html">リゾートホテル モアナコースト</a>（徳島・鳴門）は全16室がメゾネットタイプで、プライベートサウナ付き客室の定員は2〜5名と出ている。セルフロウリュができ、水風呂はヴィラ棟のリトリートルームにある。露天風呂と半露天風呂は棟によって形が違う。鳴門の海のそばで、2階建ての部屋の中に熱と湯が収まる作りだ。</p>
<p><a href="../hotel/sky-hill-izukogen.html">SKY-HILL HOTEL伊豆高原</a>のサウナ付きスイートは2室だけで、最大定員は5名になる。半露天付きの7室のうちの2室が対象だ。水風呂とロウリュの扱いは公式で明記が取れていない。外気浴では大室山を望めると運営発表に出ている。伊豆高原の景色を前に、スイートの熱で温まる。対象が2室だけなので、予約は部屋の名前で確かめたい。</p>
<p><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita</a>（大分・日田）は全8室がサウナスイートで、基本は2名、最大4名になる。ただし「政」と「宗」のタイプだけは最大5名だ。サウナはHarvia製で、かぼすのアロマでセルフロウリュができる。水風呂はチラー付きで16.5℃、休む場所はサンルームにある。日田温泉の旅館で、5人なら部屋のタイプを指名して取る宿である。</p>
<p><a href="../hotel/dd-sauna-okayama.html">THE DD SAUNA</a>（岡山・岡山市中山下）は、全5室が完全個室のサウナ室で、そのまま宿泊できる形の宿だ。最大5名まで使える。セルフロウリュには漢方薬草水が用意され、水風呂と休む場所も個室の中にある。街の中の個室で、熱と水と眠りが一部屋に閉じる。ホテルの客室というより、泊まれる個室サウナとして読む宿だ。</p>
<p><a href="../hotel/manga-art-room-jimbocho.html">MANGA ART ROOM, JIMBOCHO</a>（東京・神保町）の対象客室は35㎡・最大5名で、ルームサウナ「KUHAKU」が付く。ただしサウナ室は2人用なので、5人が泊まっても熱は2人ずつ順番に入る形になる。水風呂とロウリュの扱いは公式で明記が取れていない。本の街・神保町で、漫画に囲まれた部屋の中で熱を回す。泊まる人数とサウナの人数が違う、珍しい組み合わせだ。</p>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>（兵庫・豊岡）の特別室22号室は106㎡と館内でいちばん広く、定員は5名だ。客室にあるのはドライではなく、浴室部分に設けたスチームサウナルームになる。浴槽は青森ヒバ製で、城崎の規則により温泉水ではなく沸かした水道水が入る。冷水専用の水風呂の案内は確認できていない。1927年再建の登録有形文化財の建物で、外湯巡りの合間に部屋の蒸気へ戻る使い方ができる1室である。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この特集の「定員5名」は対象客室の最大定員です。同じ宿でも別のタイプは定員が違います（Yorozuya Hitaは「政」「宗」だけが最大5名、小樽朝里クラッセは基本2名で最大5名）。予約画面で対象の部屋名を選んでください。</li>
<li>部屋の定員とサウナ室の定員は別です。神保町のサウナ室は2人用、小樽朝里クラッセの低温サウナは1〜2人用で、5人が同時に入る形ではありません。</li>
<li>三木屋の特別室はスチームサウナです。高温のドライサウナを想定して選ばないでください。</li>
<li>水風呂が確認中の宿（INDIGO GEO HOUSE／LEMON FARM／NEST琵琶湖／SKY-HILLほか）は、冷まし方を予約前に公式へ確かめてください。サウナコテージ秋保の水風呂は12月から3月は休止します。</li>
<li>4人までの部屋は<a href="four-person-sauna-rooms.html">定員4名のサウナ付きの部屋19軒</a>、8名以上の棟は<a href="large-group-sauna-rooms.html">大人数で入るサウナは、貸し切りの棟で</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員5名のサウナ付きの部屋16軒 — 5人で泊まれる部屋だけ</a></h3><p>特集。対象客室の定員が最大5名と公式に確認できた部屋だけを集めました。水深1mの水風呂がある横瀬、氷入りの水風呂がある妙高、106㎡の城崎の特別室など、棟とヴィラ9軒・ホテルの客室7軒。サウナ室が2人用の神保町とスチームの城崎は、形の違いを明記しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/four-person-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
