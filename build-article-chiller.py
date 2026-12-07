#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='chiller-cold-bath-rooms'
TITLE='水風呂が冷たい宿｜チラー付き水風呂のある宿16軒＋シャワーで冷やす1軒'
DESC='対象客室にチラー（冷却装置）付きの水風呂・コールドバスがあると公式に確認できた宿16軒と、チラー付きシャワーで冷やす1軒を集めました。公表水温は宿ごとに扱いが違います（10℃以下に設定可／常時12℃／冷水口の水温16.5℃など）。冬季休止の2軒は冒頭に明記しています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"水風呂が冷たい宿 — チラー付き水風呂のある宿16軒＋シャワーで冷やす1軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"水風呂が冷たい宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 水風呂が冷たい宿</p>
<h1>水風呂が冷たい宿 — チラー付き水風呂のある宿16軒＋シャワーで冷やす1軒</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室の水風呂・コールドバスにチラー（冷却装置）があることを公式情報で確認できた施設だけです（2026年12月7日確認）。温度の公表値がない宿も含むため、「温度が数字で読める宿だけ」ではありません。</p>
<p><strong>冬の予約の前に:</strong> COCO VILLA 北軽井沢01は11〜3月、サウナコテージ秋保は12〜3月にチラー付き水風呂が休止します。冬に行くなら、この2軒の水は「ないもの」として計画してください。</p>
<p class="lead">水道水の水風呂は、季節で温度が変わります。夏はぬるく、冬は冷たすぎる。チラー付きの水風呂は、その日の気温に左右されず、宿が決めた温度を保ち続けます。熱で開いた体を、狙った温度の水で締める。この記事では、冷やす機械まで部屋に備えた16軒を、対象客室・公表水温・休止期間が分かるように集めました。公表水温の扱いは宿ごとに違います（設定可能な上限、常時維持する温度、冷水口の水温は別の値として読んでください）。</p>
<h2>温度を自分で決められる宿、数字が攻めている宿</h2>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉・木更津）は全10室にサウナとチラー付き水風呂があり、水温は10℃以下まで設定できます。最大110℃の熱と、約20種のアロマ水のセルフロウリュ。熱の強さも水の冷たさも、両方とも上限側まで自分で寄せられる宿です。</p>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>のプライベートサウナ付き客室は、全Saunaルームにチラー付水風呂（常時12℃）があります。晩翠・花京院のタイプは湯船も別にあり、12℃で締めて湯でほどく往復が部屋の中で完結します。サウナ室内からテレビを眺められるのもこの宿の個性です。</p>
<p><a href="../hotel/osakaya-en.html">Hotel＆Sauna 大坂屋 －縁－</a>（大阪・貝塚）は一棟貸しの屋外にチラー付き水風呂があり、夏は14℃設定、冬は約8〜10℃と、季節で設定そのものを変えています。庭園を望む屋外の外気浴までが同じ敷地の中です。</p>
<h2>16℃前後を保つ宿 — 温泉地と海辺に多い</h2>
<p><a href="../hotel/kahou-tsukioka.html">白玉の湯 華鳳</a>（新潟・月岡温泉）の「露天風呂・サウナ水風呂付和ベッドルーム」は、チラー完備で約16℃を常時維持する水風呂に、セルフロウリュ可能なドライサウナと展望露天風呂が揃います。冷やしてから温泉で温め直す順番が、同じ部屋で組めます。</p>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（三重・伊勢志摩）は、サウナが付くHAMAAGEとMIHARASHIの2棟ともチラー付きコールドバスを備え、MIHARASHIは16℃と公式に出ています。英虞湾の入り江を望むデッキとテラスで、海風に当たる外気浴まで一続きです。</p>
<p><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita</a>（大分・日田）は全8室がサウナスイートで、水風呂はチラーで16.5℃に保たれます。ロウリュのアロマは大分のかぼす。冷たさの数字と、地元の香りが同じ部屋にあります。</p>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>は、最上階のサウナ付プレミアツイン1室だけが対象です。独立した水風呂槽ではなく、専用バスタブにチラー設備の冷水口（水温16.5℃）がある方式。形は違っても、温度が保たれる点は同じです。</p>
<h2>ヴィラ型 — 冷やす機械まで棟に備えた宿</h2>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄・本部町）は1日1組・3階建て105㎡の貸切で、水風呂はチラー付き、2名が同時に入れる広さです。水深110cmのインフィニティ露天風呂は、冬に常温水を張れば深い水風呂としても使えます。</p>
<p><a href="../hotel/coco-villa-itoshima.html">COCO VILLA 糸島</a>は公式の仕様表に、HARVIA製サウナ、チラーあり、セルフロウリュあり、水風呂1名用と項目ごとに書かれている宿です。<a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>もチラー付き水風呂（1名用）があり、冷やしたあとはサウナから続くプライベートプールへ進めます。</p>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>の新館SPAタワーのプライベートサウナ設置客室は、ハルビア社製ストーブでセルフロウリュができ、チラー付き水風呂を備えます（公式発表ベース）。サウナマットとハットは無料、冷蔵庫内のドリンクも無料という発表です。</p>
<p><a href="../hotel/dansetsu-sapporo.html">暖雪 札幌</a>はサウナ付き客室が2タイプ計14室あり、チラー付き水風呂があるのはサウナ付きスイートです。プレミアツインの水風呂は公式表記を確認できていないので、冷たさ狙いならスイートを選んでください。</p>
<h2>条件つきの4軒 — 棟・タイプ・季節で変わる</h2>
<p><a href="../hotel/miratio-onna.html">MIRATIO</a>（沖縄・恩納村）は全11棟にサウナがありますが、チラー付き水風呂は4号棟だけです。<a href="../hotel/rakuten-villa-hakone-togendai.html">Rakuten STAY VILLA 箱根桃源台</a>は全10室にプライベートサウナがあり、チラー付き水風呂と外気浴デッキまで付くのはAタイプだけ。どちらも、予約のときに棟とタイプまで指定する宿です。</p>
<p><a href="../hotel/coco-villa-kitakaruizawa.html">COCO VILLA 北軽井沢01</a>のチラー付き水風呂は、冬季（11〜3月）は利用できません。<a href="../hotel/sauna-cottage-akiu.html">サウナコテージ秋保</a>（宮城・秋保温泉）のチラー付き水風呂も12〜3月は休止です。冬に行くなら、この2軒の水は「ないもの」として計画してください。</p>
<h2>シャワーで冷やす1軒</h2>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>のSAUNAGE®付き客室には水風呂ではなく、チラー付きのオーバーヘッドシャワーがあります。浸かる冷たさではなく、頭から浴びる冷たさ。館内には水風呂付きの貸切サウナも2室あるので、浸かりたい日はそちらと使い分けられます。</p>
<h2>選ぶときの見方</h2>
<ul class="check">
<li>チラー付きでも、対象が一部の棟・タイプだけの宿があります（MIRATIOは4号棟のみ、箱根桃源台はAタイプのみ、暖雪はスイートのみ）。施設ページの「予約するのはこの部屋」で対象を確認してから予約してください。</li>
<li>季節で使えない宿が2軒あります（北軽井沢01と秋保は冬期休止）。この記事では条件を隠さず書いています。</li>
<li>温度の数字が出ている宿はまだ少数です。数字がない宿の水がぬるいとは限りません。この記事は「公式にチラーと確認できた宿」の一覧で、水風呂そのものの特集は<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>にあります。</li>
</ul>
<p>二人で入れる宿は<a href="couples-sauna-rooms.html">カップル・夫婦向け特集</a>、時間を気にせず入れる宿は<a href="anytime-sauna-rooms.html">24時間使える客室サウナの特集</a>へ。全施設の絞り込みは<a href="../search/">宿を探す</a>からどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">水風呂が冷たい宿 — チラー付き水風呂のある宿16軒＋シャワーで冷やす1軒</a></h3><p>特集。対象客室にチラー付きの水風呂があると公式に確認できた16軒と、チラー付きシャワーで冷やす1軒。10℃以下設定可の木更津、常時12℃の仙台、約16℃を保つ月岡と伊勢志摩。冬季休止の2軒は冒頭に明記しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/anytime-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
