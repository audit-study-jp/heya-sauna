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

SLUG1='nikko-city-sauna-rooms'
TITLE1='日光市のサウナ付きの宿2軒｜全21棟サウナのヴィラ日光と、熱のタイプが分かれる鬼怒川リバーサイド'
H1_1='日光市のサウナ付きの宿2軒 — 全棟に熱がある日光と、タイプで熱が変わる鬼怒川'
DESC1='栃木県日光市で客室サウナが公式確認できた2軒だけを紹介。Rakuten STAY VILLA 日光は全21棟に専用サウナと天然温泉のプライベート風呂、水風呂は棟で分かれる。鬼怒川リバーサイドは全16室に天然温泉の浴室があり、通常サウナか石サウナかはタイプによる、と明記しました。'
BODY1="""<p class="meta">掲載は、日光市内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。日光エリアの全棟一棟貸しと、鬼怒川温泉のリバーサイド。同じ市内でも、熱の置き方がまるで違います。</p>
<p class="lead">日光の山あいを歩いて棟に戻る。扉を閉めれば、自分の棟だけの熱に入り、天然温泉の湯で温まり直し、デッキに出れば山の空気が頬に当たる。誰の順番も待たない一巡が、棟の中で完結する。</p>
<h2>Rakuten STAY VILLA 日光 — 全21棟に専用サウナ、100㎡以上・定員6〜10名</h2>
<p><a href="../hotel/rakuten-stay-villa-nikko.html">Rakuten STAY VILLA 日光</a>は、全21棟すべてに専用サウナがある一棟貸しだ。棟を選んでもサウナの有無で外れることがなく、広さは全棟100㎡以上、定員は6〜10名で、グループや家族の貸切に向く規模である。各棟に日光の天然温泉のプライベート風呂と外気浴デッキが備わり、チェックインは無人だ。注意したいのは水風呂で、あるのはA棟・B棟・アクセシブルルームだけで、C棟・D棟にはない。水風呂まで部屋側でそろえたい人は、棟の指定が前提になる。セルフロウリュは公式に明記がないため確認中とし、料金も公式の静的金額が取れていないため書かない。</p>
<h2>Rakuten STAY VILLA 鬼怒川リバーサイド — 全16室に温泉の浴室、熱は通常サウナか石サウナかタイプによる</h2>
<p><a href="../hotel/rakuten-villa-kinugawa.html">Rakuten STAY VILLA 鬼怒川リバーサイド</a>（鬼怒川温泉大原）は、全16室に天然温泉の浴室がある一方で、熱の設備はタイプによって通常サウナか石サウナ（岩盤浴ベッド）かに分かれる。全室が通常サウナではない、という線引きを公式が明快に出している宿だ。サウナ付き客室の定員は6〜10名（Eタイプは岩盤浴のみ）と確認でき、外気浴はデッキで取る。通常の熱いサウナを求める人はタイプの確認が必須で、逆に石サウナの穏やかな熱を好む人にはそちらが正解になる。水風呂とセルフロウリュは公式の明記を確認できていないため確認中とし、料金も公式の静的金額が取れていないため書かない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>日光側は水風呂の有無が棟で分かれます（A棟・B棟・アクセシブルルームのみ）。水風呂が必須なら棟を確認してください。</li>
<li>鬼怒川側は全室が通常サウナではありません。通常サウナか石サウナか、予約画面でタイプを選んでください。</li>
<li>ロウリュは両軒とも確認中です。蒸気が必須なら、予約前に宿へ確認してください。</li>
<li>栃木県内の他の宿は<a href="tochigi-sauna-rooms.html">栃木で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'日光市のサウナ付きの宿',BODY1)

SLUG2='kamiamakusa-sauna-rooms'
TITLE2='上天草市のサウナ付きの宿2軒｜全5棟オーシャンフロントのバレルサウナと、最上階スイートの天ノ寂'
H1_2='上天草市のサウナ付きの宿2軒 — 海に面した全5棟と、最上階4室だけのスイート'
DESC2='熊本県上天草市で客室サウナが公式確認できた2軒だけを紹介。Rakuten STAY HOUSE 天草は全5棟オーシャンフロントに客室専用バレルサウナと水風呂。天ノ寂は5〜6階の最上階スイート4室だけに内風呂のサウナと水風呂、テラスに松島温泉の露天風呂。ロウリュは両軒とも確認中と明記しました。'
BODY2="""<p class="meta">掲載は、上天草市内で客室にサウナがあることが公式情報で確認できた2軒だけです（2026年12月9日時点）。全棟が海に面した一棟貸しと、松島の海を見下ろす最上階のスイート。同じ天草の海でも、熱の置き場所が違います。</p>
<p class="lead">天草の海沿いを歩いて宿に戻る。バレルの熱に入り、水で冷まして、目の前の海を眺めながら風に当たる。島の旅の夕方に、その一巡を自分の棟だけで回せる宿が2軒ある。</p>
<h2>Rakuten STAY HOUSE 天草 — 全5棟オーシャンフロント、客室専用のバレルサウナと水風呂</h2>
<p><a href="../hotel/rakuten-stay-house-amakusa.html">Rakuten STAY HOUSE 天草</a>は、全5棟が海に面した一棟貸しで、どの棟を選んでも海が前という条件がそろう。Rakuten STAY公式の施設紹介に、客室専用のバレルサウナと水風呂を導入したと明記されており、定員は6名だ。熱と水が棟の設備として最初からセットになっている組み立てである。セルフロウリュと外気浴については公式の明記を確認できていないため確認中とし、料金も公式の静的金額が取れていないため書かない。イルカウォッチングや海の幸と組み立てる天草旅の、宿側の受け皿になる。</p>
<h2>天ノ寂 — 対象は5〜6階の最上階スイート4室だけ、テラス59.2㎡に温泉の露天風呂</h2>
<p><a href="../hotel/tennojaku-amakusa.html">天ノ寂</a>は、天草・松島の海に面した全11室のスイート宿で、サウナがあるのは5〜6階の最上階スイート4室だけだ。室内115㎡にテラス59.2㎡という大きさで、内風呂の側にサウナと水風呂を備え、ソファーのあるテラスには天草松島温泉の露天風呂（ナトリウム塩化物泉）が付く。熱・冷・湯の3つが1室の中でそろい、休憩もテラスで取れる。定員は2名で、記念日の天草旅でサウナを外したくない場合の候補になる。3〜4階のジュニア・スイートにはサウナの記載がないため、予約はスイート指定が前提だ。ロウリュは確認中とし、料金は公式の客室ページに明記がなかったため書かない。なお13歳未満は宿泊できない案内が予約サイト側にあるため、条件は予約時に確認してほしい。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>天ノ寂の対象は最上階スイート4室だけです。ジュニア・スイートにはサウナは付きません。予約画面で客室名を選んでください。</li>
<li>ロウリュは両軒とも確認中です。蒸気が必須なら、予約前に宿へ確認してください。</li>
<li>料金は両軒とも公式の静的金額が取れていないため載せていません。日程・人数を指定して予約先で総額を確認してください。</li>
<li>熊本県内の他の宿は<a href="kumamoto-sauna-rooms.html">熊本で客室サウナ付きの宿を選ぶ</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'上天草市のサウナ付きの宿',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,h1,blurb in [
  (SLUG1,H1_1,'エリア深掘り。日光市で客室サウナが公式確認できた2軒だけを集めました。全21棟サウナのRakuten STAY VILLA 日光と、熱のタイプが分かれる鬼怒川リバーサイドです。'),
  (SLUG2,H1_2,'エリア深掘り。上天草市で客室サウナが公式確認できた2軒だけを集めました。全5棟オーシャンフロントのRakuten STAY HOUSE 天草と、最上階スイートの天ノ寂です。')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec=s.find('エリア深掘り（'); i=s.find('<div class="card rv">', sec); assert i>=0
        s=s[:i]+card+s[i:]; added+=1
if added: s=bump(s, r'エリア深掘り（(\d+)本）', added)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added)
