#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='dry-sauna-rooms'
TITLE='ドライサウナのあるサウナ付きの宿11軒｜乾いた熱で選ぶ部屋'
H1='ドライサウナのあるサウナ付きの宿11軒 — 乾いた熱で選ぶ部屋'
DESC='対象客室・棟のサウナがドライサウナであることを公式情報で確認できたサウナ付きの宿11軒を紹介。最高110℃の西麻布、チラー約16℃の月岡、HUUMの函館、屋上の宮古島など。岩盤サウナやスチームで「ドライではない」と明記した3軒も、取り違え防止に分けて並べています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":H1,"url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"ドライサウナのあるサウナ付きの宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ ドライサウナのあるサウナ付きの宿</p>
<h1>ドライサウナのあるサウナ付きの宿11軒 — 乾いた熱で選ぶ部屋</h1>
<p class="meta">掲載は、対象客室・棟のサウナがドライサウナであることを公式情報で確認できたサウナ付きの宿だけです（2026年12月8日時点）。掲載265軒の施設ページを「ドライサウナ」で精査すると、言葉が出てくるのは14軒。そのうち本編は11軒で、残り3軒は岩盤サウナ・スチームサウナを「ドライではない」と施設ページ側で書き分けている宿だったため、後半に分けて書いています。</p>
<p class="lead">夕方、部屋に戻ってドアを閉める。シャワーを浴びてから乾いた熱の部屋へ入り、汗が額から落ちるのを待つ。水で締めて、椅子に沈む。ドライサウナの気持ちよさは、この単純な往復にある。蒸気で包まれるスチームとも、寝て温まる岩盤とも違う、カラッとした熱だけを集めた。</p>
<h2>🔥 温度と水で押すドライ</h2>
<p><a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布店</a>（東京・西麻布）は、全11室にプライベートサウナがあり、最高110℃のドライサウナでセルフロウリュ（アロマ）もできる。専用の水風呂まで部屋側にそろい、熱→水→外気浴が客室の中で完結する作りだ。数字で熱を選びたい人の筆頭になる。</p>
<p><a href="../hotel/kahou-tsukioka.html">白玉の湯 華鳳</a>（新潟・月岡温泉）の「露天風呂・サウナ水風呂付和ベッドルーム」は、セルフロウリュ可能なドライサウナに、チラー完備で約16℃を常時維持する水風呂、展望露天風呂までが付く。約63㎡・サウナ定員3名で、同仕様の離れ（貴賓室）タイプもある。熱の強さと水の冷たさ、両方に数字がある宿だ。</p>
<p><a href="../hotel/biaclyn-hakodate.html">HOTEL BIACLYN HAKODATE</a>（北海道・函館）は、ルレ・エ・シャトー加盟の全6室の宿。ウェルネス棟スイートのドライサウナはエストニアのHUUM社製ストーブで、水風呂までスイートに備わる。小さい宿のいちばんいい部屋で、乾いた熱に静かに入る夜になる。</p>
<h2>🏨 部屋タイプでドライを選ぶホテル</h2>
<p><a href="../hotel/villa-fontaine-shinjuku.html">ホテル ヴィラフォンテーヌ 東京新宿</a>（東京・新宿）の客室「サウナルーム」は31㎡・最大3名で3室だけ。客室内のドライサウナにセルフロウリュができ、ととのいチェアも備わる。終電後の深夜でも、歌舞伎町のホテルの一室で熱に入れる実用性がこの部屋の価値だ。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は全32室にサウナがあり、檜造りでセルフロウリュ対応のドライサウナか、ミストサウナかは客室タイプで決まる。水風呂は大型バスでの冷水浴で、氷も使える。池袋駅から徒歩2分。ドライを狙う日は、予約時にタイプ名まで確かめるのがこの宿の作法になる。</p>
<p><a href="../hotel/tsuruko-kanazawa.html">つる幸</a>（石川・金沢）は、ドライかスチームかを部屋で選べる旅館である。スイート「幸聚」は露天風呂内のサウナ、離れ「慈白」はスチームサウナ。乾いた熱の日と、しっとりした蒸気の日を、同じ宿の中で行き来できる。</p>
<h2>🌴 棟とヴィラのドライ</h2>
<p><a href="../hotel/rakuten-stay-villa-kawaguchiko-mori.html">Rakuten STAY VILLA 富士河口湖の森</a>（山梨・河口湖）は、「各室にドライサウナ、人工温泉の浴室を完備」と公式が明記する全室型だ。部屋タイプでサウナの有無が変わらない分かりやすさがあり、無人チェックイン型のヴィラで、着いたらすぐ熱に入れる。</p>
<p><a href="../hotel/panipani-miyako.html">J&amp;M RESORT PaniPani</a>（沖縄・宮古島）は1日1組のヴィラで、屋上に北欧式ドライサウナがある。水風呂として使える露天風呂が同じ屋上にあり、バスルームにはスチームサウナまで付く。島の空の下で乾いた熱、部屋に戻れば蒸気。熱の種類が2つある宿だ。</p>
<p><a href="../hotel/rakuten-terrace-hakone-kowakudani.html">Rakuten STAY TERRACE 箱根小涌谷</a>（神奈川・箱根）は、Gタイプを除く客室にサウナがあり、A/Bタイプはドライサウナ＋水風呂、その他は低温サウナと、タイプで熱の質が分かれる。外気浴はテラス。しっかり熱いドライか、穏やかな低温か、その日の体調でタイプを選ぶ宿である。</p>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>（千葉・鴨川）は全16棟にサウナがあり、スイートはプライベートサウナ、B棟はドライサウナでロウリュ可、C・D棟はスチームサウナと、棟のグレードで熱の方式が分かれる。いずれも24時間利用できる。16棟から熱の方式で選べる規模そのものが、この宿の魅力だ。ドライでロウリュまでしたい日は、B棟が狙い目になる。</p>
<p><a href="../hotel/hakuunsou-yugawara.html">白雲荘</a>（神奈川・湯河原）は、部屋で熱の種類が変わる。ドライサウナ（80〜90℃）のタイプと、ロウリュサウナ（70〜80℃）のタイプがあり、水風呂は東雲にはあるが藤村にはなく、漱石は内風呂で代用する。外気浴はバルコニー。夜、谷あいの静けさの中でバルコニーに出て、熱くなった体を夜風にさらす時間がこの宿の締めになる。数字を見ながら部屋を選ぶ宿だ。</p>
<h2>⚠️ 「ドライではない」と書き分けている3軒</h2>
<p><a href="../hotel/hotel-great-morning.html">HOTEL GREAT MORNING</a>（福岡・博多）のSuite（60㎡）の設備は個室岩盤サウナで、施設ページでも「一般的な高温ドライサウナとは別物」と明記している。冷暖システムまで含めて睡眠と休息に寄せた宿で、朝の目覚めまでが滞在の設計に入っている。寝て温まる熱を狙う日には良いが、ドライのつもりで選ぶと温度帯のイメージがずれる。</p>
<p><a href="../hotel/mikiya-kinosaki.html">城崎温泉 三木屋</a>（兵庫・城崎）の特別室22号室のサウナルームはスチームで、ドライサウナではないと明記されている。106㎡の和洋室に青森ヒバの浴槽が付く。城崎の外湯を巡った夜、部屋に戻ってから蒸気に包まれて湯に浸かる——その流れで選ぶ、蒸気の宿として選ぶのが正解だ。</p>
<p><a href="../hotel/okura-tokyo-heritage.html">オークラ東京 ヘリテージウイング</a>（東京・虎ノ門）も全室スチームサウナで、施設ページに「ドライサウナの高温・ロウリュを求める場合はタイプが異なります」と書いている。蒸気の上質さで選ぶ宿であり、この特集の本編には数えていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>ドライサウナでも、ロウリュができる宿とできない宿があります。西麻布・華鳳・新宿・鴨川B棟はセルフロウリュ可を確認済み。蒸気を自分で立てたい日はこの4軒から選ぶと外しません。</li>
<li>タイプで熱が変わる宿が半数です。hisocaはドライ／ミスト、小涌谷はドライ／低温、鴨川は棟、白雲荘は部屋で分かれます。予約画面でタイプ名・棟名まで確かめてください。</li>
<li>水風呂の形も宿ごとに違います。華鳳はチラー約16℃、西麻布は専用水風呂、PaniPaniは露天風呂が水風呂を兼ねます。冷まし方を決めてから行く日は、各施設ページのスペック欄で水風呂の有無を見てください。</li>
<li>湿った熱の日は<a href="steam-sauna-rooms.html">スチームサウナのある客室</a>、温度の数字で選びたい日は<a href="hot-sauna-rooms.html">90℃に届くサウナ付きの宿</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)

def bump(s, pat):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+1)+s[m.end(1):]

p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3><p>テーマ特集。対象客室・棟のサウナがドライサウナであることを公式に確認できた11軒だけを集めました。最高110℃の西麻布、チラー約16℃の月岡、HUUMの函館、屋上の宮古島。岩盤・スチームで「ドライではない」3軒も分けて書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/solo-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）')
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card"><h3><a href="{SLUG}.html">{TITLE}</a></h3><p>{DESC}</p></div>'
    anchor='<div class="card"><h3><a href="ganbanyoku-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'articles index anchor not found'
    j=s.find('</div>', i)+len('</div>')
    s=s[:j]+'\n'+card+s[j:]
    _m=re.search(r'全(\d+)本', s); s=s.replace('全'+_m.group(1)+'本', '全'+str(int(_m.group(1))+1)+'本')
    s=bump(s, r'特集（(\d+)本）')
    m=re.search(r'"numberOfItems": (\d+)', s); n=int(m.group(1))
    s=s[:m.start(1)]+str(n+1)+s[m.end(1):]
    item=json.dumps({"@type":"ListItem","position":n+1,"name":TITLE,"url":f"https://saunaoyado.com/articles/{SLUG}.html"},ensure_ascii=False)
    base=s.find('"numberOfItems"'); assert base>=0
    tail=s.find(']}</script>', base); assert tail>=0, 'itemlist tail not found'
    s=s[:tail]+', '+item+s[tail:]
    io.open(p,'w',encoding='utf-8').write(s); print('articles index updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
