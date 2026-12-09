#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='anytime-sauna-rooms'
TITLE='時間を気にせず入れる宿｜24時間使える客室サウナ10軒、深夜の一汗と朝の熱'
DESC='利用時間が公式に24時間と確認できた客室サウナ付きの宿10軒を集めました。河口湖AWAUMI、箱根きたの風茶寮しおん、鴨川Rakuten STAY VILLA、淡路島SCENE88と湯導、恩納村MIRATIO、黒川温泉のRakuten STAY VILLA阿蘇黒川など。深夜に目が覚めたときも、朝の光の中でも、自分のタイミングで熱に入れる宿だけです。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"時間を気にせず入れる宿 — 24時間使える客室サウナ10軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"特集・読みもの一覧","item":"https://saunaoyado.com/articles/"},{"@type":"ListItem","position":3,"name":"時間を気にせず入れる宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 時間を気にせず入れる宿</p>
<h1>時間を気にせず入れる宿 — 24時間使える客室サウナ10軒</h1>
<p class="meta">掲載は公式サイト等で「24時間利用可」を確認できた施設だけです（2026年12月9日確認）。</p>
<p class="lead">大浴場のサウナには、閉まる時間があります。客室のサウナには、ありません。夕食のあとにもうひと汗、眠れなくなった深夜の2時にも、チェックアウト前の朝の光の中でも、扉を開ければ熱が待っている。この記事では、利用時間が公式に24時間と確認できた10軒だけを集めました。時間の自由は、客室にサウナがある宿がいちばん大きく変わる部分です。</p>
<h2>湖と山で、時間を忘れる</h2>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI 富士河口湖</a>は全16棟に天然温泉風呂とフィンランド式ロウリュウサウナがあり、チェックインからチェックアウトまで24時間使えます。夜、湖のほうから冷えた空気が流れてくる時間に熱へ入り、温泉で締める。その順番を、誰の時計にも合わせずに繰り返せます。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮</a>（箱根・仙石原）の対象は全10室のうち客室「しおん」の1室だけです。スカイテラスにロウリュ可能な客室サウナ、専用水風呂、大涌谷源泉掛け流しの白濁湯が揃い、24時間すべてプライベートに使えます。熱と水と温泉が同じテラスに集まっているので、深夜に目が覚めても、移動は数歩です。</p>
<p><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>（長野・長野市）は、スイートとジュニアスイートにHARVIA製の客室サウナ（セルフロウリュ可）と水風呂、外気浴デッキが備わり、24時間いつでも入れます。冷えた夜の外気浴デッキの冷え方は、水風呂とは別物です。</p>
<h2>海辺で、夜と朝をまたぐ</h2>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>は全16棟にサウナがあり、スイートはプライベートサウナ、B棟はロウリュ可のドライサウナ、C・D棟はスチームサウナと、棟のグレードで熱の方式が分かれます。いずれも24時間利用できます。夜の海の音を聞きながら入る一汗と、朝の光で入る一汗は、同じ部屋でも別の時間です。</p>
<p><a href="../hotel/scene88-awaji.html">SCENE88</a>（淡路島・淡路市佐野）は1日1組のヴィラで、プールサイドのバレルサウナが24時間・セルフロウリュ可です。温まったあとはプールへ入るのが公式の想定ルートで、冷やす場所がプールであることを最初から設計に入れた宿です。</p>
<p><a href="../hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a>（南あわじ）は全3棟にバレルサウナと専用水風呂があり、サウナは24時間いつでも使えます。締めは人工ラドン温泉の露天風呂で、サウナ→水風呂→露天風呂の全部が棟の中で閉じます。</p>
<p><a href="../hotel/miratio-onna.html">MIRATIO</a>（沖縄・恩納村）は全11棟にサウナがあり、公式FAQでセルフロウリュ可・24時間利用可と明記されています。ただしチラー付き水風呂があるのは4号棟だけです。水まで欲しい人は、棟番号まで指定して予約してください。</p>
<h2>棟の中で完結する3軒と、24時間でも別料金の1軒</h2>
<p><a href="../hotel/rakuten-stay-villa-aso-kurokawa.html">Rakuten STAY VILLA 阿蘇黒川</a>（熊本・南小国、黒川温泉エリア）は全5棟に電気式のプライベートサウナと天然温泉があり、24時間利用できます。締めは水風呂ではなく温泉で、熱で開いた体を湯で温め直す順番です。ただしロウリュは電気式のため不可と公式に明記され、水風呂と外気浴の場所は公式で確認できていません。蒸気で攻める宿ではなく、時間を気にせず熱と温泉を往復する宿として選んでください。</p>
<p><a href="../hotel/others-iseshima.html">Others アザーズ伊勢志摩</a>は棟専用のプライベートサウナが24時間利用でき、熱のあとはプールでクールダウンする案内が公式サイトにあります。</p>
<p><a href="../hotel/grappa-namerikawa.html">Namerikawa Granvilla Grappa</a>（富山・滑川）は全室にバレルサウナと水風呂があり24時間利用できますが、利用は別途料金です。24時間であることと、料金に含まれることは別なので、この1軒は予約前に公式サイトで料金を確認してください。</p>
<h2>選ぶときの見方</h2>
<ul class="check">
<li>「24時間」は施設ごとに確認元が異なります。この記事の10軒は公式サイト・公式FAQ・公式発表のいずれかで24時間利用可を確認したものだけです。掲載全265軒のうち、時間の明記がない宿はここには入れていません。</li>
<li>水風呂まで24時間の相方として揃うかは宿ごとに違います。MIRATIOは4号棟のみ、Grappaは別料金、という条件は各施設ページにそのまま書いています。</li>
<li>深夜の利用は、音と光のマナーがそのまま自分に返ってきます。一棟貸し・ヴィラ型が多いのは、時間を気にしないことと、誰にも会わないことが同じ宿で重なるからです。</li>
</ul>
<p>二人で入れる宿は<a href="couples-sauna-rooms.html">カップル・夫婦向け特集</a>、水風呂の温度で選びたい人は<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>へ。全施設の絞り込みは<a href="../search/">宿を探す</a>からどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    # 2026-12-09 修正: 特定記事カードへのアンカー依存は、その記事が一覧から
    # 外れると挿入が失敗し、トップにカードが出ないままになる（実際に欠落した）。
    # 特集セクションの先頭カードへ挿入する方式へ変更し、件数も同期する。
    import re as _re
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">時間を気にせず入れる宿 — 24時間使える客室サウナ10軒</a></h3><p>特集。利用時間が公式に24時間と確認できた10軒だけを集めました。深夜の一汗も、チェックアウト前の朝の熱も、自分のタイミングで入れる宿です。</p></div>\n'
    sec=s.find('特集（'); i=s.find('<div class="card rv">', sec)
    assert i>=0, 'feature section card not found'
    s=s[:i]+card+s[i:]
    m=_re.search(r'特集（(\d+)本）', s); assert m
    s=s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
