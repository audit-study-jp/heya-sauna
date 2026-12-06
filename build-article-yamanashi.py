#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='yamanashi-sauna-rooms'
TITLE='山梨で客室サウナ付きの宿を選ぶ｜河口湖の全棟型、山中湖、忍野の薪サウナ、八ヶ岳と韮崎の1棟'
DESC='山梨県内の客室サウナ掲載8軒（河口湖のAWAUMI・紬・Rakuten STAY VILLA・郷-GO-、山中湖のKANOA、忍野のグランドーム富士忍野、北杜のA-Frame Villa 八ヶ岳、韮崎のohm nirasaki）を、公式確認できた事実だけで湖と山で分けて比べます。水風呂やロウリュの確認状況もそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"山梨で客室サウナ付きの宿を選ぶ — 河口湖の全棟型、山中湖、忍野の薪サウナ、八ヶ岳と韮崎の1棟","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"山梨で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>山梨で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。富士五湖まわりの詳しい比べ方は<a href="fujigoko-sauna-rooms.html">富士五湖で客室サウナ付きの宿を選ぶ</a>にもあります。</p>
<div class="conclusion">山梨県内で客室サウナを確認できた掲載は<strong>8軒</strong>です。河口湖に4軒が集まり、山中湖と忍野に1軒ずつ、残る2軒は富士山の反対側、八ヶ岳の麓と韮崎の丘にあります。湖のそばで富士山を見ながら入るか、山の古民家で水の冷たさまで含めて過ごすか。行き先の景色で分けると選びやすくなります。河口湖の4軒は全棟・全室型が中心（<a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>／<a href="../hotel/tsumugi-kawaguchiko.html">紬 河口湖</a>／<a href="../hotel/rakuten-stay-villa-kawaguchiko-mori.html">Rakuten STAY VILLA 富士河口湖の森</a>）に、1日1組の<a href="../hotel/fuji-villa-go.html">郷-GO-</a>が加わった形です。</div>
<h2>河口湖: 全棟型が3軒並ぶ、県内いちばんの集積地</h2>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>は全16棟すべてに天然温泉風呂とフィンランド式ロウリュウサウナがあり、チェックインからチェックアウトまで24時間使えます。サウナは天然ヒノキの独立タイプで、テラスには水風呂用のバスタブ。棟による当たり外れがないので、河口湖で迷ったらまずここから検討できます。<a href="../hotel/tsumugi-kawaguchiko.html">天空の温泉ヴィラ紬 河口湖</a>は全5棟にロウリュ対応のプライベートサウナと天然温泉の露天風呂が高台に並びます。ただし水風呂の公式明記は確認できていないため、水風呂重視の人は予約前に確認してください。<a href="../hotel/rakuten-stay-villa-kawaguchiko-mori.html">Rakuten STAY VILLA 富士河口湖の森</a>は各室にドライサウナと人工温泉の浴室というシンプルな組み合わせで、水風呂・ロウリュ・外気浴は確認中です。温泉が天然か人工かも、3軒を分ける目印になります。</p>
<h2>河口湖・大石: バレルサウナの窓が富士山を向く1日1組</h2>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>は河口湖の北岸・大石に2026年10月に開いた1日1組の一棟貸し（最大7名）です。屋外のバレルサウナはエストニア産で、室内のパノラマガラスから富士山が見えます。熱の中に座ったまま景色が続いて、出れば屋外の水風呂、そのまま大型バルコニーへ。動線の全部が富士山向きに並んでいます。ロウリュの可否は公式に明記がないため確認中です。湖畔の観光地側ではなく田園の側に立つ宿で、同じ河口湖でも過ごし方が変わります。</p>
<h2>山中湖と忍野: 全室型のヴィラと、敷地内の薪サウナ小屋</h2>
<p><a href="../hotel/kanoa-yamanakako.html">KANOA THE VILLAS 富士山中湖</a>は全室に客室サウナがあり、温泉スペースには水風呂も用意されています。価格は公式に50,000〜200,000円のPrice Rangeが出ていて、棟のグレード差を前提に検討できます。ロウリュと外気浴の明記は確認中です。<a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>は形が違います。サウナは客室の中ではなく、ヴィラの敷地内にある専用の薪サウナ小屋（2026年10月10日導入）で、セルフロウリュができ、専用のコールドプランジと屋外のクーリングエリアが続きます。客室直結型を探している人は、この区別だけ先に押さえてください。</p>
<h2>八ヶ岳と韮崎: 富士山ではない山梨の2軒</h2>
<p>県の北西側にも軸ができました。<a href="../hotel/a-frame-villa-yatsugatake.html">A-Frame Villa 八ヶ岳</a>は北杜市高根町の田園に立つ三角窓のガラス張り一棟貸し（81㎡・最大8名）で、浴室のプライベートサウナはHARVIA製。サウナ室と浴槽が同じ大きな窓から八ヶ岳の山並みを向いています。2026年7月開業で、確認元は運営受託の発表です。水風呂とロウリュは発表で確認できていません。<a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>は韮崎・穂坂のぶどう畑の丘にある約400年の移築古民家を再生した1日1組の宿（大人6名まで）で、2026年11月に開業しました。サウナはHarvia Cilindro 6に檜のベンチ、隣にタイルの水風呂——暖かい季節は約15℃、冬は山の水道水そのままの冷たさと、公式が水温を季節で正直に書いています。外気浴デッキは南アルプス正面。ただしサウナは使えるまで最大90分ほどかかるため、到着後すぐのスイッチ入れを公式が勧めています。夕食前に熱を仕込む時間配分まで含めて組む宿です。</p>
<h2>選び方: 湖で分けるか、山で分けるか</h2>
<ul class="check">
<li>河口湖で棟選びに迷いたくないなら全16棟完備のAWAUMI。天然温泉と24時間利用が目印です。</li>
<li>天然温泉の露天風呂まで棟に欲しいなら紬 河口湖。水風呂は未確認なので、必要な人は先に施設へ。</li>
<li>富士山をサウナの中から見たいなら郷-GO-（大石・1日1組）。山中湖側の全室型ならKANOAです。</li>
<li>薪の熱がいいなら忍野のグランドーム。ただしサウナは客室内ではなく敷地内の専用小屋です。</li>
<li>古民家と水の冷たさで選ぶなら韮崎のohm。準備に90分かかることを織り込んで予定を組んでください。</li>
</ul>
<p>山梨県内の一覧は<a href="../area/chubu/yamanashi.html">山梨県の宿一覧</a>、中部全体は<a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a>へ。富士五湖に絞るなら<a href="fujigoko-sauna-rooms.html">富士五湖で客室サウナ付きの宿を選ぶ</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">山梨で客室サウナ付きの宿を選ぶ — 河口湖の全棟型、山中湖、忍野の薪サウナ、八ヶ岳と韮崎の1棟</a></h3><p>エリア深掘り。山梨県内の掲載8軒を、河口湖の全棟型3軒と大石の1日1組、山中湖、忍野の薪サウナ小屋、八ヶ岳と韮崎の古民家に分けて比べました。水風呂とロウリュの確認状況もそのまま書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/niigata-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
