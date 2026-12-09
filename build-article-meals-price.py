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

# ---------- 1. 素泊まりの最安が公式確認できる宿 18軒 ----------
SLUG1='room-only-price-sauna-rooms'
TITLE1='素泊まりの料金が公式に確認できるサウナ付きの宿18軒｜食事なしの最安で比べる'
H1_1='素泊まりの料金が公式に確認できるサウナ付きの宿18軒 — 食事を外した金額で比べる'
DESC1='料金が公式確認できた83軒のうち、最安が「素泊まり」で出ている18軒だけを集めた。1名あたり表示は条件人数での合計に読み替え、棟・室の表示はそのまま併記。食事つきプランの金額と混ぜず、熱と水だけに払う夜の金額として比べられる一覧。'
BODY1="""<p class="meta">料金が公式に確認できた83軒のうち、最安の金額が「素泊まり」で表示されているのは18軒です（2026年12月9日時点）。食事つきの金額と並べると比べ方を間違えるため、この18軒だけを切り分けました。1名あたり表示の宿は、公式の条件人数での合計目安も併記します。</p>
<p class="lead">夕方に着いて、近くの店で軽く食べて、部屋に戻ったらすぐサウナ。湯気に包まれて、水で冷まして、テラスで夜気を吸う。食事の時間を気にしない夜は、熱に入る回数が1回増えます。素泊まりの金額は、そういう夜の値段です。</p>
<h2>1名あたり表示の素泊まり — 10軒</h2>
<p><a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>（岩手県岩泉町）は5,500円〜／名（素泊まり・公式予約エンジンの基準価格、対象客室共通の一般プラン）。掲載中の素泊まりでは最も低い入口だ。</p>
<p><a href="../hotel/echo-yonezawa.html">ECHō</a>（山形県米沢市・滑川温泉）は10,000円〜／名（税込・素泊まり、N棟。S棟は14,000円〜／名）。棟で金額が変わる表示になっている。</p>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（大分県別府市）は10,000円〜／名（税込・素泊まり、お部屋おまかせプラン）。源泉かけ流しの湯と天然水の水風呂がある離れの宿で、最少人数の条件は公式に書かれていない。</p>
<p><a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE</a>（徳島県阿南市）は11,000円〜／名（税込・素泊まり・4名1室利用時）。4名の合計44,000円〜が目安で、2名利用の金額はこの表示からは読めない。</p>
<p><a href="../hotel/acoa-takashima.html">ACOA Takashima</a>（滋賀県高島市）は14,300円〜／名（税込・素泊まり、宿泊は2名〜）。2名の合計28,600円〜を1棟の目安として掲載している。</p>
<p><a href="../hotel/lemon-farm-glamping.html">LEMON FARM GLAMPINGしまなみ</a>（広島県尾道市・生口島）は15,400円〜／名（素泊まり・税込・5名1室利用時、サウナ付き最安のサウナパノラマドーム）。5名の合計77,000円〜が目安になる。</p>
<p><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（山口県下関市）は16,800円〜／名（素泊まり・税込・4名1棟利用時）。4名の合計67,200円〜で、人数が減れば1名あたりは上がる前提で読んでほしい。関門の海に近い下関で、4名がドームに集まる夜の金額である。</p>
<p><a href="../hotel/moon-and-sun-atami.html">The Moon and Sun 熱海</a>（静岡県熱海市）は18,100円〜／名（5名1室利用時・素泊まり）。5名の合計90,500円〜が目安だ。熱海の夜に5名で集まって、順番に熱に入る滞在の1室ぶんの金額である。</p>
<p><a href="../hotel/soratomori.html">東道後のそらともり</a>（愛媛県松山市）は19,700円〜／名（2名1室利用時・素泊まり、スーペリアサウナ）。2名の合計39,400円〜。冷水シャワーのタイプと水風呂付きスイートは金額の読み方が違う。</p>
<p><a href="../hotel/grandome-oshino.html">グランドーム富士忍野</a>（山梨県忍野村）は21,450円〜／名（素泊まり・税込・5名1室利用時）。5名の合計107,250円〜で、シーズンで変動する。富士山の景色と森に囲まれた忍野で、5名が順番に熱に入る夜の金額だ。</p>
<p><a href="../hotel/grappa-namerikawa.html">Namerikawa Granvilla Grappa</a>（富山県滑川市）は24,800円〜／名（素泊まり・2名利用時）。2名の合計49,600円〜だ。富山湾側のグランヴィラに2名で泊まり、食事の時間を自分たちで決める夜の金額である。</p>
<p><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a>（神奈川県湯河原町）は30,800円〜／名（2名1室利用時・素泊まり・平日限定、対象はFタイプ藤村＝新館離れ・サウナ露天風呂付き客室）。2名の合計61,600円〜で、税区分は一覧に明記がない。離れの露天で湯と熱を往復する、平日の湯河原の夜の金額だ。</p>
<h2>棟・室で出ている素泊まり — 5軒</h2>
<p><a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>（福岡県糸島市）は66,000円〜／棟（素泊まり・公式）。100℃超のサウナと特注アイスバスを持つ1棟の金額だ。</p>
<p><a href="../hotel/nest-biwako.html">NEST琵琶湖</a>（滋賀県高島市）は1棟1泊68,000円〜（素泊まり・税込）。30℃の温水プールは水風呂ではないと施設ページでも明記している。</p>
<p><a href="../hotel/crystal-villa-shirahama.html">クリスタルヴィラ白浜</a>（和歌山県白浜町）は100,100円〜／棟（素泊まり・税込、サウナ付き最安はh・i棟）。棟でサウナの形が違うため、金額と棟名はセットで見てほしい。</p>
<p><a href="../hotel/crystal-villa-shirarahama.html">クリスタルヴィラ白良浜ビーチ</a>（和歌山県白浜町）は124,998円〜／棟（素泊まり・税込、最安はE棟）。白良浜側の立地まで含めた1棟の金額だ。海まで歩いて出られる白浜で、熱のあとに夜風を受ける滞在の値段である。</p>
<p><a href="../hotel/marinetopia-suite.html">マリントピア・ザ・スイート</a>（京都府・天橋立）はデラックススイート158,000円〜（税別・素泊まり・ルームチャージ制）。税別表示のため、総額は予約先で確かめる前提の金額である。天橋立のスイートで、食卓を持たずに熱と水だけを組む夜の値段として読んでほしい。</p>
<h2>単位が公式表記にない — 1軒</h2>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>（静岡県熱海市）は素泊まり26,400円〜（公式予約表示）。朝食付29,700円〜／夕朝食付41,800円〜も同じ表示に出ており、食事を足すといくら上がるかが1軒の中で比べられる。ただし金額の単位（1名か1室か）は公式表記に明記がない。</p>
<h2>素泊まりで比べるときの注意</h2>
<ul class="check">
<li>この18軒でも単位は3通りあります（1名あたり12軒／棟・室5軒／単位明記なし1軒）。金額の大小だけで並べ替えず、条件人数での合計に読み替えてから比べてください。</li>
<li>素泊まりは「食事がない」ではなく「食事の時間を自分で決められる」契約です。周辺の飲食店が公式に確認できない宿では、到着前に食べる場所を決めておくのが安全です。</li>
<li>食事つきの金額で比べたい場合は<a href="meals-included-price-sauna-rooms.html">食事つきの料金が公式に確認できるサウナ付きの宿</a>、単位全般の読み方は<a href="price-guide-sauna-rooms.html">サウナ付き客室の料金の見方</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'素泊まりの料金が確認できるサウナ付きの宿',BODY1)

# ---------- 2. 食事つきの料金が公式確認できる宿 11軒 ----------
SLUG2='meals-included-price-sauna-rooms'
TITLE2='食事つきの料金が公式に確認できるサウナ付きの宿11軒｜朝食・2食込みの金額で比べる'
H1_2='食事つきの料金が公式に確認できるサウナ付きの宿11軒 — 食卓まで含めた1泊の金額'
DESC2='料金が公式確認できた83軒のうち、最安に朝食または夕朝食が含まれている11軒だけを集めた。2食付き6軒と朝食付き5軒に分け、発表時点の金額と記念プランはその性格を明記。素泊まりの金額とは混ぜず、食卓まで含めた1泊として比べる一覧。'
BODY2="""<p class="meta">料金が公式に確認できた83軒のうち、最安の金額に食事が含まれているのは11軒です（2026年12月9日時点）。夕朝食・2食付きが6軒、朝食付き（朝食のみ含む）が5軒。素泊まりの最安とは性質が違うため、切り分けて紹介します。発表時点の金額と期間限定の記念プランは、その旨を各軒に明記しました。</p>
<p class="lead">チェックインして、まず夕食前に1回。食卓で地のものを食べて、少し休んで、夜にもう1回。朝は湯気の立つ朝食の前に、短く熱に入る。食事つきの1泊は、サウナの入り方が食卓を軸に組み上がります。その設計まで含めた金額です。</p>
<h2>夕朝食・2食付き — 6軒</h2>
<p><a href="../hotel/ohtaya-toba.html">旅館大田家</a>（三重県鳥羽市・相差）は1泊2食24,500円／人〜（公式）。相差の海の幸の食事とセットの宿だが、対象客室の2名利用条件は公式に確認できていないため、合計は書かない。</p>
<p><a href="../hotel/mifuneyama-rakuen.html">御船山楽園ホテル</a>（佐賀県武雄市）は39,930円〜／名（1泊2食の参考料金、対象は本館サウナ付新客室205・206）。2名では79,860円〜が目安だ。庭園の老舗旅館で、2食と庭の景色まで含めた金額として読んでほしい。</p>
<p><a href="../hotel/housen-ruri.html">グランディア芳泉「瑠璃」</a>（福井県あわら市）は41,800円／名（1泊2食・2名利用時、運営発表）。2名の合計83,600円〜。あわら温泉の湯と2食まで含めた金額だ。</p>
<p><a href="../hotel/koshikano-onsen-glamping.html">こしかの温泉</a>（鹿児島県霧島市）は44,000円〜（1室2名・夕朝食付・税込）。サウナ付きは温泉旅館グランピングとスイートグランピングの2タイプのみで、対象外のタイプと取り違えないよう注意が要る。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮「しおん」</a>（神奈川県箱根町・仙石原）は新設記念プランで2名1室125,000円から（公式発表・2食付・税サ込）。2026年10月に新設された1室限定の客室で、スカイテラスに客室サウナと専用水風呂がある。</p>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回</a>（栃木県那須町）は127,500円〜／名（1泊2食・2名1室利用時、対象は戸建て客室「其の十」）。2名の合計255,000円〜が目安だ。八溝杉のサウナ室と地下水13〜15℃の水風呂を持つ戸建てに、2食付きで泊まる金額である。</p>
<h2>朝食付き — 5軒</h2>
<p><a href="../hotel/minamikan-matsue.html">皆美館</a>（島根県松江市）は28,160円〜／名（2名1室利用時・1泊朝食付、対象はスパ・スイート「滔々」）。2名の合計56,320円〜。プラン一覧に税込・税別の明記はない。</p>
<p><a href="../hotel/suigan-honkan.html">翠巌 本館</a>（北海道・定山渓）は45,100円〜／名（2名1室利用時・税込・朝食のみ、対象は露天風呂＆サウナ付客室101号室）。2名の合計90,200円〜だ。</p>
<p><a href="../hotel/hotel-ao-kanazawa.html">HOTEL AO KANAZAWA</a>（石川県金沢市）は67,800円〜／室（1室2名利用時・朝食付き）。開業2周年記念プランで、宿泊対象期間は2026年9月1日〜2027年2月28日。当該発表に税込の明記はない。</p>
<p><a href="../hotel/otanisanso.html">大谷山荘</a>（山口県長門市・長門湯本温泉）は90,200円〜／名（2名1室利用時・1泊朝食付ショートステイ、対象は大谷山荘スイート）。2名の合計180,400円〜。プラン一覧に税込・税別の明記はない。</p>
<p><a href="../hotel/fuji-seiran.html">富士青藍</a>（静岡県沼津市戸田）は360,000円〜／室（税込・夕朝食付、お一人あたり180,000円〜・2名〜）。運営会社の2025年5月完成発表の金額で、発表時点の価格として読んでほしい。</p>
<h2>食事つきで比べるときの注意</h2>
<ul class="check">
<li>同じ「食事つき」でも、夕朝食まで含む6軒と朝食だけの5軒では夕食の分だけ金額の意味が違います。帯で比べる前に、含まれている食事の回数をそろえてください。</li>
<li>記念プランと発表時点の金額が3軒あります（金沢＝期間2027年2月28日まで／箱根＝新設記念／富士青藍＝2025年5月の完成発表）。現行料金は予約先での確認が前提です。</li>
<li>食事なしの最安で比べたい場合は<a href="room-only-price-sauna-rooms.html">素泊まりの料金が公式に確認できるサウナ付きの宿</a>、料金が分かってそのまま予約できる宿は<a href="price-and-booking-sauna-rooms.html">料金が分かって、そのまま予約できるサウナ付きの宿</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'食事つきの料金が確認できるサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
for slug,h1,desc in [
 (SLUG1,H1_1,'特集。最安が「素泊まり」で公式確認できた18軒だけを集めました。1名あたり表示は条件人数での合計に読み替え、食事つきの金額とは混ぜずに比べます。'),
 (SLUG2,H1_2,'特集。最安に朝食または夕朝食が含まれている11軒だけを集めました。2食付き6軒と朝食付き5軒に分け、発表時点・記念プランの金額はその性格を明記しています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
        sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
        s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
