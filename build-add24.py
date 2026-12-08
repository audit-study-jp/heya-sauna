#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第24便: Earthboat残り8拠点"""
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
HEAD="""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
def load_parts(srcfile):
    src=open(BASE+srcfile,encoding='utf-8').read()
    return src[src.index('<header'):src.index('<main>')], src[src.index('</main>')+len('</main>'):]
KH, KF = load_parts('hotel/fav-lux-nagasaki.html')
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
FACILITIES=[
 dict(area='chubu', area_name='中部地方', slug='earthboat-togakushi', name='Earthboat Togakushi（長野・戸隠）',
  title='Earthboat Togakushi｜戸隠スキー場の中、薪サウナと水風呂、山並みを見ながら外気浴',
  desc='長野県長野市戸隠のEarthboat Togakushi。公式サイトで、戸隠高原のスキー場内にある独立客室（定員3名）に、薪ストーブのフィンランド式サウナと水風呂、露天風呂を備えることを確認。チェックイン14:00、ペットは種類・大きさ・頭数の制限なし。',
  addr='長野県長野市戸隠（戸隠高原）',
  spec=[('対象','独立した客室（定員3名）。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）'),('セルフロウリュ','設備にアロマオイルと柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂あり。外気浴はインフィニティチェア。拠点の特徴に露天風呂も挙がる'),('立地','戸隠高原のスキー場内。戸隠神社に程近く、マウンテンビュー'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','長野県長野市戸隠（戸隠高原）。チェックイン14:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Togakushiは、戸隠高原のスキー場の中に立つ<strong>チェックイン14:00のEarthboat</strong>です。他拠点より1時間早い入りは、滑る人にも歩く人にも効きます。薪ストーブのサウナと水風呂の先にあるのは、時間で色を変える山並みです。',
  reasons=[('ゲレンデの中という立地が、そのまま外気浴になる。','拠点の特徴はマウンテンビュー／露天風呂／スキー場内。インフィニティチェアの正面は、施設ではなく山です。'),('薪サウナにアロマオイルと柄杓が付く。','設備一覧に明記。火を育てる滞在に、香りの選択肢まで用意されています。'),('14:00チェックインは戸隠では効く。','戸隠神社の参拝やスキーの初日、午後の早い時間からサウナに入れる拠点は多くありません。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','所在地の番地は公式拠点ページで確認できなかったため地区までで表記しています。価格は公式予約ページで変動するため表示していません。'],
  related=[('earthboat-ueda-onsen.html','Earthboat Ueda Onsen（長野・上田）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）'),('sauna-in-myoko.html','サウナイン妙高高原（新潟・妙高）')],
  extra='Earthboatの長野拠点は水と森で分かれてきましたが、戸隠は「標高とゲレンデ」が軸です。上田の温泉、川島の沼と並べると、同じEarthboatでも外気浴の景色がまったく違うことが分かります。戸隠そばの昼と組み合わせるなら、14:00インは午後の設計がしやすい時間です。',
  official='https://earthboat.jp/togakushi（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-togakushi.html">Earthboat Togakushi</a>（長野・戸隠）</td><td>全室プライベートサウナ（スキー場内）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-togakushi.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">長野・戸隠</span><h3><a href="hotel/earthboat-togakushi.html">Earthboat Togakushi</a></h3><p>戸隠スキー場の中、チェックイン14:00。薪サウナと水風呂、山並みを向く外気浴。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">定員3名</span></div></div>',
  card_anchor='hotel/earthboat-ueda-onsen.html',
  row_anchor='hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a></td>'),
 dict(area='chubu', area_name='中部地方', slug='earthboat-kurohime', name='Earthboat Village Kurohime（長野・黒姫）',
  title='Earthboat Village Kurohime｜ため池を囲む10台の村、2棟セットで最大6名まで',
  desc='長野県上水内郡信濃町黒姫のEarthboat Village Kurohime。公式サイトで、大きなため池を囲む敷地に計10台のEarthboatが設置され、薪ストーブのフィンランド式サウナと水風呂（一部客室は温水利用可）、2棟セットプラン（最大6名）があることを確認。',
  addr='長野県上水内郡信濃町（黒姫）',
  spec=[('対象','独立した客室が計10台（定員3〜6名）。2棟セットプランあり。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）'),('セルフロウリュ','設備にアロマオイルと柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂あり（一部客室は温水利用可）。外気浴はインフィニティチェア'),('立地','大きなため池を囲む広大な敷地。ポンド・レイクビュー／露天風呂が拠点の特徴'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','長野県上水内郡信濃町（黒姫）。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Village Kurohimeは、ため池を囲んで<strong>10台が集まる「村」型のEarthboat</strong>です。1棟で静かに泊まる使い方のほかに、2棟セットで最大6名のグループ利用ができるのが他の拠点と違うところ。薪サウナと水風呂は各棟に付きます。',
  reasons=[('2棟セットプランがあるのは、ここだけの使い方。','家族二世帯や友人同士で、サウナは各棟プライベートのまま、食事や焚き火は一緒に、という組み立てができます。'),('水風呂は一部客室で温水にもなる。','設備表記は「水風呂（一部客室は温水利用可）」。冷たさが苦手な同行者がいる組に向きます。'),('池を囲む配置そのものが景色になる。','ポンド・レイクビューの棟が並び、朝と夕方で池の色が変わります。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','所在地の番地は公式拠点ページで確認できなかったため町までで表記しています。価格は公式予約ページで変動するため表示していません。'],
  related=[('earthboat-togakushi.html','Earthboat Togakushi（長野・戸隠）'),('earthboat-ueda-onsen.html','Earthboat Ueda Onsen（長野・上田）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）')],
  extra='黒姫はEarthboatの中で「集まって泊まる」側の拠点です。野尻湖と同じ信濃町内にあり、湖のLAMP側（野尻湖）と池の村側（黒姫）で、同じ町でも滞在の形が分かれます。グループで信濃町へ行くなら、まずここから検討するのが順序です。',
  official='https://earthboat.jp/kurohime（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-kurohime.html">Earthboat Village Kurohime</a>（長野・黒姫）</td><td>全室プライベートサウナ（計10台・2棟セット可）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂（一部温水可）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-kurohime.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">長野・黒姫</span><h3><a href="hotel/earthboat-kurohime.html">Earthboat Village Kurohime</a></h3><p>ため池を囲む計10台。2棟セットで最大6名まで、薪サウナと水風呂は各棟に。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">最大6名</span></div></div>',
  card_anchor='hotel/earthboat-ueda-onsen.html',
  row_anchor='hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a></td>'),
 dict(area='chubu', area_name='中部地方', slug='earthboat-hakuba', name='Earthboat Hakuba（長野・白馬）',
  title='Earthboat Hakuba｜森の中の薪サウナと巨大樽水風呂、ロウリュバーがある拠点',
  desc='長野県北安曇郡白馬村のEarthboat Hakuba。公式サイトで、森に囲まれた独立客室（定員3名）に薪ストーブのフィンランド式サウナと水風呂を備え、施設・サービスとして巨大樽水風呂とロウリュバーがあることを確認。ペットは種類・大きさ・頭数の制限なし。',
  addr='長野県北安曇郡白馬村',
  spec=[('対象','独立した客室（定員3名）。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）'),('セルフロウリュ','施設・サービスに「ロウリュバー」あり（公式サイト）。客室サウナでの可否の切り分けは確認中'),('水風呂','水風呂あり。施設・サービスに「巨大樽水風呂」も挙がる'),('立地','森に囲まれた静かな場所。室内から森と季節の景色を望む'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','長野県北安曇郡白馬村。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Hakubaは、白馬の森の中に立つ<strong>水風呂に名前が付いたEarthboat</strong>です。拠点の特徴は「巨大水風呂」と「ロウリュバー」。薪サウナの熱の受け先として、樽の水風呂が最初から設計に入っているのが伝わってきます。',
  reasons=[('巨大樽水風呂が公式の売りになっている。','設備の水風呂に加えて、施設・サービス欄にも「巨大樽水風呂」。水の存在感で選ぶなら、白馬はEarthboatの中で頭ひとつ抜けます。'),('ロウリュバーがある。','香りや蒸気を足す仕掛けが拠点側に用意されているのは、掲載拠点ではここだけです（公式表記ベース）。'),('森の静けさが外気浴の条件になる。','公式の紹介は「森に囲まれた静かな場所」。ウインタースポーツの前後にも、滑らない日の滞在にも使えます。')],
  notes=['ロウリュバーの利用条件（客室サウナとの関係・有料無料）は公式ページで確認できなかったため、予約前に施設へ確認してください。','所在地の番地は公式拠点ページで確認できなかったため村までで表記しています。価格は公式予約ページで変動するため表示していません。'],
  related=[('sui-hakuba.html','SUI 白馬（長野・白馬）'),('earthboat-ueda-onsen.html','Earthboat Ueda Onsen（長野・上田）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）')],
  extra='白馬の既掲載SUI白馬はホテル型の客室サウナで、Earthboat Hakubaは森の中の一棟型。同じ白馬でも、滑ったあとの夜の過ごし方が変わります。水風呂の大きさにこだわる人には、まずEarthboat側の樽を見てほしいところです。',
  official='https://earthboat.jp/hakuba（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-hakuba.html">Earthboat Hakuba</a>（長野・白馬）</td><td>全室プライベートサウナ（巨大樽水風呂）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂・巨大樽水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-hakuba.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">長野・白馬</span><h3><a href="hotel/earthboat-hakuba.html">Earthboat Hakuba</a></h3><p>森の中の薪サウナと巨大樽水風呂。ロウリュバーがあるのは掲載拠点でここだけ。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">巨大水風呂</span></div></div>',
  card_anchor='hotel/earthboat-ueda-onsen.html',
  row_anchor='hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a></td>'),
 dict(area='chubu', area_name='中部地方', slug='earthboat-shirakabako', name='Earthboat Shirakabako（長野・白樺湖）',
  title='Earthboat Shirakabako｜壁一面の窓の向こうに白樺湖、薪サウナと温水にもなる水風呂',
  desc='長野県の白樺湖畔のEarthboat Shirakabako。公式サイトで、木立に囲まれた客棟（定員3名）の壁一面の大きな窓から白樺湖を望み、薪ストーブのフィンランド式サウナと水風呂（温水利用可）を備えることを確認。ペットは種類・大きさ・頭数の制限なし。',
  addr='長野県・白樺湖畔',
  spec=[('対象','独立した客室（定員3名）。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）。「自ら薪を焚べる本格的なフィンランド式サウナ」と公式が紹介'),('セルフロウリュ','設備にアロマオイルと柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂（温水利用可）。外気浴はインフィニティチェア'),('立地','木立に囲まれた客棟。壁一面の大きな窓越しに白樺湖を望む。拠点の特徴はポンド・レイクビュー／露天風呂'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','長野県・白樺湖畔。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Shirakabakoは、客棟の<strong>壁一面の窓が白樺湖を向いている</strong>Earthboatです。公式の言葉は「まるで湖に浮かんでいるような感覚」。薪サウナと湖畔のアウトドアリビングが同じ棟に収まり、湖に映る星空までが滞在の内側にあります。',
  reasons=[('窓の設計が湖を見るためにある。','大きな窓越しの湖景は、サウナの外気浴だけでなく、起きて最初に見る景色でもあります。'),('水風呂は温水にもなる。','設備表記は「水風呂（温水利用可）」。標高の高い湖畔で、冷たさの調整ができるのは実用的です。'),('ソファベッドのある客室構成。','ベッドはクイーンベッド／ソファベッド。3名の組み立てが他の拠点と少し違います。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','所在地の番地・市町名は公式拠点ページで確認できなかったため湖畔表記に留めています。価格は公式予約ページで変動するため表示していません。'],
  related=[('earthboat-hakuba.html','Earthboat Hakuba（長野・白馬）'),('earthboat-ueda-onsen.html','Earthboat Ueda Onsen（長野・上田）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）')],
  extra='湖のEarthboatは川島（沼）、黒姫（ため池）、野尻湖と並びますが、白樺湖は「窓から湖」という室内側の設計が軸です。外に出なくても湖が部屋の中にある感覚は、この拠点の紹介文が最初に置いている点でもあります。',
  official='https://earthboat.jp/shirakabako（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-shirakabako.html">Earthboat Shirakabako</a>（長野・白樺湖）</td><td>全室プライベートサウナ（湖畔）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂（温水可）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-shirakabako.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">長野・白樺湖</span><h3><a href="hotel/earthboat-shirakabako.html">Earthboat Shirakabako</a></h3><p>壁一面の窓の向こうに白樺湖。薪サウナと、温水にもなる水風呂。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">レイクビュー</span></div></div>',
  card_anchor='hotel/earthboat-ueda-onsen.html',
  row_anchor='hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a></td>'),
 dict(area='chubu', area_name='中部地方', slug='earthboat-nojiriko', name='Earthboat Nojiriko（長野・野尻湖）',
  title='Earthboat Nojiriko｜LAMP野尻湖の敷地内、レストランとパブリックサウナがある拠点',
  desc='長野県上水内郡信濃町・野尻湖畔のEarthboat Nojiriko。公式サイトで、ゲストハウス「LAMP野尻湖」の敷地内にある独立客室（定員3名）に薪ストーブのフィンランド式サウナと水風呂を備え、レストランとパブリックサウナがあることを確認。チェックアウト11:00。',
  addr='長野県上水内郡信濃町（野尻湖畔・LAMP野尻湖の敷地内）',
  spec=[('対象','独立した客室（定員3名）。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）'),('セルフロウリュ','設備にアロマオイルと柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂あり。外気浴はインフィニティチェア'),('併設','ゲストハウス「LAMP野尻湖」の敷地内。レストランとパブリックサウナあり（公式サイト）'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','長野県上水内郡信濃町（野尻湖畔）。チェックイン15:00／チェックアウト11:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Nojirikoは、野尻湖畔のゲストハウス<strong>LAMP野尻湖の敷地内にあるEarthboat</strong>です。公式の滞在像は「遊んで、サウナに入り、おいしいご飯を食べて、ぐっすり眠る」。レストランがある拠点はEarthboatでは少数派で、食の心配を外せるのが一番の違いです。',
  reasons=[('レストランがあるから、食が滞在に組み込まれている。','自炊が前提の拠点が多い中で、LAMPのレストランで夕食を完結できるのは家族連れに効きます。'),('パブリックサウナも併設。','客室の薪サウナとは別に、施設側のパブリックサウナも拠点の特徴に挙がります。入り比べができる拠点です。'),('チェックアウト11:00はEarthboatでは遅い方。','朝のサウナを慌てずに入れる1時間の差があります。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','所在地の番地は公式拠点ページで確認できなかったため町までで表記しています。価格は公式予約ページで変動するため表示していません。'],
  related=[('earthboat-kurohime.html','Earthboat Village Kurohime（長野・黒姫）'),('earthboat-togakushi.html','Earthboat Togakushi（長野・戸隠）'),('sauna-in-myoko.html','サウナイン妙高高原（新潟・妙高）')],
  extra='野尻湖の向こうには黒姫山と妙高山が見えます。同じ信濃町の黒姫拠点が「池を囲む村」なら、野尻湖は「湖畔のゲストハウスに付いた一棟」。誰かと食卓を囲む夜が欲しいかどうかで、同じ町の2拠点が分かれます。',
  official='https://earthboat.jp/nojiriko（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-nojiriko.html">Earthboat Nojiriko</a>（長野・野尻湖）</td><td>全室プライベートサウナ（レストラン併設）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-nojiriko.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">長野・野尻湖</span><h3><a href="hotel/earthboat-nojiriko.html">Earthboat Nojiriko</a></h3><p>LAMP野尻湖の敷地内。レストランとパブリックサウナがあり、チェックアウトは11:00。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">レストラン</span></div></div>',
  card_anchor='hotel/earthboat-ueda-onsen.html',
  row_anchor='hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a></td>'),
 dict(area='kanto', area_name='関東地方', slug='earthboat-kitakaruizawa', name='Earthboat Kitakaruizawa（群馬・北軽井沢）',
  title='Earthboat Kitakaruizawa｜池を囲む4つの客室スタイル、薪と電気のサウナが選べる',
  desc='群馬県吾妻郡嬬恋村・北軽井沢のEarthboat Kitakaruizawa。公式サイトで、池を囲む敷地に4つの客室スタイル（Hut／Nomad／Nomad Deckほか）があり、Hutは薪サウナ、Nomad系は電気サウナ、水風呂と露天風呂（一部客室は温泉）を備えることを確認。定員2〜4名。',
  addr='群馬県吾妻郡嬬恋村（北軽井沢）',
  spec=[('対象','独立した客室（定員2〜4名）。客室スタイルは4つ。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ。Hutは薪サウナ、Nomad／Nomad Deckは電気サウナ（公式サイトの客室表記）'),('セルフロウリュ','設備に柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂あり。外気浴はインフィニティチェア。露天風呂（一部客室は温泉）も拠点の特徴'),('立地','木々を映す池を囲む敷地。浅間山の火山活動が生んだ石の空間'),('ペット','同伴可。種類・大きさ・頭数の制限なし（公式サイト）'),('所在地・アクセス','群馬県吾妻郡嬬恋村（北軽井沢）。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Kitakaruizawaは、北軽井沢の池を囲む<strong>客室スタイルが4つあるEarthboat</strong>です。薪サウナのHutと、電気サウナのNomad／Nomad Deckが同じ敷地にあり、「火を育てたい夜」と「手軽に熱へ入りたい夜」で部屋を選べます。',
  reasons=[('熱源で部屋を選べるのは、掲載拠点でここだけ。','薪の世話を楽しむHut、スイッチひとつのNomad。同行者や天候で選べる幅があります。'),('露天風呂は一部客室が温泉。','拠点の特徴は「露天風呂（一部客室温泉）」。温泉付きの客室を狙うなら予約時に客室名で選ぶ必要があります。'),('池と石と高地の空気。','公式の紹介は、浅間山の火山活動が生んだ石と、池に映る木々。軽井沢の街並みを抜けた先の、静かな側の滞在です。')],
  notes=['温泉の露天風呂は一部客室のみです。対象客室は予約前に公式サイトで確認してください。ロウリュの可否も明記は確認中です。','所在地の番地は公式拠点ページで確認できなかったため村までで表記しています。価格は公式予約ページで変動するため表示していません。'],
  related=[('coco-villa-kitakaruizawa.html','COCO VILLA 北軽井沢（群馬・北軽井沢）'),('kusatsu-now.html','草津温泉 kusatsu-now（群馬・草津）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）')],
  extra='北軽井沢の既掲載COCO VILLAは一棟型のヴィラで、Earthboatは池を囲む複数棟の村型。同じ北軽井沢で、薪か電気か、という熱源の選び方ができるのはEarthboat側の個性です。',
  official='https://earthboat.jp/kitakaruizawa（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-kitakaruizawa.html">Earthboat Kitakaruizawa</a>（群馬・北軽井沢）</td><td>全室プライベートサウナ（4スタイル）</td><td>薪／電気（客室による）</td><td>確認中</td><td>水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-kitakaruizawa.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">群馬・北軽井沢</span><h3><a href="hotel/earthboat-kitakaruizawa.html">Earthboat Kitakaruizawa</a></h3><p>池を囲む4つの客室スタイル。Hutは薪サウナ、Nomad系は電気サウナ。</p><div class="spec-chips"><span class="spec-chip">薪／電気</span><span class="spec-chip">定員2〜4名</span></div></div>',
  card_anchor='hotel/earthboat-saitama-kawajima.html',
  row_anchor='hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a></td>'),
 dict(area='kanto', area_name='関東地方', slug='earthboat-minakami-fujiwara', name='Earthboat Minakami Fujiwara（群馬・みなかみ藤原）',
  title='Earthboat Minakami Fujiwara｜ゲレンデ中腹の客室、薪サウナと温泉露天風呂',
  desc='群馬県利根郡みなかみ町藤原のEarthboat Minakami Fujiwara。公式サイトで、ゲレンデ中腹にある独立客室（定員3名）に薪ストーブのフィンランド式サウナと水風呂・温泉露天風呂を備えることを確認。冬期のペット同伴はリフト移動のため小型犬・猫のみ（キャリーケースに収まる場合）。',
  addr='群馬県利根郡みなかみ町藤原',
  spec=[('対象','独立した客室（定員3名）。ゲレンデ中腹に位置。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）'),('セルフロウリュ','設備にアロマオイルと柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂・温泉露天風呂あり（公式サイトの設備表記）。外気浴はインフィニティチェア'),('立地','みなかみ町藤原の山岳リゾート地。マウンテンビュー／温泉／スキー場内が拠点の特徴'),('ペット','同伴可。ただし冬期（12月〜3月末）はリフトでの移動が必要なため、キャリーケースに収まる小型犬・猫のみ（公式サイト）'),('所在地・アクセス','群馬県利根郡みなかみ町藤原。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Minakami Fujiwaraは、みなかみ藤原の<strong>ゲレンデ中腹に客室があるEarthboat</strong>です。窓の外は絶景、足元には薪サウナと温泉露天風呂。冬はリフトで客室へ向かう立地そのものが、この拠点の個性です。',
  reasons=[('水風呂と温泉露天風呂の両方が設備にある。','設備表記は「水風呂・温泉露天風呂」。冷たい水と温かい湯を同じプライベートエリアで行き来できます。'),('ゲレンデ中腹という標高が景色を作る。','公式の紹介は「ゲレンデ中腹にある客室から絶景を眺め」。高原を吹き抜ける風が外気浴になります。'),('冬のペット条件が公式に明記されている。','冬期は小型犬・猫のみという条件が最初から読めるので、犬連れでも計画を誤りません。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','冬期（12月〜3月末）のペット同伴条件は公式表記のとおり制限があります。所在地の番地は確認できなかったため町までで表記しています。'],
  related=[('coco-villa-minakami.html','COCO VILLA みなかみ（群馬・みなかみ）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）'),('kusatsu-now.html','草津温泉 kusatsu-now（群馬・草津）')],
  extra='みなかみは藤原と宝台樹の2拠点があり、どちらもスキー場内。藤原は温泉露天風呂が付く側、宝台樹は標高1,000m超の開放感が軸の側です。湯が欲しいかどうかで、同じ町内の2拠点が分かれます。',
  official='https://earthboat.jp/minakami_fujiwara（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-minakami-fujiwara.html">Earthboat Minakami Fujiwara</a>（群馬・みなかみ藤原）</td><td>全室プライベートサウナ（ゲレンデ中腹）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂・温泉露天風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-minakami-fujiwara.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">群馬・みなかみ藤原</span><h3><a href="hotel/earthboat-minakami-fujiwara.html">Earthboat Minakami Fujiwara</a></h3><p>ゲレンデ中腹の客室。薪サウナに水風呂と温泉露天風呂の両方。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">温泉露天</span></div></div>',
  card_anchor='hotel/earthboat-saitama-kawajima.html',
  row_anchor='hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a></td>'),
 dict(area='kanto', area_name='関東地方', slug='earthboat-minakami-hodaigi', name='Earthboat Minakami Hodaigi（群馬・みなかみ宝台樹）',
  title='Earthboat Minakami Hodaigi｜標高1,000m超のゲレンデ、薪サウナと見渡す限りの山並み',
  desc='群馬県利根郡みなかみ町・宝台樹スキー場のEarthboat Minakami Hodaigi。公式サイトで、標高1,000m超のゲレンデにある独立客室（定員3名）に薪ストーブのフィンランド式サウナと水風呂を備えることを確認。冬期のペット同伴はリフト移動のため小型犬・猫のみ。',
  addr='群馬県利根郡みなかみ町（宝台樹スキー場）',
  spec=[('対象','独立した客室（定員3名）。宝台樹スキー場のゲレンデに位置。全室プライベートサウナ付き（公式サイト）'),('サウナ種別','フィンランド式サウナ（薪ストーブ）'),('セルフロウリュ','設備にアロマオイルと柄杓あり。ロウリュ可否の明記は確認中'),('水風呂','水風呂あり。外気浴はインフィニティチェア'),('立地','標高1,000m超。見渡す限りの空と山並みに包まれるゲレンデの立地'),('ペット','同伴可。ただし冬期（12月〜3月末）はリフトでの移動が必要なため、キャリーケースに収まる小型犬・猫のみ（公式サイト）'),('所在地・アクセス','群馬県利根郡みなかみ町（宝台樹スキー場）。チェックイン15:00／チェックアウト10:00'),('公式確認日',DATE+'（公式サイト earthboat.jp の拠点ページで確認）')],
  conclusion='Earthboat Minakami Hodaigiは、宝台樹スキー場の<strong>標高1,000m超のゲレンデに立つEarthboat</strong>です。公式の言葉は「見渡す限りの空と山並み」。薪サウナで温まったあとの外気浴は、ゲレンデの斜面そのものが担います。',
  reasons=[('標高1,000m超という数字が、外気浴の冷たさを決める。','夏でも涼しい高原の空気。都会では得られない開放感、と公式も最初に置いています。'),('藤原との違いは「湯がない代わりの、開けた景色」。','温泉露天風呂のある藤原と並べると、宝台樹は景色と標高で選ぶ拠点だと分かります。'),('冬のペット条件が公式に明記されている。','冬期は小型犬・猫のみ。条件が先に読めることは、犬連れの計画では重要です。')],
  notes=['ロウリュの可否は公式ページで明記を確認できませんでした。必要な人は予約前に確認してください。','冬期（12月〜3月末）のペット同伴条件は公式表記のとおり制限があります。所在地の番地は確認できなかったため町までで表記しています。'],
  related=[('coco-villa-minakami.html','COCO VILLA みなかみ（群馬・みなかみ）'),('earthboat-nasu.html','Earthboat Nasu（栃木・那須）'),('kusatsu-now.html','草津温泉 kusatsu-now（群馬・草津）')],
  extra='みなかみの2拠点はどちらもゲレンデの中ですが、藤原は温泉、宝台樹は標高と眺望。同じEarthboat・同じ町・同じ薪サウナでも、夜に何を楽しむかで選ぶ宿が変わる好例です。',
  official='https://earthboat.jp/minakami_hodaigi（公式サイト）',
  area_row='<tr><td><a href="../hotel/earthboat-minakami-hodaigi.html">Earthboat Minakami Hodaigi</a>（群馬・みなかみ宝台樹）</td><td>全室プライベートサウナ（標高1,000m超）</td><td>薪ストーブ</td><td>確認中</td><td>水風呂</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/earthboat-minakami-hodaigi.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">群馬・みなかみ宝台樹</span><h3><a href="hotel/earthboat-minakami-hodaigi.html">Earthboat Minakami Hodaigi</a></h3><p>標高1,000m超のゲレンデに立つ一棟。薪サウナと、見渡す限りの山並み。</p><div class="spec-chips"><span class="spec-chip">薪サウナ</span><span class="spec-chip">標高1,000m超</span></div></div>',
  card_anchor='hotel/earthboat-saitama-kawajima.html',
  row_anchor='hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a></td>'),
]
for f in FACILITIES:
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area_name']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{f['area']}.html">{f['area_name']}の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{f['conclusion']}</p>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec_html}</table>
<h2>気になるところ</h2>
<ol>
{reasons_html}
</ol>
<h2>注意点</h2>
<ul class="check">{notes_html}</ul>
{CTA}
<h2>同じエリアのサウナ付き客室</h2><ul>{related_html}</ul><h2>スペックから読み解く滞在のポイント</h2>
<p>{f['extra']}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{f['area']}.html">{f['area_name']}の客室サウナ付きホテル一覧</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+KH+main+KF
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)
    # area page
    p=BASE+f"area/{f['area']}.html"; s=open(p,encoding='utf-8').read(); assert slug not in s
    s=s.replace('</table>', f['area_row']+'</table>',1)
    m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
    if m:
        items=m.group(1); pos=items.count('"ListItem"')+1
        new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "{name}", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
        s=s[:m.start(1)]+items+new_item+s[m.end(1):]
    open(p,'w',encoding='utf-8').write(s); print('area updated',f['area'],slug)
    # sitemap
    sm=open(BASE+'sitemap.xml',encoding='utf-8').read(); assert slug not in sm
    sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{slug}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
# index cards + compare rows
idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']; assert slug not in idx, slug
    ca=idx.index(f['card_anchor']); cs=idx.rindex('<div class="card">',0,ca)
    idx=idx[:cs]+f['card']+'\n'+idx[cs:]
    try:
        re_end=idx.index('</tr>', idx.index(f['row_anchor']))+len('</tr>')
        row='<tr><td><a href="hotel/%s.html">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td><td><a href="hotel/%s.html">詳細と予約状況</a></td></tr>' % (slug, f['name'].split('（')[0], f['addr'], f['spec'][1][1][:40], f['spec'][0][1][:30], f['spec'][2][1][:20], f['spec'][3][1][:30], slug)
        idx=idx[:re_end]+'\n'+row+idx[re_end:]
    except ValueError:
        print('compare row anchor missing for',slug)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index updated')
print('done facilities')
