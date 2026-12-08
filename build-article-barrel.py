#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='barrel-sauna-rooms'
TITLE='バレルサウナのある宿｜樽の熱に包まれる客室・ヴィラ33軒'
DESC='丸い樽の形をしたバレルサウナを備えた宿を、サウなお宿の掲載265軒から集めました。富士山を望むエストニア産バレル、薪で焚く宮古島のバレル、海辺のヒノキバレルまで、公式確認できた事実だけで紹介します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"バレルサウナのある宿 — 樽の熱に包まれる客室・ヴィラ33軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"バレルサウナのある宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
def fac(slug, name, text):
    return f'<p><a href="../hotel/{slug}.html">{name}</a> — {text}</p>\n'
MAIN="""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ バレルサウナのある宿</p>
<h1>バレルサウナのある宿</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。</p>
<p class="lead">丸い扉を開けると、樽の内側のカーブに沿って熱が回っています。天井が近い分、座った頭のまわりまで熱が届く。バレルサウナは形そのものが体験で、庭やテラスに置かれた一棟貸しの宿と相性がよく、サウなお宿の掲載でも33軒がこの形を選んでいます。木の産地、薪か電気か、水風呂までの距離——同じバレルでも中身は宿ごとに違います。</p>
<h2>関東地方・中部地方: 富士山を望むバレルと、温泉地の客室バレル</h2>
""" \
+ fac('fuji-villa-go','Fuji Private Villa 郷-GO-（河口湖）','屋外に本場エストニア産のプライベートバレルサウナがあり、パノラマガラス越しに富士山が見えます。水風呂もそろい、山を眺めたまま熱と冷たさを往復できます。') \
+ fac('atami-fuga','熱海風雅','2026年8月に開設した2室限定の客室「ツイン」（36.5㎡・定員3名）に、ロウリュ可のバレルサウナとジャグジー付き半露天風呂。温泉地のホテルの一室で樽に入る、少し珍しい組み合わせです。') \
+ fac('hakone-fuga','箱根風雅','HARVIA製のバレルサウナと露天風呂が付いた客室が2室。仙石原の空気の中で、樽の熱から露天の湯へ移れます。') \
+ fac('kusatsu-now','草津ナウリゾートホテル','「バレルサウナ＆露天風呂付」の客室が3タイプ計4室。草津の湯とバレルの熱を、同じ部屋で行き来できます。') \
+ fac('nasu-utopia','那須ユートピア','プライベートサウナルーム（定員最大4名）に専用バレルサウナと水風呂。貸切の部屋ごと熱を独占する形です。') \
+ fac('hotel-h365','HOTEL h365（茨城・結城）','Deluxeルームのバレルサウナは山梨県産桧100%の手作りで、ロウリュ可。屋外ジャグジーが隣にあり、1日2組限定です。桧の香りに包まれて温まったら、屋外のジャグジーで体を冷ます。部屋のテーマは「睡眠」なので、そのままベッドへ向かう流れが自然にできている。') \
+ fac('hotel-nuqu','HOTEL NUQU（愛知・弥富）','サウナスイートにロウリュ可のバレルサウナと「ととのいシャワー」。料金は公式料金表で15,990円〜と確認できています。') \
+ fac('grappa-namerikawa','Namerikawa Granvilla Grappa（富山・滑川）','全室にバレルサウナと水風呂があり、24時間いつでも入れます。時間を気にせず自分のリズムで回せる一軒です。') \
+ fac('higenos-gujo','一棟貸し sauna &amp; villa Higenos（岐阜・郡上）','一棟貸し・最大4名の専用バレルサウナ。郡上の山あいで、樽と水と外気を貸し切ります。温まったら川の水を引いた天然の水風呂へ、そのあとはインフィニティチェアで山あいの空気に身を任せる。1日1組だから、その往復を誰にも急かされない。') \
+ """<h2>淡路島と関西地方: 海のそばのヒノキバレルが集まる</h2>
""" \
+ fac('ocean-bridge-awaji','Ocean Bridge Awaji','明石海峡大橋を望む1日2組・最大8名の一棟貸し。ヒノキのバレルサウナと水風呂に、岩屋温泉の配湯とジャグジー付きプールまでそろいます。') \
+ fac('j-island-awaji','プライベートヴィラAWAJI ジェイアイランド','深さ1.1mの屋外大型プールのそばに国産ヒノキのバレルサウナ。熱のあと、そのままプールへ沈む動線です。') \
+ fac('marine-base-awaji','MARINE BASE AWAJI','瀬戸内海の目の前の一棟貸し（2〜6名）で、中庭にバレルサウナ。BBQ設備とキッチンがあり、夕方の海風の中で外気浴できます。') \
+ fac('scene88-awaji','淡路プライベートヴィラ SCENE88','24時間使える専用バレルサウナはセルフロウリュ可で、中庭にプライベートプール。夜中に熱がほしくなっても待つ必要がありません。') \
+ fac('yudo-awaji','みけつくに淡路島 湯導-yudo-','全3棟すべてに24時間使えるプライベートバレルサウナと専用水風呂、人工ラドン温泉の露天風呂まで。樽・水・湯の三点が棟ごとに完結します。') \
+ fac('boxy-awaji','THE BOXY AWAJI','テラスにバレルサウナとプールを備えた一棟貸し。料金は運営発表で1棟1泊90,000円〜（2〜4名・税込）と確認できています。') \
+ fac('fushio-kaku-yuzen','伏尾温泉 不死王閣 別邸 悠然（大阪）','一棟貸切の別邸に専用バレルサウナ。ロウリュで熱の強さを自分好みに寄せられる、温泉旅館の別邸です。') \
+ """<h2>中国地方・四国地方と東北地方: 1日1組の樽を貸し切る</h2>
""" \
+ fac('bayfront-villa-tamate','BAYFRONT VILLA TAMATE（徳島・阿南）','1日1組の一棟貸切で、国産ヒノキのバレルサウナと水風呂、海辺の外気浴。料金は44,000円〜／棟（4名利用時の換算）で確認できています。') \
+ fac('infinity-setouchi','INFINITY SETOUCHI（広島・佐木島）','瀬戸内の島の1日1組一棟貸しで、公式が「バレルサウナ付きゲストハウス」と掲げる一軒。ウッドデッキで島の風を受けます。') \
+ fac('sepia-hiruzen','SEPIA（岡山・蒜山）','一棟貸しコテージ専用のバレルサウナと屋外ジャグジー。公式料金表では2名様特別プラン39,400円〜（OFFシーズン平日）を確認できています。バレルで温まったあとは蒜山高原の空気で外気浴し、屋外ジャグジーの泡で温め直す。熱と冷ましと温め直しが、コテージの庭の中でひと続きになる。') \
+ fac('grandome-shimonoseki','グランドーム下関','全10棟のうち3棟限定で、客室にプライベートバレルサウナと水風呂、ととのいチェア。料金は67,200円〜で確認できています。') \
+ fac('cymbals-iwaizumi','CYMBALS（岩手・岩泉）','グランピング棟にバレルサウナ、室内サウナのandtimeも選べる複合型。料金は公式予約で5,500円〜／名（素泊まり）を確認できています。') \
+ fac('hibiki-no-yado','響きの宿（福島・須賀川）','直径10mドームと8名用バレルサウナ、水風呂を備えた最大25名のグランピング。大人数で樽を囲む使い方ができます。') \
+ fac('sauna-cottage-akiu','サウナコテージ秋保（宮城）','一棟貸切コテージ（最大5名）の専用バレルサウナ。秋保温泉の里山で、コテージの庭ごと熱の場になります。') \
+ """<h2>九州地方・沖縄: 薪のバレルと、プールを水風呂にするバレル</h2>
""" \
+ fac('the-panali-miyako','THE PANALI（宮古島）','薪で焚くバレルサウナ（ロウリュ可）と、天然湧き水の水風呂。1日1組のヴィラで、料金は158,400円〜（1泊2名・税込）で確認できています。') \
+ fac('zumi-terrace-miyako','ZUMI TERRACE うちなーみやリゾート宮古島','全12室にバレルサウナを完備し、デッキには露天テラスバス。部屋ごとに樽がある、宮古島でも数の多い一軒です。') \
+ fac('villa-motobu','The Pool &amp; Sauna Villa MOTOBU（沖縄・本部）','全7棟にバレルサウナを導入し、プライベートプールを水風呂代わりに使う設計。熱とプールの往復が棟の中で完結します。') \
+ fac('privatepool-villa-motobu','プライベートプールヴィラもとぶ','2棟限定で、プールサイドにバレルサウナ。同じ本部町でも、こちらはプールのすぐ脇に樽が立つ配置です。') \
+ fac('lequ-okinawa-chatan','レクー沖縄北谷スパ＆リゾート','ゴールドスイート全4室のテラスにバレルサウナとプライベートプール。リゾートホテルのスイートで樽に入る形です。') \
+ fac('crystal-villa-nanjo','クリスタルヴィラ南城','A〜Gの全7棟にサウナがあり、うち5棟はバレルサウナ。B〜G棟にはプライベートプールも付きます。') \
+ fac('rakuten-stay-house-amakusa','Rakuten STAY HOUSE 天草','全5棟オーシャンフロントで、客室専用のバレルサウナと水風呂。海を前にした棟ごとに樽があります。') \
+ fac('code-rooms-itoshima','CODE ROOMS ITOSHIMA（福岡・糸島）','テラスにバレルサウナと水風呂があり、ウッドデッキで外気浴。糸島の海に近いテラスで回す一軒です。') \
+ fac('star-seven-itoshima','Star-Seven糸島','2Fルーフトップにフィンランド式バレルサウナ（セルフロウリュ可）と外気浴スペース。屋上の開けた空の下で休めます。') \
+ fac('coral-resort-aoshima','CORAL RESORT VILLA aoshima（宮崎）','テラスにLOGS SAUNAのバレルサウナ（Harvia）。公式料金ページで通常シーズン18,000円〜／名（2〜4名利用時）、5〜6名利用時は16,000円〜／名と確認できています。') \
+ """<h2>バレルを選ぶときの見方</h2>
<ul class="check">
<li>熱の作り方: 薪（PANALI）は火の管理ごと体験になり、電気式はボタンひとつで安定します。ロウリュ可否も宿ごとに違います。</li>
<li>水の置き方: 専用水風呂がある宿（郷-GO-／湯導／天草ほか）と、プールやジャグジーで代用する宿（MOTOBU／ジェイアイランド）では、冷たさの質が変わります。</li>
<li>置き場所: テラス・中庭・屋上・客室内で、熱のあとの外気浴の景色が決まります。海の前か、山の中かもここで分かれます。</li>
</ul>
<p>バレル以外の形も含めた全体は<a href="../search/">施設検索</a>でサウナ種別から絞れます。ロウリュの基本は<a href="loyly-guide.html">客室サウナのロウリュガイド</a>、水風呂の見方は<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">バレルサウナのある宿 — 樽の熱に包まれる33軒</a></h3><p>テーマ特集。富士山を望むエストニア産バレル、薪で焚く宮古島のバレル、海辺のヒノキバレルまで、掲載33軒を地域別に紹介します。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/aomori-akita-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
