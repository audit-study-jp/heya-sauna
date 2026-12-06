#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第16便: 見送り再確認・新規発掘3軒 三木屋(城崎) / グランマーレ淡路(モルトドーム) / 熱海風雅"""
import json, io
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
KH, KF = load_parts('hotel/fav-lux-nagasaki.html')   # 関西パンくず源
CH, CF = load_parts('hotel/ishinoya-atami.html')     # 中部パンくず源
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の棟・客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'

FACILITIES=[
 dict(area='kansai', area_name='関西', header=KH, footer=KF,
  slug='mikiya-kinosaki', name='城崎温泉 三木屋（兵庫・豊岡）',
  title='城崎温泉 三木屋｜特別室22号室だけのスチームサウナ、106㎡・ヒバ風呂付き、志賀直哉ゆかりの登録有形文化財の宿',
  desc='兵庫県豊岡市城崎町湯島の城崎温泉 三木屋。公式サイト（現行ドメイン）の客室ページで、特別室22号室（106㎡・定員5名・庭園向き）に青森ヒバの浴槽とスチームサウナルームがあることを確認。客室の浴槽は温泉ではなく沸かし湯である点も公式系情報で明記。水風呂は確認中と明記。公式サイトで確認。',
  addr='兵庫県豊岡市城崎町湯島487',
  spec=[('対象','特別室22号室（1室のみ）の客室内スチームサウナルーム。他の客室には客室サウナなし'),('サウナ種別','スチームサウナ（客室の浴室部分に設置。ドライサウナではない）'),('セルフロウリュ','スチーム式のため対象外（公式サイトにロウリュの案内なし）'),('水風呂','客室の浴槽は青森ヒバ製で、城崎温泉の規則により温泉水ではなく沸かした水道水（公式系案内に明記）。冷水専用の水風呂の案内は確認できなかったため確認中'),('外気浴・休憩','庭園向きの縁側（公式サイト）。外湯巡りの合間に部屋へ戻る使い方もできる立地'),('客室','特別室22号室: 106㎡（当館最大）／和室10畳＋ベッドルーム／定員5名／1階／庭園向き。2022年改装（公式サイトの客室ページ）'),('建物','1927年再建の木造建築で登録有形文化財。全16室。エレベーターなし（公式サイト）'),('所在地・アクセス','兵庫県豊岡市城崎町湯島487。JR城崎温泉駅から徒歩約15分、12:30〜18:00到着の特急に合わせた共同送迎バスあり（公式サイトの交通案内）'),('公式確認日',DATE+'（公式サイト現行ドメインの客室ページ・交通案内で確認）')],
  conclusion='三木屋でサウナがあるのは、<strong>全16室のうち特別室22号室だけ</strong>です。106㎡の和洋室に、青森ヒバの浴槽とスチームサウナルームが付きます。ドライサウナではなく蒸気のサウナで、浴槽のお湯も温泉ではなく沸かし湯——そこを分かったうえで選ぶ宿です。温泉そのものは館内の内湯と城崎の外湯巡りで入ります。',
  reasons=[('志賀直哉が通った宿の、いちばん広い部屋。','高松宮殿下を迎えた歴史を持ち、2022年の改装で玄関の欅の一枚板と書院造の和室を残したまま、浴室側だけ御影石とヒバで作り直されています。サウナはその改装で入った側の設備です。'),('スチームだから、熱の質が違う。','ドライの高温ではなく蒸気で包まれるタイプです。城崎で外湯を歩き回った日の最後に、部屋の中で静かに蒸される、という順番がこの部屋の使い方になります。'),('部屋のお湯は温泉ではない、と先に書いておく。','城崎温泉の規則で客室浴槽は沸かし湯です。知らずに「部屋で温泉」と思って予約すると食い違います。温泉は内湯2種と外湯7湯が本命で、部屋は蒸気とヒバの香りの場所、と割り切ると選びやすくなります。')],
  notes=['サウナ付きは特別室22号室のみです。他の客室タイプには客室サウナはありません。','客室のヒバ浴槽は温泉水ではなく沸かした水道水です（城崎温泉の規則による）。','未就学児は宿泊できない決まりがあります（公式系案内）。小さな子ども連れは対象外です。','建物にエレベーターはなく階段があります。22号室は1階ですが、段差の有無は予約時に確認を。'],
  related=[('setre-himeji.html','セトレハイランドヴィラ姫路「TOTONOI」（兵庫・姫路）'),('maikovilla-kobe.html','舞子ビラ神戸（兵庫・神戸）'),('arima-nebi.html','有馬温泉 nebi（兵庫・神戸）')],
  extra='城崎は「外湯巡りの町」で、客室サウナの文脈ではこれまで空白でした。三木屋の22号室は、その外湯巡りの対極ではなく延長にあります。7つの外湯を歩いたあと、宿に戻って蒸気の中で脚を伸ばす。サウナの温度やロウリュの派手さで選ぶ宿ではなく、300年の宿の改装室という一点で選ぶ宿です。',
  official='https://kinosaki-mikiya.jp/room/room02/（公式サイト・特別室22号室）'),
 dict(area='kansai', area_name='関西', header=KH, footer=KF,
  slug='glammare-awaji', name='グランマーレ淡路（GLAMP MARE）（兵庫・淡路市）',
  title='グランマーレ淡路｜モルトドーム限定の薪サウナ「Aurora」、ストーン210kg・時間制限なし、淡路市釜口の海辺5棟',
  desc='兵庫県淡路市釜口のグランマーレ淡路。公式サイトで、全5棟のうちモルトドーム（76㎡・大人4〜10名）限定でプライベート薪サウナ「Aurora」（カナディアンサウナ、L字型2段ベンチ、利用時間の制限なし）が2026年夏に導入されたことを確認。全棟に客室温泉風呂付き。水風呂は公式で確認できず確認中と明記。公式サイトで確認。',
  addr='兵庫県淡路市釜口字津田2013',
  spec=[('対象','モルトドーム（1棟）専用デッキのプライベートサウナ。他の棟（ベレットテント／マーレドーム）にはサウナなし'),('サウナ種別','薪サウナ「Aurora」（カナディアンサウナ）。正面は大きなガラス窓、ベンチはウェスタンレッドシダーのL字型2段（公式サイト）'),('セルフロウリュ','薪ストーブ式。ストーン量210kg（運営会社の発表）。ロウリュの可否は公式サイト本文で明記を確認できなかったため確認中'),('水風呂','公式サイトで明記を確認できなかったため確認中。全棟に客室温泉風呂（単純温泉）あり'),('外気浴・休憩','棟専用デッキとプライベートガーデン、ファイヤーピット（公式サイト）。目の前は瀬戸内海'),('定員・棟数','全5棟（ベレットテント39㎡・2〜4名×3棟／マーレドーム38㎡・2〜5名×1棟／モルトドーム76㎡・4〜10名×1棟）。サウナはモルトドームのみ'),('所在地・アクセス','兵庫県淡路市釜口字津田2013。東浦ICから国道28号経由で約15分、神戸三宮から高速バス約1時間＋タクシー約15分（公式サイト）'),('公式確認日',DATE+'（公式サイトのトップで確認）')],
  conclusion='グランマーレ淡路のサウナは、<strong>全5棟のうちモルトドーム1棟だけ</strong>にあります。2026年夏に入った薪サウナ「Aurora」で、利用時間の制限なし。4〜10名の大人数棟に付くサウナなので、少人数ではそもそも対象の棟が違います。海辺のグランピングに、薪を足す手間ごと楽しむ熱が1棟分だけ増えた、という掲載です。',
  reasons=[('薪ストーブで、ストーンは210kg。','公式発表に数字が出ています。火が落ちれば自分で薪を足すタイプで、ボタンを押して待つサウナではありません。その手間を滞在の一部にしたいグループ向けです。'),('時間制限なし、は大人数棟の条件に合っている。','4〜10名が同じ棟にいると、入りたい時刻はばらけます。公式サイトが「制限なくお好きなタイミングで」と書く形は、この棟の人数だから効きます。定員はサウナ8名（公式発表）。'),('全棟に客室温泉風呂がある側の宿。','サウナのない棟でも温泉風呂は各棟にあります。サウナが要るかどうかで棟が決まり、温泉はどちらでも付いてくる、という選び分けができます。')],
  notes=['サウナ付きはモルトドームのみです。ベレットテント・マーレドームにはサウナはありません。','水風呂とロウリュの可否は公式サイト本文では確認できませんでした。予約前に公式予約画面か宿への問い合わせで確認してください。','モルトドーム限定プランは1棟99,000円（税込）から・4名まで同一料金（運営会社の発表。時期で変動）。価格は予約画面で最終確認を。'],
  related=[('sanu-awajishima-1st.html','SANU 2nd Home 淡路島1st（兵庫・淡路市）')],
  related2=[('sanu-awajishima-1st.html','SANU 2nd Home 淡路島1st（兵庫・淡路市）'),('hous-agal-awaji.html','HOUS_AGAL Beach Club & Villa 淡路（兵庫・洲本）'),('awana-awaji.html','淡凪 -Awana-（兵庫・南あわじ）')],
  extra='淡路島の掲載は、北東の高台（SANU）・洲本の東海岸（HOUS_AGAL）に、東海岸の釜口が加わりました。グランマーレは約2,700㎡に5棟だけという配置で、サウナはそのうち最も大きい1棟の専用デッキに建っています。ピザ窯と燻製器も同じ棟の限定設備で、「温める・焼く・燻す」が1棟に寄っているのがこの棟の性格です。',
  official='https://www.glamping-awaji.com/（公式サイト）'),
 dict(area='chubu', area_name='中部', header=CH, footer=CF,
  slug='atami-fuga', name='熱海風雅（静岡・熱海）',
  title='熱海風雅｜サウナ・半露天風呂付ツインは2室限定、バレルサウナとロウリュ、ジャグジーはクールダウンにも使える36.5㎡',
  desc='静岡県熱海市梅園町の熱海風雅。公式サイトの客室ページで、2026年8月オープンの「サウナ・半露天風呂付ツイン」（36.5㎡・定員3名・2室限定・本館）にバレルサウナ（ロウリュ可）とジャグジー付き半露天風呂があり、ジャグジーは温浴・クールダウンの両用と確認。半露天風呂は温泉ではない点も公式明記。公式サイトで確認。',
  addr='静岡県熱海市梅園町16-8',
  spec=[('対象','サウナ・半露天風呂付ツイン（2室限定・本館）の客室内バレルサウナ。2026年8月オープン'),('サウナ種別','バレルサウナ（客室内）。サウナ内でロウリュ可（公式サイトの客室ページ）'),('セルフロウリュ','可（公式サイトに「サウナ内ではロウリュもお楽しみいただけます」と明記）'),('水風呂','専用の水風呂ではなく、ジャグジー付き半露天風呂を温浴・クールダウンのどちらにも使える形（公式サイト）。半露天風呂は温泉ではありません'),('外気浴・休憩','半露天風呂まわりと客室内。この客室タイプに眺望はありません（公式サイト）'),('客室','36.5㎡／定員3名／2室／本館。眺望なし（公式サイトの客室ページ）'),('所在地・アクセス','静岡県熱海市梅園町16-8。熱海駅から車で約15分、来宮駅から無料送迎あり（要予約。公式・運営会社発表）'),('公式確認日',DATE+'（公式サイトの客室ページで確認）')],
  conclusion='熱海風雅でサウナがあるのは、<strong>2026年8月に開いた「サウナ・半露天風呂付ツイン」2室だけ</strong>です。客室内のバレルサウナでロウリュができ、隣のジャグジー半露天風呂は温浴にもクールダウンにも使えます。ただし半露天風呂は温泉ではなく、部屋に眺望もありません。熱海の温泉は大浴場で、部屋はサウナのために取る——そういう割り切りが要る客室です。',
  reasons=[('ロウリュ可、と公式の客室ページに書いてある。','バレルサウナ＋ロウリュ可＋ジャグジーのクールダウンまで、客室ページの数行で一続きに確認できます。熱海のホテル型でこの組み合わせはまだ少数です。'),('水風呂の代わりにジャグジー、という割り切りが公式に出ている。','「温浴・クールダウンどちらにも」という公式の書き方は、水風呂専用槽がない代わりの設計です。冷たさの強さを求める人は、大浴場側の設備と合わせて判断してください。'),('2室しかないので、日程より部屋が先。','46室規模の宿の中で2室です。熱海の花火の日などは特に、まずこの部屋タイプの空きから見るのが順番になります。')],
  notes=['サウナ付きは「サウナ・半露天風呂付ツイン」のみです。部屋タイプおまかせのプランではサウナのない部屋になる場合があります。','客室の半露天風呂は温泉ではありません。温泉は大浴場で入ります。','この客室タイプに眺望はありません（公式サイト）。海の眺めが目的の日は別の部屋タイプが向きます。'],
  related=[('ishinoya-atami.html','ISHINOYA 熱海（静岡・熱海）'),('moon-and-sun-atami.html','The Moon and Sun 熱海（静岡・熱海）'),('il-azzurri.html','Il Azzurri（静岡・西伊豆）')],
  extra='熱海の掲載は、ISHINOYA 熱海の高層階型と、Moon and Sunのヴィラ型に、梅園町のホテル型が加わりました。熱海風雅はリロホテルズ＆リゾーツの「風雅」シリーズで、箱根風雅とは姉妹館です。同じ熱海でも、駅からの送迎があるホテル型は、車なしの旅程に組みやすい側にあります。',
  official='https://www.atami-fuga.com/room（公式サイト・客室ページ）'),
]
for f in FACILITIES:
    # fix related for glammare (typo guard)
    if f['slug']=='glammare-awaji': f['related']=f['related2']
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area_name']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    extra_related = '<li><a href="../articles/atami-sauna-rooms.html">熱海で客室サウナ付きの宿を選ぶ</a></li>' if slug=='atami-fuga' else ( '<li><a href="../articles/awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a></li>' if slug=='glammare-awaji' else '')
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
{extra_related}
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+f['header']+main+f['footer']
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)
