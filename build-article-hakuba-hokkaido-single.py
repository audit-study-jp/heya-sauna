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

# ---------- 1. 白馬・青木湖 2軒 ----------
SLUG1='hakuba-area-sauna-rooms'
TITLE1='白馬・青木湖のサウナ付きの宿2軒｜薪ストーブのEarthboat白馬と、ロウリュができる青木湖畔の全3棟ヴィラ'
H1_1='白馬・青木湖のサウナ付きの宿2軒 — 薪の熱と、湖畔のロウリュ'
DESC1='長野県の白馬村と青木湖畔（大町市）に1軒ずつある掲載2軒だけを紹介。Earthboat Hakubaは全室プライベートサウナ付き・薪ストーブのフィンランド式で巨大樽水風呂があり、Lakeside villa SUI HAKUBAは青木湖畔の全3棟ヴィラでロウリュ可。水風呂とロウリュの確認状況は宿ごとに違うため、そのまま明記した。'
BODY1="""<p class="meta">長野県北安曇郡白馬村と、隣の大町市・青木湖畔に、掲載は1軒ずつあります（2026年12月9日時点）。どちらも一棟・一室ごとにサウナが付く形ですが、熱の作り方が薪ストーブと電気式のロウリュ対応で分かれます。水風呂の確認状況も逆に近いため、2軒を並べて読み分けられるようにしました。</p>
<p class="lead">夕方、白馬村の宿に着く。薪ストーブに火が入り、部屋の外の巨大な樽の水で冷ます。青木湖畔では、湖を見ながら自分のタイミングで水をかける。山の夜は早く、熱に入る時間だけがゆっくり流れます。</p>
<h2>白馬村 — 薪ストーブと巨大樽水風呂のEarthboat</h2>
<p><a href="../hotel/earthboat-hakuba.html">Earthboat Hakuba</a>（長野県北安曇郡白馬村）は、全室プライベートサウナ付きの独立した客室（定員3名）で、熱は薪ストーブのフィンランド式。水風呂は専用のものに加えて「巨大樽水風呂」も施設・サービスの案内に出ている。施設にはロウリュバーの案内もあるが、客室サウナでロウリュができるかどうかの切り分けは公式で確認できていないため、ここでは確認中としておく。外気浴の場所も確認中だ。チェックイン15:00／チェックアウト10:00。全国11拠点の違いは<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>にまとめている。</p>
<h2>青木湖畔 — ロウリュができる全3棟のヴィラ</h2>
<p><a href="../hotel/sui-hakuba.html">Lakeside villa SUI HAKUBA</a>（長野県大町市・青木湖畔）は、全3棟のヴィラに棟専用のプライベートサウナが付く一棟貸し（定員4名）。ロウリュはできると運営発表で確認できている。いっぽう水風呂と外気浴は、公式で明記を確認できていないため確認中とする。湖畔の宿なので冷まし方は湖の空気が中心になる、と決めつけず、予約前に水風呂の有無を宿へ確認してほしい。料金はどちらの宿も公式の静的表示を確認できていないため、金額は書かない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>Earthboat Hakubaは水風呂まで確認できていますが、客室サウナでのロウリュ可否と外気浴の場所は確認中です。</li>
<li>SUI HAKUBAはロウリュ可まで確認できていますが、水風呂・外気浴は確認中です。水風呂ありの一巡が必須なら、予約前に宿へ直接聞いてください。</li>
<li>白馬エリアでゲレンデに近い宿を探す場合は<a href="ski-slope-sauna-rooms.html">ゲレンデに近いサウナ付きの宿</a>、湖のそばという切り口では<a href="lakeside-sauna-rooms.html">湖のそばで入るサウナ付きの宿</a>もあわせてどうぞ。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'白馬・青木湖のサウナ付きの宿',BODY1)

# ---------- 2. 北海道の単独エリア 8軒 ----------
SLUG2='hokkaido-onsen-single-sauna-rooms'
TITLE2='北海道の温泉地に1軒ずつあるサウナ付きの宿8軒｜函館・朝里川・帯広・阿寒湖・知床・洞爺湖・登別・富良野'
H1_2='北海道の温泉地に1軒ずつあるサウナ付きの宿8軒 — 札幌圏とニセコの外側'
DESC2='北海道の掲載20軒のうち、札幌圏・定山渓・ニセコ・ルスツを除き、各エリアに1軒ずつだけある8軒を紹介。函館のウェルネス棟スイート、朝里川の低温サウナ2室限定、帯広のサウナツイン「ととのえ」57,000円、阿寒湖の貴賓室、知床の100㎡スイート、洞爺湖の展望サウナ90℃、登別の特別室、富良野のタイプで分かれるヴィラ。水風呂・ロウリュの確認状況もそのまま書いた。'
BODY2="""<p class="meta">北海道の掲載は20軒です（2026年12月9日時点）。札幌市街と定山渓、ニセコ・ルスツに集まっている分を取り除くと、残るエリアはどこも1軒ずつだけになります。この特集はその8軒を集めました。エリアごとに宿が1軒しかないぶん、比べる相手は「その土地へ行くかどうか」そのものになります。</p>
<p class="lead">夜、洞爺湖のテラスで湖の水をかけ流す水風呂に入る。知床ではオホーツク海を見渡すテラスで休む。帯広ではバスタブの水で冷まして、テラスの椅子に座る。土地ごとに、水の冷まし方がまるごと違います。</p>
<h2>道南・道央の温泉地 — 函館／朝里川／洞爺湖／登別</h2>
<p><a href="../hotel/biaclyn-hakodate.html">HOTEL BIACLYN HAKODATE</a>（北海道函館市）は、ウェルネス棟スイートにHUUM社製のプライベート・ドライサウナが付く。定員は1〜2名で、水風呂はあると確認できている。ロウリュと外気浴は公式の明記が確認できていないため確認中だ。</p>
<p><a href="../hotel/classe-hotel-otaru.html">小樽朝里クラッセホテル</a>（北海道小樽市・朝里川温泉）は、低温サウナと室内温泉が付くプレミアム和洋室［fooga］（68㎡）が2室だけ。サウナは1〜2人用の低温タイプで、定員は最大5名。水風呂・ロウリュ・外気浴はいずれも公式の明記が確認できていない。熱の強さより、部屋の中で温泉と低温の熱を行き来する滞在として読んでほしい。</p>
<p><a href="../hotel/toya-manseikaku.html">洞爺湖万世閣</a>（北海道虻田郡洞爺湖町・洞爺湖温泉）は、西館7階の特別室サウナ付客室・レイクビュー（90㎡・定員4名）に展望サウナ（saunoa room、90℃まで調節可）が付く。水風呂はテラスにあり、洞爺湖の水をかけ流すと公式に出ている。ロウリュもでき、外気浴は同じテラスで取れる。この8軒では熱・水・休の材料が最もそろった1軒だ。</p>
<p><a href="../hotel/yumoto-noboribetsu.html">ホテルゆもと登別</a>（北海道登別市・登別温泉）は、天然温泉とサウナが付く特別室（70㎡・和洋室、定員2名）があり、客室サウナでセルフロウリュができる。水風呂と外気浴は公式の明記が確認できていないため確認中とする。温泉地の中心で、部屋の中だけで熱と湯を済ませられる形だ。</p>
<h2>道東・道北 — 帯広／阿寒湖／知床／富良野</h2>
<p><a href="../hotel/hokkaido-hotel.html">森のスパリゾート 北海道ホテル</a>（北海道帯広市）は、サウナツイン「ととのえ」（31㎡・定員1〜3名）にプライベートサウナが付く。水風呂は専用の槽ではなくバスタブを水風呂として使う形で、ロウリュはでき、外気浴はテラスのととのい椅子2脚。料金は正規料金57,000円（税・サービス料込、公式客室ページ表示）が確認できている。帯広駅から車で約5分と、道東の移動の拠点にもしやすい。</p>
<p><a href="../hotel/new-akan-hotel.html">ニュー阿寒ホテル</a>（北海道釧路市・阿寒湖温泉）は、シャングリラ館「貴賓室」（定員最大6名）に完全個室のプライベートサウナが付く。ロウリュにはホテルオリジナルのアロマウォーターを使う。水風呂は公式の記載がなく、ジャグジーバスがあるとだけ出ている。外気浴も公式の記載なしのため、水で冷ます一巡を前提にしないでほしい。</p>
<p><a href="../hotel/kitakobushi-shiretoko.html">北こぶし知床 ホテル＆リゾート</a>（北海道斜里郡斜里町・ウトロ）は、西館7Fのオホーツク倶楽部サウナ付スパスイート（100㎡・定員4名）にセルフロウリュ式サウナと専用の水風呂がある。外気浴はテラスのととのいスペースで、オホーツク海（冬は流氷）を望む。道東の端まで行く理由を、部屋の設備だけで作れる宿だ。</p>
<p><a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a>（北海道富良野市）は、100㎡超のヴィラ各タイプ（定員はタイプ別に8〜10名）で、サウナ付きの明記があるのはEタイプ、水風呂があるのはAタイプと、付く設備がタイプで分かれる。サウナは最大100℃で、ロウリュはでき、外気浴スペースもある。タイプ名を確認せずに予約すると、サウナか水風呂のどちらかが付かないことがある点がいちばんの注意点だ。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>富良野は「サウナはEタイプ／水風呂はAタイプ」とタイプで設備が分かれます。両方ほしい場合は、予約前に宿へタイプの組み合わせを確認してください。</li>
<li>函館・朝里川・登別は水風呂やロウリュの公式明記が取れていない項目があります（各軒の本文に確認中と明記）。</li>
<li>阿寒湖のニュー阿寒ホテルは水風呂の公式記載がありません。冷水浴が必須なら、洞爺湖・知床・帯広から先に見てください。</li>
<li>札幌圏と定山渓の宿は<a href="sapporo-city-sauna-rooms.html">札幌市街のサウナ付きの宿</a>と<a href="jozankei-sauna-rooms.html">定山渓のサウナ付きの宿</a>、道内全体は<a href="hokkaido-tohoku-sauna-rooms.html">北海道・東北で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'北海道の温泉地に1軒ずつある宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [
  (SLUG1,H1_1,'エリア深掘り。白馬村と青木湖畔に1軒ずつある掲載2軒だけを集めました。薪ストーブと巨大樽水風呂のEarthboat白馬と、ロウリュができる全3棟ヴィラのSUI白馬です。'),
  (SLUG2,H1_2,'エリア深掘り。札幌圏・定山渓・ニセコ・ルスツを除き、北海道の各エリアに1軒ずつだけある8軒を集めました。函館・朝里川・帯広・阿寒湖・知床・洞爺湖・登別・富良野です。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec_i=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec_i); assert i>=0, slug
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'エリア深掘り（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)
