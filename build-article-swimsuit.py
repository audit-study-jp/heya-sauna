#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='swimsuit-sauna-rooms'
TITLE='水着で入るサウナ付きの宿7軒｜持参か、レンタルかまで確かめた'
DESC='対象のサウナで水着の着用が公式に案内されているサウナ付きの宿7軒を紹介。無料レンタルに数限りがある奈良・山添村、水着かサウナウェアで入る淡路の1日1組、持ち物が水着と着替えだけの鳴門のテントサウナ、レンタルがなく持参前提の高知・南国ほか。プール利用時だけ水着が要る2軒と、館内スパ側だけ水着の2軒も、違いを開示して並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"水着で入るサウナ付きの宿7軒 — 持参か、レンタルかまで確かめた","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"水着で入るサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 水着で入るサウナ付きの宿</p>
<h1>水着で入るサウナ付きの宿7軒 — 持参か、レンタルかまで確かめた</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象のサウナで水着の着用が公式情報で案内されているサウナ付きの宿だけです（2026年12月8日時点）。掲載265軒の施設ページを「水着」で精査すると、言葉が出てくるのは11軒。そのうち、泊まるサウナそのものに水着で入るのは7軒だけだった。残り4軒は、プールを使うときだけ水着が要る宿と、水着が要るのは館内スパ側だけの宿で、取り違えやすいため後半に分けて書いています。</p>
<p class="lead">熱い部屋を出て、そのままプールへ歩く。水に浸かって、濡れたままデッキの椅子に倒れ込み、風を受ける。水着で入るサウナは、熱と水のあいだに着替えの手間がない。その代わり、出発前の荷物に水着が入っているかどうかで、その日の滞在が決まる。7軒を「宿が用意してくれるか」「持参が前提か」で並べた。</p>
<h2>👙 用意やレンタルに触れている宿</h2>
<p><a href="../hotel/ume-yamazoe.html">ume, yamazoe</a>（奈良・山添村）は、屋外サウナを1日4枠から選んでグループで貸し切る宿だ。1枠目は宿泊料金に含まれ、2枠目は6,600円。水着の着用が必要で、無料レンタルはあるが数に限りがあると公式に出ている。先着順の枠と、数に限りがあるレンタル。どちらも「当日なんとかなる」ものではないので、持参して枠だけ押さえるのが確実な組み立てになる。客室・棟専用のサウナではない点も、先に書いておく。</p>
<p><a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路市）は、敷地563坪を1日1組で使うプールハウスだ。利用時は水着またはサウナウェアの着用が必要で、サウナウェアはアメニティに含まれている。専用の水風呂の明記は公式で確認できず、冷まし先はプールとデッキテラスになる。水着のまま熱い部屋とプールを行き来する滞在が、この棟の前提そのものだ。</p>
<p><a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>（山梨・韮崎市穂坂町）では、サウナと外気浴デッキで、水着または用意のあるサウナポンチョの着用が必要になる。理由は条例の規定と公式に出ている。水着を忘れてもポンチョで受け止めてもらえる余地があるのは、この7軒ではここだけだ。ロウリュの可否は公式で確認できていない。アロマの用意はあるが、必要な人は予約前に施設へ確かめてほしい。</p>
<h2>🎒 持参が前提の宿</h2>
<p><a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>（徳島・鳴門）は、建物の2階ワンフロアを1日1組で貸し切り、海辺のテントサウナを事前予約で足す宿だ。設営も火起こしも片付けもスタッフが担い、持ち物は水着と着替えだけ、と公式が案内している。タオルとサンダルは無料レンタル。水風呂の明記はないので、熱のあとは温水シャワーと海の風で受ける滞在になる。荷物の少なさと引き換えに、水着だけは忘れられない。</p>
<p><a href="../hotel/rosh-nankoku.html">ROSH</a>（高知・南国）は、四国地方初のアースバッグサウナを庭に置く、1日1組の古民家だ。サウナは水着着用で、レンタルはないため持参が前提になる。タオル・サンダル・ポンチョは宿の用意がある。湯船はなく風呂はシャワーのみと、宿側が先に言っている宿でもある。ロウリュの可否と水風呂の有無は掲載情報で確認できていない。</p>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI by SETO CLAS</a>（香川・高松市庵治）は、1日1組の一棟貸しで、屋外プライベートサウナは80〜100℃とホストが案内している。サウナもプールも水着着用で、持参を忘れると両方使えないと明記されている。冷まし先のプールは温水ではない。水着1枚が、この棟の熱と水の両方の鍵になる。</p>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>（宮城・蔵王町）は、蔵を宿にした別荘地の棟で、サウナ小屋は専用プランでのみ使える。利用は8:00〜20:00、水着着用が必須だ。通常プランで予約するとサウナには入れない。予約済みでも公式の申込フォームから追加申請できる。敷地内ではBBQ・焚き火・花火が禁止で、夕食は自炊か外食の前提になる。</p>
<h2>⚠️ 水着が要る場所が違う宿</h2>
<p><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（兵庫・淡路市岩屋）と<a href="../hotel/j-island-awaji.html">プライベートヴィラAWAJI ジェイアイランド</a>（同・岩屋）は、水着の条件がプール側にある宿だ。どちらもプールは加温なしで、利用時に水着・サウナ着の着用が案内されている。Ocean Bridge の湯はラドンを含む岩屋温泉の配湯、ジェイアイランドには深さ1.1mのプールとジャグジーがある。サウナそのものへの着用条件として書かれているわけではないので、本編とは分けた。</p>
<p><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>（長崎）は、館内のBath＆Saunaが水着着用の男女共用で、宿泊者は無料で使える。ただし客室サウナが付くのは最上階のスイートだけで、水着の条件は館内側の話だ。<a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>（兵庫・神戸）も同じ形で、館内のBLH SPAが共用・水着着用・宿泊者専用、客室サウナはSAUNA QUEEN ROOMのみと、宿側がはっきり分けている。部屋のサウナと館内の水着サウナ、どちらが目的かで選ぶ宿になる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水着の用意は宿で分かれます。無料レンタルは数に限りがある（ume, yamazoe）、サウナウェアがアメニティに含まれる（KAMOME）、レンタル自体がない（ROSH）と、同じ「水着で入る」でも荷物の組み立てが違います。</li>
<li>水着が必要な場所を取り違えないでください。プール利用時だけの2軒、館内スパ側だけの2軒は、客室・棟のサウナの条件ではありません。</li>
<li>水風呂が確認できていない宿があります。鳴門は水風呂の明記がなく、KAMOMEも専用の水風呂は確認中です。冷まし先がプールやシャワーになる前提で読んでください。</li>
<li>プランと時間の条件も宿ごとにあります。蔵王は専用プラン＋8:00〜20:00、山添村は先着順の時間枠制です。サウナの条件は、予約の条件とセットで確かめてください。</li>
<li>プールそのもので選びたい日は<a href="private-pool-sauna-rooms.html">プライベートプールのあるサウナ付きの宿</a>、サウナのあとのプールは<a href="pool-after-sauna.html">サウナのあと、そのままプールへ入れる宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">水着で入るサウナ付きの宿7軒 — 持参か、レンタルかまで確かめた</a></h3><p>特集。対象のサウナで水着の着用が公式に案内されているサウナ付きの宿だけを集めました。無料レンタルに数限りがある奈良・山添村、水着かサウナウェアで入る淡路の1日1組、持ち物が水着と着替えだけの鳴門のテントサウナ、レンタルがなく持参前提の高知・南国。プール利用時だけ水着が要る2軒と、館内スパ側だけ水着の2軒も、違いを開示して並べています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/infinity-chair-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
