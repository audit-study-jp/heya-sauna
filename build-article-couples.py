#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""シーン軸 第1弾: 記事「カップル・夫婦で楽しむサウナ付き客室」追加
選定は facilities.json の couple_fit (生成器 COUPLE_VERIFIED が正本・文脈確認済み) に従う。
"""
import json, io
BASE = '/home/hatch/workspace/sauna-site/'
src = open(BASE + 'articles/private-sauna-hotels.html', encoding='utf-8').read()
KH = src[src.index('<header'):src.index('<main>')]
KF = src[src.index('</main>') + len('</main>'):]

data = json.load(open(BASE + 'facilities.json', encoding='utf-8'))
facs = {f['slug']: f for f in data['facilities']}
couples = [f for f in data['facilities'] if f.get('couple_fit')]
total = data['individual_pages']
N = len(couples)
slug = 'couples-sauna-rooms'
title = f'カップル・夫婦で楽しむサウナ付きの宿｜2人で泊まれることを公式で確認した{N}軒'
desc = (f'カップルや夫婦で泊まりたいサウナ付きの宿を、対象客室にサウナがあり2名で泊まれることを公式情報で確認できた宿だけに絞って紹介します。'
        f'サウナ室に2名同時に入れるかどうかは別の確認で、できた宿にはその旨を分けて表示しています。掲載{total}軒のうち、確認できた{N}軒をエリア別にまとめました。')

ld1 = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
                  "url": f"https://saunaoyado.com/articles/{slug}.html",
                  "author": {"@type": "Organization", "name": "サウなお宿 編集部"},
                  "datePublished": "2026-12-06", "dateModified": "2026-12-07"}, ensure_ascii=False)
ld2 = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
    {"@type": "ListItem", "position": 2, "name": "読みもの", "item": "https://saunaoyado.com/#read"},
    {"@type": "ListItem", "position": 3, "name": title, "item": f"https://saunaoyado.com/articles/{slug}.html"}]}, ensure_ascii=False)
ld3 = None  # unit18: ItemList is built from curated representatives below
faq = [
    ("カップルで同じサウナに一緒に入れますか？",
     "客室の宿泊定員と、サウナ室に同時に入れる人数は別の話です。この特集の掲載条件は「対象客室に2名で宿泊できること」で、サウナの同時利用人数まで保証するものではありません。同時利用が公式情報で確認できた宿には「サウナ2名同時利用可」と分けて表示しています。それ以外の宿は、各施設ページのスペック表と公式案内で確認してください。"),
    ("水着は必要ですか？",
     "施設ごとの公式案内がある場合だけ、各施設ページに記載しています。客室専用の設備でも宿の利用ルールが優先します。館内貸切型は宿ごとに案内が異なるため、予約時に確認してください。"),
    ("記念日や特別な日に向く宿はありますか？",
     "1日1室限定の客室や、最上位のスイートが対象になっている宿が特集内にあります。GOOD NATURE HOTEL KYOTOのガーデンビューテラスルーム（1日1室限定）、hotel nansuiのPremium Sauna Suite（全33室中1室）、リッチモンドホテル仙台の花京院（1日1組限定）などです。日程が決まったら早めの確認が無難です。"),
]
ld4 = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)

head = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script><script type="application/ld+json">{ld3}</script><script type="application/ld+json">{ld4}</script></head><body>
"""

AREA_ORDER = ["hokkaido", "tohoku", "kanto", "chubu", "kansai", "chugoku", "shikoku", "kyushu", "okinawa"]
AREA_NAME = {"hokkaido": "北海道地方", "tohoku": "東北地方", "kanto": "関東地方", "chubu": "中部地方", "kansai": "関西地方",
             "chugoku": "中国地方", "shikoku": "四国地方", "kyushu": "九州地方", "okinawa": "沖縄"}
FEATURED = ["richmond-sendai", "milione-jozankei"]

# P1 unit14 (2026-12-06): 3-stage classification from existing confirmed data only
# (data/sauna-type.json + couple_basis). No new facts.
import re as _re
_type_map = json.load(open(BASE + 'data/sauna-type.json', encoding='utf-8'))
def stage_of(f):
    types = _type_map.get(f["slug"], "").split()
    basis = " ".join(f.get("couple_basis") or [])
    if "room" in types:
        return 1
    if "villa" in types or _re.search(r"一棟貸|棟貸し|1日1組|一日一組|完全貸切|一軒家", basis):
        return 2
    if "private" in types or _re.search(r"貸切|個室サウナ|プライベートサウナ", basis):
        return 3
    if "客室" in basis or "部屋" in basis:
        return 1
    return 3
def short_loc(f):
    loc = f.get("location") or ""
    pref = f.get("prefecture") or ""
    m = _re.search(r"[県府都](.+?[市区町村])", loc)
    if m:
        return pref + m.group(1)
    m = _re.search(r"北海道(.+?[市区町村])", loc)
    if m:
        return "北海道地方" + m.group(1)
    return pref
STAGES = [(1, "部屋にサウナ×2名以上で泊まれる"), (2, "棟・ヴィラごと貸切"), (3, "館内の貸切サウナを2人で")]
stage_counts = {s: sum(1 for f in couples if stage_of(f) == s) for s, _ in STAGES}

# unit18 (2026-12-07): replace the flat full listing (a copy of /search/) with
# per-area curation: up to 3 representatives per area + a deep link to /search/
# with the couple query. Representatives: stage1 first, then Agoda-ready, then
# price-known, so the picks are the most bookable, most room-sauna-like stays.
def rep_key(f):
    return (0 if stage_of(f) == 1 else 1 if stage_of(f) == 2 else 2,
            0 if f.get("has_agoda_a8") else 1,
            0 if f.get("price_min") else 1,
            f["name"])
REPS = []
area_sections = ""
for area in AREA_ORDER:
    lst = [f for f in couples if f["area"] == area]
    if not lst:
        continue
    lst.sort(key=rep_key)
    reps = lst[:3]
    REPS.extend(reps)
    cards = ""
    for f in reps:
        basis = "／".join(f["couple_basis"])
        star = "（まず見たい2軒で詳しく紹介）" if f["slug"] in FEATURED else ""
        pair = '／サウナ2名同時利用可（公式確認）' if f.get('sauna_pair_ok') else ''
        cards += (f'<div class="card"><h3><a href="../hotel/{f["slug"]}.html">{f["name"]}</a></h3>'
                  f'<p>{short_loc(f)}</p><p>2名宿泊可｜{basis}{pair}{star}</p></div>\n')
    area_sections += (f'<h2>{AREA_NAME[area]}の2人で泊まれる宿（{len(lst)}軒から代表{len(reps)}軒）</h2>\n'
                      f'<div class="grid">\n{cards}</div>\n'
                      f'<p><a href="../search/?who=couple&area={area}">{AREA_NAME[area]}の2名で泊まれる宿 全{len(lst)}軒を条件検索で見る</a>（人数2人で絞り込み済み）</p>\n')
ld3 = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": "カップル・夫婦で楽しむサウナ付き客室（エリア別代表）",
                  "numberOfItems": len(REPS), "itemListElement": [
                      {"@type": "ListItem", "position": i + 1, "name": f["name"],
                       "url": f"https://saunaoyado.com/hotel/{f['slug']}.html"} for i, f in enumerate(REPS)]}, ensure_ascii=False)

faq_html = "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in faq)

main = f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">カップル・夫婦で楽しむサウナ付き客室</span></nav>
<h1>カップル・夫婦で楽しむサウナ付き客室</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。掲載内容は各施設ページの公式確認日時点の情報です。</p>
<p class="catch-copy">日々の喧騒を忘れて、大切な人と最高のととのいを。</p>
<p class="lead">ふつうのサウナは男女別で、特に異性どうしでは、入る場所も、ととのう時間も、別々になってしまう。泊まる部屋や棟に専用のサウナがある宿なら、誰の目も気にすることなく、ふたりのペースで熱と水を行き来できる。ただし「2人で泊まれる」ことと「サウナ室に2人同時に入れる」ことは別で、この特集では混ぜていません。掲載条件は、対象客室にサウナがあり、2名で泊まれることを公式情報で確認できたことです。サウナの同時利用人数が確認できた宿には、その旨を分けて表示している。椅子が2台ある、水風呂と湯船の2槽がある、といった「並んで休める」設備は、人数の代わりではなく設備の情報として併記している。この特集では、部屋にサウナがある宿、棟まるごと貸切の宿、館内の貸切サウナを2人で使える宿を分けて数え、下の一覧はエリアごとに代表の宿だけを挙げています。全軒は各エリアの見出しの下のリンクから、2人で泊まれる条件で絞った検索ページで見られます。掲載{total}軒のうち、条件を確認できた{N}軒です。内訳は、部屋にサウナがあり2名以上で泊まれる宿が{stage_counts[1]}軒、棟・ヴィラごと貸切が{stage_counts[2]}軒、館内の貸切サウナを2人で使える宿が{stage_counts[3]}軒です（内訳は代表タイプによる分類で、複数の形に当てはまる宿は主たる形で数えています）。</p>
<h2>この特集の選び方</h2>
<p>「カップル向け」と名乗るだけの宿は入れていません。掲載の必須条件は1つです。</p>
<ul>
<li><strong>対象客室にサウナがあり、その客室に2名で宿泊できること</strong>——公式情報で確認できた宿だけを選んでいます。</li>
</ul>
<p>次の情報は、掲載条件ではなく「ふたりの過ごし方」を選ぶための併記です。</p>
<ul>
<li><strong>サウナ2名同時利用可</strong>——対象サウナ自体の定員・同時利用が公式に明記されている場合だけ表示します。</li>
<li><strong>ととのいチェアが2台ある</strong>——休む時間が「順番」にならず、2人で並んで同じ景色を見られます。</li>
<li><strong>風呂が2槽ある</strong>——水風呂と湯船の両方があり、行き来できます。</li>
</ul>
<p>条件を確認できなかった宿は、良し悪しの判断ではなく「未確認」として外しています。確認が取れた宿は順次この特集へ足していきます。</p>
<h2>まず見たい2軒</h2>
<h3><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台（仙台）</a></h3>
<p>客室サウナの室内から、スピーカー越しにテレビを眺めながら入れます。水風呂（チラーで常時12℃）と湯船の2槽を行き来でき、ととのいスペースにはインフィニティチェアが2台。入る熱さは一人ずつでも、休む時間は2人で並べる構成です。最上位の花京院は68㎡・1日1組限定で、ikiストーブのセルフロウリュもできます。仙台駅から徒歩約8分のビジネスホテルでこの内容、という意外さも含めて、まず見たい1軒です。</p>
<h3><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a></h3>
<p>最上階13階・地上45mの特別室に付く展望サウナは、大きなガラス窓の先に定山渓の朝日岳と渓谷が広がります。フィンランド式のセルフロウリュは最大85℃まで調節でき、rentoのサウナフレグランスが数種類、Bluetoothで好きな音楽も流せる。テラスには水風呂（15〜20℃）とリクライニングチェアが2台並びます。72〜114㎡という広さまで含めて、「2人だけのサウナ」を最上級の形にした部屋です。</p>
{area_sections}<h2>よくある質問</h2>
{faq_html}<h2>関連リンク</h2>
<ul>
<li><a href="private-sauna-hotels.html">プライベートサウナのあるホテル・宿まとめ</a></li>
<li><a href="choose-by-purpose-and-budget.html">目的別・予算別に選ぶサウナ付き客室</a></li>
<li><a href="sauna-rooms-nationwide.html">サウナ付き客室のある宿 全国まとめ</a></li>
<li><a href="booking-checklist-sauna-room.html">客室サウナ付きの宿、予約前に確認したい7つのこと</a></li>
</ul>
</main>
"""
_html = head + KH + main + KF
assert '>None<' in _html  # ld3 placeholder (built after head; swapped in here)
_html = _html.replace('<script type="application/ld+json">None</script>',
                      '<script type="application/ld+json">' + ld3 + '</script>')
with io.open(BASE + 'articles/' + slug + '.html', 'w', encoding='utf-8') as fh:
    fh.write(_html)
print('wrote article:', slug, 'facilities:', N)

# sitemap (冪等: 既にあれば何もしない)
sm = open(BASE + 'sitemap.xml', encoding='utf-8').read()
if slug not in sm:
    sm = sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/articles/{slug}.html</loc><lastmod>2026-12-06</lastmod><priority>0.9</priority></url>\n</urlset>')
    open(BASE + 'sitemap.xml', 'w', encoding='utf-8').write(sm)
    print('sitemap updated')
else:
    print('sitemap: already present, skipped')
