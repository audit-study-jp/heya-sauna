#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='late-checkout-sauna-rooms'
TITLE='チェックアウト11時以降のサウナ付きの宿13軒｜朝にもう一回入れる'
DESC='チェックアウトが11時以降と確認できたサウナ付きの宿13軒を紹介。12時まで使える雅叙園東京・MAI SAKURA MIYABI.・サウナイン2軒、11時の河口湖・野尻湖・淡路・熱海・ニセコ・庵治ほか。朝の最後の一巡を急がず済ませられる宿だけを集め、館内型と時間枠型の2軒は分けて書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"チェックアウト11時以降のサウナ付きの宿13軒 — 朝にもう一回入れる","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"チェックアウト11時以降のサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
MAIN="""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ チェックアウト11時以降のサウナ付きの宿</p>
<h1>チェックアウト11時以降のサウナ付きの宿13軒 — 朝にもう一回入れる</h1>
<p class="meta">掲載は、チェックアウト時刻が11:00以降と施設ページで確認できた13軒だけです（2026年12月8日時点）。10時台の宿は入れていません。時刻の出どころが公式以外（一休.comの施設情報）の宿は、その都度明記してある。</p>
<p class="lead">客室にサウナがある宿の朝は、10時チェックアウトだと意外と忙しい。起きて、熱に入って、水で冷まして、乾かして、荷物をまとめる。11時まであれば、その一巡を時計を見ずに済ませられる。この記事は時刻で切った。12時組が4軒、11時組が9軒になる。</p>
<h2>🕛 12時まで使える4軒</h2>
<p><a href="../hotel/gajoen-tokyo-lxr.html">雅叙園東京 LXR</a>（東京・目黒）はチェックアウト12時。2026年12月に開いたリニューアル11室は全室プライベートサウナ付きで、客室内の水風呂は公式の明記が確認できていない。朝はサウナとジェットバスで体を起こして、目黒川沿いを歩いてから出る、という使い方が似合う。</p>
<p><a href="../hotel/hotel-mai-sakura-miyabi.html">HOTEL MAI SAKURA MIYABI.</a>（奈良・JR奈良駅徒歩5分）はチェックアウト〜12:00の公式表示。サウナスイートにはロウリュできる客室サウナと水風呂がある。駅近の街ホテルでこの退出時刻は珍しく、朝の熱のあとに奈良の朝食へ出ても余裕が残る。</p>
<p>東京の<a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>と<a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>は、どちらも12:00チェックアウトのサウナイン系列。北参道はHARVIAのストーブと約15℃の水風呂、奥多摩は100℃超の薪ストーブと湧水の水風呂（水深80cm）で、同じ退出時刻でも熱の性格は正反対だ。都心で朝を延ばすか、山で延ばすかの二択になる。</p>
<h2>🕚 11時組——棟・ヴィラの9軒から</h2>
<p><a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>（山梨・河口湖大石、定員7名）はエストニア産の屋外バレルサウナから富士山を望む一棟で、11:00は運営発表の表示。朝の富士山は雲が少ない日が多い。熱のあとは屋外の水風呂とジェットバスで、山を見ながら冷ます順番が組める。</p>
<p><a href="../hotel/earthboat-nojiriko.html">Earthboat Nojiriko</a>（長野・野尻湖畔、定員3名）は薪ストーブのフィンランド式。薪は朝に火を入れ直す手間があるからこそ、11時という1時間が効いてくる。湖畔のインフィニティチェアで冷ましてから片付けに入れる。</p>
<p>淡路島には11時組が3軒並ぶ。<a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（洲本市厚浜、時刻は一休.comの施設情報）はヴィラ全4ルームに専用サウナがあり、料金は105,875円〜／棟を確認済み。<a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（淡路市、1日1組）はヒノキのサウナ室にHARVIAのヒーターで、冷まし先はプールとデッキだ。<a href="../hotel/lentement-awaji.html">Lentement</a>（洲本市由良）は母屋と別棟の独立型サウナルームが売りで、延長は1時間5,000円と料金まで出ている（一休.com）。<a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>（淡路市楠本）を入れると島内は4軒になる。こちらは寝室3室のうちRoom101の中だけにサウナがある棟で、料金は150,000円〜／棟。部屋の取り違えだけは避けてほしい。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海、定員8名）はサウナメーカー直営の一棟貸しで、ヒノキのサウナ室はHUUMのストーブで85〜90℃、隣に陶器の水風呂がある。熱海駅から徒歩約10分の立地で11時に出れば、昼の熱海にそのまま出られる。料金は40,000円〜を確認済みだ。</p>
<p><a href="../hotel/sanu-niseko-1st.html">SANU 2nd Home ニセコ1st</a>（北海道・ニセコ、定員6名）は全室サウナ付きの別荘型で、天窓付きの風呂が公式発表にある。水風呂と熱源は公式発表で確認できていないので、朝の組み立ては風呂まで含めて考える宿になる。<a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI</a>（香川・庵治、砂浜まで徒歩30秒〜1分）は屋外サウナ80〜100℃（ホスト案内・水着着用）で、冷まし先は専用水風呂ではなく屋外プール。無人運営のため荷物の預かりはできない点も、11時組の条件として先に書いておく。</p>
<h2>分けて書く2軒——館内型と時間枠型</h2>
<p><a href="../hotel/sakura-garden-hotel-osaka.html">SAKURA GARDEN HOTEL</a>（大阪・桜ノ宮）はチェックアウト11:00（公式の基本情報）だが、サウナは客室ではなく館内別室のプライベートサウナになる。<a href="../hotel/ume-yamazoe.html">ume, yamazoe</a>（奈良・山添村）は11時チェックアウトの前に、7:00〜8:45か9:00〜10:45のサウナ時間枠を選ぶ形だ。どちらも「部屋で朝もう一回」とは形が違うので、本編13軒には数えていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>チェックアウト時刻はプランや曜日で変わることがあります。13軒の時刻は各施設ページの確認時点の表示で、予約画面の条件が最終です。</li>
<li>朝にサウナを使う前提なら、利用可能時間の上限も一緒に見てください。退出時刻が遅くても、サウナ自体の利用時間が別に決まっている宿があります。</li>
<li>薪ストーブの宿（野尻湖）は朝の火入れに時間がかかります。逆算して起きる時刻を決めるのが、この特集いちばんの実務です。</li>
<li>時刻の出どころが一休.comの施設情報の宿（厚浜・Lentement）は、公式の最新案内で変わっていないか予約前に確かめてください。</li>
<li>遅めの退出とあわせて、<a href="anytime-sauna-rooms.html">24時間使える客室サウナの宿</a>や<a href="one-group-per-day-sauna-rooms.html">1日1組の宿</a>も見比べると、朝の使い方が決めやすくなります。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">チェックアウト11時以降のサウナ付きの宿13軒 — 朝にもう一回入れる</a></h3><p>テーマ特集。チェックアウトが11時以降と確認できた13軒だけを集めました。12時まで使える雅叙園東京・MAI SAKURA MIYABI.・サウナイン2軒、11時の河口湖・野尻湖・淡路4軒・熱海・ニセコ・庵治。館内型と時間枠型の2軒は分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/solo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=s.replace('特集（59本）','特集（60本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
