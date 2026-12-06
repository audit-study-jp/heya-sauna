#!/usr/bin/env python3
from pathlib import Path
ROOT=Path(__file__).parent
src=(ROOT/"articles/shikoku-sauna-rooms.html").read_text(encoding="utf-8")
header=src[src.index('<header'):src.index('<main>')]
footer=src[src.index('<footer'):src.index('</body>')]
title="サウナのあと、そのままプールへ入れる宿｜水風呂の先にプールがある掲載3軒｜サウなお宿"
desc="客室・貸切サウナのあとに、そのままプールへ入れる掲載宿を整理。COCO VILLA沖縄今帰仁（チラー付き水風呂＋プール）、プライベートプールヴィラもとぶ（プールサイドのバレルサウナ）、CELEVI NANJO（屋上プールとサウナ）。水風呂とプールは冷たさが違う点も含めて書きます。"
head=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/pool-after-sauna.html"><meta property="og:url" content="https://saunaoyado.com/articles/pool-after-sauna.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "Article", "headline": "サウナのあと、そのままプールへ入れる宿", "url": "https://saunaoyado.com/articles/pool-after-sauna.html", "author": {{"@type": "Organization", "name": "サウなお宿 編集部"}}, "datePublished": "2026-12-06"}}</script><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{{"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"}}, {{"@type": "ListItem", "position": 2, "name": "サウナのあと、そのままプールへ入れる宿", "item": "https://saunaoyado.com/articles/pool-after-sauna.html"}}]}}</script></head><body>
'''
body='''<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>サウナのあと、そのままプールへ入れる宿</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式情報で確認できた施設だけです（2026年12月6日確認）。</p>
<div class="conclusion">プールは水風呂の代わりにはなりません。水温が違うからです。それでも「熱のあとに広い水へ浮かぶ」過ごし方を目的にするなら、話は別です。掲載中で<strong>サウナとプライベートプールが同じ棟・同じ敷地にあるのは沖縄の3軒</strong>で、そのうち水風呂まで別に備えるのは今帰仁の1軒だけでした。</div>
<h2>COCO VILLA 沖縄今帰仁（今帰仁村）: 水風呂とプールの二段構え</h2>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>は、公式サイトが「サウナでととのったままプールへ、そのまま飛び込める動線にこだわりました」と書く1棟です。サウナはHARVIAの電気ストーブにセルフロウリュ可、水風呂はチラー付きですが1名用。つまり順番は「まず水風呂で締めて、残りはプールで浮かぶ」が自然な組み立てになります。水風呂の水はチェックアウトまでに抜く決まりがあるので、朝サウナは早めに。</p>
<h2>プライベートプールヴィラもとぶ（本部町）: プールサイドにバレル</h2>
<p><a href="../hotel/privatepool-villa-motobu.html">プライベートプールヴィラもとぶ</a>は2棟限定で、バレルサウナがプールサイドに置かれています。こちらは水風呂専用設備ではなくプールが水の受け先です。冷たさで締めたい人には向きませんが、子どもと一緒の日や、泳ぐこと自体が目的の日には、この緩さが合います。本部町には水深110cmのインフィニティ露天風呂を冬に水風呂として使う<a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>もあり、同じ町で「プール派」と「冷水派」に分かれます。</p>
<h2>CELEVI NANJO（南城市）: 屋上にプールとサウナ</h2>
<p><a href="../hotel/celevi-nanjo.html">CELEVI NANJO</a>は屋上にプライベートプールとサウナを置いた形です。地上のプールと違い、屋上は視線の抜けが先に来ます。海側の南城市・知念安座真で、プールの水面と海の水平線が同じ視界に入る立地です。こちらも水の冷たさはプールの常温前提で計画してください。</p>
<h2>選ぶときの線引き</h2>
<ul class="check">
<li>水温で締めたい日は、プールではなくチラーや地下水など「冷やす仕組み」が明記された宿から選んでください。この3軒では COCO VILLA 沖縄今帰仁だけが水風呂＋チラーを備えます。</li>
<li>プール目的の日は、水着と浮き輪の話になります。サウナの温度やロウリュの有無より、プールの広さと動線（サウナから何歩か）で比べる方が外しません。</li>
<li>夜の屋外設備には利用時間のルールがある宿があります（COCO VILLA は21:00〜翌8:00が騒音禁止時間）。ナイトプール前提の日は予約前に確認を。</li>
</ul>
<p>水風呂そのものを比べたい人は<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>へ。沖縄の掲載全体は<a href="../area/okinawa.html">沖縄の客室サウナ付きホテル一覧</a>にあります。</p>
</main>
'''
(ROOT/"articles/pool-after-sauna.html").write_text(head+header+body+footer+"</body></html>\n",encoding="utf-8")
print("wrote article")
