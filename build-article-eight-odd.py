#!/usr/bin/env python3
# -*- coding: utf-8 -*-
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
    html=head+HEADER+main+FOOTER
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote article',slug)

SLUG1='eight-person-sauna-rooms'
TITLE1='定員8名のサウナ付きの宿28軒｜8人で泊まれる棟と部屋だけ'
H1_1='定員8名のサウナ付きの宿28軒 — 8人そろって泊まれる棟と部屋'
DESC1='対象客室・棟の最大定員がちょうど8名と公式に確認できた28軒だけを集めた。水風呂とロウリュまで確認できた8軒、どちらか一方だけ読める12軒、確認中の8軒に分け、料金が出ている宿は単位と条件つきで併記した。'
BODY1="""<p class="meta">対象の客室・棟の最大定員がちょうど8名と公式に確認できた宿は、265軒のうち28軒です（2026年12月9日時点）。定員は「8名まで泊まれる」という上限の確認で、サウナ室に8名が同時に入れるという意味ではありません。水とロウリュの確認状況で分けて紹介します。</p>
<p class="lead">夕方、8人分の荷物が棟に広がる。先に熱へ入る組と夕食の支度をする組に分かれ、水で冷まして、風の当たる場所で次の組と入れ替わる。人数が多い夜ほど、熱の順番を先に決めておくと滞在が長く使えます。その受け皿になる棟と部屋だけを集めました。</p>
<h2>水風呂とロウリュまで確認できた — 8軒</h2>
<p><a href="../hotel/code-rooms-itoshima.html">CODE ROOMS ITOSHIMA</a>（福岡県糸島市）はテラスのバレルサウナでセルフロウリュ可、専用の水風呂がある。海の近くの棟で、熱と水が外の空気の中でつながる形だ。</p>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>（静岡県御殿場市）は客室サウナと貸切サウナ（90℃）があり、水風呂は15℃、セルフロウリュ可まで読める。富士山の側の高原で、数字のある水が待っている。</p>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜県高山市）はフィンランド式とモリス式のハイブリッドサウナでセルフロウリュ可、専用の水風呂がある。駅から徒歩約3分の街なかで、8名の部屋が成立する。</p>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良県奈良市）は客室のプライベートサウナでセルフロウリュ可、専用の水風呂がある。JR奈良駅から徒歩5分という立地も含めて、車なしの組にも組み立てやすい。</p>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉県木更津市）は客室サウナが最大110℃、チラー付き水風呂は10℃で、アロマのセルフロウリュ可。熱も水も数字がはっきりしている1軒である。</p>
<p><a href="../hotel/osakaya-en.html">Hotel＆Sauna 大坂屋 －縁－</a>（大阪府貝塚市）はHarviaヒーターのプライベートサウナでセルフロウリュ可、チラー付き水風呂は14℃だ。</p>
<p><a href="../hotel/sss-katsuura.html">SSS（勝浦）</a>（千葉県勝浦市）は純国産のバレルサウナ（6名用・薪ストーブ）でセルフロウリュ可、水風呂は天然水・湧水。料金は4名まで100,000円〜〔+TAX〕（公式）と出ている。サウナ室は6名用なので、8名では交代が前提になる。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡県熱海市）はHUUMの電気ストーブで室温85〜90℃、セルフロウリュ可で、サウナ室の隣に陶器製の浴槽の水風呂がある。料金は1棟1泊40,000円から（運営会社の開業発表）と出ている。</p>
<h2>水かロウリュ、どちらかだけ読める — 12軒</h2>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（滋賀県高島市）はプライベートサウナがあり、冷ましは専用槽ではなく琵琶湖そのものを使う形だ。ロウリュは確認中。料金は14,300円〜／名（税込・素泊まり／公式料金ページ、宿泊は2名〜）と出ている。</p>
<p><a href="../hotel/lequ-okinawa-chatan.html">レクー沖縄北谷スパ＆リゾート</a>（沖縄県北谷町）は客室テラスのバレルサウナで、冷ましは専用プールを水風呂として使う。ロウリュは確認中である。</p>
<p><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（兵庫県淡路市）は国産ヒノキ製のバレルサウナで専用の水風呂があり、明石海峡大橋を望む位置にある。ロウリュは確認中だ。</p>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨県韮崎市）はHarvia Cilindro 6の貸切サウナで、水風呂は約15℃まで読める。ロウリュは確認中。ぶどう畑の丘の上で、冷たい水の数字がある。</p>
<p><a href="../hotel/rakuten-villa-hakone-gora.html">Rakuten STAY VILLA 箱根強羅</a>（神奈川県箱根町）はプライベートサウナに専用の水風呂がある。ロウリュは確認中だ。対象タイプの条件は施設ページで確かめてほしい。</p>
<p><a href="../hotel/sasasauna-awaji.html">サササウナ</a>（兵庫県淡路市）は薪ストーブのサウナ小屋（最大6名）でセルフロウリュ可。専用の水風呂はなく、冷ましは冷水シャワーと明記されている。8名では熱も交代になる。</p>
<p><a href="../hotel/seaside-terrace-kamogawa.html">シーサイドテラス千葉鴨川</a>（千葉県鴨川市）は国産ヒノキのバレルサウナ（約90℃）でセルフロウリュ可、冷ましはプールだ。</p>
<p><a href="../hotel/villa-motobu.html">The Pool &amp; Sauna Villa MOTOBU</a>（沖縄県本部町）は全棟バレルサウナで、冷ましは専用プールを水風呂として使う。ロウリュは確認中である。</p>
<p><a href="../hotel/dotonbori-crystal3.html">道頓堀クリスタルホテルⅢ</a>（大阪府大阪市）はバレルサウナでセルフロウリュ可。水風呂は確認中だ。対象のスイートルームは定員1〜8名と公式に出ている。</p>
<p><a href="../hotel/star-seven-itoshima.html">Star-Seven糸島</a>（福岡県糸島市）はルーフトップのフィンランド式バレルサウナでセルフロウリュ可。水風呂は確認中である。</p>
<p><a href="../hotel/villa-makino.html">VILLA MAKINO</a>（滋賀県高島市）はフィンランド式の客室サウナでセルフロウリュ可。水風呂は確認中だ。料金はルームチャージ162,000円から／棟（運営の予約サイト表示）と出ている。</p>
<p><a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>（兵庫県淡路市）は各棟の専用サウナで、アロマのセルフロウリュ可。水風呂は確認中である。料金は22,500円〜／名（税込・4名利用時／運営予約ポータル）と出ている。</p>
<h2>水風呂・ロウリュは確認中 — 8軒</h2>
<p><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>（山梨県北杜市）は浴室のプライベートサウナ（HARVIA製ヒーター）で、サウナ室と浴槽から八ヶ岳の山並みを望む。水とロウリュはどちらも確認中だ。</p>
<p><a href="../hotel/boxy-awaji.html">THE BOXY AWAJI</a>（兵庫県淡路市）はテラスのバレルサウナ。水とロウリュは確認中である。料金は1棟1泊90,000円〜（2〜4名／税込・運営発表）と出ている。</p>
<p><a href="../hotel/hous-agal-awaji.html">HOUS_AGAL Beach Club &amp; Villa 淡路</a>（兵庫県洲本市）は棟専用サウナで、公式トップでは「サウナ・露天風呂付き」と案内されている。水とロウリュの形は確認中だ。</p>
<p><a href="../hotel/j-island-awaji.html">ジェイアイランド</a>（兵庫県淡路市）は国産ヒノキのバレル型サウナで、岩屋の高台から瀬戸内海を望む棟にある。水とロウリュは確認中である。料金は1棟1泊79,200円〜（税込／運営予約ポータル、定員2〜8名）と出ている。</p>
<p><a href="../hotel/jp-house-obusa.html">JP HOUSE obusa</a>（岡山県美作市）はヒノキ製の卵型サウナが棟専用にある。水とロウリュは確認中だ。卵の形の熱に8人が順番に入る夜は、形そのものが話題になる。</p>
<p><a href="../hotel/sakura-moana.html">桜楽 Moana</a>（青森県深浦町）は蔵サウナの一棟貸し。水とロウリュは確認中である。</p>
<p><a href="../hotel/taniike-so.html">TANIIKE SO -谷池荘-</a>（兵庫県南あわじ市）は敷地内の本格サウナが売りの棟で、形式や熱源の詳細は公式で確認できていない。水とロウリュも確認中だ。塀に囲われた敷地の中で、夜に熱へ向かう動線だけは静かに決まっている。</p>
<p><a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（兵庫県淡路市）は、サウナがあるのは寝室3室のうちRoom101だけという条件つきの棟である。夜にその1室へ集まる形になる。水とロウリュは確認中。料金は150,000円〜／棟（税込・サウナ付きRoom101のみを使う一棟貸切プラン／運営発表）と出ている。</p>
<h2>8名で泊まるときの注意</h2>
<ul class="check">
<li>定員8名は宿泊の上限です。サウナ室の同時利用人数は別で、勝浦の6名用・サササウナの最大6名のように、交代が前提になる宿があります。</li>
<li>冷まし方が湖・プール・シャワーという宿は、専用の水風呂とは仕組みが違います。水槽の冷たさが必須なら、水風呂まで確認できた8軒から選んでください。</li>
<li>もっと大きな組は<a href="ten-person-sauna-rooms.html">定員10名のサウナ付きの宿</a>、ちょうど7名は<a href="seven-person-sauna-rooms.html">定員7名のサウナ付きの部屋</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'定員8名のサウナ付きの宿',BODY1)

SLUG2='odd-capacity-sauna-rooms'
TITLE2='定員9名・11名・15名・16名のサウナ付きの宿6軒｜人数が半端な組のための棟と部屋'
H1_2='定員9名・11名・15名・16名のサウナ付きの宿6軒 — 人数が半端な組のための棟と部屋'
DESC2='最大定員が9名・11名・15名・16名という半端な数字で公式に確認できた6軒だけを集めた。蔵王のサウナ小屋付き棟、本部のプールサイドバレル、三豊の酒蔵、池田のバレル付き別邸、天王寺と奈良の一軒家を、定員ごとに分けて紹介する。'
BODY2="""<p class="meta">最大定員が9名・11名・15名・16名と公式に確認できた宿は、265軒のうち6軒です（2026年12月9日時点）。定員2〜8名・10名・12名・14名以上の特集では拾えない半端な数字の組のための受け皿として、この6軒を定員ごとに分けて紹介します。定員は宿泊の上限で、サウナ室の同時利用人数ではありません。</p>
<p class="lead">9人で集まる夜は、8名の棟では1人があふれ、10名の棟では1席が余る。その半端さにちょうど合う棟は、探すと意外に少ない。人数が決まっている組のために、半端な定員の6軒だけを抜き出しました。</p>
<h2>定員9名 — 2軒</h2>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>（宮城県蔵王町）は、棟の外にサウナ小屋がある一棟貸しだ。熱源・ロウリュ・水風呂は公式に明記がなく確認中である。料金は53,740円〜／棟（2名利用時・サウナ付きプラン・公式予約）と出ている。</p>
<p><a href="../hotel/privatepool-villa-motobu.html">プライベートプールヴィラもとぶ</a>（沖縄県本部町）はプールサイドのバレルサウナがある棟で、水風呂とロウリュは確認中だ。冷まし先としてプールがあることは施設ページで確かめられる。</p>
<h2>定員11名 — 1軒</h2>
<p><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>（香川県三豊市）は旧酒蔵の一棟貸しで、フィンランド式サウナに仕込み水100％の寝湯の水風呂、セルフロウリュ可までそろっている。料金は基本プラン29,700円／2名〜（公式）と出ている。11名までの組なら、水の出どころまで読める数少ない1軒だ。</p>
<h2>定員15名 — 1軒</h2>
<p><a href="../hotel/fushio-kaku-yuzen.html">伏尾温泉 不死王閣 別邸 悠然</a>（大阪府池田市）は専用のバレルサウナがある別邸で、セルフロウリュ可。水風呂は確認中である。15名という大きな上限に対して、熱の形は棟専用のバレル1つなので、順番の組み立てが要る。</p>
<h2>定員16名 — 2軒</h2>
<p><a href="../hotel/eni-suite-tennoji.html">eni.suite tennoji</a>（大阪府大阪市・天王寺）はプライベートサウナのある一軒家で、冷ましはアイスバス（氷で調整可）と出ている。ロウリュは確認中だ。料金は40,000円／泊〜（公式）と表示されている。</p>
<p><a href="../hotel/konjakuso-nara.html">今昔荘 奈良 ならまち －蒸風呂邸－</a>（奈良県奈良市）は完全貸切の個室サウナに専用の水風呂がある。ロウリュは確認中である。ならまちの街なかで16名が泊まれる形は、この一覧でも街側の受け皿だ。</p>
<h2>半端な人数で探すときの注意</h2>
<ul class="check">
<li>定員は宿泊の上限です。サウナ室や水風呂の同時利用人数は別に決まっているため、大人数では交代を前提に組んでください。</li>
<li>この6軒では水風呂・ロウリュの確認状況が大きく分かれます。確認中の項目が必須なら、予約前に宿へ直接確かめてください。</li>
<li>定員の特集は<a href="eight-person-sauna-rooms.html">定員8名のサウナ付きの宿</a>、<a href="ten-person-sauna-rooms.html">定員10名のサウナ付きの宿</a>、<a href="capacity-14plus-sauna-rooms.html">定員14名以上のサウナ付きの宿</a>にもまとめています。これで定員2〜16名の軸は全てそろいました。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'定員9名・11名・15名・16名のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
for slug,h1,blurb in [
 (SLUG1,H1_1,'特集。最大定員がちょうど8名と公式確認できた28軒だけを集めました。水とロウリュの確認状況で分け、料金が出ている宿は単位つきで併記しています。'),
 (SLUG2,H1_2,'特集。最大定員が9名・11名・15名・16名という半端な数字の6軒だけを集めました。定員ごとに分け、定員軸の特集シリーズを完結させています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
        s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
