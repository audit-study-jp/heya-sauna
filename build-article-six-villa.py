#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='six-person-villa-sauna-rooms'
TITLE='定員6名のサウナ付き一棟貸し・ヴィラ20軒｜6人で入れる棟だけ'
DESC='定員最大6名が対象の棟の数字として公式確認できる、サウナ付き一棟貸し・ヴィラ20軒を紹介。バレルサウナの棟7軒、薪の火の棟3軒、ヒノキやHARVIAの専用室6軒、土のサウナなど形の変わる棟4軒。客室型の定員6名18軒とは分け、タイプで定員が分かれる宿は取り違え防止で本編に入れていません。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員6名のサウナ付き一棟貸し・ヴィラ20軒 — 6人で入れる棟だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員6名のサウナ付き一棟貸し・ヴィラ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員6名のサウナ付き一棟貸し・ヴィラ</p>
<h1>定員6名のサウナ付き一棟貸し・ヴィラ20軒 — 6人で入れる棟だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、定員最大6名が「その棟の数字」として公式情報で読める一棟貸し・ヴィラ20軒だけです（2026年12月8日時点）。ホテル客室で定員6名の宿は<a href="six-person-hotel-sauna-rooms.html">定員6名のサウナ付きホテル客室18軒</a>に分けてある。タイプごとに定員が分かれ、6名が対象の棟だけの数字とは言い切れない宿は本編に入れていない。水風呂やロウリュが確認できていない宿は、その都度正直に書いてある。</p>
<p class="lead">6人で棟を借りて、順番を気にせず熱に入る。誰かが水に浸かっている間に、次の誰かがストーブの前へ座る。一棟貸しなら、夜の何時でもその回転を自分たちだけで回せる。ここでは棟の形で分けた。樽の形のバレルが7軒、薪の火が3軒、ヒノキやHARVIAの専用室が6軒、土でできたサウナまで入る変わり形が4軒だ。</p>
<h2>🛢️ バレルサウナを庭に置く棟、7軒</h2>
<p><a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE</a>（徳島県阿南市）は、国産ヒノキのバレルサウナを専用スペースに置く定員6名のヴィラだ。水風呂があり、外気浴は海辺のととのいチェア。ロウリュの可否は公式で確認できていない。海のそばの棟で、熱のあとに潮風へ出る流れができている。</p>
<p><a href="../hotel/coral-resort-aoshima.html">CORAL RESORT VILLA aoshima</a>（宮崎県宮崎市・青島）は、LOGS SAUNAのバレルにHARVIAのストーブを入れた一棟貸しで、最大6名。水風呂と外気浴、ロウリュはどれも公式で明記を確認できていない。青島の海に近い棟なので、冷まし方は予約前に宿へ確かめたい。</p>
<p><a href="../hotel/infinity-setouchi.html">INFINITY SETOUCHI</a>（広島県三原市・佐木島）は、1日1組・最大6名の棟にバレルサウナが付く。ウッドデッキテラスはあるものの、水風呂と外気浴の場所は公式で確認できていない。離島の1組だけの静けさが先に立ち、熱の設備は樽ひとつに集まる形だ。</p>
<p><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>（兵庫県淡路市）は、中庭にバレルサウナを置く最大6名の一棟貸しである。広いバルコニーからは瀬戸内海が見え、BBQもできる。水風呂と外気浴の場所は施設ページで確認できていないので、バルコニーは眺めの場所と割り切って読んでほしい。</p>
<p><a href="../hotel/rakuten-stay-house-amakusa.html">Rakuten STAY HOUSE 天草</a>（熊本県上天草市）は、定員6名の棟に客室専用のバレルサウナと水風呂を備える。ロウリュと外気浴は公式で確認できていない。天草の海側の棟で、樽と水が敷地の中に揃う。</p>
<p><a href="../hotel/scene88-awaji.html">淡路プライベートヴィラ SCENE88</a>（兵庫県淡路市）は、1日1組・定員2〜6名の棟で、プールサイドに専用バレルサウナがある。セルフロウリュができ、利用は24時間いつでも。水風呂の代わりにプライベートプールを冷ましに使う案内が出ている。熱のあと、そのままプールの水へ沈む。</p>
<p><a href="../hotel/sepia-hiruzen.html">SEPIA</a>（岡山県真庭市・蒜山）は、最大6名のコテージ棟の中にバレルサウナを持つ一棟貸しだ。屋外ジャグジーはあるが専用の水風呂は公式で確認できず、外気浴スペースはあると出ている。高原の棟で、樽の熱とジャグジーの湯を行き来する滞在になる。</p>
<h2>🔥 薪の火で熱を作る棟、3軒</h2>
<p><a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>（山梨県忍野村）は、最大6名のヴィラの敷地内の専用小屋に薪サウナを置く。セルフロウリュができ、専用のコールドプランジと屋外のクーリングエリアまである。薪の炎の揺らぎを見ながら熱に入り、忍野の冷えた空気で休む。</p>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>（東京都奥多摩町）は、古民家の一棟貸しで最大6名。薪ストーブのサウナは100℃を超え、セルフロウリュもできる。水風呂は湧水で水深80cm、外気浴はウッドデッキだ。都内とは思えない水と熱が、古民家の庭に揃っている。</p>
<p><a href="../hotel/sou-rifu.html">SOU. -SAUNA&HOTEL-</a>（宮城県利府町）は、1日1組・最大6名の貸切ホテルで、薪サウナと湧き水の水風呂を備える。外気浴は星空の下。ロウリュの可否は公式で確認できていない。1組だけの夜に、火と水と空を独占する棟である。</p>
<h2>🌲 ヒノキとHARVIAの専用室を持つ棟、6軒</h2>
<p><a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>（福岡県糸島市）は、定員1〜6名の完全プライベートな一棟貸し。スクエア型のサウナは100℃を超え、特注のアイスバスと外気浴チェアがある。ロウリュもできる。犬と一緒の6人までが、そのまま熱の輪に入れる。</p>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形県米沢市・滑川温泉）は、HARVIAのサウナと水風呂を持つ一棟貸しで、棟によって定員6名と3名に分かれる。ロウリュはできる。外気浴の場所は公式で確認できていない。6名の棟を選ぶことが、この特集の数字の前提になる。</p>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫県淡路市）は、定員6名の一棟貸しで、ヒノキのサウナ室にHARVIAのヒーターが入る。ロウリュも楽しめる。専用の水風呂の明記はなく、冷ましはプールとデッキテラスのチェア、森側の木陰が担う。</p>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫県洲本市・由良）は、1日1組・最大6名のヴィラで、母屋と別棟に独立型のサウナルームがある。最新のHARVIAでセルフロウリュができる。専用の水風呂の明記はなく、室内のジャグジーが案内されている。</p>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄県本部町）は、定員6名の棟にHARVIA LEGEND125のフィンランド式サウナを置く。ベンチはヒノキ造りのコの字型で6名が入れる広さだ。水風呂はチラー付きで2名同時に入れ、水深110cmのインフィニティ露天風呂と3階のととのいテラスまである。6名の数字が、サウナのベンチの広さにまで届いている棟である。</p>
<p><a href="../hotel/hagiumi.html">渚の一棟貸しホテル はぎうみ</a>（山口県萩市）は、最大6名の一棟貸しで、ヒノキ製のサウナが離れの浴室にある。水風呂と外気浴、ロウリュは公式で確認できていない。萩の町の一棟で、熱は離れの湯の空間に静かに置かれている。</p>
<h2>🧱 形そのものが変わる棟、4軒</h2>
<p><a href="../hotel/rosh-nankoku.html">ROSH</a>（高知県南国市）は、最大6名の一棟貸しに、土で作られたアースバッグサウナがある。四国地方で初めてと宿が案内する形で、音楽を聴く部屋や瞑想の部屋としても使える。水風呂とロウリュは確認中だ。熱の小屋そのものが土でできている、ほかにはない1軒になる。</p>
<p><a href="../hotel/kanatanosato-wakayama.html">かなたのさと</a>（和歌山県和歌山市・四季の郷公園内）は、定員1〜6名のヴィラに棟専用の個室サウナが付く。水風呂と外気浴、ロウリュは公式で確認できていない。公園の中の棟で、熱だけが部屋のそばに確かにある。</p>
<p><a href="../hotel/mizutokaze-kumejima.html">水と風</a>（沖縄県久米島町）は、定員1〜6名の一棟貸しで、サウナがあることは公式の施設ページで確認できている。形式や水風呂の詳細は確認中だ。久米島の棟に熱の場所があることだけを、ここでは確かなこととして置く。</p>
<p><a href="../hotel/villa-luar-awaji.html">Villa LUAR</a>（兵庫県南あわじ市・福良）は、公式料金表に2名から6名までの人数別料金がある一棟貸しで、棟専用のサウナとプライベートプールを持つ。サウナの形式と専用の水風呂は確認できていない。福良湾を見下ろす高台で、6名までの料金が人数ごとに表になっている棟だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>「定員6名」は棟全体の宿泊定員です。サウナ室に6名が同時に入れるかどうかは別の話で、この特集ではベンチの広さまで公式に出ているのはMERIVAS MOTOBUだけでした。同時に入りたい人数は予約前に宿へ確かめてください。</li>
<li>タイプで定員が分かれる宿は本編に入れていません。ECHōは6名の棟と3名の棟があるため、予約時は6名の棟を選ぶことが前提です。</li>
<li>水風呂が確認できていない棟が半数近くあります。プールで冷ますSCENE88やKAMOME、ジャグジーのLentementのように代わりの冷まし方が出ている棟と、出ていない棟があるため、冷まし方は予約前に公式で確かめてください。</li>
<li>ホテルの客室で6名まで泊まれる部屋を探すなら、<a href="six-person-hotel-sauna-rooms.html">定員6名のサウナ付きホテル客室18軒</a>へ。もっと大人数なら<a href="large-group-sauna-rooms.html">大人数で入るサウナは、貸し切りの棟で — 定員8名以上のサウナ付きの宿18軒</a>がある。</li>
<li>家族や友人と棟を借りる形全体では、<a href="one-group-per-day-sauna-rooms.html">その日、その棟は自分たちだけ — 1日1組のサウナ付きの宿20軒</a>もあわせて見てください。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員6名のサウナ付き一棟貸し・ヴィラ20軒 — 6人で入れる棟だけ</a></h3><p>特集。定員最大6名が棟の数字として公式に読める一棟貸し・ヴィラ20軒だけを集めました。バレルサウナの棟7軒、薪の火の棟3軒、ヒノキやHARVIAの専用室6軒、土のアースバッグまで入る変わり形4軒。客室型の定員6名とは分け、タイプで定員が分かれる宿は本編に入れていません。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/aroma-loyly-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
