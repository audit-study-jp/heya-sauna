#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第13便: 関西総ざらいリード再確認 HOTEL SAILS（大阪・港区）1軒"""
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
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
slug='hotel-sails-osaka'
name='HOTEL SAILS（大阪・大阪港）'
title='HOTEL SAILS｜大阪港駅徒歩1分、屋上の貸切テントサウナと屋外ジャグジー（宿泊者限定・事前予約制）'
desc='大阪市港区築港のHOTEL SAILS。大阪メトロ中央線・大阪港駅3番出口から徒歩1分。屋上施設は宿泊者限定の貸し切りで、テントサウナ（ストーブ完備）と最大4名の屋外ジャグジー。水風呂はなく、クールダウンはヘッドシャワーという公式案内をそのまま掲載。公式サイトで確認。'
ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":desc,"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":"大阪府大阪市港区築港3丁目6番5号"}},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"関西の宿一覧","item":"https://saunaoyado.com/area/kansai.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
spec=[('対象','屋上施設（宿泊者限定・貸し切り・事前予約制。予約は電話）'),('サウナ種別','テントサウナ（屋上／サウナストーブ完備）'),('セルフロウリュ','公式サイトで明記を確認できなかったため確認中（利用規約では、ストーブへ過度に水をかける行為と水以外の物を入れる行為は禁止と明記）'),('水風呂','なし（公式サイトではクールダウン用にヘッドシャワーを案内。水風呂の記載なし）'),('外気浴・休憩','屋上テラス（大阪湾のウォーターフロントを一望）'),('その他','屋外ジャグジーあり（最大4名）／リクライニングチェア設置'),('屋上施設の料金','2名¥6,000／追加1名ごとに¥3,000／テントサウナ1セット付き¥11,000（公式サイト英語ページの表示。税込み・税別の表示は公式で確認できず）'),('利用時間','公式サイトで時刻の明記を確認できなかったため確認中（利用規約では「別に定める料金表」参照と案内）'),('所在地・アクセス','大阪府大阪市港区築港3丁目6番5号（大阪メトロ中央線 大阪港駅3番出口から徒歩1分）'),('公式確認日',DATE+'（公式サイト・屋上施設利用規約・FAQ・アクセスページで確認）')]
spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in spec)
reasons=[('大阪港駅から徒歩1分で、屋上に貸し切りの熱がある。','海遊館のある築港エリアで、駅前のホテルに泊まって屋上で汗を流す、という組み立てができる立地です。'),('水風呂がないことを、公式が隠していない。','クールダウンはヘッドシャワー、と公式サイトに書かれています。冷水の槽を求める人には向きませんが、入る前に分かる正直さは選びやすさにつながります。'),('ジャグジーは最大4名の屋外型。','熱のあとは屋外ジャグジーとテラスで海側の風に当たる流れです。水風呂派ではなく「温まる→風に当たる」派の宿として位置づけます。')]
reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in reasons)
notes=['客室にサウナがある宿ではありません。屋上施設を宿泊者が貸し切る形です。客室サウナそのものを探している場合は、関西一覧の客室型の施設と比べてください。','屋上施設は有料・事前予約制で、予約は電話と公式サイトにあります。利用できる時間帯は公式サイトに時刻の明記がなかったため確認中としています。','ロウリュ可とは書いていません。利用規約ではストーブへの過度な水かけが禁止事項に挙がっているため、水かけの可否と量は現地の案内に従ってください。','テントサウナは小学生以下の利用が利用規約で禁止されています。未成年者のみでの屋上施設利用も不可です。']
notes_html=''.join(f'<li>{n}</li>' for n in notes)
related=[('canalis-baycourt.html','CANALIS Baycourt Resort & Spa Residence（大阪・南港）'),('cinqs-hotel.html','CINQS HOTEL（大阪・なんば）'),('sanrriott-south-villa.html','Universal front villa Sanrriott（SOUTH Villa）（大阪・桜島）')]
related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in related)
main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/kansai.html">関西の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<div class="conclusion">ここは<strong>客室ではなく屋上にサウナがあるホテル</strong>です。大阪港駅の目の前、築港のホテルの屋上を宿泊者だけが貸し切れて、テントサウナと屋外ジャグジーを使えます。水風呂はありません。公式サイトはクールダウンにヘッドシャワーを案内しています。その割り切りを受け入れられる人には、海遊館観光とサウナを同じ1日に収める宿です。</div>{CTA}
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
<p>大阪市内の掲載は、道頓堀の客室型、天王寺の一軒家型、南港の全室型と形がばらけています。築港はそのどれとも違い、「観光地の駅前ホテル＋屋上の貸切」という組み合わせです。水風呂の有無で選ぶ人には不向きとはっきり書けるのも、この宿を載せる意味だと思っています。</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/kansai.html">関西の客室サウナ付きホテル一覧</a></li>
<li>公式サイト: https://www.sails-osaka.com/（屋上施設の利用規約・FAQ・アクセスページを含む）</li>
</ul>
</main>
"""
html=HEAD.format(title=title,desc=desc,slug=slug,ld1=ld1,ld2=ld2)+HEADER+main+FOOTER
with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote',slug)
