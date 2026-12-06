#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第17便: 新規発掘2軒 BASE LAYER神戸三宮 / KAMOME POOL HOUSE淡路"""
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
KH, KF = load_parts('hotel/fav-lux-nagasaki.html')
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
FACILITIES=[
 dict(area='kansai', area_name='関西', header=KH, footer=KF,
  slug='base-layer-kobe', name='BASE LAYER HOTEL KOBE SANNOMIYA（兵庫・神戸）',
  title='BASE LAYER HOTEL 神戸三宮｜SAUNA QUEEN ROOMは37㎡・ボタン式ロウリュと水風呂付き、2026年11月開業の全82室ホテルで1タイプだけ',
  desc='兵庫県神戸市中央区中山手通のBASE LAYER HOTEL KOBE SANNOMIYA。公式サイトの客室ページで、SAUNA QUEEN ROOM（37㎡・クイーンW1600・定員2名）にボタン式ロウリュのプライベートサウナと水風呂・シャワーがあることを確認。2026年11月10日開業、全82室・11タイプ。公式サイトで確認。',
  addr='兵庫県神戸市中央区中山手通3-1-19',
  spec=[('対象','SAUNA QUEEN ROOM（客室タイプの1つ）の客室内プライベートサウナ。他の客室タイプには客室サウナなし'),('サウナ種別','ボタン式ロウリュのプライベートサウナ（公式サイトの客室ページ）'),('セルフロウリュ','可（ボタン式。公式サイトに「ボタン式ロウリュで楽しめるプライベートサウナ」と明記）'),('水風呂','客室内に水風呂とシャワーあり（公式サイトの客室ページの設備欄）'),('外気浴・休憩','客室ページに外気浴スペースの明記なし。館内1階の宿泊者専用スパ「BLH SPA」には屋外のととのいスペースがあるが、共用設備であり客室サウナとは別'),('客室','SAUNA QUEEN ROOM: 37㎡／クイーンベッドW1600×1／定員2名。アメニティはathletia、ベッドはコアラマットレス（公式サイト）'),('建物','全82室・11タイプ。2026年11月10日開業。旧「神戸トアロード ホテル山楽」をリノベーション（運営発表）'),('所在地・アクセス','兵庫県神戸市中央区中山手通3-1-19（トアロード沿い）。JR三ノ宮・阪急神戸三宮・阪神三宮から徒歩約7分、地下鉄三宮から徒歩約5分。駐車場なし（公式サイト）'),('公式確認日',DATE+'（公式サイトのトップ・客室ページで確認）')],
  conclusion='神戸三宮のBASE LAYERで客室サウナがあるのは、<strong>全11タイプのうち「SAUNA QUEEN ROOM」だけ</strong>です。37㎡の部屋の中に、ボタン式ロウリュのサウナと水風呂まで入っています。ビジネスホテルの改装物件なので温泉はありません。街歩きの拠点にサウナを1室分だけ足した宿で、温泉旅館の客室サウナとは選び方が逆になります。',
  reasons=[('三宮駅から徒歩圏で、部屋から出ずに熱→水まで完結する。','共用スパもあるホテルですが、この部屋は水風呂まで客室内です。出張やライブ遠征の夜に、共用スペースの営業時間を気にせず入れるのがこのタイプを取る理由になります。'),('ボタン式ロウリュ、という割り切り。','薪でも自分で水をかける式でもなく、ボタンで蒸気を出す方式です。温度管理の手間がない代わりに、火の世話をする楽しみもありません。楽なほうを取りたい人向けです。'),('開業は2026年11月10日。まだ新しい。','旧ホテルのフルリノベーションで、客室のアメニティ（athletia）やベッド（コアラマットレス）まで公式ページに具体名で出ています。新しい分、口コミの蓄積はこれからです。')],
  notes=['サウナ付きはSAUNA QUEEN ROOMのみです。通常のQUEEN ROOM（19㎡）とは別の客室タイプなので、予約時は名称を最後まで確認してください。','館内のBLH SPA（共用・水着着用・宿泊者専用）と客室サウナは別物です。このページは客室サウナの掲載です。','駐車場はありません（公式サイト）。車の場合は近隣コインパーキング前提です。','価格は公式サイトで確認できなかったため、バッジ・価格表示は付けていません。予約画面で確認してください。'],
  related=[('maikovilla-kobe.html','シーサイドホテル舞子ビラ神戸（兵庫・神戸）'),('arima-nebi.html','有馬温泉 nebi（兵庫・神戸）'),('good-nature-kyoto.html','GOOD NATURE HOTEL KYOTO（京都）')],
  extra='神戸市内の掲載は、舞子ビラ神戸（垂水区・海側）と有馬温泉 nebi（北区・温泉地）に、三宮の街なか型が加わりました。3軒とも神戸市内ですが、駅前の拠点型・海辺のリゾート型・温泉地型と性格が分かれます。三宮で夜まで予定がある日は、この部屋が一番予定に組み込みやすい形です。',
  official='https://baselayerhotel.com/kobesannomiya/rooms/（公式サイト・客室ページ）'),
 dict(area='kansai', area_name='関西', header=KH, footer=KF,
  slug='kamome-pool-house', name='KAMOME SLOW HOTEL POOL HOUSE（兵庫・淡路市）',
  title='KAMOME SLOW HOTEL POOL HOUSE｜淡路島西海岸の1日1組ヴィラ、ヒノキのサウナ室にHARVIA・ロウリュ可、563坪の敷地とプール',
  desc='兵庫県淡路市郡家のKAMOME SLOW HOTEL別棟POOL HOUSE。公式サイトで、2026年4月10日オープンの1日1組限定・1棟貸しヴィラ（最大6名・3ベッドルーム）に、ヒノキ製サウナ室（HARVIAヒーター・ロウリュ可）とプールがあることを確認。敷地563坪、全プラン朝食付き。公式サイトで確認。',
  addr='兵庫県淡路市郡家4405',
  spec=[('対象','POOL HOUSE 1棟まるごと（1日1組限定の1棟貸し）。棟専用のサウナ室'),('サウナ種別','ヒノキ製のサウナ室。HARVIA社のサウナヒーター採用（公式サイト）'),('セルフロウリュ','可（公式サイトに「ロウリュを楽しめるHARVIA社のサウナヒーター」と明記）'),('水風呂','専用の水風呂の明記は公式サイトで確認できず確認中。クールダウンはプールとデッキテラスの外気浴が公式案内の中心'),('外気浴・休憩','デッキテラスのチェアでの外気浴と、森側の木陰での外気浴（公式サイト）。利用時は水着またはサウナウェア着用'),('客室','1棟貸し／3ベッドルーム（1F 2室・2F 1室、各セミダブル×2）／最大6名／敷地全体563坪。チェックイン15:00〜20:00、チェックアウト11:00（公式サイト）'),('食事','全プランに朝食付き（バスケットスタイルで届ける地産地消の朝食）。BBQとイタリアンのディナーコースはプラン予約制（公式サイト）'),('所在地・アクセス','兵庫県淡路市郡家4405（運営会社の開業資料）。チェックイン・アウトはKAMOME SLOW HOTEL（淡路市郡家字大谷北1111）のフロントで行う。駐車場は施設内約4台（公式サイト）'),('公式確認日',DATE+'（公式サイトのPOOL HOUSEページで確認）')],
  conclusion='POOL HOUSEは、ホテルの別棟というより<strong>563坪の敷地ごと借りる1日1組のヴィラ</strong>です。ヒノキのサウナ室はHARVIAのヒーターでロウリュができ、温まったあとはプールとデッキの外気浴へ。専用の水風呂の案内は公式に出ていないので、水風呂の冷たさで選ぶ宿ではありません。海と夕日を見下ろす西海岸側で、プールとサウナを同じ敷地に持つ1棟です。',
  reasons=[('サウナ室がヒノキで、香りの話が公式に書いてある。','「ヒノキ特有の清々しく上品な香り」と公式ページが自分で書いています。木の種類まで公式に出ているヴィラは多くありません。'),('朝食が全プランに付く、数少ない1棟貸し。','バスケットで届く地産地消の朝食が全プラン込みです。素泊まり前提の一棟貸しが多い淡路島で、朝の段取りを考えなくてよいのは実務的な差です。'),('チェックインは本館フロント、という運営のされ方。','無人の貸別荘ではなく、KAMOME SLOW HOTELの別棟として運営されています。困ったときの連絡先がホテル側にある形です。')],
  notes=['専用の水風呂は公式サイトで確認できませんでした。水風呂必須の人は、プールでのクールダウンで足りるかを先に判断してください。','サウナ利用時は水着またはサウナウェアの着用が必要です（公式サイト）。サウナウェアはアメニティに含まれます。','1日1組限定のため、週末はまずこの棟の空きから日程が決まります。','所在地は運営会社の開業資料（郡家4405）に基づきます。現地の案内はチェックイン先の本館フロント住所と異なるので、到着手順は予約確認メールで再確認してください。'],
  related=[('awana-awaji.html','淡凪 -Awana-（兵庫・南あわじ）'),('hous-agal-awaji.html','HOUS_AGAL Beach Club & Villa 淡路（兵庫・洲本）'),('sanu-awajishima-1st.html','SANU 2nd Home 淡路島1st（兵庫・淡路市）')],
  extra='淡路島の西海岸側の掲載はこれまで薄く、郡家のPOOL HOUSEで西側に1棟入りました。東海岸の釜口（グランマーレ淡路）が「大人数のドームに付く薪サウナ」なら、こちらは「6名までのヴィラに付くヒノキのサウナ室」。同じ淡路市内でも、海の向きとサウナの作りが逆です。',
  official='https://kamome-slow-hotel.jp/villa/pool_house/（公式サイト・POOL HOUSEページ）'),
]
for f in FACILITIES:
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area_name']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    extra_related='<li><a href="../articles/kobe-sauna-rooms.html">神戸で客室サウナ付きの宿を選ぶ</a></li>' if slug=='base-layer-kobe' else '<li><a href="../articles/awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a></li>'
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
