#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第10便: 見送り再確認3軒（HOTEL h365／きたの風茶寮しおん／セトレ姫路TOTONOI）"""
import json, io, sys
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
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
UC='公式で明記を確認できなかったため確認中'
def page(f):
    an=f['area_name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":f['name'],"url":f"https://saunaoyado.com/hotel/{f['slug']}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr_short']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":an+"の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":f['name'],"item":f"https://saunaoyado.com/hotel/{f['slug']}.html"}]},ensure_ascii=False)
    spec=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes=''.join(f'<li>{n}</li>' for n in f['notes'])
    related=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{f['area']}.html">{an}の宿一覧</a><span class="sep">›</span><span class="current">{f['name']}</span></nav>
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
<li><a href="../area/{f['area']}.html">{an}の客室サウナ付きホテル一覧</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=f['slug'],ld1=ld1,ld2=ld2)+HEADER+main+FOOTER
    with io.open(BASE+'hotel/'+f['slug']+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',f['slug'])
def K(**kw): return kw
RK=[('oarai-park-hotel.html','大洗パークホテル（茨城・大洗）'),('yuluumu-mito.html','SPA＆ごはん ゆるうむ（茨城・水戸）')]
RH=[('hakone-fuga.html','箱根・風雅（神奈川・箱根）'),('okuyugawara-yui.html','奥湯河原 結唯（神奈川・湯河原）')]
RS=[('maikovilla-kobe.html','シーサイドホテル舞子ビラ神戸（兵庫・神戸）'),('arima-nebi.html','有馬温泉 nebi（兵庫・有馬）')]
FAC=[
K(area='kanto',area_name='関東',slug='hotel-h365',name='HOTEL h365（茨城・結城）',title='HOTEL h365｜山梨県産桧100%の手作りバレルサウナ付きDeluxeルーム、1日2組限定',desc='茨城県結城市のHOTEL h365。Deluxeルームに山梨県産桧100%のバレルサウナ（ロウリュ可）と屋外ジャグジー。1日2組限定の小さなホテル。公式サイトで確認。',addr_short='茨城県結城市結城12099-1',conclusion='対象は<strong>Deluxeルーム</strong>です。公式サイトによると、サウナは山梨県産の桧を100%使った職人の手作りバレルサウナで、ロウリュを滞在中の好きな時に楽しめます。冷ます側は専用の水風呂ではなく、屋外のジャグジーを「サウナ後の水浴」にも使う形です。その違いまで含めて書きます。',spec=[('対象客室','Deluxeルーム（国産桧サウナ＆ジャグジー付き）'),('サウナ種別','バレルサウナ（山梨県産桧100%・職人の手作り）'),('セルフロウリュ','可（滞在中好きな時に）'),('水風呂','専用槽はなし。屋外ジャグジーを温浴のほかサウナ後の水浴にも使う形（公式）'),('外気浴・休憩','屋外ジャグジーまわりの屋外空間。専用スペースの公式明記は確認中'),('所在地・アクセス','茨城県結城市結城12099-1'),('公式確認日',DATE+'（公式サイトで確認）')],reasons=[('桧の出どころが「山梨県産100%」と数字で書かれている。','素材の指定がここまで具体的なバレルサウナは多くありません。香りの強い桧に包まれて入る形です。'),('部屋のテーマが「睡眠」。','公式サイトによると、Deluxeルームは睡眠専門家のアドバイスを基に作られ、ベッドはドリームベッド社「Serta」のクイーンサイズ。サウナで入浴の質を上げ、眠りにつなげる設計です。'),('1日2組だけ、という小ささ。','公式のトップに「1日2組限定」とあります。もう1形態のドームテントと合わせても、泊まる組数はわずかです。')],notes=['水風呂は専用槽ではありません。屋外ジャグジーを水浴にも使う形です。冷水専用の設備を期待すると違うので、先に書いておきます。','ドームテントはサウナ付きではありません。対象はDeluxeルームです。','価格は公式ページで対象客室の表示を確認できなかったため、このページには載せていません。'],point='茨城県の掲載は海側の大洗パークホテルに続いて2軒目で、こちらは内陸の結城市です。「サウナで眠りの質を上げる」という組み立ては、観光よりも休息そのものが目的の夜に向きます。',related=RK,official='https://hotel-h365-yuki.com/guestroom/deluxe/'),
K(area='kanto',area_name='関東',slug='kitanokaze-saryo',name='きたの風茶寮「しおん」（神奈川・箱根）',title='きたの風茶寮「しおん」｜1室限定、スカイテラスにロウリュ可の客室サウナ・専用水風呂・大涌谷の白濁湯',desc='箱根・仙石原のきたの風茶寮。2026年10月に新設された客室「しおん」（1室限定）は、スカイテラスにロウリュ可能な客室サウナ・専用水風呂・大涌谷源泉掛け流しの白濁湯を備え、24時間使える。運営会社の公式発表で確認。',addr_short='神奈川県足柄下郡箱根町仙石原934-29',conclusion='対象は全10室のうち<strong>客室「しおん」の1室だけ</strong>です。運営会社の公式発表によると、新装されたスカイテラスに、ロウリュ可能な客室サウナ・専用水風呂・大涌谷源泉掛け流しの白濁湯が揃い、24時間すべてプライベートに使えます。熱と水と温泉が、同じテラスに集まった1室です。',spec=[('対象客室','プライベートサウナテラス付き客室「しおん」（1室限定・2026年10月5日新設）'),('広さ・定員','ダブルベッド2台（公式発表）。広さは確認中'),('サウナ種別','客室サウナ（スカイテラス）'),('セルフロウリュ','可'),('水風呂','あり（専用。「キリッと冷えた」と公式発表）'),('外気浴・休憩','あり（テラスのサンラウンジャー）'),('所在地・アクセス','神奈川県足柄下郡箱根町仙石原934-29'),('価格','新設記念プラン（公式HP限定・2026年10月5日〜12月23日）2名1室125,000円から（会員118,750円から）・2食付・税サ込（公式発表）'),('公式確認日',DATE+'（運営会社の公式発表で確認）')],reasons=[('テラスの上に、熱・水・湯の3点が並ぶ。','サウナの横に専用水風呂、その先に大涌谷の白濁湯。移動がテラスの中で終わります。'),('24時間、1室だけ。','深夜でも明け方でも、他の客と時間を分け合わずに使えます。'),('サウナ後の細部まで用意がある。','公式発表では、スポーツドリンク・麦茶・水のフリードリンクに、バニラアイスと季節のアイスまで付くとされています。熱のあとの甘いものまで含めた設計です。')],notes=['サウナ付きなのは「しおん」の1室のみです。他の客室は対象ではありません。','記念プランの案内は2026年12月23日までと公式発表にあります。それ以降の日程は公式サイトで最新のプランをご確認ください。','サウナの温度と水風呂の水温は、公式発表に数値がなかったため載せていません。'],point='箱根の掲載は湯河原・強羅・宮ノ下と増えてきましたが、仙石原で「サウナと源泉の湯が同じテラスにある」形はこの1室が初めてです。温泉地でサウナを妥協したくない人の受け皿になります。',related=RH,official='https://www.jiji.com/jc/article?k=000002099.000019483&g=prt（運営会社・野口観光マネジメントの公式発表）'),
K(area='kansai',area_name='関西',slug='setre-himeji',name='セトレハイランドヴィラ姫路「TOTONOI」（兵庫・姫路）',title='セトレハイランドヴィラ姫路「TOTONOI」｜部屋直結テラスに宮崎杉のバレルサウナ、最大7名・標高300m',desc='姫路市広嶺山のセトレハイランドヴィラ姫路。客室「TOTONOI」（2ベッドルーム・最大7名）のテラスに宮崎杉製バレルサウナ。公式サイトと運営会社の公式発表で確認。',addr_short='兵庫県姫路市広嶺山224-26',conclusion='対象は<strong>客室「TOTONOI」（2ベッドルーム・最大7名）</strong>です。運営会社の公式発表によると、泊まる部屋から直結したテラスに宮崎杉製のバレルサウナがあり、扉の反対側は全面ガラスで姫路の景色が望めます。公式サイトでも「最大7名で過ごすことができる、プライベートサウナ付きのお部屋」と案内されています。水風呂は公式発表で明記を確認できなかったため、確認中と正直に書きます。',spec=[('対象客室','客室「TOTONOI」（2ベッドルーム・最大7名）'),('サウナ種別','バレルサウナ（宮崎杉製・客室直結テラス／収容6〜8名程度・公式発表）'),('セルフロウリュ',UC),('水風呂',UC),('外気浴・休憩','プライベートテラスあり（公式発表）'),('所在地・アクセス','兵庫県姫路市広嶺山224-26'),('価格','2022年の運営発表では7名利用時1人27,000円から（木・金・日曜／夕朝食・フリードリンク・ラウンジ利用料込）。現行料金は公式サイトでご確認ください'),('公式確認日',DATE+'（公式サイト・運営会社の公式発表で確認）')],reasons=[('標高300mの山の上という立地。','公式サイトによると、客室からは世界遺産・姫路城から瀬戸内海の島々まで播磨平野を一望できます。その眺めの側にバレルサウナが置かれています。'),('宮崎杉という国産材の指定。','バレルサウナの材料が公式発表に明記されています。木の出どころまで分かる宿は多くありません。'),('最大7名という大人数型。','2ベッドルームの部屋で、家族やグループが一緒に熱を囲める規模です。夫婦2人の貸切とは違う使い方の部屋です。')],notes=['料金は2022年の運営発表時点のものです。現在の料金は変動している可能性があるため、予約前に公式サイトでご確認ください。','水風呂とロウリュは公式で明記を確認できなかったため確認中としています。','2025年に新設された貸切サウナ群は客室の設備ではないため、このページの対象には含めていません。'],point='兵庫県の掲載は神戸・有馬・淡路に姫路が加わりました。城下町観光の拠点ではなく、山の上で景色ごと貸し切るタイプの1軒です。人数が多い旅でサウナ付きを探すときの受け皿になります。',related=RS,official='https://hotelsetre.com/himeji/'),
]
if __name__=='__main__':
    for f in FAC: page(f)
