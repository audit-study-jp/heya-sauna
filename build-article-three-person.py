#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='three-person-sauna-rooms'
TITLE='定員3名のサウナ付きの部屋17軒｜3人で泊まれる部屋だけ'
DESC='対象客室の定員が最大3名と公式に確認できたサウナ付きの宿17軒を、街のホテル6軒・温泉地とリゾート7軒・棟とヴィラ4軒に分けて紹介。50㎡の那覇、65㎡の霧島、樽サウナの小豆島など、3人で使う熱の置き方が宿ごとに違います。Earthboatの8拠点も全拠点が定員3名です。水風呂やロウリュが未確認の宿は、その旨を書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員3名のサウナ付きの部屋17軒 — 3人で泊まれる部屋だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員3名のサウナ付きの部屋","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員3名のサウナ付きの部屋</p>
<h1>定員3名のサウナ付きの部屋17軒 — 3人で泊まれる部屋だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室の定員が最大3名であることを公式情報で確認できた宿だけです（2026年12月8日時点）。「3名から利用可」のように下限だけが示された部屋は数に入れていません。岩盤サウナとスチームサウナの2軒は、熱の種類が違うことを明記して分けています。水風呂やロウリュの可否が公式で取れていない宿は、確認中と明記しています。</p>
<p class="lead">友人3人、あるいは親子3人。2人部屋では足りず、大人数の棟では持て余す夜がある。掲載265軒のうち、対象客室の定員が最大3名と確かめられたのは26軒で、その中から形の違う17軒を選んだ。あとの8軒はEarthboatの各拠点で、末尾にまとめて案内する。</p>
<h2>🏙 街のホテルの3名部屋、6軒</h2>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>のサウナ付プレミアツインは最上階の1室だけで、50㎡・定員3名だ。HARVIA製ストーブは約80℃で調整が利き、セルフロウリュもできる。冷まし方は専用バスタブのチラー冷水口（16.5℃）で、独立した水風呂槽ではない点は先に書いておく。熱を入れたあとはドライエリアのととのいチェアに座り、那覇の夜の空気を窓越しに感じる。3人で泊まる那覇の拠点として、部屋の中で熱まで終わる作りだ。</p>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>は総客室41室のうち14室がプライベートサウナ付きで、サウナ付きツインは定員1〜3名と公式に出ている。サウナは約70〜100℃、チェックイン時にアロマを選んでセルフロウリュができる。水風呂は約17〜18℃で、氷で温度を調整できるのがこの宿らしい。サウナ付きシングルは公式予約で11,200円〜と表示されていた。新幹線の駅に近い街のホテルで、移動の疲れを部屋の熱でほどく夜が組み立てやすい。</p>
<p><a href="../hotel/villa-fontaine-shinjuku.html">ヴィラフォンテーヌ東京新宿</a>の「サウナルーム」は31㎡・最大3名で3室ある。客室内のドライサウナでセルフロウリュができ、ととのいチェアも備わると運営発表に出ている。水風呂の有無は公式で取れていない。歌舞伎町の真ん中で、夜の街へ出る前に一度熱を入れて、戻ってからもう一度入る。そんな使い方を許す立地と設備の組み合わせだ。</p>
<p><a href="../hotel/hotel-ao-kanazawa.html">HOTEL AO KANAZAWA</a>（金沢）は全15室・7タイプの小さなホテルで、サウナが付くのは青スイート（61㎡）と兼六スイート（56㎡）の2タイプになる。フィンランド式のプライベートサウナ付きスイートで、定員は1〜3名だ。水風呂とロウリュの扱いは公式客室ページに表記がなく確認中とされている。金沢の街歩きの合間に、スイートの静けさへ戻って熱を入れる。広さのある2タイプから選べる点が3人旅には効く。</p>
<p><a href="../hotel/hotel-great-morning.html">HOTEL GREAT MORNING</a>（福岡・博多）のSuite（60㎡）は定員2名・最大3名だが、設備は個室岩盤サウナで、高温のドライサウナとは別物になる。熱の種類を分かったうえで選ぶ宿として、ここだけ分けて置く。「最高の朝」を掲げるホテルで、睡眠環境へのこだわりが公式の主軸だ。じんわり温まって眠りに入る夜を求める3人には、ドライサウナの宿とは違う選択肢になる。</p>
<p><a href="../hotel/okura-tokyo-heritage.html">The Okura Tokyo</a>のヘリテージルームは定員1〜3名で、全室にプライベートスチームサウナとジェットバスが備わる。こちらもドライではなくスチームで、熱の質が違う。60〜63㎡の客室に蒸気の熱が満ちて、ジェットバスの水音が続く。水風呂と外気浴専用スペースの公式明記は確認中だ。虎ノ門の静かな高層階で、3人でも窮屈さを感じにくい広さが確保されている。</p>
<h2>♨️ 温泉地とリゾートの3名部屋、7軒</h2>
<p><a href="../hotel/atami-fuga.html">熱海風雅</a>でサウナがあるのは、2026年8月に開いた「サウナ・半露天風呂付ツイン」2室だけで、36.5㎡・定員3名だ。客室内のバレルサウナでロウリュができ、隣のジャグジー半露天風呂は温浴にもクールダウンにも使える。ただし半露天風呂は温泉ではなく、この客室に眺望もない。熱海の温泉は大浴場で楽しみ、部屋はサウナのために取る。割り切れる3人には、熱の密度が高い2室だ。</p>
<p><a href="../hotel/hokkaido-hotel.html">森のスパリゾート 北海道ホテル</a>（帯広）のサウナツイン「ととのえ」は31㎡・定員1〜3名で、2室のみになる。セルフロウリュができ、水風呂はバスタブで代用し、外気浴はテラスで取る。テラスにととのい椅子が2脚置かれ、帯広の乾いた空気が熱を持った体に触れる。館内にはモール温泉の大浴場もあり、客室サウナと温泉の両方を回せる。正規料金は57,000円（税・サービス料込）と公式客室ページに出ていた。</p>
<p><a href="../hotel/kirinosato.html">霧島雲海の森 銘水の宿 霧の里</a>（鹿児島・霧島温泉郷）は全8室の宿で、サウナが付くのは特別室「天降川」「霧島川」（各65㎡・定員2〜3名）だけだ。メトス社の客室サウナに、地下200mの天然水と製氷機で作る「飲める天然水風呂」、そして源泉かけ流しの露天風呂がそろう。冷たい天然水に浸かってから源泉の湯へ戻る流れが、部屋の延長で完結する。ロウリュの可否は公式で取れていない。</p>
<p><a href="../hotel/sengokuhara-cocon.html">仙石原古今</a>（箱根・仙石原）は全5室すべてにプライベートサウナが標準装備のオールスイートで、定員3名と確認できた。セルフロウリュができ、水風呂は温度調整ができるタイプだ。大涌谷温泉は客室のプライベートバスで楽しめる。料金はフォレストビュースイート72,000円〜と公式の客室料金表記に出ていた。仙石原の静かな高原で、熱と湯を部屋の外へ出ずに繰り返す滞在になる。</p>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>は、2025年夏に新館SPAタワーへ登場したプライベートサウナ設置客室が対象で、定員1〜3名と公式発表に出ている。ハルビア社製ストーブでセルフロウリュができ、チラー付き水風呂が備わる。サウナポンチョの備品もあり、明石海峡を望む舞子で、熱のあとに海の風を受ける外気浴が想像できる。客室の広さは公式発表では未確認だ。</p>
<p><a href="../hotel/hotel-anaga-totonou.html">HOTEL ANAGA「TOTONOUスイート ～澄～」</a>（兵庫・淡路島）は125号室の1室だけで、定員1〜3名になる。電気式サウナは滞在中いつでも利用でき、外気浴は海を望むバルコニーで取る。鳴門海峡を望む立地で、バルコニーに出れば潮の香りがする。水風呂とロウリュの可否は公式で取れていない。「ホテル唯一のサウナ付きスイート」と公式客室ページにあるとおり、1室を押さえられるかどうかが先に立つ宿だ。</p>
<p><a href="../hotel/essence-karuizawa.html">ESSENCE KARUIZAWA</a>（軽井沢）は全12室すべてにプライベートサウナが備わるスモールラグジュアリーで、定員3名なのはessence suite（84㎡）になる。comfort suite（66㎡）は2名用なので、3人なら84㎡のスイートを選ぶ。両スイートともテラスが完備され、軽井沢の冷たい空気で外気浴ができる。水風呂とロウリュの可否は公式で明記が取れていない。森の静けさの中で、熱を入れてテラスへ出る。その繰り返しがこの宿の滞在だ。</p>
<h2>🏡 棟とヴィラの3名部屋、4軒</h2>
<p><a href="../hotel/onesuite-the-grand.html">One Suite THE GRAND</a>（沖縄・古宇利島）のプールヴィラスイートは全4室の独立型ヴィラで、室内54.2㎡にサウナ15.9㎡・定員3名と運営発表に出ている。洞窟を思わせるフィンランド式サウナはセルフロウリュに対応し、その奥に水風呂がある。外にはプライベートインフィニティプールが広がる。洞窟の熱から出て、古宇利島の空の下のプールへ。その動線がこのヴィラの場面だ。開業記念プランは1室1泊149,300円〜と発表されていた。</p>
<p><a href="../hotel/tou-shodoshima.html">小豆島メディテーションサウナヴィラ「tou」</a>は1棟貸しのヴィラで、客室32.76㎡にデッキ189㎡・定員3名になる。テラスには醤油樽を再利用した樽サウナと、熱湯・普通湯・不感湯・水風呂の4つの温冷浴が並ぶ。温度の違う湯と水を行き来しながら、広いデッキで瀬戸内の風を受ける。ロウリュの可否は確認中だ。土庄港から車で約8分、千年オリーブテラスの敷地にある。</p>
<p><a href="../hotel/wakatsuki-tsuwano.html">若槻 津和野「壱乃庵」</a>（島根・津和野）は貸切棟の離れで、定員3名・専有の庭と建物内のプライベートサウナが運営発表に出ている。価格は43,000円〜／室と発表されていた。水風呂とロウリュの可否は公式で取れていない。山陰の小京都と呼ばれる津和野の町で、庭付きの棟を3人で借り切る。町の散策から戻れば、棟の中の熱が待っている。</p>
<p><a href="../hotel/yudo-awaji.html">みけつくに淡路島 湯導-yudo-</a>（兵庫・南あわじ）は全3棟のアウトドアキャビンで、定員2〜3名になる。全棟にバレルサウナと専用水風呂が付き、サウナは24時間いつでも使える。締めは人工ラドン温泉の露天風呂だ。夜中に熱が欲しくなっても、棟の中でサウナから水風呂、露天風呂までが閉じる。淡路島の最南端で、時間を気にせず熱を回せる3棟だけの宿である。</p>
<h2>🌲 Earthboatの8拠点も、全拠点が定員3名</h2>
<p>トレーラーハウス型のEarthboatは、戸隠・黒姫・白馬・白樺湖・野尻湖・那須・上田温泉・みなかみ（藤原／宝台樹）の各拠点とも定員3名で、棟専用の薪サウナが付く。拠点ごとに水の置き方と景色が違うため、選び方は<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>にまとめている。この特集の17軒と合わせ、定員3名で探せる選択肢は25軒になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この特集の「定員3名」は対象客室の最大定員です。同じ宿でも別の客室タイプは定員が違う場合があります（ESSENCE KARUIZAWAのcomfort suiteは2名用）。予約画面で対象の部屋名を選んでください。</li>
<li>熱の種類が違う2軒（GREAT MORNINGの岩盤サウナ／オークラ東京のスチームサウナ）は、高温ドライサウナを想定して選ばないでください。</li>
<li>「3名から利用可」のように下限だけが示された部屋は、この特集には入れていません。最大定員が3名と確かめられた部屋だけを数えています。</li>
<li>水風呂が確認中の宿（ヴィラフォンテーヌ新宿／AO金沢／ANAGA／若槻ほか）は、冷まし方を予約前に公式へ確かめてください。バスタブを水風呂として使う宿もあり、専用槽とは分けて読んでください。</li>
<li>2人での滞在は<a href="two-person-sauna-rooms.html">定員2名のサウナ付きの部屋18軒</a>、大人数の棟は<a href="large-group-sauna-rooms.html">大人数で入るサウナは、貸し切りの棟で</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員3名のサウナ付きの部屋17軒 — 3人で泊まれる部屋だけ</a></h3><p>特集。対象客室の定員が最大3名と公式に確認できた部屋だけを集めました。50㎡の那覇、65㎡の霧島、醤油樽サウナの小豆島など、街のホテル6軒・温泉地とリゾート7軒・棟とヴィラ4軒。Earthboatの8拠点も全拠点が定員3名です。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/two-person-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
