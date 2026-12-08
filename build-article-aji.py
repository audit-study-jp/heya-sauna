#!/usr/bin/env python3
import json, re
from pathlib import Path
ROOT=Path(__file__).parent
src=(ROOT/"articles/pool-after-sauna.html").read_text(encoding="utf-8")
header=src[src.index('<header'):src.index('<main>')]
footer=src[src.index('<footer'):src.index('</body>')]
title="庵治で海を見ながら入るサウナ付きヴィラの選び方｜プールで冷ます一棟と、海風で冷ます一棟｜サウなお宿"
desc="香川県高松市庵治町に2025〜26年に開いたサウナ付き一棟ヴィラ2軒、Sunset SPA Resort AJI by SETO CLAS（2026年2月開業・L字プール）とNAGISATO VILLA CLOVER（2025年10月新築・犬可）を、水の持ち方と定員で比べます。どちらも水風呂の明記がない点も含めて書きます。"
ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"庵治で海を見ながら入るサウナ付きヴィラの選び方","url":"https://saunaoyado.com/articles/aji-sauna-villas.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
bc=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"庵治で海を見ながら入るサウナ付きヴィラの選び方","item":"https://saunaoyado.com/articles/aji-sauna-villas.html"}]},ensure_ascii=False)
head=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/aji-sauna-villas.html"><meta property="og:url" content="https://saunaoyado.com/articles/aji-sauna-villas.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld}</script><script type="application/ld+json">{bc}</script></head><body>
'''
body='''<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">庵治で海を見ながら入るサウナ付きヴィラの選び方</span></nav>
<h1>庵治で海を見ながら入るサウナ付きヴィラの選び方</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">高松市庵治町は、源氏ヶ浜の砂浜を前にサウナ付きの一棟ヴィラが2軒並んだ、少し珍しい場所です。2025年10月新築の<strong>NAGISATO VILLA CLOVER</strong>と、2026年2月開業の<strong>Sunset SPA Resort AJI by SETO CLAS</strong>。どちらも海は目の前ですが、サウナのあとの「水」の持ち方が違います。プールで浸かって冷ますか、テラスで海風に当たるか。先にそこを決めると、2軒の選び分けはほぼ終わります。</p>
<h2>まず正直に: 2軒とも「水風呂」の明記はありません</h2>
<p>当サイトが各施設のホスト提供情報を精読した範囲では、2軒とも専用の水風呂は案内されていません。Sunset SPA Resort AJIは屋外プール（L字型・水深約1m・温水ではない）が冷まし先で、NAGISATO VILLA CLOVERはテラスと、徒歩1分の海が前提です。水風呂の温度にこだわる人は、この2軒ではなく、水風呂が明記された宿から選んでください。この記事は「海の前で入るサウナ」を探す人のためのものです。</p>
<h2>Sunset SPA Resort AJI by SETO CLAS — プールで冷ます、夕日の一棟</h2>
<p>2026年2月開業、定員6名・3寝室。サウナは屋外にあり、ホストの案内では適温80〜100℃、水着着用です。出たら隣のL字プールへ。メイン部は約4m×3m、通路部は約5.3m×1.4mと細長く、水深は約1m。泳ぐプールというより、サウナのあとに腰まで浸かる形に読めます。リビングからは瀬戸内海の夕日が見え、砂浜まで徒歩30秒。ジャグジー付きの浴室と薪ストーブもあり、冬は室内側で温まる手もあります。詳細は<a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJIの施設ページ</a>へ。</p>
<h2>NAGISATO VILLA CLOVER — 海を見るサウナと、犬と泊まれる一棟</h2>
<p>2025年10月に新築された一棟で、定員8名・2寝室（クイーン4台＋布団2組）。サウナは2階にあり、海を見ながら入る形です。全室オーシャンビューで、砂浜は徒歩1分。いちばんの違いは犬で、小型・中型犬2頭まで泊まれて、ドッグランまで付いています（ワクチン証明書の事前提出が必要）。サウナのあとはテラスで海風に当たる過ごし方をホストが案内しています。詳細は<a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVERの施設ページ</a>へ。</p>
<h2>選び分けは3点だけ</h2>
<ul class="check"><li>冷まし方: プールに浸かりたいならSunset SPA Resort AJI、海風とテラスで足りるならCLOVER</li><li>人数と寝室: 6名・3寝室がSunset、8名・2寝室がCLOVER。大人数で寝室を分けたいか、広く使いたいかで見ます</li><li>犬: 連れて行くならCLOVER一択です。Sunsetはペット不可です</li></ul>
<p>庵治は高松市街から車で通える距離にあり、イサム・ノグチ庭園美術館まで両軒とも車で約6分です。四国地方全体の形の違いから見たい人は<a href="shikoku-sauna-rooms.html">四国地方で客室・貸切サウナ付きの宿を選ぶ</a>を、プール付きの宿を全国で比べたい人は<a href="pool-after-sauna.html">サウナのあと、そのままプールへ入れる宿</a>もどうぞ。</p>
</main>
'''
(ROOT/"articles/aji-sauna-villas.html").write_text(head+header+body+footer+"</body></html>\n",encoding="utf-8")
print("wrote article")
sm=ROOT/"sitemap.xml"; t=sm.read_text(encoding="utf-8")
loc="https://saunaoyado.com/articles/aji-sauna-villas.html"
if loc not in t:
    t=t.replace("</urlset>", f'<url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>0.8</priority></url>\n</urlset>')
sm.write_text(t,encoding="utf-8"); print("sitemap")

# 四国地方記事 13->15 + 2軒追加
p=ROOT/"articles/shikoku-sauna-rooms.html"; t=p.read_text(encoding="utf-8")
t=t.replace("13軒を県別に、海・蔵・土・舟の形で比べる","15軒を県別に、海・蔵・土・舟の形で比べる")
t=t.replace("掲載13軒を県別に整理","掲載15軒を県別に整理")
t=t.replace("四国地方で客室・貸切サウナ付きの宿を選ぶ — 13軒を県別に比べる","四国地方で客室・貸切サウナ付きの宿を選ぶ — 15軒を県別に比べる")
# 香川の節へ追加: SAND BEIGEへのリンク行を探して近くに挿入
anchor='<a href="../hotel/sand-beige-sanuki.html">'
idx=t.find(anchor)
if idx!=-1 and "sunset-spa-aji" not in t:
    # anchorを含むliの終わり後に追加
    end=t.find("</li>",idx)
    add='\n<li><a href="../hotel/sunset-spa-aji.html">Sunset SPA Resort AJI by SETO CLAS（高松市・庵治）</a> — 2026年2月開業。屋外サウナ（適温80〜100℃）の隣にL字プール（水深約1m・温水ではない）、砂浜まで徒歩30秒の一棟です。</li>\n<li><a href="../hotel/nagisato-villa-clover.html">NAGISATO VILLA CLOVER（高松市・庵治）</a> — 2025年10月新築。2階の海を見るサウナ、全室オーシャンビュー、ドッグラン付きで犬2頭まで泊まれます。</li>'
    t=t[:end+5]+add+t[end+5:]
p.write_text(t,encoding="utf-8"); print("shikoku updated", "sunset-spa-aji" in t)

# 北海道地方・東北地方記事 東北地方16->17, 36->37 + Arkwood追加
p=ROOT/"articles/hokkaido-tohoku-sauna-rooms.html"; t=p.read_text(encoding="utf-8")
t=t.replace("北海道地方20軒・東北地方16軒まで増えた","北海道地方20軒・東北地方17軒まで増えた")
t=t.replace("東北地方は<strong>16軒</strong>","東北地方は<strong>17軒</strong>")
t=t.replace("掲載36軒の公式確認できた事実","掲載37軒の公式確認できた事実")
anchor='<a href="../hotel/sauna-cottage-akiu.html">'
idx=t.find(anchor)
if idx!=-1 and "arkwood-terrace-zao" not in t:
    end=t.find("</li>",idx)
    if end==-1: end=t.find("</p>",idx)
    add='\n<li><a href="../hotel/arkwood-terrace-zao.html">旅の邸宅 アークウッドテラス（蔵王町・遠刈田温泉）</a> — 天然温泉の内風呂と庭のサウナ小屋がある約155㎡の一棟。サウナは専用プランの予約者だけが使えます。</li>'
    t=t[:end+5]+add+t[end+5:] if end!=-1 else t
p.write_text(t,encoding="utf-8"); print("tohoku updated", "arkwood-terrace-zao" in t)
