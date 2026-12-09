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

SLUG1='price-reference-sauna-rooms'
TITLE1='料金が「参考表示」のサウナ付きの宿23軒｜発表・記念プラン・Price Rangeの読み方'
H1_1='料金が「参考表示」のサウナ付きの宿23軒 — 数字はあるのに、予算検索に入れていない宿'
DESC1='掲載265軒のうち、公式に金額は出ているのに単位や条件が予算比較と揃わず「参考表示」に留めている23軒だけを紹介。公式Price Range型2軒、公式の予約表示・料金表記型8軒、運営発表型8軒、記念プラン型4軒、完成発表型1軒に分け、なぜ予算フィルタの対象外なのかまで開示しています。'
BODY1="""<p class="meta">この特集の23軒は、公式情報に金額が出ているのに、当サイトの予算検索（単位と条件が揃った60軒だけが対象）の対象外にしている宿です（2026年12月9日時点）。金額そのものは公式確認済みですが、出どころが発表・記念プラン・幅のある料金帯のため、最安の横並び比較には使っていません。ここでは出どころの種類ごとに分けて、そのまま書きます。</p>
<p class="lead">夜の予定を立てながら宿のページを開くと、金額は目に入るのに「これは1人分か、部屋分か、期間限定か」がすぐには分からないことがある。発表の数字、記念プランの数字、幅を持たせた料金帯。どれも嘘ではない代わりに、読み方を間違えると予算の見積もりがずれる。この23軒は、その「読み方が要る数字」を持つ宿だけを集めた。</p>
<h2>公式Price Range型 2軒 — 幅そのものが公式の答え</h2>
<p><a href="../hotel/dandan-yokoze.html">DANDAN</a>（埼玉・横瀬町）は公式のPrice Rangeが32,000円〜110,000円。季節と棟で幅が出ることを、宿側が最初から幅で示している形だ。下限だけを「最安」として切り取ると実態とずれるため、参考表示にしている。</p>
<p><a href="../hotel/kanoa-yamanakako.html">KANOA THE VILLAS 富士山中湖</a>（山梨・山中湖村）も公式Price Rangeで50,000円〜200,000円と幅が大きい。ヴィラのタイプ差がそのまま金額の幅になっていると読むのが自然で、予約画面で泊まりたい棟を選んでから総額を見る宿だ。</p>
<h2>公式の予約表示・料金表記型 8軒 — 数字は現行だが単位がまちまち</h2>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（大分・別府）は公式予約のプラン一覧に10,000円〜／名（税込・素泊まり、お部屋おまかせプラン）が出ている。1名あたりの表示なので、2名なら単純に倍とは限らない点に注意したい。別府・扇山の麓で、朝いちばんの熱から一日を始める読み方になる数字だ。</p>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川・新横浜）は公式予約表示でサウナ付きシングル11,200円〜。シングルの金額としては読みやすいが、他の宿の1室・1棟の金額と同列には並べていない。新横浜の夜に、ひとりで熱へ入る使い方を想像すると、この数字の軽さが見えてくる。</p>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>（静岡・熱海）は公式予約表示で素泊まり26,400円〜。予約画面に出る現行の数字ではあるものの、単位の明記が弱く、予算帯への振り分けは見送っている。</p>
<p><a href="../hotel/lien-tono.html">Lien遠野</a>（岩手・遠野）は公式に1泊2名まで26,000円と出ている。ただしサウナ小屋の体験は別料金で、熱まで含めた総額はこの数字より上がる。条件を隠さず書くと、こういう宿だ。熱の分を別に足してから判断するのが、この宿を選ぶときのポイントになる。</p>
<p><a href="../hotel/ohtaya-toba.html">旅館大田家 HEALING STAY</a>（三重・鳥羽）は公式の1泊2食24,500円／人〜。食事付きの1名あたり表示で、素泊まりの宿とは土台が違う。相差の海のそばで、夕食と朝食まで含めて読む数字だ。</p>
<p><a href="../hotel/grappa-namerikawa.html">Namerikawa Granvilla Grappa</a>（富山・滑川）は運営の公式予約サイトに24,800円〜／名（素泊まり・2名利用時）。2名利用なら49,600円〜が1棟の目安になるが、表示の単位はあくまで1名あたりだ。滑川の夜に棟を2人で使う計算として読んでほしい。</p>
<p><a href="../hotel/sengokuhara-cocon.html">仙石原古今</a>（神奈川・箱根仙石原）は公式の客室料金表記でフォレストビュースイート72,000円〜。客室ページに出ている数字で、プランごとの変動は別にある。</p>
<p><a href="../hotel/sss-katsuura.html">SSS</a>（千葉・勝浦）は公式に4名まで100,000円〜〔+TAX〕。税が別表記のため、税込で比べる予算検索には入れていない。勝浦の海へ出る前の予算立てでは、税込みに直してから比べたい数字だ。</p>
<h2>運営発表型 8軒 — 発表時点の数字として読む</h2>
<p><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>は運営発表の客室価格で29,000円〜（2026年12月6日確認）。大淀川沿いで全室が川の景色を見る宿だ。<a href="../hotel/enishi-nara-sanjo.html">えにし 奈良三条</a>は運営会社の公式発表で40,000円から。<a href="../hotel/hotel-nansui.html">hotel nansui</a>（高知）は開業時発表の75,000円〜／泊（1室2名）で、開業から時間が経った分だけ現行性の割り引きが要る。</p>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>（千葉・鴨川）は運営発表でスタンダード35,000円〜、<a href="../hotel/rakuten-villa-kusatsu.html">Rakuten STAY VILLA 草津温泉</a>（群馬・草津）はC・Dタイプ50,000円〜（Bタイプ75,000円〜／Aタイプ125,000円〜）と、タイプ別の発表がある。タイプが決まれば読みやすい数字だ。</p>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟・十日町）は運営発表で4名利用時1名17,069円〜。人数条件が付いた1名あたり表示なので、泊まる人数で総額の組み立てが変わる。十日町の里山で過ごす夜を、人数で割って読む数字だ。</p>
<p><a href="../hotel/glamday-yamanofumoto.html">GLAMDAY STYLE HOTEL SUITE 山ノ麓</a>（長野・軽井沢）は運営発表の190,000円〜、<a href="../hotel/crystal-villa-shirahama-parkside.html">クリスタルヴィラ白浜パークサイド</a>（和歌山・白浜）は運営会社公式発表で1泊200,000円〜／棟（約20〜30万円・時期により異なる）。どちらも発表の数字であり、予約画面の総額とは別物として読んでほしい。</p>
<h2>記念プラン型 4軒 — 期間が過ぎれば数字も変わる</h2>
<p><a href="../hotel/hakone-fuga.html">箱根風雅</a>（神奈川・箱根仙石原）は記念プラン35,640円〜／1名（運営発表）。<a href="../hotel/oarai-park-hotel.html">大洗パークホテル</a>（茨城・大洗）も記念プラン24,750円〜／1名だ。記念プランは「今その金額で出ているプランがある」ことの証明にはなっても、通常期の最安とは言えない。</p>
<p><a href="../hotel/kitanokaze-saryo.html">きたの風茶寮「しおん」</a>（神奈川・箱根仙石原）は新設記念プランで2名1室125,000円から（公式発表・2食付・税サ込）。条件まで揃った発表だが、記念プランである以上は参考表示に留める。</p>
<p><a href="../hotel/onesuite-the-grand.html">One Suite THE GRAND プールヴィラスイート</a>（沖縄・古宇利島）は開業記念プラン1室1泊149,300円〜（運営発表）。開業記念の数字は、開業から離れるほど現行の予約画面と差が出やすい。</p>
<h2>完成発表型 1軒 — いちばん割り引いて読む数字</h2>
<p><a href="../hotel/fuji-seiran.html">富士青藍</a>（静岡・沼津 戸田）は360,000円〜／室（税込・夕朝食付）で、出どころは運営会社の2025年5月完成発表の宿泊料金だ。完成発表は宿が開く前の数字のため、この23軒の中でもいちばん割り引いて読む必要がある。実際の予約は公式の予約画面で確かめてほしい。</p>
<h2>この23軒の使い方</h2>
<ul class="check">
<li>予算で絞りたい場合は、単位と条件が揃った60軒だけを対象にした<a href="price-and-booking-sauna-rooms.html">料金が分かって、そのまま予約できる特集</a>と<a href="price-guide-sauna-rooms.html">料金の見方ガイド</a>を先にどうぞ。この23軒は予算フィルタには入っていません。</li>
<li>参考表示の宿にも予約導線がある宿は18軒あります。気になる宿は施設ページから予約画面へ進み、日程を入れた総額で判断してください。</li>
<li>発表・記念プランの数字は、確認日からの経過でも変わります。当サイトでは公式に新しい数字が確認できた時点で、参考表示から通常の料金確認へ移します。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'料金が「参考表示」のサウナ付きの宿',BODY1)

SLUG2='capacity-unconfirmed-sauna-rooms'
TITLE2='定員が公式に出ていないサウナ付きの宿15軒｜人数検索に出てこない理由と聞き方'
H1_2='定員が公式に出ていないサウナ付きの宿15軒 — 人数だけは、宿に聞いてほしい宿'
DESC2='掲載265軒のうち、サウナの形は公式に確認できたのに客室の定員（最大収容人数）の数字が公式に出ていない15軒だけを紹介。一棟・敷地内専用5軒と専用・貸切10軒に分け、人数指定の検索で表示されない理由と、予約前に聞くべき2つの質問（泊まれる人数／サウナに同時に入れる人数）までまとめました。'
BODY2="""<p class="meta">この15軒は、サウナの形は公式情報で確認できているのに、対象客室の定員（最大収容人数）の数字が公式サイト・公式予約のどこにも出ていない宿です（2026年12月9日時点）。当サイトの人数指定の検索では、人数が確認できていない宿は表示しない決まりのため、この15軒は人数で絞ると出てきません。無いことにしているのではなく、数字を持っていないことを先に書きます。</p>
<p class="lead">家族や友人との旅支度で最初に決めるのは、たいてい人数だ。ところが一棟貸しの小さな宿ほど、公式の案内に「何名まで」と書いていないことがある。サウナ小屋の形も、水風呂の有無も分かるのに、人数の行だけが空いている。この15軒は、その空欄を空欄のまま並べたリストだ。</p>
<h2>一棟・敷地内専用 5軒 — 小さい宿ほど数字が出ていない</h2>
<p><a href="../hotel/hitaru-ishibashitei.html">hitaru 石橋邸</a>（広島・北広島町）は蔵を改めたHARVIAのサウナと専用水風呂がある一棟の宿で、宿泊定員の数字は公式に出ていない。<a href="../hotel/kurashi-ine-ohara.html">くらし伊根大原</a>（京都・伊根町）はバレルサウナのある一棟貸しで、水風呂と定員の両方が確認中だ。</p>
<p><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>（香川・高松市庵治町）は砂浜まで徒歩1分の一棟ヴィラで、定員と水風呂が確認中。<a href="../hotel/namiji-notta.html">古宿 なみ路／サウナ Notta</a>（島根・松江 大根島）はフィンランド式の薪焚きサウナで、サウナの利用は宿泊とは別予約の形。人数の前に、まず予約の形が違う宿だ。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI by SETO CLAS</a>（香川・高松市庵治町）は一棟貸しで、冷まし方はプールでクールダウンする形が確認できている。同じ庵治町の2軒でも、サウナと水の形はここまで違う。</p>
<h2>専用・貸切 10軒 — ホテル型でも人数の行が空く</h2>
<p><a href="../hotel/giraffe-nakasu-haku.html">hotel Giraffe Nakasu 白</a>（福岡・中洲）は館内併設のプライベートサウナと天然水・湧水の水風呂が確認できている一方、客室定員の数字は公式に出ていない。<a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>（大阪・大阪港）は屋上のテントサウナで、冷まし方は冷水シャワーのみと明記されている。割り切りの形は分かっても、人数は分からない。</p>
<p><a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>（徳島・鳴門）は海辺のテントサウナがオプションで付く形。<a href="../hotel/ohtaya-toba.html">旅館大田家 HEALING STAY</a>（三重・鳥羽）はフィンランド式のプライベートサウナがあり、料金は公式に1泊2食24,500円／人〜と出ているのに、定員の上限は出ていない。数字の出方が項目ごとに違う例だ。</p>
<p><a href="../hotel/oyu-kaike.html">おーゆホテル</a>（鳥取・皆生温泉）は併設のプライベートサウナと専用水風呂があり、<a href="../hotel/sakura-garden-hotel-osaka.html">SAKURA GARDEN HOTEL</a>（大阪・桜ノ宮）は館内のプライベートサウナ型。どちらも定員の公式数値はない。</p>
<p><a href="../hotel/the-hive-tateyama.html">The Hive</a>（富山・立山）は土の中のサウナホテルと銘打つ貸切サウナ型で、複合プランにだけ人数の表示があり、対象プランの定員とは特定できなかった。<a href="../hotel/totonoi-base-hiroshima.html">TOTONOI BASE HIROSHIMA</a>（広島駅徒歩圏）は全10室に客室備え付けのプライベートサウナがある形で、水風呂と定員が確認中だ。</p>
<p><a href="../hotel/ume-yamazoe.html">ume, yamazoe</a>（奈良・山添村）はアウトドアのフィンランド式サウナを時間枠で貸し切る形で、専用水風呂は確認できている。<a href="../hotel/y-hotel-hiroshima.html">Y-HOTEL</a>（広島市）はRoom.51・54の2室だけサウナが無料で使える形で、対象客室の定員は公式に出ていない。</p>
<h2>予約前に聞くのは、この2つ</h2>
<ul class="check">
<li>「対象の部屋・棟には最大で何名まで泊まれますか」— 宿泊定員そのもの。添い寝の扱いが分かれば、なお正確になります。</li>
<li>「サウナには同時に何名まで入れますか」— 泊まれる人数とサウナに入れる人数は別です。貸切型では時間枠の長さも一緒に聞くと、滞在の組み立てが決まります。</li>
<li>人数が決まっている旅なら、定員まで公式に確認できている宿から選ぶほうが速いです。人数別の入口は<a href="two-person-sauna-rooms.html">2人特集</a>や<a href="family-group-sauna-rooms.html">家族・グループ特集</a>、外気浴の確認状況の読み方は<a href="outdoor-air-bath-guide.html">外気浴の見方ガイド</a>にまとめています。</li>
<li>当サイトでは、公式に定員の数字が確認できた時点でこのリストから外し、人数検索にも反映します。推測で数字を埋めることはしません。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'定員が公式に出ていないサウナ付きの宿',BODY2)

def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

# --- top index.html ---
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG1 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG1}.html">{H1_1}</a></h3><p>テーマ特集。公式に金額は出ているのに単位や条件が予算比較と揃わず「参考表示」に留めている23軒だけを集めました。Price Range型、公式の予約表示型、運営発表型、記念プラン型、完成発表型に分け、なぜ予算フィルタの対象外なのかまで開示しています。</p></div>\n'
    sec=s.find('特集（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）', 1)
    print('top feature card added')
if SLUG2 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG2}.html">{H1_2}</a></h3><p>ガイド。サウナの形は公式に確認できたのに客室の定員の数字が公式に出ていない15軒だけを集めました。人数指定の検索で表示されない理由と、予約前に聞くべき2つの質問（泊まれる人数／サウナに同時に入れる人数）をまとめています。</p></div>\n'
    sec=s.find('選び方・入り方ガイド（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'選び方・入り方ガイド（(\d+)本）', 1)
    print('top guide card added')
io.open(p,'w',encoding='utf-8').write(s)

# --- articles/index.html: pre-add to correct sections (sync script recounts) ---
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,title,desc,cat in [(SLUG1,TITLE1,DESC1,'特集'),(SLUG2,TITLE2,DESC2,'選び方・入り方ガイド')]:
    if slug+'.html' in s: continue
    card=f'<div class="card"><h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p></div>'
    sec=re.search(r'(<section[^>]*>\s*<h2 class="read-cat">'+re.escape(cat)+r'（\d+本）</h2>.*?)(</section>)', s, re.S)
    assert sec, 'section '+cat
    s=s[:sec.start(2)]+'\n'+card+s[sec.start(2):]; added+=1
if added: io.open(p,'w',encoding='utf-8').write(s)
print('articles/index cards added:', added)
