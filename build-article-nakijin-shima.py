#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""今帰仁村・志摩市のエリア深掘り記事2本を追加 (市クラスタ残件)"""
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
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(head+HEADER+main+FOOTER)
    print('wrote article',slug)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

BODY1="""<p class="meta">沖縄県国頭郡今帰仁村でサウナ付きの宿は2軒です（2026年12月9日時点）。どちらも一棟貸しのヴィラですが、熱の作り方が対照的です。村の中心部に近い崎山の1日1組ヴィラは、チラー付きの水風呂まで数字でそろえた室内サウナ。古宇利島のヴィラは、洞窟のようなサウナの奥に水風呂を置く形です。</p>
<p class="lead">夕方、崎山のヴィラに着く。無人チェックインで鍵を開け、まずサウナ室のスイッチを入れる。HARVIAのストーブが温まる間に荷物をほどき、チラーで冷えた水を確かめる。外のチェアに座れば、目の前は今帰仁の緑だ。誰の時間にも合わせず、熱と水と風を自分の順番で回せるのが、この村の1軒目の強さになる。</p>
<h2>チラー付き水風呂までそろう1日1組 — COCO VILLA 沖縄今帰仁</h2>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（今帰仁村字崎山450-13、美ら海水族館まで車で約15分）は、1棟貸しヴィラ全体が対象の1日1組の宿だ。室内サウナは造作で、熱源は電気式、ストーブはHARVIA、収容は3〜4名と公式のスペック表に出ている。水風呂にはチラー（saunature）が付き、収容は1名。ロウリュもできて、ととのい用チェアと外気浴スペースがある。定員は最大12名まで受けられる大きさで、料金は公式に静かな表示がないため未確認として扱う。熱・水・休の3点が全部そろっている点では、今帰仁村でいちばん読みやすい1軒だ。</p>
<h2>洞窟サウナの奥に水風呂 — One Suite THE GRAND（古宇利島）</h2>
<p><a href="../hotel/onesuite-the-grand.html">One Suite THE GRAND プールヴィラスイート</a>（今帰仁村古宇利2451）は、古宇利島の独立型ヴィラで全4室。サウナは洞窟サウナと呼ばれるフィンランド式で、水風呂はその奥にあり、ロウリュもできる。外にはプライベートのインフィニティプールがあるが、外気浴専用スペースの公式明記はないため、休む場所はプールサイドが中心になると読んでほしい。定員は3名。料金は開業記念プランの1室1泊149,300円〜が運営発表に出ているが、これは発表時点の参考表示で、現在の料金は予約画面で確かめる前提になる。</p>
<h2>今帰仁村で選ぶときの注意</h2>
<ul class="check">
<li>2軒とも一棟貸し・ヴィラ型です。「客室」ではなく棟・ヴィラ全体が対象なので、予約画面ではタイプ名を確かめてください。</li>
<li>水の冷たさで選ぶならCOCO VILLAです。チラー付きで温度を保てる形が公式に確認できています。THE GRANDの水風呂は洞窟サウナの奥という置き方が個性で、温度の数字は出ていません。</li>
<li>THE GRANDの149,300円〜は開業記念プランの発表価格です。通常料金として比べないでください。</li>
</ul>"""
make('nakijin-village-sauna-rooms','今帰仁村のサウナ付きの宿2軒｜チラー付き水風呂の1日1組と、古宇利島の洞窟サウナ','今帰仁村のサウナ付きの宿2軒 — チラーの水と、洞窟の熱','沖縄県今帰仁村でサウナ付きの宿は2軒だけ。崎山の1日1組ヴィラCOCO VILLA沖縄今帰仁はHARVIAの室内サウナにチラー付き水風呂とロウリュがそろい、古宇利島のOne Suite THE GRANDは洞窟サウナの奥に水風呂があります。水の冷やし方と料金表示の注意点まで比べました。','今帰仁村のサウナ付きの宿',BODY1)

BODY2="""<p class="meta">三重県志摩市でサウナ付きの宿は2軒です（2026年12月9日時点）。伊勢志摩国立公園内の片田にある2棟のヴィラと、市内の棟専用サウナを持つヴィラ。どちらも棟単位の宿で、水の扱いがはっきり分かれます。なお、福岡県糸島市の「志摩」は別の地名で、この記事には含めていません。</p>
<p class="lead">夕方、片田の海に近い2棟のうちの1棟に入る。電気式ストーブに火を入れ、コールドバスの冷たさを手で確かめる。MIHARASHIなら16℃という数字が公式に出ている。熱くなったらウッドデッキへ出て、海からの風を受ける。志摩の1軒目は、熱と水と風の数字と場所が、最初から読み切れる宿だ。</p>
<h2>チラー付きコールドバス16℃ — COVA KAKUDA</h2>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（志摩市志摩町片田1397-14、伊勢志摩国立公園内）は、HAMAAGE（106㎡）とMIHARASHI（85㎡）の2棟からなる宿で、定員は4名。客室プライベートサウナは電気式ストーブで、ロウリュもできる。水風呂はチラー付きのコールドバスで、MIHARASHIは16℃と公式ニュースレターに出ている。外気浴は、HAMAAGEが海に面したウッドデッキ、MIHARASHIにもデッキ側の場所がある。2棟で水の温度の出方が違うため、冷たさにこだわるならMIHARASHIを選ぶ理由がはっきりしている。</p>
<h2>棟専用サウナとプールの冷まし方 — Others アザーズ伊勢志摩</h2>
<p><a href="../hotel/others-iseshima.html">Others アザーズ伊勢志摩</a>（三重県志摩市）は、ヴィラ棟に棟専用のプライベートサウナを持つ宿で、定員は10名まで。水風呂については独立した槽の公式明記がなく、冷まし方はプールが中心になる。ロウリュと外気浴は公式で明記を確認できていない。COVAのような数字のそろい方ではない代わりに、10名までの大きさで棟ごと使える点がこの宿の持ち味だ。水風呂の有無を予約の決め手にする場合は、事前に宿へ確認してほしい。</p>
<h2>志摩市で選ぶときの注意</h2>
<ul class="check">
<li>2軒とも棟単位の宿です。予約画面では棟のタイプ名（HAMAAGE／MIHARASHI等）を確かめてください。</li>
<li>水風呂の確かさで選ぶならCOVA KAKUDAです。チラー付きで、MIHARASHIは16℃の数字まで出ています。Othersはプールで冷ます形で、水風呂の独立槽は未確認です。</li>
<li>「志摩」は福岡県糸島市にもある地名です。糸島のサウナ付きの宿は<a href="itoshima-sauna-rooms.html">糸島の特集</a>で扱っています。</li>
</ul>"""
make('shima-city-sauna-rooms','志摩市のサウナ付きの宿2軒｜16℃のコールドバスと、プールで冷ます棟','志摩市のサウナ付きの宿2軒 — 16℃の水と、プールの冷まし方','三重県志摩市でサウナ付きの宿は2軒だけ。伊勢志摩国立公園内のCOVA KAKUDAはチラー付きコールドバス（MIHARASHIは16℃）とロウリュがそろい、Othersアザーズ伊勢志摩は定員10名の棟専用サウナで冷まし方はプールが中心です。福岡県糸島市の志摩とは別である点も明記しました。','志摩市のサウナ付きの宿',BODY2)

# top index cards
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 ('nakijin-village-sauna-rooms','今帰仁村のサウナ付きの宿2軒 — チラーの水と、洞窟の熱','エリア深掘り。沖縄県今帰仁村の2軒だけを比べました。崎山の1日1組ヴィラはHARVIAの室内サウナにチラー付き水風呂、古宇利島のヴィラは洞窟サウナの奥に水風呂。冷まし方の違いで選ぶ記事です。'),
 ('shima-city-sauna-rooms','志摩市のサウナ付きの宿2軒 — 16℃の水と、プールの冷まし方','エリア深掘り。三重県志摩市の2軒だけを比べました。COVA KAKUDAはチラー付きコールドバス16℃、Others伊勢志摩は定員10名の棟専用サウナ。糸島の志摩とは別という注意も書いています。'),
]
for slug,h,desc in cards:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h}</a></h3><p>{desc}</p></div>\n'
        sec=s.find('エリア深掘り（'); assert sec>=0
        i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]
        s=bump(s, r'エリア深掘り（(\d+)本）', 1)
        print('top card added',slug)
io.open(p,'w',encoding='utf-8').write(s)
print('done')
