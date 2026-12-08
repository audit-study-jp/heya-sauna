#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]
SLUG='four-person-sauna-rooms'
TITLE='定員4名のサウナ付きの部屋19軒｜家族や4人組で泊まれる部屋だけ'
DESC='対象客室の定員が最大4名と公式に確認できたサウナ付きの宿19軒を、街のホテル6軒・温泉地7軒・棟とヴィラ6軒に分けて紹介。110℃まで上がる埼玉、湖の水をかける洞爺湖、川の水を引く郡上など、4人で使う熱の置き方が宿ごとに違います。サウナ自体の定員と取り違えやすい宿は数に入れていません。水風呂やロウリュが未確認の宿は、その旨を書いています。'
ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":"定員4名のサウナ付きの部屋19軒 — 家族や4人組で泊まれる部屋だけ","url":f"https://saunaoyado.com/articles/{SLUG}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-08"},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":"定員4名のサウナ付きの部屋","item":f"https://saunaoyado.com/articles/{SLUG}.html"}]},ensure_ascii=False)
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
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ 定員4名のサウナ付きの部屋</p>
<h1>定員4名のサウナ付きの部屋19軒 — 家族や4人組で泊まれる部屋だけ</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載は、対象客室の定員が最大4名であることを公式情報で確認できた宿だけです（2026年12月8日時点）。サウナ室自体の定員が4名という宿は、客室の定員ではないため数に入れていません。棟やタイプによって定員が変わる宿も、対象を特定できないものは外しています。水風呂やロウリュの可否が公式で取れていない宿は、確認中と明記しています。</p>
<p class="lead">家族4人、あるいは友人4人。2人部屋を2つ取るのではなく、同じ部屋で熱を回したい夜がある。掲載265軒のうち、対象客室の定員が最大4名と確かめられたのは28軒で、その中から形の違う19軒を選んだ。残りの確認済みの宿は末尾にまとめて案内する。</p>
<h2>🏙 街のホテルの4名部屋、6軒</h2>
<p><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（名古屋・錦）のサウナツインは定員4名だ。同じホテルのサウナキングは2名用なので、4人ならツインを選ぶ。宿泊者専用の予約制プライベートサウナはボタン式ロウリュでサウナ室90℃・水風呂13℃と、数字まで公式に出ている。部屋の熱と貸切の熱、二つの入り方が同じ建物で選べる。栄の夜へ出る前に一度入り、戻ってからもう一度。その往復が4人でも組み立てやすい。</p>
<p><a href="../hotel/cinqs-hotel.html">CINQS HOTEL</a>（大阪・なんば）のFamily Room with saunaは42㎡・最大4名で、13階に2室だけある。専用の水風呂が部屋に備わる作りだ。なんば駅に近い立地で、買い物と食事を済ませた足で部屋へ戻り、熱を入れて水風呂へ沈む。街のホテルの部屋の中で、冷ますところまで完結する点がこの2室の強さになる。ロウリュの可否は公式で取れていない。</p>
<p><a href="../hotel/dotonbori-crystal2-bekkan.html">道頓堀クリスタルホテルⅡ 別館</a>のサウナ付き客室（Annex Sauna）は最大4名で、公式予約の客室情報で確かめた。水風呂は15℃、セルフロウリュもできると公式に出ている。道頓堀の賑わいの真ん中で、夜遅くまで遊んだあとに部屋の熱へ戻れる。4人で入る順番を決める時間も含めて、この立地の滞在になる。</p>
<p><a href="../hotel/mark-grand-hotel.html">THE MARK GRAND HOTEL</a>（さいたま新都心）のプライベートサウナ付き客室は57㎡・定員4名で、最高110℃まで設定できる。セルフロウリュができ、水風呂は氷で温度を調整できるアイスバスだ。外気浴スペースの公式明記は確認中とされている。駅前の大きなホテルの一室で、温度の上限が高い熱を4人で順に受ける。首都圏で遠出せずに済む選択肢だ。</p>
<p><a href="../hotel/richmond-premier-tokyo-schole.html">リッチモンドホテルプレミア東京スコーレ</a>（押上）のSpaツインは71.8㎡で定員4名、6階「湯屋」のSpa客室に客室内サウナ室と水風呂が備わる。もう一方のSpaプレミアツイン（68.8㎡）は1室のみで、外気浴の明記はこちらにだけある。スカイツリーの足元で、広いツインに4人が収まる。ロウリュの可否は公式で取れていないため、熱の上げ方は予約前に確かめたい。</p>
<p><a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>は1日1組だけの貸切スイートで、50㎡・最大4名になる。HARVIAのストーブでセルフロウリュができ、水風呂は約15℃、外気浴は専用の屋外デッキで取る。間取り図にまでサウナの配置が明記された、サウナ専門ブランドの東京の顔だ。誰の順番も気にせず、4人でデッキの空気に触れる時間が続く。</p>
<h2>♨️ 温泉地の4名部屋、7軒</h2>
<p><a href="../hotel/club-jozankei.html">翠山亭倶楽部定山渓</a>（札幌・定山渓）の個室サウナ付スイートは110㎡で定員4名まで、もう一方のスパリビング＆個室サウナ付は90㎡・2名までになる。4人なら110㎡のスイートを選ぶ。ロウリュと水風呂の扱いは公式で明記が取れていない。渓谷の温泉地で、広いスイートに温泉と個室サウナが重なる。部屋から出る回数が減る分、4人の時間がゆっくり流れる。</p>
<p><a href="../hotel/kitakobushi-shiretoko.html">北こぶし知床 ホテル＆リゾート</a>の「オホーツク倶楽部サウナ付スパスイート」は2室だけで、定員4名だ。専用のセルフロウリュ式サウナと水風呂、テラスの温泉露天風呂が1室にそろう。熱を入れて、水に沈んで、テラスの湯へ移る。その一巡が部屋の中で終わる。知床の旅の拠点で、移動の疲れを初日の夜にほどける作りだ。</p>
<p><a href="../hotel/toya-manseikaku.html">洞爺湖万世閣</a>の対象は西館7階の特別室サウナ付客室（90㎡）で、定員4名になる。湖を見渡す展望サウナは90℃まで調節でき、セルフロウリュも可能と運営発表にある。テラスの水風呂は洞爺湖の水のかけ流しで、水の出どころまで公式に出ている。湖を眺めながら熱を受け、湖の水で冷ます。景色と水が同じ湖から来る宿だ。</p>
<p><a href="../hotel/tsuruko-kanazawa.html">旅館 つる幸</a>（金沢）で定員4名なのはスイート「幸聚」と離れ「慈白」で、熱の形が2つある。幸聚は露天風呂の中にサウナがあり、慈白は客内のスチームサウナだ。高温のドライサウナとは別物として選んでほしい。水風呂の公式明記は確認中とされている。金沢の旅館の静けさの中で、湯と蒸気を行き来する夜になる。</p>
<p><a href="../hotel/shuntou-an-beppu.html">ととのいの宿 春燈庵</a>（別府・扇山）は全14室が離れで、定員は最大4名になる。全室にプライベートサウナと天然水の水風呂、源泉かけ流しの温泉がそろい、外気浴は一部客室と中庭のととのい椅子で取る。ロウリュの可否は公式で取れていない。別府の湯の町で、離れごとに熱と湯が閉じる。4人で1つの離れを押さえる形が自然な宿だ。</p>
<p><a href="../hotel/unzen-kyushu-hanare.html">雲仙九州ホテル「雲仙邸 離れ」</a>（長崎・雲仙）の離れA／Bは各約90㎡・定員4名で、温泉・サウナ・水風呂が離れに備わり、デッキのソファで外気浴ができる。運営発表ではメトス製の屋外型サウナで、セルフロウリュも可能とある。地獄谷の湯けむりが近い雲仙で、デッキに出れば山の空気が熱を持った体に触れる。離れの中で一巡が完結する。</p>
<p><a href="../hotel/ureshino88.html">嬉野八十八</a>（佐賀・嬉野）の別邸ラグジュアリースイートは定員4名で、茶アロマのセルフロウリュができるプライベートサウナと水風呂が付く。お茶どころ嬉野らしく、蒸気と一緒に茶の香りが上がる。水風呂まで部屋にそろうため、熱のあとの移動がない。温泉街の散策から戻って、香りのある熱で締める夜が組み立てられる。</p>
<h2>🏡 棟とヴィラの4名部屋、6軒</h2>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（三重・伊勢志摩）でサウナが付くのはHAMAAGEとMIHARASHIの2棟で、HAMAAGEは106㎡・定員4名になる。どちらもロウリュ可能なプライベートサウナと、チラー付きのコールドバスを備える。英虞湾の入り江に建つ、真珠養殖場の跡地に生まれたリトリートだ。海を前に熱を入れて、冷たいバスへ。その繰り返しが棟の中で閉じる。</p>
<p><a href="../hotel/crystal-villa-nanjo.html">クリスタルヴィラ南城</a>（沖縄・南城）はA〜Gの全7棟にサウナがあり、定員4名なのはD棟だ。A・B・C・D・F棟はバレルサウナで、B〜G棟にはプライベートプールがある。ロウリュと水風呂の公式明記は確認中とされている。棟ごとに広さと定員が違うため、4人ならD棟の名前を予約画面で確かめてほしい。南城の丘で、バレルの熱とプールの水を同じ棟で受ける。</p>
<p><a href="../hotel/gokan-kotohira.html">GOKAN KOTOHIRA</a>（香川・琴平）のWOOD棟は定員最大4名で、棟専用の国産ヒノキ製プライベートサウナが付く。ただしサウナは1名用で、セルフロウリュができる。4人で順に入る形になる点は先に書いておく。檜風呂は温浴のため、水風呂としては数えていない。こんぴらさんの門前町で、ヒノキの香りの熱を1人ずつ受ける。参拝の前夜に体を温める使い方も合う。</p>
<p><a href="../hotel/higenos-gujo.html">一棟貸し sauna &amp; villa Higenos</a>（岐阜・郡上）は1日1組限定・定員4名の一棟貸しだ。棟専用サウナはHARVIA CILINDRO 6でロウリュができ、水風呂は川の水を引いた天然の水風呂になる。公式予約では50,000円〜／2名と表示されていた。川の冷たさは季節で変わる。その日の水の冷たさごと受け止める、郡上の山あいの1棟だ。</p>
<p><a href="../hotel/musiro-yokote.html">MUSIRO STAY＆SAUNA</a>（秋田・横手）は蔵を改修した1日1組の一棟貸切で、定員4名になる。プライベートサウナが付き、ロウリュと水風呂の扱いは公式で明記が取れていない。蔵の中の静けさで熱を入れる滞在は、ホテルの客室とは空気の質が違う。雪国の蔵の厚い壁が、夜の静けさをそのまま保つ。4人で蔵ひとつを借り切る形だ。</p>
<p><a href="../hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a>（埼玉・川島町）は定員4名で、ほかのEarthboat拠点（定員3名）と人数が違う拠点になる。プライベートエリア内の電気式サウナに、水風呂（温水利用可）とインフィニティチェアがそろう。ペット同伴も制限なしと公式に出ている。都心から車で届く距離で、4人と犬で熱を回す週末が作れる。ロウリュの可否の明記は確認中だ。</p>
<h2>ほかにも、対象客室の定員4名が確認できた宿</h2>
<p>この特集の19軒のほかにも、<a href="../hotel/suizan-tei-jozankei.html">定山渓第一寶亭留 翠山亭</a>（サウナ＆展望風呂付洋室75㎡）、<a href="../hotel/nasu-utopia.html">那須ユートピア</a>（プライベートサウナルーム）、<a href="../hotel/yuluumu-mito.html">SPA＆ごはん ゆるうむ</a>（水戸・サウナ付きコテージ）の3軒で、対象客室の定員4名が公式に確認できている。逆に、棟やタイプで定員が変わる宿（グラッパ滑川／SANU淡路島／サウナランド浅草／そらともり／霞燦花澄）と、サウナ自体の定員が4名という宿（Lakeside villa SUI HAKUBA）は、取り違えを避けるためこの特集には入れていない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>この特集の「定員4名」は対象客室の最大定員です。同じ宿でも別の客室タイプは定員が違う場合があります（BASE LAYER名古屋のサウナキングは2名用、翠山亭倶楽部のスパリビングは2名まで）。予約画面で対象の部屋名を選んでください。</li>
<li>サウナ自体の定員が4名という宿は、客室に4人泊まれる意味ではないため、この特集から外しています。施設ページでどちらの数字か確かめてください。</li>
<li>1名用サウナの棟（GOKAN KOTOHIRAのWOOD棟）は、4人で同時には入れません。順に入る滞在として選んでください。</li>
<li>熱の種類が違う宿（つる幸「慈白」のスチームサウナ）は、高温ドライサウナを想定して選ばないでください。</li>
<li>水風呂が確認中の宿（CINQS／クラブ定山渓／クリスタルヴィラ南城／MUSIROほか）は、冷まし方を予約前に公式へ確かめてください。</li>
<li>3人での滞在は<a href="three-person-sauna-rooms.html">定員3名のサウナ付きの部屋17軒</a>、2人では<a href="two-person-sauna-rooms.html">定員2名のサウナ付きの部屋18軒</a>、8名以上の棟は<a href="large-group-sauna-rooms.html">大人数で入るサウナは、貸し切りの棟で</a>もあわせてどうぞ。</li>
</ul>
</main>
"""
html=HEAD+HEADER+MAIN+FOOTER
with io.open(BASE+'articles/'+SLUG+'.html','w',encoding='utf-8') as fh: fh.write(html)
print('wrote article',SLUG)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG}.html">定員4名のサウナ付きの部屋19軒 — 家族や4人組で泊まれる部屋だけ</a></h3><p>特集。対象客室の定員が最大4名と公式に確認できた部屋だけを集めました。110℃まで上がる埼玉、湖の水をかける洞爺湖、川の水を引く郡上など、街のホテル6軒・温泉地7軒・棟とヴィラ6軒。サウナ自体の定員と取り違えやすい宿は外しています。</p></div>\n'
    anchor='<div class="card rv"><h3><a href="articles/three-person-sauna-rooms.html">'
    i=s.find(anchor); assert i>=0, 'anchor not found'
    s=s[:i]+card+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('index card added')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{SLUG}.html</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
