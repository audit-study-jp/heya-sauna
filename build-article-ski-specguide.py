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

# ---------- Article 1: ski ----------
SLUG1='ski-slope-sauna-rooms'
TITLE1='ゲレンデに近いサウナ付きの宿4軒｜スキー場の中、中腹、至近で滑ったあとに熱へ'
H1_1='ゲレンデに近いサウナ付きの宿4軒 — 滑った足のまま、熱に入る'
DESC1='掲載265軒のうち、ゲレンデとの近さが公式情報で確認できた4軒だけを紹介。戸隠はスキー場の中、みなかみ藤原はゲレンデ中腹、宝台樹は標高1,000m超のゲレンデ、ニセコSANUはゲレンデ至近。エリアにスキー場があるだけの3軒は分離して開示しています。'
BODY1="""<p class="meta">掲載は、ゲレンデとの近さがその宿自身の公式情報で確認できた4軒だけです（2026年12月9日時点）。「スキー場のある町に建つ」だけでは数に入れていません。場内・中腹・至近という言葉が、宿の側の言葉として出ている宿に限っています。</p>
<p class="lead">夕方、板を脱いでブーツの雪を落とし、そのまま薪サウナの扉を開ける。水風呂で脚の熱を抜き、椅子に沈むと、窓の外ではゲレンデの灯りが点き始める。滑る日と入る日を分けなくていいのが、ゲレンデに近い宿の一番の贅沢だ。</p>
<h2>スキー場の中に建つ — Earthboat Togakushi（長野・戸隠）</h2>
<p><a href="../hotel/earthboat-togakushi.html">Earthboat Togakushi</a>は、戸隠高原のスキー場の中にある独立客室（定員3名）で、薪ストーブのフィンランド式サウナと専用の水風呂、露天風呂までが一棟にそろう。チェックインは14:00と早めで、到着日の午後から滑って入って、が組み立てやすい。ロウリュの可否は公式の明記を確認できていない。設備にはアロマオイルと柄杓があるため、蒸気を立てられる前提では選ばず、熱そのものを楽しむ宿として読んでほしい。</p>
<h2>ゲレンデ中腹の一棟 — Earthboat Minakami Fujiwara（群馬・みなかみ）</h2>
<p><a href="../hotel/earthboat-minakami-fujiwara.html">Earthboat Minakami Fujiwara</a>は、ゲレンデ中腹にある独立客室（定員3名）で、薪ストーブのフィンランド式サウナに水風呂と温泉露天風呂が付く。滑って冷えた体を、まず温泉で温め直してから熱に入る順番も組める。冬期のペット同伴はリフト移動のため小型犬・猫のみという条件が公式に出ている。家族で犬を連れて行く場合は、この一点を先に確かめておきたい。</p>
<h2>標高1,000m超のゲレンデで — Earthboat Minakami Hodaigi（群馬・みなかみ宝台樹）</h2>
<p><a href="../hotel/earthboat-minakami-hodaigi.html">Earthboat Minakami Hodaigi</a>は、宝台樹スキー場の標高1,000m超のゲレンデにある独立客室（定員3名）で、薪ストーブのフィンランド式サウナと専用水風呂を持つ。料金は44,000円〜（2名利用時・運営発表）と、この4軒では唯一、金額まで公式に出ている。標高が高いぶん夜の冷え込みは厳しく、水風呂のあとの外気浴は短く区切るのがこの高さの作法になる。</p>
<h2>ゲレンデ至近のキャビン — SANU 2nd Home ニセコ1st（北海道・ニセコ）</h2>
<p><a href="../hotel/sanu-niseko-1st.html">SANU 2nd Home ニセコ1st</a>は、2025年11月30日に開業したCABIN MOSS Largeの全室にプライベートサウナを備え、運営発表に「ゲレンデ至近」と「冬はスキー拠点」という位置づけが明記されている。最大6名まで泊まれ、天窓付きの風呂がある。ただし水風呂とロウリュは公式発表で明記を確認できていない。冷まし方を予約前に確かめる宿として、ここは正直にそう書いておく。</p>
<h2>分離掲載 — エリアにスキー場はあるが、近さの明記がない3軒</h2>
<p><a href="../hotel/niseko-northern-annupuri.html">ニセコノーザンリゾート・アンヌプリ</a>は、アンヌプリのスキー場を抱えるニセコの宿で、2025年12月のリニューアルで客室サウナ（デラックススイート60㎡）が新設された。水風呂はバスタブを使う形だ。<a href="../hotel/sui-hakuba.html">Lakeside villa SUI HAKUBA</a>は青木湖畔の全3棟に4名で入れるプライベートサウナがあり、宿自身が白馬のスキーの拠点になると書いている。ロウリュは対応する。<a href="../hotel/erusa-rusutsu.html">Erusa Rusutsu</a>は施設側が「ゲレンデの宿ではない」と明記したうえで、ルスツリゾートまで車で約2〜4分・無料送迎ありという距離の出し方をしている。HARVIAのプライベートサウナを全棟に備え、料金は1室94,500円〜（運営の公式物件一覧表示）。3軒とも良い宿だが、「ゲレンデに近い」と宿自身が言っているわけではないため、本編とは分けた。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>ゲレンデの営業期間とリフトの運行は天候で変わります。サウナの前に、滑れる日かどうかを先に確かめてください。</li>
<li>Earthboatの3拠点はロウリュ可否の公式明記が確認中です。アロマオイルと柄杓の設備だけで判断しないでください。</li>
<li>SANUニセコは水風呂の明記がありません。冷まし方にこだわる場合は予約前に問い合わせを。</li>
<li>雪の季節そのものを楽しむ宿は<a href="snow-season-sauna-rooms.html">雪の季節特集（7軒）</a>、冬の入り方そのものは<a href="winter-sauna-rooms.html">冬の客室サウナ特集</a>からも探せます。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'ゲレンデに近いサウナ付きの宿',BODY1)

# ---------- Article 2: spec-unconfirmed guide ----------
fac={f['slug']:f for f in json.load(open(BASE+'facilities.json',encoding='utf-8'))['facilities']}
s0=[f for f in fac.values() if f.get('spec_confirmed_score')==0]
s0.sort(key=lambda f:(f.get('area_name',''), f['slug']))
items=[]
for f in s0:
    loc = f["location"].split("。")[0]
    while loc.count('（') > loc.count('）') and '（' in loc:
        loc = loc[:loc.rfind('（')]
    price = f"料金は{f['price_basis']}が公式に出ている" if f.get('price_min') else "料金は公式で静かに確認できていない"
    agoda = "予約導線あり" if f.get('has_agoda_a8') else "予約導線は公式サイト側"
    items.append(f'<li><a href="../hotel/{f["slug"]}.html">{f["name"]}</a>（{loc}）— サウナは「{f["sauna_spec"]}」まで確認済み。{price}。{agoda}。</li>')
LIST='\n'.join(items)
SLUG2='spec-unconfirmed-sauna-rooms-guide'
TITLE2='水風呂・ロウリュ・外気浴が確認できていないサウナ付きの宿28軒｜聞くべき3つの質問'
H1_2='水風呂・ロウリュ・外気浴が公式で確認できていないサウナ付きの宿28軒 — 熱だけで選ぶときの聞き方'
DESC2='掲載265軒のうち、水風呂・ロウリュ・外気浴の3点とも公式情報で確認できていない28軒を全件開示。サウナがあること自体は全軒確認済みで、料金まで出ている宿も含まれます。予約前に聞くべき3つの質問と合わせて読めるガイドです。'
BODY2=f"""<p class="meta">この一覧は、掲載265軒のうち、水風呂・ロウリュ・外気浴の3点とも公式情報で明記を確認できていない28軒の全件です（2026年12月9日時点）。サウナ付きの客室・棟であること自体は、全軒で公式確認が取れています。「確認できていない」は「無い」という意味ではありません。公式が言葉にしていないだけの宿も含まれます。</p>
<p class="lead">夕方、部屋のサウナで十分に温まって、さて水風呂はどこだろう、と扉の前で立ち止まる。シャワーで済ませる夜も悪くはないけれど、冷ます場所まで分かって選んだ宿とは、ととのい方がまるで違う。分からないものは分からないと書いたうえで、聞けば済む宿をここに並べた。</p>
<h2>なぜこの28軒を隠さず出すのか</h2>
<p>このサイトの特集は、水風呂がある宿、ロウリュができる宿、外気浴ができる宿を、確認できた宿だけで作ってきた。その裏側には、3点とも確認が取れていない宿が28軒残る。料金まで公式に出ている宿も6軒以上あり、熱の形そのものは魅力的なのに、冷まし方と蒸気と休む場所が読めないために特集へ入れられなかった。選ぶ側が聞くべき質問さえ分かれば、この28軒は十分に候補になる。</p>
<h2>28軒の全件一覧</h2>
<ul class="check">
{LIST}
</ul>
<h2>予約前に聞くべき3つの質問</h2>
<ul class="check">
<li>「水風呂はありますか。無い場合、冷水シャワーや浴槽で冷やす形になりますか」— 冷まし方が決まれば、滞在の組み立てはほぼ決まります。</li>
<li>「ロウリュはできますか。セルフで水をかけてよいですか」— ストーブの形式によっては水をかけられない宿もあります。可否は宿にしか分かりません。</li>
<li>「外で休む場所はありますか。椅子の用意はありますか」— テラスやデッキがあっても、休む椅子があるかは別の話です。</li>
</ul>
<h2>確認が取れている宿から選びたい場合は</h2>
<p>3点とも公式で確認できた宿だけを集めた<a href="trio-confirmed-sauna-rooms.html">水風呂・ロウリュ・外気浴の3点特集（42軒）</a>がある。逆に、水風呂が無いことを承知で選ぶ宿は<a href="no-cold-bath-sauna-rooms.html">専用の水風呂がない宿の特集（16軒）</a>にまとめている。この28軒は、そのどちらにも入らない「まだ分からない」宿だという位置づけで読んでほしい。</p>"""
make(SLUG2,TITLE2,H1_2,DESC2,'水風呂・ロウリュ・外気浴が確認できていない宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

# --- top index.html ---
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
# feature card
if SLUG1 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG1}.html">{H1_1}</a></h3><p>テーマ特集。ゲレンデとの近さが公式に確認できた4軒だけを集めました。スキー場の中の戸隠、ゲレンデ中腹のみなかみ藤原、標高1,000m超の宝台樹、ゲレンデ至近のニセコSANU。エリアにスキー場があるだけの3軒は分離して開示しています。</p></div>\n'
    sec=s.find('特集（'); i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）', 1)
if SLUG2 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG2}.html">{H1_2}</a></h3><p>ガイド。水風呂・ロウリュ・外気浴の3点とも公式で確認できていない28軒を全件開示しました。サウナがあること自体は全軒確認済みで、予約前に聞くべき3つの質問と合わせて読めます。</p></div>\n'
    sec=s.find('選び方・入り方ガイド（'); i=s.find('<div class="card rv">', sec); assert i>=0, 'guide section cards'
    s=s[:i]+card+s[i:]
    s=bump(s, r'選び方・入り方ガイド（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')

# --- articles/index.html ---
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
def add_card(s, slug, title, desc, cat_label):
    if slug+'.html' in s: return s
    card=f'<div class="card"><h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p></div>'
    sec=re.search(r'(<section aria-label="'+re.escape(cat_label)+r'">.*?)(</section>)', s, re.S)
    assert sec, cat_label
    return s[:sec.start(2)]+'\n'+card+s[sec.start(2):]
s=add_card(s, SLUG1, TITLE1, DESC1, '特集')
s=add_card(s, SLUG2, TITLE2, DESC2, '選び方・入り方ガイド')
io.open(p,'w',encoding='utf-8').write(s)
print('articles/index updated')
