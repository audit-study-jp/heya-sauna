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

data=json.load(open(BASE+'facilities.json',encoding='utf-8'))
facs=data['facilities']
AREA_ORDER=['hokkaido','tohoku','kanto','chubu','kansai','chugoku','shikoku','kyushu','okinawa']
AREA_NAME={'hokkaido':'北海道','tohoku':'東北地方','kanto':'関東地方','chubu':'中部地方','kansai':'関西地方','chugoku':'中国地方','shikoku':'四国地方','kyushu':'九州地方','okinawa':'沖縄'}

def li(f, extra=''):
    return f'<li><a href="../hotel/{f["slug"]}.html">{f["name"]}</a>（{f["prefecture"]}）{extra}</li>'
def group(lst, extra_fn):
    out=[]
    for a in AREA_ORDER:
        g=[f for f in lst if f['area']==a]
        if g: out.append(f'<h3>{AREA_NAME[a]} — {len(g)}軒</h3>\n<ul class="check">\n'+'\n'.join(li(f,extra_fn(f)) for f in g)+'\n</ul>')
    return ''.join(out)

# ---------- Article 1: loyly yes, water unknown ----------
B=[f for f in facs if f['loyly_status']=='yes' and f['water_status']=='unknown']
b_out=[f for f in B if f['outdoor_status']=='yes']
b_in=[f for f in B if f['outdoor_status']=='indoor']
b_unk=[f for f in B if f['outdoor_status']=='unknown']
assert len(B)==22 and len(b_out)==3 and len(b_in)==1 and len(b_unk)==18, (len(B),len(b_out),len(b_in),len(b_unk))
SLUG1='loyly-yes-water-unconfirmed-sauna-rooms'
TITLE1='ロウリュはできるのに水風呂が確認できていないサウナ付きの宿22軒｜冷まし方を聞いてから選ぶ'
H1_1='ロウリュはできるのに水風呂が確認できていないサウナ付きの宿22軒 — 冷まし方を聞いてから選ぶ'
DESC1='ロウリュ可が公式に確認できたのに、対象の客室・棟の水風呂が公式情報で確認できていない22軒だけを集めた。外気浴まで確認できた3軒、室内の休憩だけ確認できた1軒、外気浴も確認中の18軒に分け、予約前に聞くべき冷まし方の質問を書いた。'
BODY1=f"""<p class="meta">掲載265軒のうち、ロウリュ可が公式に確認できた宿は102軒。その中で、対象の客室・棟に水風呂があるかどうかが公式情報で確認できていない宿が22軒あります（2026年12月9日時点）。「確認できていない」は「水風呂が無い」という意味ではありません。浴槽やシャワーで冷ます形なのかもしれないし、公式が言葉にしていないだけかもしれない。その線引きを曖昧にせず、22軒を外気浴の確認状況で分けて並べます。</p>
<p class="lead">柄杓で石に水をかける。蒸気が立ちのぼり、熱が一段深くなる。——そのあと、冷ます場所が分からないまま扉を開けるのは惜しい。蒸気まで作れる宿だからこそ、冷まし方を先に聞いておきたい。聞く価値のある22軒がここにあります。</p>
<h2>🌿 ロウリュ可、水風呂は確認中、外気浴は確認できた — 3軒</h2>
<p>休む場所までは読める3軒です。札幌すすきのの<a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>はHARVIA製ストーブ約80℃（調整可）でセルフロウリュができ、外気浴スペースもある。滋賀の<a href="../hotel/villa-makino.html">VILLA MAKINO</a>はテラスで外気浴ができ、料金162,000円〜まで公式に出ている。糸島の<a href="../hotel/star-seven-itoshima.html">Star-Seven糸島</a>はルーフトップのバレルサウナで、外気浴スペースが確認できている。3軒とも、残る問いは「水風呂か、浴槽か、シャワーか」だけです。</p>
{group(b_out, lambda f: f' — ロウリュ: {f["loyly_axis_label"]}／外気浴: {f["outdoor_axis_label"]}／サウナ: {f["sauna_spec"]}')}
<h2>🪑 休憩は室内で確認できた — 1軒</h2>
<p>新宿の<a href="../hotel/villa-fontaine-shinjuku.html">ヴィラフォンテーヌ東京新宿 サウナルーム</a>は客室内ドライサウナでセルフロウリュができ、休憩は室内のととのいスペースと出ている。外へ出る形ではないぶん、天候に左右されずに休める形です。</p>
{group(b_in, lambda f: f' — ロウリュ: {f["loyly_axis_label"]}／休憩: {f["outdoor_axis_label"]}／サウナ: {f["sauna_spec"]}')}
<h2>🔍 ロウリュ可、水風呂も外気浴も確認中 — 18軒</h2>
<p>熱と蒸気だけが先に読める18軒です。名古屋の<a href="../hotel/hotel-hoqa.html">HOTEL HOQA</a>のように料金15,980円〜まで出ている宿もあれば、淡路の<a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>のようにアロマのセルフロウリュと料金90,000円〜が読める宿もある。熱の作り方は確かなのに、冷まし方と休み方が公式の言葉になっていない顔ぶれです。</p>
{group(b_unk, lambda f: f' — ロウリュ: {f["loyly_axis_label"]}／サウナ: {f["sauna_spec"]}')}
<h2>予約前に聞くべきこと</h2>
<ul class="check">
<li>「対象の部屋・棟で、水風呂はありますか。なければ浴槽に冷水を張る形ですか、シャワーですか」と、冷まし方を具体的に聞いてください。この22軒は、その一問で候補かどうかが決まります。</li>
<li>水風呂が必須なら、水と外気浴まで確認できた宿は<a href="cold-bath-and-outdoor-sauna-rooms.html">水風呂と外気浴がそろう宿63軒</a>、ロウリュまで含めた3点は<a href="trio-confirmed-sauna-rooms.html">3点とも公式で確認できた宿42軒</a>にまとめています。</li>
<li>逆に外気浴が先に確認できて水風呂が読めない宿は、<a href="outdoor-yes-water-unconfirmed-sauna-rooms.html">外気浴はできるのに水風呂が確認できていない宿22軒</a>に分けています。重なるのは札幌・糸島・滋賀の3軒だけです。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'ロウリュ可・水風呂確認中の宿',BODY1)

# ---------- Article 2: outdoor yes, water unknown ----------
C=[f for f in facs if f['outdoor_status']=='yes' and f['water_status']=='unknown']
c_yl=[f for f in C if f['loyly_status']=='yes']
c_no=[f for f in C if f['loyly_status'] in ('no',) or f['loyly_axis_label'].startswith('対象外')]
c_unk=[f for f in C if f['loyly_status']=='unknown' and f not in c_no]
assert len(C)==22 and len(c_yl)==3 and len(c_no)==2 and len(c_unk)==17, (len(C),len(c_yl),len(c_no),len(c_unk))
SLUG2='outdoor-yes-water-unconfirmed-sauna-rooms'
TITLE2='外気浴はできるのに水風呂が確認できていないサウナ付きの宿22軒｜風の席はある、冷まし方は聞く'
H1_2='外気浴はできるのに水風呂が確認できていないサウナ付きの宿22軒 — 風の席はある、冷まし方は聞く'
DESC2='外気浴スペースが公式に確認できたのに、対象の客室・棟の水風呂が公式情報で確認できていない22軒だけを集めた。ロウリュまで確認できた3軒、ロウリュができない・対象外の2軒、ロウリュ確認中の17軒に分け、外気浴の場所を軒ごとに併記した。'
BODY2=f"""<p class="meta">掲載265軒のうち、外気浴が公式に確認できた宿は90軒。その中で、対象の客室・棟に水風呂があるかどうかが公式情報で確認できていない宿が22軒あります（2026年12月9日時点）。テラスやデッキや庭といった「風に当たる場所」は読めるのに、その手前の「冷ます場所」が読めない。この22軒を、ロウリュの確認状況で分けて並べます。</p>
<p class="lead">椅子はテラスにある。夕方の風の通り道も想像できる。あとは、熱い体をどこで冷ましてからその椅子へ行くのか。水風呂なのか、プールなのか、シャワーなのか。席が決まっているぶん、残る問いは一つだけです。</p>
<h2>🔥 外気浴もロウリュも確認できた — 3軒</h2>
<p>熱と蒸気と風の席までそろい、水の冷まし方だけが残る3軒です。札幌すすきのの<a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>、糸島のルーフトップバレルの<a href="../hotel/star-seven-itoshima.html">Star-Seven糸島</a>、自家源泉のある滋賀の<a href="../hotel/villa-makino.html">VILLA MAKINO</a>。この3軒は<a href="loyly-yes-water-unconfirmed-sauna-rooms.html">ロウリュ可・水風呂確認中の22軒</a>にも重なって載っています。</p>
{group(c_yl, lambda f: f' — 外気浴: {f["outdoor_axis_label"]}／ロウリュ: {f["loyly_axis_label"]}／サウナ: {f["sauna_spec"]}')}
<h2>🚫 ロウリュはできない・対象外と公式に出ている — 2軒</h2>
<p>蒸気の側は「できない」とはっきり出ている2軒です。<a href="../hotel/rakuten-stay-izumo.html">Rakuten STAY 出雲</a>は最高65℃の低温サウナでロウリュ不可、デッキで外気浴ができる。城崎の<a href="../hotel/mikiya-kinosaki.html">三木屋</a>は客室の浴室部分のスチームサウナで、ドライサウナではないためロウリュの対象外と明記しています。できないことが分かっているのは、確認中より選びやすい面もあります。</p>
{group(c_no, lambda f: f' — 外気浴: {f["outdoor_axis_label"]}／ロウリュ: {f["loyly_axis_label"]}／サウナ: {f["sauna_spec"]}')}
<h2>🌫️ 外気浴は確認できた、ロウリュも水風呂も確認中 — 17軒</h2>
<p>風の席だけが先に読める17軒です。淡路の<a href="../hotel/glammare-awaji.html">グランマーレ淡路</a>は薪サウナ「Aurora」の正面が大きなガラス窓で、デッキが外気浴の場所になる。料金99,000円〜まで出ている宿もあれば、熱源そのものが確認中の宿もある。席の形（テラス／デッキ／庭／ベランダ）を軒ごとに併記しました。</p>
{group(c_unk, lambda f: f' — 外気浴: {f["outdoor_axis_label"]}／サウナ: {f["sauna_spec"]}')}
<h2>予約前に聞くべきこと</h2>
<ul class="check">
<li>「冷ますのは水風呂ですか、プールですか、シャワーですか」と聞いてください。外気浴の場所が良い宿ほど、冷まし方の答えで滞在の組み立てが変わります。</li>
<li>水風呂まで確認してから選びたい場合は<a href="cold-bath-and-outdoor-sauna-rooms.html">水風呂と外気浴がそろう宿63軒</a>へ。水の冷やし方そのものは<a href="cold-water-bath-guide.html">水風呂ガイド</a>も参考になります。</li>
<li>外気浴の場所の読み方（テラス・デッキ・庭の違い）は<a href="outdoor-air-bath-guide.html">外気浴の見方</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'外気浴可・水風呂確認中の宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
for slug,h1,blurb in [
 (SLUG1,H1_1,'テーマ特集。ロウリュ可が公式確認できたのに水風呂が確認できていない22軒だけを集めました。外気浴の確認状況で3段に分け、予約前に聞くべき冷まし方の質問を書いています。'),
 (SLUG2,H1_2,'テーマ特集。外気浴が公式確認できたのに水風呂が確認できていない22軒だけを集めました。ロウリュの確認状況で3段に分け、外気浴の場所を軒ごとに併記しています。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec_i=s.find('特集（'); i=s.find('<div class="card rv">', sec_i); assert i>=0
        s=s[:i]+card+s[i:]; s=bump(s, r'特集（(\d+)本）', 1)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated')
