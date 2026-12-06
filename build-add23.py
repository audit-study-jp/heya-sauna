#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第23便: Fuji Private Villa 郷-GO- / Earthboat Saitama Kawajima / Earthboat Ueda Onsen + ペット記事 + 件数実数化"""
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
 dict(area='chubu', area_name='中部', slug='fuji-villa-go', name='Fuji Private Villa 郷-GO-（山梨・富士河口湖町大石）',
  title='Fuji Private Villa 郷-GO-｜河口湖・大石の1日1組、パノラマガラスのバレルサウナから富士山を見る',
  desc='山梨県富士河口湖町大石のFuji Private Villa 郷-GO-。2026年10月24日開業の1日1組・最大7名の一棟貸し。屋外に本場エストニア産のプライベートバレルサウナ（パノラマガラス越しに富士山）と水風呂、ジェットバスを備えることを公式サイトと運営発表で確認。',
  addr='山梨県南都留郡富士河口湖町大石880',
  spec=[('対象','一棟貸し全1棟（1日1組・2階建て・寝室2室・最大7名）'),('サウナ種別','屋外のプライベートバレルサウナ。本場エストニア産で、室内のパノラマガラスから富士山を望む（運営発表）'),('セルフロウリュ','公式サイト・発表にロウリュ可否の明記なし（確認中）'),('水風呂','屋外に宿泊者専用の水風呂あり（運営発表）。ジェットバスも併設'),('滞在の形','富士山を望む大型バルコニー付き。地元の食として「割烹 笹一」の割烹弁当と甲州ワインの案内あり（公式サイト）'),('所在地・アクセス','山梨県南都留郡富士河口湖町大石880。チェックイン15:00／チェックアウト11:00（運営発表）'),('開業','2026年10月24日（運営会社・株式会社Sparkleの発表）'),('公式確認日',DATE+'（公式サイト fuji-villa-go.com と運営発表で確認）')],
  conclusion='Fuji Private Villa 郷-GO-は、河口湖の北岸・大石に2026年10月に開いた<strong>1日1組の一棟貸し</strong>です。売りははっきりしていて、屋外のバレルサウナのパノラマガラスの向こうに富士山があること。オーナーの故郷である大石の田園の中で、サウナ・水風呂・バルコニーが全部「富士山を見るため」に並んでいます。',
  reasons=[('バレルサウナの窓が富士山を向いている。','エストニア産のバレルサウナは室内がパノラマガラスになっていて、座ったまま富士山が見えます。熱の中にいる時間まで景色が続く造りは、河口湖の掲載の中でもここだけです。'),('水風呂のあとも、バルコニーで富士山。','水風呂は屋外設置で、そのまま大型バルコニーへ。熱→水→休の動線の全部が屋外で、全部富士山向きです。'),('食も地元で閉じている。','公式サイトには割烹 笹一の割烹弁当と、ソムリエが選ぶ甲州ワインの案内があります。一棟貸しで外食に出なくて済む構成です。')],
  notes=['ロウリュの可否は公式に明記がありません。必要な人は予約前に施設へ確認してください。','価格は公式予約ページで変動するため、バッジ・価格表示は付けていません。総額は予約画面で確認してください。'],
  related=[('awaumi-kawaguchiko.html','AWAUMI 富士河口湖（山梨・富士河口湖町）'),('tsumugi-kawaguchiko.html','紬 河口湖（山梨・富士河口湖町）'),('kanoa-yamanakako.html','KANOA（山梨・山中湖村）')],
  extra='大石は河口湖の北岸で、湖畔の観光地側とは逆の、田園が広がる側です。公式サイトの言葉ではオーナーが生まれ育った故郷で、宿名の「郷」はそこから来ています。河口湖の既掲載（AWAUMI・紬・Rakuten STAY VILLA）は湖に近い側の全棟型が中心でしたが、郷-GO-は「田園と富士山」の側に立ちました。同じ河口湖でも、見る景色で宿が分かれます。',
  official='https://fuji-villa-go.com/（公式サイト）',
  area_row='<tr><td><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（山梨・富士河口湖町大石）</td><td>屋外バレルサウナ（パノラマガラス）</td><td>バレルサウナ</td><td>確認中</td><td>屋外水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/fuji-villa-go.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">山梨・河口湖町大石</span><h3><a href="hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a></h3><p>2026年10月開業の1日1組。エストニア産バレルサウナのパノラマガラス越しに富士山、水風呂も屋外。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">バレルサウナ</span><span class="spec-chip">最大7名</span></div></div>',
  card_anchor='hotel/awaumi-kawaguchiko.html',
  row_anchor='hotel/awaumi-kawaguchiko.html">AWAUMI 富士河口湖</a></td>'),
 dict(area='kanto', area_name='関東', slug='earthboat-saitama-kawajima', name='Earthboat Saitama Kawajima（埼玉・川島町）',
  title='Earthboat Saitama Kawajima｜鳥羽井沼のほとり、電気ストーブサウナと水風呂、ペットは頭数制限なし',
  desc='埼玉県比企郡川島町・鳥羽井沼自然公園内のEarthboat Saitama Kawajima。公式サイトで、全室プライベートサウナ付き・電気式サウナと水風呂（温水利用可）、定員4名、ペット同伴可（種類・大きさ・頭数の制限なし）を確認。都心から約1時間、圏央道・川島ICから約5分。',
  addr='埼玉県比企郡川島町鳥羽井新田258-1 鳥羽井沼自然公園内',
  spec=[('対象','独立した客室（トレーラーハウス型・定員4名）。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','電気式サウナ（電気ストーブ）。ひと組ごとのプライベートエリア内に設置'),('セルフロウリュ','公式サイトの設備一覧に柄杓の記載あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂あり（温水利用可）。外気浴はインフィニティチェア'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）。プライベートドッグランと共有ドッグランあり'),('所在地・アクセス','埼玉県比企郡川島町鳥羽井新田258-1（鳥羽井沼自然公園内）。圏央道・川島ICから車で約5分。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページ・アクセスページで確認）')],
  conclusion='Earthboat Saitama Kawajimaは、川島町の鳥羽井沼自然公園の中にある<strong>都心から約1時間のEarthboat</strong>です。池に面したプライベートエリアに客室・電気式サウナ・水風呂が一組分ずつ置かれていて、ペットは種類も大きさも頭数も制限なし。犬連れでサウナまで諦めなくていい拠点です。',
  reasons=[('ペットの条件が「制限なし」と公式に書かれている。','多頭飼いでも大型犬でも断られない明記は珍しく、プライベートドッグランまで付きます。サウナのあいだ犬を車に置く必要がありません。'),('水風呂は温水にもなる。','設備一覧に「水風呂（温水利用可）」。冷たさが苦手な同行者に合わせて温度を変えられるのは、屋外型では実はありがたい仕様です。'),('川越駅からバスでも行ける。','川越駅東口から東武バスで約25分＋徒歩約20分。車は川島ICから約5分で、埼玉の掲載ではアクセスの説明が一番しやすい拠点です。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','価格は公式予約ページで変動するため、バッジ・価格表示は付けていません。公式サイトがベストレートを案内しています。'],
  related=[('earthboat-nasu.html','Earthboat Nasu（栃木・那須）'),('sauna9-okutama.html','SAUNA9 奥多摩（東京・奥多摩）'),('coco-villa-minakami.html','COCO VILLA みなかみ（群馬・みなかみ）')],
  extra='Earthboatは全拠点・全室がプライベートサウナ付きで、那須に続く掲載です。川島は拠点の中で都心に最も近い部類で、沼の水面が近い「ポンド・レイクビュー」。那須の薪ストーブ型と違い、こちらは電気ストーブ型で、火の世話なしに熱へ入れる割り切りがあります。',
  official='https://earthboat.jp/saitama_kawajima（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a>（埼玉・川島町）</td><td>全室プライベートサウナ</td><td>電気式サウナ</td><td>確認中</td><td>水風呂（温水可）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-saitama-kawajima.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">埼玉・川島町</span><h3><a href="hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a></h3><p>鳥羽井沼のほとり、全室プライベートサウナ付き。電気式サウナと温水にもなる水風呂、ペットは頭数制限なし。</p><div class="spec-chips"><span class="spec-chip">全室サウナ</span><span class="spec-chip">ペット制限なし</span></div></div>',
  card_anchor='hotel/earthboat-nasu.html',
  row_anchor='hotel/earthboat-nasu.html">Earthboat Nasu</a></td>'),
 dict(area='chubu', area_name='中部', slug='earthboat-ueda-onsen', name='Earthboat Ueda Onsen（長野・上田）',
  title='Earthboat Ueda Onsen｜標高約1,000mの森、薪サウナと十福の湯と同じ源泉の露天風呂',
  desc='長野県上田市のEarthboat Ueda Onsen。公式サイトで、標高約1,000mのからまつ林に立つ独立客室に、セルフロウリュを楽しむプライベート薪サウナと、名湯「十福の湯」と同じ源泉の露天風呂（水風呂利用可）を備えることを確認。定員3名、ペット同伴可。',
  addr='長野県上田市',
  spec=[('対象','独立した客室（定員3名）。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）。セルフロウリュ可（公式サイト）'),('セルフロウリュ','可。アロマオイルと柄杓が設備に含まれる'),('水風呂','温泉露天風呂を水風呂として利用可（公式サイトの設備表記）。源泉は名湯「十福の湯」と同じ'),('立地','標高約1,000m、からまつ林の中。敷地内を小川が流れる'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','長野県上田市。チェックイン15:00／チェックアウト10:00（公式サイト）'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Ueda Onsenは、標高約1,000mのからまつ林に立つ<strong>温泉付きのEarthboat</strong>です。全独立客室に薪ストーブのプライベートサウナがあり、セルフロウリュ可。隣の水は水風呂ではなく、十福の湯と同じ源泉の露天風呂で、それを水風呂としても使えるという二役の造りです。',
  reasons=[('薪サウナ＋源泉露天が一組分で完結する。','薪をくべる熱と温泉の湯が同じプライベートエリアにあります。サウナのあと温泉、の順番もその逆も、他組と譲り合いません。'),('露天風呂が水風呂を兼ねる。','設備表記は「温泉露天風呂（水風呂利用可）」。冷水専用の浴槽ではない代わりに、湯と水の両方に使える柔らかい仕様です。'),('森の標高が外気浴になる。','1,000mのからまつ林と小川のせせらぎ。外気浴の椅子（インフィニティチェア）の周りの環境そのものが、この拠点の設備です。')],
  notes=['水風呂は冷水専用浴槽ではなく、温泉露天風呂の兼用です。冷たさを求める人はその前提で選んでください。','所在地の番地は公式拠点ページで確認できなかったため市までで表記しています。価格は公式予約ページで変動するため表示していません。'],
  related=[('earthboat-nasu.html','Earthboat Nasu（栃木・那須）'),('sui-hakuba.html','SUI 白馬（長野・白馬）'),('sauna-in-myoko.html','サウナイン妙高高原（新潟・妙高）')],
  extra='Earthboatの拠点は水辺や森で分かれますが、上田は「温泉」が付く点で那須と並びます。那須は温泉＋ドッグラン、上田は温泉＋標高1,000mの森。薪サウナは両拠点共通で、火を熾すところから滞在が始まる作りも同じです。',
  official='https://earthboat.jp/ueda_onsen（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>（長野・上田）</td><td>全室プライベート薪サウナ</td><td>薪ストーブ（セルフロウリュ可）</td><td>可</td><td>温泉露天風呂（水風呂利用可）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-ueda-onsen.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">長野・上田</span><h3><a href="hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a></h3><p>標高約1,000mのからまつ林。全室に薪サウナ（セルフロウリュ可）と十福の湯と同じ源泉の露天風呂。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">温泉露天風呂</span></div></div>',
  card_anchor='hotel/sui-hakuba.html',
  row_anchor='hotel/sui-hakuba.html">SUI 白馬</a></td>'),
]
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
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+KH+main+KF
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)
    # area page
    p=BASE+f"area/{f['area']}.html"; s=open(p,encoding='utf-8').read(); assert slug not in s
    s=s.replace('</table>', f['area_row']+'</table>',1)
    m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
    if m:
        items=m.group(1); pos=items.count('"ListItem"')+1
        new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "{name}", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
        s=s[:m.start(1)]+items+new_item+s[m.end(1):]
    open(p,'w',encoding='utf-8').write(s); print('area updated',f['area'],slug)
    # sitemap
    sm=open(BASE+'sitemap.xml',encoding='utf-8').read(); assert slug not in sm
    sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{slug}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
# index cards + compare rows
idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']; assert slug not in idx, slug
    ca=idx.index(f['card_anchor']); cs=idx.rindex('<div class="card">',0,ca)
    idx=idx[:cs]+f['card']+'\n'+idx[cs:]
    try:
        re_end=idx.index('</tr>', idx.index(f['row_anchor']))+len('</tr>')
        row='<tr><td><a href="hotel/%s.html">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td><td><a href="hotel/%s.html">詳細と予約状況</a></td></tr>' % (slug, f['name'].split('（')[0], f['addr'], f['spec'][1][1][:40], f['spec'][0][1][:30], f['spec'][2][1][:20], f['spec'][3][1][:30], slug)
        idx=idx[:re_end]+'\n'+row+idx[re_end:]
    except ValueError:
        print('compare row anchor missing for',slug)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index updated')
print('done facilities')
