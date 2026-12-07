#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='natural-water-cold-bath-rooms'
TITLE='水風呂の水が天然の宿11軒｜地下水・湧水・井戸水、その土地の水で冷ます'
DESC='水風呂の水源が公式情報で確認できたサウナ付きの宿11軒。那須の地下水13〜15℃、十日町の地下水かけ流し、酒蔵の仕込み水100%の寝湯、霧島の地下200mの天然水まで。水道水を冷やすチラー型とは分けて、水の出どころだけで選んでいます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"水風呂の水が天然の宿11軒 — 地下水・湧水・井戸水、その土地の水で冷ます","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"天然水の水風呂","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 天然水の水風呂</p>
<h1>水風呂の水が天然の宿11軒 — 地下水・湧水・井戸水、その土地の水で冷ます</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、水風呂の水の出どころ（地下水・湧水・井戸水・天然水など）が公式情報で確認できた宿だけです（2026年12月7日確認）。水道水をチラーで冷やすタイプは<a href="chiller-cold-bath-rooms.html">チラー付きの特集</a>に分けています。水温の数字まで公式に出ている宿は那須別邸 回だけなので、温度で比べたい人は<a href="water-temperature-sauna-rooms.html">水温が数字で分かる特集</a>もどうぞ。</p>
<p class="lead">サウナで熱くなった体を、その土地の地下から汲んだ水で冷ます。温度の数字では測れない「水の素性」が、水風呂の記憶を決めることがあります。掲載265軒のうち、水風呂の水源を公式が言葉にしている11軒を、水の種類で並べました💧</p>
<h2>💧 地下水 — 地面の下から、そのまま</h2>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回／其の十</a>（栃木・那須）は、戸建て客室「其の十」専用サウナ「サ房」の水風呂が地下水13〜15℃。この記事で唯一、水源と水温の両方に数字が付いている宿です。130㎡＋テラス40㎡を1日1組で使う棟で、地下水の冷たさがそのまま滞在の看板になっています。</p>
<p><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟・十日町）は、古民家に2つのサウナと、地下水かけ流しの水風呂。かけ流しということは、誰かが入るたびに水が入れ替わり続けるということでもあります。雪国の里山で、汲みたての地下水に沈む流れが組める一棟です。</p>
<p><a href="../hotel/sauna-villa-tamayura.html">サウナヴィラ玉響</a>（岐阜・養老）は、1日1組の貸切ヴィラで、サウナから地下水の水風呂までが一続きの動線。養老の地は名水で知られる側で、その水で冷ます前提の設計になっているのが、このヴィラの選ぶ理由だと思います。</p>
<p><a href="../hotel/sss-katsuura.html">SSS（Shinichiro Sauna Shisetsu）</a>（千葉・勝浦）は、純国産バレル型（6名用）の薪ストーブサウナに、地下天然水の大型水風呂。熱源の薪も、水も、その土地のもの。約100㎡のデッキで勝浦の海風に当たるまでが、一続きの体験です。</p>
<h2>🌿 湧水・井戸水・川の水 — 汲む場所が見える水</h2>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>（東京・奥多摩）は、古民家一棟貸しで薪ストーブサウナが100℃超、水風呂は湧水です。都内で湧水の水風呂に入れる宿は、掲載265軒でもここだけ。100℃超の熱のあとに湧水という落差が、この宿の個性になっています。</p>
<p><a href="../hotel/the-panali-miyako.html">THE PANALI</a>（沖縄・宮古島）は、1日1組の薪のバレルサウナ（ロウリュ可）に、天然湧き水の水風呂。南の島の湧き水は、地下水とも井戸水とも違う顔をしています。薪の熱と湧き水の組み合わせは、宮古島の城辺保良という土地そのものの条件です。</p>
<p><a href="../hotel/root2-hotel-kyoto.html">THE ROOT2 HOTEL</a>（京都）は、1日1組の一棟貸しで、客室専用のフィンランド式サウナと井戸水の水風呂。京都の町なかで井戸水に浸かる流れは、他では置き換えにくい体験だと思います。水の出どころが「井戸」と名指しで書かれている宿も、この記事ではここだけです。</p>
<p><a href="../hotel/higenos-gujo.html">ひげの里</a>（岐阜・郡上）は、1日1組・定員4名の一棟貸し。HARVIA CILINDRO 6のプライベートサウナでロウリュができ、水風呂は川の水を引いた天然の水風呂です。郡上の川の水で冷ますという発想は、清流の町の宿らしい条件になっています。</p>
<h2>🍶 仕込み水と天然水 — 水の物語がある宿</h2>
<p><a href="../hotel/mitoyotsuru-toji.html">三豊鶴TOJI</a>（香川・三豊）は、旧酒蔵の一棟貸しで、本格フィンランド式サウナ（セルフロウリュ可）と、酒の仕込み水100%の寝湯水風呂。蔵で酒を仕込んできた水に、そのまま体を沈める。仕込み水100%という出どころの物語は、ここでしか味わえません🍶</p>
<p><a href="../hotel/kirinosato.html">霧の里</a>（鹿児島・霧島温泉郷）は、特別室「天降川」「霧島川」（各65㎡）だけに客室サウナが付く全8室の宿。水風呂は地下200mの天然水に製氷機を組み合わせた「飲める天然水風呂」で、隣には源泉かけ流しの露天風呂もあります。天然水の素性と冷たさの両方を取りにいく設計です。</p>
<p><a href="../hotel/shuntou-an-beppu.html">春燈庵</a>（大分・別府）は、扇山の全14室の離れにプライベートサウナと天然水の水風呂、源泉かけ流しの温泉が揃う宿。温泉の町・別府で、水風呂の側も天然水にこだわっている点が選ぶ理由になります。熱→天然水→温泉の温め直しまで、部屋の敷地で完結します。</p>
<h2>📌 館内の貸切サウナで天然水 — 分けて掲載</h2>
<p><a href="../hotel/giraffe-nakasu-haku.html">Giraffe 中洲 白</a>（福岡・中洲）は、客室ではなく館内併設の完全予約制プライベートサウナ（宿泊とは別料金）に、天然地下水の水風呂があります。客室サウナの11軒とは形が違うため分けましたが、水の素性で選ぶなら候補に入る1軒です。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水源の表記は公式の言葉そのままです。「地下水」「天然水」の定義は宿ごとに違い、同じ言葉でも汲み方や冷やし方は同じではありません。数字の水温まで確認したい場合は、那須別邸 回（13〜15℃）のように公式が数字を出している宿を選んでください。</li>
<li>天然水＝冷たい、とは限りません。チラーで温度を一定に保つタイプと比べたい人は<a href="chiller-cold-bath-rooms.html">チラー付きの客室サウナ特集</a>へ。水温の数字で横並びにしたい人は<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かる特集</a>が向いています。</li>
<li>水源が公式に出ていない宿は、この記事に入れていません。掲載265軒のうち水源まで言葉にしている宿が11軒だけという少なさも、この特集の前提として読んでください。他の条件で探す人は<a href="../search/">宿を探す</a>からどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">水風呂の水が天然の宿11軒 — 地下水・湧水・井戸水、その土地の水で冷ます</a></h3><p>特集。水風呂の水源が公式情報で確認できた11軒だけを集めました。那須の地下水13〜15℃、酒蔵の仕込み水100%の寝湯、霧島の地下200mの天然水まで。水の出どころだけで選んでいます。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
