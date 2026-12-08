#!/usr/bin/env python3
import re
from pathlib import Path
ROOT=Path(__file__).parent
src=(ROOT/"hotel/sauna-cottage-akiu.html").read_text(encoding="utf-8")
header=src[src.index('<header'):src.index('<main>')]
footer=src[src.index('<footer'):src.index('</body>')]
D="2026年12月6日"

def page(slug,title,desc,name,area,area_name,pref,pref_slug,conclusion,spec,reasons,notes,related,extra,official):
    head=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "LodgingBusiness", "name": "{name}", "url": "https://saunaoyado.com/hotel/{slug}.html", "description": "{desc}", "address": {{"@type": "PostalAddress", "addressCountry": "JP", "streetAddress": "沖縄県国頭郡今帰仁村字崎山450-13"}}}}</script></head><body>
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
<h2>気になるところ</h2>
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

page("coco-villa-okinawa-nakijin",
"COCO VILLA 沖縄今帰仁｜崎山の高台、HARVIAとチラー付き水風呂、サウナからそのままプールへ｜サウなお宿",
"沖縄県国頭郡今帰仁村字崎山450-13のCOCO VILLA 沖縄今帰仁。公式サイトで、HARVIA製ストーブの室内サウナ（セルフロウリュ可・3〜4名）、チラー付き水風呂（1名）、プライベートプール、3LDK・最大12名（推奨6名）、チェックイン15:00／アウト11:00、2026年6月12日開業を確認。",
"COCO VILLA 沖縄今帰仁（沖縄・今帰仁村）","okinawa","沖縄","沖縄県","okinawa",
"ここは<strong>東シナ海へ夕日が沈む高台に立つ、平屋1棟の貸切ヴィラ</strong>です。売りは眺めよりも動線で、公式サイトが「サウナでととのったままプールへ、そのまま飛び込める動線にこだわりました」と自分で書いています。水風呂にはチラーが付き、サウナはサウナシュラン2021で全国7位のSAUNAグリンピアのオーナーがフル監修。沖縄北部の拠点として、美ら海水族館まで車で約15分です。",
[("対象","1棟貸しヴィラ全体（1日1組・無人チェックイン）のプライベートサウナ"),
("サウナ種別","室内サウナ（造作）。熱源は電気式、ストーブはHARVIA。収容3〜4名（公式サイトのサウナ室スペック表）"),
("セルフロウリュ","可（公式サイトに明記）"),
("水風呂","あり。チラー（saunature）付き、収容1名。利用後はチェックアウトまでに水を抜くルール"),
("プール","プライベートプールあり。サウナからプールへ続く動線が公式サイトの設計上の売り"),
("外気浴・休憩","あり。ととのい用チェア完備、外気浴スペースあり（公式サイト）"),
("客室タイプ","平屋3LDK。洋室3室にセミダブルベッド各2台。最大12名（推奨6名）、駐車場は敷地内に最大2台"),
("その他の設備","BBQグリル（電気）、焚き火可（林野火災警報・注意報の発令時は禁止）。ペット不可、全館禁煙（公式サイト）"),
("所在地・アクセス","沖縄県国頭郡今帰仁村字崎山450-13。那覇空港から車でおよそ1時間半、沖縄自動車道・許田ICから約35分。美ら海水族館まで車で約15分、古宇利島へもアクセス良好（公式サイト）"),
("開業","2026年6月12日にグランドオープン（運営のプレスリリース）"),
("公式確認日",D+"（公式サイトの施設ページで確認。開業日は運営のプレスリリースで確認）")],
["<strong>水風呂が1名用で、プールがその先にある。</strong>冷やす場所が水風呂（1名）とプール（全員）の二段構えで、大人数の日ほどプール側が本命になります。",
"<strong>サウナの監修者に名前がある。</strong>SAUNAグリンピアのオーナーがフル監修と公式が明記していて、HARVIA＋セルフロウリュ＋チラーの組み立てにもその意図が出ています。",
"<strong>薪とタオルが宿泊に含まれる。</strong>焚き火用の薪は1泊目2バケツ、タオルは1泊につき1人1セットが無料分。追加は有料で、注文はチェックイン日の3日前までです。"],
["水風呂は1名用です。グループで回す場合はプールと併用する前提で計画してください。","水風呂の水はチェックアウトまでに抜く決まりです。最終日の朝サウナは時間に余裕を持ってください。","21:00〜翌8:00は騒音禁止時間で、屋外設備（BBQ・焚き火・サウナ）の利用もこの時間帯は控えるルールです。夜の外気浴は静かに。","ナイトウェアの用意はありません。持参が必要です。"],
[("../articles/kyushu-okinawa-sauna-rooms.html","九州地方・沖縄で客室サウナ付きの宿を選ぶ"),("../articles/pool-after-sauna.html","サウナのあと、そのままプールへ入れる宿"),("merivas-motobu.html","MERIVAS MOTOBU（沖縄・本部町）")],
"今帰仁村の掲載は古宇利島のOne Suite THE GRANDに続く形ですが、こちらはホテルではなく無人の一棟貸しです。本部町のMERIVAS MOTOBUと並べると、北部は「チラー付き水風呂のある貸切」が2軒並ぶエリアになりました。違いは水の先で、MERIVASは水深110cmの露天風呂、こちらはプールです。",
"https://coco-villa.jp/villa/okinawa-nakijin/（公式サイト）")

# sitemap
sm=ROOT/"sitemap.xml"; t=sm.read_text(encoding="utf-8")
for slug in ["coco-villa-okinawa-nakijin","articles/pool-after-sauna"]:
    loc=f"https://saunaoyado.com/{'hotel' if '/' not in slug else ''}/{slug}.html" if '/' not in slug else f"https://saunaoyado.com/{slug}.html"
    if loc not in t:
        t=t.replace("</urlset>", f'<url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>0.8</priority></url>\n</urlset>')
sm.write_text(t,encoding="utf-8"); print("sitemap updated")

# --- SAND BEIGE 公式本体精読の反映 ---
p=ROOT/"hotel/sand-beige-sanuki.html"; t=p.read_text(encoding="utf-8")
newdesc="香川県さぬき市小田2670のSAND BEIGE。公式サイトで、漁船をリノベーションした舟形サウナ（SHIP SAUNA）、瀬戸内海国立公園・大串半島の一棟貸しヴィラ、チェックイン15:00〜17:00／チェックアウト10:00、定員最大10名（公式サイト予約の場合）を確認。サウナの横にパノラマビューデッキ、連泊は最大10日まで。"
t=re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{newdesc}">', t, count=1)
t=t.replace('content="香川県さぬき市小田のSAND BEIGE。一休.comの施設提供情報で、瀬戸内海国立公園・大串半島に立つ1棟（100㎡・定員1〜9名）の貸切ヴィラに舟形サウナがあり、ヴィラから海まで3秒と案内されていることを確認。チェックイン15:00〜17:00、チェックアウト10:00、ペット不可。"', f'content="{newdesc}"')
t=t.replace('"description": "香川県さぬき市小田のSAND BEIGE。一休.comの施設提供情報で、瀬戸内海国立公園・大串半島に立つ1棟（100㎡・定員1〜9名）の貸切ヴィラに舟形サウナがあり、ヴィラから海まで3秒と案内されていることを確認。チェックイン15:00〜17:00、チェックアウト10:00、ペット不可。"', f'"description": "{newdesc}"')
t=t.replace("<td>一棟貸しのヴィラ1棟（100㎡、定員1〜9名）。客室数は1室（一休.comの施設提供情報）</td>",
"<td>一棟貸しのヴィラ1棟。定員は最大10名（公式サイト予約の場合。6歳まで添い寝の子どもは無料）。一休.comの施設提供情報では100㎡・1〜9名と案内されており、予約経路で上限が違う点に注意</td>")
t=t.replace("<td>舟形サウナ。フィンランド式に海で身体をととのえる体験として施設が案内</td>",
"<td>舟形サウナ（SHIP SAUNA）。目の前の瀬戸内海に浮かぶ漁船をサウナへリノベーションしたものと公式サイトが説明。サウナの横に海を眺めるパノラマビューデッキ</td>")
t=t.replace("<td>香川県さぬき市小田2670。高松空港から車で約50分。チェックイン15:00〜17:00／チェックアウト10:00、ペット不可</td>",
"<td>〒769-2103 香川県さぬき市小田2670。高松空港から車で約50分（一休.comの施設提供情報）。チェックイン15:00〜17:00／チェックアウト10:00、連泊は最大10日まで、ペット不可</td>")
t=t.replace("<td>2026年12月6日（一休.comの施設提供情報で確認。公式サイト本体の詳細は予約前に確認）</td>",
"<td>2026年12月6日（公式サイト本体のRoom &amp; Facility／Accessページで確認。面積と空港からの所要時間は一休.comの施設提供情報）</td>")
t=t.replace("<li>公式サイト: 一休.comの施設ページ（施設提供情報）</li>",
"<li>公式サイト: https://sand-beige-2025.com/（公式サイト本体）</li>")
t=t.replace("<li>6名以上の宿泊はメールでの問い合わせが必要と施設が案内しています。価格はプランで変動するため表示していません。</li>",
"<li>定員の上限は予約経路で表示が違います（公式サイト予約は最大10名、一休.comは1〜9名）。大人数の日は予約前に経路側の上限を確認してください。価格はプランで変動するため表示していません。</li>")
p.write_text(t,encoding="utf-8"); print("sand-beige updated")

# 四国地方記事: 最大9名 -> 公式の最大10名
p=ROOT/"articles/shikoku-sauna-rooms.html"; t=p.read_text(encoding="utf-8")
t=t.replace("舟形サウナから海まで3秒の一棟ヴィラ（最大9名）","舟形サウナから海まで3秒の一棟ヴィラ（公式サイト予約で最大10名。サウナは漁船をリノベーションしたものと公式が説明）")
p.write_text(t,encoding="utf-8"); print("shikoku article updated")

# 九州地方・沖縄記事: 沖縄16->17 + COCO追加
p=ROOT/"articles/kyushu-okinawa-sauna-rooms.html"; t=p.read_text(encoding="utf-8")
t=t.replace("九州地方27軒・沖縄16軒まで増えた","九州地方27軒・沖縄17軒まで増えた")
t=t.replace("沖縄は<strong>16軒</strong>になりました","沖縄は<strong>17軒</strong>になりました")
anchor='<li><a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU（本部町）</a>'
add='<li><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁（今帰仁村）</a> — 2026年6月開業。HARVIAの室内サウナ（セルフロウリュ可）にチラー付き水風呂（1名用）と、その先にプール。今帰仁の高台で夕日側に開けた1棟です。</li>\n'
if "coco-villa-okinawa-nakijin" not in t:
    t=t.replace(anchor, add+anchor)
p.write_text(t,encoding="utf-8"); print("kyushu-okinawa article updated")
