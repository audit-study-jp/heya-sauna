#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='full-trio-sauna-rooms'
TITLE='熱・水・休が全部そろうサウナ付きの宿17軒｜ロウリュ・水風呂・休む場所まで確認できた宿'
H1='熱・水・休が全部そろうサウナ付きの宿17軒 — ロウリュも水風呂も、休む場所まで'
DESC='セルフロウリュ、水風呂、休む場所の3つすべてが対象客室で公式確認できたサウナ付きの宿17軒を紹介。チラーで水温が安定する木更津・月岡・日田・那覇・今帰仁・札幌、温泉と景色のある知床・洞爺湖・長門湯本・箱根・別府、街と山あいで部屋にそろう高山・盛岡・長野・東道後・池袋。水風呂がタイプ限定の1軒は、取り違え防止のため分けて載せています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"熱・水・休が全部そろうサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 熱・水・休が全部そろうサウナ付きの宿</p>
<h1>熱・水・休が全部そろうサウナ付きの宿17軒 — ロウリュも水風呂も、休む場所まで</h1>
<p class="meta">掲載は、対象客室で「セルフロウリュができる」「水風呂がある」「休む場所がある」の3つすべてが公式情報で確認できたサウナ付きの宿だけです（2026年12月9日時点）。掲載265軒のうち、この客室タイプで3つそろったのは17軒でした。水風呂が一部のタイプだけの1軒は、最後に分けて載せました。</p>
<p class="lead">熱い部屋で自分のタイミングで水をかけ、蒸気が落ちたら冷たい水へ沈み、濡れた体のまま椅子に倒れ込む。熱・水・休の流れが、大浴場へ移動せずに一巡する宿を集めました。</p>
<h2>❄️ チラーで水の冷たさが安定する6軒</h2>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉・木更津）は全10室に最大110℃の客室サウナがあり、アロマ水は約20種から選べる。水風呂はチラー付きで10℃以下まで設定でき、休む場所はバルコニーだ。熱の上限と水の下限を両方とも自分で決められる作りで、3つの要素の数字が一番はっきり出ている宿である。</p>
<p><a href="../hotel/kahou-tsukioka.html">新潟月岡温泉 白玉の湯 華鳳</a>（新潟・月岡温泉）のサウナ水風呂付和ベッドルームは約63㎡で、ドライサウナは定員3名、セルフロウリュもできる。水風呂はチラー完備で約16℃を常時維持し、休む場所は展望露天風呂と外気浴スペース。冷たさが日によってぶれないから、温泉地の夜でも同じ落差を繰り返せる。</p>
<p><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita</a>（大分・日田）は全8室がサウナスイートで、Harvia製サウナに地元のかぼすアロマでロウリュができる。水風呂はチラーで16.5℃、休む場所はサンルームだ。温泉地の旅館の8室すべてがこの組み立てでそろっている点が珍しく、部屋を選ぶ段階で外れがない。</p>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>（沖縄・那覇）のサウナ付プレミアツインは最上階の1室だけで、HARVIA製ストーブは約80℃で調整でき、セルフロウリュもできる。冷ましは専用バスタブにチラー設備の冷水口から出す16.5℃の水で、槽ではなくバスタブ方式だ。熱のあとはドライエリアのととのいチェアへ数歩で沈める。最上階の窓の外に那覇の夜景を置いて、冷たい水から上がった体を椅子に預ける時間が、この1室だけの静けさだ。</p>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（沖縄・今帰仁）は1日1組の平屋ヴィラで、室内サウナはHARVIAの電気式、収容3〜4名、セルフロウリュもできる。水風呂はチラー（saunature）付きで収容1名、利用後はチェックアウトまでに水を抜くルールがある。サウナからプールへ続く動線も公式の設計で、外のチェアで休むまでが一続きになっている。</p>
<p><a href="../hotel/dansetsu-sapporo.html">暖雪 札幌</a>（北海道・札幌）はフィンランド式の客室サウナでセルフロウリュができ、チラー付き水風呂と室内のととのいスペースがあるのはサウナ付きスイート（63㎡）の方だ。サウナ付きプレミアツイン（39㎡・12室）は水風呂の明記が公式で確認できていない。雪の街で外に出ずに一巡させたいなら、予約はスイートで押さえたい。</p>
<h2>🌊 温泉と景色のある場所で、外へ出て休む5軒</h2>
<p><a href="../hotel/kitakobushi-shiretoko.html">北こぶし知床 ホテル＆リゾート</a>（北海道・知床）のオホーツク倶楽部サウナ付スパスイートは100㎡・定員4名で、セルフロウリュ式サウナと専用の水風呂を備える。休む場所はテラスのととのいスペースで、目の前はオホーツク海、冬は流氷だ。テラスには温泉露天風呂もあり、冷ました体を湯で温め直す往復まで同じテラスで済む。</p>
<p><a href="../hotel/toya-manseikaku.html">洞爺湖万世閣</a>（北海道・洞爺湖温泉）の特別室サウナ付客室レイクビューは90㎡・西館7階で、展望サウナは90℃まで調節でき、セルフロウリュもできる。水風呂はテラスにあり、洞爺湖の水をかけ流しで使う。湖を見ながら熱くなり、湖の水で冷まし、同じテラスで休む——材料が全部その土地のものだ。</p>
<p><a href="../hotel/otanisanso.html">大谷山荘</a>（山口・長門湯本温泉）のスイートは約120㎡・定員2〜4名の2室で、ロウリュウサウナはセルフロウリュ可、水風呂も備わる。休む場所はテラスだ。老舗旅館の広いスイートで、熱と水と休みを誰にも急かされずに回せる。湯本の温泉街の静けさが、そのまま外気浴の背景になる。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮「しおん」</a>（神奈川・箱根仙石原）は2026年10月に新設された1室限定の客室で、スカイテラスに客室サウナと専用の水風呂を置く。水風呂は公式発表で「キリッと冷えた」と表現される冷たさだ。休む場所はテラスのサンラウンジャーで、仙石原の空の下で横になれる。1室だけなので、取れた日がそのまま記念日になる。</p>
<p><a href="../hotel/annex-umine.html">別館うみね</a>（大分・別府鉄輪温泉）は全23棟が完全独立型ヴィラで、サウナは最高70℃前後の低温型、セルフロウリュもできる。水風呂は全棟にあり、休む場所はウッドデッキとプライベートガーデン。源泉かけ流しの温泉も棟に付く。熱さは控えめでも、湯の町・鉄輪で「熱・水・湯・休」が棟の中で全部そろう。</p>
<h2>🏨 街と山あいで、部屋の内側にそろう5軒</h2>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜・高山）のサウナスイートは1日1組限定・83㎡で、フィンランド式とモリス式を組み合わせたハイブリッドサウナにケルケスストーンを使い、セルフロウリュもできる。水風呂は深めでバイブラ機能付き、休む場所はバルコニーだ。高山駅から徒歩約3分で、観光の拠点にしながら夜は部屋で一巡できる。</p>
<p><a href="../hotel/hotel-mazarium.html">HOTEL MAZARIUM</a>（岩手・盛岡）のサウナツインは客室25㎡にテラス16㎡が付き、フィンランド式サウナでセルフロウリュができる。水風呂も備わり、休む場所は吹き抜けのプライベート外気浴テラスだ。部屋より先にテラスの広さが印象に残る作りで、盛岡バスセンター直結という街なか立地との落差が大きい。</p>
<p><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>（長野・長野市）のスイート／ジュニアスイートはHARVIA製の客室サウナでセルフロウリュができ、水風呂と外気浴デッキを備える。利用は24時間可と公式に出ている。夜中に目が覚めて、もう1セット入ってから眠り直す——時間を気にしない使い方が、この宿では仕様として保証されている。</p>
<p><a href="../hotel/soratomori.html">東道後のそらともり</a>（愛媛・松山）のサウナスイート「ARCH」「MERI」はアロマ水と音響のあるサウナに水風呂と外気浴チェアがそろい、全室に温泉露天風呂も付く。もう一方のスーペリアサウナはセルフロウリュ可でも冷ましは冷水シャワーで、水風呂があるのはスイート側だけだ。3つそろう形で予約したいなら、部屋名はARCHかMERIで選んでほしい。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は全32室がドライサウナ（檜造り）かミストサウナのどちらか付きで、ドライ側はセルフロウリュができる。冷ましは大型バスの冷水浴で、氷の提供もある。休む場所は客室内で、サウナハットとポンチョの貸し出しまで付く。池袋駅から徒歩2分、終電間際にチェックインしても部屋の中で一巡が完結する。ネオンの雑踏をドアの外に置いて、檜の熱と冷水のバスのあいだを往復する夜が作れる。</p>
<h2>📌 水風呂がタイプ限定のため、分けて載せる1軒</h2>
<p><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a>（神奈川・湯河原）はドライサウナ（80〜90℃）の客室とロウリュサウナ（70〜80℃）の客室があり、バルコニーで休める点は共通です。ただし水風呂があるのは東雲だけで、藤村にはなく、漱石は内風呂で代用する形です。熱と休みはそろっても、水は部屋を選ぶ宿なので、本編の17軒には数えずここに置きます。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>3つそろうのは「対象客室・タイプ」での話です。暖雪札幌はスイート、そらともりはARCH／MERI、白雲荘は東雲——同じ宿でもタイプで水風呂の有無が変わります。予約画面でタイプ名まで確認してください。</li>
<li>ロウリュだけ先に選びたい人は<a href="self-loyly-sauna-rooms.html">セルフロウリュができるサウナ付きの宿</a>、水の冷たさの数字で選びたい人は<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かるサウナ付きの宿</a>も見てください。</li>
<li>水風呂の代わりにプールやシャワーで冷ます形の宿は<a href="no-cold-bath-sauna-rooms.html">専用の水風呂がないサウナ付きの宿</a>にまとめています。形の違いを知ったうえで選ぶと外れが減ります。</li>
<li>今帰仁の水風呂は利用後に水を抜くルールがあります。連泊時は翌日の準備も含めて宿の案内を確認してください。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。セルフロウリュ・水風呂・休む場所の3つすべてが対象客室で公式に確認できた17軒だけを集めました。チラーで水温が安定する木更津・月岡・日田など6軒、温泉と景色のある知床・洞爺湖など5軒、街と山あいの5軒。水風呂がタイプ限定の1軒は分けて載せています。</p></div>\n'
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
