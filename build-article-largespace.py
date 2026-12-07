#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='over-100sqm-sauna-rooms'
TITLE='100㎡以上のサウナ付きの宿32軒｜200㎡超のヴィラから100㎡のスパスイートまで'
DESC='対象客室・棟の広さが公式情報で100㎡以上と確認できたサウナ付きの宿32軒。243㎡の本部、約222㎡の高島、216㎡の福井の最上階スイートから、100㎡ちょうどの知床のスパスイートまで。敷地面積は数えず、建物・客室の面積だけで選んでいます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"100㎡以上のサウナ付きの宿32軒 — 200㎡超のヴィラから100㎡のスパスイートまで","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"100㎡以上の宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 100㎡以上の宿</p>
<h1>100㎡以上のサウナ付きの宿32軒 — 200㎡超のヴィラから100㎡のスパスイートまで</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、サウナ付きの対象客室・棟の広さが公式情報で100㎡以上と確認できた宿だけです（2026年12月7日確認）。敷地面積は数えていません。たとえば淡路島の Villa Mon Temps は敷地1,336㎡の一棟貸しですが、サウナが付く寝室は76㎡のため、この記事には入れていません。面積の出どころ（建物／総面積／室内＋テラス）が宿で違う点は、各宿の説明にそのまま書いています。</p>
<p class="lead">広い棟に着いて、荷物を置いて、まずサウナに火を入れる。水風呂のあとは、誰の目も気にせずテラスやリビングで体を冷ます。部屋の広さは、そのまま「部屋から出ずに過ごせる時間」の長さになります。掲載265軒のうち、対象客室・棟が100㎡以上ある32軒を、大きい順に並べました。</p>
<h2>200㎡超 — 家ひとつ分の広さ</h2>
<p><a href="../hotel/iluvio-motobu.html">ILUVIO Resort Motobu</a>（沖縄・本部）は、2LDK・243㎡のヴィラを1組だけで使う宿です。自分のペースでロウリュができるプライベートサウナに水風呂が付き、プールとテラスも含めて他の組と共有する部分がありません。32軒の中でいちばん大きい1棟です。</p>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（滋賀・高島）は、約200〜222㎡・寝室3室の一棟貸切別荘。広さの使い道が変わっているのは水風呂で、目の前の琵琶湖そのものに入る形です。200㎡超の別荘に、湖へ出る動線が付いています。</p>
<p><a href="../hotel/asunowa-fukui.html">足羽川リトアート asunowa</a>（福井・福井市）は、最上階を貸し切る「Sauna Suite」が216㎡・最大10名。メインエリアの浴室にサウナが付く、ホテルの最上階をまるごと使うタイプです。ロウリュと水風呂は公式で確認できていないため、熱のあとの冷まし方は予約前に宿へ確認してください。</p>
<p><a href="../hotel/class-the-first.html">CLASS THE FIRST</a>（沖縄・宮古島）は、Queen's Villa Suite が総面積212.94㎡、もう一方の Pool Villa Suite も150.20㎡。全ヴィラにプライベートサウナとプールが付くため、部屋選びは人数と広さだけで決められます。</p>
<h2>150〜199㎡ — 棟の大きさで選ぶ帯</h2>
<p><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫・洲本市由良）は、建物195㎡の2LDKを1日1組・最大6名で貸し切る一棟。敷地は989㎡ありますが、この記事で数えているのは建物の195㎡です。サウナは独立型のサウナルームで、港町・由良の静かな側にあります。由良の海岸に立つ一棟で、到着は車だけでなく船でもできるのが変わり種。プライベート桟橋に船を横付けするクルーズチェックインまで用意されていて、着いた瞬間から普通のヴィラとは違う滞在が始まります。</p>
<p><a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城</a>（沖縄・南城）は全7棟のうち6棟が150㎡以上で、最大はA棟の190㎡。残るD棟は68㎡なので、この記事の対象はA・B・C・E・F・G棟です。棟ごとに広さも定員も違うため、予約は棟名で選んでください。知念の海まで歩ける立地で、あざまサンサンビーチは徒歩圏。各棟のテラスから海側へ出る動線が、そのまま滞在のリズムになります。</p>
<p><a href="../hotel/lake-villa-chitose.html">LAKE villa CHITOSE</a>（滋賀・彦根）は182㎡・最大12〜14名の一棟貸切ヴィラ。琵琶湖の東岸、彦根の松原にあり、プライベートサウナが付きます。人数の上限が二桁に届く、グループ側の1棟です。</p>
<p><a href="../hotel/villa-motobu.html">The Pool &amp; Sauna Villa MOTOBU</a>（沖縄・本部町）は、全7棟が各棟160㎡・最大8名。2026年3月の運営発表で全棟にバレルサウナが入り、プライベートプールを水風呂として使う案内も出ています。どの棟を選んでも広さと設備が同じ、という揃い方です。</p>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>（宮城・蔵王）は、約155㎡・最大9名の一棟コテージ。サウナは庭の小屋で、利用できるのはサウナ専用プランの予約者だけです。内風呂は源泉の天然温泉なので、熱→外気→温泉という順番が組めます。サウナ付きかどうかはプランで決まる点に注意してください。</p>
<p><a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>（静岡・御殿場）は、ペントハウスが150㎡、サウナスイートが120㎡。どちらも In-room Sauna 付きの客室で、別途1階に貸切サウナもあります。富士山側の御殿場で、ホテル型のまま100㎡を超える客室です。水風呂のあとは外気浴バルコニーに出て、富士山を眺めながら体を冷ます。ホテル型のまま、この流れが部屋の中で完結するのが強みです。</p>
<h2>120〜149㎡ — スイートと一棟が並ぶ帯</h2>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良・奈良市）のロイヤルキングスイートは145㎡超。露天風呂・ロウリュサウナ・水風呂に岩盤浴までが1室に揃います。JR奈良駅から徒歩5分の立地で、この面積と設備の詰まり方です。</p>
<p><a href="../hotel/konjakuso-tsutenkaku.html">今昔荘 大阪 通天閣 －蒸風呂邸－</a>（大阪・西成区）は、137㎡・3階建ての一棟貸し（最大12名）。公式FAQに「宿泊者だけで使える貸切サウナと水風呂」と明記されています。通天閣エリアの町家型で、階ごとに使い方を分けられる造りです。</p>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回／其の十</a>（栃木・那須）は、戸建て客室「其の十」が130㎡＋テラス40㎡・1日1組。専用サウナの名前は「サ房」で、水風呂は地下水13〜15℃です。室内とテラスを合わせた占有面積の広さが、この宿の数字の読み方です。</p>
<p><a href="../hotel/kuriya-suizan.html">厨翠山</a>（北海道・定山渓）の檜内風呂＆サウナ付特別客室は122㎡・定員最大6名。「厨」の字を冠する料理宿の特別客室で、檜の内風呂とサウナを置いてなお面積に余裕が残る構成です。</p>
<p><a href="../hotel/new-akan-hotel.html">ニュー阿寒ホテル</a>（北海道・阿寒湖温泉）のシャングリラ館「貴賓室」は120㎡・定員2〜6名。完全個室のプライベートサウナで、ホテルオリジナルのアロマウォーターを使ったセルフロウリュができます。水風呂の公式記載はないため、ジャグジーバスを水風呂と読み違えないよう注意してください。</p>
<p><a href="../hotel/otanisanso.html">大谷山荘</a>（山口・長門湯本温泉）の大谷山荘スイートは約120㎡・2室のみ。源泉かけ流しの露天風呂、ロウリュウサウナ、水風呂、テラスが揃い、この3点が揃うのは館内でこのスイートだけと公式が明記しています。</p>
<p><a href="../hotel/sss-katsuura.html">SSS（Shinichiro Sauna Shisetsu）</a>（千葉・勝浦）は、3LDK約120㎡＋デッキ約100㎡を1日1組で貸し切る宿。サウナは純国産のバレル型（6名用）で薪ストーブ、ロウリュもできます。外気浴のデッキが部屋の広さに迫る、珍しい配分です。地下天然水の大型水風呂に入って、約100㎡のデッキで勝浦の海風に当たる。熱も水も風もその土地のもので揃う組み合わせに、編集部はぐっときました。</p>
<p><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXRホテルズ＆リゾーツ</a>（東京・目黒）は、2026年12月のリニューアル客室11室が70〜120㎡で全室プライベートサウナ付き。最大はプレミアムデラックススイートの120㎡です。いちばん小さい部屋でも70㎡という下限の高さで選びます。館内には約2,500点の日本美術と百段階段があり、部屋のサウナに入る前から、美術館の中に泊まるような非日常が始まっています。</p>
<p><a href="../hotel/erusa-rusutsu.html">Erusa Rusutsu</a>（北海道・留寿都）は、3LDK・120㎡・定員6名の一棟ヴィラ。洗面所の奥にHARVIAのプライベートサウナが続き、雪の日の移動が屋内で完結します。ルスツリゾートまでは車で2〜4分です。</p>
<h2>100〜119㎡ — 100㎡ちょうどまで</h2>
<p><a href="../hotel/tennojaku-amakusa.html">天ノ寂</a>（熊本・上天草）の最上階スイートは、室内115㎡＋テラス59.2㎡・定員2名。テラスに天然温泉の露天風呂、内風呂の側にサウナと水風呂があります。2名で使う面積としては、この記事でも大きい部類です。</p>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓）は、展望貸切サウナ「saunoa room」付特別室1304号室が114㎡。最上階13階・地上45mの展望サウナを出ると、水風呂（15〜20℃）とリクライニングチェアが並びます。</p>
<p><a href="../hotel/club-jozankei.html">翠山亭倶楽部定山渓</a>（北海道・定山渓）の温泉＆個室サウナ付スイートは110㎡。もう一方のスパリビング＆個室サウナ付客室は90㎡で、この記事の対象は110㎡のスイートです。同じ定山渓で、ミリオーネとは「展望」か「個室」かの違いで選べます。</p>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形・米沢）は、一棟貸しのN棟が110㎡、S棟が79.5㎡。両棟にHARVIA製サウナがありますが、100㎡以上はN棟です。滑川温泉エリアの山あいに立つ2棟構成です。</p>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（三重・伊勢志摩）は、棟のHAMAAGEが106㎡（MIHARASHIは85㎡）。ロウリュ可能なプライベートサウナが付くのはこの2棟で、100㎡以上の対象はHAMAAGEです。英虞湾の入り江に建つ、真珠養殖場の跡地のヴィラです。熱のあとはチラー付きのコールドバスへ入り、HAMAAGEなら海に面したウッドデッキで入り江を眺める。真珠養殖場だった場所の静けさまで含めて、この棟の条件だと思います。</p>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>（兵庫・豊岡）は、全16室のうち特別室22号室だけが106㎡・当館最大。青森ヒバの浴槽とスチームサウナルームが付きます。外湯巡りの合間に部屋へ戻って蒸される、城崎ならではの使い方もできる立地です。</p>
<p><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>（沖縄・本部町）は、3階建て105㎡を1日1組・定員6名で貸し切るサウナ専業ヴィラ。サウナはHARVIAのLEGEND125で、冷ましたあとは3階のととのいテラスへ上がります。美ら海水族館まで車で約5分です。</p>
<p><a href="../hotel/koyo-kaminoyama.html">日本の宿 古窯</a>（山形・かみのやま温泉）の竹の蔵露天風呂付客室 プレミアムスイートは104.5㎡・1室のみ。檜造りのプライベートサウナでセルフロウリュができます。古窯スイート和洋室（102㎡）にもサウナが付くため、この宿は2タイプとも100㎡を超えます。</p>
<p><a href="../hotel/kitakobushi-shiretoko.html">北こぶし知床 ホテル＆リゾート</a>（北海道・知床）のオホーツク倶楽部サウナ付スパスイートは、100㎡ちょうど・定員4名・2室。専用サウナ・水風呂・温泉露天風呂が客室側に揃います。この記事の下限の数字が、そのまま看板になる宿です。</p>
<p><a href="../hotel/rakuten-stay-villa-nikko.html">Rakuten STAY VILLA 日光</a>（栃木・日光）は、全21棟すべてが100㎡以上・定員6〜10名で、全棟に専用プライベートサウナと天然温泉のプライベート風呂、外気浴デッキが付きます。水風呂は棟によって違うため、必須なら予約前に棟の仕様を確認してください。</p>
<p><a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>（香川・さぬき）は、100㎡・1棟だけのヴィラに舟形サウナが付いた宿です。形が船のサウナに入り、そのまま目の前の海へ出られます。面積100㎡は一休.comの施設提供情報の表示で、定員の上限は予約経路で違う（公式サイト予約は最大10名）点も併記しておきます。</p>
<h2>広さの条件が少し違う2軒 — 分けて掲載</h2>
<p><a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a>（北海道・富良野）は、ヴィラ各タイプが100㎡超ですが、サウナ付きの明記があるのはEタイプだけです。広さとサウナの両方がそろうのはEタイプに限るため、上の帯には入れず、ここに分けました。</p>
<p><a href="../hotel/minato-toranomon.html">HOTEL みなと 虎ノ門</a>（東京・新橋／虎ノ門）は、全室にプライベートサウナが付き、全室55㎡以上、スイートは110〜130㎡です。100㎡を超えるのはスイートのため、通常客室と同じ並びにはせず分けて載せます。都心で全室サウナ付きという前提自体は、この宿の選ぶ理由です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>面積の数字は「建物」「総面積」「室内＋テラス」で出どころが違います。那須別邸 回の130㎡＋テラス40㎡や、天ノ寂の室内115㎡＋テラス59.2㎡のように、テラス分を含む宿はその内訳で読んでください。</li>
<li>棟・タイプで広さが割れる宿があります。クリスタルヴィラ南城のD棟（68㎡）、COVA KAKUDAのMIHARASHI（85㎡）、ECHōのS棟（79.5㎡）は100㎡未満です。記事の対象は各宿の説明に書いた棟・タイプだけなので、予約画面で名前を照合してください。</li>
<li>人数の上限と広さは別の数字です。大人数で使いたい人は<a href="large-group-sauna-rooms.html">定員8名以上の特集</a>、2名での使い方を先に見たい人は<a href="couples-sauna-rooms.html">カップル特集</a>へ。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">100㎡以上のサウナ付きの宿32軒 — 200㎡超のヴィラから100㎡のスパスイートまで</a></h3><p>特集。対象客室・棟の広さが公式情報で100㎡以上と確認できた32軒だけを集めました。243㎡の本部、216㎡の福井の最上階スイートから、100㎡ちょうどの知床まで。敷地面積は数えず、建物・客室の面積だけで選んでいます。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/water-temperature-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
