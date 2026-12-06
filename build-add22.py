#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第22便: Villa Mon Temps AWAJI（公式サイト本体のRoom101ページで一次確認・見送り解消）"""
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
f=dict(area='kansai', area_name='関西', header=KH, footer=KF,
 slug='villa-mon-temps-awaji', name='Villa Mon Temps AWAJI（兵庫・淡路市楠本）',
 title='Villa Mon Temps AWAJI｜楠本の海辺の1日1組、サウナはRoom101の中——76㎡のメインベッドルームに本格プライベートサウナと海を見るジェットバス',
 desc='兵庫県淡路市楠本のVilla Mon Temps AWAJI。公式サイトのRoom101ページで、76㎡のメインベッドルーム（ダブルベッドのツイン）に本格的なプライベートサウナがあり、海が見えるジェットバスを備えることを確認。敷地1,336㎡を1日1組で貸し切る一棟貸しで、寝室は全3室。',
 addr='兵庫県淡路市楠本374-1',
 spec=[('対象','一棟貸し全1棟（1日1組・寝室3室）。サウナがあるのはRoom101のみ'),('対象客室','Room101: 76㎡、メインリビングにつながるメインベッドルーム。ダブルベッドのツインルームでオーシャンビュー（公式サイトの客室ページ）'),('サウナ種別','Room101の本格的なプライベートサウナ（公式サイト）。形式・熱源の明記は公式サイトで確認できず確認中'),('セルフロウリュ','公式サイトにロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は公式サイトで確認できず確認中。Room101に海が見えるジェットバス、屋外に水深1.1mのプライベートプールとジェットバス付きオープンエアバス（公式サイトの施設ページ）'),('ほかの寝室','Room102: 37㎡のセミダブルツイン／Room103: 77㎡の2間続き（間仕切り可）。サウナは付かない'),('滞在の形','敷地総面積1,336㎡の一棟貸切。定員は2〜8名、エキストラベッドで最大10名（運営会社の発表）。冷暖房完備のオールグラステラス（ガス式BBQコンロ2台）'),('所在地・アクセス','兵庫県淡路市楠本374-1。淡路ICから国道28号線で約6分（運営会社の発表）。チェックイン15:00／チェックアウト11:00'),('公式確認日',DATE+'（公式サイト villa-mon-temps.jp のRoom101ページ・施設ページで確認）')],
 conclusion='Villa Mon Temps AWAJIは、淡路市楠本の海辺に立つ<strong>1日1組の一棟貸し</strong>です。ただしサウナは棟の共用設備ではなく、寝室3室のうち<strong>Room101の中</strong>にあります。76㎡のメインベッドルームに本格的なプライベートサウナと、海が見えるジェットバス。この棟を借りる意味は、実質この1室に集まっています。',
 reasons=[('サウナの場所が「Room101」と名指しされている。','公式の客室ページが、3室のうち101にだけサウナを書きます。2名のアニバーサリープランが101を使う構成なのも同じ理由で、誰がどの部屋に寝るかで体験がはっきり分かれる棟です。'),('ジェットバスからも海が見える。','101のバスは浴槽内の照明を設定できて、窓の向こうは海。サウナのあとの水の時間が、景色とセットになっています（水風呂の専用設備ではない点は注意点に明記）。'),('約400坪の敷地に、プールとグラステラス。','水深1.1mのプライベートプール、冷暖房のある総ガラス張りのテラスにBBQコンロ2台。サウナ以外の時間の受け皿が敷地の中に揃い、最大10名までの大人数でも成立します。')],
 notes=['サウナ付きはRoom101だけです。Room102・103に泊まる人は、101の利用可否を予約前に確認してください（棟内での共用可否は公式サイトに明記がありません）。','サウナの形式・ロウリュ・専用水風呂は公式サイトで確認できませんでした。必要な人は予約前に施設へ確認してください。','価格は公式予約ページのプラン表示（例: 2名アニバーサリープラン150,000円〜・税込、運営会社の発表）で変動するため、バッジ・価格表示は付けていません。総額は予約画面で確認してください。'],
 related=[('villa-virgin-valley-awaji.html','美食とオリーブの宿 ヴィラバージンバレー淡路（兵庫・淡路市楠本）'),('kamome-pool-house.html','KAMOME SLOW HOTEL POOL HOUSE（兵庫・淡路市郡家）'),('ocean-bridge-awaji.html','Ocean Bridge Awaji（兵庫・淡路市岩屋）')],
 extra='楠本は淡路市の内陸寄りと書いてきましたが、この棟は楠本でも海に面した側です。同じ楠本のヴィラバージンバレー（オリーブ園の中の4棟）と並べると、楠本は「園で選ぶ棟」と「海で選ぶ棟」に分かれました。Mon Tempsはフランス語で「私の時間」。1日1組の売り方と名前が一致している棟です。',
 official='https://villa-mon-temps.jp/（公式サイト）')
slug=f['slug']; name=f['name']
ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area_name']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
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
<li><a href="../articles/awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+f['header']+main+f['footer']
with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote',slug)
AREA_ROW='<tr><td><a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（兵庫・淡路市楠本）</td><td>Room101のプライベートサウナ</td><td>本格プライベートサウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/villa-mon-temps-awaji.html">詳細と予約状況</a></td></tr>'
p=BASE+'area/kansai.html'
s=open(p,encoding='utf-8').read()
assert slug not in s
s=s.replace('</table>', AREA_ROW+'</table>',1)
m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
items=m.group(1); pos=items.count('"ListItem"')+1
new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "Villa Mon Temps AWAJI", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
s=s[:m.start(1)]+items+new_item+s[m.end(1):]
open(p,'w',encoding='utf-8').write(s)
print('updated area/kansai.html')
idx=open(BASE+'index.html',encoding='utf-8').read()
assert slug not in idx
CARD='<div class="card"><span class="badge">兵庫・淡路市楠本</span><h3><a href="hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a></h3><p>海辺の1日1組・敷地1,336㎡。サウナはRoom101の中、本格プライベートサウナと海を見るジェットバス。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">Room101のみ</span></div></div>'
ca=idx.index('<h3><a href="hotel/villa-virgin-valley-awaji.html">')
cs=idx.rindex('<div class="card">',0,ca)
idx=idx[:cs]+CARD+'\n'+idx[cs:]
ROW='<tr><td><a href="hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a></td><td>兵庫・淡路市楠本</td><td>Room101のプライベートサウナ</td><td>本格プライベートサウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/villa-mon-temps-awaji.html">詳細と予約状況</a></td></tr>'
krow_end=idx.index('</tr>', idx.index('hotel/villa-virgin-valley-awaji.html">美食とオリーブの宿 ヴィラバージンバレー淡路</a></td>'))+len('</tr>')
idx=idx[:krow_end]+'\n'+ROW+idx[krow_end:]
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('updated index.html')
# awaji article: add Mon Temps mention into Kusumoto section
p=BASE+'articles/awaji-sauna-rooms.html'
s=open(p,encoding='utf-8').read()
anchor='新しさで並べると、島の掲載はこの3年で開いた棟が厚くなりました。</p>'
assert anchor in s
add='同じ楠本の海側には<a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>もあります。1日1組・敷地1,336㎡の一棟貸しで、サウナは寝室3室のうちRoom101（76㎡）の中だけにあるタイプ。誰が101に泊まるかで体験が分かれる、淡路の掲載では珍しい「部屋で選ぶ一棟貸し」です。'
s=s.replace(anchor, anchor[:-4]+add+'</p>',1)
open(p,'w',encoding='utf-8').write(s)
print('updated awaji article')
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
assert slug not in sm
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{slug}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('updated sitemap.xml')
print('done')
