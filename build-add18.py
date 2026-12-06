#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第18便: 新規発掘3軒 雅叙園東京LXR / 湯導-yudo-淡路 / YUTORIBASTAY ATAMI"""
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
HEAD="""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
def load_parts(srcfile):
    src=open(BASE+srcfile,encoding='utf-8').read()
    return src[src.index('<header'):src.index('<main>')], src[src.index('</main>')+len('</main>'):]
KH, KF = load_parts('hotel/fav-lux-nagasaki.html')
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
FACILITIES=[
 dict(area='kanto', area_name='関東', header=KH, footer=KF,
  slug='gajoen-tokyo-lxr', name='雅叙園東京 LXRホテルズ＆リゾーツ（東京・目黒）',
  title='雅叙園東京 LXR｜リニューアル11室は全室プライベートサウナ付き、70〜120㎡・2026年12月3日グランドオープン',
  desc='東京都目黒区下目黒の雅叙園東京 LXRホテルズ＆リゾーツ。ヒルトン公式サイトとホテルの発表で、2026年12月3日にグランドオープンしたリニューアル客室11室（70〜120㎡）の全室にプライベートサウナがあることを確認。全60室、約2,500点の日本美術、チェックイン15時・チェックアウト12時。',
  addr='東京都目黒区下目黒1-8-1',
  spec=[('対象','リニューアル客室11室の客室内プライベートサウナ（プレミアムデラックススイート／プレミアムデラックスルーム キング・ツイン／デラックスルームリバービュー）。その他の客室タイプにサウナがあるかは公式で確認できず確認中'),('サウナ種別','客室内のプライベートサウナ（ヒルトン公式サイトに「ジェットバスやサウナなどのプライベートなウェルネスアメニティ」と記載）'),('セルフロウリュ','公式の客室案内にロウリュ可否の明記なし（確認中）。ハーブの香りと音楽を使うセルフガイド式プログラム「Spirited Retreat（ハーバルリトリート）」はこのサウナを使う'),('水風呂','客室内の水風呂の明記は公式で確認できず確認中'),('客室','リニューアル11室は全室70㎡以上。プレミアムデラックススイート120㎡・定員4名・1室／プレミアムデラックスルーム80㎡・定員4名・キング6室＋ツイン3室／デラックスルームリバービュー70㎡・定員3名・1室。全客室数は60室'),('建物','1928年創業の雅叙園が、ヒルトンのラグジュアリーコレクション「LXRホテルズ＆リゾーツ」として2026年12月3日グランドオープン（先行営業は2026年7月27日から）。館内には約2,500点の日本美術と「百段階段」'),('所在地・アクセス','東京都目黒区下目黒1-8-1。目黒駅・目黒川の桜並木から徒歩数分（ヒルトン公式サイト）。チェックイン15:00／チェックアウト12:00'),('公式確認日',DATE+'（ヒルトン公式サイトとホテルのグランドオープン発表で確認）')],
  conclusion='雅叙園で客室サウナがあるのは、<strong>2026年12月のリニューアルで生まれ変わった11室だけ</strong>です。いちばん小さい部屋でも70㎡、いちばん大きいスイートは120㎡。サウナの設備競争ではなく、約100年続く美術館のような館内で、部屋にまで熱を持ち込んだホテルです。水風呂やロウリュの仕様は公式に出ていないので、サウナの作り込みで選ぶ宿ではありません。',
  reasons=[('東京のど真ん中で、チェックアウトが12時。','目黒駅から徒歩数分の都心ホテルで、チェックアウトは12時です。朝にサウナへ入ってからゆっくり支度する時間が、都心のホテルでは意外と取りにくい組み合わせです。'),('11室しかない、という取りにくさも含めて。','全60室のうちサウナ付きは11室。週末はまずこの11室の空きから日程が決まります。「雅叙園に泊まる」ではなく「サウナ付きの11室を取る」が先です。'),('ハーブのプログラムがサウナ前提で用意されている。','「Spirited Retreat」は客室のプライベートサウナでハーブの香りと音楽を使うセルフガイド式のプログラムです。設備を置いて終わりではなく、使い方までホテル側が用意している例は多くありません。')],
  notes=['サウナ付きはリニューアル11室のみです。予約時は客室名（プレミアムデラックス／デラックスルームリバービュー）まで確認してください。','水風呂・ロウリュの有無は公式案内で確認できませんでした。水風呂必須の人は、予約前にホテルへ直接確認するのが確実です。','価格は公式の客室ページで確定できなかったため、バッジ・価格表示は付けていません。予約画面で確認してください。'],
  related=[('okura-tokyo-heritage.html','オークラ東京 ヘリテージウイング（東京・虎ノ門）'),('hotel-minato-azabujuban.html','ホテルミナト麻布十番（東京・麻布十番）'),('saunaland-asakusa.html','サウナランド浅草（東京・浅草）')],
  extra='東京の掲載は、浅草や北参道のサウナ特化型と、麻布・虎ノ門のホテル型が中心でした。目黒に「老舗の美術館ホテル型」が1軒入ります。サウナの温度や水風呂の冷たさを比べる相手ではなく、館内の美術と部屋の広さに、熱が付いてくる宿です。',
  official='https://www.hilton.com/ja/hotels/tyoolol-gajoen-tokyo/（ヒルトン公式サイト）'),
 dict(area='kansai', area_name='関西', header=KH, footer=KF,
  slug='yudo-awaji', name='みけつくに淡路島 湯導-yudo-（兵庫・南あわじ）',
  title='湯導-yudo- 淡路島｜全3棟に24時間バレルサウナと専用水風呂、人工ラドン露天風呂まで付く1日3組のキャビン',
  desc='兵庫県南あわじ市松帆西路のみけつくに淡路島 湯導-yudo-。公式サイトで、2026年10月23日開業の全3棟（1日3組限定）すべてに、24時間使えるプライベートバレルサウナと専用水風呂、人工ラドン温泉の露天風呂があることを確認。各棟キッチンとBBQガーデン付き。公式サイトで確認。',
  addr='兵庫県南あわじ市松帆西路368-1',
  spec=[('対象','全3棟のアウトドアキャビン（1日3組限定）。全棟に棟専用のバレルサウナ・水風呂・露天風呂'),('サウナ種別','プライベートバレルサウナ。滞在中24時間利用可（公式サイト）'),('セルフロウリュ','公式サイトにロウリュ可否の明記なし（確認中）'),('水風呂','各棟に専用の水風呂あり（公式サイト）'),('外気浴・休憩','プライベートテラスで外気浴。サウナのあとは各棟の露天風呂（特殊セラミックスを用いた人工ラドン温泉）へ'),('客室','独立した全3棟のキャビン。各棟にプライベートキッチン（調理器具付き）とBBQガーデン。食材の持ち込み可、淡路牛などのBBQ食材プランあり。チェックイン15:00／チェックアウト10:00'),('開業','2026年10月23日開業（運営発表）'),('所在地・アクセス','兵庫県南あわじ市松帆西路368-1。神戸淡路鳴門自動車道 西淡三原ICから車で2分。各棟に無料駐車場'),('公式確認日',DATE+'（公式サイトで確認）')],
  conclusion='湯導-yudo-は、淡路島の最南端・南あわじにできた<strong>全3棟だけのキャビン</strong>です。全棟にバレルサウナと専用水風呂が付き、サウナは24時間いつでも使えます。しかも締めは露天風呂（人工ラドン温泉）。サウナ→水風呂→露天風呂の全部が棟の中で閉じる作りで、淡路島の掲載ではこの組み合わせが初めてです。',
  reasons=[('24時間、という利用時間の長さ。','サウナの利用時間を区切らない宿は、淡路島の掲載でも少数です。朝の目覚めにも、BBQのあとにも、夜中にも入れる。時間を気にしない設計が、この宿のいちばんの個性です。'),('サウナのあとに露天風呂がある。','水風呂で冷ましたあと、もう一度湯に浸かれる棟は多くありません。特殊セラミックスの人工ラドン温泉で、天然温泉ではないことは公式も明記しています。'),('食が「御食国」の文脈で組まれている。','淡路牛・淡路ポーク・しらすのBBQプランに加え、持ち込みも自由でキッチン付き。サウナのあとの食事を外に探しに行かなくて済みます。')],
  notes=['ロウリュの可否は公式サイトで確認できませんでした。ロウリュ必須の人は予約前に施設へ確認してください。','露天風呂は天然温泉ではなく、特殊セラミックスを用いた人工ラドン温泉です（公式表記のまま掲載）。','チェックアウトは10時と早めです。朝サウナの時間は逆算して確保してください。','価格は公式サイトで確認できなかったため、バッジ・価格表示は付けていません。予約画面で確認してください。'],
  related=[('awana-awaji.html','淡凪 -Awana-（兵庫・南あわじ）'),('hotel-anaga-totonou.html','HOTEL ANAGA「TOTONOUスイート ～澄～」（兵庫・南あわじ）'),('boxy-awaji.html','THE BOXY AWAJI（兵庫・淡路島）')],
  extra='南あわじの掲載は、ホテルアナガの1室限定スイートと淡凪の一棟型がありました。湯導はその中間にあたる「キャビン型」で、全棟サウナ付き・24時間という条件は島の南側では初めてです。慶野松原まで近いので、海水浴の季節は海とサウナの往復もできます。',
  official='https://www.saunaglamping-awaji.com/（公式サイト）'),
 dict(area='chubu', area_name='中部', header=KH, footer=KF,
  slug='yutoriba-atami', name='YUTORIBASTAY ATAMI（静岡・熱海）',
  title='YUTORIBASTAY ATAMI｜サウナメーカーが作った一棟貸し、HUUMストーブ85〜90℃・セルフロウリュ可、熱海駅徒歩10分',
  desc='静岡県熱海市海光町のYUTORIBASTAY ATAMI。運営会社Vanwavesの発表で、2026年11月に開業した最大8名の一棟貸しに、サーモウッドヒノキのサウナ室（HUUM製ストーブ・室温85〜90℃・セルフロウリュ可）と陶器の水風呂、熱海温泉の露天風呂があることを確認。1棟1泊40,000円から。',
  addr='静岡県熱海市海光町8-11',
  spec=[('対象','一棟まるごと貸切（最大8名）。棟専用のサウナ室と水風呂'),('サウナ種別','サーモウッド（高温高圧処理材）のヒノキで作ったサウナ室。ストーブはHUUMの電気ストーブ、室温85〜90℃（運営会社発表）'),('セルフロウリュ','可。サウナ利用時間は7:00〜21:00'),('水風呂','陶器製の浴槽の水風呂（サウナ室の隣）'),('外気浴・休憩','海を望む一棟の敷地内で外気浴。熱海温泉を引いた露天風呂（利用時間16:30〜21:00）も貸切で使える'),('客室','92㎡・3DKの一棟貸し。1953年築の建物を改修。キッチン（ガス）、プロジェクター、洗濯機・乾燥機、Wi-Fi。チェックイン16:00／チェックアウト11:00'),('価格','1棟1泊 40,000円から（時期により変動。運営会社の開業発表に記載、'+DATE+'確認）。人数割ではなく棟単位の料金'),('開業・運営','2026年11月開業（予約開始は11月16日）。運営はサウナの設計・製造・施工を行うVanwaves。自社のサウナを体験できる「泊まれるショールーム」も兼ねる'),('所在地・アクセス','静岡県熱海市海光町8-11。JR熱海駅から徒歩約10分。室内禁煙、ペット不可'),('公式確認日',DATE+'（運営会社の開業発表で確認）')],
  conclusion='YUTORIBASTAYは、宿のオーナーが後からサウナを足したのではなく、<strong>サウナを作る会社が自分で作って自分で貸している一棟</strong>です。ストーブはHUUM、室温85〜90℃、セルフロウリュ可と、仕様が数字で発表されています。熱海駅から徒歩10分で、温泉の露天風呂まで貸切。サウナの作りで選びたい人の、熱海での新しい選択肢です。',
  reasons=[('仕様が数字で出ている。','「サーモウッドのヒノキ」「HUUMの電気ストーブ」「85〜90℃」と、素材と熱源と温度が運営発表に明記されています。サウナメーカー自身の宿なので、設備の説明が具体的です。'),('料金が棟単位で読みやすい。','1棟1泊40,000円から（時期で変動）。最大8名まで同じ棟料金なので、大人数ほど1人あたりは下がります。熱海の掲載では珍しく、開業時点で料金の目安が公式に出ている宿です。'),('温泉の露天風呂の時間が区切られている点は正直に。','引湯の露天風呂は16:30〜21:00、サウナは7:00〜21:00まで。24時間ではない代わりに、駅徒歩10分でこの設備が貸切になります。夜更かし型ではなく、夕方に熱と湯を済ませる滞在向きです。')],
  notes=['サウナは7:00〜21:00、温泉露天風呂は16:30〜21:00と、どちらも利用時間が決まっています。深夜・早朝のサウナはできません。','予約は運営発表に案内された予約ページ（chillnn）から。空室と総額はそちらで確認してください。','最大8名の一棟貸しです。少人数だと棟料金のまま割高になります。'],
  related=[('atami-fuga.html','熱海風雅（静岡・熱海）'),('ishinoya-atami.html','ISHINOYA 熱海（静岡・熱海）'),('moon-and-sun-atami.html','The Moon and Sun 熱海（静岡・熱海）')],
  extra='熱海の掲載は、ホテル型（ISHINOYA）、2室限定のバレルサウナ（熱海風雅）、ヴィラ型（Moon and Sun）に、一棟貸しの古民家型が加わりました。駅からの近さではこの棟がいちばん上で、サウナの仕様の具体さでも並ぶものがありません。',
  official='https://www.chillnn.com/ja/1a161edc8663de/（運営会社の開業発表に案内された予約ページ）'),
]
AREA_ROWS={
 'gajoen-tokyo-lxr':'<tr><td><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXRホテルズ＆リゾーツ</a>（東京・目黒）</td><td>リニューアル11室の客室内サウナ</td><td>プライベートサウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/gajoen-tokyo-lxr.html">詳細と予約状況</a></td></tr>',
 'yudo-awaji':'<tr><td><a href="../hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a>（兵庫・南あわじ）</td><td>全棟のバレルサウナ（24時間）</td><td>バレルサウナ</td><td>確認中</td><td>棟専用水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/yudo-awaji.html">詳細と予約状況</a></td></tr>',
 'yutoriba-atami':'<tr><td><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海）</td><td>一棟貸しの棟専用サウナ室</td><td>ヒノキサウナ（HUUM・85〜90℃）</td><td>可</td><td>陶器の水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/yutoriba-atami.html">詳細と予約状況</a></td></tr>',
}
INDEX_CARDS={
 'gajoen-tokyo-lxr':'<div class="card"><span class="badge">東京・目黒</span><h3><a href="hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXRホテルズ＆リゾーツ</a></h3><p>2026年12月グランドオープン。リニューアル11室は全室プライベートサウナ付き、70㎡から。</p><div class="spec-chips"><span class="spec-chip">11室限定</span><span class="spec-chip">目黒駅徒歩圏</span></div></div>',
 'yudo-awaji':'<div class="card"><span class="badge">兵庫・南あわじ</span><h3><a href="hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a></h3><p>淡路島最南端の全3棟キャビン。バレルサウナは24時間、水風呂と人工ラドン露天風呂まで棟専用。</p><div class="spec-chips"><span class="spec-chip">1日3組</span><span class="spec-chip">24時間サウナ</span></div></div>',
 'yutoriba-atami':'<div class="card"><span class="badge">静岡・熱海</span><h3><a href="hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a></h3><p>サウナメーカー運営の一棟貸し。HUUMストーブ85〜90℃・セルフロウリュ可、熱海駅徒歩10分。</p><div class="spec-chips"><span class="spec-chip">一棟貸し</span><span class="spec-chip">温泉露天風呂</span></div></div>',
}
INDEX_ROWS={
 'gajoen-tokyo-lxr':'<tr><td><a href="hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXRホテルズ＆リゾーツ</a></td><td>東京・目黒</td><td>リニューアル11室の客室内サウナ</td><td>プライベートサウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/gajoen-tokyo-lxr.html">詳細と予約状況</a></td></tr>',
 'yudo-awaji':'<tr><td><a href="hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a></td><td>兵庫・南あわじ</td><td>全棟のバレルサウナ（24時間）</td><td>バレルサウナ</td><td>確認中</td><td>棟専用水風呂</td><td><span class="price-na">確認中</span></td><td><a href="hotel/yudo-awaji.html">詳細と予約状況</a></td></tr>',
 'yutoriba-atami':'<tr><td><a href="hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a></td><td>静岡・熱海</td><td>一棟貸しの棟専用サウナ室</td><td>ヒノキサウナ（HUUM・85〜90℃）</td><td>可</td><td>陶器の水風呂</td><td><span class="price-na">確認中</span></td><td><a href="hotel/yutoriba-atami.html">詳細と予約状況</a></td></tr>',
}
for f in FACILITIES:
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area_name']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    art={'gajoen-tokyo-lxr':'','yudo-awaji':'<li><a href="../articles/awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a></li>','yutoriba-atami':'<li><a href="../articles/atami-sauna-rooms.html">熱海で客室サウナ付きの宿を選ぶ</a></li>'}[slug]
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{f['area']}.html">{f['area_name']}の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<div class="conclusion">{f['conclusion']}</div>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec_html}</table>
<h2>選ぶ理由は3つ</h2>
<ol>
{reasons_html}
</ol>
<h2>注意点</h2>
<ul class="check">{notes_html}</ul>
{CTA}
<h2>同じエリアのサウナ付き客室</h2><ul>{related_html}</ul><h2>スペックから読み解く滞在のポイント</h2>
<p>{f['extra']}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{f['area']}.html">{f['area_name']}の客室サウナ付きホテル一覧</a></li>
{art}
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+f['header']+main+f['footer']
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)

def upd(path, fn):
    p=BASE+path
    s=open(p,encoding='utf-8').read()
    s2=fn(s)
    assert s2!=s, 'no change: '+path
    open(p,'w',encoding='utf-8').write(s2)
    print('updated',path)

# area pages: row + ItemList + count
AREA_COUNT={'kanto':('41軒','42軒'),'chubu':('40軒','41軒'),'kansai':('42軒','43軒')}
for f in FACILITIES:
    area=f['area']; slug=f['slug']
    def mk(area=area, slug=slug, name=f['name']):
        def fn(s):
            row=AREA_ROWS[slug]
            assert slug not in s
            s=s.replace('</table>', row+'</table>',1)
            m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
            items=m.group(1)
            pos=items.count('"ListItem"')+1
            new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "{name.split("（")[0]}", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
            s=s[:m.start(1)]+items+new_item+s[m.end(1):]
            old,new=AREA_COUNT[area]
            assert old in s
            s=s.replace(old,new,1)
            return s
        return fn
    upd(f'area/{area}.html', mk())

# index: cards + compare rows + counts
idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']
    assert slug not in idx
    # card: insert before the closing of the facility grid — append after last existing card of previous run (kamome card line)
    anchor='<div class="card"><span class="badge">兵庫・神戸</span><h3><a href="hotel/base-layer-kobe.html">'
    i=idx.index(anchor)
    line_start=idx.rindex('<div class="card">',0,i)
    # simpler: insert new cards right before the kamome card block start (line of kamome card)
    kamome=idx.index('<div class="card"><span class="badge">兵庫・淡路市</span>')
    idx=idx[:kamome]+INDEX_CARDS[slug]+'\n'+idx[kamome:]
    # compare row: append before end of compare table — insert after kamome row
    krow_end=idx.index('</tr>', idx.index('hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a></td>'))+len('</tr>')
    idx=idx[:krow_end]+'\n'+INDEX_ROWS[slug]+idx[krow_end:]
for old,new in [('全国227軒（個別ページ226軒＋補欠掲載1軒）','全国230軒（個別ページ229軒＋補欠掲載1軒）'),('全226軒（＋補欠掲載1軒）','全229軒（＋補欠掲載1軒）'),('226軒中43軒','229軒中43軒'),('関西42軒を','関西43軒を')]:
    assert old in idx, old
    idx=idx.replace(old,new,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('updated index.html')

# sitemap
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{f["slug"]}.html</loc><lastmod>2026-12-06</lastmod></url>\n' for f in FACILITIES)
assert 'gajoen-tokyo-lxr' not in sm
sm=sm.replace('</urlset>', add+'</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('updated sitemap.xml')
print('done')
