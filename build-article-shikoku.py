#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='shikoku-sauna-rooms'
TITLE='四国地方で客室・貸切サウナ付きの宿を選ぶ｜13軒を県別に、海・蔵・土・舟の形で比べる'
DESC='四国地方4県で客室サウナ・貸切サウナを確認できた掲載13軒を県別に整理。松山の全室ロウリュ、鳴門のテントサウナ（有料オプション）、さぬきの舟形サウナ、南国のアースバッグサウナまで、形の違いと確認できていない点もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"四国地方で客室・貸切サウナ付きの宿を選ぶ — 13軒を県別に比べる","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"四国地方で客室・貸切サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>四国地方で客室・貸切サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式情報で確認できた施設だけです（2026年12月6日確認）。</p>
<p class="lead">四国地方で確認できた掲載は<strong>13軒</strong>（徳島3・香川5・愛媛3・高知2）。四国地方の特徴は、ホテル型が松山の1軒に寄り、残りは一棟貸しと「形のあるサウナ」に散らばっていることです。舟の形、土の壁、旧酒蔵、洞窟。県で絞るより先に、「どの形の熱に入りたいか」で候補がほぼ決まります。</p>
<h2>徳島: 鳴門の2軒は正反対、阿南は海辺のバレル</h2>
<p>鳴門の<a href="../hotel/moana-coast.html">リゾートホテル モアナコースト</a>は全16室のホテル型で、ヴィラ棟にプライベートサウナがあります。同じ鳴門でも<a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>は2階ワンフロアを1日1組で貸し切り、サウナは海辺のテントサウナを事前予約で足す有料オプション型。設営と火起こしはスタッフが担います。「ホテルで確実に部屋サウナ」か「貸切の家にサウナの日を作る」かで選び方が分かれる。南の阿南では<a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE</a>が1日1組の一棟貸しで、国産ヒノキのバレルサウナと水風呂があります。</p>
<h2>香川: 5軒とも一棟・一棟寄り、形で選ぶ県</h2>
<p>香川は5軒すべてが貸切寄りです。さぬき市・大串半島の<a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>は舟形サウナから海まで3秒の一棟ヴィラ（最大9名）。三豊には旧酒蔵の<a href="../hotel/mitoyotsuru-toji.html">三豊鶴TOJI</a>（仕込み水の寝湯水風呂）と、洞窟サウナの<a href="../hotel/tsumunagi-kitaken.html">積凪 KITAKEN棟</a>が並びます。琴平の<a href="../hotel/gokan-kotohira.html">GOKAN KOTOHIRA WOOD棟</a>はヒノキ製の1名用プライベートサウナで、門前町の拠点として使える形。小豆島の<a href="../hotel/tou-shodoshima.html">tou</a>は千年オリーブテラス内の1棟貸しサウナヴィラで、樽サウナと4つの温冷浴があります。</p>
<h2>愛媛: 松山は街なか全室型、残りは温泉地と山側</h2>
<p><a href="../hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a>は松山三越の7・8階、全11室すべてにフィンランド式ロウリュサウナがある、四国地方では珍しい街なかホテル型です。部屋を選ばずにサウナ付きになるのはこの1軒だけ。東道後温泉郷の<a href="../hotel/soratomori.html">そらともり</a>はサウナスイートのある温泉型、東温の<a href="../hotel/kasumi-hanazumi.html">霞 花澄</a>は全棟貸切グランピングで薪のサウナ小屋とドラム缶水風呂という野性寄りの組み合わせです。</p>
<h2>高知: 1室だけのスイートと、空港5分の土のサウナ</h2>
<p>高知市の<a href="../hotel/hotel-nansui.html">hotel nansui</a>はPremium Sauna Suiteが1室だけというホテル型。対して南国の<a href="../hotel/rosh-nankoku.html">ROSH</a>は古民家の一棟貸し（最大6名）で、庭に土で作られたアースバッグサウナが立ちます。高知龍馬空港から車で約5分なので、飛行機の日の夕方から入れる立地です。ただし風呂はシャワーのみ。湯船が要る旅なら nansui 側、庭と土のサウナが目的の日は ROSH、と条件がはっきり分かれます。</p>
<h2>選び方: 先に決めるのは「形」と「水」</h2>
<ul class="check">
<li>部屋タイプを間違えたくない日は松山の LEPO CHAHAL（全室サウナ付き）。四国地方で唯一、部屋選びに神経を使わなくて済みます。</li>
<li>水風呂まで設備で欲しい日は、明記のある宿（TAMATE、三豊鶴TOJI、tou、霞 花澄）から。Ocean Retreat NARUTO と SAND BEIGE と ROSH は水風呂の明記を確認できていないため、海やシャワーで受ける前提で計画してください。</li>
<li>サウナが「付いている」のか「足す」のかも先に確認を。Ocean Retreat NARUTO のテントサウナは有料オプションで事前予約制、宿泊だけの予約では入られません。</li>
<li>価格は施設提供情報だけでは確定できない宿が多いため、この記事では価格帯を断定していません。総額は各予約画面で確認してください。</li>
</ul>
<p>13軒のスペックを並べるなら<a href="../area/shikoku.html">四国地方の客室サウナ付きホテル一覧</a>へ。中国地方と合わせた見取り図は<a href="chugoku-shikoku-sauna-rooms.html">中国地方・四国地方で客室サウナ付きの宿を選ぶ</a>にあります。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">四国地方で客室・貸切サウナ付きの宿を選ぶ — 13軒を県別に、海・蔵・土・舟の形で比べる</a></h3><p>エリア深掘り。徳島3・香川5・愛媛3・高知2を、形（舟・土・蔵・洞窟）と水風呂の有無で整理しました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/chugoku-shikoku-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'chugoku-shikoku card anchor missing'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
