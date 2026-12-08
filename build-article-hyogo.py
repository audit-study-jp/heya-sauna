#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='hyogo-sauna-rooms'
TITLE='兵庫で客室サウナ付きの宿を選ぶ｜神戸・有馬・姫路・城崎と淡路島20軒'
DESC='兵庫県内の客室サウナ掲載25軒（神戸・有馬2軒、姫路・城崎2軒、淡路島20軒、舞子1軒）を、公式確認できた事実だけで比べます。対象客室が1室だけの宿、水風呂がない宿など、条件の違いもそのまま書きます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"兵庫で客室サウナ付きの宿を選ぶ — 神戸・有馬・姫路・城崎と淡路島","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"兵庫で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>兵庫で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月6日確認）。神戸市内だけなら<a href="kobe-sauna-rooms.html">神戸で客室サウナ付きの宿を選ぶ</a>、淡路島だけなら<a href="awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a>にもまとめがあります。</p>
<p class="lead">兵庫県内で客室サウナを確認できた掲載は<strong>25軒</strong>です。内訳は淡路島が20軒、神戸・有馬が3軒、姫路と城崎が各1軒。県の面積のわりに顔ぶれは島に寄っていて、本土側は「対象が1室だけ」の宿が中心です。まず島へ渡るかどうかで分けると、選び方がかなり楽になります。</p>
<h2>神戸・有馬・舞子: 本土側は3軒、どれも対象は一部だけ</h2>
<p><a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL 神戸三宮</a>で客室サウナがあるのは全11タイプのうちSAUNA QUEEN ROOM（37㎡・定員2名）だけです。ボタン式ロウリュのサウナと水風呂が部屋の中にあり、温泉はありません。三宮駅から徒歩圏で、街歩きの拠点にサウナを足す使い方の宿です。</p>
<p><a href="../hotel/arima-nebi.html">有馬温泉 nebi</a>は全6室すべてが温泉・サウナ付きで、1フロア1室。73〜94㎡の客室に金泉の露天風呂とプライベートサウナ、水風呂対応の内湯が入ります。本土側で「どの部屋でもサウナ付き」と言えるのはここだけです。</p>
<p><a href="../hotel/maikovilla-kobe.html">シーサイドホテル舞子ビラ神戸</a>は2025年夏に新館SPAタワーへ出たサウナ付き客室が対象で、ハルビア製ストーブのセルフロウリュとチラー付き水風呂があります。明石海峡を望む立地で、対象は新館の一部客室に限られます。</p>
<h2>姫路・城崎: 温泉地の1室もの</h2>
<p><a href="../hotel/setre-himeji.html">セトレハイランドヴィラ姫路「TOTONOI」</a>は最大7名の客室から直結したテラスに宮崎杉製のバレルサウナがあり、扉の反対側は全面ガラスです。水風呂は公式で確認できなかったため確認中としています。</p>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>でサウナがあるのは全16室のうち特別室22号室（106㎡）だけで、しかもドライではなくスチームサウナです。浴槽は青森ヒバで、お湯は温泉ではなく沸かし湯。温泉そのものは館内の内湯と城崎の外湯巡りで入る宿です。ここを押さえてから予約してください。</p>
<h2>淡路島: 20軒はプールとセットが標準形</h2>
<p>淡路島の20軒は大半が1日1組の一棟貸しで、サウナの相方は水風呂よりもプールです。<a href="../hotel/scene88-awaji.html">SCENE88</a>はプールサイドのバレルサウナが24時間・セルフロウリュ可で、温まったあとはプールへ入るのが公式の想定ルート。<a href="../hotel/j-island-awaji.html">ジェイアイランド</a>も深さ1.1mのプールとヒノキのバレルサウナの組み合わせで、専用の水風呂設備は公式に出ていません。プールで冷ます前提の島と、水風呂で締めたい人では選ぶ軒が変わります。</p>
<p>水風呂まで棟に揃うのは<a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（岩屋温泉の配湯まであり、サウナ→水風呂→温泉の3段）と、<a href="../hotel/yudo-awaji.html">湯導-yudo-</a>（全3棟にバレルサウナと専用水風呂、締めは人工ラドン温泉の露天風呂）です。逆に<a href="../hotel/sasasauna-awaji.html">サササウナ</a>は水風呂がないことを公式が明記していて、地下水シャワーのみ。庭の薪サウナ小屋（最大6名・セルフロウリュ可）で熱だけを楽しむ古民家です。</p>
<p>香りで覚えているのは<a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>で、全4棟にプールと専用サウナがあり、ロウリュのアロマは園内のオリーブです。部屋の中だけのサウナは<a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>で、寝室3室のうちRoom101（76㎡）の中にだけ本格サウナがあります。棟を借りる意味がこの1室に集まる作りです。料金が公式に読める軒では、<a href="../hotel/awana-awaji.html">淡凪 -Awana-</a>が1泊160,000円〜（1棟・2名利用）、<a href="../hotel/boxy-awaji.html">THE BOXY AWAJI</a>が1棟90,000円〜（2〜4名）、<a href="../hotel/glammare-awaji.html">グランマーレ淡路</a>が99,000円〜で、サウナは全5棟のうちモルトドーム1棟だけの薪サウナ「Aurora」です。</p>
<h2>選び方: 島か本土か、水風呂かプールか</h2>
<ul class="check">
<li>電車の旅で駅近が要るなら三宮のBASE LAYER（対象はSAUNA QUEEN ROOMのみ）。温泉とセットなら有馬のnebi。</li>
<li>水風呂で締めたいなら、本土側はBASE LAYERと舞子ビラ、島側はOcean Bridgeと湯導。プールで冷ます設計の軒は、その前提で選ぶこと。</li>
<li>対象が1室・1棟だけの宿が多い県です。予約時は客室名・棟名まで確認してください（三木屋は22号室、グランマーレはモルトドーム、Mon TempsはRoom101）。</li>
<li>大人数の貸切なら定員10名の淡凪や、桟橋のあるLentement、船のような使い方まで含めて島側に選択肢が集まっています。</li>
</ul>
<p>兵庫県内の一覧は<a href="../area/kansai/hyogo.html">兵庫県の宿一覧</a>、関西地方全体は<a href="../area/kansai.html">関西地方の客室サウナ付きホテル一覧</a>へ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">兵庫で客室サウナ付きの宿を選ぶ — 神戸・有馬・姫路・城崎と淡路島20軒</a></h3><p>エリア深掘り。兵庫県内の掲載25軒を本土側5軒と淡路島20軒に分けて比べました。対象が1室だけの宿や、水風呂のない宿も条件そのままに書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/kagawa-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
