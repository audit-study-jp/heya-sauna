#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第14便: 関西地方リード再確認2軒 SAKURA GARDEN HOTEL / ume, yamazoe"""
import json, io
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
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'

FACILITIES=[
 dict(slug='sakura-garden-hotel-osaka', name='SAKURA GARDEN HOTEL（大阪・桜ノ宮）',
  title='SAKURA GARDEN HOTEL｜桜ノ宮駅徒歩6分、宿泊者限定のプライベートサウナがある大阪のホテル',
  desc='大阪市都島区中野町のSAKURA GARDEN HOTEL。JR桜ノ宮駅から徒歩6分、JR大阪駅まで2駅5分。公式サイトで宿泊者限定のプライベートサウナを確認。客室にあるサウナではなく館内の別室型で、水風呂・料金は公式で確認できなかったため確認中と明記。公式サイトで確認。',
  addr='大阪府大阪市都島区中野町4-1-23',
  spec=[('対象','館内プライベートサウナ（宿泊者限定。客室にサウナがある宿ではありません）'),('サウナ種別','プライベートサウナ（館内別室。公式サイトの滞在体験ページで案内）'),('セルフロウリュ','公式サイトで明記を確認できなかったため確認中'),('水風呂','公式サイトで明記を確認できなかったため確認中'),('外気浴・休憩','公式サイトで明記を確認できなかったため確認中'),('料金・利用方法','公式サイトのトップでは料金・予約方法の明記を確認できなかったため確認中。利用希望は宿へ事前確認を'),('客室・館内','全50室／チェックイン15:00・チェックアウト11:00（公式サイトの基本情報）'),('所在地・アクセス','大阪府大阪市都島区中野町4-1-23（JR桜ノ宮駅東口南より徒歩6分。JR大阪駅から桜ノ宮駅まで2駅5分）'),('公式確認日',DATE+'（公式サイトのトップ・基本情報で確認）')],
  conclusion='ここは<strong>客室ではなく、館内に宿泊者限定のプライベートサウナがあるホテル</strong>です。桜ノ宮駅から徒歩6分、大阪駅まで電車で5分という立地で、仕事や観光の拠点にサウナを1枠足せます。水風呂や料金は公式サイトのトップでは確認できなかったため、このページでは確認中と正直に書きます。',
  reasons=[('桜ノ宮駅から徒歩6分、大阪駅まで2駅5分。','梅田で用事を済ませてから戻ってきて、夜に1枠入る、という使い方がしやすい立地です。観光地の真ん中ではない分、周辺は住宅街で落ち着いています。'),('宿泊者限定と、公式がはっきり書いている。','誰でも入れる施設ではなく泊まった人だけ、という線引きが公式サイトに出ています。混み方を読みにくい共用サウナとは選び方が変わります。'),('全50室の、大きくないホテル。','客室紹介では広めのバスルームを前面に出している宿です。サウナの詳細が公式トップに出ていない分、予約前に料金と水風呂の有無を宿へ聞くのがこの宿の正しい選び方です。')],
  notes=['客室にサウナがある宿ではありません。館内のプライベートサウナを宿泊者が使う形です。客室サウナそのものを探している場合は、関西地方一覧の客室型と比べてください。','水風呂・ロウリュ・利用料金・予約方法は、公式サイトのトップと基本情報では確認できませんでした。確認中としています。','ファスティングプランなど滞在体験の案内があるホテルです。サウナ利用と組み合わせる場合は、プラン側の条件を公式サイトで確認してください。'],
  related=[('hotel-sails-osaka.html','HOTEL SAILS（大阪・港区）'),('cinqs-hotel.html','CINQS HOTEL（大阪・なんば）'),('doutonnbori-crystal2-bekkan.html','道頓堀クリスタルホテルⅡ 別館（大阪・道頓堀）')],
  extra='大阪市内の掲載は、客室型、屋上の貸切型、そしてこの館内別室型と、形が3つに分かれました。同じ「プライベートサウナ」でも、部屋を出るかどうか、時間枠を取るかどうかで夜の過ごし方が変わります。この宿は「拠点のホテルに、サウナが付いてくる」側です。',
  official='https://sakuragarden-hotel.com/（公式サイト）'),
 dict(slug='ume-yamazoe', name='ume, yamazoe（奈良・山添村）',
  title='ume, yamazoe｜山添村の1日3組限定の宿、薪の屋外フィンランド式サウナは時間枠のグループ貸切',
  desc='奈良県山辺郡山添村片平のume, yamazoe。1日3組限定。公式サウナページで、薪の屋外フィンランド式サウナ、水風呂、屋上デッキでの休憩を確認。宿泊者は4つの時間枠からグループ貸切で利用でき、1枠は宿泊料金に含まれる。2枠目は6,600円（税込）。公式サイトで確認。',
  addr='奈良県山辺郡山添村片平452',
  spec=[('対象','屋外サウナ「ume,sauna」（宿泊者は時間枠制のグループ貸切。客室・棟専用ではありません）'),('サウナ種別','アウトドアフィンランド式サウナ（薪の炎を使う屋外型。公式サウナページ）'),('セルフロウリュ','公式サイトで明記を確認できなかったため確認中'),('水風呂','あり（公式サウナページに「その日の外気がそのまま反映される水風呂」と記載）'),('外気浴・休憩','屋上のデッキチェア（公式サウナページ）'),('利用時間枠','宿泊者は①15:00〜16:45 ②17:00〜18:45 ③翌日7:00〜8:45 ④9:00〜10:45 の4枠からグループ貸切（要予約・先着順）'),('料金','1枠目は宿泊料金に含まれる。2枠目は6,600円（税込）。公式サウナページで確認'),('その他','サウナ利用時は水着着用が必要（公式サウナページ。無料レンタルあり、数に限りあり）／日帰り利用プランあり'),('所在地・アクセス','奈良県山辺郡山添村片平452（運営: 株式会社梅守本店）'),('公式確認日',DATE+'（公式サイトのトップ・サウナページで確認）')],
  conclusion='ここは<strong>客室ではなく、屋外の薪サウナを時間枠でグループ貸切する宿</strong>です。1日3組限定の小さな宿で、宿泊者は4つの枠から1枠を宿泊料金の中で使えます。朝の枠（7:00〜と9:00〜）があるのが、この宿の時間の組み立て方を決めています。',
  reasons=[('朝に2枠ある。','チェックアウト11時の前に、7:00〜8:45か9:00〜10:45を選べます。夜だけの宿と違い、山の朝の空気で締める入り方ができます。'),('水風呂は「その日の外気が反映される」と公式が書く。','温度を一定に管理するタイプではありません。季節で冷たさが変わることを、宿自身が言葉にしています。'),('1枠目は追加料金なし、2枠目は6,600円と先に分かる。','夕方と朝の2回入りたい場合の費用が、予約前に計算できます。先着順なので、枠は宿泊予約と一緒に押さえるのが前提です。')],
  notes=['客室・棟専用のサウナではありません。屋外サウナを時間枠でグループ貸切する形です。枠は先着順のため、希望時間は早めに宿へ伝えてください。','サウナでは水着着用が必要です。無料レンタルは数に限りがあると公式にあります。持参が無難です。','ロウリュの可否は公式サウナページで明記を確認できなかったため確認中としています。'],
  related=[('enishi-nara-sanjo.html','えにし 奈良三条（奈良・奈良市）'),('konjakuso-nara.html','今昔荘 奈良 ならまち -蒸風呂邸-（奈良・ならまち）'),('hotel-mai-sakura-miyabi.html','HOTEL MAI SAKURA MIYABI.（奈良）')],
  extra='奈良の掲載は、ならまちの客室型・一棟型と、山添村のこの屋外型で性格が分かれます。ume,は「部屋でいつでも」ではなく「枠を決めて、薪の火の前に座る」宿です。その不便さを楽しめるかどうかが、選ぶときの分かれ目だと思います。',
  official='https://www.ume-yamazoe.com/（公式サイト・サウナページを含む）'),
]
for f in FACILITIES:
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"関西地方の宿一覧","item":"https://saunaoyado.com/area/kansai.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/kansai.html">関西地方の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{f['conclusion']}</p>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec_html}</table>
<h2>気になるところ</h2>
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
<li><a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a></li>
<li><a href="../articles/private-sauna-types.html">貸切サウナ付きの宿と客室サウナ付きの宿、どう選ぶか</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    # fix typo slug in related if present
    main=main.replace('doutonnbori-crystal2-bekkan.html','dotonbori-crystal2-bekkan.html')
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+HEADER+main+FOOTER
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)
