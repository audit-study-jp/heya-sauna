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
RN=[('konjakuso-nara.html','今昔荘 奈良 ならまち -蒸風呂邸-（奈良）'),('hotel-mai-sakura-miyabi.html','HOTEL MAI SAKURA MIYABI.（奈良）')]
RB=[('nest-biwako.html','NEST琵琶湖（滋賀・高島）'),('iza-omimaiko.html','IZA近江舞子（滋賀・大津）')]
FAC=[
K(area='kansai',area_name='関西',slug='enishi-nara-sanjo',name='えにし 奈良三条（奈良・奈良市）',title='えにし 奈良三条｜一棟貸し（最大14名）の1階にプライベートサウナと壺型水風呂、檜風呂。JR奈良駅徒歩7分',desc='奈良市三条町のえにし 奈良三条。2026年5月開業の一棟貸し宿（最大14名・寝室4室）で、プライベートサウナの先に壺型水風呂と檜風呂を配置。料金40,000円から。運営会社の公式発表で確認。',addr_short='奈良県奈良市三条町593-1',conclusion='ここは<strong>奈良市三条町の一棟貸し宿（最大14名・寝室4室）</strong>です。運営会社の公式発表によると、木のプライベートサウナを出た先に、壺型の水風呂と檜風呂を並べて配置し、熱・冷・休息の移動が短く済む導線になっています。JR奈良駅から徒歩7分という街なかで、1棟まるごと借りる形です。',spec=[('対象客室','一棟貸し全体（最大14名・寝室4室）'),('サウナ種別','プライベートサウナ'),('セルフロウリュ','公式発表で明記を確認できなかったため確認中'),('水風呂','あり（壺型水風呂）'),('外気浴・休憩','サウナ→水風呂→檜風呂の導線と休息の流れが公式発表にあり（屋外スペースかどうかは確認中）'),('所在地・アクセス','奈良県奈良市三条町593-1（JR奈良駅から徒歩7分）'),('価格','40,000円から（運営会社の公式発表）'),('公式確認日',DATE+'（運営会社の公式発表で確認）')],reasons=[('サウナの「出た先」に水と湯がある。','壺型水風呂と檜風呂をサウナの出口側に並べた配置が、公式発表で具体的に説明されています。動線の短さがこの宿の設計の中心です。'),('最大14名という収容力。','寝室4室の一棟貸しで、三世代やグループの奈良滞在に使える規模です。'),('駅から徒歩7分の三条通り。','奈良公園や東大寺へ出る観光の拠点と、宿で過ごす時間を両立できる立地です。')],notes=['ロウリュの可否は公式発表で確認できなかったため確認中としています。必要な場合は予約時に施設へご確認ください。','2026年5月3日開業の新しい宿です。料金40,000円からは公式発表の料金プランです。'],point='奈良市の掲載は市街地のホテル型に、この一棟貸しが加わりました。観光の拠点というより、1階の浴室まわり自体が滞在の目的になる設計です。大人数の奈良旅でサウナを諦めたくない場合の受け皿になります。',related=RN,official='https://www.mapion.co.jp/news/release/000000072.000098998-all/（運営会社の公式発表）'),
K(area='kansai',area_name='関西',slug='villa-makino',name='VILLA MAKINO（滋賀・高島）',title='VILLA MAKINO｜琵琶湖を望む客室サウナ（ロウリュ可）と自家源泉の客室温泉、1日1組・愛犬OK',desc='滋賀県高島市マキノ町のVILLA MAKINO。1日1組限定のヴィラで、琵琶湖を眺めながら入る客室サウナ（フィンランド式・ロウリュ可）と自家源泉の客室温泉、プライベートプール。運営会社の公式発表で確認。',addr_short='滋賀県高島市マキノ町',conclusion='ここは<strong>高島市マキノ町の1日1組限定ヴィラ</strong>です。運営会社の公式発表によると、お部屋に専用のフィンランド式サウナがあり、ロウリュも楽しめ、琵琶湖を眺めながら入ります。湯の側は自家源泉の客室温泉です。水風呂の明記は公式発表になかったため確認中とし、代わりにプライベートプールがあることを書いておきます。',spec=[('対象客室','ヴィラ全体（1日1組・定員8名）'),('サウナ種別','客室サウナ（フィンランド式）'),('セルフロウリュ','可'),('水風呂','公式発表で明記を確認できなかったため確認中（プライベートプールあり）'),('外気浴・休憩','レイクビューのテラスあり（公式発表）'),('その他','客室温泉（自家源泉・弱アルカリ性単純温泉）／愛犬と泊まれるドッグリゾート型'),('所在地・アクセス','滋賀県高島市マキノ町・琵琶湖湖西エリア'),('価格','ルームチャージ162,000円から／棟（運営の予約サイト表示・8名利用時1人20,250円から）'),('公式確認日',DATE+'（運営会社の公式発表で確認）')],reasons=[('琵琶湖を眺めながら、というサウナの向き。','公式発表の言葉どおり、湖に面した客室サウナです。景色と熱がセットになっています。'),('サウナと自家源泉の両方が部屋にある。','熱のあとに源泉の湯へ入る流れが、棟の中で完結します。泉質は弱アルカリ性の単純温泉と公式発表にあります。'),('愛犬と泊まれる設計。','ドッグランを備えたドッグリゾート型のヴィラで、犬連れでもサウナ付きの条件を諦めなくて済みます。')],notes=['水風呂は公式発表で確認できなかったため確認中としています。プールは水風呂専用ではありません。','価格は運営の予約サイト（リゾートグランピング）の表示です。日程で変わるため予約時にご確認ください。'],point='滋賀県の掲載は琵琶湖まわりが厚くなってきました。その中でも「湖を見る客室サウナ＋源泉＋犬OK」の組み合わせはこの1棟だけです。マキノのメタセコイア並木への観光と組になる立地でもあります。',related=RB,official='https://www.mapion.co.jp/news/release/000000175.000052784-all/（運営会社の公式発表）'),
]
if __name__=='__main__':
    for f in FAC: page(f)
