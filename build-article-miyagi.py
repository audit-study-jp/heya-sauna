#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='miyagi-sauna-rooms'
TITLE='宮城で客室サウナ付きの宿を選ぶ｜仙台駅前の客室サウナと、秋保・蔵王・利府の貸切3軒'
DESC='宮城県内の客室サウナ掲載4軒（仙台駅前のリッチモンドホテル仙台と、秋保温泉・蔵王・利府の貸切3軒）を、公式確認できた事実だけで場所と形で分けて比べます。冬の水風呂休止や専用プラン必須など、予約前に知りたい条件もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"宮城で客室サウナ付きの宿を選ぶ — 仙台駅前の客室サウナと、秋保・蔵王・利府の貸切3軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"宮城で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>宮城で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。東北地方全体のまとめは<a href="hokkaido-tohoku-sauna-rooms.html">北海道地方・東北地方で客室サウナ付きの宿を選ぶ</a>にもあります。</p>
<p class="lead">宮城県内で客室サウナを確認できた掲載は<strong>4軒</strong>です。形ははっきり分かれます。仙台駅から徒歩約8分の<a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>は、ビジネスホテルの客室の中に熱と水が揃う都市型。残る3軒は仙台の外側の一棟貸しで、秋保温泉のコテージ、蔵王の温泉付きコテージ、利府の薪サウナ棟です。まず「駅前で済ませるか、車で出るか」で分けるのが順番です。ただし貸切3軒には、それぞれ予約前に知っておきたい条件があります。</p>
<h2>仙台駅前: 部屋の中で熱・水・湯の3つが揃う1軒</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>のサウナ付き客室は3タイプ計9室（2025年4月新設）で、Saunaダブル〜青葉〜38㎡、Saunaツイン〜晩翠〜51㎡、ロイヤルSaunaツイン〜花京院〜68㎡（1日1組限定）。サウナ室は全室ヒノキ仕様で、室内からはスピーカーを通じてテレビの音声を聞けます。水風呂は全室にあり、チラーで常時12℃。晩翠と花京院は湯船も別に備える2槽構成で、冷たい槽と温かい槽を行き来できます。ととのいスペースのインフィニティチェアは晩翠・花京院が2台、青葉が1台＋アウトドアチェア1台。セルフロウリュができるのは花京院（ikiストーブ）だけで、晩翠は温度ダイヤルで80／90／100℃に調整できます。仙台駅前で夕食を済ませて戻り、部屋着のまま熱に入って、そのままベッドへ行けるのがこの宿の使い方です。加えて宿泊者限定の個室サウナ7室が24時間使えます（120分3,000円／1日5,000円、オロポ付き。公式ブログ表示）。</p>
<h2>秋保温泉: 温泉地の一棟貸し。ただし冬は水風呂が止まる</h2>
<p><a href="../hotel/sauna-cottage-akiu.html">サウナコテージ秋保</a>は、仙台の奥座敷・秋保温泉の一棟貸切コテージです。フィンランド式サウナ（約80℃・ロウリュ可）にチラー付き水風呂があり、朝サウナの案内まで公式にあります。注意点はひとつ、水風呂は12〜3月は休止と公式に明記されていることです。冬に水風呂を目的に行くと、熱と外気浴だけの組み立てになります。行く季節で中身が変わる宿として読んでください。</p>
<h2>蔵王: 温泉付き155㎡。サウナは専用プランでしか入れない</h2>
<p><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス</a>は蔵王山水苑内の約155㎡・最大9名の一棟貸しで、ヒノキの内風呂には天然温泉が引かれ、庭に露天風呂とサウナ小屋があります。リビングの窓の先は蔵王連峰で、サウナのあとは大型ウッドデッキで山の空気を浴びる形です。ここで一番の読み違いポイントは、サウナ小屋は専用プランで予約した人だけが入れる仕組みだということです。通常プランで予約すると現地で入れません（予約済みでも公式の申込フォームから追加申請はできます）。利用は8:00〜20:00、水着着用が必須で、夜遅くの回は組めません。チェックインは棟とは別の場所（蔵王山水苑入口のカフェ等）で済ませ、棟までは車で5〜10分です。</p>
<h2>利府: 薪の熱と湧き水。サウナ棟が独立した1日1組</h2>
<p><a href="../hotel/sou-rifu.html">SOU. -SAUNA&amp;HOTEL-</a>は利府町の1日1組の一棟貸しで、サウナ棟と宿泊棟が分かれています。薪サウナに湧き水の水風呂、外気浴は星空の下。名前のとおりサウナが主役で、宿泊が付いてくる順番の施設です。ロウリュの可否は公式で明記を確認できなかったため確認中としています。宿泊価格も公式に明示がなく、朝サウナオプション5,000円のみ確認できています。予約時に総額を確認してください。</p>
<h2>選び方: 駅前かドライブか、そして条件を先に読む</h2>
<ul class="check">
<li>仙台市内で完結させたいならリッチモンドホテル仙台の1軒。客室タイプで設備が違うので、ロウリュ目的なら花京院、イス2台なら晩翠・花京院を指定して予約を。</li>
<li>秋保は冬（12〜3月）に水風呂が休止します。水風呂が目的なら季節をずらすか、チラー常時12℃のリッチモンドへ。</li>
<li>蔵王はサウナ専用プランの予約が前提です。通常プランのまま行くとサウナ小屋には入れません。</li>
<li>利府のSOU.は薪と湧き水という水と熱の出どころで選ぶ宿。価格は予約時の確認が必須です。</li>
</ul>
<p>宮城県内の一覧は<a href="../area/tohoku/miyagi.html">宮城県の宿一覧</a>、東北地方全体は<a href="../area/tohoku.html">東北地方の客室サウナ付きホテル一覧</a>へ。冬の使い方を先に読みたい人は<a href="winter-sauna-rooms.html">冬の客室サウナの楽しみ方</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">宮城で客室サウナ付きの宿を選ぶ — 仙台駅前の客室サウナと、秋保・蔵王・利府の貸切3軒</a></h3><p>エリア深掘り。宮城県内の掲載4軒を、駅前の都市型と温泉地・山側の貸切に分けて比べました。冬の水風呂休止や専用プラン必須の条件もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/fukuoka-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
