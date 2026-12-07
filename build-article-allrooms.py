#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='all-rooms-sauna-hotels'
TITLE='どの部屋を選んでもサウナがある宿18軒｜全室・全棟にサウナが付く宿だけ'
DESC='対象客室の取り違えが起きない、全室・全棟サウナ付きの宿18軒。最高110℃のHOTEL みなと西麻布、全10室チラー付きのオールドルーキー木更津、全5室の仙石原古今と富士青藍、全16棟のAWAUMI富士河口湖ほか。水風呂や利用時間の条件が部屋で違う宿は、その違いまで書きました。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"どの部屋を選んでもサウナがある宿18軒 — 全室・全棟にサウナが付く宿だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"どの部屋を選んでもサウナがある宿","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ どの部屋を選んでもサウナがある宿</p>
<h1>どの部屋を選んでもサウナがある宿18軒 — 全室・全棟にサウナが付く宿だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室が「全室」「全棟」と各宿の施設ページに載せた公式確認済みの事実で確かめられた宿だけです（2026年12月8日時点）。サウナは全室でも、水風呂・利用時間・料金の扱いが部屋や棟で違う宿は、その違いを本文に書きました。</p>
<p class="lead">予約画面で客室タイプを何度も見比べなくていい。どの部屋を選んでも、扉の向こうに自分のサウナがある——掲載265軒のうち、その約束が全室・全棟で成り立つ宿は18軒だった。</p>
<h2>🏙 街のホテルで、全室サウナの6軒</h2>
<p><a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布</a>（東京・西麻布）は、全11室にプライベートサウナが付く本店だ。最高110℃まで上がるドライサウナで、アロマ水のセルフロウリュもできる。水風呂と外気浴まで部屋の中で一巡が閉じるため、夜の西麻布で予定を切り上げて部屋に戻る理由がひとつ増える。</p>
<p><a href="../hotel/minato-toranomon.html">HOTEL みなと 虎ノ門</a>（東京・新橋／虎ノ門）は全タイプが対象で、全室55㎡以上、スイートは110〜130㎡ある。全室にロウリュ可能なサウナと水風呂が入り、3時間／5時間のデイユースも用意されている。泊まらずに昼の熱だけ取りにいく使い方ができるのは、この系列でも虎ノ門の顔だ。</p>
<p><a href="../hotel/hotel-minato-azabujuban.html">HOTEL みなと 麻布十番</a>（東京・東麻布）は、同じ系列の3号店で全室にプライベートサウナ完備。選ぶのはサウナの有無ではなく広さと日程だけになる。商店街の食事や買い物と組み合わせられる住所で、暮らすように泊まる夜に向く。水風呂・ロウリュ・外気浴は公式トップの範囲では確認中としてある。</p>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉・木更津）は、全10室に最大110℃の客室サウナとチラー付き水風呂が付く。水風呂は10℃以下まで設定でき、アロマ水は約20種から選べるセルフロウリュだ。アクアラインを渡ってすぐの立地で、週末の小旅行の距離感のまま本気の熱に入れる。</p>
<p><a href="../hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a>（愛媛・松山）は、松山三越の中にある全室型だ。3タイプ・11部屋のすべてにフィンランド式ロウリュウサウナが完備され、客室は約54.2〜70.8㎡と都市型としては広い。百貨店で買い物をして、そのまま部屋で蒸される動線はここだけのもの。専用水風呂の公式明記はないため確認中としてある。</p>
<p><a href="../hotel/canalis-baycourt.html">CANALIS Baycourt Resort &amp; Spa Residence</a>（大阪・南港）は、全16室（5タイプ）の全室に専用サウナと水風呂が付くレジデンス型だ。サウナは宿泊料金に含まれ、滞在中の利用予約も不要と公式に明記されている。全室にキッチンがある構成で、数日単位で部屋に熱を持ち込む滞在が組める。基本室料は13,950円〜／室（公式・税込、人数加算・宿泊税別）だ。</p>
<h2>♨️ 温泉地とリゾートで、全室サウナの9軒</h2>
<p><a href="../hotel/sengokuhara-cocon.html">仙石原古今</a>（神奈川・箱根仙石原）は、全5室のオールスイートでプライベートサウナが全室の標準装備になっている。セルフロウリュができ、水風呂は温度を調整できるタイプだ。客室のプライベートバスでは大涌谷温泉も楽しめる。料金はフォレストビュースイート72,000円〜など、公式の客室料金表が出ている。</p>
<p><a href="../hotel/fuji-seiran.html">富士青藍</a>（静岡・沼津市戸田）は、全5室のスイートに露天風呂とサウナが付く。屋外サウナは前面ガラス仕様で、110℃まで調整できる11kWストーブとセルフロウリュが運営発表に明記されている。西伊豆の海と富士山を背景に、熱のあとは同じ部屋の露天風呂へ。料金は運営発表で1室360,000円〜（税込・夕朝食付）と高額な部類で、水風呂の公式明記は確認中だ。</p>
<p><a href="../hotel/arima-nebi.html">有馬温泉 nebi</a>（兵庫・有馬温泉）は、全6室に温泉とサウナが付く1フロア1室の構成で、露天風呂は有馬の金泉である。水風呂は内湯に冷水を張って使う方式が公式FAQに明記されている。ただしサウナの利用時間は14:00〜24:00と7:00〜11:00に限られ、深夜・早朝は使えない。12歳以下は宿泊不可の、大人のための静かな全室型だ。</p>
<p><a href="../hotel/essence-karuizawa.html">ESSENCE KARUIZAWA</a>（長野・軽井沢）は、全12室にプライベートサウナを備えたスモールラグジュアリーだ。客室はcomfort suite 66㎡とessence suite 84㎡の2種で、どちらにもテラスが付く。客室タイプによる取り違えが起きない全室標準装備が、この宿のいちばん分かりやすい個性だろう。ロウリュの可否と水風呂は公式表記がなく、確認中のまま掲載している。</p>
<p><a href="../hotel/moana-coast.html">リゾートホテル モアナコースト</a>（徳島・鳴門）は、全16室がメゾネットタイプで、全室に客室専用の露天風呂／半露天風呂とプライベートサウナが付く。棟で仕様が違い、水風呂の明記があるのはヴィラ棟リトリートルーム側だ。海のそばのメゾネットで、階段を上って熱、下りて湯、という部屋の中の移動まで滞在のリズムになる。</p>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（大分・別府）は、全14室の離れすべてにプライベートサウナと天然水の水風呂、源泉かけ流しの温泉が備わる。熱と水と湯が離れの中で行き来できる全室型だ。ととのい椅子があるのは中庭付きの9室で、全室ではない点は分けて書いておく。ロウリュは確認中である。</p>
<p><a href="../hotel/fumai-sauna-inn.html">FUMAI SAUNA&amp;INN</a>（島根・松江）は、全室に中低温・遠赤外線サウナが付く街側の宿だ。じんわり温まる方式で、強い熱が苦手な人の全室型として位置づけが違う。水風呂として浴槽を使えるのは「雪羽」「蘭室」の2室だけ。サウナは全室でも、水の形は部屋で選ぶ宿である。</p>
<p><a href="../hotel/grappa-namerikawa.html">Namerikawa Granvilla Grappa</a>（富山・滑川）は、全室にバレルサウナと水風呂が付く。24時間利用できるが、サウナの利用は別途料金と公式にある。素泊まり24,800円〜／1名は運営発表の目安だ。北陸の客室サウナは金沢・福井に寄っていた中で、富山側に出てきた全室型として貴重な1軒だろう。</p>
<p><a href="../hotel/zumi-terrace-miyako.html">ZUMI TERRACE うちなーみやリゾート宮古島</a>（沖縄・宮古島）は、全12室にバレルサウナが完備される。デッキスペースにバレルサウナと露天テラスバスが並び、宮古空港から車で15分という近さだ。独立した水風呂の明記は公式で確認できていない。海で遊んだ日の締めに、部屋のデッキで蒸される流れがこの宿の使い方になる。</p>
<h2>🏡 棟で選んでも外れない、全棟型の3軒</h2>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>（山梨・河口湖）は、全16棟すべてに天然温泉風呂とフィンランド式ロウリュウサウナが完備される。サウナは天然ヒノキの独立タイプで、テラスには水風呂用バスタブがあり、チェックインからチェックアウトまで24時間使えると公式に明記されている。料金は42,000円〜／棟が目安（運営予約ポータルの料金表、対象はプライベートキャビン）。</p>
<p><a href="../hotel/rakuten-villa-kamogawa.html">Rakuten STAY VILLA 鴨川</a>（千葉・鴨川）は、全16棟にサウナが付く規模の大きさが持ち味だ。ただし熱の方式は棟で違い、スイートはプライベートサウナ、B棟はドライでロウリュ可、C・D棟はスチームになる。24時間利用でき、価格はスタンダード35,000円〜／スイート87,500円〜と運営発表に出ている。全棟型でも「どの熱か」は棟選びで決まる宿だ。24時間使えるため、夜に思い立って入る熱の顔が棟ごとに違う、という選び方もできる。</p>
<p><a href="../hotel/kanoa-yamanakako.html">KANOA THE VILLAS 富士山中湖</a>（山梨・山中湖）は、全室に客室サウナが付き、水風呂は温泉スペースの中にある。湯と水と熱の3点が近い距離に集まる構成で、河口湖側のヴィラ群と湖を選んで比べられる。湖のほとりの静けさの中で、湯に浸かってから熱へ入る順番まで自分の間合いで組めるのが、山中湖側の夜の使い方だ。価格は公式のPrice Rangeで50,000〜200,000円と幅があり、棟と時期で大きく変わる。ロウリュ・外気浴は確認中としてある。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>「全室サウナ付き」でも条件は宿ごとに違います。有馬nebiは利用時間が14:00〜24:00／7:00〜11:00、Grappaは24時間利用が別途料金です。</li>
<li>水風呂の形も部屋で変わります。FUMAIは浴槽を水風呂に使えるのが2室だけ、モアナコーストは水風呂の明記がヴィラ棟側だけです。</li>
<li>熱の方式が棟で違う宿もあります。Rakuten STAY VILLA 鴨川はドライ／スチームの分かれ方まで本文に書きました。予約画面では方式まで見て選んでください。</li>
<li>部屋選び全体の確認手順は<a href="booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a>、棟貸しの形で広く見たい場合は<a href="private-villa-sauna-guide.html">一棟貸しヴィラのサウナの選び方</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">どの部屋を選んでもサウナがある宿18軒 — 全室・全棟にサウナが付く宿だけ</a></h3><p>特集。対象客室の取り違えが起きない、全室・全棟サウナ付きの宿だけを集めました。最高110℃の西麻布、全10室チラー付きの木更津、全5室の仙石原と戸田、全16棟の河口湖ほか。水風呂や利用時間が部屋で違う宿は、その違いまで書いています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/over-100sqm-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
