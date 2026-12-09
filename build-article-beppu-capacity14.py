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

# ---------- 1. 別府市 2軒 ----------
SLUG1='beppu-city-sauna-rooms'
TITLE1='別府市のサウナ付きの宿2軒｜鉄輪の全23棟低温サウナと、扇山の全14室離れ'
H1_1='別府市のサウナ付きの宿2軒 — 鉄輪の全23棟と、扇山の全14室離れ'
DESC1='大分県別府市に掲載は2軒だけ。鉄輪温泉の別館うみねは全23棟の完全独立型ヴィラに低温サウナ（最高70℃前後）・専用水風呂・ウッドデッキがそろい、扇山の春燈庵は全14室の離れにプライベートサウナと天然水の水風呂、源泉かけ流し温泉が付く。どちらも「どの棟・どの部屋でもサウナ付き」で、熱の温度と水の出どころが違う。'
BODY1="""<p class="meta">大分県別府市の掲載は2軒です（2026年12月9日時点）。由布院の1軒を除いた、別府市内だけの2軒を集めました。共通するのは「選んだ棟・部屋でサウナの有無が変わらない」ことです。違うのは熱の温度と、水の冷まし方です。</p>
<p class="lead">夕方、鉄輪の棟に着く。70℃前後の低温の熱に長く入り、棟の水風呂で冷まして、ウッドデッキに座る。扇山では離れのサウナから天然水の水風呂へ進み、源泉かけ流しの湯で温め直す。同じ別府でも、夜の進み方がまるで違います。</p>
<h2>鉄輪温泉 — 全23棟に低温サウナと水風呂の別館うみね</h2>
<p><a href="../hotel/annex-umine.html">別館うみね</a>（大分県別府市・鉄輪温泉）は、2025年9月開業の全23棟・完全独立型ヴィラで、全棟に低温サウナ、専用水風呂、露天風呂、内湯、ウッドデッキ、プライベートガーデン、キッチンが付く。サウナは最高70℃前後の中温で中学生以上が対象、セルフロウリュは公式予約導線のプラン説明で確認できている。源泉かけ流し温泉付きのオールインクルーシブ形式で、定員は最大6名。料金は公式の静的表示を確認できていないため金額は書かない。熱の強さではなく、長く入れる温度と棟の完結度で選ぶ宿だ。</p>
<h2>扇山 — 全14室の離れに天然水の水風呂がある春燈庵</h2>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（大分県別府市扇山）は、全14室が離れで、全室にプライベートサウナ、天然水の水風呂、源泉かけ流し温泉が付く。中庭付きの9室にはととのい椅子があるが、全室ではない点は明記しておく。セルフロウリュは公式の明記を確認できていないため確認中だ。定員は最大4名。料金は公式予約プラン一覧で10,000円〜／名（税込・素泊まり、お部屋おまかせプラン）まで確認できているが、最少利用人数が明記されていないため、2名利用時の合計はここでは確定しない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>別館うみねのサウナは最高70℃前後の低温タイプで、中学生以上が対象です。高温の熱を前提にしないでください。</li>
<li>春燈庵のととのい椅子は中庭付き9室だけです。椅子のある部屋を希望する場合は、予約時に中庭付きの室を選んでください。</li>
<li>春燈庵のロウリュは確認中です。ロウリュが必須なら、別館うみね（プラン説明で確認済み）か、予約前に宿への確認を挟んでください。</li>
<li>由布院の1軒も含めた見比べは<a href="beppu-yufuin-sauna-rooms.html">別府・由布院のサウナ付きの宿</a>、大分県全体は<a href="oita-sauna-rooms.html">大分で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'別府市のサウナ付きの宿',BODY1)

# ---------- 2. 定員14名以上 9軒 ----------
SLUG2='capacity-14plus-sauna-rooms'
TITLE2='定員14名以上のサウナ付きの宿9軒｜16名の一軒家から、洞窟サウナの棟まで'
H1_2='定員14名以上のサウナ付きの宿9軒 — 全員で泊まれる棟だけ'
DESC2='掲載265軒のうち、対象客室・棟の定員が公式に14名以上と確認できた9軒だけを紹介。大阪・天王寺と奈良・ならまちの16名、池田の15名、糸島・白良浜・奈良三条・彦根・京都・三豊の14名。水風呂とロウリュの確認状況、公式料金が出ている5軒の金額もそのまま書いた。'
BODY2="""<p class="meta">掲載265軒のうち、対象客室・棟の定員が14名以上と公式に確認できたのは9軒だけです（2026年12月9日時点）。全軒が一棟・一軒家単位の貸し方で、ホテルの客室型は1軒も入りません。大人数の旅行で「サウナ付きの棟に全員で泊まる」場合の候補は、この9軒に絞られます。</p>
<p class="lead">夜、16名の一軒家に全員が戻ってくる。熱に入る順番を決め、氷で冷やせる水風呂に浸かり、テラスで休む。奈良の町家では庭で、三豊の棟では洞窟のようなサウナ室で。人数が多いほど、棟の中だけで夜が完結するありがたさが増します。</p>
<h2>16名と15名 — いちばん大きな3軒</h2>
<p><a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a>（大阪府大阪市阿倍野区・天王寺）は、最大16名・4LDKの一軒家全体が対象で、プライベートサウナにアイスバス（氷で温度調整可）が付き、外気浴はテラス。料金は40,000円／泊〜と公式に出ている。</p>
<p><a href="../hotel/konjakuso-nara.html">今昔荘 奈良 ならまち -蒸風呂邸-</a>（奈良県奈良市・ならまち）は、一棟全体（最大16名・4寝室）に完全貸切の個室サウナと専用水風呂があり、外気浴は庭。料金は公式の静的表示を確認できていないため書かない。</p>
<p><a href="../hotel/fushio-kaku-yuzen.html">伏尾温泉 不死王閣 別邸 悠然</a>（大阪府池田市・伏尾温泉）は、別邸全体の一棟貸切（定員15名）で、専用バレルサウナでセルフロウリュができる。水風呂と外気浴は公式の明記を確認できていないため確認中とする。料金も未確認だ。</p>
<h2>14名の6軒 — 水の冷まし方で分かれる</h2>
<p><a href="../hotel/coco-villa-itoshima.html">COCO VILLA 糸島</a>（福岡県糸島市）は、ヴィラ全体（定員14名）にHARVIA製サウナとチラー付き水風呂があり、セルフロウリュもできる。外気浴は確認中、料金は未確認だ。</p>
<p><a href="../hotel/crystal-villa-shirarahama.html">クリスタルヴィラ白良浜ビーチ</a>（和歌山県白浜町）は、全5棟（A〜E棟・1棟貸し切り、定員14名）に棟専用サウナが付く。水風呂・ロウリュ・外気浴はいずれも確認中。料金は運営予約ポータルの棟別料金表で124,998円〜／棟（素泊まり・税込、最安はE棟）まで確認できている。</p>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（奈良県奈良市、JR奈良駅から徒歩7分）は、一棟貸し全体（最大14名・寝室4室）にプライベートサウナと専用水風呂がある。ロウリュと外気浴は確認中。料金は運営会社の公式発表で40,000円からと出ている。</p>
<p><a href="../hotel/lake-villa-chitose.html">LAKE villa CHITOSE</a>（滋賀県彦根市）は、182㎡のヴィラ全体（最大12〜14名）にプライベートサウナが付き、水風呂は専用プールを水風呂として使う形。ロウリュと外気浴は確認中。料金は運営予約ポータルで220,000円〜／棟（税込・ルームチャージ）と出ている。</p>
<p><a href="../hotel/root2-hotel-kyoto.html">THE ROOT2 HOTEL</a>（京都府京都市南区・東寺近く）は、1日1組限定の一棟全体（定員14名）に客室専用のフィンランド式サウナと天然水・湧水の水風呂がある。ロウリュと外気浴は確認中、料金は未確認だ。</p>
<p><a href="../hotel/tsumunagi-kitaken.html">積凪 KITAKEN棟</a>（香川県三豊市詫間町）は、一棟貸しのKITAKEN棟（定員14名）にフィンランド式の洞窟サウナと専用水風呂がある。ロウリュと外気浴は確認中。料金は公式に75,000円（税込）〜／2名と出ているため、大人数利用時の総額は人数条件を予約画面で確かめてほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>定員は「泊まれる人数」です。サウナ室に同時に入れる人数とは別なので、大人数の場合は入る順番の組み立てが要ります。同時利用が公式確認できた宿だけは<a href="pair-sauna-rooms.html">2人で一緒に入れるサウナ付きの宿</a>に分けています。</li>
<li>水風呂・ロウリュ・外気浴の確認状況は軒ごとに違います（白良浜は3点とも確認中、伏尾は水風呂・外気浴が確認中）。必須の設備がある場合は、各施設ページで対象棟の条件を確かめてください。</li>
<li>料金の単位は棟・泊・2名など軒ごとに違います。積凪の75,000円〜は2名条件の表示なので、14名利用の総額と混同しないでください。</li>
<li>定員8名以上という広い切り口は<a href="large-group-sauna-rooms.html">大人数で入るサウナ付きの宿</a>、家族・グループ全体は<a href="family-group-sauna-rooms.html">家族・子連れ・4人以上で泊まれるサウナ付きの宿</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'定員14名以上のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
# area card for beppu
if SLUG1 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG1}.html">{H1_1}</a></h3><p>エリア深掘り。別府市内の掲載2軒だけを集めました。鉄輪の全23棟低温サウナの別館うみねと、扇山の全14室離れの春燈庵です。</p></div>\n'
    sec_i=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
    s=s[:i]+card+s[i:]; s=bump(s, r'エリア深掘り（(\d+)本）', 1)
if SLUG2 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG2}.html">{H1_2}</a></h3><p>特集。対象客室・棟の定員が14名以上と公式確認できた9軒だけを集めました。16名の一軒家2軒、15名の別邸、14名の6軒です。</p></div>\n'
    sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
    s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
