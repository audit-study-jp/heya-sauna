#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第3便: 中部総ざらい残り15件 + ロウリュ記事1本"""
import re, json, io
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
HEAD="""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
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
<div class="conclusion">{f['conclusion']}</div>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec}</table>
<h2>選ぶ理由は3つ</h2>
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

CH='中部'; CS='chubu'
def F(**kw): kw.setdefault('area',CH); kw.setdefault('area_slug',CS); return kw

FAC=[
F(slug='fuji-seiran',name='富士青藍（静岡・沼津市戸田）',title='富士青藍（沼津・戸田）｜全5室スイートに露天風呂とサウナ、西伊豆の小さな宿',desc='静岡県沼津市戸田の富士青藍。全5室のスイートに露天風呂とサウナを備えることを公式サイトで確認。駿河湾と富士山を望む西伊豆・戸田の宿。',addr_short='静岡県沼津市戸田',conclusion='公式サイトは<strong>「露天風呂・サウナは客室に備わっています」</strong>と案内しています。全5室がスイートという小さな宿で、部屋の中に熱と湯の両方があります。',spec=[('対象客室','全5室（スイート）'),('サウナ種別','客室サウナ'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','客室に露天風呂あり。外気浴専用スペースの公式明記は確認中'),('所在地・アクセス','静岡県沼津市戸田'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('5室だけ、という静けさ。','全室スイートの小規模宿。大きな旅館の喧騒とは無縁の戸田で、部屋のサウナを自分の間合いで使えます。'),('露天風呂とサウナが同じ部屋に。','熱のあとに露天風呂へ入る流れが部屋の中で完結します。西伊豆の海と富士山の眺めが、その背景になります。'),('西伊豆の2軒目。','Il Azzurri（西伊豆町）と合わせて、伊豆半島の西側でも客室サウナで比べられるようになりました。')],notes=['水風呂・ロウリュの公式明記は確認できていないため「確認中」としています。','広さ・定員・価格は公式確認が取れていないため、予約時にご確認ください。'],point='戸田は漁港の町で、派手なリゾート感はありません。その分、5室のスイートに閉じこもって熱と露天風呂を行き来する滞在が似合います。編集部としては「伊豆で静かな方を選びたい人」の候補です。',related=[('il-azzurri.html','Il Azzurri（西伊豆）'),('ishinoya-atami.html','ISHINOYA 熱海'),('edit-seven-gotemba.html','edit x seven Fuji Gotemba（御殿場）')],official='https://fujiseiran.jp/'),
F(slug='sky-hill-izukogen',name='SKY-HILL HOTEL伊豆高原（静岡・伊東）',title='SKY-HILL HOTEL伊豆高原｜半露天付き7室のうち2室がサウナ付き、大室山を望む',desc='静岡県伊東市のSKY-HILL HOTEL伊豆高原。半露天付き7室のうち2室がサウナ付き客室であることを運営発表で確認。大室山を望む外気浴。2026年7月18日開業。',addr_short='静岡県伊東市',conclusion='サウナ付きは<strong>半露天付き客室7室のうち2室</strong>です。運営発表では、大室山を望む外気浴も案内されています。2026年7月18日開業の新しい宿です。',spec=[('対象客室','サウナ付き客室2室（半露天付き7室のうち）'),('サウナ種別','客室サウナ'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','あり（大室山を望む・運営発表）'),('所在地・アクセス','静岡県伊東市（伊豆高原）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('大室山を見ながらの外気浴。','伊豆高原の象徴である大室山が、外気浴の景色になります。熱のあとの視界に山があるのは、この立地ならではです。'),('半露天とサウナの両方。','対象客室は半露天風呂付き。湯と熱、どちらも部屋で済みます。'),('開業したての設備。','2026年7月開業で、客室設備は現行仕様です。')],notes=['サウナ付きは2室のみです。予約時は客室タイプを必ずご確認ください。','水風呂・ロウリュの公式明記は確認できていないため「確認中」としています。'],point='伊豆高原は別荘地の静けさがあるエリアで、サウナ付き客室はまだ少数派です。大室山ビューという分かりやすい個性がある分、2室しかない対象客室は早めに埋まる前提で予定を組むのが現実的です。',related=[('ishinoya-atami.html','ISHINOYA 熱海'),('il-azzurri.html','Il Azzurri（西伊豆）'),('edit-seven-gotemba.html','edit x seven Fuji Gotemba（御殿場）')],official='https://id-village.jp/sky-hillhotel/'),
F(slug='waraku-bettei',name='工芸ノ宿 和楽 別邸（静岡・静岡市）',title='工芸ノ宿 和楽 別邸（静岡市）｜別邸5棟すべてにプライベートサウナ、工芸の宿の一棟貸し',desc='静岡県静岡市駿河区の工芸ノ宿 和楽。別邸5棟すべてにプライベートサウナを備えることを公式サイトで確認。工芸をテーマにした宿の別邸群。',addr_short='静岡県静岡市駿河区',conclusion='サウナがあるのは<strong>別邸5棟すべて</strong>です。公式サイトで、各棟にプライベートサウナがあることを確認しました。工芸のまち静岡の宿が手がける、一棟ごとの滞在です。',spec=[('対象客室','別邸5棟（全棟）'),('サウナ種別','プライベートサウナ（各棟）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','静岡県静岡市駿河区'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('5棟ともサウナ付きで、棟選びに外れがない。','テーマの違う5棟から、工芸の好みで選べます。サウナの有無を気にする必要はありません。'),('工芸の宿という文脈。','静岡の工芸文化を宿の主題にした施設で、部屋の設え自体が滞在の目的になります。サウナはその一部として置かれています。'),('静岡市内で一棟貸しの選択肢。','県庁所在地の市街地近郊で、棟単位のプライベートサウナは貴重です。')],notes=['水風呂・ロウリュ・外気浴の公式明記は確認できていないため「確認中」としています。重視する場合は事前に公式サイトでご確認ください。','広さ・定員・価格は公式確認が取れていないため、予約時にご確認ください。'],point='サウナ目的だけで選ぶ宿ではありません。工芸の設えの中で一晩を過ごし、その流れで熱にも入れる——順番が逆の宿です。静岡のものづくりに触れたい旅の拠点として見ると、この別邸の良さが伝わります。',related=[('ishinoya-atami.html','ISHINOYA 熱海'),('fuji-seiran.html','富士青藍（沼津・戸田）'),('il-azzurri.html','Il Azzurri（西伊豆）')],official='https://www.takumishuku-craftvalley.jp/'),
F(slug='moon-and-sun-atami',name='The Moon and Sun 熱海（静岡・熱海）',title='The Moon and Sun 熱海｜全4ヴィラにフィンランド式プライベートサウナ、BASE ATAMIは冷水バス付き',desc='静岡県熱海市のThe Moon and Sun 熱海。全4ヴィラにフィンランド式プライベートサウナがあり、一部ヴィラ（BASE ATAMI）に冷水バスがあることを公式サイトで確認。',addr_short='静岡県熱海市',conclusion='サウナは<strong>全4ヴィラ</strong>にあります。いずれもフィンランド式のプライベートサウナで、一部のヴィラには冷水バスも備わります。熱海のヴィラ型滞在です。',spec=[('対象客室','全4ヴィラ'),('サウナ種別','フィンランド式プライベートサウナ'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','冷水バスあり（一部ヴィラ・BASE ATAMI）'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','静岡県熱海市'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('全ヴィラがフィンランド式。','4棟とも本式のフィンランド式サウナで、ヴィラ選びで熱の質が変わりません。'),('冷水バス付きの棟を選べる。','水風呂まで求める人はBASE ATAMIのように冷水バスのある棟を指名できます。棟ごとの仕様差が公式に出ているのは親切です。'),('熱海でヴィラ型という選択肢。','熱海の客室サウナはホテル・旅館型が中心でした。ヴィラ型が加わり、滞在の形で選べるようになっています。')],notes=['冷水バスは一部ヴィラのみです。水風呂重視の場合は対象ヴィラをご確認ください。','ロウリュ・外気浴の公式明記は確認できていないため「確認中」としています。'],point='熱海で「ホテルではなくヴィラに泊まって、サウナはフィンランド式」という組み立てができる宿です。冷水バスの有無で棟の選び方が変わるので、予約前に公式の棟別仕様を見るのがこの宿の正しい使い方です。',related=[('ishinoya-atami.html','ISHINOYA 熱海'),('sky-hill-izukogen.html','SKY-HILL HOTEL伊豆高原'),('il-azzurri.html','Il Azzurri（西伊豆）')],official='https://tuki-taiyou.com/'),
F(slug='armeria-rozeo',name='下呂温泉 ホテルくさかべアルメリア「ロゼオ」（岐阜・下呂）',title='ホテルくさかべアルメリア ロゼオ（下呂温泉）｜プライベートサウナと温泉露天風呂、水風呂付き客室',desc='岐阜県下呂市のホテルくさかべアルメリア。客室「ロゼオ」はプライベートサウナと温泉露天風呂付きで、室内設備にサウナと水風呂があることを公式サイトで確認。下呂温泉の大型ホテルの一室。',addr_short='岐阜県下呂市',conclusion='対象は客室<strong>「ロゼオ」</strong>です。公式サイトは「プライベートサウナ＆温泉露天風呂付き客室」と案内し、室内設備にサウナと水風呂を挙げています。下呂温泉の大型ホテルの中にできた、部屋完結型の一室です。',spec=[('対象客室','ロゼオ（プライベートサウナ＆温泉露天風呂付き客室）'),('サウナ種別','プライベートサウナ'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','あり（室内設備・公式サイト）'),('外気浴・休憩','温泉露天風呂あり。外気浴専用スペースの公式明記は確認中'),('所在地・アクセス','岐阜県下呂市（下呂温泉）'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('下呂の湯と、部屋のサウナ。','日本三名泉の下呂温泉で、大浴場の名湯と客室サウナの両方を使える構成です。湯巡りと熱の往復が同じ宿でできます。'),('水風呂まで部屋にある。','大型ホテルの客室サウナは水風呂なしも多い中、ロゼオは室内設備に水風呂が明記されています。'),('大型ホテルの安心感。','食事や館内施設は大規模ホテルの水準で、サウナ目的でも家族旅行でも使える汎用性があります。')],notes=['対象は「ロゼオ」のみです。他の客室タイプには客室サウナの記載がありません。','ロウリュの公式明記は確認できていないため「確認中」としています。'],point='下呂温泉で客室サウナを探すと選択肢は限られます。ロゼオは「名湯の大浴場は楽しみたい。でも締めは部屋で静かに」という、温泉地らしい欲張り方に応える一室です。',related=[('fav-lux-hida-takayama.html','FAV LUX 飛騨高山'),('higenos-gujo.html','一棟貸し sauna & villa Higenos（郡上）'),('sauna-villa-tamayura.html','サウナヴィラ玉響（養老）')],official='https://armeria.co.jp/'),
F(slug='ohtaya-toba',name='旅館大田家 HEALING STAY（鳥羽・相差）',title='旅館大田家 HEALING STAY（鳥羽・相差）｜プライベートサウナ付き客室7室、セルフロウリュ可の海女の町の旅館',desc='三重県鳥羽市相差町の旅館大田家。プライベートサウナ付き客室7室（フィンランド式・セルフロウリュ可）があることを公式発表で確認。1泊2食24,500円／人〜（公式）。',addr_short='三重県鳥羽市相差町',conclusion='サウナ付き客室は<strong>7室</strong>あります。フィンランド式でセルフロウリュができると旅館自身が発表しています。海女の町・相差の旅館が打ち出した「HEALING STAY」の客室です。',spec=[('対象客室','プライベートサウナ付き客室7室'),('サウナ種別','フィンランド式プライベートサウナ'),('セルフロウリュ','可（公式発表）'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','三重県鳥羽市相差町'),('価格','1泊2食24,500円／人〜（公式）'),('公式確認日',DATE+'（公式サイト・公式発表で確認）')],reasons=[('老舗旅館が7室も用意した本気度。','1室だけの試験導入ではなく7室展開で、相差の海の幸の食事とセットで「癒しの滞在」を設計しています。'),('セルフロウリュ可のフィンランド式。','旅館の客室サウナとしては本格仕様で、蒸気を自分で立てられます。'),('価格が公式に出ている。','1泊2食24,500円／人〜と明示があり、予算を立ててから検討できます。')],notes=['水風呂・外気浴の公式明記は確認できていないため「確認中」としています。','価格は公式発表の目安です。時期・人数で変わるため予約時にご確認ください。'],point='相差は海女と石神さんで知られる町です。観光の主題がはっきりした土地の旅館が、客室サウナを7室も整えた——伊勢志摩エリアの客室サウナは、ヴィラ型だけでなく旅館型も揃ってきました。',related=[('cova-kakuda.html','COVA KAKUDA（伊勢志摩）'),('others-iseshima.html','Others アザーズ伊勢志摩'),('sauna-villa-tamayura.html','サウナヴィラ玉響（養老）')],official='https://ryokan-ohtaya.com/'),
F(slug='others-iseshima',name='Others アザーズ伊勢志摩（三重・志摩）',title='Others アザーズ伊勢志摩｜棟専用プライベートサウナは24時間利用可、プールでクールダウン',desc='三重県志摩市のOthers アザーズ伊勢志摩。棟専用のプライベートサウナ（24時間利用可）があり、プールでクールダウンできることを公式サイトで確認。伊勢志摩のヴィラ。',addr_short='三重県志摩市',conclusion='サウナは<strong>棟専用のプライベートサウナ</strong>で、24時間利用できます。熱のあとはプールでクールダウンする案内が公式サイトにあります。伊勢志摩のヴィラ滞在です。',spec=[('対象客室','ヴィラ棟（棟専用プライベートサウナ）'),('サウナ種別','プライベートサウナ（棟専用）'),('利用時間','24時間利用可（公式サイト）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','独立槽の公式明記はなし（プールでクールダウン）'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','三重県志摩市'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('24時間という自由度。','チェックイン直後でも深夜でも、棟のサウナを自分の時間で使えます。客室サウナの最大の利点を、ヴィラの形で実現しています。'),('プールが冷やす役目を持つ。','水風呂の槽ではなくプールでクールダウンする設計は、志摩の温暖な気候と合っています。'),('伊勢志摩のヴィラの選択肢。','COVA KAKUDA、大田家と並べて、志摩半島で滞在の形を選べるようになりました。')],notes=['水風呂は独立槽ではなくプールでのクールダウンです。水温にこだわる場合はご留意ください。','ロウリュの公式明記は確認できていないため「確認中」としています。'],point='Othersの割り切りは「水風呂の槽は作らず、プールで冷やす」。24時間使える棟専用サウナと合わせると、時間を気にしない滞在がこの宿の芯だと分かります。',related=[('cova-kakuda.html','COVA KAKUDA（伊勢志摩）'),('ohtaya-toba.html','旅館大田家 HEALING STAY（鳥羽・相差）'),('sauna-villa-tamayura.html','サウナヴィラ玉響（養老）')],official='https://www.others-iseshima-villa.com/'),
F(slug='sauna-in-myoko',name='サウナイン新潟妙高高原（sauna9）（新潟・妙高）',title='サウナイン新潟妙高高原｜客室サウナは「永久」「永遠」の2室、妙高高原のサウナ宿',desc='新潟県妙高市のサウナイン新潟妙高高原（sauna9）。公式FAQで、客室内にプライベートサウナがあるのは「永久」「永遠」の2室のみと確認。1室50,000円〜（運営発表例）。',addr_short='新潟県妙高市',conclusion='客室サウナがあるのは<strong>「永久」と「永遠」の2室のみ</strong>です。公式FAQがそう明記しています。名前の付け方からして、サウナを主役に置いた宿であることが伝わります。',spec=[('対象客室','「永久」「永遠」の2室'),('サウナ種別','客室プライベートサウナ'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','新潟県妙高市（妙高高原）'),('価格','1室50,000円〜（運営発表例）'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('FAQで対象客室をはっきり書く正直さ。','「客室サウナは2室のみ」と公式が線を引いているため、予約で迷いません。情報の出し方が信頼できる宿です。'),('妙高高原というサウナ適地。','全9棟サウナ付きのHOTEL SOBOKUと同じ妙高市内で、山の冷たい空気が外気浴に向く土地です。'),('部屋名が「永久」「永遠」。','サウナ好きにしか付けない名前で、客室選びの時点から気分が上がります。')],notes=['客室サウナは2室のみです。他の客室にはありません。','水風呂・ロウリュ・外気浴の公式明記は確認できていないため「確認中」としています。価格は運営発表の例で、時期により変わります。'],point='妙高は市内にSOBOKUとこの宿があり、客室サウナの密度が上がっています。サウナインは「サウナ」を施設名に冠する専門型で、対象が2室とはっきりしている分、狙って予約する宿です。',related=[('hotel-soboku.html','HOTEL SOBOKU（妙高）'),('satoyama-jujo-sen.html','里山十帖 THE HOUSE SEN（十日町）'),('tovilla-niigata-honcho.html','TOVILLA STAY 新潟本町')],official='https://www.sauna9.com/'),
F(slug='grappa-namerikawa',name='Namerikawa Granvilla Grappa（富山・滑川）',title='Namerikawa Granvilla Grappa（滑川）｜全室客室サウナ付き、バレルサウナと水風呂のグランヴィラ',desc='富山県滑川市のNamerikawa Granvilla Grappa。全室に客室サウナ（バレルサウナ＋水風呂）があり24時間利用できることを公式サイトで確認。素泊まり24,800円〜／1名（運営発表）。',addr_short='富山県滑川市',conclusion='公式サイトは<strong>「全室客室サウナ付き」</strong>と案内しています。バレルサウナと水風呂の組み合わせで、24時間利用できます（別途料金）。富山湾に面した滑川のグランヴィラです。',spec=[('対象客室','全室'),('サウナ種別','バレルサウナ（客室）'),('利用時間','24時間利用可（別途料金・公式サイト）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','あり'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','富山県滑川市'),('価格','素泊まり24,800円〜／1名（運営発表）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('全室サウナ付きの分かりやすさ。','部屋タイプでサウナの有無が変わらないため、予約の検討がシンプルです。'),('バレルサウナ＋水風呂の王道構成。','丸い樽型の熱と、水風呂までが部屋に揃っています。'),('富山側の貴重な1軒。','北陸の客室サウナは金沢・福井に寄っていましたが、富山県内にも全室型が出てきました。価格の目安が公式に出ている点も実用的です。')],notes=['サウナの24時間利用は別途料金です（公式サイト）。','ロウリュ・外気浴の公式明記は確認できていないため「確認中」としています。価格は運営発表の目安です。'],point='滑川はホタルイカの町です。春のホタルイカの季節に、富山湾の幸と部屋のバレルサウナを組み合わせる——季節の理由がある宿は、リピートの動機が作りやすいと編集部は見ています。',related=[('oll-toyama.html','OLL GUESTHOUSE and SAUNA（富山市）'),('the-hive-tateyama.html','The Hive（立山）'),('hotel-ao-kanazawa.html','HOTEL AO 金沢')],official='https://www.toyama-glamping.com/'),
F(slug='oll-toyama',name='OLL GUESTHOUSE and SAUNA（富山・富山市）',title='OLL GUESTHOUSE and SAUNA（富山市）｜1棟貸しヴィラホテル内に本格サウナ',desc='富山県富山市のOLL GUESTHOUSE and SAUNA。1棟貸しのヴィラホテル内に本格サウナを備えることを公式サイトで確認。富山市内の貸切型宿。',addr_short='富山県富山市',conclusion='ここは<strong>1棟貸しのヴィラホテル全体</strong>が対象です。公式サイトで、棟内に本格サウナがあることを確認しました。水風呂などの仕様は公式で確認できていないため、正直に「確認中」としています。',spec=[('対象客室','ヴィラ全体（1棟貸し）'),('サウナ種別','プライベートサウナ（棟内・本格サウナ）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','富山県富山市'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('施設名にSAUNAを冠する貸切型。','ゲストハウスとサウナを一体で設計した宿で、グループで棟ごと借りる滞在に向きます。'),('富山市内という立地。','滑川のGrappaと合わせて、富山県内で市街地型と湾岸型を選べるようになりました。'),('1棟貸しならではの自由さ。','共用部の時間を気にせず、棟の中で熱と休憩を回せます。')],notes=['水風呂・ロウリュ・外気浴・定員は公式確認が取れていないため「確認中」としています。重視する項目は予約前に公式サイトでご確認ください。'],point='仕様の公開が控えめな宿です。ただ「SAUNA」を名前に入れた1棟貸しという時点で、サウナが付属設備ではなく主役であることは分かります。詳細は公式で確かめてから予約するタイプの1軒です。',related=[('grappa-namerikawa.html','Namerikawa Granvilla Grappa（滑川）'),('the-hive-tateyama.html','The Hive（立山）'),('hotel-ao-kanazawa.html','HOTEL AO 金沢')],official='https://olltoyama.com/'),
F(slug='tsuruko-kanazawa',name='旅館 つる幸（石川・金沢）',title='旅館 つる幸（金沢）｜スイート「幸聚」は露天風呂内にサウナ、離れ「慈白」は客内のスチームサウナ',desc='石川県金沢市の旅館 つる幸。スイート「幸聚」は露天風呂内にサウナ、離れ「慈白」は客内にスチームサウナがあることを公式サイトで確認。金沢の老舗旅館の2タイプ。',addr_short='石川県金沢市',conclusion='サウナの形が客室で違います。スイート<strong>「幸聚」は露天風呂の中にサウナ</strong>、離れ<strong>「慈白」は客内にスチームサウナ</strong>。公式サイトで確認した、金沢の旅館らしい2つの形です。',spec=[('対象客室','スイート「幸聚」／離れ「慈白」'),('サウナ種別','幸聚：露天風呂内サウナ／慈白：スチームサウナ（客内）'),('セルフロウリュ','対象外（スチーム等・公式確認ベース）'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','幸聚は露天風呂併設。外気浴専用スペースの公式明記は確認中'),('所在地・アクセス','石川県金沢市'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('露天風呂の中のサウナという珍しさ。','湯に浸かる空間の中にサウナがある構成は全国でも例が少なく、この宿でしかできない体験です。'),('ドライかスチームか、部屋で選べる。','乾いた熱の幸聚と、しっとりした蒸気の慈白。好みで客室を選べます。'),('金沢の旅館の格。','老舗旅館の食事と接客の上にサウナが乗るため、サウナ目的でない同行者とも泊まりやすい構成です。')],notes=['対象は「幸聚」「慈白」の2タイプのみです。','水風呂の公式明記は確認できていないため「確認中」としています。'],point='金沢の客室サウナはホテル型が中心でした。つる幸は旅館の露天風呂とスチームという、土地の宿らしい解釈で加わりました。ドライサウナ至上主義でない人にも勧められる守備範囲の広さがあります。',related=[('hotel-ao-kanazawa.html','HOTEL AO 金沢'),('housen-ruri.html','グランディア芳泉「瑠璃」（あわら温泉）'),('asunowa-fukui.html','あすのわ福井')],official='https://www.tsuruko.net/'),
F(slug='housen-ruri',name='グランディア芳泉「瑠璃」（福井・あわら温泉）',title='グランディア芳泉 瑠璃（あわら温泉）｜客室内ロウリュサウナと水風呂付き客室2室、2025年12月開業',desc='福井県あわら市のグランディア芳泉。新客室「瑠璃」（2室）は客室内にロウリュサウナと水風呂を備えることを公式・運営発表で確認。41,800円／名（1泊2食・2名時、運営発表）。',addr_short='福井県あわら市',conclusion='対象は新客室<strong>「瑠璃」（2室）</strong>です。客室内にロウリュサウナと水風呂を備えると運営発表にあります。2025年12月1日開業の、あわら温泉の老舗旅館の新しい一手です。',spec=[('対象客室','瑠璃（2室）'),('サウナ種別','客室内ロウリュサウナ'),('セルフロウリュ','可（ロウリュサウナ・運営発表）'),('水風呂','あり'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','福井県あわら市（あわら温泉）'),('価格','41,800円／名（1泊2食・2名利用時、運営発表）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('老舗旅館の新客室という安心感。','グランディア芳泉はあわら温泉を代表する旅館の一つ。その新客室がロウリュサウナ＋水風呂の本格構成で出てきました。'),('ロウリュと水風呂が部屋で完結。','客室内で熱→水の一巡が閉じる設計は、北陸の旅館ではまだ少数派です。'),('価格の目安が発表されている。','1泊2食41,800円／名（2名時）と運営発表に出ており、特別な日の予算感が掴めます。')],notes=['対象は「瑠璃」2室のみです。','外気浴の公式明記は確認できていないため「確認中」としています。価格は運営発表の目安です。'],point='あわら温泉は福井の奥座敷です。老舗が新客室にロウリュサウナを入れたことは、客室サウナが「特別な宿の実験」から「老舗の標準装備候補」に移りつつある証拠だと編集部は見ています。',related=[('asunowa-fukui.html','あすのわ福井'),('tsuruko-kanazawa.html','旅館 つる幸（金沢）'),('hotel-ao-kanazawa.html','HOTEL AO 金沢')],official='https://www.g-housen.co.jp/'),
F(slug='kanoa-yamanakako',name='KANOA THE VILLAS 富士山中湖（山梨・山中湖）',title='KANOA THE VILLAS 富士山中湖｜全室に客室サウナ、温泉スペースに水風呂、山中湖のヴィラ',desc='山梨県山中湖村のKANOA THE VILLAS。全室に客室サウナがあり、温泉スペースに水風呂を備えることを公式サイトで確認。公式Price Range 50,000〜200,000円。',addr_short='山梨県南都留郡山中湖村',conclusion='公式サイトは<strong>「自然でととのう客室サウナを全室に」</strong>と案内しています。温泉スペースには水風呂もあり、山中湖のヴィラとして熱と水の両方が揃います。',spec=[('対象客室','全室'),('サウナ種別','客室サウナ（全室）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','あり（温泉スペース）'),('外気浴・休憩','公式で明記を確認できなかったため確認中'),('所在地・アクセス','山梨県南都留郡山中湖村'),('価格','50,000〜200,000円（公式Price Range）'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('全室サウナ付きで部屋選びが簡単。','河口湖側のヴィラ群と同様、山中湖側にも全室型が出てきました。富士五湖で湖を選んで泊まれます。'),('温泉スペースに水風呂。','サウナのあとの冷水が、温泉の空間の中に用意されています。湯と水と熱の三点が近い距離にあります。'),('価格帯が公式に出ている。','50,000〜200,000円という幅のあるPrice Rangeが公式表示で、棟のグレード差を前提に検討できます。')],notes=['ロウリュ・外気浴の公式明記は確認できていないため「確認中」としています。','価格は公式のPrice Rangeです。棟・時期で大きく変わるため予約時にご確認ください。'],point='富士五湖の客室サウナは河口湖に集中していましたが、山中湖にも全室型のヴィラが加わりました。湖の東側、富士山の見え方が違う側での選択肢です。',related=[('tsumugi-kawaguchiko.html','天空の温泉ヴィラ紬 河口湖'),('awaumi-kawaguchiko.html','AWAUMI富士河口湖リゾート'),('grandome-oshino.html','グランドーム富士忍野 ヴィラフォレスタ')],official='https://www.yamanashi-privatevilla.com/'),
F(slug='glamday-yamanofumoto',name='GLAMDAY STYLE HOTEL SUITE 山ノ麓（長野・軽井沢）',title='GLAMDAY STYLE HOTEL SUITE 山ノ麓（軽井沢）｜客室にプライベートサウナと外気浴スペース',desc='長野県軽井沢町のGLAMDAY STYLE HOTEL SUITE 山ノ麓。客室設備にプライベートサウナと外気浴スペースがあることを公式サイトで確認。190,000円〜（運営発表）。',addr_short='長野県北佐久郡軽井沢町',conclusion='公式サイトの客室設備に<strong>プライベートサウナと外気浴スペース</strong>が並んでいます。軽井沢の山の麓に建つ、ホテルスイート型の滞在です。',spec=[('対象客室','ホテルスイート客室'),('サウナ種別','プライベートサウナ（客室設備）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中'),('外気浴・休憩','あり（外気浴スペース・公式サイト）'),('所在地・アクセス','長野県北佐久郡軽井沢町'),('価格','190,000円〜（運営発表）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('外気浴スペースが客室設備として明記。','軽井沢の高原の空気で休む時間までが、部屋の設計に入っています。'),('山ノ麓という立地。','姉妹施設「川ノ音」と対になる山側の1軒で、静けさの質が違います。'),('軽井沢の上位価格帯の選択肢。','190,000円〜という価格帯は記念日クラス。その分、客室設備の水準で選ぶ宿です。')],notes=['水風呂・ロウリュの公式明記は確認できていないため「確認中」としています。','価格は運営発表の目安です。'],point='軽井沢でプライベートサウナ付きの上位帯を探す人向けの1軒です。外気浴スペースの明記がある分、熱のあとの時間まで含めて計画できます。',related=[('glamday-kawanone.html','GLAMDAY STYLE HOTEL SUITE 川ノ音（軽井沢）'),('essence-karuizawa.html','ESSENCE KARUIZAWA（軽井沢）'),('sauna-villa-zen.html','SAUNA VILLA 然（長野市）')],official='https://gs-hotelsuite.jp/yamanofumoto/'),
F(slug='glamday-kawanone',name='GLAMDAY STYLE HOTEL SUITE 川ノ音（長野・軽井沢）',title='GLAMDAY STYLE HOTEL SUITE 川ノ音（軽井沢）｜全室バスルームにサウナ、隣接テラスで外気浴',desc='長野県軽井沢町のGLAMDAY STYLE HOTEL SUITE 川ノ音。全室のバスルームにサウナがあり、隣接テラスで外気浴できることを公式・運営発表で確認。190,000円〜（運営発表）。',addr_short='長野県北佐久郡軽井沢町',conclusion='サウナは<strong>全室のバスルーム</strong>にあります。隣にはテラスがあり、そのまま外気浴へ移れます。川の音が聞こえる立地の、軽井沢のホテルスイートです。',spec=[('対象客室','全室（バスルーム内サウナ）'),('サウナ種別','サウナ（バスルーム内）'),('セルフロウリュ','公式で明記を確認できなかったため確認中'),('水風呂','公式で明記を確認できなかったため確認中（バスルーム内）'),('外気浴・休憩','あり（隣接テラス・運営発表）'),('所在地・アクセス','長野県北佐久郡軽井沢町'),('価格','190,000円〜（運営発表）'),('公式確認日',DATE+'（公式サイト・運営発表で確認）')],reasons=[('バスルームとテラスがつながる動線。','熱→（水）→テラスの外気浴までが数歩で完結します。部屋の設計として無駄がありません。'),('全室完備の安心感。','どの部屋を選んでもサウナがあるため、空室状況だけで予約を決められます。'),('川ノ音という環境。','施設名のとおり川の近くで、外気浴の時間に水の音が重なります。山ノ麓との違いは、この音です。')],notes=['水風呂の独立槽とロウリュの公式明記は確認できていないため「確認中」としています。','価格は運営発表の目安です。'],point='山ノ麓と川ノ音、軽井沢で対になる2軒が揃って掲載できました。山の静けさか、川の音か——外気浴の環境で選ぶという、新しい比べ方ができるようになっています。',related=[('glamday-yamanofumoto.html','GLAMDAY STYLE HOTEL SUITE 山ノ麓（軽井沢）'),('essence-karuizawa.html','ESSENCE KARUIZAWA（軽井沢）'),('sui-hakuba.html','Lakeside villa SUI HAKUBA（大町）')],official='https://gs-hotelsuite.jp/kawanone/'),
]
for f in FAC: page(f)
print('pages done', len(FAC))

# ---------- index.html ----------
idx=open(BASE+'index.html',encoding='utf-8').read()
assert '全国78軒（個別ページ77軒＋補欠掲載1軒）' in idx
idx=idx.replace('全国78軒（個別ページ77軒＋補欠掲載1軒）','全国93軒（個別ページ92軒＋補欠掲載1軒）')
idx=idx.replace('全77軒（＋補欠掲載1軒）','全92軒（＋補欠掲載1軒）')
idx=idx.replace('<span class="badge">24軒</span><h3><a href="area/chubu.html">中部</a>','<span class="badge">39軒</span><h3><a href="area/chubu.html">中部</a>')
cards=[
 ('静岡・沼津','fuji-seiran','富士青藍（沼津・戸田）','全5室スイートに露天風呂とサウナ。西伊豆・戸田の小さな宿。',['全5室スイート','露天風呂付き','客室サウナ']),
 ('静岡・伊東','sky-hill-izukogen','SKY-HILL HOTEL伊豆高原','半露天付き7室のうち2室がサウナ付き。大室山を望む外気浴。',['サウナ付き2室','大室山ビュー','半露天付き']),
 ('静岡・静岡市','waraku-bettei','工芸ノ宿 和楽 別邸（静岡市）','別邸5棟すべてにプライベートサウナ。工芸の宿の一棟貸し。',['別邸5棟全て','プライベートサウナ','一棟貸し']),
 ('静岡・熱海','moon-and-sun-atami','The Moon and Sun 熱海','全4ヴィラにフィンランド式サウナ。一部ヴィラは冷水バス付き。',['全4ヴィラ','フィンランド式','冷水バス（一部）']),
 ('岐阜・下呂','armeria-rozeo','ホテルくさかべアルメリア「ロゼオ」（下呂温泉）','プライベートサウナと温泉露天風呂、水風呂付きの客室。下呂温泉の大型ホテルの一室。',['水風呂あり','温泉露天風呂','下呂温泉']),
 ('三重・鳥羽','ohtaya-toba','旅館大田家 HEALING STAY（鳥羽・相差）','プライベートサウナ付き客室7室はセルフロウリュ可。海女の町の旅館。',['サウナ付き7室','セルフロウリュ可','1泊2食24,500円／人〜']),
 ('三重・志摩','others-iseshima','Others アザーズ伊勢志摩','棟専用サウナは24時間利用可。プールでクールダウンするヴィラ。',['24時間利用可','棟専用サウナ','プール']),
 ('新潟・妙高','sauna-in-myoko','サウナイン新潟妙高高原（sauna9）','客室サウナは「永久」「永遠」の2室のみと公式FAQに明記。妙高高原のサウナ宿。',['サウナ付き2室','妙高高原','公式FAQで明記']),
 ('富山・滑川','grappa-namerikawa','Namerikawa Granvilla Grappa（滑川）','全室客室サウナ付き。バレルサウナと水風呂、24時間利用可。',['全室サウナ付き','バレルサウナ','水風呂あり']),
 ('富山・富山市','oll-toyama','OLL GUESTHOUSE and SAUNA（富山市）','1棟貸しヴィラホテル内に本格サウナ。富山市内の貸切型。',['1棟貸し','本格サウナ','富山市内']),
 ('石川・金沢','tsuruko-kanazawa','旅館 つる幸（金沢）','「幸聚」は露天風呂内にサウナ、「慈白」は客内にスチームサウナ。金沢の旅館の2タイプ。',['露天風呂内サウナ','スチームサウナ','金沢の旅館']),
 ('福井・あわら','housen-ruri','グランディア芳泉「瑠璃」（あわら温泉）','客室内ロウリュサウナと水風呂の新客室2室。2025年12月開業。',['ロウリュ可','水風呂あり','新客室2室']),
 ('山梨・山中湖','kanoa-yamanakako','KANOA THE VILLAS 富士山中湖','全室に客室サウナ、温泉スペースに水風呂。山中湖のヴィラ。',['全室サウナ付き','水風呂あり','山中湖']),
 ('長野・軽井沢','glamday-yamanofumoto','GLAMDAY STYLE HOTEL SUITE 山ノ麓（軽井沢）','客室にプライベートサウナと外気浴スペース。軽井沢の上位帯スイート。',['プライベートサウナ','外気浴スペース','軽井沢']),
 ('長野・軽井沢','glamday-kawanone','GLAMDAY STYLE HOTEL SUITE 川ノ音（軽井沢）','全室バスルームにサウナ、隣接テラスで外気浴。川の音の立地。',['全室サウナ付き','テラス外気浴','軽井沢']),
]
card_html=''.join(f'<div class="card"><span class="badge">{b}</span><h3><a href="hotel/{s}.html">{t}</a></h3><p>{p}</p><div class="spec-chips">'+''.join(f'<span class="spec-chip">{c}</span>' for c in chips)+'</div></div>\n' for b,s,t,p,chips in cards)
end_marker='</div>\n<h2 id="compare">'
assert end_marker in idx
idx=idx.replace(end_marker, card_html+'</div>\n<h2 id="compare">',1)
rows=[
 ('fuji-seiran','静岡・沼津','全5室（スイート）','客室サウナ','確認中','確認中'),
 ('sky-hill-izukogen','静岡・伊東','サウナ付き2室','客室サウナ','確認中','確認中'),
 ('waraku-bettei','静岡・静岡市','別邸5棟','プライベートサウナ','確認中','確認中'),
 ('moon-and-sun-atami','静岡・熱海','全4ヴィラ','フィンランド式サウナ','確認中','冷水バス（一部ヴィラ）'),
 ('armeria-rozeo','岐阜・下呂','ロゼオ','プライベートサウナ','確認中','あり'),
 ('ohtaya-toba','三重・鳥羽','サウナ付き客室7室','フィンランド式サウナ','可（セルフ）','確認中'),
 ('others-iseshima','三重・志摩','棟専用サウナ','プライベートサウナ','確認中','プールでクールダウン'),
 ('sauna-in-myoko','新潟・妙高','「永久」「永遠」2室','客室サウナ','確認中','確認中'),
 ('grappa-namerikawa','富山・滑川','全室','バレルサウナ','確認中','あり'),
 ('oll-toyama','富山・富山市','ヴィラ全体（1棟貸し）','本格サウナ','確認中','確認中'),
 ('tsuruko-kanazawa','石川・金沢','幸聚／慈白','露天風呂内サウナ／スチーム','—','確認中'),
 ('housen-ruri','福井・あわら','瑠璃（2室）','ロウリュサウナ','可','あり'),
 ('kanoa-yamanakako','山梨・山中湖','全室','客室サウナ','確認中','あり（温泉スペース）'),
 ('glamday-yamanofumoto','長野・軽井沢','ホテルスイート','プライベートサウナ','確認中','確認中'),
 ('glamday-kawanone','長野・軽井沢','全室（バスルーム）','サウナ','確認中','確認中'),
]
names={s:t for _,s,t,_ in [(c[0],c[1],c[2],c[3]) for c in cards]}
names={c[1]:c[2] for c in cards}
row_html=''.join(f'<tr><td><a href="hotel/{s}.html">{names[s]}</a></td><td>{a}</td><td>{room}</td><td>{st}</td><td>{loy}</td><td>{wb}</td><td><span class="price-na">確認中</span></td></tr>\n' for s,a,room,st,loy,wb in rows)
ti=idx.index('</table>')
idx=idx[:ti]+row_html+idx[ti:]
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index updated')

# ---------- area/chubu.html ----------
p=BASE+'area/chubu.html'
t=open(p,encoding='utf-8').read()
t=t.replace('中部エリアの一覧です。愛知・静岡・石川・山梨・長野・新潟・富山・福井・岐阜・三重の24軒で、掲載エリアの中で最多です。','中部エリアの一覧です。愛知・静岡・石川・山梨・長野・新潟・富山・福井・岐阜・三重の39軒で、掲載エリアの中で最多です。')
arows=[(c[1],c[2],c[0],r[2],r[3],r[4],r[5]) for c,r in zip(cards,rows)]
rows_html=''.join('<tr><td><a href="../hotel/%s.html">%s</a>（%s）</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td></tr>\n' % r for r in arows)
ti=t.index('</table>')
t=t[:ti]+rows_html+t[ti:]
def add_items(mm):
    body=mm.group(0)
    poss=[int(x) for x in re.findall(r'"position": (\d+)', body)]
    nxt=max(poss)+1 if poss else 1
    items=','.join(json.dumps({"@type":"ListItem","position":nxt+i,"name":names[s],"url":f"https://saunaoyado.com/hotel/{s}.html"},ensure_ascii=False,separators=(', ',': ')) for i,s in enumerate(names))
    return body[:-2]+', '+items+body[-2:]
t=re.sub(r'\{"@context": "https://schema\.org", "@type": "ItemList".*?\]\}', add_items, t, count=1, flags=re.S)
open(p,'w',encoding='utf-8').write(t)
print('area chubu updated')

# ---------- sitemap (facilities; article added separately) ----------
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{f["slug"]}.html</loc><lastmod>2026-12-06</lastmod><priority>0.7</priority></url>\n' for f in FAC)
sm=sm.replace('</urlset>', add+'</urlset>')
sm=re.sub(r'(<loc>https://saunaoyado\.com/area/chubu\.html</loc><lastmod>)[^<]+', r'\g<1>2026-12-06', sm)
sm=re.sub(r'(<loc>https://saunaoyado\.com/</loc><lastmod>)[^<]+', r'\g<1>2026-12-06', sm)
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('sitemap updated')
