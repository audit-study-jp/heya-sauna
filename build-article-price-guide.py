#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='price-guide-sauna-rooms'
TITLE='サウナ付き客室の料金の見方｜「○円〜」は単位を見てから比べる'
H1='サウナ付き客室の料金の見方 — 「○円〜」は、単位を見てから比べる'
DESC='サウナ付き客室の料金表示は、1名あたり・1室あたり・1棟あたりなど単位が宿ごとに違います。当サイトが公式情報で料金を確認できた83軒の内訳（1名あたり28軒／1棟あたり18軒／1室あたり15軒／単位の明記なし12軒）をもとに、安く見える数字の読み替え方、人数で変わる総額、税や食事や曜日の条件の見方を、実例つきでまとめました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"サウナ付き客室の料金の見方","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
MAIN="""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ サウナ付き客室の料金の見方</p>
<h1>サウナ付き客室の料金の見方 — 「○円〜」は、単位を見てから比べる</h1>
<p class="meta">この記事は、当サイトが公式サイト・公式予約表示で料金を確認できた83軒の表示方法をもとに書いています（2026年12月9日時点）。83軒の単位の内訳は、1名あたり28軒／1棟あたり18軒／1室あたり15軒／1泊あたり（公式表記の条件どおり）10軒／単位の明記なし12軒。同じ「○円〜」でも単位が違えば、財布から出る金額はまったく別物になります。</p>
<p class="lead">「14,300円。思ったより安い」と思って予約画面を開いたら、それは1名あたりの値段だった——二人分の合計は28,600円。がっかりする前に、数字の後ろに付いている小さな単位を先に読む。それだけで、宿選びの見積もりはだいぶ正確になります 🧾</p>
<h2>💴 まず単位。サウナ付き客室の料金表示は5通りある</h2>
<p>いちばん多いのは「1名あたり」。温泉地の旅館型に多く、食事付きプランの値付けと相性がいいからです。次が一棟貸しの「1棟あたり」と、ホテル型の「1室あたり」。どちらも人数が増えても表示額は動きません。ややこしいのは「単位の明記なし」で、当サイトが確認できた宿でも12軒ありました。単位が読めない数字は、安いとも高いとも言えません。この12軒は、当サイトの予算比べの対象から外しています。</p>
<p>単位が違えば順位も入れ替わります。たとえば<a href="../hotel/hotel-hoqa.html">HOTEL HOQA</a>（愛知・名古屋）は15,980円〜／室、<a href="../hotel/acoa-takashima.html">ACOA高島</a>（滋賀・高島）は14,300円〜／名。数字だけ並べるとACOAの方が安く見えますが、二人で泊まればACOAは28,600円〜で、HOQAの方が下になります。比べる前に単位をそろえる——それがこの記事の芯です。</p>
<h2>👥 1名あたり表示は、人数を掛けてから比べる</h2>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形・米沢）は10,000円〜／名（N棟・素泊まり）。一人旅ならそのまま1万円ですが、二人なら2万円、棟が変わればS棟は14,000円〜／名と、掛け算の元になる数字自体も動きます。雪の米沢で、熱い部屋から出ずに過ごす夜の値段は、人数と棟の組み合わせで決まるわけです。</p>
<p><a href="../hotel/shuntou-an-beppu.html">春燈庵</a>（大分・別府）の10,000円〜／名は「お部屋おまかせプラン」の素泊まり価格で、部屋の指定を宿に委ねる代わりの安さです。別府の湯気が立つ路地を抜けて着く離れで、部屋は選べなくても、熱と水の順番は自分たちで決められる。<a href="../hotel/soratomori.html">そらともり</a>（愛媛・松山）は19,700円〜／名で「2名1室利用時」という条件が付きます。一人で使うと単価が上がる設計なので、表示額は二人で割る前の数字として読んでください。1名あたり表示の宿は、人数が決まってからでないと総額が見えてきません。</p>
<h2>🏠 棟・室あたりは、人数が増えるほど一人の負担が軽くなる</h2>
<p><a href="../hotel/nest-biwako.html">NEST琵琶湖</a>（滋賀・高島）は1棟1泊68,000円〜（素泊まり・税込）。二人なら一人34,000円ですが、定員まで使えば一人あたりはさらに下がります。<a href="../hotel/kumo-lodge-hanamaki.html">Kumo Lodge花巻</a>（岩手・花巻）は34,000円〜／棟で2名〜6名まで同額の範囲があり、6名で割れば一人6,000円を切る計算です。森の中の棟で、夜通し自分たちのペースで熱に入れる権利を、人数で割って買う感覚に近い。誰かが先に寝ても、残った者はもう一汗かける——その自由まで含めての34,000円です。</p>
<p>室あたりも同じ読み方をします。<a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort</a>（大阪・南港）は13,950円〜／室（基本室料・税込）ですが、人数加算と宿泊税は別です。表示額に「含まれていないもの」がないか、室あたりの宿では特にそこを見ます。逆に言えば、加算の内訳が公式に書かれている宿は、総額の見通しが立てやすい宿でもあります。</p>
<h2>📋 「〜」の後ろに付く条件も、値段の一部</h2>
<p>同じ宿でも条件で最安は動きます。HOQAの15,980円〜は月〜木の料金で、週末は別です。春燈庵の最安は部屋おまかせという条件と引き換えでした。食事も見落としがちで、素泊まりの最安と二食付きの最安では、現地で払う夕食代まで含めた実質が逆転することもあります。サウナのあと、湯気の残る部屋でそのまま夕食に移れる宿と、外へ食べに出る宿では、夜の流れも財布の中身も変わってきます。</p>
<p>当サイトの施設ページでは、確認できた料金に「／名」「／室」「／棟」の単位と、税込かどうか、食事や人数の条件を一緒に書くようにしています。表示額だけを抜き出して比べる癖をやめること。それが損をしないための一番の近道です。</p>
<h2>⏳ 開業発表などの「時点の価格」は、目安として読む</h2>
<p>開業時や完成時の発表に載る価格は、その時点の目安です。時間がたてば、プラン構成ごと変わることも珍しくありません。当サイトでは、発表時点の価格しか確認できない宿は、金額を目安として施設ページに残しつつ、予算比べの判定からは外しています。再確認の期限を決めて見直す運用で、古い最安が独り歩きしないようにしている。</p>
<h2>🔍 予算から探すなら、単位をそろえた60軒から</h2>
<p>当サイトの予算ページは、単位と条件までそろえて比べられる60軒だけで組み立てています。内訳は<a href="budget-under-30000.html">30,000円未満が8軒</a>、<a href="budget-30000-50000.html">30,000〜50,000円が15軒</a>、<a href="budget-over-50000.html">50,000円以上が37軒</a>。残りの宿は「高いから」ではなく「単位がそろわないから」外れているだけなので、気になる宿があれば施設ページで条件ごと読んでください。数字の並びに惑わされず、熱と水と静けさにいくら払うかを決める——予算ページはそのための道具です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>表示額の単位（／名・／室・／棟）を最初に確認し、泊まる人数で総額に直してから比べる。</li>
<li>税込か税抜か、宿泊税や人数加算が別かどうかを、公式の料金表で確かめる。</li>
<li>素泊まりか食事付きかで、現地の食事代まで含めた実質が変わる。最安プランの条件（部屋おまかせ・曜日限定など）も一緒に読む。</li>
<li>予約の最終確認は<a href="booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a>も合わせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)

def bump(s, pat):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>ガイド。料金を確認できた83軒の表示方法をもとに、1名あたり・1室あたり・1棟あたりという単位の違いで総額がどう変わるか、税や食事や曜日の条件の読み方を実例つきでまとめました。単位がそろわない宿を予算比べから外している理由も書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/solo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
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
