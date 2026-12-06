#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第21便: 新規発掘リサーチ再回し（中部・山梨2軒）
A-Frame Villa 八ヶ岳（運営受託発表 PR TIMESで確認）/ ohm nirasaki（公式サイト ohm.villas で確認）"""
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
 dict(area='chubu', area_name='中部', header=KH, footer=KF,
  slug='a-frame-villa-yatsugatake', name='A-Frame Villa 八ヶ岳（山梨・北杜市高根町）',
  title='A-Frame Villa 八ヶ岳｜三角窓のガラス張り一棟貸し、浴室にHARVIAのプライベートサウナと展望バス、最大8名・2026年7月開業',
  desc='山梨県北杜市高根町村山北割のA-Frame Villa 八ヶ岳。運営受託の発表で、A-Frame構造のガラス張り一棟貸し（81㎡・2LDK・最大8名）の浴室にHARVIA製ヒーターのプライベートサウナと展望バスがあり、南アルプスと田園風景を望むことを確認。2026年7月22日開業。',
  addr='山梨県北杜市高根町村山北割',
  spec=[('対象','一棟貸し全1棟（81㎡・2LDK、最大8名）。寝具はダブルベッド2台・クイーンベッド1台・ソファベッド・エアーマット（発表）'),('サウナ種別','浴室のプライベートサウナ（HARVIA製ヒーター）。サウナ室と大きな窓に面した浴槽から八ヶ岳の山並みを望む（発表）'),('セルフロウリュ','発表にロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は発表で確認できず確認中。展望バス（浴槽）がサウナに隣接する'),('客室','大画面シアター、屋外BBQ設備、ドラム式洗濯機、専用駐車場。設計はA-Frame建築専門の新川晋悟氏（A-frame Japan）'),('開業','2026年7月22日に運営受託・予約受付開始（運営代行「＆ やど管理」の発表）'),('所在地・アクセス','山梨県北杜市高根町村山北割。中央自動車道・長坂ICから車で約15分、JR中央本線・長坂駅からタクシーで約20分（発表）'),('公式確認日',DATE+'（運営受託の発表＝PR TIMES掲載の東京新聞デジタル記事で確認。独立した公式サイトは確認できず、予約はAirbnb／Booking.com経由と発表）')],
  conclusion='A-Frame Villa 八ヶ岳は、北杜市高根町の田園に立つ<strong>三角窓のガラス張り一棟貸し</strong>です。サウナは浴室の中のプライベートサウナで、ヒーターはHARVIA製。窓の向こうは八ヶ岳の山並みで、隣の浴槽も同じ景色に向いています。2026年7月に開いたばかりの、新しい1棟です。',
  reasons=[('サウナと浴槽が、同じ窓を向いている。','発表は「サウナ室と大きな窓に面した浴槽からは八ヶ岳の山並みを望める」と書きます。熱と湯が別々の場所にある一棟が多い中で、ここは浴室の中で景色ごと完結します。'),('建物そのものがA-Frame専門家の設計。','日本でA-Frame構造を専門にする建築家の設計で、大きな三角窓から南アルプスまで見渡せます。サウナ目的でなく「この形の家に泊まる」ことが主目的になるタイプです。'),('8名まで入る2LDKに、シアターとBBQまで。','寝具はベッド3台＋ソファベッド＋エアーマット。グループで泊まって、夜は大画面シアターという使い方まで発表に書かれています。')],
  notes=['確認元は運営受託の発表です。独立した公式サイトは見つからなかったため、設備の最新状態は予約チャネル（Airbnb／Booking.com）で再確認してください。','ロウリュ・水風呂は発表で確認できませんでした。必要な人は予約前に運営へ確認してください。','価格は予約チャネルの表示のため、バッジ・価格表示は付けていません。'],
  related=[('ohm-nirasaki.html','ohm nirasaki（山梨・韮崎市穂坂町）'),('kanoa-yamanakako.html','KANOA THE VILLAS 富士山中湖（山梨・山中湖）'),('awaumi-kawaguchiko.html','AWAUMI富士河口湖リゾート（山梨・河口湖）')],
  extra='高根町は八ヶ岳の南麓で、清里方面へ上がる手前の田園地帯です。山梨の掲載はこれまで富士五湖側に寄っていましたが、この棟と韮崎のohmで、県の北西側（八ヶ岳・韮崎）にも軸ができました。景色の主役は富士山ではなく南アルプスと八ヶ岳です。',
  official='https://adv.tokyo-np.co.jp/prtimes/article182393/（運営受託の発表）'),
 dict(area='chubu', area_name='中部', header=KH, footer=KF,
  slug='ohm-nirasaki', name='ohm nirasaki（山梨・韮崎市穂坂町）',
  title='ohm nirasaki｜築約400年の移築古民家を再生した1日1組、Harvia Cilindro 6と檜ベンチの貸切サウナにタイルの水風呂・外気浴デッキ、2026年11月開業',
  desc='山梨県韮崎市穂坂町宮久保のohm nirasaki。公式サイトで、約400年の歴史を持つ移築古民家を再生した1日1組の一棟貸し（大人6名まで）に、Harvia Cilindro 6と手づくりの檜ベンチの貸切サウナ、タイル張りの水風呂（暖かい季節は約15℃）、外気浴デッキがあることを確認。2026年11月21日開業。',
  addr='山梨県韮崎市穂坂町宮久保4058',
  spec=[('対象','一棟貸し全1棟（1日1組）。27畳の広間＋8畳の和室二間。大人6名まで、添い寝の6歳以下を含めて最大8名（公式サイト）'),('サウナ種別','貸切サウナ。ストーブはHarvia Cilindro 6、ベンチは地元の家具工房PANG HOUSEが手がけた檜（公式サイト）。窓の端に八ヶ岳がのぞく'),('セルフロウリュ','公式サイトにロウリュ可否の明記なし（確認中）。Rentoのサウナアロマの用意は公式サイトに記載あり'),('水風呂','タイル張りの水風呂。暖かい季節は約15℃、冬は山の水道水そのままの冷たさ（公式サイト）'),('外気浴・客室','外気浴デッキ（南アルプス正面）、檜と十和田石の浴室（オーバーヘッドシャワー）。サウナと水風呂は使えるまで最大90分ほどかかるため、到着後すぐのスイッチ入れを公式が勧める'),('食事','近くの料理店「あい山」のしゃぶしゃぶを、地元Domaine Kyoko Hosakaのワイン1本付きで届けるプランあり（1人5,500円・到着2日前まで、公式サイト）。キッチン設備は一通り揃う'),('所在地・アクセス','山梨県韮崎市穂坂町宮久保4058。標高約500mのぶどう畑の丘。韮崎ICから車で4〜5分、都内から車で約1時間50分。チェックイン15:00〜19:00（セルフ）／チェックアウト10:00（公式サイト）'),('開業','2026年11月21日開業（運営OHM株式会社の発表）。もとの家は約400年前の茅葺き農家「万葉の家」で、2005年頃にこの丘へ移築'),('公式確認日',DATE+'（公式サイト ohm.villas で確認）')],
  conclusion='ohm nirasakiは、韮崎・穂坂のぶどう畑の丘に立つ<strong>約400年の古民家を再生した1日1組の宿</strong>です。サウナはHarvia Cilindro 6に手づくりの檜ベンチ、隣にタイルの水風呂、外には南アルプスを向く外気浴デッキ。2026年11月に開業した、ohm villasの第1号です。',
  reasons=[('水風呂の温度が、季節で変わることを公式が書いている。','「暖かい季節は約15℃、冬は山の水道水そのまま」。水温を正直に書く宿は少なく、冬に冷たさを求める人にはむしろ情報になります。'),('サウナの準備に90分かかる、と先に言ってくれる。','到着してすぐ入れる設備ではありません。公式が「到着後、早めにスイッチを」と案内するので、夕食の前に熱を仕込む時間配分が最初から組めます。'),('夕食は地元の料理店のしゃぶしゃぶが家に届く。','同じ穂坂の丘のぶどうで作るワインが1本付きます。キッチンで自炊もできますが、この立地では「届く夕食」のほうが土地の味に寄ります。')],
  notes=['サウナと外気浴デッキでは、水着または用意のあるサウナポンチョの着用が必要です（条例の規定、公式サイト）。','ロウリュの可否は公式サイトで確認できませんでした。アロマの用意はありますが、必要な人は予約前に施設へ確認してください。','パーティー・イベントは不可、22時以降は静かに、という集落側のルールがあります。価格は公式予約ページの表示のため、バッジ・価格表示は付けていません。'],
  related=[('a-frame-villa-yatsugatake.html','A-Frame Villa 八ヶ岳（山梨・北杜市高根町）'),('kanoa-yamanakako.html','KANOA THE VILLAS 富士山中湖（山梨・山中湖）'),('grandome-oshino.html','グランドーム富士忍野 ヴィラフォレスタ（山梨・忍野）')],
  extra='穂坂は韮崎の街の上に広がるワイン産地で、家の正面は南アルプス、北には八ヶ岳が見えます。運営はシンガポール出身の夫妻で、「すべてを見てまわるのではなく、目の前のひとときを」という置き方を公式サイトの冒頭に掲げています。観光の拠点というより、話をする夜のために借りる家です。',
  official='https://ohm.villas（公式サイト）'),
]
AREA_ROWS={
 'a-frame-villa-yatsugatake':'<tr><td><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>（山梨・北杜市高根町）</td><td>一棟貸しの浴室サウナ</td><td>プライベートサウナ（HARVIA）</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/a-frame-villa-yatsugatake.html">詳細と予約状況</a></td></tr>',
 'ohm-nirasaki':'<tr><td><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎市穂坂町）</td><td>一棟貸しの貸切サウナ</td><td>Harvia Cilindro 6</td><td>確認中</td><td>タイル水風呂（約15℃〜）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/ohm-nirasaki.html">詳細と予約状況</a></td></tr>',
}
INDEX_CARDS={
 'a-frame-villa-yatsugatake':'<div class="card"><span class="badge">山梨・北杜市高根町</span><h3><a href="hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a></h3><p>三角窓のガラス張り一棟貸し。浴室にHARVIAのプライベートサウナと展望バス、最大8名。</p><div class="spec-chips"><span class="spec-chip">一棟貸し</span><span class="spec-chip">最大8名</span></div></div>',
 'ohm-nirasaki':'<div class="card"><span class="badge">山梨・韮崎市穂坂町</span><h3><a href="hotel/ohm-nirasaki.html">ohm nirasaki</a></h3><p>築約400年の移築古民家の1日1組。Harvia Cilindro 6と檜ベンチ、タイルの水風呂と外気浴デッキ。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">大人6名まで</span></div></div>',
}
INDEX_ROWS={
 'a-frame-villa-yatsugatake':'<tr><td><a href="hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a></td><td>山梨・北杜市高根町</td><td>一棟貸しの浴室サウナ</td><td>プライベートサウナ（HARVIA）</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/a-frame-villa-yatsugatake.html">詳細と予約状況</a></td></tr>',
 'ohm-nirasaki':'<tr><td><a href="hotel/ohm-nirasaki.html">ohm nirasaki</a></td><td>山梨・韮崎市穂坂町</td><td>一棟貸しの貸切サウナ</td><td>Harvia Cilindro 6</td><td>確認中</td><td>タイル水風呂</td><td><span class="price-na">確認中</span></td><td><a href="hotel/ohm-nirasaki.html">詳細と予約状況</a></td></tr>',
}
for f in FACILITIES:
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
<li><a href="../articles/fujigoko-sauna-rooms.html">富士五湖で客室サウナ付きの宿を選ぶ</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+f['header']+main+f['footer']
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)

p=BASE+'area/chubu.html'
s=open(p,encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']
    assert slug not in s
    s=s.replace('</table>', AREA_ROWS[slug]+'</table>',1)
    m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
    items=m.group(1)
    pos=items.count('"ListItem"')+1
    new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "{f["name"].split("（")[0]}", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
    s=s[:m.start(1)]+items+new_item+s[m.end(1):]
open(p,'w',encoding='utf-8').write(s)
print('updated area/chubu.html (counts handled in final count script)')

idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']
    assert slug not in idx
    ca=idx.index('<h3><a href="hotel/kanoa-yamanakako.html">')
    cs=idx.rindex('<div class="card">',0,ca)
    idx=idx[:cs]+INDEX_CARDS[slug]+'\n'+idx[cs:]
    krow_end=idx.index('</tr>', idx.index('hotel/kanoa-yamanakako.html">KANOA THE VILLAS 富士山中湖</a></td>'))+len('</tr>')
    idx=idx[:krow_end]+'\n'+INDEX_ROWS[slug]+idx[krow_end:]
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('updated index.html cards+rows')

sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{f["slug"]}.html</loc><lastmod>2026-12-06</lastmod></url>\n' for f in FACILITIES)
assert 'a-frame-villa-yatsugatake' not in sm
sm=sm.replace('</urlset>', add+'</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('updated sitemap.xml')
print('done')
