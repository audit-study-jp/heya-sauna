#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='six-person-hotel-sauna-rooms'
TITLE='定員6名のサウナ付きホテル客室18軒｜棟ではなく、部屋で6人'
DESC='対象客室の定員が最大6名と公式に確認できたサウナ付きの宿のうち、棟貸しではなくホテルの客室・スイートで泊まれる18軒を紹介。120㎡の阿寒の貴賓室、70㎡の札幌のスイート、104.5㎡の上山のプレミアムスイート、最高65℃の低温サウナの出雲ほか。定員6名は棟・ヴィラ型を含めると53軒あり、その内訳も開示しています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員6名のサウナ付きホテル客室18軒 — 棟ではなく、部屋で6人","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員6名のサウナ付きホテル客室","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員6名のサウナ付きホテル客室</p>
<h1>定員6名のサウナ付きホテル客室18軒 — 棟ではなく、部屋で6人</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室の定員が最大6名であることを公式情報で確認できた宿のうち、ホテルの客室・スイートで泊まれる18軒だけです（2026年12月8日時点）。定員6名の宿は棟・ヴィラ型まで含めると53軒あり、残りの35軒は一棟貸し側になる。6人で泊まる方法は「棟を借りる」だけではない、というのがこの特集の出発点です。部屋の定員とサウナ室の定員が違う宿は、その都度書いています。</p>
<p class="lead">6人でチェックインして、エレベーターを上がり、ひとつの部屋の扉を開ける。ベッドが並ぶ部屋の奥にサウナがあり、誰かが熱に入っているあいだ、残りは部屋でくつろぐ。棟貸しの「家ごと借りる」感じとは違う、ホテルの部屋で6人が回す熱。スイートと特別室9軒、温泉や露天と一緒の部屋4軒、全室型と街の宿5軒に分けた。</p>
<h2>🛋️ スイートと特別室に6人、9軒</h2>
<p><a href="../hotel/new-akan-hotel.html">ニュー阿寒ホテル</a>（北海道・阿寒湖温泉）の対象は、シャングリラ館の最上級特別室「貴賓室」だ。120㎡・定員2〜6名で、完全個室のプライベートサウナではホテルオリジナルのアロマウォーターでセルフロウリュができる。水風呂の公式記載はなく、客室にはジャグジーバスがある。阿寒湖を望む大きなホテルの、いちばん上の1室に熱が閉じている。</p>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>のサウナ付きスイートは70㎡タイプが定員6名になる。ストーブはHarvia製のボタン式ロウリュで、水風呂は深さ90cm、冷水シャワーとととのいスペースも運営発表に出ている。68㎡タイプは定員4名なので、6人なら70㎡側を選ぶこと。キッチン付きで、館内のBath＆Saunaも使える二段構えだ。</p>
<p><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>のサウナスイートは83㎡・定員6名で、最上階スイート3タイプのうちの1つ。客室サウナはフィンランド式とモリス式のハイブリッドと運営発表にあり、水風呂は深めと書かれている。ただしセルフロウリュが公式に明記されているのは館内のBath＆Sauna側で、客室側の可否は確認中。最上階スイートの宿泊者が使えるルーフトップラウンジもある。</p>
<p><a href="../hotel/koyo-kaminoyama.html">日本の宿 古窯</a>（山形・かみのやま温泉）では、竹の蔵の露天風呂付きプレミアムスイートが104.5㎡・定員2〜6名で、檜造りのプライベートサウナが付く。ロウリュは最大5名で利用可と出ている点に注意したい。水風呂と外気浴スペースも部屋側にある。102㎡の古窯スイート和洋室にもサウナがあり、蔵と湯の宿で熱まで部屋に持ち込める作りだ。</p>
<p><a href="../hotel/minamikan-matsue.html">皆美館</a>（島根・松江しんじ湖温泉）のスパ・スイートは3室あり、定員は2〜6名。広さは「爽々」約91㎡、「滔々」約68.5㎡、「悠々」約65㎡と部屋ごとに違う。プライベートサウナはセルフロウリュ可で、水風呂と露天風呂も付く。宍道湖のほとりの老舗で、6人でも部屋の熱と湯で完結する。</p>
<p><a href="../hotel/yumotoso-kurokawa.html">湯本荘</a>（熊本・黒川温泉）のサウナ付き特別室は「かえで」と「さくら」の2室限定になる。セルフロウリュには選べるフレグランスが付き、水風呂と外気浴スペースも備わる。定員の公式数値は客室ページの確認根拠側で6名と取れているが、広さの明記は取れていない。黒川の湯の宿で、特別室だけに熱を持たせた2室だ。</p>
<p><a href="../hotel/kuriya-suizan.html">厨翠山</a>（北海道・定山渓温泉）の対象は、檜の内風呂とサウナが付いた122㎡の特別客室である。この18軒では古窯と並ぶ広さだ。一方で、ロウリュ・水風呂・外気浴の扱いは公式で明記が取れていない。広さと檜の湯は確かだが、冷まし方は予約前に宿へ確かめてほしい。定山渓の渓谷沿いで、部屋の中に湯と熱が収まる。</p>
<p><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>（長野・長野市）は、スイートが定員最大6名、ジュニアスイートは最大2名と、タイプで定員がはっきり分かれる。サウナはHARVIA製でセルフロウリュができ、水風呂と外気浴デッキも付く。6人で泊まるならスイート側だ。善光寺方面の滞在で、部屋の熱を軸に組める宿である。</p>
<p><a href="../hotel/oarai-park-hotel.html">大洗パークホテル</a>（茨城・大洗）のサウナ付きスイートは77㎡と68㎡の2室で、新スイートには水風呂と整いスペースがあると運営発表に出ている。同じ宿にはPark Villa側もあるため、6名の客室として読むならスイート側が対象だ。ロウリュの可否は確認中。海の町のホテルで、スイートの熱と海辺の風がつながる。</p>
<h2>♨️ 温泉や露天と一緒の部屋、4軒</h2>
<p><a href="../hotel/kahou-tsukioka.html">華鳳</a>（新潟・月岡温泉）の対象は、露天風呂とサウナ水風呂が付いた和ベッドルームで、客室定員は6名になる。ただしサウナ自体の定員は3名と公式に出ている。6人が一度に入るのではなく、3人ずつ順番に熱へ入る部屋だ。約63㎡に展望露天風呂と外気浴スペースも入り、同仕様の離れ「貴賓室」タイプもある。</p>
<p><a href="../hotel/il-azzurri.html">Il Azzurri</a>（静岡・西伊豆）は、プライベートサウナと温泉露天が付いた客室のうち、バレルサウナ付きの2室が対象になる。バレル側はセルフロウリュができ、水風呂と外気浴も備わる。西伊豆の海を前に、樽の熱と温泉の露天を部屋で往復する。広さと定員の数値は公式で確認中のため、予約画面で部屋名を確かめたい。</p>
<p><a href="../hotel/kanoa-yamanakako.html">KANOA</a>（山梨・山中湖）は全室に客室サウナが付く宿で、定員は1〜6名と出ている。水風呂は温泉スペース側にある。ロウリュと外気浴の扱いは公式で明記が取れていない。どの部屋を選んでも熱が付く安心感があり、山中湖のほとりで6人の部屋が組める。全室型の強みが出ている1軒だ。</p>
<p><a href="../hotel/marinetopia-suite.html">マリントピア・ザ・スイート</a>（京都・宮津、天橋立エリア）のデラックススイートにはプライベートサウナが入り、定員は6名。水風呂は銀温泉と案内されている。ロウリュと外気浴の明記は取れていない。天橋立の海のそばで、スイートの熱のあとに温泉の水で冷ます、珍しい組み合わせになる。</p>
<h2>🏙️ 全室型と街の宿、5軒</h2>
<p><a href="../hotel/rakuten-stay-izumo.html">Rakuten STAY HOUSE 出雲</a>（島根・出雲大社町）は全室にプライベートな低温サウナがあり、最高温度は65℃、定員は最大6名だ。ロウリュは不可と公式が明記している。高温を求める宿ではなく、長く入れる低温の熱を全室に置いた宿である。水風呂の明記は取れていない一方、外気浴デッキは全室にある。出雲大社の参道近くで、熱の温度帯がはっきりしている。</p>
<p><a href="../hotel/glamday-kawanone.html">GLAMDAY 川ノ音</a>（長野・軽井沢）は全室のバスルームにサウナがあり、SARASARAとSOUSOUの定員は最大6名と公式予約でも確認できる。水風呂の明記はバスルーム内という形で留まり、隣接テラスで外気浴ができる。軽井沢の別荘地で、風呂場に熱を持つタイプだ。川の音を聞きながら、部屋の湯と熱を行き来する。</p>
<p><a href="../hotel/fumai-sauna-inn.html">FUMAI</a>（島根・松江市末次本町）は全室に中低温の遠赤外線サウナが付き、客室定員はタイプにより1〜2名と1〜6名に分かれる。水風呂が使えるのは「雪羽」と「蘭室」だ。6人で泊まって水風呂まで使うなら、この2室が条件になる。松江の街なかで、遠赤外線の穏やかな熱を部屋に持つ宿である。</p>
<p><a href="../hotel/saunaland-asakusa.html">サウナランド浅草</a>（東京・浅草）の3FグループROOMは最大6名で使える客室サウナの部屋だ。水風呂と外気浴スペースも備わる。4FはペアROOMなので、6人なら3F側になる。ロウリュの可否は確認中。浅草の街の真ん中で、グループの部屋そのものがサウナになっている。</p>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>（岩手・岩泉町）の客室「andtime」は室内サウナ付きで、定員は1〜6名と公式予約の客室データに出ている。同じ施設のグランピング側はバレルサウナで定員が別になるため、ここでは客室側だけを数えた。ロウリュと水風呂の明記は客室ページで取れていない。岩泉の山あいで、室内の熱と外の静けさが近い。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>定員6名の宿は全部で53軒あります。この特集はホテルの客室・スイート18軒だけです。棟ごと借りる形は<a href="large-group-sauna-rooms.html">大人数で入るサウナは、貸し切りの棟で</a>と<a href="five-person-sauna-rooms.html">定員5名のサウナ付きの部屋16軒</a>もあわせて見てください。</li>
<li>部屋の定員とサウナ室の定員は別です。華鳳は客室6名でもサウナは3名まで、古窯のロウリュは最大5名利用と出ています。全員が一度に入れる前提で選ばないでください。</li>
<li>タイプで定員が変わる宿があります。FAV LUX 札幌は70㎡タイプだけが6名、然はスイートが6名でジュニアは2名、FUMAIは水風呂が使える部屋が「雪羽」「蘭室」に限られます。</li>
<li>熱の温度帯も分かれます。出雲は最高65℃の低温サウナでロウリュ不可、FUMAIは中低温の遠赤外線です。高温のドライサウナと同じつもりで選ぶと合わない宿です。</li>
<li>水風呂やロウリュが確認中の宿（厨翠山／KANOA／浅草ほか）は、冷まし方と蒸気の立て方を予約前に公式へ確かめてください。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員6名のサウナ付きホテル客室18軒 — 棟ではなく、部屋で6人</a></h3><p>特集。対象客室の定員が最大6名と公式に確認できた宿のうち、棟貸しではなくホテルの客室・スイートで泊まれる18軒だけを集めました。120㎡の阿寒の貴賓室、70㎡の札幌のスイート、104.5㎡の上山のプレミアムスイート、最高65℃の低温サウナの出雲。定員6名は棟・ヴィラ型を含めると53軒あり、その内訳も開示しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/five-person-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
