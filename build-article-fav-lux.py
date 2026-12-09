#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build-article-fav-lux.py — ブランド横断比較特集「FAV LUX 全5拠点のサウナ付き客室を比べる」生成＋内部リンク接続（冪等）"""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

SLUG = "fav-lux-sauna-rooms-guide"
TITLE = "FAV LUX 全5拠点のサウナ付き客室を比べる｜札幌・飛騨高山・長崎・宮崎・鹿児島の選び方"
H1 = "FAV LUX 全5拠点のサウナ付き客室を比べる — 札幌・飛騨高山・長崎・宮崎・鹿児島の選び方"
DESC = "掲載中のFAV LUX全5拠点（札幌すすきの・飛騨高山・長崎・宮崎・鹿児島天文館）のサウナ付き客室を公式確認情報で比較。客室内に深い水風呂まで備えるスイート型3拠点と、SAUNAGE客室と館内スパ・貸切サウナを使い分ける南九州2拠点の違いを整理しました。"
CRUMB = "FAV LUX 全5拠点のサウナ付き客室を比べる"

FAV_SLUGS = [
    "fav-lux-sapporo-susukino",
    "fav-lux-hida-takayama",
    "fav-lux-nagasaki",
    "fav-lux-miyazaki",
    "fav-lux-kagoshima",
]


def main() -> int:
    # 最新標準ヘッダー・フッターを self-loyly-sauna-rooms.html から抽出
    src = (ROOT / "articles" / "self-loyly-sauna-rooms.html").read_text(encoding="utf-8")
    header = re.search(r'<header class="site">.*?</header>', src, re.S).group(0)
    footer = src[src.index('<footer class="site">'):]

    fdata = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    fac_map = {f["slug"]: f for f in fdata["facilities"]}

    url = f"https://saunaoyado.com/articles/{SLUG}.html"
    ld_art = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": H1,
        "description": DESC,
        "url": url,
        "author": {"@type": "Organization", "name": "サウなお宿 編集部"},
        "publisher": {
            "@type": "Organization",
            "name": "サウなお宿",
            "url": "https://saunaoyado.com/",
            "logo": {"@type": "ImageObject", "url": "https://saunaoyado.com/assets/logo.svg"},
        },
        "datePublished": "2026-12-09",
        "dateModified": "2026-12-09",
    }
    ld_bc = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
            {"@type": "ListItem", "position": 2, "name": "特集・読みもの一覧", "item": "https://saunaoyado.com/articles/"},
            {"@type": "ListItem", "position": 3, "name": CRUMB, "item": url},
        ],
    }
    ld_il = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "FAV LUX 全5拠点のサウナ付き客室",
        "numberOfItems": len(FAV_SLUGS),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": fac_map[s]["name"],
                "item": f"https://saunaoyado.com/hotel/{s}.html",
            }
            for i, s in enumerate(FAV_SLUGS)
        ],
    }

    body = """<p class="meta">当サイトに掲載中のFAV LUX全5拠点（札幌すすきの・飛騨高山・長崎・宮崎・鹿児島天文館）を対象に、各施設ページで確認済みの公式情報をもとに比較しています（2026年12月9日時点）。</p>
<p class="lead">広いバンクベッドの寝室から数歩でサウナ室へ入り、熱い蒸気を浴びてから冷たい水と夜の静けさに身を預ける。グループや家族で泊まれるホテルとして知られるFAV LUXですが、実は拠点によって「客室サウナの作り方」と「冷まし方」が驚くほど違います。部屋のなかに深い水風呂まで備えるスイート型の3拠点と、客室サウナに加えて館内スパや貸切サウナを使い分けられる南九州の2拠点。旅の人数と冷やし方の好みで迷わないよう、5拠点の差分を並べました。</p>

<h2>比較早見表：同じブランドでも水風呂と定員がこれだけ違う</h2>
<div class="table-wrap">
<table class="compare">
<thead>
<tr><th>施設名</th><th>対象客室・定員</th><th>サウナの仕様</th><th>客室の水・冷まし方</th><th>休憩・外気浴</th></tr>
</thead>
<tbody>
<tr><td><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a></td><td>サウナ付きスイート（68㎡・4名／70㎡・6名）</td><td>Harvia製ボタン式ロウリュ</td><td>深さ90cmの水風呂・冷水シャワー</td><td>室内ととのいスペース</td></tr>
<tr><td><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a></td><td>サウナスイート（1日1組・83㎡・最大8名）</td><td>フィンランド式×モリス式（セルフロウリュ可）</td><td>深めのバイブラ機能付き水風呂</td><td>バルコニー</td></tr>
<tr><td><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a></td><td>最上階サウナスイート（83㎡・6名）</td><td>フィンランド式×モリス式（客室ロウリュは確認中）</td><td>深めの水風呂（館内にも90cm水風呂）</td><td>ルーフトップラウンジ</td></tr>
<tr><td><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a></td><td>SAUNAGE付き客室（40㎡・2名／83㎡・6名ほか）</td><td>客室SAUNAGE（ロウリュ確認中）</td><td>客室は確認中（館内スパに15℃・9℃チラー水風呂）</td><td>館内スパにととのいテラス</td></tr>
<tr><td><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a></td><td>SAUNAGE付き客室・最上階スイート（60〜80㎡・4〜6名）</td><td>客室SAUNAGE（貸切サウナはロウリュ可）</td><td>チラー付きオーバーヘッドシャワー（貸切に15℃水風呂）</td><td>スイートにバルコニー</td></tr>
</tbody>
</table>
</div>

<h2>💧 部屋の中に「深い水風呂」までそろうスイート型 — 札幌・飛騨高山・長崎</h2>
<p><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（北海道・札幌市）は、68㎡（定員4名）と70㎡（定員6名）のサウナ付きスイートに、Harvia製のボタン式ロウリュストーブと深さ90cmの水風呂を備えています。柄杓の水加減に迷わずボタンひとつで蒸気が立ち、すぐ隣の深い水風呂へ肩まで沈める明快な動線がいいところ。休憩は室内のととのいスペースで完結するため、吹雪く冬の札幌でも窓を開けずにぬくもりの余韻を楽しめます。</p>
<p><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜・高山市）はJR高山駅から徒歩約3分の立地にあり、サウナスイートは83㎡・定員最大8名の1日1組限定です。熱の作り方はフィンランド式とモリス式を掛け合わせたハイブリッドサウナで、ケルケスストーンへのセルフロウリュが可能。さらに深めの水風呂にはバイブラ機能が付いており、泡に羽衣を剥がされたあとバルコニーへ出て飛騨の山の空気に当たる流れは、5拠点のなかでも熱と冷の輪郭が際立つ一室です。</p>
<p><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>（長崎・長崎市）も最上階スイート3タイプのひとつとして83㎡・定員6名のサウナスイートを持ち、高山と同じフィンランド式×モリス式のハイブリッドサウナと深めの水風呂を客室内に備えます。大きな違いは休む場所で、最上階スイートの宿泊者が使えるルーフトップラウンジへ上がって港町の夜風を受けられること。なお客室サウナのロウリュ可否は公式明記を確認中ですが、館内のBath＆Saunaではセルフロウリュと深さ90cmの水風呂・外気浴テラスが公式に案内されています。</p>

<h2>🌿 客室「SAUNAGE」と館内の冷水を組み合わせる — 宮崎・鹿児島天文館</h2>
<p><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>（宮崎・宮崎市）は大淀川沿いで全室リバービューのロケーションです。客室には笹野美紀恵氏プロデュースの「SAUNAGE」が入り、83㎡（定員6名）だけでなく40㎡キング（定員2名）の部屋が用意されているのが頼もしい特徴。6〜8名の広いスイートだと広すぎるふたり旅でも、川景色を見ながら部屋で汗をかけます。客室側の水風呂とロウリュは確認中ですが、館内スパにオートロウリュサウナと15℃・9℃の2種類のチラー付き水風呂、ととのいテラスがそろっており、部屋でのひと汗と館内の強冷水を往復する滞在が組めます。</p>
<p><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島・鹿児島市）もSAUNAGE付きの客室（60㎡・定員4名／6名、80㎡・定員6名など）を展開しつつ、客室内の冷まし方として「チラー付きオーバーヘッドシャワー」を明記しているのが独自の工夫です。頭上から冷水を浴びてスイートのバルコニーで夜風に当たる軽快な回し方ができ、しっかり湯船の水に浸かりたい夜は館内の貸切サウナ（セルフロウリュ可・15℃で深さ90cmの水風呂・外気浴テラス付き）を併用する二段構えも選べます。</p>

<h2>人数と目的で決める、5拠点の選び分け</h2>
<ul class="check">
<li><strong>部屋を出ずにロウリュ・深い水風呂・外気浴まで全部そろえたいなら</strong>、1日1組・最大8名の<a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>がいちばん条件が明確です。</li>
<li><strong>冬の寒さや天気を気にせず室内で完結させたいなら</strong>、ボタン式ロウリュと深さ90cm水風呂・室内休憩がそろう<a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>が向きます。</li>
<li><strong>ふたり旅にちょうどいい40㎡クラスから選びたいなら</strong>、定員2名のキング客室があり大淀川を望む<a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>が候補に入ります。</li>
<li><strong>最上階の開放感や館内サウナとの入り比べを楽しみたいなら</strong>、ルーフトップラウンジのある<a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>、またはチラーシャワー客室と館内貸切サウナを持つ<a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>を比べてみてください。</li>
<li>同じブランド横断で一棟貸しアウトドア系を比べたい場合は<a href="earthboat-all-locations-guide.html">Earthboat全11拠点の選び方</a>や<a href="hakone-rakuten-stay-sauna-rooms.html">箱根のRakuten STAY 3軒比較</a>、大人数で泊まれる部屋を広く探すなら<a href="family-group-sauna-rooms.html">家族・グループ4人以上のサウナ宿まとめ</a>もあわせてどうぞ。</li>
</ul>"""

    html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜サウなお宿</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{TITLE}｜サウなお宿"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{json.dumps(ld_art, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_bc, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_il, ensure_ascii=False)}</script></head><body>
{header}
<main class="wrap">
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><a href="index.html">特集・読みもの</a><span class="sep">›</span><span class="current">{CRUMB}</span></nav>
<h1>{H1}</h1>
{body}
</main>
{footer}"""

    out_path = ROOT / "articles" / f"{SLUG}.html"
    out_path.write_text(html, encoding="utf-8")
    print("wrote article:", out_path.relative_to(ROOT))

    # 1. FAV LUX 5施設の「関連リンク」から本記事へ内部リンク追加（冪等）
    link_li = f'<li><a href="../articles/{SLUG}.html">{TITLE}</a></li>\n'
    for s in FAV_SLUGS:
        hp = ROOT / "hotel" / f"{s}.html"
        ht = hp.read_text(encoding="utf-8")
        if f"{SLUG}.html" not in ht:
            ht = ht.replace("<h2>関連リンク</h2>\n<ul>\n", "<h2>関連リンク</h2>\n<ul>\n" + link_li, 1)
            hp.write_text(ht, encoding="utf-8")
            print("linked from hotel:", s)

    # 2. index.html #read の特集セクション先頭にカードを追加し見出し件数を実カード数と一致させる（冪等）
    ip = ROOT / "index.html"
    it = ip.read_text(encoding="utf-8")
    if f"articles/{SLUG}.html" not in it:
        card = (
            f'<div class="card rv"><h3><a href="articles/{SLUG}.html">{H1}</a></h3>'
            f'<p>ブランド比較特集。札幌すすきの・飛騨高山・長崎・宮崎・鹿児島天文館のFAV LUX全5拠点を、客室内の深い水風呂の有無・定員（2〜8名）・休憩場所の違いで比較しました。</p></div>\n'
        )
        sec_i = it.find('<h3 class="read-cat">特集（')
        assert sec_i >= 0
        c_i = it.find('<div class="card', sec_i)
        assert c_i >= 0
        it = it[:c_i] + card + it[c_i:]
        # 特集（N本）を実カード数で再計算
        rs = it.find('<h2 id="read">')
        re_ = it.find('<section class="closing', rs + 10)
        seg = it[rs:re_]
        chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', seg)
        for ci in range(1, len(chunks), 2):
            body_c = chunks[ci + 1] if ci + 1 < len(chunks) else ""
            nc = len(re.findall(r'<div class="card\b', body_c))
            chunks[ci] = re.sub(r"（\d+本）", f"（{nc}本）", chunks[ci])
        it = it[:rs] + "".join(chunks) + it[re_:]
        ip.write_text(it, encoding="utf-8")
        print("updated index.html #read")

    # 3. sync-articles-index.py で articles/index.html と sitemap.xml を同期
    subprocess.run([sys.executable, str(ROOT / "sync-articles-index.py")], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
