#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 富士五湖で客室サウナ付きの宿を選ぶ（既掲載5軒の事実のみで構成）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='fujigoko-sauna-rooms'
TITLE='富士五湖で客室サウナ付きの宿を選ぶ｜河口湖の全棟型3軒、忍野の薪サウナ、山中湖の全室型——湖ごとに違う5軒'
DESC='富士五湖エリアで客室サウナを確認できた掲載は5軒。河口湖のAWAUMI・Rakuten STAY VILLA 富士河口湖の森・紬 河口湖、忍野のグランドーム富士忍野、山中湖のKANOAを、公式確認できた事実だけで比べます。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"富士五湖で客室サウナ付きの宿を選ぶ — 河口湖3軒・忍野・山中湖の5軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"富士五湖で客室サウナ付きの宿を選ぶ","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>富士五湖で客室サウナ付きの宿を選ぶ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイトで確認できた施設だけです（2026年12月6日確認）。</p>
<div class="conclusion">富士五湖エリアで客室サウナを確認できた掲載は<strong>5軒</strong>です。河口湖に3軒（全16棟のAWAUMI、全室ドライサウナのRakuten STAY VILLA、全5棟の紬）、忍野に薪サウナのグランドーム富士忍野、山中湖に全室型のKANOA。同じ「富士山の見える湖畔」でも、サウナの作りは棟ごとにまったく違います。湖を選ぶ前に、熱の形式で絞るほうが失敗が少ないエリアです。</div>
<h2>河口湖: 全16棟に温泉とロウリュウサウナのAWAUMI</h2>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>は、全16棟すべてに天然温泉風呂とフィンランド式ロウリュウサウナ（天然ヒノキの独立サウナ）が付く構成で、公式サイトは「河口湖エリア初の全棟サウナ＆温泉付き」と明記します。サウナはチェックインからチェックアウトまで24時間使えて、テラスには水風呂用バスタブ。棟数16という規模で全棟に揃えたのは、このエリアではここだけです。人数の多いグループや、棟の空き状況に合わせて日程を組みたい人は、まずここから見るのが順番です。</p>
<h2>河口湖: 全室ドライサウナのRakuten STAY VILLA 富士河口湖の森</h2>
<p><a href="../hotel/rakuten-stay-villa-kawaguchiko-mori.html">Rakuten STAY VILLA 富士河口湖の森</a>は、公式サイトが「各室にドライサウナ、人工温泉の浴室を完備」と案内する全室型です。部屋タイプでサウナの有無が変わらないので、予約のときに「サウナ付きの棟かどうか」を気にしなくて済みます。一方で、ロウリュの可否と水風呂の有無は公式の明記を確認できていません。熱の形式にこだわりがある人は、ドライサウナ前提で選ぶ宿です。</p>
<h2>河口湖: 高台の全5棟、紬 河口湖は温泉露天付き</h2>
<p><a href="../hotel/tsumugi-kawaguchiko.html">天空の温泉ヴィラ紬 河口湖</a>は全5棟にプライベートサウナ（ロウリュ対応）があり、各棟に天然温泉の露天風呂も付きます。「天空」の名のとおり高台の景色が売りで、河口湖の3軒の中では棟数がいちばん少なく、静けさ側の構成です。サウナのあとに温泉の露天へ、という順番が棟の中で組めるのは紬とAWAUMIで、こちらは規模よりも眺めと棟の少なさで選びます。</p>
<h2>忍野: グランドーム富士忍野の薪サウナは「客室の中ではない」</h2>
<p><a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>のサウナは、客室の中ではなくヴィラの敷地内にある専用小屋の薪サウナです（2026年10月導入）。セルフロウリュができ、専用のコールドプランジ（冷水浴）と屋外のクーリングエリアが続きます。電気式の客室サウナとは熱の質が違うので、薪の火入れの手間も含めて楽しみたい人の宿です。この区別は施設ページにも明記しています。</p>
<h2>山中湖: KANOAは全室サウナに水風呂まで</h2>
<p><a href="../hotel/kanoa-yamanakako.html">KANOA THE VILLAS 富士山中湖</a>は、公式サイトが「自然でととのう客室サウナを全室に」と案内する山中湖のヴィラです。温泉スペースには水風呂もあり、熱と水の両方が揃います。公式の価格レンジは50,000〜200,000円と幅が広く、棟と人数で大きく変わるため、総額は予約画面での確認が前提です。湖の東側・山中湖を拠点にするなら、五湖の掲載ではこの1軒が中心になります。</p>
<h2>選び方: 湖より先に「熱の形式」で絞る</h2>
<ul class="check">
<li>ロウリュでしっかり蒸されたい人は、ロウリュ可が公式確認できているAWAUMI、紬、グランドーム富士忍野の3軒から。</li>
<li>薪サウナの火そのものを楽しみたい人はグランドーム富士忍野。ただしサウナは客室の外の専用小屋です。</li>
<li>水風呂まで設備で揃えたい人は、テラスに水風呂用バスタブのあるAWAUMI、コールドプランジのあるグランドーム、水風呂のあるKANOA。</li>
<li>部屋タイプ選びで迷いたくない人は、全室・全棟が対象のAWAUMI、Rakuten STAY VILLA、紬、KANOA。限定タイプの取り違えが起きません。</li>
<li>価格は棟と人数で大きく動くエリアです。この記事では価格帯を断定せず、各施設ページと予約画面で確認する形にしています。</li>
</ul>
<p>山梨・静岡側の一覧は<a href="../area/chubu.html">中部の客室サウナ付きホテル一覧</a>へ。富士山麓の南側・熱海方面は<a href="atami-sauna-rooms.html">熱海の記事</a>、箱根側は<a href="hakone-yugawara-sauna-rooms.html">箱根・湯河原の記事</a>で掘っています。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">富士五湖で客室サウナ付きの宿を選ぶ — 河口湖3軒・忍野・山中湖の5軒</a></h3><p>エリア深掘り。河口湖の全棟型3軒と忍野の薪サウナ、山中湖の全室型を、熱の形式で比べました。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/atami-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'atami card anchor missing'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
