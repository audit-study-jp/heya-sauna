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

SLUG1='takeo-city-sauna-rooms'
TITLE1='武雄市のサウナ付きの宿2軒｜庭園の老舗ホテルと、武雄温泉のサウナ特化ホテル'
H1_1='武雄市のサウナ付きの宿2軒 — 庭園の宿の新客室と、温泉街のサウナホテル'
DESC1='佐賀県武雄市で客室サウナが公式確認できた2軒だけを紹介。御船山楽園ホテルの本館サウナ付新客室205・206（定員2名）と、OND HOTELのサウナ・水風呂付き特別客室。水風呂やロウリュが確認中の一方は、その旨を明記しました。'
BODY1="""<p class="meta">掲載は、武雄市内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。同じ武雄温泉の宿でも、片方は大浴場で有名な老舗ホテルの新客室、もう片方はサウナを看板にしたホテルで、熱の置き方が正反対です。</p>
<p class="lead">武雄温泉の駅を降りて、湯の街を歩く。夕食のあと大浴場へ行く代わりに、自分の部屋の扉を閉めて熱に入る。武雄でその過ごし方ができる宿は、いま確認できている範囲で2軒だけだ。</p>
<h2>御船山楽園ホテル — 本館のサウナ付新客室は205・206の2室だけ</h2>
<p><a href="../hotel/mifuneyama-rakuen.html">御船山楽園ホテル</a>の対象は、本館のサウナ付新客室205・206（定員2名）だ。公式FAQには、この新サウナルーム客室は滞在中いつでも利用できると明記されている。大浴場「らかんの湯」とは別の、部屋の中の熱である。料金は39,930円〜／名（1泊2食の参考料金・公式客室ページ）で、公式FAQの全体目安は約20,000〜50,000円／泊と幅がある。水風呂・ロウリュ・外気浴の有無は公式で明記を確認できていないため、冷まし方まで含めて選びたい人は予約前に宿へ確かめてほしい。庭園を歩く昼と、部屋で熱に入る夜。老舗の滞在に、部屋のサウナが1枚加わる形だ。</p>
<h2>OND HOTEL — 客室に水風呂まで備わる、武雄温泉のサウナ特化ホテル</h2>
<p><a href="../hotel/ond-hotel.html">OND HOTEL</a>は公式サイトで「サウナや水風呂を備えた特別な客室」を掲げる、武雄温泉のサウナ特化ホテルだ。対象客室の定員は最大4名で、客室に水風呂があることまで公式トップで明記されている。館内には薪サウナ・スチームサウナ・プライベートサウナもあり、館内サウナではセルフロウリュができる。ただし客室サウナ側でロウリュができるかは確認中なので、蒸気まで部屋で完結させたい人は先に確かめたい。客室の熱と館内の熱、二段で回せるのがこの宿の組み立てだ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>御船山楽園ホテルの対象は本館205・206の2室だけです。他の客室タイプには客室サウナは付きません。予約画面で部屋番号のタイプを選んでください。</li>
<li>水風呂が公式に明記されているのはOND HOTELの対象客室だけです。御船山楽園ホテルは水風呂・ロウリュ・外気浴が確認中のため、冷まし方は予約前に確認を。</li>
<li>佐賀県内の他の宿は<a href="saga-sauna-rooms.html">佐賀で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'武雄市のサウナ付きの宿',BODY1)

SLUG2='yugawara-town-sauna-rooms'
TITLE2='湯河原町のサウナ付きの宿2軒｜タイプで水風呂が変わる白雲荘と、露天風呂付きの結唯'
H1_2='湯河原町のサウナ付きの宿2軒 — 部屋のタイプで熱と水の組み合わせが変わる町'
DESC2='神奈川県湯河原町で客室サウナが公式確認できた2軒だけを紹介。白雲荘は漱石・藤村・東雲の3タイプで水風呂の有無が違い、奥湯河原 結唯は本館3室に露天風呂＋ロウリュ付きサウナ＋水風呂。タイプ名まで含めて選び方を明記しました。'
BODY2="""<p class="meta">掲載は、湯河原町内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。どちらも湯河原町宮上にありながら、白雲荘は「タイプを選ぶ宿」、結唯は「本館3室にそろう宿」で、選び方が違います。</p>
<p class="lead">湯河原の坂を上って宿に着く。部屋の扉を開けると、湯の匂いのそばにサウナの木の匂いがある。熱に入って、水で冷まして、露天の湯で締める。その一巡が部屋の中で終わる宿が、この町には2軒ある。</p>
<h2>万葉の里 白雲荘 — 漱石・藤村・東雲、タイプで水風呂が違う</h2>
<p><a href="../hotel/hakuunsou-yugawara.html">万葉の里 白雲荘</a>の対象は客室「漱石」「藤村」「東雲」の3タイプで、サウナはドライ（80〜90℃）とロウリュ（70〜80℃）の2系統がある。水風呂は東雲にはあり、藤村にはなく、漱石は内風呂で代用する形と、タイプごとに冷まし方が違う。外気浴はバルコニーで取る。料金の確認が取れているのは藤村（新館離れ・サウナ露天風呂付き）で、30,800円〜／名（2名様1室利用時・素泊まり・平日限定／公式予約エンジン489banの客室別プラン一覧）。「白雲荘なら水風呂があるはず」で選ぶとタイプを取り違えるので、部屋名まで見て選んでほしい。</p>
<h2>奥湯河原 結唯 -YUI- — 本館3室に、露天風呂とロウリュと水風呂</h2>
<p><a href="../hotel/okuyugawara-yui.html">奥湯河原 結唯 -YUI-</a>の対象は、2026年5月にリニューアルした本館3室だ。客室露天風呂に加えて、ロウリュ付きのプライベートサウナと水風呂が備わる。熱・蒸気・水・湯の4つが部屋側にそろう組み立てで、外気浴専用スペースの公式明記だけは確認中だ。料金は公式に静的な金額を確認できていないため、ここには書かない。白雲荘が「タイプで選ぶ」宿なら、結唯は「本館3室のどれでも同じ組み立てで入れる」宿として読める。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>白雲荘は水風呂の有無がタイプで違います（東雲＝あり／藤村＝なし／漱石＝内風呂で代用）。水風呂が必須なら東雲を選んでください。</li>
<li>結唯の対象は本館3室です。別棟側の客室は対象に含めていません。</li>
<li>箱根・湯河原エリア全体の選び方は<a href="hakone-yugawara-sauna-rooms.html">箱根・湯河原で客室サウナ付きの宿を選ぶ</a>にもまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'湯河原町のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [
  (SLUG1,H1_1,'エリア深掘り。武雄市で客室サウナが公式確認できた2軒だけを集めました。御船山楽園ホテルの本館サウナ付新客室205・206と、OND HOTELのサウナ・水風呂付き特別客室です。'),
  (SLUG2,H1_2,'エリア深掘り。湯河原町で客室サウナが公式確認できた2軒だけを集めました。白雲荘はタイプで水風呂の有無が違い、結唯は本館3室に露天風呂＋ロウリュ＋水風呂がそろいます。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'エリア深掘り（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)
