#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='sea-view-sauna-rooms'
TITLE='海が見えるサウナ付きの宿｜波の音と一緒に冷ます19軒'
DESC='サウナ室や客室、外気浴の席から海が見える宿を、サウなお宿の掲載から19軒集めました。海を見るプライベートサウナ、オホーツク海と流氷を望むテラス、明石海峡大橋を正面に見るバレルサウナまで、公式確認できた眺望の事実だけで紹介します。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"海が見えるサウナ付きの宿 — 波の音と一緒に冷ます19軒","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-07"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"海が見えるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
def fac(slug, name, text):
    return f'<p><a href="../hotel/{slug}.html">{name}</a> — {text}</p>\n'
MAIN="""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 海が見えるサウナ付きの宿</p>
<h1>海が見えるサウナ付きの宿</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は公式サイト等で確認できた施設だけです（2026年12月7日確認）。</p>
<p class="lead">夕方に着いて荷物を置き、まずサウナに火を入れる。熱くなったら扉を開けて、そのままテラスへ出る。目の前は海で、波の音を聞きながら体が冷めていく——客室にサウナがある宿では、この「冷まし方」に海が入る宿があります。サウなお宿の掲載から、海が見える位置にサウナや外気浴の席がある19軒を集めました。海が見える場所が宿ごとに違うので、見出しはすべて「どこから海が見えるか」で統一し、サウナ室・客室から見える宿と、外気浴・テラスから見える宿に分けて並べています。</p>
<h2>どこから海が見えるか①: サウナ室・客室から</h2>
""" \
+ fac('nagisato-villa-clover','NAGISATO VILLA CLOVER（香川・高松市庵治）','砂浜の目の前に立つ一棟で、サウナは2階の寝室の並びにあり、窓の先は瀬戸内海です。専用の水風呂はなく、熱くなったらテラスに出て海風で冷ます組み立て。朝はリビングも寝室も同じ海から始まります。') \
+ fac('indigo-geo-house','INDIGO GEO HOUSE #DS1（鳥取・岩美町）','浦富海岸の目の前の一棟貸しで、運営者の公式予約ページが「オーシャンビューのプライベートサウナ」を見出しに掲げています。海の近さがそのままサウナの景色になる一軒です。') \
+ fac('ishinoya-atami','ISHINOYA 熱海（静岡・熱海）','サウナが付くのは24・25階の「サウナ・温泉付ジュニアスイート」（63㎡・オーシャンビュー）。定員2名・90℃の客室サウナと水風呂、客室温泉が高層階の眺めと一緒の部屋に揃います。') \
+ fac('kanohotel-soga','かのほてる＆CABIN 千葉蘇我（千葉・蘇我）','サウナ付宿泊客室は15室あり、全室オーシャンビューでプライベートサウナと水風呂を完備と公式に明記されています。海側の客室だけで15室という規模は、都市近郊では珍しい部類です。') \
+ fac('sand-beige-sanuki','SAND BEIGE（香川・さぬき市）','目の前の瀬戸内海に浮かぶ漁船をリノベーションした舟形サウナが本体です。横には海を眺めるパノラマビューデッキがあり、ヴィラから海まで3秒。大串半島の砂浜が水の受け先になります。') \
+ fac('villa-mon-temps-awaji','Villa Mon Temps AWAJI（兵庫・淡路市）','サウナがあるのは寝室3室のうちRoom101だけ。その部屋には海が見えるジェットバスも付いています。棟を借りる意味がこの1室に集まる、海辺の1日1組の一棟貸しです。') \
+ """<h2>どこから海が見えるか②: 外気浴・テラスから</h2>
""" \
+ fac('kitakobushi-shiretoko','北こぶし知床 ホテル＆リゾート（北海道・斜里町ウトロ）','テラスの「ととのいスペース」からはオホーツク海が見え、冬は流氷の季節です。熱のあとに流氷の海風で冷ます外気浴は、この土地でしか成立しません。') \
+ fac('merivas-motobu','MERIVAS MOTOBU（沖縄・本部町）','1日1組のサウナ専業ヴィラ。HARVIAのストーブとチラー付き水風呂で体を冷ましたあとは、3階のととのいテラスへ。北北東向きのオーシャンビューが公式に案内されています。') \
+ fac('ocean-bridge-awaji','Ocean Bridge Awaji（兵庫・淡路市岩屋）','明石海峡大橋を正面に見る1棟貸し。国産ヒノキのバレルサウナは橋を望む位置にあり、水風呂のあとはジャグジー付きプール、風呂には岩屋温泉の配湯まであります。橋の灯りが点く時間までが一続きの流れです。') \
+ fac('hotel-anaga-totonou','HOTEL ANAGA「TOTONOUスイート ～澄～」（兵庫・南あわじ市）','対象はホテル唯一のサウナ付きスイート125号室だけ。電気式サウナは滞在中いつでも使え、外気浴は海を望むバルコニーで。鳴門海峡を望む立地です。') \
+ fac('marine-base-awaji','MARINE BASE AWAJI（兵庫・淡路市）','海岸の目の前に建つ1棟だけの貸しヴィラ。中庭にバレルサウナがあり、広いバルコニーからは瀬戸内海を一望できます。水風呂の案内は公式になく、冷まし方は海と外気浴が中心です。') \
+ fac('sunset-spa-aji','Sunset SPA Resort AJI（香川・高松市庵治）','砂浜まで歩いて30秒。夕方、リビングの窓いっぱいに瀬戸内海の夕日が入る時間に着いて、屋外サウナ（80〜100℃）へ。出たら隣のL字プールに腰まで浸かり、波の音を聞きながら冷まします。プールは温水ではない、とホスト自身が明記しています。') \
+ fac('glammare-awaji','グランマーレ淡路（兵庫・淡路市）','目の前が瀬戸内海の敷地に5棟。薪サウナ「Aurora」があるのはモルトドーム限定で、棟専用デッキとプライベートガーデンで外気浴ができます。利用時間の制限がないので、海が暗くなる時間にもう一度火を入れられます。') \
+ fac('cova-kakuda','COVA KAKUDA（三重・志摩）','外気浴は、海に面したウッドデッキ「HAMAAGE」と17㎡のテラス「MIHARASHI」の2か所。名前のとおり、浜へ揚がる側と見晴らす側で冷まし方が選べます。') \
+ fac('bayfront-villa-tamate','BAYFRONT VILLA TAMATE（岡山・玉野市）','外気浴は海辺のととのいチェアで、と公式に案内されています。海のそばに椅子が置いてあるかどうかは小さな差ですが、熱の直後の数分はその椅子で決まります。') \
+ fac('j-island-awaji','プライベートヴィラAWAJI ジェイアイランド（兵庫・淡路市岩屋）','明石海峡大橋と瀬戸内海を望む岩屋の高台に、深さ1.1mの屋外プールと国産ヒノキのバレルサウナ。水風呂の専用設備は公式に出ていないため、サウナのあとはプールへ、という流れの宿です。') \
+ fac('sakura-moana','桜楽 Moana（青森・深浦町）','日本海を望む1日1組の貸切宿で、サウナは宿の蔵の中。浴室は蔵サウナから直接アクセスできるよう1階にあります。海の荒い季節ほど、蔵の静けさとの対比が出ます。') \
+ fac('yutoriba-atami','YUTORIBASTAY ATAMI（静岡・熱海）','サウナメーカー直営の一棟貸しで、外気浴は海を望む敷地内で。熱海温泉を引いた露天風呂も貸切で使えます。駅から徒歩10分でこの眺めに届く立地です。') \
+ """<h2>海辺のテントサウナは別予約の1軒</h2>
<p>次の1軒は、サウナが客室の設備ではなく海辺のオプションです。形を間違えないよう、独立して置きます。</p>
""" \
+ fac('ocean-retreat-naruto','Ocean Retreat NARUTO（徳島・鳴門市）','鳴門の海を望む建物の2階ワンフロアを1日1組で貸し切る宿。サウナは海辺のテントサウナを事前予約で足す形で、設営も火起こしもスタッフが担います。目の前には鳴門の海と大鳴門橋があります。') \
+ """<h2>海が見える宿を選ぶときの見方</h2>
<ul class="check">
<li>海が見える場所: サウナ室の窓から（庵治・浦富）、客室から（熱海・蘇我）、外気浴の席から（岩屋・知床）で、体験のどこに海が入るかが変わります。</li>
<li>冷まし方: 水風呂がある宿（ISHINOYA熱海／MERIVAS）と、海風やプールで冷ます宿（CLOVER／Sunset SPA AJI）では用意するものが違います。施設ページの水風呂の欄を確認してください。</li>
<li>時間帯: 夕日が沈む向き（庵治）、橋の灯り（岩屋）、朝日と大阪湾（淡路島の東海岸）など、海の見え方は時間で変わります。到着時刻を逆算すると外しません。</li>
</ul>
<p>海以外の軸も含めた全体は<a href="../search/">施設検索</a>で絞れます。樽型に絞るなら<a href="barrel-sauna-rooms.html">バレルサウナのある宿</a>、熱源で選ぶなら<a href="wood-fired-sauna-rooms.html">薪サウナのある宿</a>もどうぞ。</p>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">海が見えるサウナ付きの宿 — 波の音と一緒に冷ます19軒</a></h3><p>テーマ特集。サウナ室から海を見る宿、外気浴で流氷や明石海峡大橋を望む宿まで、掲載19軒を「海が見える場所」で分けて紹介します。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/wood-fired-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-07</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
