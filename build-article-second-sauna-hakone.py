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

# ---------- 1. もう一つのサウナがある宿 ----------
SLUG1='second-sauna-rooms'
TITLE1='部屋のサウナのほかに、もう一つのサウナがある宿7軒｜貸切・個室の別枠と、部屋付きの形が2つある宿'
H1_1='部屋のサウナのほかに、もう一つのサウナがある宿7軒 — 1泊で熱の形を変えられる宿'
DESC1='掲載265軒のうち、対象客室のサウナに加えて、貸切・個室の別枠サウナや、形の違う部屋付きサウナが公式に確認できた7軒だけを紹介。仙台の個室サウナ7室、御殿場の1F貸切90℃、札幌の13階貸切、名古屋の宿泊者専用枠、武雄の館内3種と、部屋付きの形違い2軒（定山渓・岩泉）を分けて並べた。'
BODY1="""<p class="meta">掲載265軒のほとんどは、泊まる部屋や棟に付くサウナが1つです。この特集は例外で、対象客室のサウナのほかに「もう一つ」のサウナが公式情報で確認できた宿だけを集めました（2026年12月9日時点）。本編は、部屋の外に貸切・個室の別枠がある5軒と、部屋付きサウナの形自体が2つある2軒です。別枠側は予約制や宿泊者専用などの条件があるため、その点もあわせて書きます。</p>
<p class="lead">夕方、部屋のサウナで一度汗をかく。夕食のあと、今度は予約しておいた貸切の部屋で、違う熱にもう一度入る。同じ宿の中で熱の形が変わると、1泊の夜が2つの滞在に分かれます。</p>
<h2>部屋の外に、貸切・個室の別枠がある5軒</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城県仙台市）は、Saunaルーム9室の客室サウナ（全室ヒノキ仕様、チラー付き水風呂は常時12℃）に加えて、宿泊者限定の個室サウナが7室あり、24時間使える。部屋で入る回と個室で入る回を、夜と朝に分けられる組み立てだ。外気浴ではなく室内のインフィニティチェアで休む形も、客室側と揃っている。</p>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>（静岡県御殿場市）は、ペントハウスやサウナスイートに付くIn-room Sauna（SAUNAGE®）のほかに、1Fに貸切サウナ（90℃）がある。冷まし方も部屋と貸切で違い、貸切側の水風呂は15℃・水深90cmと数字まで公式に出ている。セルフロウリュは可と確認できている。</p>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>は、最上階に1室だけあるサウナ付プレミアツイン（HARVIA製ストーブ、約80℃で調整可）のほかに、13階に宿泊者専用・予約制の貸切個室サウナが1室ある。客室側の水風呂は公式の明記が確認できておらず、共用「＆SAUNA」は水風呂なし（シャワーブースのみ）と公式に書かれている。冷ます手段はシャワーが前提の宿として読んでほしい。</p>
<p><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（愛知県名古屋市・錦）は、サウナ付き客室（サウナ室90℃）のほかに、宿泊者専用のプライベートサウナが予約制である。貸切側の水風呂は13℃と冷たく、客室側の水風呂は確認中。ボタン式ロウリュができる点は客室側で確認できている。</p>
<p><a href="../hotel/ond-hotel.html">OND HOTEL</a>（佐賀県武雄市・武雄温泉）は、客室にサウナと水風呂を備えた特別な客室に加えて、館内に薪サウナ・スチームサウナ・プライベートサウナがある。乾いた熱、蒸気の熱、火の熱を同じ宿で渡り歩けるのは、この特集の中でもここだけだ。客室側のロウリュと外気浴は確認中としている。</p>
<h2>部屋付きサウナの形が2つある2軒</h2>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道札幌市・定山渓温泉）は、最上階13階・地上45mの特別室に2つの形がある。1302号室（72㎡）はガラス窓から朝日岳と渓谷を望む展望サウナ、1304号室（114㎡）は展望貸切サウナ「saunoa room」付き。どちらもセルフロウリュができ（rentoのフレグランス数種類）、水風呂はテラスの15〜20℃で、チラーは使っていないと公式に出ている。</p>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS（シンバルス）</a>（岩手県下閉伊郡岩泉町）は、客室タイプで熱の置き場所が変わる。客室「andtime」は室内サウナ、グランピングの2タイプはバレルサウナで、どちらも各棟・各室のプライベート設備として公式ページに明記されている。水風呂は公式のお部屋ページで明記を確認できていないため確認中。料金は5,500円〜／名（素泊まり・公式予約エンジンの基準価格）が確認できている。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>別枠の貸切・個室サウナは予約制の宿が大半です（アンドルームス札幌／BASE LAYER名古屋）。部屋のサウナと違い、枠が埋まれば入れません。</li>
<li>リッチモンドホテル仙台の個室サウナは宿泊者限定・24時間です。客室サウナ付きの部屋でなくても個室側は使えますが、客室側の水風呂（常時12℃）はSaunaルームの設備です。</li>
<li>アンドルームス札幌は共用側に水風呂がありません。水風呂ありの一巡が必須なら、他の5軒から選んでください。</li>
<li>「部屋にサウナがある宿」だけを広く見たい人は<a href="private-sauna-hotels.html">プライベートサウナのある宿</a>のまとめもどうぞ。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'もう一つのサウナがある宿',BODY1)

# ---------- 2. 箱根町 5軒 ----------
SLUG2='hakone-town-sauna-rooms'
TITLE2='箱根町のサウナ付きの宿5軒｜小涌谷・強羅・桃源台のRakuten STAYと仙石原の2軒、付くタイプと水の形で選ぶ'
H1_2='箱根町のサウナ付きの宿5軒 — 小涌谷・強羅・桃源台と仙石原で、付くタイプが違う'
DESC2='神奈川県足柄下郡箱根町の掲載5軒だけを紹介。小涌谷はGタイプを除く全客室、強羅はBタイプ、桃源台はAタイプにチラー付き水風呂と、水風呂の付く範囲が宿ごとに違う。仙石原は全室標準装備でロウリュ可の古今と、2室限定バレルサウナの風雅。風雅の水風呂は確認中、価格は記念プランの参考表示と明記した。'
BODY2="""<p class="meta">神奈川県足柄下郡箱根町の掲載は5軒です（2026年12月9日時点）。うち3軒はRakuten STAYで、残り2軒は仙石原にあります。この町の宿選びで先に見るべき点は立地よりも「どの客室タイプにサウナと水風呂が付くか」で、小涌谷・強羅・桃源台はタイプの範囲が1軒ずつ違います。そこを先に分けて並べました。ブランド全体の比較は<a href="hakone-rakuten-stay-sauna-rooms.html">箱根のRakuten STAY 3軒</a>にもあります。</p>
<p class="lead">夕方、強羅の坂を上がって部屋に着く。熱に入り、デッキで冷たい空気に触れてから湯に戻る。仙石原ではススキの原を見渡すテラスが外気浴の場所になる。同じ箱根町でも、谷と高原で夜の過ごし方が変わります。</p>
<h2>小涌谷・強羅・桃源台 — Rakuten STAYの3軒はタイプで分かれる</h2>
<p><a href="../hotel/rakuten-terrace-hakone-kowakudani.html">Rakuten STAY TERRACE 箱根小涌谷</a>は、Gタイプを除く全客室にサウナが付く。A/Bタイプはドライサウナ、その他は低温サウナと熱の種類がタイプで違い、水風呂はA/Bタイプにあり、外気浴はテラスで取れる。料金は4名タイプ46,000円〜（1室1泊・消費税・手配手数料込／運営会社公式発表）が確認できている。ロウリュは確認中。</p>
<p><a href="../hotel/rakuten-villa-hakone-gora.html">Rakuten STAY VILLA 箱根強羅</a>は、プライベートサウナと水風呂が付くのはBタイプ（B02〜B06・定員8名）だけ。水風呂のないタイプを選ぶと、この宿の売りは成立しない。外気浴のスペースは公式に案内されている。ロウリュは確認中で、公式の静的料金は取れていないため金額は書かない。</p>
<p><a href="../hotel/rakuten-villa-hakone-togendai.html">Rakuten STAY VILLA 箱根桃源台</a>は、全10室のうちAタイプにチラー付き水風呂とデッキが付き、サウナはマグマスパ式。セルフロウリュもできると確認できており、3軒の中では熱・水・休の材料が最もそろっている。裏を返せば、Aタイプ以外では水風呂の形が変わるため、予約はタイプ名まで見て決めてほしい。</p>
<h2>仙石原の2軒 — 全室標準装備と、2室限定のバレル</h2>
<p><a href="../hotel/sengokuhara-cocon.html">仙石原古今</a>は、全5室（フォレストビュースイート／テラススイート／ラグジュアリースイート）にプライベートサウナが標準装備で、セルフロウリュができる。水風呂は温度調整できるタイプがあり、外気浴はテラス。料金はフォレストビュースイート72,000円〜（公式の客室料金表記）が確認できている。タイプを選ばずにサウナが付く点が、Rakuten STAY 3軒との一番の違いだ。</p>
<p><a href="../hotel/hakone-fuga.html">箱根風雅</a>は、バレルサウナ（HARVIA製）と露天風呂が付く客室が2室限定（定員は洋室3名・和洋室4名）。外気浴はテラスで取れる。水風呂とロウリュは公式の明記が確認できていないため確認中とし、独立した水風呂を前提にしないでほしい。価格は記念プラン35,640円〜／1名（運営発表）が出ているが、プラン価格のため参考表示として扱う。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>強羅はBタイプ、桃源台はAタイプだけに水風呂が付きます。タイプ名を確認せずに予約すると、水のない一巡になることがあります。</li>
<li>小涌谷はGタイプにサウナが付きません。A/Bタイプはドライ、その他は低温サウナです。</li>
<li>箱根風雅のサウナ付き客室は2室だけです。水風呂は確認中のため、冷水浴が必須なら古今か桃源台のAタイプを先に見てください。</li>
<li>湯河原まで足を伸ばす場合は<a href="hakone-yugawara-sauna-rooms.html">箱根・湯河原で客室サウナ付きの宿を選ぶ</a>に7軒をまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'箱根町のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added_t=added_a=0
for slug,h1,blurb,sec,pat in [
  (SLUG1,H1_1,'特集。対象客室のサウナのほかに、貸切・個室の別枠や形の違う部屋付きサウナが公式確認できた7軒だけを集めました。','特集（',r'特集（(\d+)本）'),
  (SLUG2,H1_2,'エリア深掘り。箱根町の掲載5軒だけを集めました。小涌谷・強羅・桃源台はサウナと水風呂が付くタイプの範囲が1軒ずつ違い、仙石原は全室標準装備の古今と2室限定バレルの風雅です。','エリア深掘り（',r'エリア深掘り（(\d+)本）')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec_i=s.find(sec); i=s.find('<div class="card rv">', sec_i); assert i>=0, slug
        s=s[:i]+card+s[i:]
        if sec.startswith('特集'): added_t+=1
        else: added_a+=1
if added_t: s=bump(s, r'特集（(\d+)本）', added_t)
if added_a: s=bump(s, r'エリア深掘り（(\d+)本）', added_a)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added_t, added_a)
