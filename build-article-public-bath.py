#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='public-bath-sauna-rooms'
TITLE='部屋のサウナのほかに、大浴場もある宿7軒｜名湯と熱の二段構え'
H1='部屋のサウナのほかに、大浴場もある宿7軒 — 名湯と熱の二段構え'
DESC='客室・棟のサウナに加えて、館内の大浴場も使えることが公式情報で確認できたサウナ付きの宿7軒を紹介。大浴場にもサウナがある帯広・盛岡・札幌、名湯の大浴場と部屋のサウナを行き来できる下呂・草津・武雄、温泉は大浴場と割り切る熱海。館内は内湯と外湯巡りの城崎と、大浴場の案内が確認中の定山渓は、取り違え防止のため分けて載せています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"部屋のサウナのほかに、大浴場もある宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 部屋のサウナのほかに、大浴場もある宿</p>
<h1>部屋のサウナのほかに、大浴場もある宿7軒 — 名湯と熱の二段構え</h1>
<p class="meta">掲載は、客室・棟のサウナに加えて館内の大浴場も使えることが公式情報で確認できたサウナ付きの宿だけです（2026年12月9日時点）。掲載265軒のうち、両方そろうのは7軒だけでした。部屋で完結するのが客室サウナの良さですが、その土地の名湯まで来て、大浴場に一度も入らないのは惜しい——そういう夜のための7軒です。「大浴場の時間を気にせず入れる」といった対比の文章で名前だけ出る宿は数えていません。</p>
<p class="lead">夕方、まず館の大浴場で旅の疲れを湯に流す。部屋に戻って、夕食のあとにもうひと汗。今度は誰の時間にも合わせず、自分の蒸気で静かに温まる。湯の広さと、熱の近さ。その両方を1泊の中に置ける宿を集めました。</p>
<h2>♨️ 大浴場にもサウナがある3軒</h2>
<p><a href="../hotel/hokkaido-hotel.html">森のスパリゾート 北海道ホテル</a>（北海道・帯広）のサウナツイン「ととのえ」は31㎡・定員1〜3名で、部屋は2室だけ。セルフロウリュができ、水風呂はバスタブ、休む場所はテラスの椅子という部屋完結の組み立てだ。館内にはモール温泉の大浴場があり、ジェットバスとサウナ、露天風呂までそろう。部屋で回したあとに大浴場のモール泉で温め直す——帯広まで来た意味が、湯の方にも残る1軒である。</p>
<p><a href="../hotel/hotel-mazarium.html">HOTEL MAZARIUM</a>（岩手・盛岡）は盛岡バスセンター直結のホテルで、サウナツインにはフィンランド式のセルフロウリュと水風呂、壁で囲まれた吹き抜けのプライベート外気浴テラスが付く。館内の大浴場「KANAN SPA」にもセルフロウリュ式サウナと地下水の水風呂があるのが面白い。部屋の熱と館内の熱、同じ日に両方へ入って比べられる宿はそう多くない。サウナツインはドリンク無料の仕様も公式に出ている。</p>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（北海道・札幌）のサウナ付きスイートは70㎡と68㎡の2タイプで、深さ90cmの水風呂と冷水シャワー、ボタン式のロウリュを備える。宿泊者専用の大浴場にはハイブリッドサウナと深さ90cmの水風呂、ととのいスペースがあると公式に出ている。4〜6名のグループで、部屋組と大浴場組に分かれて回せる広さがこの宿の強みだ。キッチン付きで連泊にも向く。</p>
<h2>🛁 名湯の大浴場と、部屋のサウナを行き来する3軒</h2>
<p><a href="../hotel/armeria-rozeo.html">ホテルくさかべアルメリア ロゼオ</a>（岐阜・下呂）の対象客室は「プライベートサウナ＆温泉露天風呂付き客室」で、室内設備にサウナと水風呂が明記されている。下呂は日本三名泉に数えられる温泉地で、大浴場の名湯と客室サウナの両方を使える構成だ。湯巡りの熱と、部屋の熱は別物である。夜、誰にも会わずにもう1セット入って、そのまま眠れるのがこの部屋を取る理由になる。ロウリュの可否は公式で確認中と明記しておく。</p>
<p><a href="../hotel/rakuten-villa-kusatsu.html">Rakuten STAY VILLA 草津温泉</a>（群馬・草津）は、A〜Dタイプに客室専用の高温サウナがあり、セルフロウリュもできる。草津の湯は大浴場で受ける形で、名湯と部屋の高温サウナを同じ宿で行き来できる。注意点ははっきりしている。Eタイプにはサウナが付かないので、予約ではタイプ名まで見ること。水風呂は公式で確認中のため、冷まし方は現地で確かめてほしい。</p>
<p><a href="../hotel/mifuneyama-rakuen.html">御船山楽園ホテル</a>（佐賀・武雄）のサウナ付きは本館の新客室205・206号室で、定員は2名。公式FAQに「滞在中いつでも」という言葉があり、部屋のサウナの利用時間の自由さは確かめられている。大浴場は「らかんの湯」で、名物サウナを持つ側だ。庭園の老舗旅館で、大浴場の顔と部屋の自由さが同居している。客室側の水風呂とロウリュは確認中なので、そこは盛らずに書いておく。</p>
<h2>🔥 温泉は大浴場、部屋はサウナと割り切る1軒</h2>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>（静岡・熱海）でサウナがあるのは、2026年8月に開いた「サウナ・半露天風呂付ツイン」の2室だけ。客室内のバレルサウナでロウリュができ、隣のジャグジー半露天風呂は温浴にもクールダウンにも使える。ただしこの半露天は温泉ではない。熱海の温泉は大浴場で入る設計で、部屋はサウナのために取る、という割り切りが公式の組み立てだ。この客室に眺望はない点も、先に知っておいた方がいい。</p>
<h2>📌 大浴場の形が違う・確認中の2軒</h2>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>（兵庫・豊岡）のサウナは特別室22号室だけのスチームサウナルームで、温泉は館内の内湯と城崎の外湯巡りで入る形。大浴場と呼ぶ形ではないため、本編には数えなかった。外湯を歩いて回る町で、戻ってから蒸気の中で脚を伸ばす使い方は、この宿ならではだと思う。</p>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓）のサウナ付特別室は、地上45mの展望サウナと15〜20℃の水風呂が部屋側で完結する。当サイトの施設ページでは館内の大浴場の案内を確認できていないため、本編には入れていない。部屋の完成度で選ぶなら申し分のない1軒で、大浴場の有無は予約前に公式で確かめてほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>大浴場には営業時間と混雑の波があります。部屋のサウナが時間自由でも、大浴場の方は最終入場時刻を先に見ておくと、夕方の順番を組み立てやすいです。</li>
<li>対象客室の限定が強い宿が並んでいます。帯広は2室、熱海風雅は2室、御船山は205・206号室、草津はEタイプにサウナが付きません。部屋タイプ名まで一致させて予約してください。</li>
<li>部屋側の水風呂が確認中なのは草津と御船山です。冷まし方にこだわる人は、<a href="cold-bath-sauna-rooms.html">水風呂付きのサウナ付き客室・宿</a>の一覧と見比べてください。</li>
<li>大浴場にもサウナがある3軒（帯広・盛岡・札幌）は、部屋のサウナとの入り比べができます。逆に部屋だけで静かに完結させたい日は、<a href="indoor-rest-sauna-rooms.html">外に出ずにととのうサウナ付きの宿</a>の方が合います。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。客室・棟のサウナに加えて館内の大浴場も使えることが公式に確認できた7軒だけを集めました。大浴場にもサウナがある帯広・盛岡・札幌、名湯と部屋の熱を行き来できる下呂・草津・武雄、温泉は大浴場と割り切る熱海。形が違う城崎と確認中の定山渓は分けて載せています。</p></div>\n'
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
