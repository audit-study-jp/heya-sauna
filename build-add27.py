#!/usr/bin/env python3
import re
from pathlib import Path
ROOT=Path(__file__).parent
src=(ROOT/"hotel/sauna-cottage-akiu.html").read_text(encoding="utf-8")
header=src[src.index('<header'):src.index('<main>')]
footer=src[src.index('<footer'):src.index('</body>')]
CTA="2026年12月6日"

def page(slug,title,desc,name,area,area_name,pref,pref_slug,conclusion,spec,reasons,notes,related,extra,official):
    head=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "LodgingBusiness", "name": "{name}", "url": "https://saunaoyado.com/hotel/{slug}.html", "description": "{desc}"}}</script></head><body>
'''
    specrows="".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in spec)
    rel="".join(f'<li><a href="{u}">{t}</a></li>' for u,t in related)
    body=f'''<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{area}.html">{area_name}の宿一覧</a><span class="sep">›</span><a href="../area/{area}/{pref_slug}.html">{pref}の宿一覧</a><span class="sep">›</span><span class="current">{name.split("（")[0]}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{conclusion}</p><div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の棟・客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>
<h2>スペック</h2>
<table class="spec">
{specrows}</table>
<h2>滞在の楽しみ</h2>
<ol>
{''.join(f"<li>{r}</li>" for r in reasons)}
</ol>
<h2>注意点</h2>
<ul class="check">{''.join(f"<li>{n}</li>" for n in notes)}</ul>
<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。</p><span class="cta-pending">agodaリンク準備中</span></div>
<h2>スペックから読み解く滞在のポイント</h2>
<p>{extra}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{area}.html">{area_name}の客室サウナ付きホテル一覧</a></li>
{rel}
<li>公式サイト: {official}</li>
</ul>
</main>
'''
    (ROOT/f"hotel/{slug}.html").write_text(head+header+body+footer+"</body></html>\n",encoding="utf-8")
    print("wrote",slug)

page("cymbals-iwaizumi",
"CYMBALS（シンバルス）｜岩泉町、室内サウナのandtimeとバレルサウナのグランピング棟｜サウなお宿",
"岩手県下閉伊郡岩泉町の体験型リゾートCYMBALS（シンバルス）。公式のお部屋ページで、客室andtimeの室内サウナと人工温泉露天風呂、グランピング モア／ミニマルのバレルサウナを確認。2025年4月にふれあいランド岩泉からリニューアルオープン。",
"CYMBALS（シンバルス）（岩手・岩泉町）","tohoku","東北地方","岩手県","iwate",
"ここは<strong>2016年の台風で被災した「ふれあいランド岩泉」が、2025年4月に生まれ変わった体験型リゾート</strong>です。サウナは全室共通ではなく、客室「andtime」の室内サウナと、グランピング2タイプのバレルサウナに付きます。部屋タイプを間違えるとサウナのない滞在になるので、まずタイプ名から選ぶ宿です。",
[("対象","客室 andtime（室内サウナ）／グランピング モア・グランピング ミニマル（バレルサウナ）。THE MOMENT・THE UREIRA・リノベコには公式のお部屋ページにサウナの記載なし"),
("サウナ種別","室内サウナ（andtime）／バレルサウナ（グランピング2タイプ）。どちらも各棟・各室のプライベート設備として公式ページに明記"),
("セルフロウリュ","公式のお部屋ページで明記を確認できなかったため確認中"),
("水風呂","公式のお部屋ページで明記を確認できなかったため確認中"),
("外気浴・休憩","ハンモックがサウナ付きタイプを含む各タイプのプライベート設備に記載"),
("その他の設備","andtimeは人工温泉露天風呂・人工温泉バスルーム付き。グランピング2タイプは人工温泉バスルーム（ジャグジーバス）付き。アメニティにサウナポンチョ・サウナマットあり（公式のお部屋ページ）"),
("施設の成り立ち","旧ふれあいランド岩泉をリニューアルし、2025年4月にオープンした体験型リゾート。道の駅いわいずみに隣接"),
("所在地・アクセス","岩手県下閉伊郡岩泉町乙茂大向10-3"),
("公式確認日",CTA+"（公式サイトのお部屋ページで確認。所在地は施設案内の記載で確認）")],
["<strong>サウナ付きタイプにも風呂の格が違う。</strong>andtimeは人工温泉の露天風呂まで付く最上位の組み合わせで、グランピング側はジャグジーバスです。熱のあとの入り方がタイプで変わります。",
"<strong>サウナポンチョとサウナマットがアメニティに入っている。</strong>公式のお部屋ページの備品欄に明記があり、サウナ利用を前提にした宿だと分かります。",
"<strong>龍泉洞の町に泊まれる。</strong>岩泉は日本三大鍾乳洞・龍泉洞の町で、スキンケア備品にも「龍泉洞の水」シリーズが使われています。"],
["サウナがあるのは andtime とグランピング2タイプだけです。THE MOMENT・THE UREIRA・リノベコには公式ページにサウナの記載がありません。","ロウリュと水風呂は公式ページで確認できていません。水風呂前提の人は予約前に施設へ確認してください。"],
[("../articles/hokkaido-tohoku-sauna-rooms.html","北海道地方・東北地方で客室サウナ付きの宿を選ぶ"),("kumo-lodge-hanamaki.html","Kumo Lodge（岩手・花巻）")],
"東北地方の掲載は一棟貸しと蔵・古民家が中心でしたが、岩泉は「町の交流施設のリニューアル」という別の成り立ちです。バギーや釣りなどの体験とセットで、サウナは滞在の一部として入っています。",
"https://www.cymbals-irp.com/room.html（公式・お部屋）")

page("hibiki-no-yado",
"響きの宿｜須賀川市、1日1組貸切のバレルサウナと水風呂、最大25名のグランピング｜サウなお宿",
"福島県須賀川市梅田岩瀬85の響きの宿。公式サイトで1日1組限定の完全貸切・コテージ2棟とキャンプ場2つ・チェックイン15:00／アウト10:00を確認。施設掲載情報で直径10mドームと8名用バレルサウナ、水風呂を確認。",
"響きの宿（福島・須賀川市）","tohoku","東北地方","福島県","fukushima",
"ここは<strong>須賀川の山あいに、1日1組だけを受け入れる貸切型のリゾート</strong>です。コテージ2棟とキャンプ場2つを丸ごと使う形で、サウナは直径10mのドームと組み合わさる8名用のバレルサウナ。水風呂まで貸切側にあるので、25名までのグループでも順番待ちの調整が要りません。",
[("対象","施設全体が1日1組限定の完全貸切（公式サイト）。サウナはグランピング側の設備"),
("サウナ種別","8名用バレルサウナ（施設掲載情報 TOMARIBI の施設紹介で確認）"),
("セルフロウリュ","施設掲載情報で明記を確認できなかったため確認中"),
("水風呂","あり（施設掲載情報に cold plunge の記載）"),
("外気浴・休憩","焚き火スペース、ドッグラン（施設掲載情報）"),
("客室タイプ","コテージ2棟（本館・別館）とキャンプ場2つ（響きの森／響きのフモト）。ドームテントは直径10m、定員は最大25名（施設掲載情報）"),
("その他の設備","コテージ側にヒノキ風呂（施設掲載情報）。ペット同伴可の貸切型"),
("所在地・アクセス","福島県須賀川市梅田岩瀬85。チェックイン15:00／チェックアウト10:00、予約は電話受付（公式サイト）"),
("公式確認日",CTA+"（公式サイトで貸切形態・住所・時間を、サウナ設備は施設掲載情報 TOMARIBI で確認）")],
["<strong>「1日1組」が建物ではなく敷地全体にかかる。</strong>公式サイトがコテージ2棟＋キャンプ場2つで1組と書いていて、サウナの時間も他組と分け合う必要がありません。",
"<strong>バレルサウナが8名用と大きい。</strong>大人数の貸切で一番詰まるのがサウナの順番待ちで、ここは定員側が先に広く取られています。",
"<strong>犬を連れて行ける貸切型。</strong>ドッグランが設備に入っていて、ペット可の客室サウナ宿を探す人の選択肢になります。"],
["サウナ設備の詳細（ロウリュ可否・水風呂の温度）は公式サイト本体では確認できていません。このページのサウナ項目は施設掲載情報ベースで、温度の数字は書きません。","予約は公式サイトで電話受付と案内されています。空室はWebで即時確認できない形です。"],
[("../articles/hokkaido-tohoku-sauna-rooms.html","北海道地方・東北地方で客室サウナ付きの宿を選ぶ"),("../articles/pet-friendly-sauna-rooms.html","犬と泊まれる客室サウナ付きの宿"),("lakehide-konan.html","Lakehide Konan（福島・猪苗代湖畔）")],
"福島の掲載は猪苗代湖畔のLakehide Konanに続いて2軒目です。湖の家と山の貸切リゾートで、同じ県でも使い方が分かれました。",
"https://hibikinoyado.com/（公式サイト）")

page("merivas-motobu",
"MERIVAS MOTOBU｜本部町、HARVIA LEGEND125とチラー付き水風呂の1棟貸しサウナヴィラ｜サウなお宿",
"沖縄県国頭郡本部町のMERIVAS MOTOBU（メリヴァス モトブ）。運営のプレスリリースで、1日1組・3階建て105㎡・定員6名、HARVIA LEGEND125のフィンランド式サウナ（ロウリュ可）、チラー付き水風呂、水深110cmのインフィニティ露天風呂を確認。美ら海水族館まで車で約5分。",
"MERIVAS MOTOBU（沖縄・本部町）","okinawa","沖縄","沖縄県","okinawa",
"ここは<strong>本部町に2026年2月の一般予約開始で出てきた、1日1組のサウナ専業ヴィラ</strong>です。3階建て105㎡を6名で貸し切り、サウナはHARVIAのLEGEND125にヒノキのコの字ベンチ、水風呂はチラー付き。沖縄の掲載で「水の冷やし方」まで設計側が数字で書いている宿は、まだ多くありません。",
[("対象","1棟貸しヴィラ全体（1日1組限定）のプライベートサウナ"),
("サウナ種別","フィンランド式サウナ。ストーブはHARVIA LEGEND125、ベンチはヒノキ造りのコの字型で6名が入れる広さ（運営のプレスリリース）"),
("セルフロウリュ","可（プレスリリースに明記）"),
("水風呂","チラー付き水風呂（2名同時に入れる広さ）。水深110cmのインフィニティ露天風呂は冬季に常温水を張って深い水風呂としても使える"),
("外気浴・休憩","3階のととのいテラス（北北東向き、オーシャンビュー）"),
("客室タイプ","鉄筋コンクリート造3階建て・延床105㎡・定員6名。ダブルベッド3台（リビング1＋寝室2）"),
("所在地・アクセス","沖縄県国頭郡本部町（詳細住所は予約確定後に案内される形）。美ら海水族館まで車で約5分、ジャングリア沖縄まで約23分（プレスリリース）"),
("開業","2025年12月にMakuakeで先行宿泊券を販売し、一般予約は2026年2月上旬開始と発表。現在は予約サイトで販売中であることを確認"),
("公式確認日",CTA+"（運営のプレスリリースとMakuakeのプロジェクトページで確認）")],
["<strong>水風呂にチラーが付いている。</strong>沖縄のヴィラはプールや常温水で代用する形が多く、冷やす機械まで入っているのは本部町ではっきり差が出る点です。",
"<strong>ベンチがコの字型で6名全員が同時に入れる。</strong>定員とサウナの収容が一致していて、貸切の全員が同じ熱を共有できます。",
"<strong>建物に沖縄の素材が使われている。</strong>センダンの大木のテーブルや、沖縄の土の漆喰「レキオライム」が寝室の天井に使われていると運営が書いています。"],
["詳細住所は公開されていません。予約確定後に案内される形なので、レンタカーの行程は本部町起点で組んでください。","一般予約の開始時期や販売経路は発表時点の情報です。最新の販売状況は予約サイト側で確認してください。"],
[("../articles/kyushu-okinawa-sauna-rooms.html","九州地方・沖縄で客室サウナ付きの宿を選ぶ"),("privatepool-villa-motobu.html","プライベートプールヴィラもとぶ（沖縄・本部町）")],
"本部町は既掲載だけでもThe Pool & Sauna Villa MOTOBUとプライベートプールヴィラもとぶがあり、ここで3軒目です。プール中心の2軒に対して、こちらはサウナと水風呂の設計が先に来ています。",
"https://www.makuake.com/project/merivas_motobu/（運営のMakuakeプロジェクトページ）")

# sitemap へ新規3件追加
sm=ROOT/"sitemap.xml"; t=sm.read_text(encoding="utf-8")
for slug in ["cymbals-iwaizumi","hibiki-no-yado","merivas-motobu"]:
    loc=f"https://saunaoyado.com/hotel/{slug}.html"
    if loc not in t:
        t=t.replace("</urlset>", f'<url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>0.8</priority></url>\n</urlset>')
sm.write_text(t,encoding="utf-8"); print("sitemap updated")

# 記事更新: 北海道地方・東北地方 (東北地方14→16, 合計34→36)
p=ROOT/"articles/hokkaido-tohoku-sauna-rooms.html"; t=p.read_text(encoding="utf-8")
t=t.replace("北海道地方20軒・東北地方14軒","北海道地方20軒・東北地方16軒").replace("東北地方は<strong>14軒</strong>","東北地方は<strong>16軒</strong>").replace("掲載34軒","掲載36軒")
anchor='<li><a href="../hotel/lakehide-konan.html">Lakehide Konan（猪苗代湖畔）</a>'
add='<li><a href="../hotel/cymbals-iwaizumi.html">CYMBALS（岩泉）</a> — ふれあいランド岩泉の再生組。客室andtimeの室内サウナと、グランピング棟のバレルサウナ。サウナ付きはタイプ限定です。</li>\n<li><a href="../hotel/hibiki-no-yado.html">響きの宿（須賀川）</a> — 敷地全体が1日1組。8名用バレルサウナと水風呂まで貸切側にあります。</li>\n'
assert anchor in t; t=t.replace(anchor, add+anchor)
p.write_text(t,encoding="utf-8"); print("article hokkaido-tohoku updated")

# 記事更新: 九州地方・沖縄 (沖縄15→16)
p=ROOT/"articles/kyushu-okinawa-sauna-rooms.html"; t=p.read_text(encoding="utf-8")
t=t.replace("九州地方27軒・沖縄15軒","九州地方27軒・沖縄16軒").replace("沖縄は<strong>15軒</strong>","沖縄は<strong>16軒</strong>")
anchor='<li><a href="../hotel/privatepool-villa-motobu.html">プライベートプールヴィラもとぶ</a>'
add='<li><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU（本部町）</a> — 2026年組の新顔。HARVIA LEGEND125にチラー付き水風呂と、沖縄では珍しく「冷やし方」まで設計されています。住所は予約確定後の案内です。</li>\n'
assert anchor in t; t=t.replace(anchor, add+anchor)
p.write_text(t,encoding="utf-8"); print("article kyushu-okinawa updated")
