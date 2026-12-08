#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='fukushima-sauna-rooms'
TITLE='福島で客室サウナ付きの宿を選ぶ｜郡山・相馬・猪苗代湖・須賀川の4軒は形が全部違う'
DESC='福島県内の客室サウナ掲載4軒（郡山の天然温泉ホテル特別室、相馬・松川浦の全8室サウナ付きの宿、猪苗代湖畔の1日1組ヴィラ、須賀川の1日1組貸切グランピング）を公式確認できた事実だけで比べます。都市・海・湖・山で使い方が分かれる4軒です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"福島で客室サウナ付きの宿を選ぶ — 郡山・相馬・猪苗代湖・須賀川の4軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"福島で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>福島で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。東北地方全体の全軒は<a href="../area/tohoku.html">東北地方の宿一覧</a>にあります。</p>
<p class="lead">福島県内で客室サウナを確認できた掲載は<strong>4軒</strong>。郡山の駅近ホテル、相馬の海辺、猪苗代湖の湖畔、須賀川の山あいと、場所も形も重なりません。ホテルの特別室、部屋を選ばない全室型、1日1組のヴィラ、敷地ごと貸し切るグランピング。福島の4軒は「誰と、どう過ごすか」で選ぶ県です。</p>
<h2>郡山: 天然温泉ホテルの特別室にサウナがある</h2>
<p><a href="../hotel/ci-koriyama.html">HOTEL C&amp;I KORIYAMA</a>（郡山市）は、郡山市内で唯一の100%天然温泉（源泉かけ流し「あさかの湯」）を持つ全52室のホテルです。サウナが付くのは52.6㎡の「特別室」（2タイプ・各定員2名）だけで、ジェットバス付きの風呂にサウナが併設されています。出張や用事のついでに泊まって、夜は部屋のサウナ、朝は源泉の湯。都市型ホテルの中に完結した一巡があるのがこの部屋です。ロウリュの可否と水風呂は公式に確認できていないため、その点は予約前に公式サイトで確認してください。</p>
<h2>相馬・松川浦: 全8室にサウナ、部屋選びで迷わない</h2>
<p><a href="../hotel/kanon-soma.html">空と海の隠れ家 碧ノ音（かのん）</a>（相馬市・松川浦）は2025年10月に開いた新しい宿で、公式のお部屋ページに「全8室、サウナ（ロウリュウ可）／露天風呂／陶器風呂／テラス付」と明記されています。どの部屋を選んでもサウナがある全室型で、陶器風呂は水風呂としても使えると案内されています。潟湖のほとりで、部屋のサウナに入り、陶器の水風呂で冷やし、テラスに出る。定員は客室タイプにより6名／10名です。このページからはagodaの予約リンクがまだないため、予約は公式サイトで確認してください。</p>
<h2>猪苗代湖畔と須賀川: 1日1組の貸切が2軒</h2>
<p><a href="../hotel/lakehide-konan.html">Lakehide Konan</a>（郡山市湖南町・猪苗代湖畔）は、1日1組・最大12名の一棟貸しヴィラです。公式の施設一覧に「Sauna（最大5名）」と屋外バスタブ・シャワーが明記されています。観光地の猪苗代側ではなく湖の湖南側で、5名まで一緒に入れるサウナはグループ旅行の順番待ちを消してくれます。水風呂とロウリュは公式で確認中としています（屋外バスタブは水風呂専用槽ではありません）。</p>
<p><a href="../hotel/hibiki-no-yado.html">響きの宿</a>（須賀川市）は、コテージ2棟とキャンプ場2つを丸ごと使う1日1組の完全貸切です。サウナは直径10mのドームと組み合わさる8名用のバレルサウナで、水風呂も貸切側にあります。最大25名まで受け入れる規模で、ドッグランがあり犬連れでも使えます。サウナ設備の詳細は施設掲載情報ベースで、予約は公式サイトの電話受付です。</p>
<h2>選び方: 滞在の形で決める</h2>
<ul class="check">
<li>用事のついでに温泉と部屋サウナを両方ならHOTEL C&amp;I KORIYAMA（郡山）。対象は特別室のみです。</li>
<li>海辺で部屋を選ばずサウナに入りたいなら碧ノ音（相馬）。全8室サウナ付き、ロウリュ可です。</li>
<li>家族やグループで湖畔に籠もるならLakehide Konan（猪苗代湖畔）。1日1組・最大12名です。</li>
<li>大人数で敷地ごと貸し切りたいなら響きの宿（須賀川）。予約は電話受付です。</li>
</ul>
<p>福島県内の一覧は<a href="../area/tohoku/fukushima.html">福島県の宿一覧</a>、東北地方全体は<a href="../area/tohoku.html">東北地方の客室サウナ付きホテル一覧</a>へ。東北地方の選び方は<a href="hokkaido-tohoku-sauna-rooms.html">北海道地方・東北地方で客室サウナ付きの宿を選ぶ</a>、隣県は<a href="miyagi-sauna-rooms.html">宮城で客室サウナ付きの宿を選ぶ</a>、<a href="tochigi-sauna-rooms.html">栃木で客室サウナ付きの宿を選ぶ</a>にまとめています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">福島で客室サウナ付きの宿を選ぶ — 郡山・相馬・猪苗代湖・須賀川、形の違う4軒</a></h3><p>エリア深掘り。福島県内の掲載4軒を比べました。天然温泉ホテルの特別室、全8室サウナ付きの海辺の宿、猪苗代湖畔の1日1組ヴィラ、敷地ごと貸し切るグランピングまで、形の違いで書き分けています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/saga-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
