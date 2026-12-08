#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='saitama-sauna-rooms'
TITLE='埼玉で客室サウナ付きの宿を選ぶ｜新都心の110℃、川島の沼辺、横瀬の一棟貸し'
DESC='埼玉県内のサウナ掲載3軒（さいたま新都心のTHE MARK GRAND HOTEL「PRIVATE SAUNA」＝最高110℃＋アイスバス、川島町のEarthboat＝沼辺のプライベートエリア＋ペット制限なし、横瀬町のDANDAN＝1日1組の一棟貸し・水深1mの水風呂）を、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"埼玉で客室サウナ付きの宿を選ぶ — 新都心の110℃、川島の沼辺、横瀬の一棟貸し","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"埼玉で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
MAIN="""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 埼玉で客室サウナ付きの宿を選ぶ</p>
<h1>埼玉で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。関東地方全体の全軒は<a href="../area/kanto.html">関東地方の宿一覧</a>にあります。</p>
<p class="lead">埼玉県内の掲載は<strong>3軒</strong>です。さいたま新都心のホテルの一室、川島町の沼のほとり、秩父の入口・横瀬町の一棟貸し。都心から1時間圏でここまで形が違う3軒がそろっている県は、関東地方でも埼玉くらいです。</p>
<h2>さいたま新都心で: THE MARK GRAND HOTEL「PRIVATE SAUNA」は最高110℃＋アイスバス</h2>
<p><a href="../hotel/mark-grand-hotel.html">THE MARK GRAND HOTEL</a>でサウナが付くのは、客室タイプ「PRIVATE SAUNA」だけです。57㎡・定員4名の部屋に、最高110℃まで設定できるサウナと、氷で温度を調整できるアイスバスが備わっています。チェックインして部屋の扉を閉めたら、温度は自分の好みに上げて、熱くなったら氷の入ったバスで冷ます。仕事帰りの夜に、自分の温度で熱と氷を往復できるのが、この部屋のポイントだ。セルフロウリュも可能です。外気浴スペースの公式表記はないので、休憩は部屋の中で取る形になります。駅近の都市型ホテルでこの温度設定まで許している客室は珍しく、仕事帰りに新都心で降りて、そのまま泊まってととのう使い方ができます。対象はこの1タイプだけなので、予約画面では客室名「PRIVATE SAUNA」を選んでください。</p>
<h2>川島町で: Earthboat Saitama Kawajimaは沼辺のプライベートエリア、ペットは制限なし</h2>
<p><a href="../hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a>は、鳥羽井沼自然公園の中にあるトレーラーハウス型の客室です。池に面したプライベートエリアに客室・電気式サウナ・水風呂が一組分ずつ置かれていて、都心から約1時間、圏央道・川島ICから車で約5分。水風呂は温水にも切り替えられるので、冷たさが苦手な同行者に合わせて温度を変えられます。目立つのはペットの条件で、種類・大きさ・頭数とも制限なしと公式に書かれていて、プライベートドッグランまで付きます。犬を車に置かずに済むので、サウナの間も気にせず熱に入れる。ロウリュの可否は公式ページで明記を確認できていないため、重視する人は予約前に聞いてください。川越駅東口からバスでも行けるので、車なしでも組み立てられます。</p>
<h2>横瀬町で: DANDANは1日1組の一棟貸し、水風呂は水深1m</h2>
<p><a href="../hotel/dandan-yokoze.html">DANDAN</a>は秩父郡横瀬町の3LDK一棟貸しで、1日1組だけを受けます。サウナはTylö製のフィンランド式でスチームジェネレーター付き、ロウリュ用のアロマも用意されています。水風呂は水深1mと深く、立ったまま肩まで浸かれる深さは貸切ヴィラでも多くありません。熱から出て、そのまま深い水に身を沈める流れがこの棟の芯です。定員は最大5名。価格は32,000円〜110,000円と公式のPrice Rangeに出ていますが、単位の明記がないため、このサイトでは予算の目安としては扱っていません。西武秩父線の沿線なので、秩父観光の終点に一棟を押さえる形が合います。1日1組のため、希望日は早めの確認が必要です。</p>
<h2>選び方: 駅近の高温か、犬連れの沼辺か、深い水風呂の一棟か</h2>
<ul class="check">
<li>駅近で、温度を自分で決められる客室サウナがいいなら THE MARK GRAND HOTEL の「PRIVATE SAUNA」。対象はこの1タイプのみです。</li>
<li>犬連れでサウナを諦めたくないなら Earthboat Saitama Kawajima。ペット制限なし・ドッグラン付きは県内でここだけです。</li>
<li>グループで一棟を押さえて、深い水風呂まで含めて貸し切りたいなら DANDAN。1日1組なので日程は早めに。</li>
<li>料金は3軒とも日程を入れて予約画面で総額を確認してください。DANDANの公式Price Rangeは単位未確認のため目安表示に使っていません。</li>
</ul>
<p>埼玉県内の一覧は<a href="../area/kanto/saitama.html">埼玉県の宿一覧</a>、関東地方全体は<a href="../area/kanto.html">関東地方の宿一覧</a>へ。都内の選択肢は<a href="tokyo-sauna-rooms.html">東京で客室サウナ付きの宿を選ぶ</a>、犬連れの全国版は<a href="pet-friendly-sauna-rooms.html">犬と泊まれる客室サウナ付きの宿</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">埼玉で客室サウナ付きの宿を選ぶ — 新都心の110℃、川島の沼辺、横瀬の一棟貸し</a></h3><p>エリア深掘り。埼玉県内の掲載3軒を比べました。最高110℃＋アイスバスのTHE MARK GRAND HOTEL、ペット制限なしのEarthboat川島、水深1mの水風呂がある一棟貸しDANDANです。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/fukui-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
