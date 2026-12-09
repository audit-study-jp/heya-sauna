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

# ---------- 1. サウナ付きは1室・1棟だけの宿 11軒 ----------
SLUG1='only-one-room-sauna-hotels'
TITLE1='サウナ付きは1室・1棟だけの宿11軒｜その部屋を取らないと入れない'
H1_1='サウナ付きは1室・1棟だけの宿11軒 — 部屋の取り違えが、そのまま「入れない」になる宿'
DESC1='掲載265軒のうち、サウナ付きの客室・棟が1室だけ（または全138室中4室・全33室中1室などごく少数）と公式に確認できた11軒だけを紹介。最上階の1室、全33室中1室のスイート、全5棟のうち1棟だけの薪サウナまで。受け皿になる別タイプがある宿と、料金が出ている宿の金額もそのまま書いた。'
BODY1="""<p class="meta">掲載265軒のうち、「サウナ付きはこの部屋・この棟だけ」と公式に確認できたのは11軒です（2026年12月9日時点）。全室・全棟にサウナがある宿とは逆で、予約する部屋を間違えると、泊まってもサウナには入れません。だからこそ、この11軒は部屋名まで含めて紹介します。</p>
<p class="lead">夜、チェックインを済ませて最上階のドアを開ける。その1室にだけ、HARVIAのストーブがある。湯河原では2026年10月に新しく生まれた1室が、淡路では5棟のうち1棟だけが、熱を持っている。部屋を選ぶことは、この11軒では体験そのものを選ぶことです。</p>
<h2>ホテルの中の1室だけ — 6軒</h2>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>（北海道札幌市）は、最上階のサウナ付プレミアツイン1室だけが客室サウナ付き。HARVIA製ストーブは約80℃で調整でき、セルフロウリュもできる。客室の水風呂は公式の明記を確認できていない。埋まっていても、13階に宿泊者専用の貸切個室サウナ（予約制）という受け皿がある。</p>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>（沖縄県那覇市）も、最上階のサウナ付プレミアツイン1室だけ。こちらは専用バスタブにチラー設備の冷水口があり、水温16.5℃まで冷やせる（独立した水風呂槽ではなくバスタブを使う形）。セルフロウリュもできる。</p>
<p><a href="../hotel/hotel-nansui.html">hotel nansui</a>（高知県高知市）は、全33室中1室のみの「Premium Sauna Suite」（86㎡・定員2名）。バスルームにサウナとリラックススペースがある。水風呂とロウリュは公式の明記を確認できていない。料金は75,000円〜／泊（1室2名・開業時発表）まで確認できている。</p>
<p><a href="../hotel/richmond-premier-tokyo-schole.html">リッチモンドホテルプレミア東京スコーレ</a>（東京都墨田区・押上）は、Spaプレミアツイン（68.8㎡）が1室のみ。客室内サウナ室と水風呂がある。ロウリュは公式の明記を確認できていない。1室が取れなくても、Spaツイン（71.8㎡）という近い受け皿がある点は札幌のアンドルームスと同じ構図だ。</p>
<p><a href="../hotel/hotel-anaga-totonou.html">HOTEL ANAGA「TOTONOUスイート ～澄～」</a>（兵庫県・淡路島）は、125号室の1室のみ。電気式のプライベートサウナが付く。水風呂とロウリュは公式の明記を確認できていないため、必須なら予約前の確認が要る。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮「しおん」</a>（神奈川県箱根町・仙石原）は、2026年10月5日に新設された1室限定の客室で、スカイテラスに客室サウナと専用水風呂があり、セルフロウリュもできる。料金は新設記念プランで2名1室125,000円から（公式発表・2食付・税サ込）。</p>
<h2>棟・タイプが限られる — 5軒</h2>
<p><a href="../hotel/glammare-awaji.html">グランマーレ淡路</a>（兵庫県淡路市）は、全5棟のうちモルトドーム1棟だけに、薪サウナ「Aurora」が付く。他の棟（ベレットテント／マーレドーム）にはサウナがない。水風呂は公式の明記を確認できていない（全棟に客室温泉風呂はある）。料金はモルトドーム限定プランで1棟99,000円（税込）から・4名まで同一料金（運営会社の発表）。この宿はagodaの予約導線を当サイトに設置していないため、予約は公式経路で確かめてほしい。</p>
<p><a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（兵庫県淡路市）は、寝室3室のうちRoom101の中だけにプライベートサウナがある。サウナの形式と水風呂・ロウリュは公式の明記を確認できていない。料金はサウナ付きRoom101のみを使う一棟貸切プランで150,000円〜／棟（税込・大人2名限定・食事なし、土日を除く。運営会社の公式発表）。</p>
<p><a href="../hotel/good-nature-kyoto.html">GOOD NATURE HOTEL KYOTO</a>（京都府京都市・四条河原町）は、ガーデンビューテラスルームが1日1室限定で、鳥取県産のブランド杉「智頭杉」を使ったバレルサウナと水風呂が付く。ロウリュは公式の明記を確認できていない。</p>
<p><a href="../hotel/kusatsu-now.html">草津ナウリゾートホテル</a>（群馬県・草津温泉）は、全138室中の4室だけ（3タイプ）が、専用バルコニーにバレルサウナと水風呂を持つ。ロウリュは公式客室ページに記載がなく未確認。この宿もagodaの予約導線は設置していない。</p>
<p><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXRホテルズ＆リゾーツ</a>（東京都目黒区）は、2026年12月のリニューアル客室11室だけに客室内プライベートサウナがある。その他の客室タイプにサウナがあるかは公式で確認できていない。水風呂とロウリュも確認中だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この11軒は「施設名」ではなく「部屋・棟の名前」で予約が決まります。アンドルームス2軒は「サウナ付プレミアツイン」、nansuiは「Premium Sauna Suite」、グランマーレは「モルトドーム」と、予約画面でその名前を選んでください。</li>
<li>受け皿があるのは2軒だけです（札幌アンドルームスの13階貸切サウナ、スコーレのSpaツイン）。他の9軒は、その部屋が埋まればサウナなしの滞在になります。</li>
<li>対象外にした宿も明記します。大田家（鳥羽）はサウナ付き客室を7室展開しているため「1室だけ」ではありません。MARINE BASE AWAJIとSAND BEIGEは施設そのものが1棟の一棟貸しで、全棟サウナ付きの扱いです。</li>
<li>全室・全棟にサウナがある宿から選びたい場合は<a href="all-rooms-sauna-hotels.html">全室サウナ付きの宿</a>、部屋の取り違え全般の注意点は<a href="booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'サウナ付きは1室・1棟だけの宿',BODY1)

# ---------- 2. 料金が1名あたり表示の宿 28軒 ----------
SLUG2='per-person-price-sauna-rooms'
TITLE2='料金が「1名あたり表示」のサウナ付きの宿28軒｜条件人数での合計に読み替えた一覧'
H1_2='料金が「1名あたり表示」のサウナ付きの宿28軒 — 合計に読み替えてから比べる'
DESC2='料金が公式確認できた83軒のうち、金額が「1名あたり」で出ている28軒だけを集めた。公式が条件として書いている人数（2名・4名・5名など）での合計目安に読み替えて金額帯に並べた。最少人数が書かれておらず合計を確定できない2軒と、記念プランの換算2軒は、その旨を分けて明記した。'
BODY2="""<p class="meta">料金が公式に確認できた83軒のうち、28軒は金額が「1名あたり」で表示されています（2026年12月9日時点）。1名あたりの数字は安く見えますが、比べるべきは条件人数での合計です。ここでは公式表示の原文と、条件人数で掛け直した合計目安を並べます。合計が確定できない宿は、無理に計算せず分けて書きました。</p>
<p class="lead">予約画面で「10,000円〜」と見て進んだら、2名の合計は20,000円ではなく、条件が違えば35,000円だった。そんな読み違いは、金額そのものより「何名のときの1名あたりか」を見落とすことで起きます。最初に合計へ読み替えておけば、夜の計画はそのまま立てられます。</p>
<h2>合計30,000円未満 — 3軒</h2>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>（岩手県岩泉町）は5,500円〜／名（素泊まり・公式予約エンジンの基準価格）。最少人数の条件が付かない表示のため、2名なら11,000円〜が単純な読み替えの目安になる。2名で入る夜の金額として、そのまま比べられる表示だ。</p>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形県米沢市・滑川温泉）は10,000円〜／名（税込・素泊まり、N棟。S棟は14,000円〜／名）。2名では20,000円〜が目安だ。</p>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（滋賀県高島市）は14,300円〜／名（税込・素泊まり、宿泊は2名〜）。2名の合計28,600円〜を1棟の目安として掲載している。</p>
<h2>合計30,000〜50,000円 — 7軒</h2>
<p><a href="../hotel/musiro-yokote.html">MUSIRO STAY＆SAUNA</a>（秋田県横手市）は24,000円〜／名だが、公式予約プランに2名利用時の合計35,000円〜が明記されている。1名料金を2倍した48,000円ではなく、この35,000円〜が正しい目安だ。蔵を改装した宿に2名で泊まる金額である。</p>
<p><a href="../hotel/coral-resort-aoshima.html">CORAL RESORT VILLA aoshima</a>（宮崎県宮崎市）は18,000円〜／名（2〜4名時）。2名の合計36,000円〜が目安になる（通常シーズンは5〜6名利用時の16,000円〜／名が1名あたり最安）。2名でバレルサウナに入る夜の金額だ。</p>
<p><a href="../hotel/soratomori.html">東道後のそらともり</a>（愛媛県松山市）は19,700円〜／名（2名1室利用時・素泊まり、スーペリアサウナ）。2名の合計39,400円〜。東道後温泉郷のサウナスイートに2名で泊まる金額だ。</p>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>（山梨県富士河口湖町）は21,000円〜／名（税込・2名1棟利用時、サウナ付き最安のプライベートキャビン）。2名の合計42,000円〜。</p>
<p><a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE</a>（徳島県阿南市）は11,000円〜／名（税込・素泊まり・4名1室利用時）。条件は4名で、合計44,000円〜が目安だ。2名利用の金額はこの表示からは読めない。</p>
<p><a href="../hotel/oarai-park-hotel.html">大洗パークホテル</a>（茨城県大洗町）は記念プランの24,750円〜／1名（運営発表）。2名合計49,500円〜は換算した目安で、発表時点の金額のため現行料金は予約先で確かめてほしい。海の町のサウナ付きヴィラに2名で泊まる目安である。</p>
<p><a href="../hotel/grappa-namerikawa.html">Namerikawa Granvilla Grappa</a>（富山県滑川市）は24,800円〜／名（素泊まり・2名利用時）。2名の合計49,600円〜で、2名で入る夜の金額として比べられる。</p>
<h2>合計50,000〜100,000円 — 10軒</h2>
<p><a href="../hotel/minamikan-matsue.html">皆美館</a>（島根県松江市）は28,160円〜／名（2名1室利用時・1泊朝食付、対象はスパ・スイート「滔々」）。2名の合計56,320円〜。プラン一覧に税込・税別の明記はない。</p>
<p><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a>（神奈川県湯河原町）は30,800円〜／名（2名1室利用時・素泊まり・平日限定、対象はFタイプ藤村）。2名の合計61,600円〜。新館離れのサウナ露天風呂付き客室に2名で泊まる金額だ。</p>
<p><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（山口県下関市）は16,800円〜／名（素泊まり・税込・4名1棟利用時）。4名の合計67,200円〜が目安で、人数が減れば1名あたりは上がる前提で読んでほしい。4名でドームに泊まる夜の金額である。</p>
<p><a href="../hotel/hakone-fuga.html">箱根風雅</a>（神奈川県箱根町）は記念プランの35,640円〜／1名（運営発表）。2名合計71,280円〜は換算した目安で、発表時点の金額だ。</p>
<p><a href="../hotel/lemon-farm-glamping.html">LEMON FARM GLAMPINGしまなみ</a>（広島県尾道市・生口島）は15,400円〜／名（素泊まり・税込・5名1室利用時、サウナ付き最安のサウナパノラマドーム）。5名の合計77,000円〜が目安になる。</p>
<p><a href="../hotel/mifuneyama-rakuen.html">御船山楽園ホテル</a>（佐賀県武雄市）は39,930円〜／名（1泊2食の参考料金、本館サウナ付新客室205・206）。2名では79,860円〜が目安だ。庭園の老舗旅館で、2食と庭の景色まで含めた金額として読んでほしい。</p>
<p><a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>（福井県あわら市）は41,800円／名（1泊2食・2名利用時、運営発表）。2名の合計83,600円〜。あわら温泉の湯と2食まで含めた金額だ。</p>
<p><a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>（兵庫県淡路市）は22,500円〜／名（税込・4名利用時）。4名の合計90,000円〜が目安だ。美食の宿で4名が食卓を囲む夜まで含めた、1棟ぶんの金額として読んでほしい。</p>
<p><a href="../hotel/suigan-honkan.html">翠巌 本館</a>（北海道・定山渓）は45,100円〜／名（2名1室利用時・税込・朝食のみ、対象は露天風呂＆サウナ付客室101号室）。2名の合計90,200円〜。</p>
<p><a href="../hotel/moon-and-sun-atami.html">The Moon and Sun 熱海</a>（静岡県熱海市）は18,100円〜／名（5名1室利用時・素泊まり）。5名の合計90,500円〜が目安になる。</p>
<h2>合計100,000円以上 — 6軒</h2>
<p><a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（兵庫県洲本市）は21,175円〜／名（5名利用時・税込）。5名の合計105,875円〜。全4ルームに専用サウナがあり、5名で入る順番を決める夜の相談も、この金額の中に含まれている。</p>
<p><a href="../hotel/grandome-oshino.html">グランドーム富士忍野</a>（山梨県忍野村）は21,450円〜／名（素泊まり・税込・5名1室利用時）。5名の合計107,250円〜で、シーズンにより変動する。富士山の伏流水のそばで5名が熱と水を回す滞在の、1棟ぶんの金額だ。金額の理由は人数にあり、5名で割れば1名あたりの表示に戻る。</p>
<p><a href="../hotel/iluvio-motobu.html">ILUVIO Resort Motobu</a>（沖縄県本部町）は46,667円〜／名（税込・食事なし、3名1室利用時の期間限定プラン）。3名の合計140,001円〜が目安だ。金額が高い理由は、243㎡の建物を3名で使う広さまで含めたものとして読んでほしい。</p>
<p><a href="../hotel/ureshino88.html">嬉野八十八</a>（佐賀県嬉野市）は離れ棟81,900円〜／名（運営発表）。2名合計163,800円〜は換算した目安になる。離れに2名で入り、熱と湯を往復する夜の金額だ。</p>
<p><a href="../hotel/otanisanso.html">大谷山荘</a>（山口県長門市・長門湯本温泉）は90,200円〜／名（2名1室利用時・1泊朝食付ショートステイ、対象は大谷山荘スイート）。2名の合計180,400円〜。プラン一覧に税込・税別の明記はない。朝食まで付けて、湯本の湯とスイートの熱で過ごす1泊の金額だ。</p>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回</a>（栃木県那須町）は127,500円〜が2名1室利用時の1名料金（1泊2食）。2名の合計255,000円〜が目安で、対象は戸建て客室「其の十」だ。八溝杉のサウナ室と地下水の水風呂を持つ戸建てに、2食付きで泊まる金額である。</p>
<h2>合計を確定できない — 2軒</h2>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（大分県別府市）は10,000円〜／名（税込・素泊まり、お部屋おまかせプラン）と出ているが、最少利用人数が公式プラン一覧に書かれていない。源泉かけ流し温泉と天然水の水風呂がある離れの宿だが、人数条件だけは公式に残されていないため、2名の合計をここでは確定しない。</p>
<p><a href="../hotel/ohtaya-toba.html">旅館大田家</a>（三重県鳥羽市・相差）は1泊2食24,500円／人〜（公式）。相差の海の幸の食事とセットの宿だが、対象客室の2名利用条件が公式に確認できていないため、合計は書かない。</p>
<h2>読み替えのときに気をつけること</h2>
<ul class="check">
<li>「1名あたり」の条件人数は2名とは限りません。この28軒でも4名条件が3軒、5名条件が4軒あります。人数が条件より少ないと、1名あたりの金額自体が上がります。</li>
<li>公式が合計を別に書いている宿もあります（MUSIROは2名合計35,000円〜と明記）。1名料金を機械的に掛ける前に、合計表示がないか確かめてください。</li>
<li>記念プランの換算2軒（大洗パークホテル／箱根風雅）は発表時点の金額です。予算の判定には使わず、現行料金は予約先で確認してください。</li>
<li>料金の単位全般の読み方は<a href="price-guide-sauna-rooms.html">サウナ付き客室の料金の見方</a>、料金が分かってそのまま予約できる宿は<a href="price-and-booking-sauna-rooms.html">料金が分かって、そのまま予約できるサウナ付きの宿</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'料金が1名あたり表示のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
for slug,h1,desc in [
 (SLUG1,H1_1,'特集。サウナ付きの客室・棟が1室だけ（またはごく少数）と公式確認できた11軒だけを集めました。最上階の1室、全33室中1室、全5棟のうち1棟だけの薪サウナまで、部屋名つきで紹介します。'),
 (SLUG2,H1_2,'特集。料金が「1名あたり表示」の28軒だけを集め、公式の条件人数での合計目安に読み替えて金額帯に並べました。合計を確定できない2軒は分けて明記しています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
        sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
        s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
