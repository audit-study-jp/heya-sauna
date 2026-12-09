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

fac=json.load(open(BASE+'facilities.json',encoding='utf-8'))['facilities']
by={f['slug']:f for f in fac}
trio=[f for f in fac if f['water_status']!='unknown' and f['loyly_status']=='yes' and f['outdoor_status']=='yes']
assert len(trio)==42, len(trio)

SCENE={
 'テラス':'テラスに出れば、湯気の消えた肌に風が触れる',
 'デッキ':'デッキに腰を下ろすと、蒸気の余韻が静かに抜けていく',
 'ウッドデッキ':'ウッドデッキの木の感触が、熱のあとの足裏に心地いい',
 'バルコニー':'バルコニーから見る空の色が、ととのいの最後の一押しになる',
 '庭':'庭の緑を眺めながら深呼吸する時間が、この宿の締めくくりだ',
}
def scene(f):
    lab=f['outdoor_axis_label']
    for k,v in SCENE.items():
        if k in lab: return v
    return '外の空気に触れる場所まで動線がつながっているのが嬉しい'

def para(f):
    name=f['name']
    return (f'<p><a href="../hotel/{f["slug"]}.html">{name}</a>（{f["prefecture"]}）は水風呂が「{f["water_axis_label"]}」、ロウリュは可、外気浴は「{f["outdoor_axis_label"]}」。'
            f'サウナは{f["sauna_axis_label"]}という構成だ。{scene(f)}。</p>')

chiller=[f for f in trio if '℃' in f['water_axis_label'] or 'チラー' in f['water_axis_label'] or 'アイスバス' in f['water_axis_label']]
natural=[f for f in trio if '天然水' in f['water_axis_label'] or 'プールで' in f['water_axis_label'] or '浴槽' in f['water_axis_label']]
dedicated=[f for f in trio if f not in chiller and f not in natural]
assert len(chiller)+len(natural)+len(dedicated)==42

BODY1=f"""<p class="meta">掲載265軒のうち、水風呂・ロウリュ・外気浴の3点すべてが公式情報で確認できている宿は42軒だけです（2026年12月9日時点）。どれか1つでも「確認中」が残る宿は、この特集には入れていません。逆に言えば、この42軒は「熱くして、水で冷まして、外で休む」という一連の流れを、予約前に全部確かめられる宿です。</p>
<p class="lead">夕方、部屋のサウナに火を入れる。水の冷たさを確かめて、椅子のある場所まで歩く。滞在の気持ちよさは、この順番が途切れないかどうかで決まる部分が大きい。3点そろって確認できる宿を、水の形で3つに分けて並べた。</p>
<h2>水温まで数字で読める宿 {len(chiller)}軒 — チラーと氷の冷たさ</h2>
{''.join(para(f) for f in chiller)}
<h2>水の出どころに個性がある宿 {len(natural)}軒 — 天然水・浴槽・プール</h2>
{''.join(para(f) for f in natural)}
<h2>専用の水風呂がある宿 {len(dedicated)}軒 — 迷わない定番の形</h2>
{''.join(para(f) for f in dedicated)}
<h2>この42軒の使い方</h2>
<ul class="check">
<li>3点がそろっていることは、予約導線があることとは別です。気になる宿は施設ページで予約導線と対象客室を確かめてください。</li>
<li>水風呂の温度は季節や設定で変わります。数字が出ている宿でも、当日の温度は現地の表示が正です。</li>
<li>3点のうち外気浴だけ確認中の宿も多くあります。読み方は<a href="outdoor-air-bath-guide.html">外気浴の見方ガイド</a>に、浴槽を水風呂にする宿は<a href="bathtub-cold-bath-sauna-rooms.html">浴槽を水風呂にする特集</a>にまとめています。</li>
</ul>"""
make('trio-confirmed-sauna-rooms','水風呂・ロウリュ・外気浴、3点とも公式で確認できたサウナ付きの宿42軒','水風呂・ロウリュ・外気浴、3点とも公式で確認できた宿42軒 — 流れが予約前に全部読める宿', '掲載265軒のうち、水風呂・ロウリュ・外気浴の3点すべてが公式情報で確認できている42軒だけを紹介。チラーや氷で水温まで数字で読める宿、天然水・浴槽・プールなど水の出どころに個性がある宿、専用の水風呂がある宿の3つに分けました。どれか1つでも確認中が残る宿は入れていません。','水風呂・ロウリュ・外気浴がそろった宿',BODY1)

BODY2="""<p class="meta">「2人で泊まれる」と「サウナに2人で同時に入れる」は、別の話です。掲載265軒のうち、2名の宿泊が公式に確認できている宿は249軒ありますが、サウナへの2名同時入室まで公式に出ている宿は4軒だけでした（2026年12月9日時点）。この4軒以外は「入れない」のではなく、公式に数字が出ていないだけです。その区別を先に書きます。</p>
<p class="lead">夜、ふたりで熱に入るつもりで予約して、現地で「おひとり様ずつで」と言われたら、旅の組み立てはその場で崩れる。逆に、同時入室が最初から分かっている宿なら、順番待ちの計算はいらない。この4軒は、その一点が予約前に決まる宿だ。</p>
<h2>2名同時入室が公式に出ている 4軒</h2>
<p><a href="../hotel/androoms-sapporo.html">ホテル・アンドルームス札幌すすきの</a>（北海道・札幌）は客室内と貸切の両方にサウナがあり、HARVIA製ストーブは約80℃で調整もできる。すすきのの夜の賑わいから部屋に戻って、ふたりで同じ熱に入れる形だ。水風呂は確認中のため、冷まし方は現地で確かめてほしい。</p>
<p><a href="../hotel/ishinoya-atami.html">ISHINOYA 熱海</a>（静岡・熱海）は客室サウナが90℃で、専用の水風呂まである。熱海の坂の街で、湯気の向こうに海を思いながら入る熱は、この宿ならではの景色になる。同時入室と水風呂の両方がそろっている点が頼もしい。</p>
<p><a href="../hotel/manga-art-room-jimbocho.html">MANGA ART ROOM, JIMBOCHO</a>（東京・神保町）は「2人用個室サウナ」と客室そのものがうたわれている形で、定員は最大5名。本の街の夜に、読みかけの続きを気にしながらふたりで熱に入れる宿だ。水風呂は確認中と明記しておく。</p>
<p><a href="../hotel/zumi-terrace-miyako.html">ZUMI TERRACE うちなーみやリゾート宮古島</a>（沖縄・宮古島）は全室にバレルサウナが完備された一棟型で、定員2名の棟に2名同時入室が重なる。島の風と夜の静けさの中で、ふたりの熱の時間がそのまま滞在の中心になる。</p>
<h2>「確認中」の宿で確かめるには</h2>
<ul class="check">
<li>聞くのは1つだけです。「対象客室のサウナには、大人2名が同時に入れますか」。宿泊定員とは分けて聞くのがポイントになります。</li>
<li>2名の宿泊まで確認できている宿から探す場合は<a href="two-person-sauna-rooms.html">2人特集</a>と<a href="couples-sauna-rooms.html">カップル特集</a>が入口です。同時入室の可否は各施設ページの表記で確かめてください。</li>
<li>当サイトでは、公式に同時入室の確認が取れた宿から、このリストへ順次追加します。推測で「2人で入れそう」と書くことはしません。</li>
</ul>"""
make('pair-simultaneous-sauna-rooms','サウナに2人で同時に入れることが公式に出ている宿4軒｜「2人で泊まれる」との違い','サウナに2人で同時に入れる宿は4軒だけ — 「泊まれる」と「一緒に入れる」は別だった','掲載265軒のうち、2名の宿泊が公式確認できている宿は249軒ある一方、サウナへの2名同時入室まで公式に出ている宿は4軒だけ。その4軒（札幌・熱海・神保町・宮古島）を紹介し、「確認中」の宿で予約前に確かめる聞き方までまとめました。残りは入れないのではなく、公式に数字が出ていないだけです。','サウナに2人で同時に入れる宿',BODY2)

def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if 'trio-confirmed-sauna-rooms' not in s:
    card='<div class="card rv"><h3><a href="articles/trio-confirmed-sauna-rooms.html">水風呂・ロウリュ・外気浴、3点とも公式で確認できた宿42軒 — 流れが予約前に全部読める宿</a></h3><p>テーマ特集。掲載265軒のうち、水風呂・ロウリュ・外気浴の3点すべてが公式情報で確認できている42軒だけを、水温まで数字で読める宿、水の出どころに個性がある宿、専用の水風呂がある宿に分けて紹介しています。</p></div>\n'
    sec=s.find('特集（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）', 1)
    print('top feature card added')
if 'pair-simultaneous-sauna-rooms' not in s:
    card='<div class="card rv"><h3><a href="articles/pair-simultaneous-sauna-rooms.html">サウナに2人で同時に入れる宿は4軒だけ — 「泊まれる」と「一緒に入れる」は別だった</a></h3><p>ガイド。2名の宿泊が確認できている249軒に対し、サウナへの2名同時入室まで公式に出ているのは4軒だけ。その4軒と、確認中の宿での聞き方をまとめています。</p></div>\n'
    sec=s.find('選び方・入り方ガイド（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'選び方・入り方ガイド（(\d+)本）', 1)
    print('top guide card added')
io.open(p,'w',encoding='utf-8').write(s)
print('done')
