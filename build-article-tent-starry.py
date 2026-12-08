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

SLUG1='tent-sauna-rooms'
TITLE1='テントサウナのある宿3軒｜棟に付く島のテント、屋上の貸切、海辺のオプション'
H1_1='テントサウナのある宿3軒 — 棟専用・屋上貸切・海辺オプション、付き方が3軒とも違う'
DESC1='掲載265軒のうち、サウナの種別がテントサウナと公式に確認できたのは3軒だけ。生口島LEMON FARM GLAMPINGはサウナ付き2棟の棟専用、大阪港HOTEL SAILSは屋上の貸切（水風呂なし・ヘッドシャワー）、鳴門Ocean Retreat NARUTOは海辺の有料オプションで設営と火起こしはスタッフ対応。付き方と条件の違いを、そのまま書いています。'
BODY1="""<p class="meta">掲載は、対象の客室・棟・施設のサウナ種別が「テントサウナ」と公式情報で確認できた3軒だけです（2026年12月9日時点）。グランピングの宿は他にもありますが、サウナが箱型やバレル型の宿は数に入れていません。3軒は、テントの付き方そのものが違います。</p>
<p class="lead">夕方、レモン畑の島でテントの幕を開けて熱に入る。大阪港ではホテルの屋上に上がり、貸し切りのテントとジャグジーを往復する。鳴門では海辺にテントが立ち、火起こしまでスタッフが済ませてくれている。同じテントサウナでも、旅の組み立ては3軒でまるで違う。</p>
<h2>棟に付くテント — LEMON FARM GLAMPINGしまなみ（広島・尾道 生口島）</h2>
<p><a href="../hotel/lemon-farm-glamping.html">LEMON FARM GLAMPINGしまなみ</a>は、生口島の全8棟のうち、サウナスイートヴィラとサウナパノラマドームの2棟だけに棟専用のテントサウナが付く。棟名に「サウナ」と付く2棟を選べば取り違えはない。料金はサウナパノラマドームが15,400円〜／名（素泊まり・税込・5名様1室利用時、運営予約ポータルの施設詳細表）で、島の滞在に熱が標準で付いてくる形だ。水風呂・セルフロウリュ・外気浴の場所は公式で明記を確認できていないため、この宿は「水の形は予約前に確かめる宿」として読んでほしい。</p>
<h2>屋上を貸し切るテント — HOTEL SAILS（大阪・大阪港）</h2>
<p><a href="../hotel/hotel-sails-osaka.html">HOTEL SAILS</a>は、大阪港駅3番出口から徒歩1分のホテルの屋上に、宿泊者限定・事前予約制の貸切テントサウナ（ストーブ完備）がある。冷ましは割り切られていて、水風呂はなく、クールダウンはヘッドシャワー。その代わり最大4名の屋外ジャグジーと、大阪湾を望むテラスでの外気浴がある。屋上施設の料金は2名6,000円／追加1名ごとに3,000円／テントサウナ1セット付き11,000円（公式サイト英語ページの表示、税込・税別は公式で確認できず）。テントサウナは小学生以下の利用が利用規約で禁止されている点も、家族連れは先に知っておきたい。</p>
<h2>海辺に足すテント — Ocean Retreat NARUTO（徳島・鳴門）</h2>
<p><a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>は、建物の2階ワンフロアを1日1組で貸し切る宿で、海辺のテントサウナは宿泊に含まれる設備ではなく、事前予約制の有料オプションだ。宿泊者は15:00スタートで、テントの設営・火起こし・片付けはスタッフ対応、タオルとサンダルは無料レンタル。持っていくのは水着と着替えだけ、という手軽さがこの形の良さである。利用は小学生（10歳）以上が目安で、台風・強風・大雨で中止の場合はオプション料金が全額返金される。水風呂の明記は公式にない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>LEMON FARM GLAMPINGでテントサウナが付くのは2棟だけです。他の6棟には付かないため、棟名まで確認してください。</li>
<li>HOTEL SAILSの屋上施設は宿泊者限定・事前予約制で、予約は電話です。水風呂はありません。</li>
<li>Ocean Retreat NARUTOのテントサウナは宿泊とは別枠の有料オプションです。宿の予約だけでは使えません。</li>
<li>形の近い宿は<a href="glamping-sauna-rooms.html">グランピング特集（9軒）</a>と<a href="rooftop-sauna-rooms.html">屋上特集（6軒）</a>からも探せます。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'テントサウナのある宿',BODY1)

SLUG2='starry-sky-sauna-rooms'
TITLE2='星空の下で入るサウナ付きの宿4軒｜外気浴が星空、テラスが星空、湖に映る星空'
H1_2='星空の下で入るサウナ付きの宿4軒 — 星空は、熱のあとの景色'
DESC2='星空とサウナの結びつきが公式情報で確認できた4軒だけを紹介。利府SOU.は星空の下の外気浴が公式予約ページに明記、遠野Lienは築70年古民家のサウナ小屋と焚き火と星空、本部ILUVIOは星空テラス（サウナの設置場所は確認中）、白樺湖Earthboatは湖に映る星空。星空の出どころが4軒で違う点まで、そのまま書いています。'
BODY2="""<p class="meta">掲載は、星空とサウナ滞在の結びつきが公式情報で確認できた4軒だけです（2026年12月9日時点）。「田舎だから星が見えそう」という推測では載せていません。外気浴の場所として星空が公式に出ている宿、星空テラスを持つ宿、湖に映る星空を公式が言葉にしている宿に限っています。</p>
<p class="lead">夜、薪サウナから出て湧き水で冷まし、椅子に倒れ込むと頭の上に星が広がっている。古民家の庭では焚き火のそばで熱を冷まし、白樺湖では水面にもう一つの空が映る。客室にサウナがある宿の夜は、最後の一回を星の下で終えられるかどうかで、思い出の残り方が変わる。</p>
<h2>外気浴そのものが星空の下 — SOU. -SAUNA&amp;HOTEL-（宮城・利府）</h2>
<p><a href="../hotel/sou-rifu.html">SOU. -SAUNA&amp;HOTEL-</a>は、1日1組でサウナ棟と宿泊棟を貸し切る施設で、公式予約ページに薪サウナ・湧き水の水風呂・星空の下での外気浴が並んで明記されている。熱と水と星空が、施設側の言葉で一続きになっているのはこの4軒の中でもここだけだ。最大6名まで泊まれる。料金は公式で静的に確認できていないため金額は書いていない。セルフロウリュの可否も確認中とした。</p>
<h2>古民家の庭、焚き火と星空とサウナ小屋 — Lien遠野（岩手・遠野）</h2>
<p><a href="../hotel/lien-tono.html">Lien遠野</a>は、築70年の古民家に1日1組で泊まり、庭のサウナ小屋で入る体験型の宿だ。宿泊は1泊2名まで26,000円（土曜・繁忙期28,000円）と公式の料金表が明快で、サウナ小屋の体験は別料金になる。焚き火と星空と熱を同じ夜に入れられるのがこの宿の夜の形で、客室にサウナがある形ではないことは先に断っておく。水風呂は公式で確認できていない。</p>
<h2>星空テラスを持つ243㎡のヴィラ — ILUVIO Resort Motobu（沖縄・本部）</h2>
<p><a href="../hotel/iluvio-motobu.html">ILUVIO Resort Motobu</a>は、1組限定・2LDK・243㎡のヴィラにプライベートサウナがあり、セルフロウリュができて水風呂も付く。公式サイトには星空テラスがあり、長さ12mのインフィニティプールも同じ敷地にある。ただしサウナの設置場所がそのテラスかどうかは公式で明記を確認できていないため、「星空の下で入る」とは書かず、テラスは夜の過ごし方として紹介するに留める。料金は46,667円〜／名（税込・食事なし、公式予約ポータルの11月〜3月限定プラン・3名様1室利用時）。</p>
<h2>湖に映る星空 — Earthboat Shirakabako（長野・白樺湖）</h2>
<p><a href="../hotel/earthboat-shirakabako.html">Earthboat Shirakabako</a>は、定員3名の客棟に薪ストーブのフィンランド式サウナと専用水風呂（温水利用可）を持つ拠点で、壁一面の窓が白樺湖を向いている。公式は「湖に映る星空」を滞在の内側にあるものとして言葉にしている。チェックイン15:00／チェックアウト10:00。ロウリュの可否と料金は公式で確認できていない。水面の星は天候次第だが、湖畔という立地そのものは変わらない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>星空の見え方は天候と月明かりに左右されます。4軒とも、星が見えることを保証する宿ではありません。</li>
<li>Lien遠野のサウナは客室設備ではなく庭のサウナ小屋の体験（別料金）です。宿泊予約と体験予約は分けて確認してください。</li>
<li>ILUVIOの星空テラスとサウナの位置関係は公式で確認中です。サウナから星が見える前提では選ばないでください。</li>
<li>夜の景色で選ぶなら<a href="sunset-sauna-rooms.html">夕日の特集（6軒）</a>、水の出どころで選ぶなら<a href="natural-water-cold-bath-rooms.html">天然水の水風呂特集（11軒）</a>もどうぞ。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'星空の下で入るサウナ付きの宿',BODY2)

def bump(s, pat, delta=2):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

# --- top index.html: 特集 section ---
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 (SLUG1, H1_1, 'テーマ特集。サウナの種別がテントサウナと公式に確認できた3軒だけを集めました。生口島の棟専用、大阪港の屋上貸切（水風呂なし・ヘッドシャワー）、鳴門の海辺オプション（設営と火起こしはスタッフ対応）。付き方の違いを開示しています。'),
 (SLUG2, H1_2, 'テーマ特集。星空とサウナの結びつきが公式に確認できた4軒だけを集めました。利府の星空の下の外気浴、本部の星空テラス、遠野の焚き火と星空、白樺湖に映る星空。星空の出どころが4軒で違う点まで開示しています。'),
]
added=0
for slug,h1,desc in cards:
    if slug in s: continue
    card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{desc}</p></div>\n'
    sec=s.find('特集（')
    assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]; added+=1
if added:
    s=bump(s, r'特集（(\d+)本）', added)
    io.open(p,'w',encoding='utf-8').write(s)
print('top cards added:', added)

# --- articles/index.html: 特集 section (sync script will recount/ItemList/sitemap) ---
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,title,desc in [(SLUG1,TITLE1,DESC1),(SLUG2,TITLE2,DESC2)]:
    if slug+'.html' in s: continue
    card=f'<div class="card"><h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p></div>'
    sec=re.search(r'(<section[^>]*>\s*<h2 class="read-cat">特集（\d+本）</h2>.*?)(</section>)', s, re.S)
    assert sec, 'feature section'
    s=s[:sec.start(2)]+'\n'+card+s[sec.start(2):]; added+=1
if added: io.open(p,'w',encoding='utf-8').write(s)
print('articles/index cards added:', added)
