#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='aroma-loyly-sauna-rooms'
TITLE='香りのあるロウリュができるサウナ付きの宿16軒｜選べる香りと土地の香り'
DESC='ロウリュに香りが付くサウナ付きの宿16軒を紹介。アロマ水が約20種の木更津、チェックイン時に香りを選ぶ新横浜、茶アロマの嬉野、かぼすの香りの日田、オリーブの淡路など、香りの出どころが公式で確認できた宿だけを集めました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"香りのあるロウリュができるサウナ付きの宿16軒 — 選べる香りと土地の香り","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"香りのあるロウリュができるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 香りのあるロウリュができるサウナ付きの宿</p>
<h1>香りのあるロウリュができるサウナ付きの宿16軒 — 選べる香りと土地の香り</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、ロウリュに使う水やオイルに香りがあることを公式情報で確認できたサウナ付きの宿16軒だけです（2026年12月8日時点）。香りの種類が選べる宿、その土地の素材を使う宿、アロマ水やオイルで蒸気を立てる宿の3つに分けました。アロマの用意はあってもロウリュの可否が公式で取れていない宿は、末尾に分けて書いています。</p>
<p class="lead">柄杓で水をかけると、熱い石から蒸気が立ち上がり、部屋の空気がふわりと変わる。無香の蒸気とは違い、香りのあるロウリュは「今日はこの香りで入る」という小さな選択が滞在に残る。誰にも会わない客室サウナだからこそ、香りまで自分の好みに寄せられるのが、この16軒の共通点だ。</p>
<h2>🌿 香りが選べる宿、4軒</h2>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉県木更津市）は全10室に最大110℃の客室サウナがあり、セルフロウリュに使うアロマ水は約20種と公式にある。選ぶ楽しさではこの特集で一番大きい。水風呂はチラー付きで10℃以下まで設定でき、バルコニーで外気浴もできる。香りで温まり、かなり冷たい水で締める。その落差がこのホテルの性格である。</p>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓）の展望サウナ付特別室は、地上45m・最上階13階から朝日岳と渓谷を望む。セルフロウリュには rento のサウナフレグランスが数種類用意され、温度は最大85℃まで調節可能だ。水風呂はテラスの15〜20℃で、チラーは使っていない。景色と香りを両方自分のタイミングで重ねられる、という点が特別室らしい。</p>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川県横浜市）は、チェックインのときにサウナアロマを選ぶ仕組みが公式に書かれている。サウナは約70〜100℃、水風呂は約17〜18℃で氷による温度調整も可能だ。駅近のビジネスホテルで、到着した瞬間に今夜の香りを決める。その手続きの軽さが、仕事帰りの一泊に合っている。</p>
<p><a href="../hotel/yumotoso-kurokawa.html">黒川温泉 旅館 湯本荘</a>（熊本県・黒川温泉）の対象は、サウナ付き特別室「かえで」「さくら」の2室だけ。セルフロウリュには選べるフレグランスが付き、水風呂と外気浴スペースも備わる。温泉地の旅館で、部屋の中だけで熱と香りと冷ましが完結する作りである。部屋数が少ない分、予約ではこの2室を名指しで選ぶことになる。</p>
<h2>🍵 その土地の香りを使う宿、5軒</h2>
<p><a href="../hotel/ureshino88.html">嬉野八十八</a>（佐賀県嬉野市）の別邸ラグジュアリースイートは、茶アロマのセルフロウリュができるプライベートサウナを持つ。お茶の産地・嬉野で、蒸気にまでお茶の香りを重ねる。水風呂があり、外気浴は庭で取る。土地の名産が部屋の体験にそのまま入ってくる例として、この特集では外せなかった。</p>
<p><a href="../hotel/yorozuya-hita.html">Ryokan &amp; Sauna Yorozuya Hita</a>（大分県日田市）は全8室がサウナスイートで、Harvia製サウナに使うのはかぼすアロマだ。水風呂はチラーで16.5℃に保たれ、外気浴はサンルーム。柑橘の香りと、温度の数字がはっきりした水風呂。日田らしい素材の使い方が、スペックの読み応えと一緒にある。</p>
<p><a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>（兵庫県・淡路島）は全4棟に専用サウナがあり、ロウリュアロマにオリーブを用意している。冷却は専用水風呂ではなくプライベートプールが案内されている点は、予約前に知っておきたい違いだ。香りも食事もオリーブで揃う棟で、島の素材に寄せた滞在になる。</p>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟県妙高市）は全9棟にプライベートサウナがあり、ロウリュはアロマ水ではなく、よもぎパックで蒸気を立てる方式を取る。水風呂には氷が入り、外気浴はテラスだ。香りの立て方そのものが他と違う。妙高の山あいで、薬草の蒸気に包まれる夜は、オイルの香りとは別の記憶に残るだろう。</p>
<p><a href="../hotel/dd-sauna-okayama.html">THE DD SAUNA</a>（岡山県岡山市）の全5室は完全個室のサウナ室で、セルフロウリュに漢方薬草水を使うと公式にある。水風呂と外気浴も備わる。香水のような香りではなく、薬草の水を熱い石にかける発想である。街中の個室で、体の内側から温めるような蒸気を試せる場所だ。</p>
<h2>💧 アロマ水とアロマオイルのロウリュ、7軒</h2>
<p><a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布</a>（東京都港区）は全11室に最高110℃のプライベートサウナがあり、セルフロウリュはアロマ水で行う。水風呂と外気浴の導線も公式で確認できた。都心の小さなホテルで、香りの蒸気まで部屋に閉じ込められる。夜遅く着いても、香りは自分の分だけ用意されている。</p>
<p><a href="../hotel/new-akan-hotel.html">ニュー阿寒ホテル</a>（北海道・阿寒湖温泉）のシャングリラ館「貴賓室」（120㎡・定員2〜6名）は完全個室のプライベートサウナを持ち、ホテルオリジナルのアロマウォーターでセルフロウリュができる。一方で水風呂と外気浴は公式に記載がない。冷ます手段はジャグジーバス側になるため、熱と香りを部屋で楽しむ部屋として読むのが正確である。</p>
<p><a href="../hotel/rusutsu-resort-wellness.html">ルスツリゾートホテル ウェルネスルーム</a>（北海道・留寿都村）の対象はウェルネスルーム スイートの客室バレルサウナで、HARVIA製ストーブにアロマオイルを使ったロウリュが可能とプラン情報にある。水風呂は五右衛門風呂スタイルで深さがあり、外にはソファとスイングベンチが置かれる。対象はこの客室タイプだけなので、プラン名の確認が要る。</p>
<p><a href="../hotel/soratomori.html">東道後のそらともり</a>（愛媛県松山市）のサウナスイート「ARCH」「MERI」にはアロマ水と音響サウナが付き、全室に温泉露天風呂がある。条件が分かれるのはスーペリアサウナで、こちらはセルフロウリュ可だが冷ますのは水風呂ではなく冷水シャワーだ。香りは両タイプにあるものの、水の形が違う。部屋タイプで滞在の組み立てが変わる宿である。</p>
<p><a href="../hotel/dandan-yokoze.html">DANDAN</a>（埼玉県横瀬町）は1日1組・3LDKの一棟に、Tylö製のフィンランド式サウナとスチームジェネレーターが備わり、ロウリュ用アロマがあると公式に書かれている。水風呂は水深1mと深く、外気浴も取れる。秩父の山あいの一棟で、香りの蒸気のあとに深い水へ沈む。その順番がはっきりしているのがいい。</p>
<p><a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>（長野県上田市）は標高約1,000mのからまつ林の中にあり、薪ストーブのフィンランド式サウナでセルフロウリュができる。設備にはアロマオイルと柄杓が含まれ、水風呂には十福の湯と同じ源泉の温泉露天風呂を使う。薪の熱にオイルの香りが乗り、冷ましは温泉。山の拠点らしい組み合わせだ。</p>
<p><a href="../hotel/higenos-gujo.html">一棟貸し sauna &amp; villa Higenos</a>（岐阜県郡上市）は1日1組・定員4名の一棟貸しで、HARVIA CILINDRO 6 のプライベートサウナでロウリュができる。公式予約にはアロマオイルやサウナハット、ポンチョが無料で揃うと明記されている。水風呂は川の水を引いた天然のもので、温冷可の浴槽もある。道具を借りる手間なく、香りまで含めて一棟に揃うのが強みである。</p>
<h2>アロマの用意はあるが、ロウリュの可否は確認中の宿</h2>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨県韮崎市）は Rento のサウナアロマの用意が公式にあるが、ロウリュの可否は公式で確認できていない。<a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>（徳島県鳴門市）も「気分に合わせて選べる」アロマの案内がある一方、ロウリュ可否の明記は確認中だ。この2軒は本編16軒に数えていない。香りで選ぶなら、予約前に施設へ確かめてほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>香りの形は宿で違います。アロマ水（西麻布・阿寒・木更津）、アロマオイル（ルスツ・上田）、パックや薬草水（妙高・岡山）では、蒸気の立ち方が変わります。</li>
<li>選べるかどうかも分かれます。種類の多さは木更津の約20種、到着時に選ぶ形は新横浜、数種類の用意は定山渓ミリオーネと黒川・湯本荘です。</li>
<li>対象の部屋が限られる宿があります。阿寒は貴賓室のみ、ルスツはウェルネスルーム スイートのみ、湯本荘は特別室2室のみです。</li>
<li>水風呂の扱いは宿ごとに明記しています。淡路のヴィラバージンバレーはプールでの冷却、そらともりのスーペリアは冷水シャワー、阿寒は水風呂の記載なしです。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">香りのあるロウリュができるサウナ付きの宿16軒 — 選べる香りと土地の香り</a></h3><p>特集。ロウリュに使う水やオイルに香りがあることを公式で確認できたサウナ付きの宿16軒だけを集めました。アロマ水が約20種の木更津、チェックイン時に香りを選ぶ新横浜、茶アロマの嬉野、かぼすの香りの日田、オリーブの淡路など、香りの出どころで3つに分けています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/jet-bath-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
