#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='price-and-booking-sauna-rooms'
TITLE='料金が分かって、そのまま予約できるサウナ付きの宿59軒｜金額を見てから予約画面へ進める宿だけ'
H1='料金が分かって、そのまま予約できるサウナ付きの宿59軒 — 金額を見てから、予約画面へ進める宿だけ'
DESC='掲載265軒のうち、公式情報で料金を確認できて、agodaの予約導線まで付いている宿は59軒だけです。その59軒を金額帯（15,000円未満4軒／15,000〜30,000円8軒／30,000〜50,000円13軒／50,000円以上34軒）に分けて、公式で確認した料金表示をそのまま添えて並べました。残りの宿が「高いから」外れているわけではない理由も書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"料金が分かって、そのまま予約できる宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
data=json.load(open(BASE+'facilities.json',encoding='utf-8'))
both=[f for f in data['facilities'] if f.get('price_min') and f.get('has_agoda_a8')]
def entries(band):
    lst=sorted([f for f in both if f['price_band']==band], key=lambda f: f['price_min'])
    out=[]
    for f in lst:
        out.append(f'<li><a href="../hotel/{f["slug"]}.html">{f["name"]}</a>（{f["prefecture"]}） — {f["price_basis"]}</li>')
    return '\n'.join(out)
MAIN=f"""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 料金が分かって、そのまま予約できる宿</p>
<h1>料金が分かって、そのまま予約できるサウナ付きの宿59軒 — 金額を見てから、予約画面へ進める宿だけ</h1>
<p class="meta">掲載265軒のうち、公式サイト・公式予約表示で料金を確認できた宿は83軒、agodaの予約導線が付いている宿は204軒。両方がそろった宿は59軒だけです（2026年12月9日時点）。この記事は、その59軒だけを金額帯に分けて並べました。料金の単位や条件の読み方は<a href="price-guide-sauna-rooms.html">サウナ付き客室の料金の見方</a>にまとめています。</p>
<p class="lead">気になる宿を見つけて、部屋の様子まで読み終えて、「で、いくらなの」と公式サイトを探し回る。あの手間がない宿だけを集めた。金額の目安が先に分かり、納得したらそのまま予約画面へ進める。週末の予定を立てている夜に、その短さは効いてくる。</p>
<h2>🧭 なぜ59軒しかないのか</h2>
<p>料金が確認できない宿は、公式に静かな料金表がなく、日付を入れないと金額が出ない宿が大半です。推測の数字を並べるくらいなら「確認中」と書く、というのが当サイトの決めごとで、その結果として83軒までしか増えていません。逆に予約導線は204軒まで広がりましたが、金額が見えないまま予約画面へ送る形の宿もまだ多い。59軒は、その両方の関門を越えた宿という意味になります。</p>
<p>なお59軒のうち、単位と条件までそろえて予算比べの対象にできているのは41軒です。残り18軒は、料金は確認できているものの単位の読み替えが一意に決まらないため予算ページには入れていません。この記事では、その18軒も公式の料金表示をそのまま添えて並べています——単位を読み替えた推定額ではなく、公式表示そのものを見て判断してもらうためです。</p>
<h2>💴 15,000円未満 — 4軒</h2>
<p>最安帯の顔ぶれは、都市型ホテルと素泊まりの離れが中心です。<a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>（岩手・岩泉）は5,500円〜／名（素泊まり）で、室内サウナとグランピング棟のバレルサウナの2タイプがある。<a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort</a>（大阪・南港）は13,950円〜／室と室あたり表示で、人数加算と宿泊税が別という条件まで公式に出ている。別府の<a href="../hotel/shuntou-an-beppu.html">春燈庵</a>は10,000円〜／名が「お部屋おまかせプラン」の素泊まり価格で、部屋の指定を宿に委ねる代わりの安さだ。</p>
<ul class="check">
{entries('under15000')}
</ul>
<h2>💴 15,000〜30,000円 — 8軒</h2>
<p>この帯は「二人で泊まって3万円前後」に収まる宿が集まります。<a href="../hotel/acoa-takashima.html">ACOA高島</a>（滋賀・高島）は14,300円〜／名（税込・素泊まり）で、宿泊は2名から。本館のプライベートサウナで、琵琶湖の西岸まで出かける週末の見積もりが、人数を掛けるだけで立つ宿です。</p>
<ul class="check">
{entries('15000-30000')}
</ul>
<h2>💴 30,000〜50,000円 — 13軒</h2>
<p>一棟貸しと温泉地の宿が増えてくる帯です。人数が増えるほど一人あたりが下がる棟あたり表示の宿も混ざるので、表示額は泊まる人数と一緒に読んでください。富士山側では河口湖の宿、群馬ではEarthboatの拠点がこの帯に入っています。</p>
<ul class="check">
{entries('30000-50000')}
</ul>
<h2>💴 50,000円以上 — 34軒</h2>
<p>最上帯は、棟ごと貸し切るヴィラと、温泉地の名旅館が中心になります。<a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>（福岡・糸島）は66,000円〜／棟（素泊まり）で、100℃を超えるスクエア型サウナと特注のアイスバスがある。淡路の<a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>は全室に専用サウナがあり、料金は21,175円〜／名（5名利用時・税込）という表示で、人数条件まで含めて公式に出ている宿です。金額が大きいぶん、条件の読み違いがそのまま支払いの差になる帯でもある。</p>
<ul class="check">
{entries('over50000')}
</ul>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この記事の金額は公式で確認した時点の表示です。agodaの予約画面では日程や人数で総額が変わるため、最終金額は予約画面で確かめてください。</li>
<li>「／名」表示の宿は人数を掛けてから総額を比べること。単位の読み方は<a href="price-guide-sauna-rooms.html">料金の見方の記事</a>に実例があります。</li>
<li>この記事に入っていない宿は、料金が未確認か、予約導線が未設置のどちらかです。施設ページに「確認中」と書かれている場合は、公式サイトで最新の料金を見てください。</li>
<li>予算の帯だけで探したい場合は、単位をそろえた<a href="budget-under-30000.html">予算ページ</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG,'both=',len(both))

def bump(s, pat):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。掲載265軒のうち、公式で料金を確認できてagodaの予約導線まで付いた59軒だけを、金額帯ごとに公式の料金表示つきで並べました。料金確認83軒・予約導線204軒の両方をそろえた宿がなぜ59軒にとどまるのか、その理由と線引きも書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/solo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'index anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="ganbanyoku-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'特集（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-09</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
