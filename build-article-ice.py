#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='ice-cold-bath-sauna-rooms'
TITLE='氷で冷やす水風呂のあるサウナ付きの宿6軒｜氷入り・氷で温度調整'
H1='氷で冷やす水風呂のあるサウナ付きの宿6軒 — 氷入りと、氷で温度を決める水'
DESC='水風呂を氷で冷やす仕組みが公式情報で確認できたサウナ付きの宿6軒を紹介。氷入りの水風呂がある妙高の全9棟、地下200mの天然水に製氷機を合わせた霧島、氷専用冷凍庫のある新横浜、特注アイスバスの糸島など。貸切サウナ型のさいたま新都心は分けて並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"氷で冷やす水風呂のあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 氷で冷やす水風呂のあるサウナ付きの宿</p>
<h1>氷で冷やす水風呂のあるサウナ付きの宿6軒 — 氷入りと、氷で温度を決める水</h1>
<p class="meta">掲載は、水風呂を氷で冷やす仕組み（氷入り／氷で温度調整可／製氷機の氷を入れられる／氷の提供あり）が公式情報で確認できたサウナ付きの宿だけです（2026年12月8日時点）。掲載265軒の施設ページを「氷」で精査すると、言葉が出てくるのは8軒。そのうち本編は6軒で、貸切プライベートサウナ型の1軒は後半に分け、流氷の眺めの話だった1軒は数えていません。</p>
<p class="lead">熱い部屋から出て、氷の浮かぶ水に肩まで入る。表面の水が肌に触れた瞬間にゆるみ、氷がカランと鳴る音だけが残る。チラーで一定に冷やす水とは違い、氷の水風呂は入るたびに冷たさが少しずつ変わる。その日の氷の量で決まる水を集めた。</p>
<h2>🧊 氷が水風呂に入っている宿</h2>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟・妙高）は全9棟にプライベートサウナがあり、水風呂には氷が入る。セルフロウリュにはよもぎパックを使う妙高らしい仕様で、外気浴はテラスだ。棟を選んでも氷入りの水が待っている、全棟そろった作りがこの宿の分かりやすさになる。</p>
<p><a href="../hotel/kirinosato.html">霧の里</a>（鹿児島・霧島温泉郷）の特別室「天降川」「霧島川」（各65㎡）は、メトス社の客室サウナ「ジール」に、地下200mの天然水と製氷機を組み合わせた「飲める天然水風呂」が付く。汲み上げる水そのものが冷たい土地で、さらに氷で締める。外気浴の代わりは源泉かけ流しの露天風呂で、冷ました体を湯で温め直せる並びだ。</p>
<h2>🎚 自分で氷を足して、冷たさを決める宿</h2>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川・新横浜）は、プライベートサウナ付き客室14室の宿。水風呂は約17〜18℃で、氷で温度調整ができる。プレミアルームには客室内に氷専用冷凍庫まで付いているという徹底ぶりだ。サウナは約70〜100℃でセルフロウリュ可、チェックイン時にアロマを選ぶ。サウナ付きシングル11,200円〜と、街のホテルで氷まで自分で決められる宿はそう多くない。</p>
<p><a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>（福岡・糸島）は、犬と泊まれる1〜6名の貸切ヴィラ。100℃を超えるスクエア型サウナでセルフロウリュをして、特注のアイスバスへ入る流れで、アイスバスは氷で調整ができる。外気浴チェアがその先にある。66,000円〜／棟（素泊まり）。熱の強さも水の冷たさも、どちらも上限側に振った一棟だ。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は全32室にサウナがあり、水風呂は大型バスでの冷水浴で、冷水浴用の氷の提供がある。檜造りのドライサウナ（セルフロウリュ可）かミストサウナかは客室タイプで決まるため、氷とドライの両方を狙う日はタイプ名の確認が要る。池袋駅から徒歩2分、サウナハットとポンチョの貸し出しもある。</p>
<h2>🏠 製氷機のある一軒家</h2>
<p><a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a>（大阪・天王寺）は、最大16名・4LDKの一軒家を丸ごと借りる宿で、水風呂には製氷機で氷を入れられる。外気浴は浴室直結のテラス。40,000円／泊〜。大人数で泊まる日、氷の量を自分たちで決めて水を締められるのは、一軒家ならではの自由さだ。氷を入れた水に肩まで浸かると、冷たさが首筋まで一気に上がって、さっきまでの賑やかさが静かになる。なおセルフロウリュの可否は公式で確認中としている。</p>
<h2>⚠️ 貸切サウナ型の1軒と、数えなかった1軒</h2>
<p><a href="../hotel/mark-grand-hotel.html">THE MARK GRAND HOTEL</a>（埼玉・さいたま新都心）の「PRIVATE SAUNA」は57㎡・定員4名の貸切プライベートサウナで、最高110℃まで設定できるサウナと、氷で温度調整できるアイスバスが備わる。仕組みは本編と同じだが、客室に付くサウナではないため、この特集では分けて数えた。熱と水の数字だけ見れば、いちばん強い組み合わせのひとつだ。夜に110℃の部屋から出て氷のアイスバスに沈む落差は、街なかの貸切とは思えない鋭さがある。</p>
<p>北こぶし知床（北海道・斜里）の「流氷」は、冬にオホーツク海を望む眺めの話で、水風呂を冷やす仕組みではないため数えていません。氷の景色が見たい冬の旅なら、そちらはそちらで良い宿です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>氷の量と追加の可否は宿ごとに運用が違います。氷入りが標準の宿（妙高・霧島）と、自分で足す宿（新横浜・糸島・天王寺）では当日の段取りが変わるため、冷たさにこだわる日は予約時に氷の扱いを聞いておくと確実です。</li>
<li>水温の数字があるのは新横浜（約17〜18℃）だけです。他の宿は「氷入り」「氷で調整可」という仕組みの確認までで、水温そのものは公表されていません。数字で選びたい日は<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かるサウナ付きの宿</a>をあわせてどうぞ。</li>
<li>一定の冷たさを保つチラー式とは性格が違います。機械で冷やし続ける水が好みなら<a href="chiller-cold-bath-rooms.html">水風呂が冷たい宿 — チラー付きの客室サウナ</a>の方が合います。</li>
<li>hisocaはタイプでサウナの方式が変わります。ドライ＋氷の組み合わせを狙う日は、予約画面でドライサウナのタイプを選んでください。</li>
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
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。水風呂を氷で冷やす仕組みが公式に確認できた6軒だけを集めました。氷入りの妙高、天然水と製氷機の霧島、氷専用冷凍庫のある新横浜、特注アイスバスの糸島。貸切サウナ型のさいたま新都心は分けて書いています。</p></div>\n'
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
