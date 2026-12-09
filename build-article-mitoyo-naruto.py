#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""三豊市・鳴門市のエリア深掘り記事2本を追加 (市クラスタ残件)"""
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
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(head+HEADER+main+FOOTER)
    print('wrote article',slug)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

BODY1="""<p class="meta">香川県三豊市でサウナ付きの宿は2軒です（2026年12月9日時点）。どちらも詫間町の一棟貸しで、熱の置き場所が違います。片方は旧酒蔵そのものを貸し切る宿で、もう片方は土壁の洞窟のようなサウナを持つ棟です。人数の上限も11名と14名で、どちらも大人数で1棟を分け合う使い方が前提になります。</p>
<p class="lead">夕方、詫間町の旧酒蔵の扉を開ける。フィンランド式のサウナに熱が回る間に、仕込み水をそのまま使う寝湯の水風呂に足先だけ浸けてみる。熱くなったら水に寝そべり、蔵の静けさの中で息を整える。三豊の1軒目は、酒を仕込んできた建物の中で熱と水を回す滞在だ。</p>
<h2>旧酒蔵を丸ごと貸し切る — 三豊鶴TOJI</h2>
<p><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>（三豊市詫間町）は、旧酒蔵を完全一棟貸しにする宿で、定員は最大11名。サウナはフィンランド式でセルフロウリュができ、水風呂は仕込み水100％の寝湯と公式に案内されている。外気浴の場所は公式で明記を確認できていないため、休む場所を決め手にする場合は事前に宿へ確かめてほしい。料金は基本プラン29,700円〜／2名〜が公式に確認できている。蔵という建物の形そのものが、この宿のいちばん分かりやすい特徴になる。</p>
<h2>土壁の洞窟サウナとプール — 積凪 KITAKEN棟</h2>
<p><a href="../hotel/tsumunagi-kitaken.html">積凪 KITAKEN棟</a>（三豊市詫間町）は、一棟貸しの棟で、定員は14名と三豊鶴よりさらに大きい。サウナは土壁の洞窟を思わせるフィンランド式で、水風呂代わりにプールを使う案内が公式にある。ロウリュ可否と外気浴は公式で明記を確認できていない。料金は75,000円（税込）〜／2名が公式に確認できている。三豊鶴の寝湯が「横になって冷ます水」なら、こちらはプールに全身で入る冷まし方で、水の使い方が対照的だ。</p>
<h2>三豊市で選ぶときの注意</h2>
<ul class="check">
<li>2軒とも詫間町の一棟貸しです。ホテルの客室にサウナが付く形ではなく、棟ごと借りる形だと先に押さえてください。</li>
<li>水の形が違います。三豊鶴は仕込み水の寝湯、KITAKEN棟はプールです。どちらも公式確認済みですが、一般的な水風呂槽とは使い勝手が異なります。</li>
<li>料金の条件が違います。三豊鶴は29,700円〜／2名〜、KITAKEN棟は75,000円（税込）〜／2名です。人数が増えた場合の総額は、それぞれの公式案内で確かめてください。</li>
</ul>"""
make('mitoyo-city-sauna-rooms','三豊市のサウナ付きの宿2軒｜旧酒蔵の寝湯水風呂と、土壁の洞窟サウナ','三豊市のサウナ付きの宿2軒 — 酒蔵で回す熱と、洞窟で回す熱','香川県三豊市でサウナ付きの宿は2軒だけ。どちらも詫間町の一棟貸しで、三豊鶴TOJIは旧酒蔵・最大11名・仕込み水の寝湯水風呂とロウリュ可で29,700円〜／2名〜、積凪KITAKEN棟は最大14名・土壁の洞窟フィンランド式サウナとプールで75,000円〜／2名。水の形の違いまで比べました。','三豊市のサウナ付きの宿',BODY1)

BODY2="""<p class="meta">徳島県鳴門市でサウナ付きの宿は2軒です（2026年12月9日時点）。形は大きく違います。モアナコーストは全16室にプライベートサウナが付くリゾートホテルで、Ocean Retreat NARUTOは2階ワンフロアを1日1組で貸し切り、海辺のテントサウナは宿泊とは別枠の有料オプションです。部屋に熱があるか、熱を別で予約するか、が最初の分かれ目になります。</p>
<p class="lead">夕方、鳴門のホテルの部屋に入る。露天風呂の湯気を横目にプライベートサウナの扉を開け、セルフロウリュで蒸気を立てる。熱くなったらヴィラ棟なら専用の水風呂へ、モアナ棟なら露天の湯と部屋の静けさで冷まし方を選ぶ。鳴門の1軒目は、部屋の中で熱と水の順番を自分で決められる滞在だ。</p>
<h2>全16室にプライベートサウナ — リゾートホテル モアナコースト</h2>
<p><a href="../hotel/moana-coast.html">リゾートホテル モアナコースト</a>（鳴門市）は、全16室が対象のホテルで、定員は2〜5名。モアナ棟オーシャンルーム8室は全室露天風呂とプライベートサウナルーム付き、ヴィラ棟リトリートルーム8室は半露天風呂・プライベートサウナ・水風呂付きと、棟で水の持ち方が違う。セルフロウリュは可と公式に確認できている。料金は公式の静的な金額を確認できていないため、この記事では金額で比べていない。どちらの棟を選ぶかで、水風呂が部屋に付くかどうかが変わる点だけは予約前に確かめてほしい。</p>
<h2>1日1組の貸し切りと、別枠のテントサウナ — Ocean Retreat NARUTO</h2>
<p><a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>（鳴門市鳴門町土佐泊浦）は、建物の2階ワンフロアを1日1組で貸し切る宿で、15時以降はスマートロックでセルフチェックインし、専用駐車場がある。海辺のテントサウナは宿泊者向けの事前予約制・有料オプションで、宿泊とは別枠の予約が必要だ。水着着用が条件で、アロマは気分に合わせて選べると公式が案内している。水風呂とロウリュ可否は公式で明記を確認できていない。客室にサウナが付く宿ではなく、海のそばでテントの熱を借りる宿として読んでほしい。</p>
<h2>鳴門市で選ぶときの注意</h2>
<ul class="check">
<li>形が正反対の2軒です。モアナコーストは部屋にプライベートサウナがあり、Ocean Retreatはテントサウナが別枠の有料オプションです。込みか別料金かを先に確認してください。</li>
<li>モアナコーストは棟で水が違います。水風呂付きと公式に確認できるのはヴィラ棟リトリートルームで、モアナ棟は露天風呂とサウナルームが中心です。</li>
<li>Ocean Retreatのテントサウナは水着着用・事前予約制です。当日に空きがある前提で予定を組まず、宿泊予約と合わせて早めに枠を確かめてください。</li>
</ul>"""
make('naruto-city-sauna-rooms','鳴門市のサウナ付きの宿2軒｜全16室プライベートサウナと、海辺のテントサウナ別枠','鳴門市のサウナ付きの宿2軒 — 部屋で回す熱と、海辺で借りる熱','徳島県鳴門市でサウナ付きの宿は2軒だけ。モアナコーストは全16室にプライベートサウナがありヴィラ棟は水風呂付き・ロウリュ可、Ocean Retreat NARUTOは2階ワンフロアを1日1組で貸し切り海辺のテントサウナは事前予約制の有料オプションで水着着用。込みか別枠かの違いまで比べました。','鳴門市のサウナ付きの宿',BODY2)

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 ('mitoyo-city-sauna-rooms','三豊市のサウナ付きの宿2軒 — 酒蔵で回す熱と、洞窟で回す熱','エリア深掘り。香川県三豊市の2軒だけを比べました。どちらも詫間町の一棟貸しで、三豊鶴は旧酒蔵に仕込み水の寝湯、KITAKEN棟は土壁の洞窟サウナにプール。水の形が対照的な2軒です。'),
 ('naruto-city-sauna-rooms','鳴門市のサウナ付きの宿2軒 — 部屋で回す熱と、海辺で借りる熱','エリア深掘り。徳島県鳴門市の2軒だけを比べました。モアナコーストは全16室にプライベートサウナ、Ocean Retreatは海辺のテントサウナが別枠の有料オプション。込みか別料金かで選ぶ記事です。'),
]
for slug,h,desc in cards:
    if f'href="articles/{slug}.html"' not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h}</a></h3><p>{desc}</p></div>\n'
        sec=s.find('エリア深掘り（'); assert sec>=0
        i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]
        s=bump(s, r'エリア深掘り（(\d+)本）', 1)
        print('top card added',slug)
io.open(p,'w',encoding='utf-8').write(s)
print('done')
