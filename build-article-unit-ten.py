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

# ---------- 1. 単位未確認の12軒 ----------
SLUG1='price-unit-unconfirmed-sauna-rooms'
TITLE1='料金の単位が公式表記にないサウナ付きの宿12軒｜金額は出ているのに予算で比べられない宿'
H1_1='料金の単位が公式表記にないサウナ付きの宿12軒 — 金額は見えるのに、比べられない理由'
DESC1='料金が公式に確認できた83軒のうち、金額の単位（1名あたりか1棟・1室あたりか）が公式表記に明記されていない12軒だけを集めた。幅表示2軒、運営発表6軒、公式予約・客室表記4軒に分け、なぜ予算検索の対象に入れていないかと、予約前に聞くべき確認を明記した一覧。'
BODY1="""<p class="meta">料金が公式に確認できた83軒のうち、12軒は金額そのものは公式に出ているのに、その金額が「1名あたり」なのか「1棟・1室あたり」なのかが公式表記に書かれていません（2026年12月9日時点）。当サイトの予算検索は単位がそろった宿だけで比べるため、この12軒は金額が分かっていても予算の対象に入れていません。理由と一緒に、12軒を出どころ別に並べます。</p>
<p class="lead">夜の帳が下りる頃、10人分の荷物を玄関に置いて、まず1回熱に入る。そういう大きな滞在ほど、金額の読み違いは痛い。単位が書かれていない金額は、安くも高くも読めてしまう。だからこそ、比べる前に立ち止まる価値があります。</p>
<h2>幅で出ている — 2軒</h2>
<p><a href="../hotel/dandan-yokoze.html">DANDAN</a>（埼玉県横瀬町）は32,000円〜110,000円という幅表示（公式Price Range）だ。下限と上限の開きが大きく、どの棟・どの人数の金額なのかはこの表示だけでは特定できない。</p>
<p><a href="../hotel/kanoa-yamanakako.html">KANOA THE VILLAS 富士山中湖</a>（山梨県山中湖村）も50,000〜200,000円の幅表示（公式Price Range）。富士山を望むヴィラの金額としては読めるが、1棟あたりなのか人数条件があるのかは書かれていない。</p>
<h2>運営発表に出ている — 6軒</h2>
<p><a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>（奈良県奈良市）は40,000円から（運営会社の公式発表）。JR奈良駅から歩ける一棟貸しで、金額の単位は発表に明記がない。</p>
<p><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>（宮崎県宮崎市）は29,000円〜（運営発表の客室価格）。大淀川沿いの全室リバービューのホテルで、客室価格とだけ書かれている。</p>
<p><a href="../hotel/glamday-yamanofumoto.html">GLAMDAY STYLE HOTEL SUITE 山ノ麓</a>（長野県軽井沢町）は190,000円〜（運営発表）。軽井沢のスイートの金額だが、1室あたりか人数条件つきかは発表からは読めない。浅間山側の静かな夜に、部屋の熱で温まってから眠る滞在の値段として読んでほしい。</p>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>（千葉県鴨川市）はスタンダード35,000円〜（運営発表）。棟タイプの名前は出ているのに、単位の言葉が付いていない。</p>
<p><a href="../hotel/rakuten-villa-kusatsu.html">Rakuten STAY VILLA 草津温泉</a>（群馬県草津町）はC・Dタイプ50,000円〜（運営発表。Bタイプ75,000円〜／Aタイプ125,000円〜）。タイプごとの階段は見えるが、単位は3タイプとも未記載だ。</p>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟県十日町市）は、発表に「4名利用時 1名 17,069円〜」とある。4名の合計68,276円〜という目安は当サイトで読み替えた数字で、公式が単位を確定した表記ではないため、予算の比較には入れていない。雪国の里山で4人が囲む食卓と熱の夜を思い浮かべると、この目安の置きどころが見えてくる。</p>
<h2>公式予約・客室表記に出ている — 4軒</h2>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川県横浜市）はサウナ付きシングル11,200円〜（公式予約表示）。シングルという客室名から1名の部屋とは読めるが、金額の単位そのものは表示にない。出張の夜に、部屋で1回熱に入ってから眠れる手軽さが売りの金額だ。</p>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>（静岡県熱海市）は素泊まり26,400円〜（公式予約表示）。朝食付・夕朝食付との差額が同じ表示で比べられる宿だが、単位の明記だけがない。</p>
<p><a href="../hotel/sengokuhara-cocon.html">仙石原古今</a>（神奈川県箱根町）はフォレストビュースイート72,000円〜（公式の客室料金表記）。客室名と金額はそろっているのに、1室あたりと書かれていない。仙石原のススキの原の景色を眺めながら熱に入るスイートの金額として、単位だけが宙に浮いている。</p>
<p><a href="../hotel/sss-katsuura.html">SSS</a>（千葉県勝浦市）は4名まで100,000円〜〔+TAX〕（公式）。人数の上限は書かれている一方で、税別であることまで含め、総額の読み方は予約前の確認が要る。勝浦の海辺で薪のバレルに包まれる夜の値段は、税込みの総額で確かめてから決めたい。</p>
<h2>この12軒を予約するときの確認</h2>
<ul class="check">
<li>聞くことは1つに絞れます。「この金額は1名あたりですか、1棟・1室あたりですか」。単位が返ってくれば、他の宿と初めて同じ物差しで比べられます。</li>
<li>12軒のうち8軒は当サイトからagodaの予約画面へ進めます（えにし／FAV LUX宮崎／山ノ麓／鴨川／草津／ISHINOYA熱海／プラタナス新横浜／仙石原古今）。予約画面の総額表示が、単位の答え合わせになります。</li>
<li>単位がそろった宿だけで比べたい場合は<a href="price-and-booking-sauna-rooms.html">料金が分かって、そのまま予約できるサウナ付きの宿</a>、単位全般の読み方は<a href="price-guide-sauna-rooms.html">サウナ付き客室の料金の見方</a>にまとめています。発表時点の金額の読み方は<a href="price-reference-sauna-rooms.html">料金が「参考表示」のサウナ付きの宿</a>もあわせてどうぞ。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'料金の単位が公式表記にないサウナ付きの宿',BODY1)

# ---------- 2. 定員10名ちょうど 23軒 ----------
SLUG2='ten-person-sauna-rooms'
TITLE2='定員10名のサウナ付きの宿23軒｜10人で泊まれる棟と部屋だけ'
H1_2='定員10名のサウナ付きの宿23軒 — 10人そろって泊まれる棟と部屋'
DESC2='対象客室・棟の最大定員がちょうど10名と公式に確認できた23軒だけを集めた。水風呂まで確認できた12軒、プールで冷ます1軒、水風呂が確認中の10軒に分け、料金が出ている宿は単位と条件つきで併記。定員8名以上や14名以上の特集とは切り分けた、10名ちょうどの一覧。'
BODY2="""<p class="meta">対象の客室・棟の最大定員がちょうど10名と公式に確認できた宿は、265軒のうち23軒です（2026年12月9日時点）。定員は「10名まで泊まれる」という上限の確認で、サウナ室に10名が同時に入れるという意味ではありません。水の確認状況で3つに分けて紹介します。</p>
<p class="lead">夕方、車から降りた10人が玄関に集まる。熱に入る順番を決めて、水で冷まして、デッキで夜風を受ける。10人分の椅子とタオルと翌朝の熱まで、大きな滞在は熱の回し方から設計が始まります。その受け皿になる棟と部屋だけを集めました。</p>
<h2>水風呂まで確認できた — 12軒</h2>
<p><a href="../hotel/awaji-mare.html">Residence Villa Awaji Mare</a>（兵庫県洲本市・由良）はプライベートサウナに専用水風呂。冷ましの先まで棟の中で完結する。</p>
<p><a href="../hotel/awana-awaji.html">淡凪 -Awana-</a>（兵庫県南あわじ市）は室内サウナと専用水風呂、テラスまでそろう。料金は1泊160,000円〜（1棟・2名利用／税込・運営発表）と出ている。</p>
<p><a href="../hotel/coco-villa-kitakaruizawa.html">COCO VILLA 北軽井沢01</a>（群馬県嬬恋村）はHARVIAの室内サウナにチラー付き水風呂。ただしチラーの水風呂は冬季（11〜3月）利用できない。</p>
<p><a href="../hotel/coco-villa-kujukuri.html">COCO VILLA 九十九里一宮</a>（千葉県一宮町）は電気式サウナ（Helo「Hanko」・4名用）でセルフロウリュ可、専用水風呂がある。サウナ室は4名用なので、10人は交代で入る形だ。</p>
<p><a href="../hotel/coco-villa-minakami.html">COCO VILLA みなかみ</a>（群馬県みなかみ町）はHARVIAの室内電気式サウナと専用水風呂、デッキの外気浴まで読める。</p>
<p><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（山口県下関市）はプライベートバレルサウナに専用水風呂。料金は16,800円〜／名（素泊まり・税込・4名1棟利用時）で、10名利用の金額はこの表示からは読めない。</p>
<p><a href="../hotel/moon-and-sun-atami.html">The Moon and Sun 熱海</a>（静岡県熱海市）はフィンランド式プライベートサウナに専用水風呂があり、料金は18,100円〜／名（5名1室利用時・素泊まり）。</p>
<p><a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a>（北海道富良野市）は最大100℃のプライベートサウナでセルフロウリュ可、専用水風呂つきだ。</p>
<p><a href="../hotel/rakuten-stay-villa-nikko.html">Rakuten STAY VILLA 日光</a>（栃木県日光市）は棟により高温／遠赤外線と熱の種類が分かれ、専用水風呂とデッキがある。</p>
<p><a href="../hotel/rakuten-terrace-hakone-kowakudani.html">Rakuten STAY TERRACE 箱根小涌谷</a>（神奈川県箱根町）はA・Bタイプがドライ、その他は低温サウナというタイプ差があり、専用水風呂つき。料金は4名タイプ46,000円〜（1室1泊・運営発表）。</p>
<p><a href="../hotel/rakuten-villa-hakone-togendai.html">Rakuten STAY VILLA 箱根桃源台</a>（神奈川県箱根町）はAタイプがマグマスパ式という個性があり、チラー付き水風呂とセルフロウリュがそろう。</p>
<p><a href="../hotel/the-panali-miyako.html">THE PANALI</a>（沖縄県宮古島市）は薪のバレルサウナに天然水・湧き水の水風呂。料金は1泊2名158,400円〜（税込・1棟貸切／運営発表）で、10名利用時は人数分の追加条件を予約前に確かめたい。</p>
<h2>プールで冷ます — 1軒</h2>
<p><a href="../hotel/others-iseshima.html">Others アザーズ伊勢志摩</a>（三重県志摩市）は棟専用のプライベートサウナで、冷ましは専用水風呂ではなくプール。水の形が違うことを承知で選ぶ1軒である。</p>
<h2>水風呂は確認中 — 10軒</h2>
<p><a href="../hotel/asunowa-fukui.html">足羽川リトアート asunowa</a>（福井県福井市）は浴室のプライベートサウナ。水風呂・ロウリュ・外気浴はいずれも公式で確認できていない。</p>
<p><a href="../hotel/crystal-villa-shirahama.html">クリスタルヴィラ白浜</a>（和歌山県白浜町）は棟専用サウナで、料金は100,100円〜／棟（素泊まり・税込、最安はh・i棟）。水風呂の有無は棟ごとに予約前の確認が要る。</p>
<p><a href="../hotel/glammare-awaji.html">グランマーレ淡路</a>（兵庫県淡路市）は薪サウナ「Aurora」がモルトドーム限定で、料金は1棟99,000円から（税込・4名まで同一料金／運営発表）。対象がドームである点を取り違えないようにしたい。ガラス越しに淡路の空を見ながら薪の熱を受ける、その形だけに付いた金額である。</p>
<p><a href="../hotel/iza-omimaiko.html">IZA近江舞子</a>（滋賀県大津市）はバレルサウナ「凪」とカーサウナ「波」という2つの熱があり、水風呂は確認中だ。</p>
<p><a href="../hotel/kumo-lodge-hanamaki.html">Kumo Lodge</a>（岩手県花巻市）はプライベートサウナの貸切プランで、料金は34,000円〜／棟（1泊・2名〜6名利用時／公式表示）。10名利用時の金額は別に確かめる必要がある。花巻の静かな土地で、棟を貸し切って順番に熱へ入る夜の入口の金額だ。</p>
<p><a href="../hotel/rakuten-stay-villa-kawaguchiko-mori.html">Rakuten STAY VILLA 富士河口湖の森</a>（山梨県富士河口湖町）は各室ドライサウナ。水の確認は取れていない。</p>
<p><a href="../hotel/rakuten-villa-kinugawa.html">Rakuten STAY VILLA 鬼怒川リバーサイド</a>（栃木県日光市）は通常サウナと石サウナ（岩盤浴ベッド）がタイプで分かれる。水風呂は確認中だが、デッキの外気浴は読める。</p>
<p><a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>（香川県さぬき市）は漁船をリノベーションした舟形サウナが看板で、水風呂は公式で確認できていない。</p>
<p><a href="../hotel/tovilla-niigata-honcho.html">TOVILLA STAY 新潟本町</a>（新潟県新潟市）はRoom E・Fが定員10名の対象で、プライベートサウナつき。水の形は確認中である。新潟の本町通の一棟で、10人が集まって熱に入る夜の受け皿になる部屋だ。</p>
<p><a href="../hotel/villa-matilda.html">ヴィラマチルダ</a>（広島県廿日市市）は各棟にプライベートサウナがあり、料金は1棟貸切1泊29,800円〜（サウナ付き最安棟／公式棟別ページ）。水風呂は確認中だ。</p>
<h2>10名で泊まるときの注意</h2>
<ul class="check">
<li>定員10名は宿泊の上限です。サウナ室の同時利用人数は別で、九十九里のように4名用と明記されている宿では交代が前提になります。</li>
<li>料金が出ている宿でも、条件人数は2名・4名・5名の表示が中心です。10名ちょうどの金額は、ほぼ全軒で予約前の確認が要ります。</li>
<li>もっと大きな組は<a href="capacity-14plus-sauna-rooms.html">定員14名以上のサウナ付きの宿</a>、人数軸の全体は<a href="large-group-sauna-rooms.html">定員8名以上のサウナ付きの宿</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'定員10名のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
for slug,h1,desc in [
 (SLUG1,H1_1,'特集。金額は公式に出ているのに単位が書かれていない12軒だけを集めました。予算検索に入れていない理由と、予約前に聞くべき確認を出どころ別に明記しています。'),
 (SLUG2,H1_2,'特集。最大定員がちょうど10名と公式確認できた23軒だけを集めました。水風呂まで読める宿と確認中の宿を分け、料金の条件人数も併記しています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
        sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
        s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
