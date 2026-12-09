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

SLUG1='twelve-person-sauna-rooms'
TITLE1='定員12名のサウナ付きの宿9軒｜12人で泊まれる棟と部屋だけ'
H1_1='定員12名のサウナ付きの宿9軒 — 12人そろって泊まれる棟と部屋'
DESC1='対象客室・棟の最大定員がちょうど12名と公式に確認できた9軒だけを集めた。水風呂とロウリュまで確認できた3軒、水風呂だけ読める1軒、確認中の5軒に分け、料金が出ている宿は単位と条件つきで併記。定員11名の1軒も分離して案内する。'
BODY1="""<p class="meta">対象の客室・棟の最大定員がちょうど12名と公式に確認できた宿は、265軒のうち9軒です（2026年12月9日時点）。定員は「12名まで泊まれる」という上限の確認で、サウナ室に12名が同時に入れるという意味ではありません。水とロウリュの確認状況で分けて紹介します。</p>
<p class="lead">夕方、12人分の荷物が玄関に並ぶ。先に熱へ入る組と、夕食の支度をする組に分かれて、水で冷まして、夜風の当たる場所で順番を待つ。人数が多い滞在ほど、熱の回し方を先に決めておくと夜が長く使えます。その受け皿になる棟と部屋だけを集めました。</p>
<h2>水風呂とロウリュまで確認できた — 3軒</h2>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>（沖縄県今帰仁村）はHARVIAの室内サウナでセルフロウリュ可、チラー付きの水風呂は収容1名と明記されている。12人で使うなら水風呂は交代が前提だ。サウナ室自体は3〜4名用と公式に出ている。</p>
<p><a href="../hotel/miratio-onna.html">MIRATIO</a>（沖縄県恩納村）はセルフロウリュ可のサウナに、チラー付き水風呂がある。ただしチラーの水風呂は4号棟だけという棟の限定がある。</p>
<p><a href="../hotel/crystal-villa-shirahama-parkside.html">クリスタルヴィラ白浜パークサイド</a>（和歌山県白浜町）は棟専用サウナでロウリュ可。水風呂は公式で確認できていない。料金は1泊200,000円〜／棟（時期により約20〜30万円・税・サービス料込／運営会社の公式発表）で、目安として読む金額である。</p>
<h2>水風呂だけ読める — 1軒</h2>
<p><a href="../hotel/konjakuso-tsutenkaku.html">今昔荘 大阪 通天閣 －蒸風呂邸－</a>（大阪府大阪市西成区）は宿泊者専用の貸切サウナで、水風呂があることまで確認できている。ロウリュは確認中だ。通天閣の足元という街の真ん中で、12人が棟ごと借りる形になる。</p>
<h2>水風呂・ロウリュは確認中 — 5軒</h2>
<p><a href="../hotel/lakehide-konan.html">Lakehide Konan</a>（福島県郡山市・猪苗代湖畔）はサウナ室が最大5名と出ている一棟貸し。水とロウリュはどちらも確認中だ。湖畔の静けさの中で、5人ずつ熱へ入る夜の組み立てになる。</p>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>（千葉県鴨川市）はロウリュ可で、熱の種類が棟で分かれる。スイートはプライベートサウナ、B棟はドライ、C・D棟はスチームだ。水風呂は確認中。料金はスタンダード35,000円〜（運営発表）で、単位の明記がない金額として読んでほしい。</p>
<p><a href="../hotel/rakuten-villa-kusatsu.html">Rakuten STAY VILLA 草津温泉</a>（群馬県草津町）は客室専用の高温サウナでロウリュ可、水風呂は確認中だ。料金はC・Dタイプ50,000円〜（運営発表。Bタイプ75,000円〜／Aタイプ125,000円〜）で、こちらも単位は発表に書かれていない。</p>
<p><a href="../hotel/sanrriott-south-villa.html">Universal front villa Sanrriott（SOUTH Villa）</a>（大阪府大阪市此花区・桜島）は棟専用サウナの一棟貸し。水風呂とロウリュはどちらも確認中である。</p>
<p><a href="../hotel/sauna-in-myoko.html">サウナイン新潟妙高高原</a>（新潟県妙高市）は客室のプライベートサウナ。水とロウリュは確認中で、料金は1室50,000円〜（運営発表の例）と出ている。高原の冷えた空気が外に出た瞬間の冷ましになる土地だ。</p>
<h2>定員11名は1軒だけ — 分けて案内</h2>
<p><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>（香川県三豊市）は最大定員11名の旧酒蔵の一棟貸しで、この特集の12名には1名足りない。フィンランド式サウナに仕込み水100％の寝湯の水風呂、ロウリュ可までそろっており、料金は基本プラン29,700円／2名〜（公式）と出ている。11名までの組なら、水の出どころまで読める数少ない1軒だ。</p>
<h2>12名で泊まるときの注意</h2>
<ul class="check">
<li>定員12名は宿泊の上限です。サウナ室の同時利用人数は別で、今帰仁のように3〜4名用と明記されている宿では交代が前提になります。</li>
<li>水風呂の収容が1名と明記されている宿もあります。熱と水の順番待ちを、滞在の設計に入れてください。</li>
<li>もっと大きな組は<a href="capacity-14plus-sauna-rooms.html">定員14名以上のサウナ付きの宿</a>、10名ちょうどは<a href="ten-person-sauna-rooms.html">定員10名のサウナ付きの宿</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'定員12名のサウナ付きの宿',BODY1)

SLUG2='takamatsu-city-sauna-rooms'
TITLE2='高松市のサウナ付きの宿2軒｜庵治町の海辺で入る一棟貸し'
H1_2='高松市のサウナ付きの宿2軒 — 庵治町の海辺で入る一棟貸し'
DESC2='香川県高松市で客室・棟のサウナが公式確認できた2軒だけを集めた。どちらも庵治町の一棟貸しで、砂浜まで徒歩1分以内。海を見るプライベートサウナのNAGISATOと、80〜100℃の屋外サウナに屋外プールで冷ますSunset SPA Resort AJIを、水の形の違いで書き分けた。'
BODY2="""<p class="meta">香川県高松市で、客室や棟にサウナがあると確認できた宿は2軒です（2026年12月9日時点）。どちらも庵治町の一棟貸しで、砂浜のすぐそばにあります。水風呂の形が2軒で違うため、その違いを先に書きます。</p>
<p class="lead">夕方、海辺の棟に着く。荷物を置いて熱に入り、冷ます先はテラス越しの海風か、屋外のプールか。庵治の海は目の前にあるのに、冷まし方の正解は宿ごとに違う。その違いごと選べる2軒です。</p>
<h2>NAGISATO VILLA CLOVER — 海を見るプライベートサウナ、冷ましはテラスの海風</h2>
<p><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>は、高松市庵治町の一棟貸しヴィラで、砂浜まで徒歩1分。サウナは2階の海を見るプライベートサウナだ。専用の水風呂の明記はなく、冷まし方はテラスの海風と目の前の海が前提の組み立てとホストが案内している。熱源・温度・ロウリュ可否はホスト情報に明記がなく確認中だ。駅からは離れており、車での来訪が前提になる。</p>
<h2>Sunset SPA Resort AJI — 80〜100℃の屋外サウナ、冷ましは屋外プール</h2>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI by SETO CLAS</a>は、同じ庵治町の1日1組の一棟貸しで、砂浜まで徒歩30秒〜1分。屋外サウナの適温は80〜100℃とホストが案内し、水着着用で入る。冷まし先は専用の水風呂ではなく屋外プール（L字型・水深約1m）で、通年使えるが温水ではない。チェックイン16時／チェックアウト11時、無人運営のため荷物の事前受取や預かりはできない。ロウリュは確認中だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>2軒とも専用の水風呂は公式・ホスト情報で確認できていません。水槽の水風呂が必須なら、この2軒は合わない可能性があります。</li>
<li>2軒ともロウリュは確認中です。蒸気が必須なら、予約前に宿へ確認してください。</li>
<li>2軒とも車での来訪が前提の立地です。駅からの移動手段は先に決めておいてください。</li>
<li>香川県内の他の宿は<a href="kagawa-sauna-rooms.html">香川で客室サウナ付きの宿を選ぶ</a>にまとめています。庵治の2軒の位置づけは<a href="aji-sauna-villas.html">庵治で海を見ながら入るサウナ付きヴィラの選び方</a>もあわせてどうぞ。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'高松市のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
# feature card
if SLUG1 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG1}.html">{H1_1}</a></h3><p>特集。最大定員がちょうど12名と公式確認できた9軒だけを集めました。水とロウリュの確認状況で分け、定員11名の1軒も分離して案内しています。</p></div>\n'
    sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
    s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
if SLUG2 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG2}.html">{H1_2}</a></h3><p>エリア深掘り。高松市でサウナが公式確認できた庵治町の2軒だけを集めました。冷ましが海風か屋外プールか、水の形の違いで書き分けています。</p></div>\n'
    sec_i=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
    s=s[:i]+card+s[i:]; s=bump(s, r'エリア深掘り（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
