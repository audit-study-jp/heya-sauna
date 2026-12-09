#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]

def make(slug,title,h1,desc,crumb,main_body):
    ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":h1,"url":f"https://saunaoyado.com/articles/{slug}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":crumb,"item":f"https://saunaoyado.com/articles/{slug}.html"}]},ensure_ascii=False)
    head=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
    main=f"""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ {crumb}</p>
<h1>{h1}</h1>
{main_body}
</main>
"""
    html=head+HEADER+main+FOOTER
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote article',slug)

data=json.load(open(BASE+'facilities.json',encoding='utf-8'))
facs=data['facilities']
AREA_ORDER=['hokkaido','tohoku','kanto','chubu','kansai','chugoku','shikoku','kyushu','okinawa']
AREA_NAME={'hokkaido':'北海道','tohoku':'東北地方','kanto':'関東地方','chubu':'中部地方','kansai':'関西地方','chugoku':'中国地方','shikoku':'四国地方','kyushu':'九州地方','okinawa':'沖縄'}

def li(f, extra=''):
    return f'<li><a href="../hotel/{f["slug"]}.html">{f["name"]}</a>（{f["prefecture"]}）{extra}</li>'

# ---------- Article 1: no agoda ----------
noag=[f for f in facs if not f['has_agoda_a8']]
conf=[f for f in noag if f['price_status']=='confirmed']
ref=[f for f in noag if f['price_status']=='ref']
unk=[f for f in noag if f['price_status']=='unknown']
assert len(noag)==61 and len(conf)==19 and len(ref)==5 and len(unk)==37, (len(noag),len(conf),len(ref),len(unk))
def by_area(lst):
    out=[]
    for a in AREA_ORDER:
        g=[f for f in lst if f['area']==a]
        if g: out.append((AREA_NAME[a],g))
    return out
sec_conf=[]
for an,g in by_area(conf):
    items='\n'.join(li(f,f' — {f["price_basis"]}') for f in g)
    sec_conf.append(f'<h3>{an} — {len(g)}軒</h3>\n<ul class="check">\n{items}\n</ul>')
sec_ref='\n'.join(li(f,f' — {f["price_basis"]}') for f in ref)
sec_unk=[]
for an,g in by_area(unk):
    items='\n'.join(li(f,f' — {f["sauna_place_label"]}／{f["sauna_axis_label"]}') for f in g)
    sec_unk.append(f'<h3>{an} — {len(g)}軒</h3>\n<ul class="check">\n{items}\n</ul>')

SLUG1='official-booking-only-sauna-rooms'
TITLE1='agodaでは予約できないサウナ付きの宿61軒｜公式サイトから予約する宿だけ'
H1_1='agodaでは予約できないサウナ付きの宿61軒 — 公式サイトから予約する宿だけ'
DESC1='掲載265軒のうち、agodaの予約導線が付いていない61軒だけを集めた。料金まで公式確認できた19軒は公式の料金表示つき、参考表示の5軒、料金確認中の37軒はエリア別に分け、公式予約へ進むときの確認点を書いた。'
BODY1=f"""<p class="meta">掲載265軒のうち、agodaの予約導線が付いている宿は204軒。残りの61軒は、このサイトから予約サイトへは進めず、公式サイトで予約する宿です（2026年12月9日時点）。導線がないことは欠点の公表でもあります。この61軒を、料金の確認状況で分けて並べました。</p>
<p class="lead">部屋の写真に見入って、料金まで読み終えて、予約ボタンを探したら——このサイトには無い。そういう宿が61軒ある。公式サイトへ移って、日付を入れて、空きを確かめる。その一手間が要る宿だけを、隠さず集めました。</p>
<h2>🧭 なぜ導線がないのか</h2>
<p>理由は宿ごとに違います。agodaに掲載自体がない小規模な一棟貸し、公式予約だけを受け付ける運営方針の宿、掲載の確認がまだ取れていない宿。その切り分けが付かないものは「未設置」とだけ書いてきました。夜、公式サイトの予約カレンダーを開いて、空いている週末に丸を付ける——その作業まで含めて旅の準備だと考えれば、導線の有無は宿選びの条件の一つにすぎません。この記事は、その未設置61軒の棚卸しです。料金が公式に出ている宿は、導線がなくても金額の見通しは立つ。まずその19軒から並べます。</p>
<h2>💴 料金まで公式確認できた — 19軒</h2>
<p>淡路の<a href="../hotel/j-island-awaji.html">ジェイアイランド</a>は、岩屋の高台から瀬戸内海を望む棟で、1棟1泊79,200円〜（税込）と運営予約ポータルに部屋タイプ表まで出ている宿で、金額の読み違いが起きにくい。花巻の<a href="../hotel/kumo-lodge-hanamaki.html">Kumo Lodge</a>は公式トップに「貸切サウナつき宿泊プラン」34,000円〜／棟と総額の形で出ている。こういう宿は、公式へ移る手間と引き換えに、金額の確かさが先に手に入る。</p>
{''.join(sec_conf)}
<h2>📝 料金は参考表示 — 5軒</h2>
<p>公式に金額は出ているものの、幅表示や発表時点の価格で、予算比べの対象には入れていない5軒です。湯上がりに縁側で風を受けるような宿の金額が、発表の時点から動いていることもある。目安としてだけ読んでください。</p>
<ul class="check">
{sec_ref}
</ul>
<h2>🔍 料金は確認中 — 37軒</h2>
<p>公式に静かな料金表がなく、日付を入れないと金額が出ない宿です。サウナの置き方（客室内／一棟・敷地内専用／専用・貸切）だけ添えて、エリア別に並べます。</p>
{''.join(sec_unk)}
<h2>公式サイトで予約するときの確認点</h2>
<ul class="check">
<li>金額は日付と人数で変わります。この記事の料金表示は公式確認時点のもので、最終額は公式の予約画面で確かめてください。</li>
<li>対象の客室・棟にサウナが付くかどうかは、施設ページの「予約するのはこの部屋」で確かめてから公式へ進むと取り違えが減ります。</li>
<li>agodaの総額と比べたい宿は、導線つきの<a href="price-and-booking-sauna-rooms.html">料金が分かって、そのまま予約できる宿59軒</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'公式サイトから予約する宿',BODY1)

# ---------- Article 2: water + outdoor ----------
sel=[f for f in facs if f['water_status'] in ('yes','chiller') and f['outdoor_status']=='yes']
ch=[f for f in sel if f['water_status']=='chiller']
yl=[f for f in sel if f['water_status']=='yes' and f['loyly_status']=='yes']
yu=[f for f in sel if f['water_status']=='yes' and f['loyly_status']!='yes']
assert len(sel)==63 and len(ch)==13 and len(yl)==30 and len(yu)==20, (len(sel),len(ch),len(yl),len(yu))
def wli(f):
    return li(f,f' — 水風呂: {f["water_bath"]}／外気浴: {f["outdoor_axis_label"]}／ロウリュ: {f["loyly_axis_label"]}')
def group(lst):
    out=[]
    for a in AREA_ORDER:
        g=[f for f in lst if f['area']==a]
        if g: out.append(f'<h3>{AREA_NAME[a]} — {len(g)}軒</h3>\n<ul class="check">\n'+'\n'.join(wli(f) for f in g)+'\n</ul>')
    return ''.join(out)
SLUG2='cold-bath-and-outdoor-sauna-rooms'
TITLE2='水風呂と外気浴がそろうサウナ付きの宿63軒｜冷まして、風に当たれる宿だけ'
H1_2='水風呂と外気浴がそろうサウナ付きの宿63軒 — 冷まして、風に当たれる宿だけ'
DESC2='対象の客室・棟で水風呂と外気浴の両方が公式に確認できた63軒だけを集めた。チラーで冷やす13軒、水風呂とロウリュまでそろう30軒、ロウリュ確認中の20軒に分け、外気浴の場所も軒ごとに併記した。'
BODY2=f"""<p class="meta">掲載265軒のうち、対象の客室・棟で水風呂と外気浴の両方が公式に確認できた宿は63軒です（2026年12月9日時点）。ロウリュまで含めた3点の特集（<a href="trio-confirmed-sauna-rooms.html">3点とも確認できた42軒</a>）とは基準が違い、ここでは「冷ます場所」と「風に当たる場所」の2点をそろえた宿を、ロウリュの確認状況で分けて並べます。</p>
<p class="lead">熱い部屋を出て、水に肩までつかり、濡れたまま外の椅子へ座る。風が皮膚の水を連れていく数分が、滞在の中でいちばん長く感じられる。その「水→風」の順番が、部屋の前でそのまま成立する宿だけを集めました。</p>
<h2>❄️ チラーで水温を保つ — 13軒</h2>
<p>機械で冷やす宿は、水温の数字が読めるのが強みです。箱根桃源台の<a href="../hotel/rakuten-villa-hakone-togendai.html">Rakuten STAY VILLA</a>や木更津の<a href="../hotel/old-rookie-kisarazu.html">オールドルーキー</a>のように、季節で水の冷たさがぶれにくい顔ぶれがそろっている。</p>
{group(ch)}
<h2>🔥 水風呂とロウリュまでそろう — 30軒</h2>
<p>熱の作り方まで自分で調整できる30軒です。蒸気を足して、水で締めて、外で休む。その一巡を全部、対象の部屋・棟の中で完結できる宿が並びます。</p>
{group(yl)}
<h2>🌿 水と風はそろう、ロウリュは確認中 — 20軒</h2>
<p>冷ます場所と休む場所は公式に読めるものの、ロウリュの可否がまだ取れていない20軒です。蒸気が必須の人は、予約前に宿へ確かめてください。</p>
{group(yu)}
<h2>選ぶときの注意</h2>
<ul class="check">
<li>外気浴の場所はテラス・デッキ・庭・海辺など軒ごとに違います。椅子の形までは公式に出ていない宿も多く、場所の表記で判断してください。</li>
<li>水風呂が「あり」でも、対象タイプが限定される宿があります。施設ページで対象の客室・棟を確かめてから予約へ進んでください。</li>
<li>ロウリュまで含めた3点で選びたい場合は<a href="trio-confirmed-sauna-rooms.html">水風呂・ロウリュ・外気浴、3点とも公式で確認できた宿</a>、熱まで含める場合は<a href="full-trio-sauna-rooms.html">熱・水・休が全部そろう宿</a>へどうぞ。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'水風呂と外気浴がそろう宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
for slug,h1,blurb in [
 (SLUG1,H1_1,'テーマ特集。agodaの予約導線が付いていない61軒だけを集めました。料金まで公式確認できた19軒は公式の料金表示つきで、参考表示5軒・料金確認中37軒と分けて並べています。'),
 (SLUG2,H1_2,'テーマ特集。水風呂と外気浴の両方が公式確認できた63軒だけを集めました。チラー13軒、ロウリュまでそろう30軒、ロウリュ確認中20軒に分け、外気浴の場所も軒ごとに併記しています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
        s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
