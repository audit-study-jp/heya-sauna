#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='hot-100-sauna-rooms'
TITLE='100℃に届くサウナ付きの宿9軒｜最高温度が公式に出ている宿'
H1='100℃に届くサウナ付きの宿9軒 — 熱の上限が数字で分かる宿'
DESC='対象客室のサウナの最高温度が100℃以上と公式情報で確認できたサウナ付きの宿9軒を紹介。最高110℃まで設定できるさいたま新都心・西麻布・木更津、100℃を超える糸島の貸切ヴィラと奥多摩の薪ストーブ、100℃に届く仙台・新横浜・富良野・庵治。110℃の数字が屋外サウナ側の1軒は、取り違え防止のため分けて載せています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"100℃に届くサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 100℃に届くサウナ付きの宿</p>
<h1>100℃に届くサウナ付きの宿9軒 — 熱の上限が数字で分かる宿</h1>
<p class="meta">掲載は、対象客室のサウナの最高温度が100℃以上と公式情報で確認できたサウナ付きの宿だけです（2026年12月9日時点）。掲載265軒のうち、温度の上限まで公式に出ている宿は多くありません。その中でも100℃に届くのは9軒でした。110℃の数字が客室ではなく屋外サウナ側の1軒は、最後に分けて載せました。</p>
<p class="lead">温度計の針が100℃を指す部屋に入る。扉を閉めた瞬間に汗の出方が変わり、ロウリュの蒸気が肌に当たる圧も一段強い。熱さで選びたい人のために、上限の数字が公式に確認できる宿だけを集めました。</p>
<h2>🔥 最高110℃まで上がる3軒</h2>
<p><a href="../hotel/mark-grand-hotel.html">THE MARK GRAND HOTEL</a>（埼玉・さいたま新都心）の客室タイプ「PRIVATE SAUNA」は57㎡・定員4名で、サウナは最高110℃まで設定できる。冷ましは氷で温度を調整できるアイスバスだ。駅前のホテルの一室で、熱の上限も水の冷たさも自分で決められる。仕事帰りにチェックインして、110℃の部屋と氷のバスを往復する夜が作れる。</p>
<p><a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布</a>（東京・西麻布）は全11室に最高110℃のドライサウナがあり、アロマ水のセルフロウリュもできる。水風呂と外気浴まで部屋の中で一巡する作りだ。西麻布の交差点から少し入った静かな場所で、扉の向こうだけ温度が跳ね上がる。その落差が、この宿の泊まる理由になっている。</p>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉・木更津）は全10室に最大110℃のサウナが入り、アロマ水は約20種から選べる。全室にチラー付き水風呂があり、10℃以下まで設定できるのが強い。熱の上限110℃と水の下限10℃以下——両極の数字が公式にそろう宿は、掲載265軒でもここだけだと言っていい。</p>
<h2>🌋 100℃を超える2軒</h2>
<p><a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>（福岡・糸島）は1〜6名の貸切ヴィラで、スクエア型サウナは100℃を超え、セルフロウリュもできる。冷ましは特注のアイスバス。犬と泊まれる宿でここまで熱の仕様が表に出ている例は珍しく、100℃超の熱と氷のバスのあいだを、犬の様子を見ながら自分のペースで往復できる。</p>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>（東京・奥多摩）は最大6名の古民家一棟貸しで、薪ストーブサウナが100℃を超える。水風呂は湧水で水深80cm、外気浴はウッドデッキだ。薪の熱は電気と違って揺らぎがあり、炎の音を聞きながら汗をかいて、山の湧水に沈む。同じ東京都内とは思えない温度と水の組み合わせである。</p>
<h2>♨️ 100℃に届く4軒</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）のSaunaツイン〜晩翠〜は、温度ダイヤルで80／90／100℃に調整できる。全Saunaルームにチラー付き水風呂（常時12℃）があり、晩翠には湯船も別に付く。100℃に上げてから12℃の水へ——88℃の落差を駅から徒歩約8分の部屋で作れるのが、この部屋の分かりやすい強さだ。</p>
<p><a href="../hotel/platanus-shinyokohama.html">プラタナス新横浜</a>（神奈川・新横浜）のプライベートサウナ付き客室は14室あり、サウナは約70〜100℃。チェックイン時にサウナアロマを選べて、水風呂は約17〜18℃で氷の温度調整もできる。新幹線の駅に近い立地で、移動の合間に100℃の部屋へ滑り込める。熱の上限と駅からの近さが両立する宿だ。</p>
<p><a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a>（北海道・富良野）は、客室名に「（サウナ付）」と明記されたEタイプのプライベートサウナが最大100℃で、セルフロウリュもできる。ただし水風呂があるのはAタイプで、サウナと水風呂は同じタイプにそろわない。窓の外は雪、部屋の中は100℃の熱——その落差を味わうのがEタイプで、水とセットで考えたい人はタイプ選びを間違えないようにしたい。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・高松市庵治）は1日1組の棟貸しヴィラで、屋外プライベートサウナの適温は80〜100℃とホストが案内している。水着着用で、冷まし先は専用の水風呂ではなく水深約1mのL字型プールだ。瀬戸内の波の音を聞きながら100℃の小屋からプールへ腰まで浸かる流れは、数字の熱さと景色が一緒になった形である。熱源とロウリュ可否は公式で未確認のため、その点は予約前に押さえておきたい。</p>
<h2>📌 110℃の数字が屋外サウナ側の1軒</h2>
<p><a href="../hotel/fuji-seiran.html">富士青藍</a>（静岡・沼津市戸田）の110℃まで調整可能な11kWストーブは、客室サウナではなく前面ガラス仕様の屋外サウナ側の仕様です。客室サウナ自体はセルフロウリュ可と運営発表で確認できていますが、温度の上限は公式に出ていません。屋外サウナの熱さ自体はこの宿の魅力のひとつですが、この特集の数え方では本編に入れず、ここに分けて置きます。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>「最高110℃」「最大100℃」は上限の設定値です。常時その温度で運用されるとは限らないため、熱さが目的の日は事前に宿へ確認してください。</li>
<li>90℃以上で足りるなら選択肢は広がります。<a href="hot-sauna-rooms.html">90℃に届くサウナ付きの宿</a>もあわせて見てください。</li>
<li>熱い部屋のあとの水は宿ごとに違います。水の冷たさで選びたい人は<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かるサウナ付きの宿</a>、チラーで一定に冷やす宿は<a href="chiller-cold-bath-rooms.html">チラー付きの客室サウナ特集</a>が向いています。</li>
<li>富良野はサウナ付がEタイプ、水風呂がAタイプと分かれます。予約画面でタイプ名まで確認してください。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。対象客室のサウナの最高温度が100℃以上と公式に確認できた9軒だけを集めました。最高110℃のさいたま新都心・西麻布・木更津、100℃を超える糸島と奥多摩など。110℃が屋外サウナ側の1軒は分けて載せています。</p></div>\n'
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
