#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='indoor-rest-sauna-rooms'
TITLE='外に出ずにととのうサウナ付きの宿12軒｜休み場所が室内の宿'
H1='外に出ずにととのうサウナ付きの宿12軒 — 休み場所は、部屋の中'
DESC='サウナのあとの休み場所が室内にあることが公式情報で確認できたサウナ付きの宿12軒を紹介。室内にインフィニティチェアを置く仙台・熱海・郡上、部屋の中で熱と水と休みが完結する那覇・札幌・池袋・高知・弥富・新宿、室内で休める貸切・棟型の札幌・下関・舞子。休憩椅子はあるけれど休む場所が屋外か室内か確認中の2軒は、取り違え防止のため分けて載せています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"外に出ずにととのうサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 外に出ずにととのうサウナ付きの宿</p>
<h1>外に出ずにととのうサウナ付きの宿12軒 — 休み場所は、部屋の中</h1>
<p class="meta">掲載は、サウナのあとの休み場所が室内にあることが公式情報で確認できたサウナ付きの宿だけです（2026年12月9日時点）。掲載265軒のうち、室内で休めると確認できたのは12軒。外の空気で冷ます外気浴とは逆の形で、寒い夜や雨の日でも休み方の質が天候に左右されません。休憩椅子はあるけれど、休む場所が室内か屋外か公式で確認できなかった2軒は、最後に分けて載せました。</p>
<p class="lead">水風呂から上がって、濡れたままテラスへ出る代わりに、部屋の椅子へそのまま倒れ込む。窓の外は冷えていても、体は冷えすぎない。熱い部屋、水、椅子——その3つがドア1枚の内側でつながる宿を集めました。</p>
<h2>🪑 室内にインフィニティチェアがある3軒</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）のSaunaルームは、全室にチラー付き水風呂（常時12℃）があり、休み場所は室内のインフィニティチェアだ。サウナ室内からテレビが見える作りで、晩翠と花京院には湯船も別に付く。12℃の水から上がって、温かい部屋の椅子に沈む落差が、この部屋のいちばんの贅沢だろう。仙台駅から徒歩約8分という立地も含め、冬の出張帰りに寄せたい1軒である。</p>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>（静岡・熱海）のサウナ・温泉付ジュニアスイートは、客室サウナが90℃まで上がり、休み場所は室内のインフィニティチェア。熱海の夜景を眺めるテラス型とは逆で、熱と水と休みを部屋の内側で閉じる設計だ。冷たい外気に当たらずに心拍が落ちていく感覚は、眠る前の最後の1セットに向いている。</p>
<p><a href="../hotel/higenos-gujo.html">一棟貸し sauna &amp; villa Higenos</a>（岐阜・郡上）は1日1組の一棟貸しで、サウナはHARVIA CILINDRO 6、水風呂は川の水を引いた天然の槽。休み場所は室内のインフィニティチェアである。川の水で芯まで冷やしてから、暖かい室内の椅子へ戻る。この「冷たい水→温かい椅子」の往復が、山の宿らしい組み立てになっている。</p>
<h2>🏨 部屋の中で熱と水と休みが完結する6軒</h2>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>（沖縄・那覇）のサウナ付プレミアツインは最上階の1室だけで、HARVIA製ストーブは約80℃で調整可、水は専用バスタブにチラー設備の冷水口（16.5℃）から出す方式。休み場所は室内のととのいスペースだ。最上階の部屋で、湯気の残るバスルームから数歩で椅子に沈める。槽ではなくバスタブで冷やす割り切りと、部屋を出ない動線がセットになっている。</p>
<p><a href="../hotel/dansetsu-sapporo.html">暖雪 札幌</a>（北海道・札幌）のサウナ付きスイートにはチラー付き水風呂があり、休み場所は室内のととのいスペース。外は雪でも、休む場所の温度は一定だ。フィンランド式の客室サウナでセルフロウリュもできて、札幌の冬に「外に出ない」ことがそのまま価値になる宿と言える。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は全32室がドライサウナ（檜造り）かミストサウナのどちらか付きで、冷ましは大型バスの冷水浴、氷の提供もある。休み場所は室内のととのいスペース。池袋駅から徒歩2分で、終電間際に入って、冷水のバスから上がったら部屋の中で静かに落ち着ける。ネオンの明るさと部屋の静けさの落差が大きい。どちらのサウナになるかは客室タイプで決まる点だけ、予約時に押さえておきたい。</p>
<p><a href="../hotel/hotel-nansui.html">hotel nansui</a>（高知・高知市）のPremium Sauna Suiteは全33室中1室だけの客室で、バスルームにサウナとリラックススペースが入る。水風呂の明記は公式で確認できていない。熱のあとに移動する距離がいちばん短い部類の宿で、バスルームの中で滞在の山場が完結してしまう。</p>
<p><a href="../hotel/hotel-nuqu.html">HOTEL NUQU</a>（愛知・弥富）のサウナスイートはバレルサウナに「ととのいシャワー」が付き、休み場所は室内のリクライニングチェア。独立した水風呂槽の明記はない代わりに、シャワーで一気に冷まして、そのまま椅子へ倒れる流れが公式の組み立てだ。槽がないことを欠点とせず、速さで選ぶ形である。</p>
<p><a href="../hotel/villa-fontaine-shinjuku.html">ヴィラフォンテーヌ東京新宿 サウナルーム</a>（東京・新宿）は31㎡・最大3名の客室にドライサウナが入り、セルフロウリュも可。休み場所は室内のととのいスペースで、水風呂は公式で明記を確認できていない。歌舞伎町の真ん中で、部屋のドアを閉めたら熱と静けさだけが残る。その落差を買う宿だ。</p>
<h2>🔑 室内で休める貸切・棟型の3軒</h2>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（北海道・札幌）のサウナ付きスイートは70㎡・68㎡の広さがあり、深さ90cmの水風呂と冷水シャワー、ボタン式のロウリュを備える。休み場所は室内のととのいスペースだ。4〜6名で入れる広さで、誰かが外に出る必要がないから、グループでも休むペースが崩れない。</p>
<p><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（山口・下関）は全10棟のうち3棟にプライベートバレルサウナが付くグランピングで、休み場所は室内のととのいスペース。ドームの中で休む形はテント型の外気浴とは別物で、風や虫を気にせず横になれる。夜の冷え込みが強い日ほど、この内側の休み場所がありがたい。</p>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>（兵庫・神戸）の新館SPAタワーのプライベートサウナ設置客室は、ハルビア社製ストーブとチラー付きの水を用意し、休み場所は室内のととのいスペース。明石海峡を望む立地でありながら、休む場面はあえて内側に寄せている。景色は窓から、休みは椅子で、と役割を分けた客室だ。</p>
<h2>📌 休憩椅子はあるけれど、場所が確認中の2軒</h2>
<p><a href="../hotel/hotel-mei-fukuoka.html">Hotel Mei</a>（福岡・福岡市）の客室タイプ「SAUNA」（26.56㎡・2名）には休憩椅子がある一方、休む場所が室内か屋外かは公式で確認中。水風呂はある。水のあとにどこで休むかを予約前に宿へ聞けば、この特集の12軒と同じ使い方ができるかどうかが分かる。</p>
<p><a href="../hotel/oarai-park-hotel.html">大洗パークホテル</a>（茨城・大洗）のサウナ付きスイート（77㎡／68㎡）も休憩椅子ありで、休む場所の屋内外は確認中だ。新スイートには水風呂があると運営発表に出ている。海のそばの宿なので、外で休めるならそれも悪くない——確認が取れるまでは、本編に数えずここに置いておく。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>「室内で休める」は天候に左右されない反面、外の空気で一気に冷ます感覚はありません。外気浴が主目的の日は、<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できるサウナ付きの宿</a>の方が合います。</li>
<li>水風呂の形は宿ごとに違います。那覇はバスタブ冷水方式、弥富はシャワー、高知と新宿は水風呂の明記が確認中です。冷たさの数字で選びたい人は<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かるサウナ付きの宿</a>も見てください。</li>
<li>hisoca池袋は、ドライかミストかは客室タイプで決まります。予約画面でタイプ名まで確認してください。</li>
<li>分離掲載の2軒は、休む場所の屋内外が公式確認できれば本編へ移します。先に泊まる場合は、予約時に「水風呂のあと室内で休めますか」と聞くのが確実です。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。サウナのあとの休み場所が室内にあることが公式に確認できた12軒だけを集めました。室内インフィニティチェアの仙台・熱海・郡上、部屋の中で熱と水と休みが完結する那覇・札幌・池袋など。休憩椅子はあるが場所が確認中の2軒は分けて載せています。</p></div>\n'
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
