#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='tokyo-sauna-rooms'
TITLE='東京で客室サウナ付きの宿を選ぶ｜全室型のみなと3軒、池袋の全32室、北参道の貸切、奥多摩の薪サウナ'
DESC='東京都内の客室サウナ掲載12軒（みなと虎ノ門・西麻布・麻布十番、hotel hisoca ikebukuro、雅叙園東京、オークラ、リッチモンド押上、ヴィラフォンテーヌ新宿、サウナランド浅草、マンガアート神保町、サウナイン北参道、サウナイン奥多摩）を、公式確認できた事実だけで比べます。全室型と一部客室型の区別、水風呂の確認状況もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"東京で客室サウナ付きの宿を選ぶ — 全室型のみなと3軒、池袋の全32室、北参道の貸切、奥多摩の薪サウナ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"東京で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>東京で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。</p>
<p class="lead">東京都内で客室サウナを確認できた掲載は<strong>12軒</strong>です。選び方は3段に分かれます。<strong>第1段は「施設を選べば付く」</strong>（全室・全タイプにサウナがある宿）、<strong>第2段は「ウイングを選べば付く」</strong>（ホテルの一棟・一群を選べば全室に付く宿）、<strong>第3段は「客室タイプまで選ぶ」</strong>（対象の客室名まで指定しないと付かない宿）。段が下がるほど、予約画面で選ぶものは細かくなる。顔ぶれは温泉地と違います。全室サウナ付きの小規模ホテルが港区に3軒（みなと虎ノ門・西麻布・麻布十番）並び、池袋には全32室サウナ付きの専門型、押上・新宿・浅草・神保町には「泊まる理由」としてサウナを置いた宿が点在します。そして同じ東京都でも、西の端の奥多摩には薪サウナと湧水の水風呂を持つ古民家がある。都心で選ぶときの分かれ目は「全室型か、一部の客室だけか」。ここを取り違えると、予約した部屋にサウナが付いていません。</p>
<h2>第1段「施設を選べば付く」: 港区の「みなと」3軒と池袋の全32室</h2>
<p><a href="../hotel/minato-toranomon.html">HOTEL みなと 虎ノ門</a>は全室・全タイプにロウリュ可能なプライベートサウナと水風呂があり、全室55㎡以上、スイートは110〜130㎡。3時間／5時間のデイユースもあり、泊まらなくても部屋の熱を使えます。<a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布</a>は全11室、ドライサウナは最高110℃でアロマ水のセルフロウリュ可、水風呂と外気浴まで公式が明記しています。都内の客室サウナで最高温度を打ち出している宿は多くありません。<a href="../hotel/hotel-minato-azabujuban.html">HOTEL みなと 麻布十番</a>も全室プライベートサウナですが、水風呂・ロウリュの公式明記は確認できていないため、重視する人は予約前に客室ページで確認してください。同じ系列でも、仕様の公開度は店ごとに違います。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>も第1段です。池袋駅から徒歩2分、全32室にサウナがあります。選ぶのはドライ（檜造り・セルフロウリュ可）かミストかだけで、水風呂は大型バスでの冷水浴、氷の提供もあります。取り違えが起きない設計は、都心の宿では強い利点です。</p>
<h2>第2段「ウイングを選べば付く」: 目黒・虎ノ門のラグジュアリー2軒</h2>
<p><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXR</a>は2026年12月3日にグランドオープンしたばかりで、サウナ付きは全60室のうちリニューアル11室だけ（全室70㎡以上）。客室内のプライベートサウナでハーブの香りと音楽を使うセルフガイド式プログラム「Spirited Retreat」が用意されています。チェックアウトは12時。水風呂とロウリュの公式明記は確認できていません。<a href="../hotel/okura-tokyo-heritage.html">The Okura Tokyo ヘリテージウイング</a>は全客室（60〜63㎡）にプライベートスチームサウナとジェットバス。ドライの高温ではなく「しっとり温まる」側の代表で、熱の質で選ぶ宿です。どちらも「ホテル名で予約」ではなく、客室名まで指定するのが前提になります。</p>
<h2>第3段「客室タイプまで選ぶ」: 新宿・押上の駅近2軒</h2>
<p><a href="../hotel/villa-fontaine-shinjuku.html">ヴィラフォンテーヌ東京新宿</a>は歌舞伎町で、対象はサウナルーム3室のみ（31㎡・最大3名）。セルフロウリュとととのいチェアはありますが、水風呂の公式明記は確認中です。<a href="../hotel/richmond-premier-tokyo-schole.html">リッチモンドホテルプレミア東京スコーレ</a>は押上、スカイツリーの足元で、対象はSpaツイン（71.8㎡）と1室だけのSpaプレミアツイン。サウナ室と水風呂を部屋に収めてこの広さ、という構成です。チェーン系の標準運営で初めての客室サウナにも入りやすい形です。</p>
<h2>第3段のつづき: 浅草・神保町の2軒と、貸切・一棟の2軒</h2>
<p><a href="../hotel/saunaland-asakusa.html">SAUNALAND ASAKUSA</a>は浅草の真ん中で、客室サウナは3FグループROOM（最大6名）と4FペアROOMの2室。水風呂と外気浴スペースまで公式明記があります。1Fの薪サウナは貸切・別予約で客室サウナとは別枠なので、予約時に混同しないでください。<a href="../hotel/manga-art-room-jimbocho.html">MANGA ART ROOM, JIMBOCHO</a>は本の街・神保町の宿で、ルームサウナ「KUHAKU」付き客室（35㎡・最大5名）に2人用個室サウナがあります。古書店巡りの合間に部屋で熱に入る、という組み立てができる宿は他にありません。ロウリュと水風呂は公式で確認できていないため確認中としています。</p>
<h2>第3段のつづき: 北参道と奥多摩 — 貸切・一棟の2軒</h2>
<p>サウナ専門ブランド sauna9 の2軒は、都内で対照的な形をしています。<a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>は50㎡の貸切スイート全体が1日1組で、HARVIAストーブのセルフロウリュ、水風呂は約15℃と温度まで公式に出ています。外気浴は専用屋外デッキ。新宿・原宿に近いのに、千駄ヶ谷の静かな側にあります。<a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>は古民家の一棟貸切（最大6名）で、100℃超の薪ストーブサウナ、水風呂は湧水・水深80cm、外気浴はウッドデッキ。電車で都内を出ずに、ここまで山側に振り切った熱と水が揃います。「今日は街で」「週末は山で」と、同じ都内で使い分けられるのが東京の12軒の面白さです。</p>
<h2>選び方: まず3段のどこかから</h2>
<ul class="check">
<li>取り違えを避けたいなら第1段（施設を選べば付く）。みなと3軒と hisoca（全32室）が該当します。第2段はオークラのヘリテージウイング（ウイング内の全客室）です。</li>
<li>温度で選ぶなら西麻布のみなと（最高110℃・ロウリュ可）。水温の数字まで見たいなら北参道（約15℃）です。</li>
<li>雅叙園・リッチモンド・ヴィラフォンテーヌは対象客室が限られます。予約は客室名（リニューアル11室／Spaツイン／サウナルーム）まで指定してください。</li>
<li>水風呂の公式明記がない宿（麻布十番・マンガアート・雅叙園・オークラ・ヴィラフォンテーヌ）は、水風呂必須なら予約前に施設へ確認を。</li>
<li>グループで熱を囲みたいなら浅草のグループROOM（最大6名）か奥多摩の一棟貸切（最大6名）。</li>
</ul>
<p>東京都内の一覧は<a href="../area/kanto/tokyo.html">東京都の宿一覧</a>、関東地方全体は<a href="../area/kanto.html">関東地方の客室サウナ付きホテル一覧</a>へ。都心のホテル選びの考え方は<a href="private-sauna-hotels.html">プライベートサウナのある宿 全国まとめ</a>にもあります。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">東京で客室サウナ付きの宿を選ぶ — 全室型のみなと3軒、池袋の全32室、北参道の貸切、奥多摩の薪サウナ</a></h3><p>エリア深掘り。東京都内の掲載12軒を、港区の全室型3軒、池袋・新宿・押上の駅近、浅草・神保町の街型、目黒・虎ノ門のラグジュアリー、北参道と奥多摩に分けて比べました。全室型と一部客室型の区別、水風呂の確認状況もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/yamanashi-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
