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

SLUG1='kyoto-city-sauna-rooms'
TITLE1='京都市のサウナ付きの宿2軒｜1日1室のテラスサウナと、東寺近くの一棟貸し'
H1_1='京都市のサウナ付きの宿2軒 — 四条河原町の1室と、東寺近くの一棟'
DESC1='京都市内で客室サウナが公式確認できた2軒だけを紹介。GOOD NATURE HOTEL KYOTOはガーデンビューテラスルーム1室だけに智頭杉のバレルサウナと水風呂、THE ROOT2 HOTELは東寺近くの1日1組・一棟貸しにフィンランド式サウナと井戸水の水風呂。どちらもロウリュは確認中と明記しました。'
BODY1="""<p class="meta">掲載は、京都市内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。四条河原町のホテルの1室と、東寺近くの一棟貸し。京都の中心で「部屋を出ずに熱に入る」宿は、この2軒に絞られます。</p>
<p class="lead">鴨川沿いを歩いて宿に戻る。観光の喧騒を部屋の扉の外に置いて、杉の香りの熱に入り、水で冷まして、テラスで夕方の風に当たる。京都の夜にその一巡ができる宿が2軒ある。</p>
<h2>GOOD NATURE HOTEL KYOTO — サウナ付きはガーデンビューテラスルーム、1日1室だけ</h2>
<p><a href="../hotel/good-nature-kyoto.html">GOOD NATURE HOTEL KYOTO</a>（四条河原町）の対象は、ガーデンビューテラスルーム（1日1室限定）だけだ。客室35㎡・定員2名に、27㎡のテラスが付く。テラス側に置かれたバレルサウナは鳥取県産のブランド杉「智頭杉」を使ったもので、水風呂も備わり、公式にはサウナと水風呂を「お好きな時にお好きなだけ」使えるとある。外気浴は27㎡のテラスで取る。セルフロウリュができるかどうかは公式で明記を確認できていないため、蒸気まで部屋で完結させたい人は予約前に確かめてほしい。料金も公式に静的な金額を確認できていないので、ここには書かない。ホテル全体で1室だけという希少さが、この宿の選び方そのものだ。</p>
<h2>THE ROOT2 HOTEL — 東寺近く、1日1組の一棟貸しに井戸水の水風呂</h2>
<p><a href="../hotel/root2-hotel-kyoto.html">THE ROOT2 HOTEL</a>は、京都市南区・東寺近くの1日1組限定の一棟貸しだ。運営会社の公式ページに「客室内には専用のフィンランド式サウナを完備」とあり、水風呂は井戸水を使い、休憩スペースも備わる。定員は最大14名で、他の宿泊者と動線が重ならない静けさが売りになる。ロウリュの可否は確認中で、外気浴専用スペースの公式明記も取れていない。料金は公式に静的な金額を確認できていないため書かない。GOOD NATUREが「ホテルの中の1室」なら、こちらは「棟ごと借りる京都」で、大人数の滞在にも開かれている。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>GOOD NATUREの対象はガーデンビューテラスルーム1室だけです。他の客室タイプには客室サウナは付きません。</li>
<li>ロウリュは両軒とも確認中です。蒸気が必須なら、予約前に宿へ確認してください。</li>
<li>料金は両軒とも公式の静的金額が取れていないため載せていません。日程・人数を指定して予約先で総額を確認してください。</li>
<li>京都府内の他の宿は<a href="kyoto-sauna-rooms.html">京都で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'京都市のサウナ付きの宿',BODY1)

SLUG2='myoko-city-sauna-rooms'
TITLE2='妙高市のサウナ付きの宿2軒｜全9棟サウナのSOBOKUと、「永久」「永遠」の2室だけのサウナイン'
H1_2='妙高市のサウナ付きの宿2軒 — 全棟に熱がある宿と、2室に絞った宿'
DESC2='新潟県妙高市で客室サウナが公式確認できた2軒だけを紹介。HOTEL SOBOKUは全9棟にプライベートサウナ、よもぎパックのセルフロウリュと氷入りの水風呂。サウナイン新潟妙高高原は客室サウナが「永久」「永遠」の2室だけで、水風呂・ロウリュは確認中と明記しました。'
BODY2="""<p class="meta">掲載は、妙高市内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。全9棟にサウナがある宿と、客室サウナが2室だけの宿。同じ妙高高原でも、熱の置き方が対照的です。</p>
<p class="lead">妙高高原の冷たい空気の中を歩いて宿に着く。棟の扉を閉めれば、よもぎの蒸気が立つ。氷の入った水に浸かって、テラスに出れば山の空気がそのまま外気浴になる。雪国の宿だからこそ成立する一巡だ。</p>
<h2>HOTEL SOBOKU — 全9棟にプライベートサウナ、よもぎパックのロウリュと氷入りの水風呂</h2>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>は、全9棟すべてにプライベートサウナを備える宿だ。棟選びでサウナの有無を悩まなくてよく、景色と広さで決められる。セルフロウリュはアロマ水ではなく、よもぎパックで蒸気を立てる方式で、水風呂には氷が入り、外気浴はテラスで取る。基本定員は1〜5名だ。料金は公式に静的な金額を確認できていないため、ここには書かない。熱・蒸気・氷の水・テラスと、部屋側で一巡がそろう組み立てである。</p>
<h2>サウナイン新潟妙高高原 — 客室サウナは「永久」「永遠」の2室だけ</h2>
<p><a href="../hotel/sauna-in-myoko.html">サウナイン新潟妙高高原</a>は、施設名にサウナを冠する専門型の宿で、客室サウナがあるのは「永久」「永遠」の2室だけと公式FAQがはっきり線を引いている。定員は最大12名／6名（客室により異なる）で、料金は50,000円〜／室（1室目安）が確認できている。水風呂・ロウリュ・外気浴については公式の明記を確認できていないため、冷まし方まで含めて選びたい人は予約前に宿へ確かめてほしい。対象が2室とはっきりしている分、狙って予約できる宿だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>サウナインの対象は「永久」「永遠」の2室だけです。他の客室には客室サウナは付きません。予約画面で部屋名を選んでください。</li>
<li>水風呂・ロウリュ・外気浴が公式にそろって確認できているのはHOTEL SOBOKUだけです。サウナイン側は確認中と明記しています。</li>
<li>SOBOKUは冬季の積雪地域です。アクセスの最新状況は公式サイトで確認してください。</li>
<li>新潟県内の他の宿は<a href="niigata-sauna-rooms.html">新潟で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'妙高市のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [
  (SLUG1,H1_1,'エリア深掘り。京都市で客室サウナが公式確認できた2軒だけを集めました。GOOD NATUREの1日1室のテラスサウナと、東寺近くの一棟貸しROOT2です。'),
  (SLUG2,H1_2,'エリア深掘り。妙高市で客室サウナが公式確認できた2軒だけを集めました。全9棟サウナのHOTEL SOBOKUと、客室サウナが2室だけのサウナイン新潟妙高高原です。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'エリア深掘り（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)
