#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='no-cold-bath-sauna-rooms'
TITLE='専用の水風呂がないサウナ付きの宿16軒｜冷まし方は湖・プール・シャワー'
H1='専用の水風呂がないサウナ付きの宿16軒 — 冷まし方は、湖とプールとシャワー'
DESC='専用の水風呂を持たず、湖・プール・ジャグジー・シャワーで体を冷ます形が公式情報で確認できたサウナ付きの宿16軒を紹介。琵琶湖を水風呂として泳ぐ高島、プールを水風呂として使う本部・北谷・鴨川、地下水シャワーだけの淡路、チラー付きシャワーの鹿児島など、水槽がない宿の冷まし方を正直に並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"専用の水風呂がないサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 専用の水風呂がないサウナ付きの宿</p>
<h1>専用の水風呂がないサウナ付きの宿16軒 — 冷まし方は、湖とプールとシャワー</h1>
<p class="meta">掲載は、専用の水風呂を持たず、別の形で体を冷ますことが公式情報で確認できたサウナ付きの宿だけです（2026年12月8日時点）。掲載265軒のうち、この形は16軒。水風呂がないことを欠点として隠さず、冷まし方そのものを選ぶ材料として並べました。水温の数字で選びたい人は対象外の特集なので、先に断っておきます。</p>
<p class="lead">熱い部屋から出て、そのままプールの水へ滑り込む。あるいは湖に泳ぎ出る。槽に肩まで浸かる冷たさとは違うけれど、体いっぱいに水を受ける感じは、専用の水風呂では味わえない。槽がない代わりに何で冷ますのか——その答えが宿ごとにまったく違う16軒です。</p>
<h2>🏊 プールで冷ます9軒</h2>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路市）は、1日1組のプールハウスにヒノキのサウナ室（HARVIAのヒーター、セルフロウリュ可）が付く宿。専用水風呂の明記は公式で確認できず、クールダウンはプールとデッキテラスの外気浴が公式案内の中心になっている。水着かサウナウェアで入る作りで、熱のあとは森側の木陰で休める。</p>
<p><a href="../hotel/lake-villa-chitose.html">LAKE villa CHITOSE</a>（滋賀・彦根）は、プライベートプールを水風呂（cold bath）として利用できると公式英語版が案内する一棟。言い換えではなく「冷たい浴び方」としてプールを位置づけている点が、この特集の中でもいちばん割り切っている。</p>
<p><a href="../hotel/lequ-okinawa-chatan.html">レクー沖縄北谷スパ＆リゾート</a>（沖縄・北谷）のゴールドスイートは、客室テラスにウェスタンレッドシダー製のバレルサウナを置くタイプ。独立した水風呂の明記はなく、プライベートプールを水風呂として使う案内だ。テラスで外気浴までつながるので、部屋の外だけで熱と水と休みが完結する。</p>
<p><a href="../hotel/villa-motobu.html">The Pool & Sauna Villa MOTOBU</a>（沖縄・本部町）は全棟にバレルサウナがあり、独立槽の明記はない代わりに、プライベートプールを水風呂として利用できると運営発表が案内している。宿の名前自体が「プール＆サウナ」で、水の主役は最初からプールの側だ。</p>
<p><a href="../hotel/scene88-awaji.html">SCENE88</a>（兵庫・淡路市）はプールサイドの専用バレルサウナが24時間いつでも使えて、セルフロウリュも可。専用水風呂ではなくプライベートプールを水風呂代わりに使う形が公式発表に出ている。夜中に熱くなったら、そのままプールへ降りられる距離感が売りになる。</p>
<p><a href="../hotel/seaside-terrace-kamogawa.html">シーサイドテラス千葉鴨川</a>（千葉・鴨川）は、ヴィラ棟2棟に国産ヒノキのバレルサウナ（約90℃・セルフロウリュ可）がある宿。水風呂の公式明記はなく、冷ます先は客室プールだ。海の近さとプールの近さが重なる立地で、水槽の冷たさより「泳いで冷ます」方に寄せた設計と言える。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松市）の屋外サウナは適温80〜100℃・水着着用で、冷まし先はL字型の屋外プール（メイン約4m×3m、水深約1m）。通年使えるけれど温水ではない、とホスト案内が正直に書いている。砂浜まで徒歩30秒の宿で、プールで足りなければ海がすぐそこにある。</p>
<p><a href="../hotel/others-iseshima.html">Others 伊勢志摩</a>（三重・志摩）は棟専用のプライベートサウナが24時間利用可で、独立槽の明記はなくプールでクールダウンする形。時間を気にせず入れる客室サウナの良さはそのままに、水だけは共用のプールへ出る作りだ。深夜に熱くなって、静まり返ったプールの水に足から入る感覚は、槽の冷たさとは別の気持ちよさがある。</p>
<p><a href="../hotel/nest-biwako.html">NEST琵琶湖</a>（滋賀）はプール直結のプライベートサウナを持つ一棟貸しで、冷まし先は屋内30℃の温水プールと案内されている。冷水ではない。急冷ではなく、熱で開いた体をぬるい水でゆっくり戻す日には、むしろこの形が合う。冷たさを求める人は選ばないでほしい、と先に書いておく。</p>
<h2>🌊 湖とジャグジーで冷ます3軒</h2>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（滋賀・高島）は、専用槽なし——琵琶湖を水風呂として泳ぐ案内が公式に出ている一棟貸しの別荘だ。サウナのあとに湖へ入る。槽の水温管理とは無縁の、その日の湖の冷たさがそのまま答えになる宿である。ロウリュの可否は公式で確認中と明記されている。</p>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>（静岡・熱海）のバレルサウナ付き客室は、専用の水風呂ではなくジャグジー付き半露天風呂を温浴とクールダウンのどちらにも使う形。半露天の湯は温泉ではないと公式が断っている。温め直しと冷ましを1つの槽で行き来できるのは、温度差を小さく刻みたい日に向く。</p>
<p><a href="../hotel/hotel-h365.html">HOTEL h365</a>（茨城・結城）は山梨県産桧100%の手作りバレルサウナがある1日2組の宿で、専用槽はなし。屋外ジャグジーを温浴のほかサウナ後の水浴にも使う。セルフロウリュは滞在中いつでも可で、熱の作り方は自由、水の受け方はジャグジーひとつに集約されている。夜、屋外のジャグジーに水を張って肩まで入ると、泡の音と冷たさが同時に来て、昼の暑さが抜けていく。</p>
<h2>🚿 シャワーで冷ます4軒</h2>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島・天文館）の客室サウナにはチラー付きのオーバーヘッドシャワーが備わる。水槽はないが、シャワーの水そのものは冷やせる。水風呂が欲しい日は、館内の貸切サウナに15℃・深さ90cmの水風呂があるため、部屋でシャワーか館内で槽か、その日の気分で選べる。</p>
<p><a href="../hotel/hotel-nuqu.html">HOTEL NUQU</a>（愛知・弥富）のサウナスイートはバレルサウナに「ととのいシャワー」が付く構成で、独立槽の公式明記はない。冷ましのあとはリクライニングチェアで休む流れだ。シャワーの勢いで一気に冷ます感覚が好きな人には、槽よりむしろ速い。</p>
<p><a href="../hotel/sasasauna-awaji.html">サササウナ</a>（兵庫・淡路島）は古民家一棟・1日1組、庭に薪ストーブのサウナ小屋（最大6名・セルフロウリュ可）がある宿で、水風呂は公式明記で「なし」。冷ますのは地下水のシャワーだけだ。この潔さを欠点と見るか、薪の熱と地下水だけで組み立てる原型と見るかで、評価が分かれる。</p>
<p><a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（大阪・大阪港）は屋上の貸切テントサウナ（宿泊者限定・事前予約制）で、水風呂はなくクールダウン用のヘッドシャワーが案内されている。客室付属のサウナではない点はここで断っておく。大阪湾を望む屋上テラスでの外気浴までが、この宿の冷まし方の一部だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>プールの水温は季節で大きく変わります。真冬の屋外プールは水風呂より冷たく、真夏は冷ましきれないこともあるため、冷たさにこだわる日は宿へ水温の目安を聞いてください。</li>
<li>水温の数字で選びたい人は、この特集ではなく<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かるサウナ付きの宿</a>や<a href="chiller-cold-bath-rooms.html">チラー付きの客室サウナ</a>の方が合います。専用槽のある宿が多数派です。</li>
<li>プール・湖を使う宿は水着が必要な場合があります（庵治・KAMOMEは水着またはサウナウェア着用）。持参の要否は予約時に確認を。</li>
<li>NEST琵琶湖のプールは30℃の温水です。冷水浴のつもりで予約しないよう、ここでも重ねて書いておきます。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。専用の水風呂を持たず、湖・プール・ジャグジー・シャワーで冷ます形が公式に確認できた16軒だけを集めました。琵琶湖を水風呂として泳ぐ高島、プールを水風呂として使う本部・北谷・鴨川、地下水シャワーだけの淡路。温水プールの1軒は冷水ではないと明記しています。</p></div>\n'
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
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
