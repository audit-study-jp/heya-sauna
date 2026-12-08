#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kyoto-sauna-rooms'
TITLE='京都で客室サウナ付きの宿を選ぶ｜四条河原町の1室限定、東寺近くの一棟貸し、天橋立と伊根の海の京都'
DESC='京都府内の客室サウナ掲載4軒（四条河原町のGOOD NATURE HOTEL KYOTO、東寺近くのTHE ROOT2 HOTEL、天橋立のマリントピア・ザ・スイート、伊根のくらし伊根大原）を、公式確認できた事実だけで市内と海の京都に分けて比べます。1室限定・1日1組という条件と、未確認の項目もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"京都で客室サウナ付きの宿を選ぶ — 四条河原町の1室限定、東寺近くの一棟貸し、天橋立と伊根の海の京都","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"京都で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>京都で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。関西地方全体のまとめは<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>にもあります。</p>
<p class="lead">京都府内で客室サウナを確認できた掲載は<strong>4軒</strong>です。京都市内に2軒、天橋立と伊根の「海の京都」に2軒。市内の2軒はどちらも数が限られていて、四条河原町はサウナ付きが1日1室だけ、東寺近くは1日1組の一棟貸しです。海の京都の2軒は、銀温泉の水風呂と、舟屋の町の古民家という、場所そのものが違う2軒です。どこに泊まるかより先に、「市内で過ごす夜」か「海の京都まで足を延ばす旅」かで分けてください。</p>
<h2>四条河原町: 1日1室だけのテラス付きサウナ</h2>
<p><a href="../hotel/good-nature-kyoto.html">GOOD NATURE HOTEL KYOTO</a>でサウナが付くのは、ガーデンビューテラスルーム（1日1室限定）だけです。客室35㎡・定員2名に、27㎡のテラスが付きます。テラス側に智頭杉のバレルサウナと水風呂があり、公式には「お好きな時にお好きなだけ」とあります。河原町で買い物と食事を済ませた夜、部屋に戻ってからテラスで熱→水→外気浴を繰り返せるのがこの部屋の形です。1室しかないので、宿名ではなく客室タイプ名で取るのが前提になります。セルフロウリュの可否は公式に確認できていないため、当サイトでは未確認としています。</p>
<h2>東寺近く: 1日1組の一棟貸しと、井戸水の水風呂</h2>
<p><a href="../hotel/root2-hotel-kyoto.html">THE ROOT2 HOTEL</a>は東寺近くの1日1組限定・一棟貸しです。運営会社の公式ページに、客室内の専用フィンランド式サウナと、井戸水を使った水風呂、休憩スペースが明記されています。市内にいながら他の宿泊者と動線が重ならず、水風呂の水はその土地の井戸水です。四条河原町のホテル型と比べると、こちらは「京都に家を借りる夜」に近い滞在になります。定員は今回の公式確認では数値が取れなかったため、人数が決まっている場合は公式サイトで確認してください。ロウリュも確認中としています。</p>
<h2>天橋立: 客室温泉と、銀温泉の水風呂</h2>
<p><a href="../hotel/marinetopia-suite.html">マリントピア・ザ・スイート</a>は天橋立エリアの宿で、公式トップに「客室温泉、銀温泉の水風呂とセットで楽しめるサウナ」とあります。デラックスの部屋にもプライベートサウナが入っていて、湯と熱と水が部屋の中で揃います。水風呂が温泉の水というのは、温泉地ならではの仕様です。なお管理棟にある共用貸切バレルサウナ「-SAUNA RUHE-」は客室サウナとは別物で、この記事の対象は客室側のサウナです。価格は公式確認で158,000円〜（デラックス・ルームチャージ制）が当サイトの予算ページにも収録されています。ロウリュ・外気浴は確認中です。</p>
<h2>伊根: 築100年超の古民家で、舟屋の町に泊まる</h2>
<p><a href="../hotel/kurashi-ine-ohara.html">くらし伊根大原</a>は、舟屋で知られる伊根町の、築100年を超える古民家の1日1組・一棟貸しです。公式に、プライベート空間でバレルサウナを楽しめると明記されています。天橋立から足を延ばした先の、静かな漁村の夜に庭のバレルサウナが付いてくる滞在です。水風呂・ロウリュ・外気浴と定員は、今回の公式確認では明記が取れなかったため確認中のままにしています。重視する場合は予約前に公式サイトで確認してください。</p>
<h2>選び方: 市内か海の京都か、限定の条件を先に押さえる</h2>
<ul class="check">
<li>市内で観光と食事が主役なら四条河原町の1室。テラス27㎡で外気浴まで部屋側で完結します。</li>
<li>市内で静かに過ごしたいなら東寺近くの一棟貸し。1日1組で、井戸水の水風呂が付きます。</li>
<li>天橋立まで行くならマリントピア。客室温泉と銀温泉の水風呂のセットが、他の3軒にはない組み合わせです。</li>
<li>伊根は町そのものを味わう1軒。未確認の項目（水風呂・定員）は予約前に公式で確認してください。</li>
<li>4軒とも数が限られる形（1室限定・1日1組・エリアに数軒）なので、日程が決まったら客室タイプ名で空室を確認するのが確実です。</li>
</ul>
<p>京都府内の一覧は<a href="../area/kansai/kyoto.html">京都府の宿一覧</a>、関西地方全体は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>へ。近くの府県では<a href="osaka-sauna-rooms.html">大阪で客室サウナ付きの宿を選ぶ</a>と<a href="kobe-sauna-rooms.html">神戸で客室サウナ付きの宿を選ぶ</a>もまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">京都で客室サウナ付きの宿を選ぶ — 四条河原町の1室限定、東寺近くの一棟貸し、天橋立と伊根の海の京都</a></h3><p>エリア深掘り。京都府内の掲載4軒を、市内の2軒と海の京都の2軒に分けて比べました。1室限定・1日1組という条件と、未確認の項目もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/gunma-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
