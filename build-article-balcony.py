#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='balcony-gaiki-sauna-rooms'
TITLE='バルコニーで外気浴できるサウナ付きの宿8軒｜部屋の外が、休む場所'
DESC='外気浴の場所がバルコニーだと公式に確認できたサウナ付きの宿8軒を紹介。草津は専用バルコニーにバレルサウナと水風呂が並び、道頓堀はバルコニーにプライベートサウナ、木更津は110℃のあとにバルコニーへ。バルコニーはあるけれど外気浴の場所とは言えない2軒は取り違え防止で分けて載せています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"バルコニーで外気浴できるサウナ付きの宿8軒 — 部屋の外が、休む場所","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"バルコニーで外気浴できるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ バルコニーで外気浴できるサウナ付きの宿</p>
<h1>バルコニーで外気浴できるサウナ付きの宿8軒 — 部屋の外が、休む場所</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、外気浴の場所がバルコニーだと公式情報で確認できたサウナ付きの宿8軒だけです（2026年12月8日時点）。「バルコニー付き」とだけ書かれた宿は数に入れていません。バルコニーはあるけれど外気浴の場所とは言えない2軒は、最後に分けて載せた。テラスやデッキで休む宿は<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できるサウナ付きの宿29軒</a>が別にある。水風呂やロウリュが確認できていない宿は、その都度正直に書いてある。</p>
<p class="lead">水風呂から上がって、部屋のガラス戸を一枚開ける。そこがもう外で、椅子に座れば風が通り抜けていく。バルコニーの外気浴は、庭やテラスほどの広さはない代わりに、部屋から一歩も離れずに熱と水と休みが回る近さが持ち味だ。バルコニーそのものにサウナがある2軒、部屋から出てすぐ休める4軒、景色と一緒の2軒に分けた。</p>
<h2>🪟 バルコニーそのものがサウナの場所、2軒</h2>
<p><a href="../hotel/kusatsu-now.html">草津ナウリゾートホテル</a>（群馬県・草津温泉）の対象は、全138室のうち4室だけの「バレルサウナ＆露天風呂付」（3タイプ）だ。いずれも3階で、専用バルコニーにバレルサウナと水風呂が並び、標高1,200mの空気で外気浴までバルコニーの中で完結する。部屋には源泉掛け流しの露天風呂も付く。ロウリュの可否は公式客室ページに記載がなく確認中だ。熱も水も休みも、全部がバルコニーの向こう側にある4室である。</p>
<p><a href="../hotel/dotonbori-crystal3.html">道頓堀クリスタルホテルⅢ</a>（大阪府大阪市・道頓堀）のサウナ付きスイートルーム（75㎡・定員1〜8名）は、客室バルコニーにプライベートサウナがあり、セルフロウリュができる。部屋の中ではなく、バルコニーに熱の小屋が置かれている形だ。水風呂は確認中としている。15℃の明記があるのはⅡ別館側で、本館のこの部屋と取り違えないでほしい。道頓堀の街の上で、外の空気を感じながら入るサウナになる。</p>
<h2>🚪 部屋から出てすぐのバルコニーで休む、4軒</h2>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉県木更津市）は全10室がサウナ付きで、最大110℃の熱にアロマ水約20種のセルフロウリュ、全室チラー付きの水風呂は10℃以下まで設定できる。外気浴はバルコニーだ。数字の強い熱と水のあと、部屋着のままバルコニーに出て冷たい空気に当たる。アクアラインを渡ってすぐの立地で、週末の小旅行の距離にある。</p>
<p><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a>（神奈川県・湯河原）のサウナ付き客室は「漱石」「藤村」「東雲」の3室で、ドライ80〜90℃とロウリュ70〜80℃の温度帯が公式に出ている。外気浴はバルコニーだ。水風呂は部屋で分かれていて、東雲にはあり、藤村にはなく、漱石は内風呂で代用する。文豪の名前を持つ部屋で、熱のあとにバルコニーへ出る。部屋ごとの水の違いは予約前に確かめたいところだ。</p>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜県高山市）のサウナスイートは1日1組限定で、フィンランド式とモリス式のハイブリッドサウナにケルケスストーンを使い、セルフロウリュができる。水風呂は深めのバイブラ機能付きで、外気浴はバルコニーになる。JR高山駅から徒歩約3分の街なかで、1組だけの部屋の外に休む場所がある。高山の冷たい外気が、そのまま外気浴の材料だ。</p>
<p><a href="../hotel/hotel-anaga-totonou.html">HOTEL ANAGA「TOTONOUスイート ～澄～」</a>（兵庫県・淡路島）は、125号室だけのホテル唯一のサウナ付きスイートだ。電気式サウナは滞在中いつでも使え、外気浴は海を望むバルコニーでする。水風呂とロウリュの可否は公式で確認できていない。鳴門海峡側の海を見ながらバルコニーで休む時間が、この1室の中心にある。冷まし方は予約前に宿へ確かめてほしい。</p>
<h2>🏔️ バルコニーの先に景色がある、2軒</h2>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>（静岡県御殿場市）のペントハウスやサウナスイートには SAUNAGE®のIn-room Sauna があり、水風呂と外気浴バルコニー／テラスから富士山を望める。セルフロウリュもできる。熱と水を部屋で済ませて、バルコニーに出れば富士山が正面にある。別に1Fの貸切サウナ（90℃・水風呂15℃・水深90cm）もあるが、ここで数えているのは客室側だ。</p>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（山梨県・河口湖）は、2026年10月に開いた1日1組の一棟貸しだ。エストニア産のバレルサウナは室内がパノラマガラスになっていて座ったまま富士山が見え、屋外の水風呂のあとは大型バルコニーへ出られる。熱の中も、水のあとも、ずっと富士山向きに動線が組まれている。セルフロウリュの可否は公式に明記がなく確認中だ。河口湖の北岸・大石の田園の中で、バルコニーが滞在の休憩場所になる。</p>
<h2>⚠️ バルコニーはあるけれど、外気浴の場所とは言えない2軒（分離掲載）</h2>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島県鹿児島市）の最上階スイートにはバルコニーがある。ただし公式で外気浴の場所として出ているのは館内の貸切サウナ側のテラスで、客室側の冷まし方はチラー付きのオーバーヘッドシャワーだ。バルコニーで外気浴ができるとは書かれていないため、本編には数えていない。</p>
<p><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>（兵庫県淡路市）の一棟貸しは、広いバルコニーから瀬戸内海を一望でき、屋外テーブルでBBQもできる。ただし棟専用のバレルサウナは中庭にあり、水風呂と外気浴の場所は施設ページで確認できていない。バルコニーは眺めと食事の場所であって、熱のあとの休憩場所とは言えないため分けた。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>バルコニーが外気浴の場所になるかどうかは宿ごとに違います。「バルコニー付き」の表記だけでは休む場所とは限らないため、この特集では外気浴の場所として公式に出ている宿だけを本編にしました。</li>
<li>熱の置き場所も分かれます。草津と道頓堀はバルコニー側にサウナがあり、ほかの6軒は部屋の中のサウナからバルコニーへ出る形です。</li>
<li>水風呂が確認できていない宿があります。ANAGAと道頓堀クリスタルⅢは確認中、白雲荘は部屋ごとに水風呂の有無が分かれます。冷まし方を予約前に公式で確かめてください。</li>
<li>対象の部屋が限られる宿があります。草津は全138室中の4室、ANAGAは125号室のみ、白雲荘は漱石／藤村／東雲の3室、FAV LUX 飛騨高山は1日1組のサウナスイートです。</li>
<li>テラスやウッドデッキで休む形がよければ、<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できるサウナ付きの宿29軒</a>もあわせて見てください。屋上で入る形は<a href="rooftop-sauna-rooms.html">屋上で入るサウナ付きの宿6軒</a>にまとめています。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">バルコニーで外気浴できるサウナ付きの宿8軒 — 部屋の外が、休む場所</a></h3><p>特集。外気浴の場所がバルコニーだと公式に確認できたサウナ付きの宿8軒だけを集めました。草津は専用バルコニーにバレルサウナと水風呂が並び、道頓堀はバルコニーにプライベートサウナ、木更津は最大110℃と10℃以下の水風呂のあとにバルコニーへ。バルコニーはあるけれど外気浴とは言えない2軒は分けて載せています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/aroma-loyly-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
