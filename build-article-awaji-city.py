#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='awaji-city-sauna-rooms'
TITLE='淡路市のサウナ付きの宿11軒｜岩屋のバレルから薪のドームまで、島の北と東で熱の形が分かれる'
DESC='兵庫県淡路市でサウナ付きが確認できた11軒を紹介。岩屋のOcean Bridgeは水風呂付きバレル、SCENE88は24時間入れるバレルでプールを水風呂代わりに、グランマーレ淡路はモルトドーム限定の薪サウナ、サササウナは水風呂なし・地下水シャワーの薪小屋、KAMOME POOL HOUSEはHARVIAでロウリュ可、ヴィラバージンバレーはオリーブのアロマロウリュ。専用水風呂が公式確認できているのはOcean Bridgeだけで、その点も先に書いています。'
H1='淡路市のサウナ付きの宿11軒 — 岩屋・東浦・郡家で、熱と冷まし方が11通り'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"淡路市のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 淡路市のサウナ付きの宿</p>
<h1>淡路市のサウナ付きの宿11軒 — 岩屋・東浦・郡家で、熱と冷まし方が11通り</h1>
<p class="meta">掲載は、兵庫県淡路市でサウナ付きが確認できた11軒だけです（2026年12月8日時点）。淡路島全体の宿は<a href="awaji-sauna-rooms.html">淡路島の特集</a>、島の真ん中は<a href="sumoto-sauna-rooms.html">洲本市の特集</a>、南側は<a href="minamiawaji-sauna-rooms.html">南あわじ市の特集</a>にあります。先に書いておくと、専用の水風呂まで公式に確認できているのは岩屋のOcean Bridgeだけで、残る10軒はプール・温泉・シャワーが冷ます側の中心です。</p>
<p class="lead">明石海峡大橋を渡って岩屋に着いた夕方、高台の棟でバレルサウナに火を入れ、汗をかいたらプールへ沈む。東浦では薪のドームが石を熱し、郡家ではヒノキの室でロウリュの蒸気が立つ。淡路市の11軒は、島の北と東に点々と散らばり、熱の作り方が1軒ずつ違う🏝️</p>
<h2>💧 水風呂までそろう岩屋のバレル — Ocean Bridge Awaji</h2>
<p><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（淡路市岩屋）は、国産ヒノキ製のバレルサウナが明石海峡大橋を望む位置にある一棟貸しだ。ジャグジー付きプール、バレルサウナ、水風呂、屋根付きBBQスペースが施設の案内に並び、淡路市の11軒の中で専用水風呂の記載があるのはここだけである。各棟の定員は2〜8名。ロウリュの可否は確認中のため、蒸気まで求めるなら後述のKAMOMEやバージンバレーと比べてほしい。</p>
<h2>🌊 深さ1.1mのプールで冷ます岩屋の2軒 — ジェイアイランド／THE BOXY AWAJI</h2>
<p><a href="../hotel/j-island-awaji.html">プライベートヴィラAWAJI ジェイアイランド</a>（淡路市岩屋）は、明石海峡大橋と瀬戸内海を望む高台の一棟貸切で、国産ヒノキのバレル型サウナがある。冷ます側は深さ1.1mの大型プール（夜間はカラーライティング）とジャグジーで、専用水風呂の明記はない。定員は2〜8名だ。</p>
<p><a href="../hotel/boxy-awaji.html">THE BOXY AWAJI</a>（淡路市釜口）は、テラスにバレルサウナを置く一棟貸しで、プールがある。ロウリュ・水風呂・外気浴はいずれも公式で明記を確認できていないため確認中としている。定員は最大8名。サウナの形だけ先に決めて、水の冷たさは予約前に施設へ確かめる前提で候補に入れてほしい。</p>
<h2>🏕️ 24時間入れるバレルと、プールを水風呂代わりに — SCENE88</h2>
<p><a href="../hotel/scene88-awaji.html">淡路プライベートヴィラ SCENE88</a>（淡路市佐野）は、プールサイドに専用バレルサウナがあり、セルフロウリュができて24時間いつでも利用できる。冷まし方は専用水風呂ではなく、プライベートプールを水風呂代わりに使う形が公式発表の案内だ。1日1組の一棟貸しで定員は2〜6名、東浦ICから車で約15分に位置する。</p>
<h2>🔥 薪の熱は2軒、ただし水の扱いが正反対 — グランマーレ淡路／サササウナ</h2>
<p><a href="../hotel/glammare-awaji.html">グランマーレ淡路</a>（淡路市釜口）は全5棟のグランピングで、サウナがあるのはモルトドーム（76㎡・4〜10名）だけだ。薪サウナ「Aurora」はストーン量210kg、正面は大きなガラス窓で、ベンチはウェスタンレッドシダーのL字型2段。目の前は瀬戸内海で、棟専用デッキとファイヤーピットがある。全棟に客室温泉風呂（単純温泉）があり、水風呂は確認中。ドームの種類でサウナの有無が変わる点は予約前に必ず見てほしい。</p>
<p><a href="../hotel/sasasauna-awaji.html">サササウナ</a>（淡路市）は、薪ストーブのサウナ小屋（最大6名）でセルフロウリュができる一棟貸切だ。水風呂はないと公式が明記していて、冷ますのは地下水シャワーだけになる。熱の濃さを取り、水の冷たさは割り切る宿で、定員は最大8名。水風呂前提の人には向かないと、先に書いておく。</p>
<h2>🌿 ロウリュが公式に確認できる2軒 — KAMOME POOL HOUSE／ヴィラバージンバレー淡路</h2>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（淡路市郡家）は、ヒノキ製のサウナ室にHARVIA社のヒーターを入れ、ロウリュを楽しめると公式が案内する1日1組の宿だ。専用水風呂の明記はなく、クールダウンはプールとデッキテラスの外気浴、森側の木陰が中心になる。利用時は水着またはサウナウェア着用で、定員は最大6名である。</p>
<p><a href="../hotel/villa-virgin-valley-awaji.html">美食とオリーブの宿 ヴィラバージンバレー淡路</a>（淡路市楠本）は、各棟に専用サウナがあり、ロウリュ用のアロマにオリーブを用意する。冷ます側はプライベートプールが案内で、専用水風呂は確認中だ。チェックインは園内のレストランで受け付け、定員は最大8名。島の特産を熱の方に使っているのは、この11軒ではここだけになる。</p>
<h2>🏠 部屋と棟で条件が変わる2軒 — Villa Mon Temps AWAJI／SANU 淡路島1st</h2>
<p><a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（淡路市楠本）は、寝室3室のうちRoom101の中だけに本格的なプライベートサウナがある1日1組の宿だ。Room101には海が見えるジェットバス、屋外には水深1.1mのプライベートプールがある。サウナは棟の全てではなく1室の設備なので、泊まる部屋の選び方がそのままサウナの有無になる。定員は2〜8名だ。</p>
<p><a href="../hotel/sanu-awajishima-1st.html">SANU 2nd Home 淡路島1st</a>（淡路市生穂）は、大阪湾を望む東向きの高台で、全室にプライベートサウナがある。熱源とロウリュの方式、水風呂は公式発表で確認できていない。Mediumには半露天風呂、Largeには海を望む室内風呂があり、テラスの広さも客室タイプで違う。神戸から車で約60分という距離は、公式発表の数字だ。</p>
<h2>⛵ 中庭のバレル、海岸の目の前 — MARINE BASE AWAJI</h2>
<p><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>（淡路市殿内）は、中庭にバレルサウナがある一棟貸しで、海岸が目の前の立地だ。ロウリュと専用水風呂は施設ページで確認できていない。チェックインは15時から18時、チェックアウトは10時30分で、スタッフ常駐はなく到着時に鍵渡しと説明を受ける形になる。定員は最大6名だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>専用の水風呂が公式に確認できているのはOcean Bridgeだけです。他の10軒はプール・温泉風呂・地下水シャワーが冷ます側で、水風呂は確認中またはなし（サササウナ）と明記しています。</li>
<li>セルフロウリュが確認できているのはSCENE88、サササウナ、KAMOME POOL HOUSE、ヴィラバージンバレー淡路の4軒です。</li>
<li>グランマーレ淡路のサウナはモルトドーム限定、Villa Mon TempsのサウナはRoom101限定です。棟と部屋の取り違えに注意してください。</li>
<li>11軒とも一棟貸し・1日1組型です。定員はSANU最大4〜6名からグランマーレのモルトドーム最大10名まで幅があります。</li>
<li>淡路島全体は<a href="awaji-sauna-rooms.html">淡路島の特集</a>、島の真ん中と南は<a href="sumoto-sauna-rooms.html">洲本市の特集</a>と<a href="minamiawaji-sauna-rooms.html">南あわじ市の特集</a>で確認してください。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>エリア深掘り。淡路市でサウナ付きが確認できた11軒だけを集めました。水風呂付きバレルのOcean Bridge、24時間バレルのSCENE88、モルトドーム限定の薪サウナのグランマーレ、HARVIAでロウリュができるKAMOME。専用水風呂が確認できているのは1軒だけという点も先に書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/sumoto-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'エリア深掘り（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="sumoto-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'エリア深掘り（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
