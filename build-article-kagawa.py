#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='kagawa-sauna-rooms'
TITLE='香川で客室サウナ付きの宿を選ぶ｜庵治の海辺ヴィラ2軒、酒蔵サウナ、舟形サウナ、小豆島の樽サウナ'
DESC='香川県内の客室サウナ掲載7軒（庵治の海辺ヴィラ2軒、さぬきの舟形サウナ、三豊の酒蔵サウナと積凪、琴平のヒノキサウナ、小豆島の醤油樽サウナ）を、公式確認できた事実だけで比べます。定員・料金・水風呂の有無など条件の違いもそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"香川で客室サウナ付きの宿を選ぶ — 庵治の海辺ヴィラ、酒蔵サウナ、舟形サウナ、小豆島の樽サウナ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"香川で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>香川で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。四国地方全体のまとめは<a href="shikoku-sauna-rooms.html">四国地方で客室・貸切サウナ付きの宿を選ぶ</a>にもあります。庵治の2軒だけを比べたい場合は<a href="aji-sauna-villas.html">庵治で海を見ながら入るサウナ付きヴィラの選び方</a>をどうぞ。</p>
<p class="lead">香川県内で客室サウナを確認できた掲載は<strong>7軒</strong>です。高松・庵治の海辺に2軒、さぬき市に1軒、三豊に2軒、琴平に1軒、小豆島に1軒。温泉地の宿ではなく、海辺の一棟貸しと、酒蔵や醤油樽といった土地の材料を使ったサウナが並ぶのが香川の顔ぶれです。サウナの形が7軒とも違うので、行き先よりも先に「どのサウナに入りたいか」で絞れます。</p>
<h2>高松・庵治: 海まで徒歩1分圏の一棟が2軒</h2>
<p><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI by SETO CLAS</a>は2026年2月開業の一棟貸しで、定員6名。サウナの隣にL字型の屋外プール（メイン約4m×3m＋通路部約5.3m×1.4m、水深約1m）が付き、熱くなったらそのままプールに浸かって冷ます作りです。砂浜まで徒歩30秒〜1分、サウナもプールも水着着用、プールは温水ではないので冬は短く浸かる前提です。夕方にサウナの回を寄せて、プールで冷ましてテラスで夕日を見る流れが描けます。</p>
<p><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER</a>は2025年10月開業の一棟貸しで、サウナは2階の寝室フロアの海側にあります。寝る前と起きてすぐの回が組みやすい配置で、砂浜まで徒歩1分、ドッグラン付きで小型・中型犬2頭まで泊まれます（ワクチン証明書の事前提出が必要）。水風呂の明記はないので、水で締めたい人はプール付きのSunset SPA側が合います。</p>
<h2>さぬき: 船の形のサウナから海まで3秒</h2>
<p><a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>は瀬戸内海国立公園・大串半島の入り江に立つ一棟貸しで、漁船をリノベーションした舟形サウナが特徴です。サウナから海まで3秒という動線で、食事はセルフクッキング型、BBQやすき焼きの食材付きプランもあります。定員は予約経路で表示が違い、公式サイト予約は最大10名、一休.comは1〜9名です。大人数の日は予約前に経路側の上限を確認してください。ロウリュと水風呂は確認中としています。</p>
<h2>三豊: 酒蔵のサウナと、2名75,000円〜の積凪</h2>
<p><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>は酒蔵を改装した一棟貸しで、寝転んで入る水風呂があります。基本プランは2名29,700円〜と公式価格が読め、一棟貸しとしては計画を立てやすい金額です。外気浴は確認中としています。</p>
<p><a href="../hotel/tsumunagi-kitaken.html">積凪 KITAKEN棟</a>は対象がKITAKEN棟に限られる一棟貸しで、2名75,000円（税込）〜が公式の目安です。三豊鶴とは価格帯がはっきり違うので、同じ三豊でも「蔵の体験を手頃に」か「棟の仕様で選ぶ」かで分かれます。ロウリュ・外気浴は確認中です。</p>
<h2>琴平: 金刀比羅宮の門前町でヒノキのサウナ</h2>
<p><a href="../hotel/gokan-kotohira.html">GOKAN KOTOHIRA</a>は対象がWOOD棟のみで、国産ヒノキ製のプライベートサウナが付きます。金刀比羅宮の参拝とセットになる門前町の滞在で、檜風呂は温浴です。水風呂は確認中としているので、水風呂前提では選ばないでください。</p>
<h2>小豆島: 醤油樽のバレルサウナと4つの浴槽</h2>
<p><a href="../hotel/tou-shodoshima.html">小豆島メディテーションサウナヴィラ「tou」</a>は樹齢千年のオリーブがある千年オリーブテラス内の一室だけで、全5室のうちサウナ付きはこの1室のみです。テラスには小豆島の醤油樽を再利用したバレルサウナと、熱湯・普通湯・不感湯・水風呂の4つの浴槽が並びます。着いたらテラスの上で熱と水と湯を行き来する滞在で、料金は公式で確認できなかったため確認中としています。</p>
<h2>選び方: サウナの形から決める</h2>
<ul class="check">
<li>熱のあとに水へ浸かりたいなら、プールのSunset SPA庵治か、寝転ぶ水風呂の三豊鶴。水風呂の明記がない宿は、その前提で選ばないこと。</li>
<li>犬と泊まりたいならドッグラン付きのNAGISATO VILLA CLOVER（2頭まで、証明書の事前提出が必要）。</li>
<li>形の面白さで選ぶなら、舟形のSAND BEIGE、酒蔵の三豊鶴、醤油樽のtou。土地の材料がそのままサウナになっています。</li>
<li>料金を先に固めたいなら、公式価格が読める三豊鶴（2名29,700円〜）と積凪 KITAKEN棟（2名75,000円〜）。touは料金確認中です。</li>
<li>参拝と組み合わせるなら琴平のGOKAN。対象はWOOD棟だけなので、予約時に棟名を確認してください。</li>
</ul>
<p>香川県内の一覧は<a href="../area/shikoku/kagawa.html">香川県の宿一覧</a>、四国地方全体は<a href="../area/shikoku.html">四国地方の客室サウナ付きホテル一覧</a>へ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">香川で客室サウナ付きの宿を選ぶ — 庵治の海辺ヴィラ、酒蔵サウナ、舟形サウナ、小豆島の樽サウナ</a></h3><p>エリア深掘り。香川県内の掲載7軒を庵治2軒・さぬき・三豊2軒・琴平・小豆島に分けて比べました。水風呂の有無や定員表示の違いもそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/oita-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
