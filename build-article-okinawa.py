#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='okinawa-sauna-rooms'
TITLE='沖縄で客室サウナ付きの宿を選ぶ｜本部のヴィラ群、恩納・読谷・北谷、那覇・南城、宮古島と久米島'
DESC='沖縄県内の客室サウナ掲載17軒を、本部・今帰仁・古宇利の北部、恩納・読谷・北谷の中部、那覇・南城の南部、宮古島、久米島に分けて、公式確認できた事実だけで比べます。水風呂がある棟が限られる宿や、仕様が未確認の宿もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"沖縄で客室サウナ付きの宿を選ぶ — 本部のヴィラ群、恩納・読谷・北谷、那覇・南城、宮古島と久米島","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"沖縄で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>沖縄で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。九州地方と合わせたまとめは<a href="kyushu-okinawa-sauna-rooms.html">九州地方・沖縄で客室サウナ付きの宿を選ぶ</a>にもあります。</p>
<p class="lead">沖縄県内で客室サウナを確認できた掲載は<strong>17軒</strong>です。本島に12軒、宮古島に4軒、久米島に1軒。形はほぼヴィラ型で、プールと並べて置かれたバレルサウナが目立ちます。海で遊んだ日、部屋に戻ってからもう一度熱に入り、冷たい水に浸かって、テラスで島の風に当たる——その往復を他の宿泊客と分け合わないのが、この県の客室サウナの使い方です。まず島と地域で分け、次に「水風呂まであるか」を棟単位で見てください。</p>
<h2>本島北部: 本部町に3軒、今帰仁と古宇利島に1軒ずつ</h2>
<p>本部町は掲載が集まっています。<a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>は2026年2月に一般予約が始まった1日1組のサウナ専業ヴィラで、HARVIAのLEGEND125にヒノキのコの字ベンチ、水風呂はチラー付きと、冷やし方まで数字で書かれている。<a href="../hotel/iluvio-motobu.html">ILUVIO Resort Motobu</a>は2LDK・243㎡の1タイプだけの1組限定で、水風呂付きサウナでロウリュができます。<a href="../hotel/privatepool-villa-motobu.html">プライベートプールヴィラもとぶ</a>は2棟限定で、プールサイドにバレルサウナ（エグゼクティブ棟は4名用・定員9名、デラックス棟は2名用・定員7名）がある。同じ本部町の<a href="../hotel/villa-motobu.html">The Pool &amp; Sauna Villa MOTOBU</a>とは別施設なので、予約時に名前を取り違えないでください。こちらは全7棟にバレルサウナがあり、プールを水風呂代わりに使う案内が出ています。</p>
<p>今帰仁村の<a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>は、サウナからそのままプールへ飛び込める動線を公式サイト自身が売りに書いている平屋の貸切ヴィラです。水風呂にはチラーが付きます。古宇利島の<a href="../hotel/onesuite-the-grand.html">One Suite THE GRAND</a>は、サウナがあるのは新客室プールヴィラスイート全4室で、洞窟を思わせるフィンランド式サウナ（セルフロウリュ可）の奥に水風呂があります。</p>
<h2>本島中部: 恩納は棟番号、読谷と北谷は屋上とテラス</h2>
<p>恩納村の<a href="../hotel/miratio-onna.html">MIRATIO</a>は全11棟にサウナがあり、セルフロウリュ可で24時間使えます。ただしチラー付き水風呂があるのは4号棟だけです。水まで含めて予約するなら、棟番号まで指定してください。読谷村の<a href="../hotel/celevi-yomitan.html">CELEVI YOMITAN</a>は屋上のサウナと冷水浴（cold plunge bath）が公式に明記されています。北谷町の<a href="../hotel/lequ-okinawa-chatan.html">レクー沖縄北谷スパ＆リゾート</a>は、サウナが付くのはプレミア棟ゴールドスイート全4室だけです。客室テラスにバレルサウナとプライベートプール、浴室には天然温泉まで引かれていて、熱・水・湯が客室の中で完結します。</p>
<h2>本島南部: 那覇の1室と、南城のヴィラ群</h2>
<p>那覇市内の<a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>は、最上階のサウナ付プレミアツイン1室（50㎡）だけが対象です。HARVIA製ストーブでセルフロウリュに対応し、専用バスタブにはチラー設備の冷水口（水温16.5℃）があります。市内のホテルでこの仕様はここだけなので、那覇泊でサウナを外したくない人向けです。南城市の<a href="../hotel/celevi-nanjo.html">CELEVI NANJO</a>は屋上にプライベートプールとサウナ、<a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城</a>はA〜Gの全7棟にサウナ（うち5棟はバレルサウナ）があります。クリスタルヴィラは水風呂の公式記載がなかったため、当サイトでは確認中としています。</p>
<h2>宮古島: 全ヴィラ型の4軒、熱の作り方がそれぞれ違う</h2>
<p><a href="../hotel/class-the-first.html">CLASS THE FIRST</a>は全ヴィラにプライベートサウナとプールがあり、客室は150㎡超と212㎡超の2タイプです。<a href="../hotel/the-panali-miyako.html">THE PANALI</a>は薪で焚くバレルサウナ（ロウリュ可）と天然の湧き水の水風呂という、島の素材で熱と水を作る1日1組の宿。<a href="../hotel/panipani-miyako.html">PaniPani</a>は屋上の北欧式ドライサウナに加えてバスルームにスチームサウナもあり、熱の種類が2つあります。<a href="../hotel/zumi-terrace-miyako.html">ZUMI TERRACE</a>は全12室にバレルサウナがあり、客室タイプを選ばずにサウナ付きで泊まれます。</p>
<h2>久米島: 仕様は未確認、「サウナがある」まで</h2>
<p>久米島町の<a href="../hotel/mizutokaze-kumejima.html">水と風</a>は、公式予約ページの設備一覧に「Sauna」と明記されています。ただし種別・水風呂・定員は公式で確認できなかったため、この記事でもそれ以上は書きません。久米島で客室サウナのある宿という事実だけで選ぶか、仕様を宿へ直接確認してから予約してください。</p>
<h2>選び方: 島で分け、水風呂は棟単位で見る</h2>
<ul class="check">
<li>水の冷やし方まで決めたいなら本部のMERIVAS（チラー付き水風呂）か今帰仁のCOCO VILLA（チラー付き）。</li>
<li>恩納のMIRATIOは水風呂付きが4号棟だけ、南城のクリスタルヴィラは水風呂が公式未確認です。棟の条件は予約前に必ず見てください。</li>
<li>那覇で泊まるならアンドルームス那覇ポートのプレミアツイン1室が対象です。客室タイプ名で確認してください。</li>
<li>宮古島は、薪と湧き水のPANALI、全室バレルのZUMI TERRACE、2種の熱があるPaniPaniと、熱の作り方で分けるのが早いです。</li>
</ul>
<p>沖縄県内の一覧は<a href="../area/okinawa.html">沖縄の客室サウナ付きホテル一覧</a>、プールと合わせた使い方は<a href="pool-after-sauna.html">サウナのあと、そのままプールへ入れる宿</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">沖縄で客室サウナ付きの宿を選ぶ — 本部のヴィラ群、恩納・読谷・北谷、那覇・南城、宮古島と久米島</a></h3><p>エリア深掘り。沖縄県内の掲載17軒を、本島の北部・中部・南部と宮古島・久米島に分けて比べました。水風呂がある棟が限られる宿と、仕様が未確認の宿もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/tokyo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
