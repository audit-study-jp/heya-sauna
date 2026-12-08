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

# ---------- 仙台 ----------
SLUG1='sendai-city-sauna-rooms'
TITLE1='仙台のサウナ付きの宿2軒｜駅徒歩8分の12℃チラー付き客室と、秋保温泉の一棟貸しコテージ'
H1_1='仙台のサウナ付きの宿2軒 — 駅近ホテルの「12℃で待つ水風呂」と、温泉郷のコテージ'
DESC1='仙台市内で客室・棟のサウナが公式に確認できた2軒を紹介。仙台駅徒歩約8分、全Saunaルームにチラー常時12℃の水風呂とヒノキのサウナ室があるリッチモンドホテル仙台と、秋保温泉の一棟貸しでフィンランド式約80℃・ロウリュ可のサウナコテージ秋保。水風呂が冬に休止する点まで、そのまま書いています。'
BODY1="""<p class="meta">掲載は、仙台市内で客室または棟専用のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。街なかのホテルと、温泉郷の一棟貸し。形は正反対で、仙台で「部屋でととのう」なら、この2軒のどちらかを選ぶことになります。</p>
<p class="lead">仙台駅に着いて、歩いて8分。部屋の扉を閉めれば、ヒノキの熱と12℃の水がもう待っている。もう1軒は逆に、街を離れて秋保の温泉郷へ。一棟まるごと借りて、朝の光の中でロウリュをする。同じ仙台でも、夜の過ごし方はまったく違う。</p>
<h2>♨️ 水風呂は常時12℃、湯船まで部屋の中 — リッチモンドホテル仙台</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（青葉区花京院、JR仙台駅から徒歩約8分）のSaunaルームは計9室で、客室のサウナ室は全室ヒノキ仕様だ。全Saunaルームにチラー付き水風呂があり、常時12℃に保たれている。晩翠・花京院のタイプは湯船も別に備えた2槽構成で、水と湯を行き来できる。ととのいスペースにはインフィニティチェアが置かれ、花京院は2台ある。ロウリュはタイプで分かれていて、ロイヤルSaunaツイン〜花京院〜は iki ストーブでセルフロウリュ可、Saunaツイン〜晩翠〜は温度ダイヤルで80／90／100℃に調整できる。室内からテレビを眺めながら入れる作りも、このホテルらしい。さらに宿泊者限定の個室サウナ7室が24時間使えるので、客室と個室の二本立てで熱の回数を稼げる。出張の夜に、移動ゼロでこの密度はなかなかない。</p>
<h2>🌲 秋保温泉で一棟貸し、朝のロウリュまで — サウナコテージ秋保</h2>
<p><a href="../hotel/sauna-cottage-akiu.html">サウナコテージ秋保</a>（太白区・秋保温泉）は、コテージ全体を一棟貸しする宿で、定員は最大5名。サウナはフィンランド式の約80℃でロウリュができ、チラー付き水風呂と外気浴スペースがそろう。公式には朝のサウナの案内もあり、温泉郷の朝の空気の中で熱に入る使い方ができる。ただし大事な注意がひとつ。水風呂は12〜3月は休止と公式に明記されている。冬に「水までそろった一棟貸し」を期待して行くと肩透かしになるので、冬場は温泉と熱の組み合わせとして読んでほしい。この宿には当サイトの agoda 予約導線がないため、予約は公式の案内から確認することになる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>リッチモンドホテル仙台は、ロウリュ可否と水風呂・湯船の構成が客室タイプで変わります（花京院＝ロウリュ可／晩翠＝温度調整式）。予約時はタイプ名まで確認してください。</li>
<li>サウナコテージ秋保の水風呂は12〜3月に休止します。冬の利用では、水風呂なしを前提に計画してください。</li>
<li>秋保は agoda 導線がない宿です。料金と空きは公式の案内で確認してください。リッチモンドホテル仙台の料金は公式で静的に確認できていないため、この記事では金額を書いていません。</li>
<li>宮城県の他の宿は<a href="../area/tohoku.html">東北エリア</a>と<a href="hokkaido-tohoku-sauna-rooms.html">北海道・東北の特集</a>からも探せます。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'仙台のサウナ付きの宿',BODY1)

# ---------- 金沢 ----------
SLUG2='kanazawa-city-sauna-rooms'
TITLE2='金沢のサウナ付きの宿2軒｜全15室ホテルのフィンランド式スイートと、旅館の露天サウナ・スチーム'
H1_2='金沢のサウナ付きの宿2軒 — 新しいホテルのプライベートサウナと、老舗旅館の2つの形'
DESC2='金沢市内で客室のサウナが公式に確認できた2軒を紹介。全15室のHOTEL AO KANAZAWAは青スイート／兼六スイートにフィンランド式プライベートサウナ（記念プラン67,800円〜／室・朝食付き、対象期間〜2027年2月28日）。旅館つる幸は露天風呂内サウナのスイート「幸聚」と客内スチームの離れ「慈白」。水風呂が両軒とも未確認である点も明記しています。'
BODY2="""<p class="meta">掲載は、金沢市内で客室のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。どちらも「客室にサウナがある」宿ですが、片方は全15室の新しいホテルのスイート、もう片方は旅館の露天とスチーム。金沢らしい対比になりました。先に書いておくと、水風呂は両軒とも公式で確認できていません。</p>
<p class="lead">兼六園の近くのホテルで、スイートの扉の内側にフィンランド式の熱がある。もう1軒では、露天風呂の中にサウナがあり、湯に浸かる動線のまま熱へ入る。城下町の夜に、部屋から出ずに汗をかく選択肢は、この2軒だ。</p>
<h2>🏨 全15室・7タイプのうち、スイートにだけ熱がある — HOTEL AO KANAZAWA</h2>
<p><a href="../hotel/hotel-ao-kanazawa.html">HOTEL AO KANAZAWA</a>は全15室・7タイプのホテルで、プライベートサウナが付くのは青スイート／兼六スイートの2タイプ。サウナはフィンランド式と公式に出ていて、定員は最大3名だ。料金は運営会社の公式発表で、開業2周年記念プランが67,800円〜／室（1室2名利用時・朝食付き、宿泊対象期間は2026年9月1日〜2027年2月28日。当該発表に税込の明記はない）と確認できている。一方で、水風呂・ロウリュ・外気浴は公式客室ページに表記がなく未確認だ。「熱は部屋にある。水の形は着いてから」が正直な読み方になる。記念プランの期間が2027年2月28日までなので、この金額で考えたい人は早めの確認が要る。</p>
<h2>♨️ 露天風呂の中のサウナと、客内のスチーム — 旅館 つる幸</h2>
<p><a href="../hotel/tsuruko-kanazawa.html">旅館 つる幸</a>の形は2つある。スイート「幸聚」は露天風呂の中にサウナがあり、湯と熱が同じ露天の空間でつながっている。離れ「慈白」は客内にスチームサウナを備える形で、ドライな熱とは違う、湿った熱の入り方ができる。定員は最大4名。水風呂の公式明記は確認できておらず、幸聚は露天風呂そのものが外の空気に触れる場所になる。ロウリュはスチーム等の形のため対象外として記録している。新しいホテルの「プライベートサウナ」とは対極の、旅館の湯まわりに溶け込んだサウナだ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂は両軒とも公式で確認できていません。水風呂が必須なら、予約前に施設へ直接確かめてください（幸聚は露天風呂、AOは客室ページに水風呂の表記なし）。</li>
<li>HOTEL AO KANAZAWAの67,800円〜は記念プランの金額で、対象期間は2027年2月28日までです。税込の明記が発表にない点も含め、総額は予約画面で確認してください。</li>
<li>サウナが付くのは、AOは青スイート／兼六スイート、つる幸は幸聚／慈白だけです。他の客室タイプには付いていません。</li>
<li>石川県の宿は<a href="../area/chubu.html">中部エリア</a>からも探せます。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'金沢のサウナ付きの宿',BODY2)

# ---------- トップへカード追加 ----------
def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 (SLUG1, H1_1, 'エリア深掘り。仙台市内で客室・棟のサウナが確認できた2軒だけを集めました。仙台駅徒歩約8分で全Saunaルームにチラー常時12℃の水風呂があるリッチモンドホテル仙台と、秋保温泉の一棟貸しでロウリュ可のコテージ。水風呂が12〜3月に休止する点まで開示しています。'),
 (SLUG2, H1_2, 'エリア深掘り。金沢市内で客室のサウナが確認できた2軒だけを集めました。全15室ホテルのスイートにフィンランド式プライベートサウナがあるHOTEL AO KANAZAWAと、露天風呂内サウナと客内スチームを持つ旅館つる幸。水風呂が両軒とも未確認である点も明記しています。'),
]
added=0
for slug,h1,desc in cards:
    if slug in s: continue
    card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
    # エリア深掘りセクションの先頭カードの直前へ
    sec=s.find('エリア深掘り（')
    assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0, 'area card anchor not found'
    s=s[:i]+card+s[i:]; added+=1
if added:
    s=bump(s, r'エリア深掘り（(\d+)本）', added)
    io.open(p,'w',encoding='utf-8').write(s)
print('top cards added:', added)
