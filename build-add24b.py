#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第24便B: Earthboat全11拠点記事 + 件数実数化(245->253)"""
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
src=open(BASE+'articles/pet-friendly-sauna-rooms.html',encoding='utf-8').read()
KH=src[src.index('<header'):src.index('<main>')]
KF=src[src.index('</main>')+len('</main>'):]
TITLE='Earthboat全11拠点の選び方｜薪か電気か、温泉か湖か、ゲレンデか'
DESC='プライベートサウナ付きアウトドアホテルEarthboatの全11拠点（那須・埼玉川島・上田温泉・戸隠・黒姫・白馬・白樺湖・野尻湖・北軽井沢・みなかみ藤原・みなかみ宝台樹）を、公式サイトで確認できた熱源・水風呂・立地の違いで比べます。全拠点ペット同伴可（大きさ・頭数の制限なし、みなかみ2拠点の冬期のみ条件あり）。'
SLUG='earthboat-all-locations-guide'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":TITLE,"description":DESC,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"}},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":TITLE,"item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
ROWS=[
 ('earthboat-nasu.html','Earthboat Nasu（栃木・那須）','薪ストーブ','温泉＋水風呂','温泉とドッグラン。Earthboatの先行拠点'),
 ('earthboat-saitama-kawajima.html','Earthboat Saitama Kawajima（埼玉・川島町）','電気式','水風呂（温水可）','都心から約1時間。鳥羽井沼のほとり'),
 ('earthboat-ueda-onsen.html','Earthboat Ueda Onsen（長野・上田）','薪ストーブ','温泉露天風呂（水風呂利用可）','標高約1,000m。十福の湯と同じ源泉'),
 ('earthboat-togakushi.html','Earthboat Togakushi（長野・戸隠）','薪ストーブ','水風呂','スキー場内。チェックイン14:00'),
 ('earthboat-kurohime.html','Earthboat Village Kurohime（長野・黒姫）','薪ストーブ','水風呂（一部温水可）','計10台の村型。2棟セットで最大6名'),
 ('earthboat-hakuba.html','Earthboat Hakuba（長野・白馬）','薪ストーブ','水風呂・巨大樽水風呂','ロウリュバーがある拠点'),
 ('earthboat-shirakabako.html','Earthboat Shirakabako（長野・白樺湖）','薪ストーブ','水風呂（温水可）','壁一面の窓から白樺湖'),
 ('earthboat-nojiriko.html','Earthboat Nojiriko（長野・野尻湖）','薪ストーブ','水風呂','LAMP野尻湖の敷地内。レストラン併設'),
 ('earthboat-kitakaruizawa.html','Earthboat Kitakaruizawa（群馬・北軽井沢）','薪／電気（客室による）','水風呂','4つの客室スタイル。熱源で選べる'),
 ('earthboat-minakami-fujiwara.html','Earthboat Minakami Fujiwara（群馬・みなかみ藤原）','薪ストーブ','水風呂・温泉露天風呂','ゲレンデ中腹の客室'),
 ('earthboat-minakami-hodaigi.html','Earthboat Minakami Hodaigi（群馬・みなかみ宝台樹）','薪ストーブ','水風呂','標高1,000m超のゲレンデ'),
]
rows_html=''.join(f'<tr><td><a href="../hotel/{u}">{n}</a></td><td>{h}</td><td>{w}</td><td>{f}</td></tr>' for u,n,h,w,f in ROWS)
MAIN=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">Earthboat全11拠点の選び方</span></nav>
<h1>Earthboat全11拠点の選び方｜薪か電気か、温泉か湖か、ゲレンデか</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。／ {DATE}、公式サイト earthboat.jp の拠点ページで確認</p>
<div class="conclusion">Earthboatは「全拠点・全室プライベートサウナ付き」が公式の約束で、違いは熱源と水と立地にあります。<strong>薪ストーブが9拠点、電気式は埼玉川島と北軽井沢の一部客室。</strong>温泉が絡むのは那須・上田・みなかみ藤原（と北軽井沢の一部客室）で、ゲレンデの中にあるのは戸隠・みなかみ2拠点です。行き先ではなく「どんな熱と水の夜にしたいか」から選ぶと、11拠点は自然に2〜3件へ絞れます。</div>
<h2>全11拠点を並べる</h2>
<div class="table-wrap"><table class="compare">
<tr><th>拠点</th><th>熱源</th><th>水</th><th>ひとこと</th></tr>
{rows_html}</table></div>
<h2>温泉で選ぶなら</h2>
<p>サウナのあとに温泉まで一組分で完結するのは、<a href="../hotel/earthboat-nasu.html">那須</a>と<a href="../hotel/earthboat-ueda-onsen.html">上田</a>です。上田の露天風呂は十福の湯と同じ源泉で、水風呂としても使える二役。<a href="../hotel/earthboat-minakami-fujiwara.html">みなかみ藤原</a>は水風呂と温泉露天風呂の両方が設備にあり、<a href="../hotel/earthboat-kitakaruizawa.html">北軽井沢</a>は一部客室の露天風呂が温泉です（対象客室は予約時に確認を）。</p>
<h2>水の大きさで選ぶなら</h2>
<p><a href="../hotel/earthboat-hakuba.html">白馬</a>には「巨大樽水風呂」とロウリュバーが公式の施設・サービスとして並びます。水風呂が温水にもなるのは<a href="../hotel/earthboat-saitama-kawajima.html">埼玉川島</a>・<a href="../hotel/earthboat-shirakabako.html">白樺湖</a>と、<a href="../hotel/earthboat-kurohime.html">黒姫</a>の一部客室。冷たさが苦手な同行者がいる組は、この3拠点から見るのが順序です。</p>
<h2>ゲレンデで選ぶなら</h2>
<p>スキー場の中にあるのは<a href="../hotel/earthboat-togakushi.html">戸隠</a>、<a href="../hotel/earthboat-minakami-fujiwara.html">みなかみ藤原</a>、<a href="../hotel/earthboat-minakami-hodaigi.html">みなかみ宝台樹</a>の3拠点。戸隠はチェックイン14:00で初日の午後から入れるのが効きます。宝台樹は標高1,000m超、藤原はゲレンデ中腹＋温泉。なお、みなかみ2拠点は冬期（12月〜3月末）のペット同伴がリフト移動のため小型犬・猫のみと公式に明記されています。他拠点は種類・大きさ・頭数の制限なしです。</p>
<h2>人数と食で選ぶなら</h2>
<p>グループなら<a href="../hotel/earthboat-kurohime.html">黒姫</a>一択に近いです。計10台の村型で、2棟セットプラン（最大6名）があります。食を外したくないなら<a href="../hotel/earthboat-nojiriko.html">野尻湖</a>。LAMP野尻湖のレストランが敷地内にあり、チェックアウトも11:00と遅めです。犬連れの条件から選びたい人は<a href="pet-friendly-sauna-rooms.html">犬と泊まれる客室サウナ付きの宿</a>もどうぞ。</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a></li>
<li><a href="../area/kanto.html">関東の客室サウナ付きホテル一覧</a></li>
<li>公式サイト: https://earthboat.jp/（Earthboat）</li>
</ul>
</main>
"""
html=HEAD+KH+MAIN+KF
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article')
sm=open(BASE+'sitemap.xml',encoding='utf-8').read(); assert SLUG not in sm
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
# index: article card + counts
idx=open(BASE+'index.html',encoding='utf-8').read()
card='<div class="card"><span class="badge">読みもの</span><h3><a href="articles/earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a></h3><p>薪か電気か、温泉か湖か、ゲレンデか。全拠点プライベートサウナ付きの11拠点を、公式確認できた違いだけで比べます。</p></div>'
anchor='articles/pet-friendly-sauna-rooms.html'
ca=idx.index(anchor); cs=idx.rindex('<div class="card">',0,ca)
idx=idx[:cs]+card+'\n'+idx[cs:]
idx=idx.replace('244軒中43軒','252軒中43軒').replace('全国245軒（個別ページ244軒＋補欠掲載1軒）','全国253軒（個別ページ252軒＋補欠掲載1軒）')
idx=idx.replace('<span class="en-num">245<small>軒</small></span>','<span class="en-num">253<small>軒</small></span>').replace('<p>掲載は245軒。','<p>掲載は253軒。')
idx=idx.replace('全244軒（＋補欠掲載1軒）','全252軒（＋補欠掲載1軒）')
idx=idx.replace('<span class="badge">43軒</span><h3><a href="area/kanto.html">','<span class="badge">46軒</span><h3><a href="area/kanto.html">')
idx=idx.replace('<span class="badge">45軒</span><h3><a href="area/chubu.html">','<span class="badge">50軒</span><h3><a href="area/chubu.html">')
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index counts updated; 245 remains:', idx.count('245'), '244 remains:', idx.count('244'))
# pet article count
p=BASE+'articles/pet-friendly-sauna-rooms.html'; s=open(p,encoding='utf-8').read()
s=s.replace('掲載245軒のうち','掲載253軒のうち')
open(p,'w',encoding='utf-8').write(s)
print('pet article count updated')
