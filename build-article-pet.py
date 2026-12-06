#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第23便 単位2: 記事「犬と泊まれる客室サウナ付きの宿」追加 / 単位3: 件数実数化 242->245"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/fujigoko-sauna-rooms.html',encoding='utf-8').read()
KH=src[src.index('<header'):src.index('<main>')].replace('../','../')
KF=src[src.index('</main>')+len('</main>'):]
slug='pet-friendly-sauna-rooms'
title='犬と泊まれる客室サウナ付きの宿｜ペットは「種類・大きさ・頭数」の制限なし、Earthboatの拠点で選ぶ'
desc='ペット同伴可で客室サウナ付きの宿を、公式確認できた範囲でまとめます。Earthboatは公式サイトで全拠点・全室プライベートサウナ付き、ペット同伴可（犬・猫・小動物OK、大きさ・頭数の制限なし）と明記。掲載済みの那須・埼玉川島・上田温泉の3拠点を、サウナの熱源と水の違いで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"url":f"https://saunaoyado.com/articles/{slug}.html","publisher":{"@type":"Organization","name":"サウなお宿 編集部"}},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":title,"item":f"https://saunaoyado.com/articles/{slug}.html"}]},ensure_ascii=False)
head=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
main="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">犬と泊まれる客室サウナ付きの宿</span></nav>
<h1>犬と泊まれる客室サウナ付きの宿</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載内容は2026年12月6日に公式サイトで確認した情報です。</p>
<div class="conclusion">「犬は預けて、人だけサウナへ」が普通でした。でも<strong>Earthboatは公式サイトで、全拠点・全室がプライベートサウナ付きで、ペット同伴可（犬・猫・小動物OK、大きさ・頭数の制限なし）</strong>と明記しています。当サイトで掲載済みの拠点は那須・埼玉川島・上田温泉の3つ。犬と一緒のまま、熱と水の時間を持てる宿は、この3拠点がまず候補になります。</div>
<h2>まず確認したいのは「頭数と大きさ」の制限</h2>
<p>ペット可の宿でも、小型犬1頭まで、という条件が大半です。Earthboatの公式表記が効くのはここで、多頭飼いでも大型犬でも、条件の時点で弾かれません。川島にはプライベートドッグランと共有ドッグラン、那須にもドッグランがあります。サウナに入っているあいだ犬を車に残す必要がないのが、一棟・一組ごとの独立した造りと合っています。</p>
<h2>3拠点は、熱源と水で選ぶ</h2>
<p><a href="../hotel/earthboat-nasu.html">Earthboat Nasu</a>（栃木・那須）は薪ストーブのフィンランド式サウナが全19棟に付く拠点。火を熾すところから始まる滞在で、温泉とドッグランもあります。犬と那須の自然の中で薪の熱、という組み合わせはこの拠点だけです。</p>
<p><a href="../hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a>（埼玉・川島町）は電気式サウナで、火の世話がいりません。水風呂は温水にもなる仕様で、鳥羽井沼の水辺にプライベートドッグラン付き。都心から約1時間と最も近く、犬連れの初回に向きます。</p>
<p><a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>（長野・上田）は標高約1,000mのからまつ林に立つ拠点で、薪サウナ（セルフロウリュ可）に、十福の湯と同じ源泉の露天風呂が付きます。その露天風呂は水風呂としても使える二役です。定員は3名と小さめなので、人数が合う組で選んでください。</p>
<h2>ほかの掲載施設は「施設ごとに確認」が前提</h2>
<p>当サイトの掲載245軒のうち、ペット同伴の可否を公式に確認できているのは現状このEarthboat系が中心です。確認できていない施設に「犬OK」とは書けません。気になる一棟貸しがあれば、予約前に施設へ同伴条件（頭数・大きさ・館内の移動範囲）を直接確認してください。確認が取れた施設は、この記事へ順次足していきます。</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../articles/private-villa-sauna-guide.html">一棟貸しヴィラのサウナの選び方</a></li>
<li><a href="../articles/booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a></li>
<li><a href="../area/kanto.html">関東の客室サウナ付きホテル一覧</a></li>
<li><a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a></li>
</ul>
</main>
"""
with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(head+KH+main+KF)
print('wrote article')
# sitemap
sm=open(BASE+'sitemap.xml',encoding='utf-8').read(); assert slug not in sm
sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{slug}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
# index: article card/link - insert into articles section if anchor exists
idx=open(BASE+'index.html',encoding='utf-8').read()
anchor='articles/booking-checklist-sauna-room.html'
if anchor in idx and slug not in idx:
    i=idx.index(anchor); cs=idx.rindex('<div class="card">',0,i) if '<div class="card">' in idx[:i] else -1
    if cs>=0:
        card='<div class="card"><span class="badge">読みもの</span><h3><a href="articles/pet-friendly-sauna-rooms.html">犬と泊まれる客室サウナ付きの宿</a></h3><p>ペットは種類・大きさ・頭数の制限なし。Earthboatの那須・川島・上田を熱源と水で比べます。</p></div>\n'
        idx=idx[:cs]+card+idx[cs:]
        print('index article card added')
# counts 242->245 / 241->244
idx=idx.replace('全国242軒（個別ページ241軒＋補欠掲載1軒）','全国245軒（個別ページ244軒＋補欠掲載1軒）')
idx=idx.replace('全241軒（＋補欠掲載1軒）','全244軒（＋補欠掲載1軒）')
idx=idx.replace('agodaリンクは241軒中43軒','agodaリンクは244軒中43軒')
idx=idx.replace('<span class="badge">42軒</span><h3><a href="area/kanto.html">','<span class="badge">43軒</span><h3><a href="area/kanto.html">')
idx=idx.replace('<span class="badge">43軒</span><h3><a href="area/chubu.html">','<span class="badge">45軒</span><h3><a href="area/chubu.html">')
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index counts updated')
# area pages counts
for f,old,new in [('area/chubu.html','43軒','45軒'),('area/kanto.html','42軒','43軒')]:
    p=BASE+f; s=open(p,encoding='utf-8').read()
    if old in s: s=s.replace(old,new,1); open(p,'w',encoding='utf-8').write(s); print(f,'count',old,'->',new)
# fujigoko article: add GO + count 5->6 in title/desc only where total
p=BASE+'articles/fujigoko-sauna-rooms.html'; s=open(p,encoding='utf-8').read()
if 'fuji-villa-go' not in s:
    anchor='</main>'
    add='<h2>大石に、バレルサウナの1日1組が増えた</h2>\n<p>2026年10月24日、河口湖町大石に<a href="../hotel/fuji-villa-go.html">Fuji Private Villa 郷-GO-</a>が開業しました。エストニア産のバレルサウナはパノラマガラス越しに富士山を望み、水風呂も屋外にあります。河口湖の掲載はこれで、大石の田園側にも1軒立つ形になりました。</p>\n'
    s=s.replace(anchor, add+anchor,1)
    s=s.replace('湖ごとに違う5軒','湖ごとに違う6軒').replace('掲載は5軒','掲載は6軒')
    open(p,'w',encoding='utf-8').write(s); print('fujigoko updated')
print('done')
