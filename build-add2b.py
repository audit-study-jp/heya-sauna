#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第2便 本体: 15施設ページ化 + index/area/sitemap更新"""
import re, json, io
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
HEAD="""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
_src=open(BASE+'hotel/fav-lux-nagasaki.html',encoding='utf-8').read()
HEADER=_src[_src.index('<header'):_src.index('<main>')]
FOOTER=_src[_src.index('</main>')+len('</main>'):]
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。予約リンクは発行準備中のため、現在はプレースホルダです。公開時にここへ agoda のリンクを設置します。</p><span class="cta-pending">リンク発行準備中</span></div>'

def page(f):
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":f['name'],"url":f"https://saunaoyado.com/hotel/{f['slug']}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr_short']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area_slug']}.html"},{"@type":"ListItem","position":3,"name":f['name'],"item":f"https://saunaoyado.com/hotel/{f['slug']}.html"}]},ensure_ascii=False)
    spec=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes=''.join(f'<li>{n}</li>' for n in f['notes'])
    related=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{f['area_slug']}.html">{f['area']}の宿一覧</a><span class="sep">›</span><span class="current">{f['name']}</span></nav>
<h1>{f['name']}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{f['conclusion']}</p>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec}</table>
<h2>部屋でととのう時間</h2>
<ol>
{reasons}
</ol>
<h2>注意点</h2>
<ul class="check">{notes}</ul>
{CTA}
<h2>同じエリアのサウナ付き客室</h2><ul>{related}</ul><h2>スペックから読み解く滞在のポイント</h2>
<p>{f['point']}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{f['area_slug']}.html">{f['area']}の客室サウナ付きホテル一覧</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=f['slug'],ld1=ld1,ld2=ld2)+HEADER+main+FOOTER
    with io.open(BASE+'hotel/'+f['slug']+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',f['slug'])

F=[]
# --- Okinawa (candidates2) ---
F.append(dict(slug='onesuite-the-grand',name='One Suite THE GRAND プールヴィラスイート（沖縄・古宇利島）',title='One Suite THE GRAND プールヴィラスイート（古宇利島）｜洞窟サウナと水風呂の独立型ヴィラ',desc='沖縄県今帰仁村・古宇利島のOne Suite THE GRAND。プールヴィラスイート（全4室）に洞窟サウナ（フィンランド式・セルフロウリュ可）と奥の水風呂、プライベートインフィニティプールを備えることを公式確認ベースで掲載。',area='沖縄',area_slug='okinawa',addr_short='沖縄県国頭郡今帰仁村古宇利2451',conclusion='サウナがあるのは、新客室<strong>プールヴィラスイート（全4室）</strong>です。洞窟を思わせるサウナはフィンランド式でセルフロウリュに対応し、その奥に水風呂があります。古宇利島の高台に建つ美食宿の、独立型ヴィラです。',spec=[('対象客室','プールヴィラスイート（独立型ヴィラ・全4室）'),('広さ・定員','室内54.2㎡・サウナ15.9㎡／定員3名（運営発表）'),('サウナ種別','洞窟サウナ（フィンランド式）'),('セルフロウリュ','可（運営発表）'),('水風呂','あり（洞窟サウナの奥・運営発表）'),('外気浴・休憩','プライベートインフィニティプールあり。外気浴専用スペースの公式明記は確認中'),('所在地・アクセス','〒905-0406 沖縄県国頭郡今帰仁村古宇利2451'),('価格','開業記念プラン1室1泊149,300円〜（運営発表）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('洞窟の中で、蒸気を立てる。','サウナが「洞窟」という形をしている宿は全国でも珍しく、15.9㎡のサウナ空間そのものが滞在の主役になります。奥に水風呂があるため、熱のあとの動線も短い設計です。'),('古宇利島の高台、美食の宿のヴィラ。','本館は沖縄の恵みを仕立てる美食で知られる宿。その独立型ヴィラとして、食事とサウナの両方を目的にできる滞在が組めます。'),('プールまで、全部が部屋のもの。','プライベートインフィニティプールを備え（運営発表）、海を望む高台で水と熱を行き来できます。')],notes=['ご来館は中学生以上に限られます（公式サイト）。','プールヴィラスイートは2026年10月8日開業の新客室です（運営発表）。料金は開業記念プランの発表値で、通常料金は予約時にご確認ください。','サウナの仕様は運営発表ベースの確認です。最新の案内は公式サイトでご確認ください。'],point='古宇利大橋を渡った先の高台で、洞窟サウナの蒸気と奥の水風呂、そして目の前のインフィニティプールを行き来する——この宿の時間は、その往復でできています。本館の美食と合わせ、沖縄本島北部で「食べることと、ととのうこと」を同じ宿で完結させたい人に向く1軒です。',related=[('lequ-okinawa-chatan.html','レクー沖縄北谷スパ＆リゾート（北谷）'),('androoms-naha.html','ホテル・アンドルームス那覇ポート（那覇）'),('zumi-terrace-miyako.html','ZUMI TERRACE 宮古島')],official='https://onesuite.thegrand.jp/'))
F.append(dict(slug='villa-motobu',name='The Pool & Sauna Villa MOTOBU（沖縄・本部町）',title='The Pool & Sauna Villa MOTOBU（沖縄・本部町）｜全7棟にバレルサウナとプライベートプール',desc='沖縄県本部町のThe Pool & Sauna Villa MOTOBU。全7棟にバレルサウナを導入し、プライベートプールを水風呂として利用できることを公式・運営発表で確認。各棟160㎡・最大8名。',area='沖縄',area_slug='okinawa',addr_short='沖縄県国頭郡本部町新里115番地1',conclusion='サウナは<strong>全7棟</strong>にあります。バレルサウナを全棟へ導入したのは2026年3月の運営発表で、プライベートプールを水風呂代わりに使う案内も同じ発表にあります。各棟160㎡・最大8名の一棟貸しです。',spec=[('対象客室','全7棟（各棟160㎡）'),('広さ・定員','各棟160㎡／最大8名'),('サウナ種別','バレルサウナ（全棟・運営発表）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','独立槽の公式明記はなし。プライベートプールを水風呂として利用可（運営発表）'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','沖縄県国頭郡本部町新里115番地1'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('7棟すべて、という分かりやすさ。','「どの棟を選んでもサウナがある」ため、棟選びでサウナの有無を気にする必要がありません。グループの人数で棟を選べます。'),('プールが、そのまま水風呂になる。','熱のあとはプライベートプールへ。沖縄の気候では、プールとサウナの往復がこの宿の基本の過ごし方になります。'),('本部町という立地。','美ら海水族館方面の本島北部にあり、古宇利島のOne Suite THE GRANDと合わせて北部ラインの選択肢になります。')],notes=['水風呂の独立槽はありません（運営発表ではプールを水風呂として利用）。水温にこだわる場合は事前にご確認ください。','ロウリュの可否は公式確認が取れていないため「確認中」としています。'],point='160㎡の棟を丸ごと借りて、バレルサウナとプールを自分たちのペースで往復する。家族やグループで本島北部に泊まるなら、ホテルの大浴場型とはまったく違う滞在になります。水風呂はプール代用という割り切りも含めて、この宿の個性です。',related=[('onesuite-the-grand.html','One Suite THE GRAND（古宇利島）'),('lequ-okinawa-chatan.html','レクー沖縄北谷スパ＆リゾート（北谷）'),('zumi-terrace-miyako.html','ZUMI TERRACE 宮古島')],official='https://villa-motobu.com/'))
F.append(dict(slug='class-the-first',name='CLASS THE FIRST（沖縄・宮古島）',title='CLASS THE FIRST（宮古島）｜全ヴィラにプライベートサウナとプール',desc='沖縄県宮古島市のCLASS THE FIRST。全てのヴィラにプライベートサウナと広々としたプールを備えることを公式サイトで確認。Pool Villa Suite 150.20㎡／Queen\u2019s Villa Suite 212.94㎡の2タイプ。',area='沖縄',area_slug='okinawa',addr_short='沖縄県宮古島市',conclusion='公式サイトは<strong>「すべてのヴィラにプライベートサウナと広々としたプール」</strong>と明記しています。客室は150㎡超と212㎡超の2タイプで、宮古島の一棟貸しヴィラです。',spec=[('対象客室','全ヴィラ（Pool Villa Suite／Queen\u2019s Villa Suite）'),('広さ・定員','Pool Villa Suite 総面積150.20㎡・1〜4名／Queen\u2019s Villa Suite 総面積212.94㎡・1〜6名'),('サウナ種別','プライベートサウナ（全ヴィラ・公式明記）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中（プールの水風呂利用可否は要確認）'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','沖縄県宮古島市'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('全ヴィラ完備で、部屋選びに迷わない。','2タイプともサウナ付きのため、人数と広さだけで選べます。212㎡超のQueen\u2019sはグループ滞在にも耐える大きさです。'),('宮古島で2軒目の選択肢。','全室バレルサウナのZUMI TERRACEとは客室構成が異なり、宮古島でサウナ付きヴィラを比べられるようになりました。'),('プールとサウナが、部屋の標準装備。','離島のリゾートヴィラで、熱と水の両方がプライベート空間に揃っています。')],notes=['水風呂・ロウリュ・外気浴の仕様は公式サイトで確認できなかったため「確認中」としています。重視する場合は予約前に公式サイトでご確認ください。','所在地の番地は公式サイトで確認できなかったため市までとしています。'],point='宮古島のヴィラ選びで「サウナがあるか」を調べる手間が、この宿では要りません。全棟が前提として持っているからです。150㎡と212㎡、人数に合わせて広さを選ぶだけ——その分かりやすさが、この宿の一番の特徴だと編集部は見ています。',related=[('zumi-terrace-miyako.html','ZUMI TERRACE 宮古島'),('onesuite-the-grand.html','One Suite THE GRAND（古宇利島）'),('lequ-okinawa-chatan.html','レクー沖縄北谷スパ＆リゾート（北谷）')],official='https://classtheresort.jp'))
# --- Hokkaido ---
F.append(dict(slug='fav-lux-sapporo-susukino',name='FAV LUX 札幌すすきの（札幌）',title='FAV LUX 札幌すすきの｜70㎡・68㎡のサウナスイート、すすきののグループ向けホテル',desc='札幌市のFAV LUX 札幌すすきの。70㎡（定員6名）と68㎡（定員4名）の客室にサウナ付きスイートがあり、サウナ室用スピーカー・サウナハット等の備品を公式サイトで確認。2025年7月1日開業・全84室。',area='北海道地方',area_slug='hokkaido',addr_short='北海道札幌市中央区南6条西7丁目2-2',conclusion='サウナ付きは<strong>70㎡と68㎡のスイートタイプ</strong>です。公式サイトの客室備品にサウナ室用スピーカーとサウナハットがあり、運営発表では水風呂とジャグジーを備えるスイートと案内されています。すすきののグループ向けホテルです。',spec=[('対象客室','サウナ付きスイート（70㎡・68㎡タイプ）'),('広さ・定員','70㎡／定員6名、68㎡／定員4名。全84室'),('サウナ種別','プライベートサウナ（スイート）'),('セルフロウリュ','Harvia製ボタン式ロウリュストーブ（運営発表）'),('水風呂','あり（90cmの水風呂・冷水シャワー、運営発表）'),('外気浴・休憩','ととのいスペースあり（運営発表）'),('所在地・アクセス','〒060-0062 北海道札幌市中央区南6条西7丁目2-2／市営地下鉄「すすきの」駅4番出口から徒歩約10分（公式サイト）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('札幌の夜の中心で、部屋サウナ。','すすきので食事を楽しんだあと、部屋に戻ってそのまま熱へ入れる立地です。市電「東本願寺前」駅からは徒歩約3分（公式サイト）。'),('4〜6名で泊まれるスイート型。','札幌の既存の客室サウナはツイン中心で、大人数で使えるスイート型はこの宿が担います。キッチン付きで連泊にも向きます。'),('館内のBath＆Saunaも使える。','宿泊者専用の大浴場にはハイブリッドサウナと深さ90cmの水風呂、ととのいスペースがあります（公式サイト）。部屋と館内、気分で使い分けられます。')],notes=['サウナ付きは70㎡・68㎡のスイートタイプのみです。他の客室タイプには客室サウナの備品記載がありません。','チェックイン15:00／チェックアウト10:00（公式サイト）。'],point='FAV LUXは長崎・宮崎・鹿児島・飛騨高山と全国でサウナスイートを展開するシリーズで、札幌すすきの店はその北の拠点です。すすきのという立地と6名までの収容力を考えると、友人同士の札幌旅で「夜の締めに部屋サウナ」という使い方が一番しっくりきます。',related=[('androoms-sapporo.html','ホテル・アンドルームス札幌すすきの'),('dansetsu-sapporo.html','暖雪 札幌'),('biaclyn-hakodate.html','HOTEL BIACLYN HAKODATE（函館）')],official='https://fav-hotels.com/hotels/lux/sapporosusukino/'))
# --- Chubu ---
F.append(dict(slug='tovilla-niigata-honcho',name='TOVILLA STAY 新潟本町（新潟市）',title='TOVILLA STAY 新潟本町｜スイートルームにプライベートサウナ、全6室のヴィラ型宿',desc='新潟市中央区のTOVILLA STAY 新潟本町。全6室のヴィラ型施設で、スイートルーム（room E・F、各定員10名）にプライベートサウナと外気浴を備えることを運営発表で確認。2026年5月30日開業。',area='中部地方',area_slug='chubu',addr_short='新潟県新潟市中央区本町通6番町1117-1',conclusion='サウナがあるのは<strong>スイートルーム（room E・F）</strong>です。各定員10名の部屋にプライベートサウナがあり、外気浴まで含めた体験ができると運営発表にあります。新潟市内の、本町通に建つ全6室のヴィラ型宿です。',spec=[('対象客室','スイートルーム（room E・F）'),('広さ・定員','各定員10名（運営発表）。全6室'),('サウナ種別','プライベートサウナ'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','あり（スイートルーム・運営発表）'),('所在地・アクセス','新潟県新潟市中央区本町通6番町1117-1'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('新潟市内で、10名が入れる部屋サウナ。','県内では月岡温泉の華鳳が旅館型の代表で、市街地の大人数ヴィラ型はこの宿が初めての掲載です。'),('本町という、歩ける立地。','商店街の残る本町通にあり、新潟駅方面の観光や食事と組み合わせやすい場所です。'),('2026年開業の新しさ。','2026年5月30日グランドオープンの施設で、設備は現行仕様です（運営発表）。')],notes=['サウナ付きはスイートルーム（E・F）のみです。他の客室では公式確認が取れていません。','水風呂とロウリュの仕様は公式確認が取れていないため「確認中」としています。'],point='新潟でサウナ付きの部屋を探すと、これまでは温泉地の旅館に寄りがちでした。市内の商店街に10名定員のヴィラ型ができたことで、食事は街で、締めは部屋のサウナで、という組み立てができるようになっています。',related=[('kahou-tsukioka.html','新潟月岡温泉 白玉の湯 華鳳'),('hotel-soboku.html','HOTEL SOBOKU（妙高）'),('satoyama-jujo-sen.html','里山十帖 THE HOUSE SEN（十日町）')],official='https://niigata-honcho.tovilla-stay.jp'))
F.append(dict(slug='hotel-nuqu',name='HOTEL NUQU（愛知・弥富）',title='HOTEL NUQU（愛知・弥富）｜サウナスイートのバレルサウナと、ととのいシャワー',desc='愛知県弥富市のHOTEL NUQU。サウナスイートにバレルサウナ（ロウリュ可）と、ととのいシャワー、リクライニングチェアでの外気浴を備えることを運営発表で確認。',area='中部地方',area_slug='chubu',addr_short='愛知県弥富市',conclusion='サウナがあるのは<strong>サウナスイート</strong>です。バレルサウナはロウリュができ、熱のあとは「ととのいシャワー」で冷やし、リクライニングチェアで外気浴——という流れが運営発表に明記されています。',spec=[('対象客室','サウナスイート'),('広さ・定員','公式で確認中'),('サウナ種別','バレルサウナ'),('セルフロウリュ','可（運営発表）'),('水風呂','独立槽の公式明記はなし（ととのいシャワーあり）'),('外気浴・休憩','あり（リクライニングチェア・運営発表）'),('所在地・アクセス','愛知県弥富市'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('「ととのいシャワー」という割り切り。','水風呂の槽ではなくシャワーで冷やす設計は、バレルサウナのコンパクトなスイートには合理的な組み合わせです。'),('愛知では貴重な客室バレルサウナ。','名古屋市内のホテル型とは別に、弥富という郊外立地で一棟感覚に近い静けさがあります。'),('外気浴までが設計されている。','リクライニングチェアでの外気浴が公式に案内されており、熱→冷→休憩の一巡が部屋で完結します。')],notes=['水風呂は独立槽ではなく、ととのいシャワーでのクールダウンです。水温・水深にこだわる場合はご留意ください。','広さ・定員・所在地の番地は公式確認が取れていないため、予約時に公式サイトでご確認ください。'],point='水風呂がないことを欠点と見るか、シャワーで十分と見るか——この宿は後者の割り切りがはっきりしています。バレルサウナの熱とロウリュの蒸気を主役にしたい人には、むしろ迷いのない選択肢です。',related=[('base-layer-nagoya.html','BASE LAYER HOTEL NAGOYA NISHIKI'),('hotel-hoqa.html','HOTEL HOQA 花色の湯（名古屋）'),('cova-kakuda.html','COVA KAKUDA（三重・伊勢志摩）')],official='https://www.nuqu.jp/'))
F.append(dict(slug='il-azzurri',name='Il Azzurri（静岡・西伊豆）',title='Il Azzurri（西伊豆）｜プライベートサウナと水風呂、温泉露天風呂付き客室',desc='静岡県西伊豆町のIl Azzurri。「プライベートサウナ＋温泉露天付客室」にサウナと水風呂、温泉露天風呂を備え、バレルサウナ付き2室はセルフロウリュ可であることを公式サイトで確認。',area='中部地方',area_slug='chubu',addr_short='静岡県賀茂郡西伊豆町',conclusion='対象は<strong>「プライベートサウナ＋温泉露天付客室」</strong>です。公式サイトは、サウナと水風呂、温泉露天風呂を備えた客室と案内しています。バレルサウナ付きの2室はセルフロウリュができます。',spec=[('対象客室','プライベートサウナ＋温泉露天付客室（バレルサウナ付き2室）'),('広さ・定員','公式で確認中'),('サウナ種別','プライベートサウナ／バレルサウナ'),('セルフロウリュ','可（バレルサウナ付き客室・公式サイト）'),('水風呂','あり'),('外気浴・休憩','あり'),('所在地・アクセス','静岡県賀茂郡西伊豆町'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('サウナ、水風呂、温泉露天が全部そろう。','熱→水→外気浴の一巡に加えて、仕上げに温泉露天風呂へ入れる客室構成は伊豆でも限られます。'),('西伊豆の夕景と合わせる。','駿河湾に沈む夕日で知られる西伊豆町で、外気浴の時間帯まで景色が続きます。'),('バレルサウナの丸い熱。','2室はバレル型でセルフロウリュ可。蒸気の回り方が箱型とは違う、包まれるような熱感です。')],notes=['対象はプライベートサウナ付き客室のみです。予約時は客室タイプをご確認ください。','広さ・定員は公式確認が取れていないため、予約時にご確認ください。'],point='伊豆のサウナ付き客室は東伊豆・熱海側に寄っていましたが、西伊豆にも「サウナ＋水風呂＋温泉露天」が揃う1軒が加わりました。夕景の時間に外気浴を合わせるのが、この宿の一番贅沢な使い方だと考えます。',related=[('ishinoya-atami.html','ISHINOYA 熱海'),('edit-seven-gotemba.html','edit x seven Fuji Gotemba（御殿場）'),('awaumi-kawaguchiko.html','AWAUMI富士河口湖リゾート')],official='https://ilazzurri.by-onko-chishin.com/'))
F.append(dict(slug='sauna-villa-tamayura',name='サウナヴィラ玉響（岐阜・養老）',title='サウナヴィラ玉響（岐阜・養老）｜地下水の水風呂まで一続き、1日1組の貸切ヴィラ',desc='岐阜県養老町のサウナヴィラ玉響。サウナ・地下水の水風呂・外気浴がつながる設計の1日1組貸切ヴィラであることを公式サイトで確認。平日総額88,000円（公式）。',area='中部地方',area_slug='chubu',addr_short='岐阜県養老郡養老町',conclusion='ここは<strong>1日1組の貸切ヴィラ全体</strong>が対象です。公式サイトは「サウナ・地下水の水風呂・外気浴がつながる設計」と説明しており、動線そのものがこの宿の売りです。',spec=[('対象客室','ヴィラ全体（1日1組貸切）'),('広さ・定員','公式で確認中'),('サウナ種別','プライベートサウナ（貸切）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','あり（地下水）'),('外気浴・休憩','あり（サウナ・水風呂と一続きの設計）'),('所在地・アクセス','岐阜県養老郡養老町'),('価格','平日総額88,000円（公式サイト）'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('地下水の水風呂。','養老の地下水を引いた水風呂は、チラーとは違うまろやかな冷たさが期待できます。'),('動線が「つながる」設計。','サウナから水風呂、外気浴までの移動が短く、熱が冷めないうちに次へ移れます。貸切だからこそ可能な設計です。'),('1日1組の静けさ。','他の客の時間を気にせず、自分たちのタイミングだけで何巡でも回せます。')],notes=['価格は公式サイトの平日総額88,000円です。休日・人数で変わるため予約時にご確認ください。','ロウリュの可否は公式確認が取れていないため「確認中」としています。'],point='貸切ヴィラ型の強みは設備の豪華さより「誰にも合わせなくていい」ことにあります。玉響はそこに地下水の水風呂という土地の個性が乗っていて、養老という場所でなければ成立しない1軒になっています。',related=[('higenos-gujo.html','一棟貸し sauna & villa Higenos（郡上）'),('fav-lux-hida-takayama.html','FAV LUX 飛騨高山'),('base-layer-nagoya.html','BASE LAYER HOTEL NAGOYA NISHIKI')],official='https://saunavillatamayura.hp.peraichi.com/'))
F.append(dict(slug='hotel-soboku',name='HOTEL SOBOKU（新潟・妙高）',title='HOTEL SOBOKU（妙高）｜全9棟にプライベートサウナ、氷入りの水風呂とテラス',desc='新潟県妙高市のHOTEL SOBOKU。全9棟にプライベートサウナを備え、氷入り水風呂、テラスでの外気浴、よもぎパックのセルフロウリュがあることを公式サイトで確認。',area='中部地方',area_slug='chubu',addr_short='新潟県妙高市',conclusion='サウナは<strong>全9棟</strong>にあります。水風呂には氷が入り、外気浴はテラスで。セルフロウリュにはよもぎパックを使うという、妙高の宿らしい仕様が公式サイトに並んでいます。',spec=[('対象客室','全9棟'),('広さ・定員','公式で確認中'),('サウナ種別','プライベートサウナ（全棟）'),('セルフロウリュ','可（よもぎパック・公式サイト）'),('水風呂','あり（氷入り）'),('外気浴・休憩','あり（テラス）'),('所在地・アクセス','新潟県妙高市'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('氷入りの水風呂。','「氷入り」と公式に書ける宿はそう多くありません。雪国の水の冷たさに、さらに氷を足す本気度です。'),('よもぎパックのロウリュ。','アロマ水ではなく、よもぎパックで蒸気を立てる方式。妙高の山の香りがサウナ室に広がります。'),('全棟完備の安心感。','9棟すべてにサウナがあるため、棟選びは景色と広さで決められます。')],notes=['広さ・定員は公式確認が取れていないため、予約時にご確認ください。','冬季は積雪地域です。アクセスは公式サイトで最新状況をご確認ください。'],point='氷入りの水風呂とよもぎのロウリュ——どちらも「その土地のものでととのう」という一貫した考え方が見えます。妙高高原のサウナイン新潟妙高高原と合わせて、妙高は客室サウナの密度が高いエリアになってきました。',related=[('tovilla-niigata-honcho.html','TOVILLA STAY 新潟本町'),('kahou-tsukioka.html','新潟月岡温泉 白玉の湯 華鳳'),('satoyama-jujo-sen.html','里山十帖 THE HOUSE SEN（十日町）')],official='https://hotel-soboku.com/'))
F.append(dict(slug='satoyama-jujo-sen',name='里山十帖 THE HOUSE SEN（新潟・十日町）',title='里山十帖 THE HOUSE SEN（十日町）｜古民家に2つのサウナと地下水かけ流しの水風呂',desc='新潟県十日町市の里山十帖 THE HOUSE SEN。1日1組の古民家に建物内と屋外の計2サウナがあり、各サウナに地下水かけ流しの水風呂（夏期約16〜17℃）を備えることを公式サイトで確認。',area='中部地方',area_slug='chubu',addr_short='新潟県十日町市',conclusion='対象は<strong>1日1組の古民家「THE HOUSE SEN」全体</strong>です。サウナは建物内と屋外の2か所にあり、それぞれに地下水かけ流しの水風呂が付きます。セルフロウリュも可能です。',spec=[('対象客室','THE HOUSE SEN（1日1組・古民家一棟）'),('広さ・定員','公式で確認中'),('サウナ種別','プライベートサウナ2か所（建物内＋屋外）'),('セルフロウリュ','可（公式サイト）'),('水風呂','あり（地下水かけ流し・夏期約16〜17℃）'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','新潟県十日町市'),('価格','4名時1名17,069円〜（運営発表）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('1棟に、サウナが2つ。','室内と屋外で熱の質が違う2サウナを行き来できる古民家は、全国でも例が少ない構成です。'),('地下水かけ流しの水風呂。','夏期で約16〜17℃という数字が公式に出ています。かけ流しのため、入り続けても水が温まりにくいのが利点です。'),('里山十帖の世界観の中で。','松之山の里山に根ざした宿づくりで知られる里山十帖の一棟として、食事と里山の時間ごと滞在を設計できます。')],notes=['価格は運営発表の4名利用時の1名料金です。人数・季節で変わります。','外気浴専用スペースの公式明記は確認できていないため「確認中」としています。'],point='古民家にサウナを「付ける」のではなく、室内と屋外に2つ置いて地下水の水風呂まで用意する——里山十帖の本気は、その過剰さにあります。十日町の雪と里山の景色の中でととのう体験は、都市型の客室サウナとは別物です。',related=[('hotel-soboku.html','HOTEL SOBOKU（妙高）'),('tovilla-niigata-honcho.html','TOVILLA STAY 新潟本町'),('kahou-tsukioka.html','新潟月岡温泉 白玉の湯 華鳳')],official='https://satoyama-jujo.com/thehouse/'))
F.append(dict(slug='rakuten-stay-villa-kawaguchiko-mori',name='Rakuten STAY VILLA 富士河口湖の森（山梨・河口湖）',title='Rakuten STAY VILLA 富士河口湖の森｜各室にドライサウナと人工温泉の浴室',desc='山梨県富士河口湖町のRakuten STAY VILLA 富士河口湖の森。各室にドライサウナと人工温泉の浴室を完備することを公式サイトで確認。河口湖エリアのヴィラ型施設。',area='中部地方',area_slug='chubu',addr_short='山梨県南都留郡富士河口湖町',conclusion='公式サイトは<strong>「各室にドライサウナ、人工温泉の浴室を完備」</strong>と明記しています。全室が対象のため、部屋タイプでサウナの有無が変わらないヴィラです。',spec=[('対象客室','各室（全室）'),('広さ・定員','公式で確認中'),('サウナ種別','ドライサウナ（各室）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','山梨県南都留郡富士河口湖町'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('全室ドライサウナの分かりやすさ。','Rakuten STAYの無人チェックイン型ヴィラで、サウナが標準装備になっています。'),('人工温泉の浴室とセット。','サウナのあとは浴室の人工温泉へ。熱と湯の両方を部屋で済ませられます。'),('河口湖の選択肢が増える。','AWAUMI富士河口湖リゾート、天空の温泉ヴィラ紬と合わせて、河口湖は客室サウナの集積地になっています。')],notes=['水風呂・ロウリュ・外気浴の公式明記は確認できていないため「確認中」としています。','温泉は公式表記のとおり人工温泉です。'],point='河口湖エリアは富士山を望むヴィラ型の客室サウナが次々に増えています。この宿はドライサウナ＋人工温泉という、シンプルで扱いやすい組み合わせが持ち味です。',related=[('awaumi-kawaguchiko.html','AWAUMI富士河口湖リゾート'),('tsumugi-kawaguchiko.html','天空の温泉ヴィラ紬 河口湖'),('grandome-oshino.html','グランドーム富士忍野 ヴィラフォレスタ')],official='https://stay.rakuten.co.jp/villa/fuji-kawaguchiko-forest/'))
F.append(dict(slug='tsumugi-kawaguchiko',name='天空の温泉ヴィラ紬 河口湖（山梨・河口湖）',title='天空の温泉ヴィラ紬 河口湖｜全5棟にプライベートサウナと天然温泉露天風呂',desc='山梨県富士河口湖町の天空の温泉ヴィラ紬 河口湖。全5棟にプライベートサウナと天然温泉露天風呂を備え、ロウリュ対応であることを公式サイトで確認。',area='中部地方',area_slug='chubu',addr_short='山梨県南都留郡富士河口湖町',conclusion='サウナは<strong>全5棟</strong>にあります。プライベートサウナはロウリュ対応で、各棟には天然温泉の露天風呂も付きます。「天空」の名のとおり、高台の景色が売りのヴィラ群です。',spec=[('対象客室','全5棟'),('広さ・定員','公式で確認中'),('サウナ種別','プライベートサウナ（ロウリュ対応）'),('セルフロウリュ','可（ロウリュ対応・公式サイト）'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','天然温泉露天風呂あり。外気浴専用スペースの公式明記は確認中'),('所在地・アクセス','山梨県南都留郡富士河口湖町'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('天然温泉の露天風呂が各棟に。','サウナの仕上げに天然温泉へ入れるのは、人工温泉の施設との明確な違いです。'),('ロウリュ対応のプライベートサウナ。','全5棟ともロウリュができるため、蒸気の強さを自分で調整できます。'),('高台からの富士山と河口湖。','「天空の温泉ヴィラ」の名は立地そのもので、外気浴の景色まで含めた滞在です。')],notes=['水風呂の公式明記は確認できていないため「確認中」としています。水風呂重視の場合は事前にご確認ください。','広さ・定員は公式確認が取れていないため、予約時にご確認ください。'],point='河口湖のヴィラ群の中でも、紬は「天然温泉の露天風呂付き」という点で一線を画します。サウナで熱を入れて、温泉で締める。日本の宿らしい一巡が、棟の中で完結します。',related=[('awaumi-kawaguchiko.html','AWAUMI富士河口湖リゾート'),('rakuten-stay-villa-kawaguchiko-mori.html','Rakuten STAY VILLA 富士河口湖の森'),('grandome-oshino.html','グランドーム富士忍野 ヴィラフォレスタ')],official='https://global-stays.jp/tsumugi/'))
F.append(dict(slug='grandome-oshino',name='グランドーム富士忍野 ヴィラフォレスタ（山梨・忍野）',title='グランドーム富士忍野 ヴィラフォレスタ｜ヴィラ専用の薪サウナと専用コールドプランジ',desc='山梨県忍野村のグランドーム富士忍野 ヴィラフォレスタ。ヴィラ専用の薪サウナ（セルフロウリュ可）と専用コールドプランジ、屋外クーリングエリアがあることを公式サイトで確認。サウナは敷地内の専用小屋。',area='中部地方',area_slug='chubu',addr_short='山梨県南都留郡忍野村',conclusion='サウナは客室の中ではなく、<strong>ヴィラの敷地内にある専用小屋の薪サウナ</strong>です。セルフロウリュができ、専用のコールドプランジ（冷水浴）と屋外のクーリングエリアが続きます。この正直な区別を含めて掲載します。',spec=[('対象客室','ヴィラフォレスタ（ヴィラ専用サウナ）'),('広さ・定員','公式で確認中'),('サウナ種別','薪サウナ（ヴィラ敷地内の専用小屋・2026年10月10日導入）'),('セルフロウリュ','可（公式サイト）'),('水風呂','専用コールドプランジあり'),('外気浴・休憩','屋外クーリングエリアあり'),('所在地・アクセス','山梨県南都留郡忍野村'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('薪の熱は、電気と違う。','薪ストーブの遠赤外線と炎の揺らぎは、グランピング施設ならではの体験です。忍野の澄んだ空気の中で外気浴まで続きます。'),('専用コールドプランジ付き。','サウナ小屋のすぐそばに冷水浴があり、熱→冷→屋外休憩の動線が敷地内で完結します。'),('富士山の伏流水の里、忍野で。','忍野八海で知られる村の立地で、観光とサウナを同じ日に組めます。')],notes=['サウナは客室内ではなく、ヴィラ敷地内の専用小屋です（公式サイト）。客室直結型を探している場合はご留意ください。','薪サウナは2026年10月10日導入の設備です（公式サイト）。'],point='当サイトは「客室にサウナがある宿」を軸にしていますが、このヴィラフォレスタは「そのヴィラの客だけが使う専用サウナ小屋」という形です。線引きを曖昧にせず、その形の良さ——薪の熱と庭の冷水——を評価して掲載しました。',related=[('tsumugi-kawaguchiko.html','天空の温泉ヴィラ紬 河口湖'),('awaumi-kawaguchiko.html','AWAUMI富士河口湖リゾート'),('rakuten-stay-villa-kawaguchiko-mori.html','Rakuten STAY VILLA 富士河口湖の森')],official='https://en.glamping-oshino.com/spa-sauna/'))
F.append(dict(slug='sauna-villa-zen',name='SAUNA VILLA 然（長野・長野市）',title='SAUNA VILLA 然（長野市）｜HARVIA製客室サウナと水風呂、外気浴デッキ、24時間利用可',desc='長野県長野市のSAUNA VILLA 然。スイート／ジュニアスイートにHARVIA製客室サウナ（セルフロウリュ可）と水風呂、外気浴デッキを備え、24時間利用できることを公式サイトで確認。',area='中部地方',area_slug='chubu',addr_short='長野県長野市',conclusion='サウナがあるのは<strong>スイートとジュニアスイート</strong>です。HARVIA製の客室サウナはセルフロウリュができ、水風呂と外気浴デッキまでが部屋の設備として揃い、24時間いつでも入れます。',spec=[('対象客室','スイート／ジュニアスイート'),('広さ・定員','公式で確認中'),('サウナ種別','客室サウナ（HARVIA製）'),('セルフロウリュ','可（公式サイト）'),('水風呂','あり'),('外気浴・休憩','あり（外気浴デッキ）'),('所在地・アクセス','長野県長野市'),('利用時間','24時間利用可（公式サイト）'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('24時間、という自由。','チェックイン直後でも、夜中でも、朝でも。時間を気にせず熱へ入れるのは客室サウナの最大の利点で、この宿はそれを公式に保証しています。'),('HARVIA製ストーブの安定感。','フィンランドの代表的メーカーのストーブで、セルフロウリュの蒸気も安定しています。'),('水風呂とデッキまで一式。','熱・水・外気浴の三点が部屋に揃い、途中で館内施設へ移動する必要がありません。')],notes=['対象はスイート／ジュニアスイートです。他の客室タイプは予約時にご確認ください。','広さ・定員は公式確認が取れていないため、予約時にご確認ください。'],point='長野市内で「部屋サウナが24時間」という条件は、ビジネスでも観光でも効きます。善光寺参りの前日の夜、仕事終わりの深夜——使う場面を選ばないのが、この宿の実用的な強さです。',related=[('essence-karuizawa.html','ESSENCE KARUIZAWA（軽井沢）'),('sui-hakuba.html','Lakeside villa SUI HAKUBA（大町）'),('the-hive-tateyama.html','The Hive（立山）')],official='https://villazen.jp/'))
F.append(dict(slug='sui-hakuba',name='Lakeside villa SUI HAKUBA（長野・大町）',title='Lakeside villa SUI HAKUBA｜全3棟にプライベートサウナ、青木湖畔のヴィラ',desc='長野県大町市のLakeside villa SUI HAKUBA。全3棟の各ヴィラにプライベートサウナ（定員4名）を備え、ロウリュ対応であることを公式サイト・運営発表で確認。',area='中部地方',area_slug='chubu',addr_short='長野県大町市',conclusion='サウナは<strong>全3棟すべて</strong>にあります。各ヴィラのプライベートサウナは定員4名で、ロウリュに対応します。青木湖のほとり、白馬エリアの入口にあたる大町市のヴィラです。',spec=[('対象客室','全3棟（各ヴィラ）'),('広さ・定員','サウナ定員4名。ヴィラの定員は公式で確認中'),('サウナ種別','プライベートサウナ'),('セルフロウリュ','可（ロウリュ対応・運営発表）'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','長野県大町市（青木湖畔）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('湖畔という環境ごと、サウナのうち。','青木湖の静かな水辺に建つヴィラで、外に出ればそのまま湖の空気です。白馬のスキー・登山の拠点にもなります。'),('4名で入れるプライベートサウナ。','カップル専用ではない大きさで、家族や友人同士で熱を共有できます。'),('全棟完備で棟選びが自由。','3棟ともサウナ付きのため、空き状況と人数で選べます。')],notes=['水風呂・外気浴の公式明記は確認できていないため「確認中」としています。','ヴィラ全体の定員は公式確認が取れていないため、予約時にご確認ください。'],point='白馬エリアの客室サウナはスキーリゾート型のホテルが中心でしたが、青木湖畔の一棟貸しは「湖の静けさ」が主役です。アクティビティのあとの回復にも、ただ湖を眺める滞在にも、サウナが自然に入ってきます。',related=[('essence-karuizawa.html','ESSENCE KARUIZAWA（軽井沢）'),('sauna-villa-zen.html','SAUNA VILLA 然（長野市）'),('the-hive-tateyama.html','The Hive（立山）')],official='https://www.tobira-group.com/sui/'))

for f in F: page(f)
print('pages done', len(F))

# ---------- index.html ----------

idx=open(BASE+'index.html',encoding='utf-8').read()
idx=idx.replace('全国63軒（個別ページ62軒＋補欠掲載1軒）','全国78軒（個別ページ77軒＋補欠掲載1軒）')
idx=idx.replace('全62軒（＋補欠掲載1軒）','全77軒（＋補欠掲載1軒）')
idx=idx.replace('<span class="badge">6軒</span><h3><a href="area/hokkaido.html">北海道地方</a>','<span class="badge">7軒</span><h3><a href="area/hokkaido.html">北海道地方</a>')
idx=idx.replace('<span class="badge">13軒</span><h3><a href="area/chubu.html">中部地方</a>','<span class="badge">24軒</span><h3><a href="area/chubu.html">中部地方</a>')
idx=idx.replace('<span class="badge">3軒</span><h3><a href="area/okinawa.html">沖縄</a></h3><p>那覇・北谷・宮古島。','<span class="badge">6軒</span><h3><a href="area/okinawa.html">沖縄</a></h3><p>那覇・北谷・宮古島・古宇利島・本部町。')
cards=[
 ('沖縄・古宇利島','onesuite-the-grand','One Suite THE GRAND プールヴィラスイート（古宇利島）','洞窟サウナの奥に水風呂。独立型ヴィラ全4室にプライベートインフィニティプールも。',['洞窟サウナ','セルフロウリュ可','水風呂あり']),
 ('沖縄・本部町','villa-motobu','The Pool & Sauna Villa MOTOBU（本部町）','全7棟にバレルサウナ。各棟160㎡・最大8名、プールを水風呂として利用できる。',['全7棟サウナ付き','バレルサウナ','160㎡・最大8名']),
 ('宮古島','class-the-first','CLASS THE FIRST（宮古島）','全ヴィラにプライベートサウナとプール。150㎡超と212㎡超の2タイプ。',['全ヴィラサウナ付き','プール付き','最大212㎡超']),
 ('札幌・すすきの','fav-lux-sapporo-susukino','FAV LUX 札幌すすきの（札幌）','70㎡・68㎡のサウナスイートに水風呂とジャグジー。すすきののグループ向けホテル。',['サウナスイート','定員6名まで','水風呂あり']),
 ('新潟市','tovilla-niigata-honcho','TOVILLA STAY 新潟本町（新潟市）','スイートルーム（各定員10名）にプライベートサウナと外気浴。本町通のヴィラ型宿。',['定員10名','プライベートサウナ','外気浴あり']),
 ('愛知・弥富','hotel-nuqu','HOTEL NUQU（愛知・弥富）','サウナスイートのバレルサウナはロウリュ可。ととのいシャワーと外気浴チェアも。',['バレルサウナ','ロウリュ可','ととのいシャワー']),
 ('静岡・西伊豆','il-azzurri','Il Azzurri（西伊豆）','プライベートサウナと水風呂、温泉露天風呂まで備えた客室。バレルサウナ付き2室。',['水風呂あり','温泉露天風呂','セルフロウリュ可']),
 ('岐阜・養老','sauna-villa-tamayura','サウナヴィラ玉響（岐阜・養老）','サウナ・地下水の水風呂・外気浴がつながる設計。1日1組の貸切ヴィラ。',['1日1組貸切','地下水の水風呂','外気浴あり']),
 ('新潟・妙高','hotel-soboku','HOTEL SOBOKU（妙高）','全9棟にプライベートサウナ。氷入りの水風呂とテラス、よもぎパックのロウリュ。',['全9棟サウナ付き','氷入り水風呂','よもぎロウリュ']),
 ('新潟・十日町','satoyama-jujo-sen','里山十帖 THE HOUSE SEN（十日町）','古民家に室内＋屋外の2サウナ。各サウナに地下水かけ流しの水風呂。',['サウナ2か所','地下水かけ流し','1日1組']),
 ('山梨・河口湖','rakuten-stay-villa-kawaguchiko-mori','Rakuten STAY VILLA 富士河口湖の森','各室にドライサウナと人工温泉の浴室。河口湖の無人チェックイン型ヴィラ。',['全室サウナ付き','ドライサウナ','人工温泉']),
 ('山梨・河口湖','tsumugi-kawaguchiko','天空の温泉ヴィラ紬 河口湖','全5棟にプライベートサウナ（ロウリュ対応）と天然温泉露天風呂。',['全5棟サウナ付き','天然温泉露天','ロウリュ対応']),
 ('山梨・忍野','grandome-oshino','グランドーム富士忍野 ヴィラフォレスタ','ヴィラ専用の薪サウナと専用コールドプランジ、屋外クーリングエリア。',['薪サウナ','コールドプランジ','セルフロウリュ可']),
 ('長野・長野市','sauna-villa-zen','SAUNA VILLA 然（長野市）','HARVIA製客室サウナは24時間利用可。水風呂と外気浴デッキも部屋に。',['24時間利用可','HARVIA製','水風呂あり']),
 ('長野・大町','sui-hakuba','Lakeside villa SUI HAKUBA（大町）','青木湖畔の全3棟にプライベートサウナ（定員4名・ロウリュ対応）。',['全3棟サウナ付き','青木湖畔','ロウリュ対応']),
]
card_html=''.join(f'<div class="card"><span class="badge">{b}</span><h3><a href="hotel/{s}.html">{t}</a></h3><p>{p}</p><div class="spec-chips">'+''.join(f'<span class="spec-chip">{c}</span>' for c in chips)+'</div></div>\n' for b,s,t,p,chips in cards)
end_marker='</div>\n<h2 id="compare">'
assert end_marker in idx, 'cards end marker missing'
idx=idx.replace(end_marker, card_html+'</div>\n<h2 id="compare">',1)
rows=[
 ('onesuite-the-grand','沖縄・古宇利島','プールヴィラスイート（全4室）','洞窟サウナ（フィンランド式）','可（セルフ）','あり（サウナの奥）'),
 ('villa-motobu','沖縄・本部町','全7棟（各160㎡）','バレルサウナ','確認中','プライベートプールを利用'),
 ('class-the-first','宮古島','全ヴィラ','プライベートサウナ','確認中','確認中'),
 ('fav-lux-sapporo-susukino','札幌・すすきの','サウナスイート（70㎡・68㎡）','プライベートサウナ','可（ボタン式ロウリュ・運営発表）','あり（90cm・運営発表）'),
 ('tovilla-niigata-honcho','新潟市','スイートルーム E・F（各定員10名）','プライベートサウナ','確認中','確認中'),
 ('hotel-nuqu','愛知・弥富','サウナスイート','バレルサウナ','可','ととのいシャワー'),
 ('il-azzurri','静岡・西伊豆','プライベートサウナ＋温泉露天付客室','プライベートサウナ／バレルサウナ','可（セルフ）','あり'),
 ('sauna-villa-tamayura','岐阜・養老','ヴィラ全体（1日1組）','プライベートサウナ','確認中','あり（地下水）'),
 ('hotel-soboku','新潟・妙高','全9棟','プライベートサウナ','可（よもぎパック）','あり（氷入り）'),
 ('satoyama-jujo-sen','新潟・十日町','古民家一棟（1日1組）','プライベートサウナ2か所','可（セルフ）','あり（地下水かけ流し）'),
 ('rakuten-stay-villa-kawaguchiko-mori','山梨・河口湖','各室','ドライサウナ','確認中','確認中'),
 ('tsumugi-kawaguchiko','山梨・河口湖','全5棟','プライベートサウナ','可（ロウリュ対応）','確認中'),
 ('grandome-oshino','山梨・忍野','ヴィラ専用サウナ小屋','薪サウナ','可（セルフ）','専用コールドプランジ'),
 ('sauna-villa-zen','長野・長野市','スイート／ジュニアスイート','客室サウナ（HARVIA製）','可（セルフ）','あり'),
 ('sui-hakuba','長野・大町','全3棟','プライベートサウナ','可（ロウリュ対応）','確認中'),
]
names={'onesuite-the-grand':'One Suite THE GRAND プールヴィラスイート','villa-motobu':'The Pool & Sauna Villa MOTOBU','class-the-first':'CLASS THE FIRST','fav-lux-sapporo-susukino':'FAV LUX 札幌すすきの','tovilla-niigata-honcho':'TOVILLA STAY 新潟本町','hotel-nuqu':'HOTEL NUQU','il-azzurri':'Il Azzurri','sauna-villa-tamayura':'サウナヴィラ玉響','hotel-soboku':'HOTEL SOBOKU','satoyama-jujo-sen':'里山十帖 THE HOUSE SEN','rakuten-stay-villa-kawaguchiko-mori':'Rakuten STAY VILLA 富士河口湖の森','tsumugi-kawaguchiko':'天空の温泉ヴィラ紬 河口湖','grandome-oshino':'グランドーム富士忍野 ヴィラフォレスタ','sauna-villa-zen':'SAUNA VILLA 然','sui-hakuba':'Lakeside villa SUI HAKUBA'}
row_html=''.join(f'<tr><td><a href="hotel/{s}.html">{names[s]}</a></td><td>{a}</td><td>{room}</td><td>{st}</td><td>{loy}</td><td>{wb}</td><td><span class="price-na">確認中</span></td></tr>\n' for s,a,room,st,loy,wb in rows)
ti=idx.index('</table>')
idx=idx[:ti]+row_html+idx[ti:]
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index updated')

# ---------- area pages ----------
def update_area(slug_file, intro_old, intro_new, new_rows, json_names):
    p=BASE+'area/'+slug_file
    t=open(p,encoding='utf-8').read()
    if intro_old: t=t.replace(intro_old,intro_new)
    # table rows
    rows_html=''.join('<tr><td><a href="../hotel/%s.html">%s</a>（%s）</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td></tr>\n' % r for r in new_rows)
    ti=t.index('</table>')
    t=t[:ti]+rows_html+t[ti:]
    # ItemList JSON-LD: append items
    def add_items(mm):
        body=mm.group(0)
        # find last position
        poss=[int(x) for x in re.findall(r'"position": (\d+)', body)]
        nxt=max(poss)+1 if poss else 1
        items=','.join(json.dumps({"@type":"ListItem","position":nxt+i,"name":n,"url":f"https://saunaoyado.com/hotel/{s}.html"},ensure_ascii=False,separators=(', ',': ')) for i,(s,n) in enumerate(json_names))
        return body[:-2]+', '+items+body[-2:]
    t=re.sub(r'\{"@context": "https://schema\.org", "@type": "ItemList".*?\]\}', add_items, t, count=1, flags=re.S)
    open(p,'w',encoding='utf-8').write(t)
    print('area updated', slug_file)

update_area('okinawa.html','那覇・北谷・宮古島の3軒を収録しています。','那覇・北谷・宮古島・古宇利島・本部町の6軒を収録しています。',
 [('onesuite-the-grand','One Suite THE GRAND プールヴィラスイート','古宇利島','プールヴィラスイート（全4室）','洞窟サウナ（フィンランド式）','可（セルフ）','あり（サウナの奥）'),
  ('villa-motobu','The Pool & Sauna Villa MOTOBU','本部町','全7棟（各160㎡）','バレルサウナ','確認中','プライベートプールを利用'),
  ('class-the-first','CLASS THE FIRST','宮古島','全ヴィラ','プライベートサウナ','確認中','確認中')],
 [('onesuite-the-grand','One Suite THE GRAND プールヴィラスイート（古宇利島）'),('villa-motobu','The Pool & Sauna Villa MOTOBU（本部町）'),('class-the-first','CLASS THE FIRST（宮古島）')])
update_area('hokkaido.html',None,None,
 [('fav-lux-sapporo-susukino','FAV LUX 札幌すすきの','札幌・すすきの','サウナスイート（70㎡・68㎡）','プライベートサウナ','可（ボタン式ロウリュ・運営発表）','あり（90cm・運営発表）')],
 [('fav-lux-sapporo-susukino','FAV LUX 札幌すすきの（札幌）')])
# fix hokkaido intro count if present (it has no count sentence) - skip
update_area('chubu.html','中部地方の一覧です。愛知・静岡・石川・山梨・長野・新潟・富山・福井・岐阜・三重の13軒で、掲載エリアの中で最多です。','中部地方の一覧です。愛知・静岡・石川・山梨・長野・新潟・富山・福井・岐阜・三重の24軒で、掲載エリアの中で最多です。',
 [('tovilla-niigata-honcho','TOVILLA STAY 新潟本町','新潟市','スイートルーム E・F','プライベートサウナ','確認中','確認中'),
  ('hotel-nuqu','HOTEL NUQU','愛知・弥富','サウナスイート','バレルサウナ','可','ととのいシャワー'),
  ('il-azzurri','Il Azzurri','静岡・西伊豆','プライベートサウナ＋温泉露天付客室','プライベートサウナ／バレルサウナ','可（セルフ）','あり'),
  ('sauna-villa-tamayura','サウナヴィラ玉響','岐阜・養老','ヴィラ全体（1日1組）','プライベートサウナ','確認中','あり（地下水）'),
  ('hotel-soboku','HOTEL SOBOKU','新潟・妙高','全9棟','プライベートサウナ','可（よもぎパック）','あり（氷入り）'),
  ('satoyama-jujo-sen','里山十帖 THE HOUSE SEN','新潟・十日町','古民家一棟（1日1組）','プライベートサウナ2か所','可（セルフ）','あり（地下水かけ流し）'),
  ('rakuten-stay-villa-kawaguchiko-mori','Rakuten STAY VILLA 富士河口湖の森','河口湖','各室','ドライサウナ','確認中','確認中'),
  ('tsumugi-kawaguchiko','天空の温泉ヴィラ紬 河口湖','河口湖','全5棟','プライベートサウナ','可（ロウリュ対応）','確認中'),
  ('grandome-oshino','グランドーム富士忍野 ヴィラフォレスタ','忍野','ヴィラ専用サウナ小屋','薪サウナ','可（セルフ）','専用コールドプランジ'),
  ('sauna-villa-zen','SAUNA VILLA 然','長野市','スイート／ジュニアスイート','客室サウナ（HARVIA製）','可（セルフ）','あり'),
  ('sui-hakuba','Lakeside villa SUI HAKUBA','大町','全3棟','プライベートサウナ','可（ロウリュ対応）','確認中')],
 [('tovilla-niigata-honcho','TOVILLA STAY 新潟本町（新潟市）'),('hotel-nuqu','HOTEL NUQU（愛知・弥富）'),('il-azzurri','Il Azzurri（静岡・西伊豆）'),('sauna-villa-tamayura','サウナヴィラ玉響（岐阜・養老）'),('hotel-soboku','HOTEL SOBOKU（新潟・妙高）'),('satoyama-jujo-sen','里山十帖 THE HOUSE SEN（新潟・十日町）'),('rakuten-stay-villa-kawaguchiko-mori','Rakuten STAY VILLA 富士河口湖の森'),('tsumugi-kawaguchiko','天空の温泉ヴィラ紬 河口湖'),('grandome-oshino','グランドーム富士忍野 ヴィラフォレスタ'),('sauna-villa-zen','SAUNA VILLA 然（長野市）'),('sui-hakuba','Lakeside villa SUI HAKUBA（大町）')])

# ---------- sitemap ----------
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
slugs=[f['slug'] for f in F]
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{s}.html</loc><lastmod>2026-12-06</lastmod><priority>0.7</priority></url>\n' for s in slugs)
sm=sm.replace('</urlset>', add+'</urlset>')
for a in ['okinawa','hokkaido','chubu']:
    sm=re.sub(r'(<loc>https://saunaoyado\.com/area/'+a+r'\.html</loc><lastmod>)[^<]+', r'\g<1>2026-12-06', sm)
sm=re.sub(r'(<loc>https://saunaoyado\.com/</loc><lastmod>)[^<]+', r'\g<1>2026-12-06', sm)
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('sitemap updated')
