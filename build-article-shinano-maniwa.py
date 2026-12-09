#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""信濃町・真庭市のエリア深掘り記事2本を追加 (市クラスタ残件)"""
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

BODY1="""<p class="meta">長野県上水内郡信濃町でサウナ付きの宿は2軒です（2026年12月9日時点）。どちらもEarthboatの拠点で、薪ストーブのフィンランド式サウナと水風呂が客室ごとに付きます。違いは敷地の形です。黒姫は大きなため池を囲む10台の村、野尻湖はゲストハウスLAMP野尻湖の敷地の中にあり、レストランとパブリックサウナまで歩ける拠点です。</p>
<p class="lead">夕方、黒姫のため池のほとりに着く。薪ストーブに火を入れ、煙が細く立つ間に水風呂の冷たさを確かめる。熱くなったら外へ出て、脚が心臓よりやや高くなるインフィニティチェアに倒れ込む。池の水面と山の稜線が、視界の端で静かに揺れる。信濃町の1軒目は、村の中に自分の熱の場所を持つ滞在だ。</p>
<h2>ため池を囲む10台の村 — Earthboat Village Kurohime</h2>
<p><a href="../hotel/earthboat-kurohime.html">Earthboat Village Kurohime</a>（信濃町・黒姫、チェックイン15:00／チェックアウト10:00）は、大きなため池を囲む敷地に独立した客室が計10台並ぶ拠点で、全室にプライベートサウナが付く。サウナは薪ストーブのフィンランド式で、水風呂があり、一部客室は温水利用もできる。設備にはアロマオイルと柄杓があるが、ロウリュ可否の明記は公式で確認できていない。客室は定員3〜6名で、2棟セットプランもあるため、人数で棟の組み合わせが変わる点は予約画面で確かめてほしい。</p>
<h2>湖畔のゲストハウスの中の1台 — Earthboat Nojiriko</h2>
<p><a href="../hotel/earthboat-nojiriko.html">Earthboat Nojiriko</a>（信濃町・野尻湖畔、チェックイン15:00／チェックアウト11:00）は、ゲストハウス「LAMP野尻湖」の敷地内にある独立客室で、定員は3名。サウナは黒姫と同じく薪ストーブのフィンランド式で、水風呂とインフィニティチェアが付く。黒姫との違いは、敷地にレストランとパブリックサウナがあること。部屋の熱で足りなければ館側の熱も使えるし、食事を敷地で済ませられる。湖に近い分、朝の1回を入れてから11時のチェックアウトまで使える余白も、黒姫より1時間長い。</p>
<h2>信濃町で選ぶときの注意</h2>
<ul class="check">
<li>2軒ともEarthboatの独立客室で、熱源はどちらも薪ストーブです。薪の熱が前提になるため、電気式のようなスイッチ1つの立ち上がりとは使い勝手が違います。</li>
<li>ロウリュ可否は2軒とも公式の明記が確認できていません。アロマオイルと柄杓の備えはありますが、蒸気の立て方を決め手にする場合は事前に拠点へ確認してください。</li>
<li>人数で選ぶなら黒姫です。定員3〜6名と2棟セットプランがあり、野尻湖は定員3名の1台に絞られます。</li>
</ul>"""
make('shinano-town-sauna-rooms','信濃町のサウナ付きの宿2軒｜ため池を囲む10台の村と、野尻湖畔のLAMPの敷地','信濃町のサウナ付きの宿2軒 — ため池の村と、野尻湖の敷地','長野県信濃町でサウナ付きの宿は2軒だけ。どちらも薪ストーブのEarthboatで、黒姫はため池を囲む10台・定員3〜6名と2棟セットプラン、野尻湖はLAMP野尻湖の敷地内で定員3名・チェックアウト11時。ロウリュ未確認の点まで比べました。','信濃町のサウナ付きの宿',BODY1)

BODY2="""<p class="meta">岡山県真庭市でサウナ付きの宿は2軒です（2026年12月9日時点）。市内の両端にある2軒で、形がまったく違います。南の湯原温泉は、旅館の3階を改装した完全予約制の貸切個室サウナ。北の蒜山は、一棟貸しコテージの棟専用バレルサウナです。温泉街で80分使うか、高原の棟で夜通し自分の熱にするか、で選び方が分かれます。</p>
<p class="lead">夕方、蒜山の中福田の棟に入る。樽型のバレルサウナに火を入れ、温まる間に屋外ジャグジーの湯を確かめる。熱くなったら棟の外へ出て、高原の空気の中で深く息を吐く。誰の予約枠も気にせず、熱と泡の湯を行き来できるのが、真庭の北の1軒の過ごし方だ。</p>
<h2>高原の一棟貸し、棟専用バレル — SEPIA（蒜山）</h2>
<p><a href="../hotel/sepia-hiruzen.html">SEPIA</a>（真庭市蒜山中福田）は、岡山ひるぜん貸別荘ピーターパンの一棟貸しコテージで、定員は最大6名。棟専用のバレルサウナと屋外ジャグジー、外気浴が公式に明記されている。専用の水風呂とロウリュ可否は公式で明記を確認できていないため、冷まし方はジャグジーの湯と外の空気が中心になると読んでほしい。料金は公式料金表に出ており、2名様特別プラン39,400円〜／棟が静的な最安として確認できている。棟ごと使う形なので、時間枠を気にせず自分の順番で回せる点が八景との一番の違いだ。</p>
<h2>温泉街の旅館で80分を貸し切る — 湯原温泉 八景</h2>
<p><a href="../hotel/hakkei-yubara.html">湯原温泉 八景</a>（真庭市・湯原温泉）のサウナは客室ではなく、3階の1室を改装した貸切個室サウナ「風の湯」で、完全予約制・80分制・最大4名・中学生以上が公式の条件だ。料金も公式に明記され、宿泊者は3,300円、日帰りは5,500円。水風呂とロウリュは公式の温泉ページに明記がなく、未確認として扱う。客室に熱がある宿ではない代わりに、湯原温泉の旅館に泊まって、決めた時間だけ個室の熱を借りる使い方ができる。日帰りでも使える点は、市内2軒の中でここだけだ。</p>
<h2>真庭市で選ぶときの注意</h2>
<ul class="check">
<li>形が正反対の2軒です。SEPIAは棟専用で時間枠なし、八景は館内の貸切で80分の予約枠制です。まず「枠を取るか、棟で持つか」を決めると迷いません。</li>
<li>水風呂は2軒とも公式の明記が確認できていません。SEPIAには屋外ジャグジーがありますが、水風呂の代わりと断定はしていません。冷水を決め手にする場合は事前に宿へ確認してください。</li>
<li>八景の3,300円は貸切サウナの利用料で、宿泊料ではありません。SEPIAの39,400円〜は2名様特別プランの1棟料金で、通常プランとは条件が違います。</li>
</ul>"""
make('maniwa-city-sauna-rooms','真庭市のサウナ付きの宿2軒｜蒜山の棟専用バレルと、湯原温泉の80分貸切個室','真庭市のサウナ付きの宿2軒 — 棟で持つ熱と、80分借りる熱','岡山県真庭市でサウナ付きの宿は2軒だけ。蒜山のSEPIAは最大6名の一棟貸しに棟専用バレルサウナと屋外ジャグジーがあり2名様特別プラン39,400円〜／棟、湯原温泉の八景は3階を改装した完全予約制の貸切個室サウナ「風の湯」で80分制・宿泊者3,300円。水風呂未確認の点まで比べました。','真庭市のサウナ付きの宿',BODY2)

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
cards=[
 ('shinano-town-sauna-rooms','信濃町のサウナ付きの宿2軒 — ため池の村と、野尻湖の敷地','エリア深掘り。長野県信濃町の2軒だけを比べました。どちらも薪ストーブのEarthboatで、黒姫はため池を囲む10台・2棟セットプラン、野尻湖はLAMPの敷地内でレストランとパブリックサウナが使えます。'),
 ('maniwa-city-sauna-rooms','真庭市のサウナ付きの宿2軒 — 棟で持つ熱と、80分借りる熱','エリア深掘り。岡山県真庭市の2軒だけを比べました。蒜山のSEPIAは棟専用バレルと屋外ジャグジーの一棟貸し、湯原温泉の八景は80分制・完全予約制の貸切個室サウナ。形の違いで選ぶ記事です。'),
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
