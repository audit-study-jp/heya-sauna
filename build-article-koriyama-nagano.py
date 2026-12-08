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

SLUG1='koriyama-city-sauna-rooms'
TITLE1='郡山市のサウナ付きの宿2軒｜市街の特別室52.6㎡と、猪苗代湖畔の1日1組ヴィラ'
H1_1='郡山市のサウナ付きの宿2軒 — 市街のホテルの特別室と、湖畔の1日1組ヴィラ'
DESC1='郡山市内で客室・棟のサウナが公式に確認できた2軒を紹介。市街のHOTEL C&I KORIYAMAは特別室2タイプ（52.6㎡・各定員2名）の風呂にジェットバスと客室サウナ。湖南町のLakehide Konanは猪苗代湖畔の1日1組ヴィラ（最大12名）で、サウナは最大5名。どちらも水風呂と料金は公式で確認できていない点まで、そのまま書いています。'
BODY1="""<p class="meta">掲載は、郡山市内で客室または棟専用のサウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。市街のホテルと、同じ市内でも猪苗代湖畔の湖南町にあるヴィラ。前の便で「郡山は1軒」と数えたのは市街だけを見たためで、市域で数え直すと2軒になる。</p>
<p class="lead">郡山の駅前に着いた夜、52.6㎡の特別室の風呂場でジェットバスの湯に浸かり、そのまま隣のサウナへ移る。もう1軒は逆向きで、湖のほとりのヴィラを1日1組で借り切り、最大5名のサウナに代わる代わる入る。同じ郡山市でも、熱の使い方はこれだけ違う。</p>
<h2>市街の特別室、風呂とサウナが地続き — HOTEL C&amp;I KORIYAMA</h2>
<p><a href="../hotel/ci-koriyama.html">HOTEL C&amp;I KORIYAMA</a>は、郡山市街のホテルで、サウナ付きは特別室の2タイプだけだ。各タイプ52.6㎡・定員2名で、ジェットバス付きの風呂に客室サウナが併設されている。湯に浸かる場所と熱に入る場所が同じ風呂場に収まっているから、移動は数歩で済む。出張や駅起点の旅で、市街から離れずに部屋の熱を持てるのがこの宿の形である。水風呂とセルフロウリュ、外気浴の場所は公式で明記を確認できていない。料金も公式で静的に確認できていないため、この記事では金額を書いていない。</p>
<h2>猪苗代湖畔、1日1組のヴィラに最大5名のサウナ — Lakehide Konan</h2>
<p><a href="../hotel/lakehide-konan.html">Lakehide Konan</a>は、郡山市湖南町・猪苗代湖畔の1日1組ヴィラで、最大12名まで泊まれる。棟専用のサウナは最大5名まで入れる広さで、家族やグループで順番を気にせず回せる。屋外にはバスタブとシャワーがあるが、外気浴としての公式の明記は確認中とした。水風呂とセルフロウリュも公式で明記を確認できていない。湖のそばで大人数の熱を楽しむ宿だが、水の形は予約前に確かめてほしい。料金も公式で静的に確認できていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>HOTEL C&amp;I KORIYAMAでサウナが付くのは特別室2タイプだけです。予約画面で客室タイプまで確認してください。</li>
<li>2軒とも、水風呂とセルフロウリュは公式で確認できていません。水風呂が必須なら、予約前に施設へ直接確かめてください。</li>
<li>2軒とも料金は公式で静的に確認できていません。金額は予約画面で、日程と人数を指定して総額を確認してください。</li>
<li>福島県の他の宿は<a href="../area/tohoku.html">東北地方エリア</a>と<a href="fukushima-sauna-rooms.html">福島の特集</a>からも探せます。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'郡山市のサウナ付きの宿',BODY1)

SLUG2='nagano-city-sauna-rooms'
TITLE2='長野市のサウナ付きの宿2軒｜戸隠高原の薪サウナと、HARVIA・ロウリュ・水風呂が揃うスイート'
H1_2='長野市のサウナ付きの宿2軒 — 戸隠の薪ストーブと、市内のスイートのHARVIA'
DESC2='長野市内で客室・専用サウナが公式に確認できた2軒を紹介。戸隠高原のEarthboat Togakushiは定員3名・フィンランド式の薪ストーブサウナに専用水風呂とインフィニティチェア。SAUNA VILLA 然はスイート／ジュニアスイートにHARVIA製の客室サウナがあり、セルフロウリュ・水風呂・外気浴デッキまで公式確認済み。どちらも料金は公式で確認できていない点まで、そのまま書いています。'
BODY2="""<p class="meta">掲載は、長野市内で客室または専用サウナが公式情報で確認できた2軒だけです（2026年12月9日時点）。戸隠高原まで上がる1軒と、市内のスイートにサウナを持つ1軒。前の便で「長野市は1軒」と数えたのは市街だけを見たためで、市域で数え直すと2軒になる。</p>
<p class="lead">戸隠の森の中で薪ストーブの火が燃え、熱のあとは水風呂へ、そのままインフィニティチェアに深く倒れ込む。もう1軒では、市内のスイートの扉を閉めた瞬間から、HARVIAの熱と自分の柄杓だけの時間が始まる。長野市の2軒は、山へ上がるかどうかで旅の形が決まる。</p>
<h2>戸隠高原、薪ストーブの熱と水風呂 — Earthboat Togakushi</h2>
<p><a href="../hotel/earthboat-togakushi.html">Earthboat Togakushi</a>（長野市戸隠、戸隠高原）は、定員3名の独立した客室に専用のフィンランド式サウナ（薪ストーブ）が付く拠点だ。専用の水風呂があり、外気浴は脚が心臓よりやや高くなる姿勢で深く倒れるインフィニティチェアで取る。拠点の特徴には露天風呂も挙がっている。チェックイン14時、チェックアウト10時という時間も公式に出ている。アロマオイルと柄杓は設備にあるが、ロウリュができるかの明記は確認中とした。料金は公式で静的に確認できていない。</p>
<h2>スイートにHARVIA、水と外まで揃う — SAUNA VILLA 然</h2>
<p><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>（長野市）は、スイートとジュニアスイートに部屋付きのサウナ（HARVIA製）がある宿だ。セルフロウリュができて、水風呂があり、外気浴デッキまであることが公式で確認できている。熱、水、休む場所の3つが部屋の側で完結する形で、定員はタイプにより最大6名と2名に分かれる。市街の滞在のまま、移動なしで一巡できるのがこの宿の強みである。料金は公式で静的に確認できていないため、金額は書いていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>SAUNA VILLA 然でサウナが付くのはスイート／ジュニアスイートです。定員もタイプで違うため、予約画面でタイプ名と定員を確認してください。</li>
<li>Earthboat Togakushiのロウリュ可否は公式の明記を確認中です。アロマオイルと柄杓の設備だけで判断せず、気になる場合は施設へ確かめてください。</li>
<li>2軒とも料金は公式で静的に確認できていません。金額は予約画面で、日程と人数を指定して総額を確認してください。</li>
<li>長野県の他の宿は<a href="../area/chubu.html">中部地方エリア</a>と<a href="nagano-sauna-rooms.html">長野の特集</a>からも探せます。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'長野市のサウナ付きの宿',BODY2)

def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 (SLUG1, H1_1, 'エリア深掘り。郡山市内で客室・棟のサウナが確認できた2軒だけを集めました。市街のHOTEL C&I KORIYAMAは特別室2タイプ（52.6㎡・各定員2名）にジェットバス付き風呂と客室サウナ、湖南町のLakehide Konanは猪苗代湖畔の1日1組ヴィラ（最大12名）で最大5名のサウナ。水風呂と料金が未確認な点まで開示しています。'),
 (SLUG2, H1_2, 'エリア深掘り。長野市内で客室・専用サウナが確認できた2軒だけを集めました。戸隠高原のEarthboat Togakushiは定員3名・薪ストーブのフィンランド式サウナに専用水風呂とインフィニティチェア、SAUNA VILLA 然はスイートにHARVIA製サウナとセルフロウリュ・水風呂・外気浴デッキ。料金が未確認な点まで開示しています。'),
]
added=0
for slug,h1,desc in cards:
    if slug in s: continue
    card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
    sec=s.find('エリア深掘り（')
    assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]; added+=1
if added:
    s=bump(s, r'エリア深掘り（(\d+)本）', added)
    io.open(p,'w',encoding='utf-8').write(s)
print('top cards added:', added)
