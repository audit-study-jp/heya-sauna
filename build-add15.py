#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第15便: 淡路島リード再確認2軒 HOUS_AGAL / SANU 2nd Home 淡路島1st"""
import json, io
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
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の棟・客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'

FACILITIES=[
 dict(slug='hous-agal-awaji', name='HOUS_AGAL Beach Club & Villa 淡路（兵庫・洲本）',
  title='HOUS_AGAL Beach Club & Villa 淡路｜洲本・由良の海まで数歩、サウナと露天風呂付きの一棟貸し2棟',
  desc='兵庫県洲本市由良町内田のHOUS_AGAL Beach Club & Villa 淡路。公式サイトで、海まで数歩の一棟貸し2棟（Pool Villa／愛犬と泊まれるDog Villa）、各棟1日1組限定・最大8名、サウナ・露天風呂付きを確認。水風呂の有無は公式トップで確認できず確認中と明記。公式サイトで確認。',
  addr='兵庫県洲本市由良町内田392-2',
  spec=[('対象','一棟貸しヴィラ2棟（Pool Villa／Dog Villa）の専用サウナ。各棟1日1組限定'),('サウナ種別','棟専用サウナ（公式サイトのトップで「サウナ・露天風呂付き」と案内。熱源の方式は公式トップで確認できなかったため確認中）'),('セルフロウリュ','公式サイトで明記を確認できなかったため確認中'),('水風呂','公式サイトのトップで明記を確認できなかったため確認中'),('外気浴・休憩','露天風呂付き（公式サイト）。海まで数歩の立地で、テラスでの過ごし方は公式予約画面で確認を'),('定員・棟数','2棟／各棟最大8名（公式サイト）'),('所在地・アクセス','兵庫県洲本市由良町内田392-2（公式サイトのアクセス表記。洲本の東海岸）'),('公式確認日',DATE+'（公式サイトのトップで確認）')],
  conclusion='ここは<strong>ホテルではなく、海まで数歩の場所に立つ一棟貸しヴィラ2棟</strong>です。プールのあるPool Villaと、愛犬と泊まれるDog Villa。どちらも1日1組限定で、サウナと露天風呂が付きます。水風呂の有無は公式トップでは読み取れなかったため、確認中と書きます。',
  reasons=[('2棟で、旅の目的が違う。','片方はプール、片方は愛犬同伴。公式サイト自身が「旅の目的で選べる2棟」と分けているので、人数より先に「誰と行くか」で棟が決まります。'),('海まで数歩、という距離の書き方。','洲本の東海岸、由良町内田の住所が公式に出ています。朝陽の側の海岸なので、公式の季節案内も「サウナ、露天風呂、ワインと朝陽」を秋冬の過ごし方に置いています。'),('各棟1日1組だけ。','2棟あっても、1棟に泊まるのはその日1組だけです。サウナの順番を他の組と調整する必要がない形です。')],
  notes=['客室にサウナがあるホテルではありません。棟ごとに専用サウナがある一棟貸しです。','水風呂・ロウリュ・サウナの熱源は、公式サイトのトップでは確認できませんでした。予約前に公式予約画面か宿への問い合わせで確認してください。','愛犬同伴はDog Villa側の案内です。頭数や条件は公式サイトで確認してください。'],
  related=[('awaji-mare.html','Residence Villa Awaji Mare（兵庫・洲本）'),('sasasauna-awaji.html','サササウナ（兵庫・淡路島）'),('awana-awaji.html','淡凪 -Awana-（兵庫・南あわじ）')],
  extra='淡路島の掲載はこれで、ホテルアナガの客室型、洲本・南あわじの一棟型に、この由良の2棟が加わりました。HOUS_AGALは「海まで数歩」を公式が何度も書く宿で、サウナは海遊びの続きに置かれています。山側の静けさを探す宿とは、選び方が逆です。',
  official='https://hous-ag-awaji.com/（公式サイト）'),
 dict(slug='sanu-awajishima-1st', name='SANU 2nd Home 淡路島1st（兵庫・淡路市）',
  title='SANU 2nd Home 淡路島1st｜淡路市生穂の高台、全室プライベートサウナ付きのRAY棟、1泊から泊まれるStayプラン',
  desc='兵庫県淡路市生穂のSANU 2nd Home 淡路島1st。公式サイトと運営会社の公式発表で、2026年10月1日開業、建築モデル「RAY」のMedium（定員4名）とLarge（定員6名）、全室プライベートサウナと半露天風呂、会員登録なしで1泊から泊まれるStayプランを確認。公式サイトで確認。',
  addr='兵庫県淡路市生穂2961-2',
  spec=[('対象','連棟タイプ「RAY」の各棟・各室に付くプライベートサウナ（全室完備と運営会社の公式発表に明記）'),('サウナ種別','プライベートサウナ（全室。熱源・ロウリュの方式は公式発表で確認できなかったため確認中）'),('セルフロウリュ','公式発表・公式サイトで明記を確認できなかったため確認中'),('水風呂','公式発表で明記を確認できなかったため確認中。半露天風呂（Medium）／海を望む室内風呂（Large）は公式発表に記載'),('外気浴・休憩','テラス（Medium 5.6㎡／Large 14.7㎡。公式サイトの客室表記）'),('客室タイプ','RAY Medium: 定員4名・ダブル2台・室内47.1㎡／RAY Large: 定員6名・クイーン1台＋追加寝具4セット・室内90.9㎡（公式サイト）。棟数はMedium全5棟・Large全2棟（公式発表）'),('利用の形','会員制セカンドホームサービスだが、会員登録なしで1泊から泊まれる「Stay（ゲスト宿泊）」プランあり（公式発表）'),('所在地・アクセス','兵庫県淡路市生穂2961-2（大阪湾を望む東向きの高台。神戸から車で約60分・大阪から約90分＝公式発表）'),('開業','2026年10月1日開業（運営会社・株式会社SANUの公式発表）'),('公式確認日',DATE+'（公式サイトの拠点ページと運営会社の公式発表で確認）')],
  conclusion='ここは<strong>会員制セカンドホームの拠点ですが、会員でなくても1泊から泊まれます</strong>。全室にプライベートサウナがあり、泊まる棟は定員4名のMediumと6名のLargeの2サイズ。淡路島の東向きの高台で、朝日と大阪湾の側に建っています。',
  reasons=[('全室サウナ付き、と運営会社がはっきり書いている。','一部の棟だけの設備ではありません。MediumでもLargeでも、サウナは付いてくる側です。選ぶのは広さと人数だけになります。'),('1泊のStayプランが用意されている。','セカンドホームの仕組みは本来「通う」ためのものですが、公式発表に会員登録なしのゲスト宿泊が明記されています。試しに1泊、ができます。'),('朝日の方角に建っている。','東向きの高台という立地を、公式発表は「水平線からの朝日」で説明しています。半露天風呂もその朝の時間に合わせて置かれています。')],
  notes=['水風呂とロウリュの有無は、公式サイトの拠点ページと公式発表では確認できませんでした。確認中としています。','宿泊はSANUの予約の仕組み（会員／Stayプラン）を通ります。一般のOTA予約とは手続きが違うため、公式サイトの案内に沿ってください。','拠点までの道が狭く、坂の途中は車のすれ違いが困難と公式サイトに注意書きがあります。車で向かう場合は先に読んでおくのが無難です。'],
  related=[('hous-agal-awaji.html','HOUS_AGAL Beach Club & Villa 淡路（兵庫・洲本）'),('boxy-awaji.html','THE BOXY AWAJI（兵庫・淡路島）'),('hotel-anaga-totonou.html','HOTEL ANAGA「TOTONOUスイート ～澄～」（兵庫・淡路島）')],
  extra='淡路島で「全室サウナ付き」はホテルアナガの1室限定スイートとは逆の形です。こちらは棟を選んでもサウナが付いてくる代わりに、予約はセカンドホームの仕組みの中にあります。島の北東側、生穂の高台という場所も、洲本・南あわじ側の掲載とは島の反対側になりました。',
  official='https://www.sa-nu.com/areas/awajishima/sites/awajishima1st（公式サイト・淡路島1st拠点ページ）'),
]
for f in FACILITIES:
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"関西の宿一覧","item":"https://saunaoyado.com/area/kansai.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/kansai.html">関西の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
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
<li><a href="../area/kansai.html">関西の客室サウナ付きホテル一覧</a></li>
<li><a href="../articles/awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+HEADER+main+FOOTER
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)
