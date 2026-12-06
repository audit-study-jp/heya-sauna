#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""記事追加: 客室サウナ付きの宿、予約前に確認したい7つのこと（選び方系・サイト掲載239軒超の編集知見ベース）"""
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='booking-checklist-sauna-room'
TITLE='客室サウナ付きの宿、予約前に確認したい7つのこと｜対象客室・ロウリュ・水風呂・利用時間で失敗が決まる'
DESC='客室サウナ付きの宿で予約後に気づく行き違いは、だいたい7か所に集まります。対象客室の範囲、サウナの置き場所、ロウリュの可否、水風呂の有無と水温、利用できる時間帯、温まるまでの準備時間、総額の出方。掲載239軒超を公式確認してきた編集部のチェック順です。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"客室サウナ付きの宿、予約前に確認したい7つのこと","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-06"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"客室サウナ付きの宿、予約前に確認したい7つのこと","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
HEAD=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{SLUG}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{SLUG}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
MAIN="""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">読みもの</span></nav>
<h1>客室サウナ付きの宿、予約前に確認したい7つのこと</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載施設の情報は公式サイトで確認できた事実だけです（2026年12月6日確認）。</p>
<div class="conclusion">「サウナ付きの宿を取ったのに、思っていたのと違った」という行き違いは、だいたい同じ7か所で起きます。<strong>対象客室の範囲／サウナの置き場所／ロウリュの可否／水風呂の有無と水温／利用できる時間帯／温まるまでの準備時間／総額の出方</strong>。このサイトで200軒を超える施設を公式確認してきて、行き違いの芽はこの順で潰すのがいちばん速いと分かりました。予約ボタンの前に、7つだけ見てください。</div>
<h2>1. サウナが付くのは「どの部屋か」</h2>
<p>最初に見るのはここです。全室・全棟に付く宿もあれば、特定の客室タイプだけの宿もあります。たとえば熱海の<a href="../hotel/atami-fuga.html">熱海風雅</a>は2室限定のバレルサウナ、城崎の<a href="../hotel/mikiya-kinosaki.html">三木屋</a>は特別室22号室のスチームサウナという具合に、対象がはっきり限られる宿は少なくありません。プラン名や部屋タイプ名にサウナの表記がない予約は、対象外の部屋を取っている可能性があります。このサイトの施設ページでは「対象」の行に範囲を書いているので、予約画面の部屋名と見比べてください。</p>
<h2>2. サウナは「部屋の中」か「敷地の中」か</h2>
<p>同じ「プライベートサウナ」でも、置き場所で滞在の形が変わります。客室の中なら部屋着のまま入れて、夜中に思い立っても動けます。一方、忍野の<a href="../hotel/grandome-oshino.html">グランドーム富士忍野</a>のように敷地内の専用小屋が薪サウナの宿や、淡路の<a href="../hotel/lentement-awaji.html">Lentement</a>のように独立したサウナルームを持つ一棟貸しは、熱の質や空間の広さで客室内の設備を上回ることが多い代わりに、移動と着替えが入ります。どちらが良いではなく、自分が夜に入りたいのか、昼に腰を据えて入りたいのかで選び方が変わります。</p>
<h2>3. ロウリュができるか</h2>
<p>熱の感じ方を決めるのは温度の数字よりロウリュの有無です。セルフロウリュ可の宿は、自分のタイミングで蒸気を足せます。逆にドライサウナのみの宿は、静かに長く入る向きです。公式サイトにロウリュの明記がない宿も多く、このサイトでは確認できない施設は「確認中」と正直に書いています。ロウリュが目的の中心なら、「確認中」の宿は候補から外すか、予約前に施設へ直接聞くのが確実です。詳しくは<a href="loyly-guide.html">ロウリュガイド</a>にまとめています。</p>
<h2>4. 水風呂はあるか、水温はどうか</h2>
<p>専用の水風呂がある宿、浴槽やプールで代用する宿、そもそも水の設備がない宿に分かれます。淡路の<a href="../hotel/scene88-awaji.html">SCENE88</a>は「プールを水風呂代わりに」と公式が案内する代用型、韮崎の<a href="../hotel/ohm-nirasaki.html">ohm nirasaki</a>は「暖かい季節は約15℃、冬は山の水道水そのまま」と水温の季節変化まで公式が書く型です。水温は季節で動くものなので、真冬にしっかり冷たい水を求める人は、チラー（冷却装置）付きかどうかまで見ると行き違いが減ります。<a href="cold-water-bath-guide.html">水風呂ガイド</a>もあわせてどうぞ。</p>
<h2>5. 何時から何時まで入れるか</h2>
<p>24時間使える宿もあれば、時間が区切られている宿もあります。熱海の<a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>はサウナ7:00〜21:00、温泉の露天は16:30〜21:00と設備ごとに時間が違います。チェックインが遅い日程では、実質1回しか入れないこともあるので、「到着時刻＋利用終了時刻」の組み合わせで見てください。朝サウナをしたい人は、開始時刻の確認が特に効きます。</p>
<h2>6. 温まるまで、どれくらいかかるか</h2>
<p>見落としがちなのが準備時間です。ohm nirasakiの公式サイトは「サウナと水風呂は、ご利用いただけるまで最大90分ほどかかります」と明記し、到着後すぐのスイッチ入れを勧めています。薪サウナの宿は火入れの手間がそのまま体験になりますが、夕食をはさむ日程では先に熱を仕込んでおかないと、夜の回が成立しません。到着したらまずサウナの電源と水風呂の給水、が合言葉です。</p>
<h2>7. 総額は「1人」か「1棟・1室」か</h2>
<p>最後はお金です。温泉宿の表示は1人あたり、一棟貸しは1棟あたりが基本で、人数が増えると順位が入れ替わります。別府の開業予定施設のように1人45,350円〜と出る宿と、1棟276,500円〜と出る淡路の<a href="../hotel/villa-mon-temps-awaji.html">Villa Mon Temps AWAJI</a>のような宿を、そのまま並べて比べないでください。このサイトの比較表で価格が「確認中」になっている施設は、公式で対象客室の価格を確認できなかったものです。最終的には予約画面の総額（税・サービス料・入湯税まで）で比べるのが正解で、agodaリンクがある施設はリンク先で総額まで一気に見られます。</p>
<h2>チェックの順番まとめ</h2>
<ul class="check">
<li>部屋: 予約する部屋タイプにサウナが付くか（対象客室の範囲）</li>
<li>場所: 客室内か、敷地内の別棟・小屋か</li>
<li>熱: ロウリュ可否。明記がない宿は「確認中」として扱う</li>
<li>水: 専用水風呂か代用か、水温と季節変化</li>
<li>時間: 利用可能な時間帯と、自分の到着・出発時刻との重なり</li>
<li>準備: 温まるまでの時間。薪・大型設備は先行して仕込む</li>
<li>総額: 1人単価と1棟単価を混ぜない。税・サービス料込みで比べる</li>
</ul>
<p>入り方そのものは<a href="how-to-totonou.html">客室サウナの入り方・ととのい方</a>、貸切型と客室型の違いは<a href="private-sauna-types.html">貸切サウナ付きの宿と客室サウナ付きの宿、どう選ぶか</a>で掘っています。エリアから探す場合はトップの<a href="../index.html">全国の比較表</a>からどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a></h3><p>選び方ガイド。対象客室・ロウリュ・水風呂・利用時間・準備時間・総額——行き違いが起きる7か所を、予約ボタンの前に潰します。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/fujigoko-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'fujigoko card anchor missing'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
