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

# ---------- Article 1: laundry ----------
SLUG1='laundry-sauna-rooms'
TITLE1='洗濯機・ランドリーのあるサウナ付きの宿7軒｜連泊の水着とタオルを乾かせる一棟貸し'
H1_1='洗濯機・ランドリーのあるサウナ付きの宿7軒 — 2泊目も、乾いた水着で熱に入る'
DESC1='掲載265軒のうち、洗濯機・乾燥機・ランドリールームが公式情報で確認できた7軒だけを紹介。全軒が一棟貸しで、乾燥までできる宿と洗濯機だけの宿を分けて明記しました。連泊でサウナに入り続けるための実用特集です。'
BODY1="""<p class="meta">掲載は、洗濯機・乾燥機・ランドリールームのいずれかが、その宿の公式情報（施設提供情報・ホスト提供情報・運営発表を含む）で確認できた7軒だけです（2026年12月9日時点）。全軒が一棟貸し・ヴィラ型で、ホテル型の客室サウナ宿にはコインランドリーの明記がある宿がなかったため、今回は一棟貸しだけの特集になりました。</p>
<p class="lead">2泊目の朝、昨夜の水着はまだ湿っている。乾いたタオルで体を拭き、洗い立ての水着に着替えて、もう一度サウナの扉を開ける。連泊の気持ちよさは、熱の質だけでなく、洗って乾かせるかどうかで決まる部分が大きい。</p>
<h2>洗濯機と乾燥機が両方ある — YUTORIBASTAY ATAMI（静岡・熱海）</h2>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>は、サウナメーカーVanwaves直営の92㎡・3DK一棟貸し（最大8名）で、キッチン（ガス）と洗濯機・乾燥機を備える。サウナはHUUMの電気ストーブで85〜90℃、陶器の浴槽が水風呂だ。利用時間は7:00〜21:00と決まっているから、洗濯は夜のうちに回しておく段取りが合う。料金は1棟40,000円から（運営会社の開業発表）。駅から徒歩約10分という立地も、連泊中の買い出しに効いてくる。</p>
<h2>ランドリールームごと付く — Lentement（兵庫・淡路島）</h2>
<p><a href="../hotel/lentement-awaji.html">Lentement</a>は1日1組・最大6名の一棟貸しで、キッチンに加えてランドリールームまで独立して付く。サウナは母屋と別棟の独立型サウナルームにHARVIAが入り、セルフロウリュができる。岩盤浴と室内ジャグジーまであるため、濡れる場面が多い滞在ほど、洗える場所のありがたみが増す。水風呂の明記は施設情報で確認できていない点だけ、先に断っておく。</p>
<h2>洗濯乾燥機＋天然温泉の内風呂 — 旅の邸宅 アークウッドテラス（宮城・蔵王）</h2>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>は約155㎡・最大9名のコテージで、キッチン（IH）と洗濯乾燥機を備える。内風呂は天然温泉のヒノキ浴槽、露天風呂もある。ただしサウナ小屋が使えるのはサウナ専用プランの予約者だけという条件付きだ。料金は53,740円〜／棟（2名利用時・サウナ付きプラン、公式予約サイト）。タオルは連泊でも1人1セットが基本と公式に出ているから、洗濯乾燥機の存在がそのまま快適さに直結する。</p>
<h2>ドラム式洗濯機のある3軒 — 八ヶ岳と庵治の2軒</h2>
<p><a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>は81㎡・最大8名の一棟貸しで、ドラム式洗濯機と大画面シアター、屋外BBQ設備を持つ。サウナはHARVIAのヒーターが入る浴室のプライベートサウナで、窓の先に八ヶ岳の山並みが広がる。水風呂とロウリュの明記は運営発表で確認できていない。<a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>は定員6名・1日1組のヴィラで、ドラム式洗濯乾燥機に加えてキッチンとBBQセットまでそろう。屋外サウナは80〜100℃（ホスト案内）で水着着用、冷まし先は温水ではない屋外プールだ。<a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>も同じ庵治の定員8名ヴィラで、ドラム式洗濯乾燥機とキッチン一式、ドッグランまで付く。2階のプライベートサウナから海が見える一方で、水風呂の明記はない。犬と一緒の連泊では、洗える設備の有無が荷物の量を左右する。</p>
<h2>洗濯機だけの1軒 — MARINE BASE AWAJI（兵庫・淡路島）</h2>
<p><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>は2〜6名の一棟貸しで、キッチンと洗濯機を備える。乾燥機の明記はないため、乾かす工程はバルコニーの海風に頼る形になる。中庭のバレルサウナが棟専用で、チェックアウトは10:30と淡路島の1棟貸しでは少し遅め。水風呂とロウリュは施設ページで確認できていないので、熱のあとの段取りは予約前に聞いておきたい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>洗剤の用意があるかは宿ごとに違います。この特集では洗剤まで確認できた宿がないため、持参が無難です。</li>
<li>乾燥機まで付くのは熱海・蔵王・庵治の2軒（AJI／CLOVER）の計4軒、ランドリールーム型が淡路のLentement、洗濯機だけがMARINE BASE AWAJIとA-Frame八ヶ岳（ドラム式洗濯機の明記）です。</li>
<li>キッチンまで含めて連泊向きに選びたい場合は<a href="kitchen-sauna-rooms.html">キッチンのある宿の特集（14軒）</a>と重ねて読めます。</li>
<li>チェックアウトが遅い宿は<a href="late-checkout-sauna-rooms.html">チェックアウト11時以降の特集（13軒）</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'洗濯機・ランドリーのあるサウナ付きの宿',BODY1)

# ---------- Article 2: poncho / hat ----------
SLUG2='poncho-hat-sauna-rooms'
TITLE2='サウナポンチョ・ハットが用意されているサウナ付きの宿8軒｜手ぶらで外気浴へ出られる宿'
H1_2='サウナポンチョ・ハットが用意されている宿8軒 — 水風呂のあと、羽織るものがある'
DESC2='掲載265軒のうち、サウナポンチョまたはサウナハットの用意・貸し出しが公式情報で確認できた8軒だけを紹介。両方そろう3軒、ポンチョのみ3軒、ハットのみ2軒に分け、持参が必要な宿は分離して開示しました。'
BODY2="""<p class="meta">掲載は、サウナポンチョまたはサウナハットの用意・貸し出しが、その宿の公式情報で確認できた8軒だけです（2026年12月9日時点）。「用意あり」「貸し出しあり」「備品」「無料」といった宿側の言葉が出ている宿に限っています。逆に、ポンチョの持参を求めている宿が1軒あり、末尾で分けて開示しました。</p>
<p class="lead">水風呂を出て、濡れた体のまま椅子に座る。ポンチョを頭からかぶれば、風が当たっても冷えすぎない。ハットをかぶれば、熱い天井の下でも髪と耳が守られる。道具が宿に用意されているかどうかは、到着して最初の1セットで効いてくる。</p>
<h2>ポンチョとハットが両方そろう3軒</h2>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">HOTEL hisoca ikebukuro</a>は全32室にドライまたはミストのサウナブースが付くホテルで、サウナハット・サウナポンチョの貸し出しがある。ドライ側はセルフロウリュができ、水風呂は大型バスの冷水浴で、氷の提供まである。池袋駅から徒歩2分という街中の宿で、手荷物を増やさずに道具がそろう意味は大きい。<a href="../hotel/higenos-gujo.html">Higenos</a>は郡上の一棟貸し（1日1組・定員4名）で、ポンチョ・ハット・アロマオイル・インフィニティチェアが無料と公式予約に明記されている。サウナはHARVIA CILINDRO 6、水風呂は川の水を引いた天然の水風呂だ。料金は50,000円〜／2名（公式予約表示）。<a href="../hotel/yumotoso-kurokawa.html">湯本荘</a>は黒川温泉のサウナ付き特別室2室（かえで・さくら）の宿で、サウナハット・ポンチョ等の専用アメニティが用意される。セルフロウリュは選べるフレグランス付きで、水風呂も備わる。</p>
<h2>ポンチョの用意がある3軒</h2>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>のプライベートサウナ設置客室には、サウナポンチョが備品として付く。ストーブはHARVIA製でセルフロウリュができ、水風呂はチラー付きという本格派だ。<a href="../hotel/rosh-nankoku.html">ROSH</a>は高知・南国の古民家一棟貸し（1日1組・最大6名）で、タオル・サンダル・ポンチョは宿の用意がある。ただしサウナは水着着用で、水着そのものは持参が必要になる。サウナは土で作られたアースバッグサウナで、浴槽はなくシャワーのみの作りだ。<a href="../hotel/cymbals-iwaizumi.html">CYMBALS</a>は岩手・岩泉のリゾートで、アメニティにサウナポンチョとサウナマットが入っている。サウナ付きは客室andtime（室内サウナ）とグランピング2タイプ（バレルサウナ）だけという対象の線引きも、公式のお部屋ページで確認できる。</p>
<h2>ハットの用意がある2軒</h2>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>のサウナスイート（1日1組・83㎡・最大8名）では、サウナハットやバスローブが用意される。サウナはフィンランド式とモリス式を組み合わせたハイブリッドで、水風呂は深めのバイブラ機能付きだ。<a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>のサウナ付きスイート（70㎡・68㎡）にも、サウナハット等の備品が公式に案内されている。深さ90cmの水風呂と冷水シャワーまで付く。同じブランドの2軒がどちらもハットを用意している点は、選び方の目印になる。</p>
<h2>分離掲載 — ポンチョは持参側の1軒</h2>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>は山梨・韮崎の一棟貸しで、水着とポンチョは利用者側で用意する形と公式サイトに出ている。用意ありの宿とは逆の条件なので、本編には数えていない。サウナはHarvia Cilindro 6で、タイル張りの水風呂は暖かい季節で約15℃、Rentoのサウナアロマの用意はある。持参さえすれば道具の心配がなくなる宿として、ここは正直にそう書いておく。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>貸し出し（hisoca）か備え付け（舞子ビラ・CYMBALS）か無料明記（Higenos）かで、言葉の出方は宿ごとに違います。サイズや枚数の指定があるかは予約前に確認を。</li>
<li>水着の要否は別軸です。ROSHは水着持参が前提で、ポンチョの用意とは切り分けて読んでください。水着で入れる宿は<a href="swimsuit-sauna-rooms.html">水着で入るサウナの特集（7軒）</a>にもまとめています。</li>
<li>道具よりも熱と水で選びたい場合は<a href="trio-confirmed-sauna-rooms.html">水風呂・ロウリュ・外気浴の3点特集（42軒）</a>からどうぞ。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'サウナポンチョ・ハットが用意されている宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

# --- top index.html ---
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [
  (SLUG1,H1_1,'テーマ特集。洗濯機・乾燥機・ランドリールームが公式確認できた7軒だけを集めました。全軒一棟貸しで、乾燥までできる宿と洗濯機だけの宿を分けて明記しています。連泊で入り続けるための実用特集です。'),
  (SLUG2,H1_2,'テーマ特集。サウナポンチョまたはサウナハットの用意・貸し出しが公式確認できた8軒だけを集めました。両方そろう3軒、ポンチョのみ3軒、ハットのみ2軒に分け、持参が必要な宿は分離して開示しています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec=s.find('特集（'); i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'特集（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)

# --- articles/index.html ---
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
def add_card(s, slug, title, desc, cat_label):
    if slug+'.html' in s: return s
    card=f'<div class="card"><h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p></div>'
    sec=re.search(r'(<section aria-label="'+re.escape(cat_label)+r'">.*?)(</section>)', s, re.S)
    assert sec, cat_label
    return s[:sec.start(2)]+'\n'+card+s[sec.start(2):]
s=add_card(s, SLUG1, TITLE1, DESC1, '特集')
s=add_card(s, SLUG2, TITLE2, DESC2, '特集')
io.open(p,'w',encoding='utf-8').write(s)
print('articles/index updated')
