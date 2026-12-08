#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-seo-agy-20261208-p0b.py — サウなお宿 SEO実装パッチ第2弾（新規4大ハブ記事＋内部リンク網＋sitemap同期・冪等）

実装内容:
  - P0-2: 4大ミッシングクラスタの新規ハブ記事を作成
      1. articles/self-loyly-sauna-rooms.html（セルフロウリュ可 102軒）
      2. articles/cold-bath-sauna-rooms.html（専用水風呂・チラー確認済み 138軒）
      3. articles/villa-cottage-sauna-rooms.html（一棟貸し・ヴィラ・コテージ 79軒）
      4. articles/outdoor-air-bath-sauna-rooms.html（専用外気浴スペース確認済み 90軒）
      ※すべて DESIGN.md 準拠、公式確認済み事実のみ、Article + BreadcrumbList + ItemList + FAQPage JSON-LD 完備
  - P0-3(新規ハブ接続・一覧・sitemap・対応表):
      - articles/index.html を全自己canonical記事（95本）で再生成（apply-agy-round6-fixes の正規生成器を使用）
      - index.html の #read 特集セクション先頭へ新設4大ハブカードを追記＆見出し件数同期＋ItemList JSON-LD 拡張（再生成禁止・追記差し替えのみ）
      - articles/sauna-rooms-nationwide.html・private-sauna-hotels.html および関連ガイド・子特集10本から新設4大ハブへの内部リンクを追加
      - sitemap.xml に新規4ページを追加し、今回変更した全正規URLの <lastmod> を 2026-12-08 に更新
      - seo-target-queries.md に新設4大ハブと47都道府県最適化後の対応表を追記
"""
from __future__ import annotations

import html as html_lib
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"

AREAS = [
    ("hokkaido", "北海道"),
    ("tohoku", "東北地方"),
    ("kanto", "関東地方"),
    ("chubu", "中部地方"),
    ("kansai", "関西地方"),
    ("chugoku", "中国地方"),
    ("shikoku", "四国地方"),
    ("kyushu", "九州地方"),
    ("okinawa", "沖縄"),
]


def build_common_header_and_footer(facs: list[dict]) -> tuple[str, str]:
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    u30 = sum(1 for f in elig if f["price_band"] in ("under15000", "15000-30000", "under30000"))
    mid = sum(1 for f in elig if f["price_band"] == "30000-50000")
    o50 = sum(1 for f in elig if f["price_band"] == "over50000")

    header = (
        '<header class="site"><div class="bar">'
        '<a class="logo" href="../index.html">'
        '<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 64 64" aria-hidden="true">'
        '<rect width="64" height="64" rx="14" fill="#0f3524"/>'
        '<g fill="none" stroke="#f3e9d2" stroke-width="3.4" stroke-linecap="round">'
        '<path d="M32 39c-3.5-5.5 3.5-8.5 1-14-1.8-4-5-5.5-4.5-10"/>'
        '<path d="M20.5 39.5c-2.8-4.5 2.8-7 1-11.5"/>'
        '<path d="M43.5 39.5c-2.8-4.5 2.8-7 1-11.5"/></g>'
        '<g fill="#f3e9d2"><rect x="15" y="45" width="34" height="3.6" rx="1.8"/>'
        '<rect x="15" y="50.5" width="34" height="3.6" rx="1.8"/></g></svg>'
        '<span class="wordmark">サウな<em>お宿</em></span>'
        '<span class="tagline">サウナ付き客室の図鑑</span></a>'
        '<nav aria-label="メインメニュー"><a href="../search/">探す</a>'
        '<details class="nav-areas"><summary>エリア</summary><div class="nav-areas-panel">'
        '<a href="../area/hokkaido.html">北海道</a><a href="../area/tohoku.html">東北地方</a>'
        '<a href="../area/kanto.html">関東地方</a><a href="../area/chubu.html">中部地方</a>'
        '<a href="../area/kansai.html">関西地方</a><a href="../area/chugoku.html">中国地方</a>'
        '<a href="../area/shikoku.html">四国地方</a><a href="../area/kyushu.html">九州地方</a>'
        '<a href="../area/okinawa.html">沖縄</a>'
        '<a class="all" href="../index.html#areas">すべてのエリア</a></div></details>'
        '<a href="../articles/couples-sauna-rooms.html">ふたりで</a>'
        '<details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel">'
        '<a href="../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a>'
        f'<a href="../articles/budget-under-30000.html">1泊30,000円未満（{u30}軒）</a>'
        f'<a href="../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（{mid}軒）</a>'
        f'<a href="../articles/budget-over-50000.html">1泊50,000円以上（{o50}軒）</a>'
        '</div></details>'
        '<a href="../articles/">読みもの</a><a href="../about.html">運営者情報</a>'
        '<a class="lang" href="../en/" lang="en" hreflang="en">English</a></nav></div></header>'
    )
    footer = (
        '<footer class="site"><div class="foot-inner"><div class="foot-grid">'
        '<div><a class="foot-logo" href="../index.html">'
        '<img src="../assets/mark.svg" alt="" width="34" height="34" loading="lazy">サウな<em>お宿</em></a>'
        '<p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p></div>'
        '<div><h2>エリアから探す</h2><ul>'
        '<li><a href="../area/hokkaido.html">北海道</a></li>'
        '<li><a href="../area/tohoku.html">東北地方</a></li>'
        '<li><a href="../area/kanto.html">関東地方</a></li>'
        '<li><a href="../area/chubu.html">中部地方</a></li>'
        '<li><a href="../area/kansai.html">関西地方</a></li>'
        '<li><a href="../area/chugoku.html">中国地方</a></li>'
        '<li><a href="../area/shikoku.html">四国地方</a></li>'
        '<li><a href="../area/kyushu.html">九州地方</a></li>'
        '<li><a href="../area/okinawa.html">沖縄</a></li>'
        '</ul></div>'
        '<div><h2>このサイトについて</h2><ul>'
        '<li><a href="../about.html">運営者情報</a></li>'
        '<li><a href="../privacy.html">プライバシーポリシー</a></li>'
        '<li><a href="../disclosure.html">広告・PR表記について</a></li>'
        '<li><a href="../contact.html">お問い合わせ</a></li>'
        '</ul></div></div>'
        '<div class="foot-bottom"><span>サウなお宿 編集部</span>'
        '<span>掲載情報は各ページ記載の公式確認日時点のものです</span></div></div></footer>'
        '<script src="../motion.js" defer></script>'
        '<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{"token": "f9394a9e18bf4fb493e555b1a6186a3e"}\'></script>'
    )
    return header, footer


def render_hub_article(
    *,
    fname: str,
    title: str,
    description: str,
    crumb_current: str,
    h1: str,
    hero_img: str | None,
    hero_alt: str | None,
    body_html: str,
    item_slugs: list[tuple[str, str]],
    faqs: list[tuple[str, str]],
    header: str,
    footer: str,
) -> str:
    url = f"https://saunaoyado.com/articles/{fname}"
    ld_article = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": h1,
            "description": description,
            "url": url,
            "author": {"@type": "Organization", "name": "サウなお宿 編集部"},
            "publisher": {
                "@type": "Organization",
                "name": "サウなお宿",
                "url": "https://saunaoyado.com/",
                "logo": {"@type": "ImageObject", "url": "https://saunaoyado.com/assets/logo.svg"},
            },
            "datePublished": "2026-12-08",
            "dateModified": "2026-12-08",
        },
        ensure_ascii=False,
    )
    ld_bc = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
                {"@type": "ListItem", "position": 2, "name": "特集・読みもの一覧", "item": "https://saunaoyado.com/articles/"},
                {"@type": "ListItem", "position": 3, "name": crumb_current, "item": url},
            ],
        },
        ensure_ascii=False,
    )
    ld_il = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": crumb_current,
            "numberOfItems": len(item_slugs),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": fac_name,
                    "url": f"https://saunaoyado.com/hotel/{slug}.html",
                }
                for idx, (slug, fac_name) in enumerate(item_slugs)
            ],
        },
        ensure_ascii=False,
    )
    ld_faq = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in faqs
            ],
        },
        ensure_ascii=False,
    )

    esc_title = html_lib.escape(title, quote=True)
    esc_desc = html_lib.escape(description, quote=True)
    esc_crumb = html_lib.escape(crumb_current, quote=True)
    hero_block = ""
    if hero_img and hero_alt:
        hero_block = (
            f'<figure class="article-hero">'
            f'<img src="{hero_img}" alt="{html_lib.escape(hero_alt, quote=True)}" loading="eager">'
            f'<figcaption>※写真は共通イメージです（特定の掲載施設の写真ではありません）</figcaption></figure>\n'
        )

    faq_html = "<h2>よくある質問</h2>\n" + "\n".join(
        f"<h3>{html_lib.escape(q)}</h3>\n<p>{html_lib.escape(a)}</p>" for q, a in faqs
    )

    return f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc_title}</title><meta name="description" content="{esc_desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{esc_title}"><meta property="og:description" content="{esc_desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld_article}</script><script type="application/ld+json">{ld_bc}</script><script type="application/ld+json">{ld_il}</script><script type="application/ld+json">{ld_faq}</script></head><body>
{header}
<main class="wrap">
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><a href="index.html">特集・読みもの</a><span class="sep">›</span><span class="current">{esc_crumb}</span></nav>
<h1>{html_lib.escape(h1)}</h1>
{hero_block}{body_html}
{faq_html}
<p class="meta">掲載情報は各施設ページ記載の公式確認日時点のものです。最新の設備・利用ルールは各施設の公式サイトと予約画面でご確認ください。基準の詳細は<a href="../standards.html">掲載基準と確認方法</a>にまとめています。</p>
</main>
{footer}</body></html>
"""


def main() -> int:
    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = fac_data["facilities"]
    total_n = fac_data["individual_pages"]
    header, footer = build_common_header_and_footer(facs)

    loyly_facs = [f for f in facs if f.get("loyly_status") == "yes"]
    water_facs = [f for f in facs if f.get("water_status") in ("yes", "chiller")]
    water_chiller = [f for f in facs if f.get("water_status") == "chiller"]
    water_alt = [f for f in facs if f.get("water_status") == "alt"]
    villa_facs = [f for f in facs if "villa" in (f.get("sauna_type") or "").split()]
    outdoor_facs = [f for f in facs if f.get("outdoor_status") == "yes"]
    indoor_facs = [f for f in facs if f.get("outdoor_status") == "indoor"]

    def area_cards_html(subset: list[dict], query_param: str) -> str:
        cards = []
        for a_slug, a_name in AREAS:
            cnt = sum(1 for f in subset if f["area"] == a_slug)
            if cnt == 0:
                cards.append(
                    f'<div class="card"><span class="badge">0軒</span><h3><a href="../area/{a_slug}.html">{a_name}</a></h3>'
                    f'<p>この分類軸での該当は現在0軒です。別軸の貸切・客室サウナは<a href="../area/{a_slug}.html">{a_name}の一覧</a>から確認できます。</p></div>'
                )
            else:
                sample_names = "、".join(html_lib.escape(f["name"].split("（")[0]) for f in subset if f["area"] == a_slug)
                short_sample = "、".join([f["name"].split("（")[0] for f in subset if f["area"] == a_slug][:3])
                more = " ほか" if cnt > 3 else ""
                cards.append(
                    f'<div class="card"><span class="badge">{cnt}軒</span>'
                    f'<h3><a href="../search/?{query_param}&amp;area={a_slug}">{a_name}（{cnt}軒を絞り込む）</a></h3>'
                    f'<p>{html_lib.escape(short_sample)}{more}。地域全体は<a href="../area/{a_slug}.html">{a_name}の宿一覧</a>へ。</p></div>'
                )
        return '<div class="grid">\n' + "\n".join(cards) + "\n</div>"

    # ==========================================================================
    # 新規ハブ1: articles/self-loyly-sauna-rooms.html (102軒)
    # ==========================================================================
    n_loyly = len(loyly_facs)
    n_loyly_unknown = sum(1 for f in facs if f.get("loyly_status") == "unknown")
    loyly_body = f"""<p class="meta">対象は、公式サイトや公式発表でロウリュ可（セルフロウリュ・ボタン式ロウリュ含む）を確認できた掲載宿だけです（2026年12月8日時点）。</p>
<p class="lead">熱い石に柄杓で水を落とすと、ジュッと音が鳴って蒸気が天井から降りてきます。大浴場のサウナだと周りの顔色をうかがってしまうあの一杯を、自分の好きな間合いでかけられるのが専用サウナの醍醐味。当サイトの掲載{total_n}軒のうち、公式情報でロウリュ可を確認できた<strong>{n_loyly}軒</strong>を方式と場所の違いで整理しました（公式明記が見つからず「確認中」としている{n_loyly_unknown}軒は数に入れていません）。</p>

<h2>部屋を出ずに柄杓を取れる、客室内セルフロウリュのホテル・旅館</h2>
<p><a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>（北海道・定山渓温泉）は、最上階13階・地上45mの特別室（72㎡／114㎡）に展望サウナを備えています。大きなガラス窓の向こうに朝日岳と渓谷の景色が広がり、フィンランド式のセルフロウリュは最大85℃まで調節できる仕様。rentoのサウナフレグランスも数種類用意され、テラスの水風呂（15〜20℃）まで数歩でつながるのがたまらない一軒です。</p>
<p><a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>（千葉・木更津）は全10室すべてが客室サウナ付きで、室温は最大110℃に届きます。セルフロウリュ用のアロマ水は約20種から選べ、チラー付き水風呂は10℃以下にも設定可能。熱い蒸気を浴びた直後にキンと冷えた水とバルコニーの風へ抜けられる、熱と冷の振れ幅が際立つホテルです。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は池袋駅から徒歩2分ながら全32室にサウナがあり、ドライサウナの客室（檜造り）でセルフロウリュを楽しめます。どの部屋を予約してもサウナが外れない安心感があり、大型バスに氷を入れて冷水浴を作る時間も都心ならではの楽しさ。旅館で探すなら、<a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>（福井・あわら温泉）が11階の2室限定で客室内ロウリュサウナと水風呂を備えており、温泉旅館の落ち着きと蒸気を両立できます。</p>

<h2>茶アロマ・よもぎ・ボタン式——蒸気の香りと仕掛けで選ぶ宿 🌿</h2>
<p><a href="../hotel/ureshino88.html">嬉野八十八</a>（佐賀・嬉野温泉）の別邸ラグジュアリースイートでは、お茶どころ嬉野らしく茶アロマでのセルフロウリュが用意されています。立ち上る湯気に焙じた茶葉のような香ばしさが混じり、水風呂のあとは庭の空気でひと休み。土地の記憶がそのまま蒸気のデザインになっている好例です。</p>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟・妙高）は全9棟のプライベートサウナで、アロマ水ではなく「よもぎパック」を使ったセルフロウリュを案内しています。山の香りが立つ蒸気に包まれたあと、氷入りの水風呂とテラスの外気浴へ移る流れが心地よい一軒。香りにこだわりたい人は<a href="aroma-loyly-sauna-rooms.html">アロマロウリュのある宿16軒</a>もあわせて覗いてみてください。</p>
<p><a href="../hotel/hotel-minato-nishiazabu.html">HOTEL みなと 西麻布</a>（東京・西麻布）は全11室が最高110℃のドライサウナで、アロマ水のセルフロウリュと水風呂・外気浴まで公式に明記されています。また、初めてで水の加減に迷いやすい人には<a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（北海道・札幌）のサウナ付きスイート（68㎡／70㎡）にあるHarvia製ボタン式ロウリュストーブが頼もしい存在。ボタンを押すだけで適量の蒸気が立ち、深さ90cmの水風呂へ迷わず進めます。</p>

<h2>薪ストーブと樽の熱——一棟貸し・ヴィラで蒸気を独占する</h2>
<p><a href="../hotel/sauna9-okutama.html">サウナイン東京奥多摩</a>（東京・奥多摩）は古民家を一棟まるごと貸し切る宿（最大6名）で、100℃超の薪ストーブサウナにセルフロウリュができます。パチパチと爆ぜる火の音を聞きながら蒸気を回し、湧水の水風呂（水深80cm）とウッドデッキへ飛び出す体験は、都内とは思えない野趣。薪の火が好きな人は<a href="wood-fired-sauna-rooms.html">薪サウナのある宿20軒</a>も外せません。</p>
<p><a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>（山梨・忍野）も敷地内の専用小屋に薪サウナを備え、セルフロウリュのあとに専用コールドプランジと屋外クーリングエリアを使える構成。<a href="../hotel/il-azzurri.html">Il Azzurri</a>（静岡・西伊豆）のバレルサウナ付き客室（2室）のように、丸い天井に沿って蒸気が素早く降りてくる樽型も人気があります。樽の形から探すなら<a href="barrel-sauna-rooms.html">バレルサウナのある宿33軒</a>、ストーブ銘柄で選ぶなら<a href="harvia-sauna-rooms.html">HARVIAのストーブがある宿19軒</a>が近道になります。</p>

<h2>9エリア別・ロウリュ確認済みの宿（全{n_loyly}軒）を探す</h2>
<p>全{n_loyly}軒は<a href="../search/?loyly=yes">条件検索の「ロウリュ可」絞り込み</a>で一覧でき、水風呂や予算とも掛け合わせられます。エリアごとの内訳は次のとおりです。</p>
{area_cards_html(loyly_facs, "loyly=yes")}

<h2>失敗しないための確認ポイントと関連ガイド</h2>
<ul class="check">
<li>公式にロウリュ可と書かれていないストーブへ水をかけると、故障や感電の原因になります。当サイトで「確認中」としている宿では自己判断で水をかけず、予約前または現地案内で必ず可否を確かめてください。</li>
<li>同じホテル内でも「スイートはロウリュ可だが通常客室はサウナなし」「貸切サウナだけロウリュ可」と分かれる施設があります。各施設ページの「対象客室」欄を先に確かめるのが鉄則です。</li>
<li>部屋での蒸気の立て方や作法は<a href="loyly-guide.html">客室サウナのロウリュガイド</a>、冷まし方との組み合わせは<a href="cold-bath-sauna-rooms.html">水風呂付きのサウナ付き客室・宿まとめ</a>、全国の全体像は<a href="sauna-rooms-nationwide.html">サウナ付き客室のある宿 全国まとめ</a>からたどれます。</li>
</ul>
"""
    loyly_items = [
        ("milione-jozankei", "定山渓万世閣ホテルミリオーネ"),
        ("old-rookie-kisarazu", "オールドルーキーサウナホテル木更津金田"),
        ("hotel-hisoca-ikebukuro", "hotel hisoca ikebukuro"),
        ("housen-ruri", "グランディア芳泉 瑠璃"),
        ("ureshino88", "嬉野八十八"),
        ("hotel-soboku", "HOTEL SOBOKU"),
        ("hotel-minato-nishiazabu", "HOTEL みなと 西麻布"),
        ("fav-lux-sapporo-susukino", "FAV LUX 札幌すすきの"),
        ("sauna9-okutama", "サウナイン東京奥多摩"),
        ("grandome-oshino", "グランドーム富士忍野 ヴィラフォレスタ"),
        ("il-azzurri", "Il Azzurri"),
    ]
    loyly_faqs = [
        (
            "客室サウナならどの宿でもセルフロウリュができますか？",
            f"いいえ、ストーブの構造によって異なります。サウなお宿の掲載{total_n}軒のうち、公式サイトや公式発表でロウリュ可を確認できているのは{n_loyly}軒です。ドライ専用ストーブに水をかけると故障につながるため、公式明記のある宿を選ぶのが安心です。",
        ),
        (
            "アロマオイルを自分で持ち込んでロウリュしてもよいですか？",
            "宿によってルールが分かれます。備え付けの専用アロマ水や真水のみ可とし、持ち込みオイルを禁止している施設も少なくありません。香りを楽しみたい場合は、最初から専用アロマが用意されている宿を選ぶか、事前に公式サイトの注意事項をご確認ください。",
        ),
        (
            "ロウリュ可で水風呂も付いている宿はどう探せばよいですか？",
            "当サイトの条件検索ページ（/search/）で「ロウリュ可」と「水風呂あり」のチップを両方押すと、2条件を同時に満たす宿だけをその場で絞り込めます。",
        ),
    ]

    # ==========================================================================
    # 新規ハブ2: articles/cold-bath-sauna-rooms.html (138軒)
    # ==========================================================================
    n_water = len(water_facs)
    n_chiller = len(water_chiller)
    n_water_yes = n_water - n_chiller
    n_alt = len(water_alt)
    water_body = f"""<p class="meta">対象は、専用水風呂またはチラー冷水設備があることを公式情報で確認できた掲載宿{n_water}軒です（2026年12月8日時点）。客室バスタブへの水溜め・プール・湖水浴などの代替冷水浴{n_alt}軒は区別して説明します。</p>
<p class="lead">「サウナ付き客室を予約したのに、部屋に行ったら冷水シャワーしかなかった」——客室サウナ選びでいちばん悔しい行き違いがここです。熱くなった体を肩まで水に沈められるかどうかで、その一泊の満足度はまるで変わるもの。掲載{total_n}軒の中から、水風呂・チラー設備を公式確認できた<strong>{n_water}軒</strong>（専用水風呂等の明記{n_water_yes}軒＋チラー・水温明記{n_chiller}軒）を水の冷やし方別にまとめました。</p>

<h2>チラー・水温明記で「冷たさの数字」が読める宿 💧</h2>
<p><a href="../hotel/richmond-sendai.html">リッチモンドホテル仙台</a>（宮城・仙台）は、全Saunaルーム（計9室）に常時12℃のチラー付き水風呂を備えています。晩翠・花京院タイプは温かい湯船も別にある2槽構成で、インフィニティチェアも2台並ぶ本格ぶり。ビジネスや東北旅の拠点でありながら、水の冷たさに一切妥協がない一軒です。</p>
<p><a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>（東京・千駄ヶ谷）は1日1組・50㎡の貸切スイートに約15℃の水風呂を明記しており、HARVIAストーブのロウリュから専用屋外デッキの外気浴まで一直線につながります。大阪の街なかで探すなら<a href="../hotel/dotonbori-crystal2-bekkan.html">道頓堀クリスタルホテルⅡ 別館</a>が15℃の水風呂を公式に掲げており、那覇の<a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>も最上階プレミアツインに水温16.5℃のチラー冷水口を備えています。</p>
<p><a href="../hotel/kahou-tsukioka.html">新潟月岡温泉 白玉の湯 華鳳</a>（新潟・月岡温泉）のように、老舗温泉旅館の客室でありながらチラー完備で約16℃を常時維持する宿も出てきました。季節を問わず安定した冷たさを求める人は、<a href="chiller-cold-bath-rooms.html">チラー付き水風呂のある宿16軒</a>と<a href="water-temperature-sauna-rooms.html">水風呂の水温が数字で分かる宿13軒</a>を先に見るのが正解です。</p>

<h2>地下水・湧水・仕込み水・湖——土地の天然水に身を沈める宿</h2>
<p><a href="../hotel/nasu-bettei-kai.html">那須別邸 回／其の十</a>（栃木・那須）は、130㎡＋テラス40㎡の戸建て客室に八溝杉のサウナ「サ房」を持ち、水風呂には13〜15℃の地下水を引いています。チラーの機械冷えとは違う、やわらかく肌を包む水の感触が魅力。鹿児島・霧島温泉郷の<a href="../hotel/kirinosato.html">霧島雲海の森 銘水の宿 霧の里</a>も、特別室2室に地下200mから汲み上げる「飲める天然水風呂」（製氷機付き）と源泉かけ流し露天風呂を並べています。</p>
<p><a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>（香川・三豊）は旧酒蔵を一棟貸しにした宿で、水風呂はなんと酒造りの仕込み水100%を使った寝湯スタイル。北海道の<a href="../hotel/toya-manseikaku.html">洞爺湖万世閣</a>では西館7階の特別室テラスで洞爺湖の水をかけ流す水風呂に入れます。水源の物語で宿を選びたい人は<a href="natural-water-cold-bath-rooms.html">水風呂の水が天然の宿11軒</a>、肩までしっかり沈める水深にこだわる人は<a href="deep-cold-bath-sauna-rooms.html">深い水風呂のある宿9軒</a>もあわせてどうぞ。</p>

<h2>都心・駅近ホテルの客室内に専用水風呂がある宿</h2>
<p><a href="../hotel/richmond-premier-tokyo-schole.html">リッチモンドホテルプレミア東京スコーレ</a>（東京・押上）は、スカイツリー前の立地で71.8㎡のSpaツインに客室内サウナ室と専用水風呂をゆとりをもって収めています。<a href="../hotel/saunaland-asakusa.html">SAUNALAND ASAKUSA</a>（東京・浅草）も3FグループROOM・4FペアROOMに専用水風呂と外気浴スペースを備え、仲間やパートナーと気兼ねなく回せる作りです。</p>
<p><a href="../hotel/platanus-shinyokohama.html">ホテルプラタナス新横浜</a>（神奈川・新横浜）はプライベートサウナ付き客室14室に約17〜18℃の水風呂があり、氷でさらに温度を調整できる工夫が嬉しいところ。なお、独立した水風呂槽ではなく「客室バスタブに水を張る（氷提供あり）」「プライベートプールや目の前の琵琶湖へ入る」といった代替冷水浴の宿は{n_alt}軒あり、各施設ページのスペック表で正直に書き分けています。</p>

<h2>9エリア別・水風呂確認済みの宿（全{n_water}軒）を探す</h2>
<p>エリアや人数・予算と掛け合わせて探すときは<a href="../search/?water=yes">条件検索の「水風呂あり」絞り込み</a>が便利です。9地域の確認済み軒数は以下からたどれます。</p>
{area_cards_html(water_facs, "water=yes")}

<h2>予約前に見ておきたい水風呂の注意点</h2>
<ul class="check">
<li>寒冷地の一棟貸しやアウトドア型（北軽井沢やみなかみの一部施設など）では、凍結防止のため冬季（11〜3月頃）のみ屋外水風呂が休止になる宿があります。冬に行く場合は各施設ページの「注意点」を必ず確認してください。</li>
<li>同じ施設でも客室タイプによって「スイートは水風呂あり、スーペリアは冷水シャワーのみ」（東道後のそらともり、Rakuten STAY VILLA 日光・富良野の一部棟など）と分かれる場合があります。</li>
<li>水風呂の方式や深さの基礎知識は<a href="cold-water-bath-guide.html">客室サウナの水風呂ガイド</a>、熱源との相性は<a href="self-loyly-sauna-rooms.html">セルフロウリュができる宿{n_loyly}軒</a>、外気とのつなぎ方は<a href="outdoor-air-bath-sauna-rooms.html">外気浴ができる宿{len(outdoor_facs)}軒</a>から比較できます。</li>
</ul>
"""
    water_items = [
        ("richmond-sendai", "リッチモンドホテル仙台"),
        ("sauna9-kitasando", "サウナイン東京北参道"),
        ("dotonbori-crystal2-bekkan", "道頓堀クリスタルホテルⅡ 別館"),
        ("androoms-naha", "ホテル・アンドルームス那覇ポート"),
        ("kahou-tsukioka", "新潟月岡温泉 白玉の湯 華鳳"),
        ("nasu-bettei-kai", "那須別邸 回／其の十"),
        ("kirinosato", "霧島雲海の森 銘水の宿 霧の里"),
        ("mitoyotsuru-toji", "酒蔵サウナ＆宿 三豊鶴TOJI"),
        ("toya-manseikaku", "洞爺湖万世閣"),
        ("richmond-premier-tokyo-schole", "リッチモンドホテルプレミア東京スコーレ"),
        ("saunaland-asakusa", "SAUNALAND ASAKUSA"),
        ("platanus-shinyokohama", "ホテルプラタナス新横浜"),
    ]
    water_faqs = [
        (
            "「専用水風呂あり」と「浴槽冷水利用」は何が違いますか？",
            f"「専用水風呂あり」は、温かい湯船とは別に水風呂用の浴槽やコールドプランジ、またはチラー冷水設備が公式に確認できた宿（{n_water}軒）を指します。一方、客室のバスタブに自分で水道水や氷を張って使う方式や、屋外プール・湖を水風呂代わりにする宿（{n_alt}軒）は、取り違えを防ぐため別区分として明記しています。",
        ),
        (
            "夏でもぬるくならない冷たい水風呂の宿を選ぶコツはありますか？",
            f"水温を一定に保つ冷却装置（チラー）付きの宿か、年間を通じて水温が安定した地下水・湧水かけ流しの宿を選ぶのが確実です。当サイトではチラー・水温明記の{n_chiller}軒も検索ページでワンクリック絞り込みできます。",
        ),
        (
            "水風呂のあとに温泉の露天風呂へ入れる宿もありますか？",
            "はい、月岡温泉・華鳳や霧島・霧の里、別府・春燈庵など、客室や棟の中にサウナ・水風呂・温泉露天風呂の3点がそろう宿もあります。詳しくは「客室・棟に温泉の露天風呂がある16軒」特集をご覧ください。",
        ),
    ]

    # ==========================================================================
    # 新規ハブ3: articles/villa-cottage-sauna-rooms.html (79軒)
    # ==========================================================================
    n_villa = len(villa_facs)
    villa_body = f"""<p class="meta">対象は、当サイトの場所分類で「棟・敷地内専用」（一棟貸し・ヴィラ・コテージ・古民家等）に該当する公式確認済み{n_villa}軒です（2026年12月8日時点）。</p>
<p class="lead">隣の部屋の物音も、廊下ですれ違う他人の視線もない。玄関の鍵を開けた瞬間から、建物も庭のサウナも自分たちだけのものになるのが一棟貸し・ヴィラの贅沢です。ホテルの一室では難しい薪ストーブや屋外バレルサウナ、プールやBBQとの組み合わせが集まる<strong>{n_villa}軒</strong>を、行き先の地域と過ごし方別に整理しました。</p>

<h2>関東・甲信越・東北：湖畔と高原、温泉地の一棟貸し 🏡</h2>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>（山梨・河口湖）は全16棟すべてに天然ヒノキの独立フィンランド式ロウリュサウナとテラスの水風呂用バスタブを備えています。2名1棟利用時の公式料金目安（42,000円〜／室）も確認できており、富士五湖エリアで全棟取り違えなく選べる心強い存在。同じ山梨の<a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>では、敷地内の専用小屋で薪サウナのセルフロウリュと専用コールドプランジを楽しめます。</p>
<p><a href="../hotel/yutoriba-atami.html">YUTORIBASTAY ATAMI</a>（静岡・熱海）はサウナメーカー直営の一棟貸切（最大8名）で、サーモウッドのヒノキ室内にHUUMの電気ストーブ（85〜90℃・ロウリュ可）と陶器製の水風呂、さらに熱海温泉の露天風呂まで海を望む敷地に収めた一軒。首都圏から電車や車で近い場所なら、水深1mの水風呂とTylö製サウナがある埼玉・横瀬の<a href="../hotel/dandan-yokoze.html">DANDAN</a>（1日1組）や、山形・米沢で1名10,000円〜（2名20,000円〜）の公式料金が確認できるHARVIAサウナ付き一棟貸し<a href="../hotel/echo-yonezawa.html">ECHō</a>も見逃せません。</p>

<h2>関西・中国・四国：淡路島・瀬戸内の海風と、酒蔵・古民家の熱</h2>
<p>全国で最もサウナ付きヴィラが密集しているのが兵庫・淡路島と瀬戸内海沿岸です。<a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>（兵庫・淡路市）は西海岸の1日1組限定一棟貸しで、HARVIAヒーターのヒノキサウナからプール、デッキテラスと森の木陰の外気浴へ抜ける開放感が格別。淡路エリア全体の立地差は<a href="awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a>で詳しく比較しています。</p>
<p>四国・瀬戸内へ渡ると、その土地の歴史を建物ごと活かした一棟貸しに出会えます。<a href="../hotel/tou-shodoshima.html">小豆島メディテーションサウナヴィラ「tou」</a>（香川・小豆島）は本物の醤油樽を再利用した樽サウナと4つの温冷浴槽、189㎡のデッキを持つ唯一無二の造形。同じく香川の<a href="../hotel/mitoyotsuru-toji.html">酒蔵サウナ＆宿 三豊鶴TOJI</a>は旧酒蔵を一棟まるごと貸し切り、徳島・阿南の<a href="../hotel/bayfront-villa-tamate.html">BAYFRONT VILLA TAMATE</a>は1日1組で国産ヒノキのバレルサウナと海辺の外気浴を独占できます。</p>

<h2>九州・沖縄：糸島の貸切ヴィラ群と、南島の薪・プール付きヴィラ</h2>
<p>福岡市内から車で行きやすい糸島エリアには個性派のヴィラが集まります。<a href="../hotel/coco-villa-itoshima.html">COCO VILLA 糸島</a>はHARVIA製サウナとチラー付き水風呂を備え、<a href="../hotel/aiken-villa-itoshima.html">愛犬と貸切サウナヴィラ糸島</a>は100℃超のスクエア型サウナに特注アイスバス、外気浴チェアまで揃えて愛犬と泊まれる一棟（公式66,000円〜／棟）。4軒の細かな違いは<a href="itoshima-sauna-rooms.html">糸島のサウナ付きの宿4軒</a>にまとめました。</p>
<p>沖縄では、外気とプライベートプールを掛け合わせた大型ヴィラが主役になります。宮古島の<a href="../hotel/the-panali-miyako.html">THE PANALI</a>は1日1組限定で、薪で焚くバレルサウナ（ロウリュ可）と天然湧き水の水風呂という南島では希少な本格構成。沖縄本島・本部町の<a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>は6名が入れるHARVIA LEGEND125のフィンランド式サウナと2名同時のチラー水風呂、3階のオーシャンビューテラスまで備えています。</p>

<h2>地域別・一棟貸し＆ヴィラ（全{n_villa}軒）を絞り込む</h2>
<p>全{n_villa}軒は<a href="../search/?type=villa">条件検索の「場所：棟・敷地内専用」</a>から人数や予算で絞り込めます。なお、北海道の<a href="../hotel/erusa-rusutsu.html">Erusa Rusutsu</a>や<a href="../hotel/rakuten-stay-villa-furano.html">Rakuten STAY VILLA 富良野</a>、栃木の<a href="../hotel/earthboat-nasu.html">Earthboat Nasu</a>など、公式表記に基づき「利用条件：貸切・プライベート」側へ分類している一棟型ヴィラもあるため、北海道や北関東を探す際はエリア一覧もあわせてご覧ください。</p>
{area_cards_html(villa_facs, "type=villa")}

<h2>人数・設備・過ごし方でさらに絞る関連特集</h2>
<ul class="check">
<li><strong>人数で絞る</strong>：<a href="one-group-per-day-sauna-rooms.html">1日1組の宿20軒</a>｜<a href="four-person-sauna-rooms.html">定員4名の部屋・棟19軒</a>｜<a href="six-person-villa-sauna-rooms.html">定員6名の一棟貸し・ヴィラ20軒</a>｜<a href="large-group-sauna-rooms.html">定員8名以上の大人数宿18軒</a></li>
<li><strong>付帯設備で絞る</strong>：<a href="private-pool-sauna-rooms.html">プライベートプール付き16軒</a>｜<a href="bbq-sauna-rooms.html">BBQができる宿16軒</a>｜<a href="kitchen-sauna-rooms.html">キッチンがある宿14軒</a>｜<a href="takibi-sauna-rooms.html">焚き火ができる宿6軒</a>｜<a href="pet-friendly-sauna-rooms.html">犬と泊まれる宿</a></li>
<li><strong>建物の形で絞る</strong>：<a href="kominka-sauna-rooms.html">古民家の一棟貸し9軒</a>｜<a href="kura-sauna-rooms.html">蔵で入る宿5軒</a>｜<a href="glamping-sauna-rooms.html">グランピング9軒</a>｜選び方の基本は<a href="private-villa-sauna-guide.html">一棟貸しヴィラのサウナの選び方</a>へ。</li>
</ul>
"""
    villa_items = [
        ("awaumi-kawaguchiko", "AWAUMI富士河口湖リゾート"),
        ("grandome-oshino", "グランドーム富士忍野 ヴィラフォレスタ"),
        ("yutoriba-atami", "YUTORIBASTAY ATAMI"),
        ("dandan-yokoze", "DANDAN"),
        ("echo-yonezawa", "ECHō"),
        ("kamome-pool-house", "KAMOME SLOW HOTEL POOL HOUSE"),
        ("tou-shodoshima", "小豆島メディテーションサウナヴィラ「tou」"),
        ("mitoyotsuru-toji", "酒蔵サウナ＆宿 三豊鶴TOJI"),
        ("bayfront-villa-tamate", "BAYFRONT VILLA TAMATE"),
        ("coco-villa-itoshima", "COCO VILLA 糸島"),
        ("aiken-villa-itoshima", "愛犬と貸切サウナヴィラ糸島"),
        ("the-panali-miyako", "THE PANALI"),
        ("merivas-motobu", "MERIVAS MOTOBU"),
    ]
    villa_faqs = [
        (
            "一棟貸しヴィラとホテルのサウナ付き客室はどちらを選べばよいですか？",
            "食事や清掃・フロント対応まで任せて身軽に泊まりたい人や駅近を重視する人にはホテルのサウナ付き客室が向いています。反対に、4〜10名の家族・グループで周りに気兼ねなく過ごしたい人や、屋外バレルサウナ・薪ストーブ・BBQ・プライベートプールまで一体で楽しみたい人には一棟貸し・ヴィラが適しています。",
        ),
        (
            "一棟貸しのサウナでは水着が必要ですか？",
            "サウナ小屋やバレルサウナが屋外デッキ・庭・屋上に置かれているヴィラでは、外気浴スペースの視線配慮から水着またはサウナウェア着用を案内している施設が多くあります。レンタル有無も含め、予約前に各施設ページのスペック・注意点欄をご確認ください。",
        ),
        (
            "一棟貸しの料金は1人あたりですか、1棟あたりですか？",
            "施設によって「1棟○円〜（ルームチャージ制）」と「1名○円〜（人数課金制）」の両方があります。サウなお宿の予算検索では、同条件で比較できるよう2名利用時または1棟最安の基準を明記して掲載しています。",
        ),
    ]

    # ==========================================================================
    # 新規ハブ4: articles/outdoor-air-bath-sauna-rooms.html (90軒)
    # ==========================================================================
    n_outdoor = len(outdoor_facs)
    n_indoor = len(indoor_facs)
    outdoor_body = f"""<p class="meta">対象は、客室や棟に専用の外気浴スペース（テラス・バルコニー・ウッドデッキ・専用庭・屋上等）があることを公式確認できた{n_outdoor}軒です（2026年12月8日時点）。室内ととのいスペース確認の{n_indoor}軒とは分けて整理しています。</p>
<p class="lead">水風呂を出たあと、タオルをひと拭きしてガラス戸を開ける。肌に触れる本物の風と空の広さは、空調の効いた室内休憩ではどうしても代わりがきかない最後のピースです。しかも専用テラスや庭なら、見知らぬ人と椅子を取り合うこともありません。掲載{total_n}軒のうち、専用の外気浴環境を公式確認できた<strong>{n_outdoor}軒</strong>を、風の受け方と椅子の置かれ方でまとめました。</p>

<h2>海・渓谷・富士山——景色ごと風を浴びる客室テラス 🍃</h2>
<p><a href="../hotel/kitakobushi-shiretoko.html">北こぶし知床 ホテル＆リゾート</a>（北海道・知床）のオホーツク倶楽部サウナ付スパスイート（100㎡）は、セルフロウリュ式サウナと専用水風呂の先にあるテラスからオホーツク海を望みます。冬には流氷が視界に入る極寒の外気浴になり、季節そのものを肌で味わえる一室。同じ北海道の<a href="../hotel/milione-jozankei.html">定山渓万世閣ホテルミリオーネ</a>は地上45mの特別室テラスにリクライニングチェアが2台並び、朝日岳の渓谷を見下ろしながら二人同時に休めます。</p>
<p><a href="../hotel/toya-manseikaku.html">洞爺湖万世閣</a>（北海道・洞爺湖温泉）も90㎡のレイクビュー特別室テラスで湖の風を受けられる構成。本州側で山を望むなら、静岡・御殿場の<a href="../hotel/edit-seven-gotemba.html">edit x seven Fuji Gotemba</a>が富士山ビューの外気浴バルコニー／テラスを備えています。テラス付きの宿だけをさらに詳しく見比べたい人は<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できる宿29軒</a>へどうぞ。</p>

<h2>街なかでも外の空気に抜けられる、専用バルコニー・デッキの宿</h2>
<p>都市部のホテルでは「客室サウナはあるけれど窓が開かない室内休憩」という宿も多い中、屋外へ出られる宿は貴重です。<a href="../hotel/sauna9-kitasando.html">サウナイン東京北参道</a>（東京・千駄ヶ谷）は都心の貸切スイートでありながら専用屋外デッキを備え、約15℃の水風呂のあとに外の風で整えられる設計。<a href="../hotel/saunaland-asakusa.html">SAUNALAND ASAKUSA</a>（東京・浅草）も対象客室に専用水風呂と外気浴スペースを明記しています。</p>
<p>京都・四条河原町の<a href="../hotel/good-nature-kyoto.html">GOOD NATURE HOTEL KYOTO</a>は1日1室限定のガーデンビューテラスルームに27㎡もの広いテラスを持ち、街なかにいながら緑と外気を感じられる贅沢な間取り。千葉・木更津の<a href="../hotel/old-rookie-kisarazu.html">オールドルーキーサウナホテル木更津金田</a>も全10室に外気浴バルコニーが付きます。バルコニー型に絞って探すなら<a href="balcony-gaiki-sauna-rooms.html">バルコニーで外気浴できる宿8軒</a>も参考になります。</p>

<h2>インフィニティチェアと一棟貸しのウッドデッキ・ルーフトップ</h2>
<p>外気浴の質を左右するのが「どんな椅子に体を預けられるか」です。<a href="../hotel/higenos-gujo.html">一棟貸し sauna &amp; villa Higenos</a>（岐阜・郡上）はHARVIAストーブと川の水を引いた天然水風呂のそばにインフィニティチェアを備え、1日1組の山あいの空気の中で深く倒れ込めます。<a href="../hotel/hokkaido-hotel.html">森のスパリゾート 北海道ホテル</a>（北海道・帯広）のサウナツイン「ととのえ」もテラスにととのい椅子2脚を明記。椅子にこだわる人は<a href="infinity-chair-sauna-rooms.html">インフィニティチェアのある宿12軒</a>をチェックしてみてください。</p>
<p>さらに開放感を求めるなら、189㎡のデッキが広がる<a href="../hotel/tou-shodoshima.html">小豆島メディテーションサウナヴィラ「tou」</a>や、3階に北北東向きのオーシャンビューととのいテラスを置いた沖縄・本部の<a href="../hotel/merivas-motobu.html">MERIVAS MOTOBU</a>のような一棟ヴィラが本命になります。空に近い場所が好きな人は<a href="rooftop-sauna-rooms.html">屋上で入るサウナ付きの宿6軒</a>もあわせてご覧ください。</p>

<h2>9エリア別・外気浴確認済みの宿（全{n_outdoor}軒）を探す</h2>
<p>全{n_outdoor}軒は<a href="../search/?outdoor=yes">条件検索の「外気浴あり」絞り込み</a>で水風呂・ロウリュ・地域と自由に掛け合わせられます。なお、天候や視線を気にせず休める「室内ととのいスペース」が公式確認できている宿も{n_indoor}軒（池袋hisocaや新宿ヴィラフォンテーヌなど）あり、都道府県ページの比較カードで見分けられます。</p>
{area_cards_html(outdoor_facs, "outdoor=yes")}

<h2>外気浴で後悔しないためのチェックポイント</h2>
<ul class="check">
<li>住宅地や高原のコテージ・ヴィラでは、近隣への配慮から屋外デッキ・テラスの利用時間が「7:00〜20:00」「21:00まで」と定められている宿があります。深夜や早朝の外気浴を狙う人は<a href="anytime-sauna-rooms.html">24時間使える客室サウナ9軒</a>もあわせて確認してください。</li>
<li>海沿いや都市部のバルコニーでは、周囲からの視線対策として水着やバスローブ、サウナポンチョの着用が案内されている場合があります（<a href="swimsuit-sauna-rooms.html">水着で入るサウナ付きの宿7軒</a>参照）。</li>
<li>熱と水の条件から逆引きしたい人は、<a href="self-loyly-sauna-rooms.html">セルフロウリュができる宿{n_loyly}軒</a>・<a href="cold-bath-sauna-rooms.html">水風呂付きの宿{n_water}軒</a>・<a href="villa-cottage-sauna-rooms.html">一棟貸し・ヴィラの宿{n_villa}軒</a>と組み合わせて選ぶのがおすすめです。</li>
</ul>
"""
    outdoor_items = [
        ("kitakobushi-shiretoko", "北こぶし知床 ホテル＆リゾート"),
        ("milione-jozankei", "定山渓万世閣ホテルミリオーネ"),
        ("toya-manseikaku", "洞爺湖万世閣"),
        ("edit-seven-gotemba", "edit x seven Fuji Gotemba"),
        ("sauna9-kitasando", "サウナイン東京北参道"),
        ("saunaland-asakusa", "SAUNALAND ASAKUSA"),
        ("good-nature-kyoto", "GOOD NATURE HOTEL KYOTO"),
        ("old-rookie-kisarazu", "オールドルーキーサウナホテル木更津金田"),
        ("higenos-gujo", "一棟貸し sauna & villa Higenos"),
        ("hokkaido-hotel", "森のスパリゾート 北海道ホテル"),
        ("tou-shodoshima", "小豆島メディテーションサウナヴィラ「tou」"),
        ("merivas-motobu", "MERIVAS MOTOBU"),
    ]
    outdoor_faqs = [
        (
            "「外気浴あり」と「室内ととのいスペース」はどう区別していますか？",
            f"屋外の風や外気に直接触れられる専用テラス・バルコニー・デッキ・庭・屋上などが公式情報で確認できた宿（{n_outdoor}軒）だけを「外気浴あり」としています。客室内のリクライニングチェアや浴室横の屋内休憩スペースが案内されている宿（{n_indoor}軒）は「室内ととのいスペース」として区別しています。",
        ),
        (
            "都市部のホテルでバルコニー外気浴をする際、外から見えませんか？",
            "ルーバーや目隠し壁で配慮されている客室が多いものの、高層ビルや周辺環境によっては水着・サウナポンチョ・館内着の着用が推奨されている施設があります。各施設ページの設備欄や公式案内でポンチョ貸出や着衣ルールを確認しておくと安心です。",
        ),
        (
            "ととのい椅子が2脚ある宿（カップルで並んで休める宿）は分かりますか？",
            "定山渓ミリオーネ、帯広の北海道ホテル、仙台のリッチモンドホテル（晩翠・花京院）、箱根風雅など、公式サイトで椅子2脚（2台）が確認できた宿には各施設ページのカップル確認欄にその旨を明記しています。",
        ),
    ]

    hub_specs = [
        {
            "fname": "self-loyly-sauna-rooms.html",
            "title": f"セルフロウリュができるサウナ付き客室・宿{n_loyly}軒｜自分の手で蒸気を立てられるホテル・旅館｜サウなお宿",
            "description": f"公式情報でロウリュ可を確認できたサウナ付き客室とプライベートサウナ宿{n_loyly}軒を整理。部屋で柄杓を取るホテル、茶アロマやよもぎパック、薪ストーブの一棟貸しまで方式とエリア別に紹介します。",
            "crumb_current": f"セルフロウリュができるサウナ付き客室・宿{n_loyly}軒",
            "h1": f"セルフロウリュができるサウナ付き客室・宿{n_loyly}軒 — 自分の手で蒸気を立てられるホテル・旅館",
            "hero_img": "../assets/rhythm-loyly.jpg",
            "hero_alt": "サウナストーンに柄杓で水をかけるセルフロウリュのイメージ写真",
            "body_html": loyly_body,
            "item_slugs": loyly_items,
            "faqs": loyly_faqs,
            "top_card_title": f"セルフロウリュができるサウナ付き客室・宿{n_loyly}軒 — 自分の手で蒸気を立てる",
            "top_card_desc": f"設備総合ハブ。公式情報でロウリュ可を確認できた{n_loyly}軒を、客室内のセルフロウリュ、茶アロマやよもぎパック・ボタン式、薪とバレルの一棟貸しに分けて整理しました。",
        },
        {
            "fname": "cold-bath-sauna-rooms.html",
            "title": f"水風呂付きのサウナ付き客室・宿{n_water}軒｜専用水風呂・チラー・天然水を公式確認したホテルと旅館｜サウなお宿",
            "description": f"専用水風呂またはチラー冷水設備を公式情報で確認できたサウナ付き客室・プライベートサウナ宿{n_water}軒を整理。常時12℃のチラー、地下水や湧水、浴槽冷水利用{n_alt}軒との違いまで比較します。",
            "crumb_current": f"水風呂付きのサウナ付き客室・宿{n_water}軒",
            "h1": f"水風呂付きのサウナ付き客室・宿{n_water}軒 — 専用水風呂・チラー・天然水を公式確認",
            "hero_img": "../assets/rhythm-coldbath.jpg",
            "hero_alt": "木の水風呂に澄んだ水が張られたイメージ写真",
            "body_html": water_body,
            "item_slugs": water_items,
            "faqs": water_faqs,
            "top_card_title": f"水風呂付きのサウナ付き客室・宿{n_water}軒 — 専用槽・チラー・天然水で選ぶ",
            "top_card_desc": f"設備総合ハブ。「行ってみたらシャワーだけ」を防ぐため、専用水風呂またはチラー冷水設備を確認できた{n_water}軒を水温・天然水・都市ホテル別にまとめています。",
        },
        {
            "fname": "villa-cottage-sauna-rooms.html",
            "title": f"一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒｜プライベートサウナがある貸別荘・コテージを地域別に比較｜サウなお宿",
            "description": f"棟や専用庭にサウナを備える一棟貸し・ヴィラ・貸別荘・コテージ{n_villa}軒を公式確認ベースで紹介。河口湖・熱海・淡路島・糸島・宮古島など地域別の特徴と、人数・水風呂・熱源での選び方をまとめました。",
            "crumb_current": f"一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒",
            "h1": f"一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒 — 貸別荘・コテージを地域と設備で比べる",
            "hero_img": None,
            "hero_alt": None,
            "body_html": villa_body,
            "item_slugs": villa_items,
            "faqs": villa_faqs,
            "top_card_title": f"一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒 — 棟ごと熱と庭を独占する",
            "top_card_desc": f"形態総合ハブ。棟・敷地内専用のサウナを確認できた{n_villa}軒を、富士五湖・熱海・淡路島・瀬戸内・糸島・沖縄などの地域と、プール・BBQ・定員別に整理しました。",
        },
        {
            "fname": "outdoor-air-bath-sauna-rooms.html",
            "title": f"外気浴ができるサウナ付き客室・宿{n_outdoor}軒｜専用テラス・バルコニー・庭で風を受ける宿まとめ｜サウなお宿",
            "description": f"客室や棟に専用の外気浴スペースがあることを公式確認できたサウナ付きの宿{n_outdoor}軒を整理。海や渓谷を望むテラス、都市ホテルのバルコニー、インフィニティチェア設置宿や室内休憩{n_indoor}軒との違いを比較。",
            "crumb_current": f"外気浴ができるサウナ付き客室・宿{n_outdoor}軒",
            "h1": f"外気浴ができるサウナ付き客室・宿{n_outdoor}軒 — 専用テラス・バルコニー・庭で風を受ける",
            "hero_img": None,
            "hero_alt": None,
            "body_html": outdoor_body,
            "item_slugs": outdoor_items,
            "faqs": outdoor_faqs,
            "top_card_title": f"外気浴ができるサウナ付き客室・宿{n_outdoor}軒 — 専用テラスと庭の風で選ぶ",
            "top_card_desc": f"設備総合ハブ。専用の外気浴スペースを確認できた{n_outdoor}軒を、海や渓谷を望む客室テラス、街なかホテルのバルコニー、インフィニティチェア設置宿に分けて紹介します。",
        },
    ]

    changed: set[str] = set()

    for sp in hub_specs:
        assert len(sp["title"]) <= 60, f"{sp['fname']} title too long: {len(sp['title'])}"
        assert 80 <= len(sp["description"]) <= 155, f"{sp['fname']} desc len: {len(sp['description'])}"
        html_out = render_hub_article(
            fname=sp["fname"],
            title=sp["title"],
            description=sp["description"],
            crumb_current=sp["crumb_current"],
            h1=sp["h1"],
            hero_img=sp["hero_img"],
            hero_alt=sp["hero_alt"],
            body_html=sp["body_html"],
            item_slugs=sp["item_slugs"],
            faqs=sp["faqs"],
            header=header,
            footer=footer,
        )
        out_p = ROOT / "articles" / sp["fname"]
        old_t = out_p.read_text(encoding="utf-8") if out_p.exists() else ""
        if html_out != old_t:
            out_p.write_text(html_out, encoding="utf-8")
            changed.add(f"articles/{sp['fname']}")

    # ==========================================================================
    # P0-3: 全国まとめ・プライベートまとめ・既存ガイド/子特集10本への内部リンク接続
    # ==========================================================================
    four_hubs_box = (
        '<!-- seo-4hubs-nav:start -->'
        '<section class="hub-4pillars" data-seo-4hubs aria-label="設備・形態別の総合まとめ">'
        '<h2>設備・形態からまとめて探す（公式確認ベース）</h2>'
        '<div class="grid">'
        f'<div class="card"><span class="badge">{n_loyly}軒</span><h3><a href="self-loyly-sauna-rooms.html">セルフロウリュができる宿</a></h3><p>自分のタイミングで蒸気を立てられるホテル・旅館・一棟貸しを方式別に整理。</p></div>'
        f'<div class="card"><span class="badge">{n_water}軒</span><h3><a href="cold-bath-sauna-rooms.html">水風呂付きのサウナ宿</a></h3><p>専用水風呂・チラー・天然水を確認できた宿を、代替冷水浴との違いまで比較。</p></div>'
        f'<div class="card"><span class="badge">{n_villa}軒</span><h3><a href="villa-cottage-sauna-rooms.html">一棟貸し・ヴィラのサウナ宿</a></h3><p>棟や専用庭のサウナを独占できる貸別荘・コテージを地域と人数軸で紹介。</p></div>'
        f'<div class="card"><span class="badge">{n_outdoor}軒</span><h3><a href="outdoor-air-bath-sauna-rooms.html">外気浴ができるサウナ宿</a></h3><p>専用テラス・バルコニー・デッキで外の風を受けられる宿を場所別に整理。</p></div>'
        '</div></section>'
        '<!-- seo-4hubs-nav:end -->'
    )
    for hub_rel, anchor_target in [
        ("articles/sauna-rooms-nationwide.html", "<h2>エリアから探す</h2>"),
        ("articles/private-sauna-hotels.html", "<h2>迷ったら"),
    ]:
        hp = ROOT / hub_rel
        if hp.exists():
            orig = hp.read_text(encoding="utf-8")
            if "<!-- seo-4hubs-nav:start -->" in orig:
                upd = re.sub(r"<!-- seo-4hubs-nav:start -->.*?<!-- seo-4hubs-nav:end -->", four_hubs_box, orig, flags=re.S)
            elif anchor_target in orig:
                upd = orig.replace(anchor_target, four_hubs_box + "\n" + anchor_target, 1)
            else:
                upd = orig.replace("</main>", four_hubs_box + "\n</main>", 1)
            if upd != orig:
                hp.write_text(upd, encoding="utf-8")
                changed.add(hub_rel)

    CHILD_TO_PARENT_LINKS = {
        "articles/loyly-guide.html": (
            f'<p data-seo-parent-hub>ロウリュ可を公式確認できた全{n_loyly}軒の一覧・エリア別比較は、'
            f'<a href="self-loyly-sauna-rooms.html">セルフロウリュができるサウナ付き客室・宿{n_loyly}軒</a>にまとめています。</p>'
        ),
        "articles/aroma-loyly-sauna-rooms.html": (
            f'<p data-seo-parent-hub>香りの明記がない宿も含めたセルフロウリュ対応宿の全体（{n_loyly}軒）は、'
            f'<a href="self-loyly-sauna-rooms.html">セルフロウリュができるサウナ付き客室・宿{n_loyly}軒</a>から地域別に探せます。</p>'
        ),
        "articles/cold-water-bath-guide.html": (
            f'<p data-seo-parent-hub>専用水風呂やチラー冷水設備を公式確認できた宿の全体一覧は、'
            f'<a href="cold-bath-sauna-rooms.html">水風呂付きのサウナ付き客室・宿{n_water}軒</a>でエリア・方式別に比較できます。</p>'
        ),
        "articles/chiller-cold-bath-rooms.html": (
            f'<p data-seo-parent-hub>チラー以外の天然水・専用水風呂も含めた全体（{n_water}軒）は、'
            f'<a href="cold-bath-sauna-rooms.html">水風呂付きのサウナ付き客室・宿{n_water}軒</a>から探せます。</p>'
        ),
        "articles/natural-water-cold-bath-rooms.html": (
            f'<p data-seo-parent-hub>チラーや都市ホテルの専用水風呂も含めた全体（{n_water}軒）は、'
            f'<a href="cold-bath-sauna-rooms.html">水風呂付きのサウナ付き客室・宿{n_water}軒</a>にまとめています。</p>'
        ),
        "articles/private-villa-sauna-guide.html": (
            f'<p data-seo-parent-hub>地域別の一棟貸し・ヴィラ・コテージ一覧は、'
            f'<a href="villa-cottage-sauna-rooms.html">一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒</a>から比較できます。</p>'
        ),
        "articles/six-person-villa-sauna-rooms.html": (
            f'<p data-seo-parent-hub>定員6名以外も含めた一棟貸し・ヴィラ全体の比較は、'
            f'<a href="villa-cottage-sauna-rooms.html">一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒</a>をご覧ください。</p>'
        ),
        "articles/terrace-gaiki-sauna-rooms.html": (
            f'<p data-seo-parent-hub>バルコニー・ウッドデッキ・専用庭・屋上も含めた外気浴対応宿の全体（{n_outdoor}軒）は、'
            f'<a href="outdoor-air-bath-sauna-rooms.html">外気浴ができるサウナ付き客室・宿{n_outdoor}軒</a>から探せます。</p>'
        ),
        "articles/balcony-gaiki-sauna-rooms.html": (
            f'<p data-seo-parent-hub>テラスや一棟貸しの庭・デッキも含めた外気浴対応宿の全体（{n_outdoor}軒）は、'
            f'<a href="outdoor-air-bath-sauna-rooms.html">外気浴ができるサウナ付き客室・宿{n_outdoor}軒</a>にまとめています。</p>'
        ),
        "articles/how-to-choose-sauna-room.html": (
            f'<p data-seo-parent-hub>設備や建物の軸から直接宿を絞り込むなら、'
            f'<a href="self-loyly-sauna-rooms.html">セルフロウリュ可（{n_loyly}軒）</a>・'
            f'<a href="cold-bath-sauna-rooms.html">水風呂付き（{n_water}軒）</a>・'
            f'<a href="outdoor-air-bath-sauna-rooms.html">外気浴あり（{n_outdoor}軒）</a>・'
            f'<a href="villa-cottage-sauna-rooms.html">一棟貸し・ヴィラ（{n_villa}軒）</a>の各まとめも役立ちます。</p>'
        ),
    }
    for rel_c, p_html in CHILD_TO_PARENT_LINKS.items():
        cp = ROOT / rel_c
        if not cp.exists():
            continue
        orig = cp.read_text(encoding="utf-8")
        if "data-seo-parent-hub" in orig:
            upd = re.sub(r"<p data-seo-parent-hub>.*?</p>", p_html, orig, flags=re.S)
        elif '<aside class="taxonomy-note"' in orig:
            upd = orig.replace('<aside class="taxonomy-note"', p_html + '\n<aside class="taxonomy-note"', 1)
        else:
            upd = orig.replace("</main>", p_html + "\n</main>", 1)
        if upd != orig:
            cp.write_text(upd, encoding="utf-8")
            changed.add(rel_c)

    # ==========================================================================
    # index.html: 再生成せず #read の特集先頭付近へ4カード追記 + 見出し件数同期 + ItemList JSON-LD 拡張
    # ==========================================================================
    idx_p = ROOT / "index.html"
    idx_orig = idx_p.read_text(encoding="utf-8")
    idx_upd = idx_orig
    cards_to_add = "\n".join(
        f'<div class="card rv"><span class="card-label">総合特集</span><h3><a href="articles/{sp["fname"]}">{html_lib.escape(sp["top_card_title"])}</a></h3><p>{html_lib.escape(sp["top_card_desc"])}</p></div>'
        for sp in hub_specs
        if f'articles/{sp["fname"]}' not in idx_upd
    )
    if cards_to_add:
        marker = '<div class="card rv"><h3><a href="articles/choose-by-purpose-and-budget.html">'
        if marker in idx_upd:
            # choose-by-purpose-and-budget カードの直後に挿入
            m_pos = idx_upd.find(marker)
            end_div = idx_upd.find("</div>", m_pos)
            if end_div != -1:
                insert_at = end_div + len("</div>")
                idx_upd = idx_upd[:insert_at] + "\n" + cards_to_add + idx_upd[insert_at:]

    # #read の read-cat 見出し件数を実カード数と完全同期 (validate_site.py Round 5 check #14)
    rs = idx_upd.find('<h2 id="read">')
    re_end = idx_upd.find('<section class="closing', rs + 10) if rs != -1 else -1
    if rs != -1 and re_end != -1:
        seg = idx_upd[rs:re_end]
        chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', seg)
        for ci in range(1, len(chunks), 2):
            body_c = chunks[ci + 1] if ci + 1 < len(chunks) else ""
            nc = len(re.findall(r'<div class="card\b', body_c))
            chunks[ci] = re.sub(r"（\d+本）", f"（{nc}本）", chunks[ci])
        idx_upd = idx_upd[:rs] + "".join(chunks) + idx_upd[re_end:]

    # index.html の ItemList JSON-LD に新設4大ハブ＋カップル特集を収録
    def _upd_idx_il(m: re.Match) -> str:
        raw = m.group(1).strip()
        try:
            ld = json.loads(raw)
        except Exception:
            return m.group(0)
        if isinstance(ld, dict) and ld.get("@type") == "ItemList":
            elems = ld.get("itemListElement") or []
            existing_urls = {e.get("url") for e in elems if isinstance(e, dict)}
            extra_hubs = [
                ("カップルで泊まるサウナ付き客室の宿", "https://saunaoyado.com/articles/couples-sauna-rooms.html"),
                (f"セルフロウリュができるサウナ付き客室・宿{n_loyly}軒", "https://saunaoyado.com/articles/self-loyly-sauna-rooms.html"),
                (f"水風呂付きのサウナ付き客室・宿{n_water}軒", "https://saunaoyado.com/articles/cold-bath-sauna-rooms.html"),
                (f"一棟貸し・ヴィラのサウナ付きの宿{n_villa}軒", "https://saunaoyado.com/articles/villa-cottage-sauna-rooms.html"),
                (f"外気浴ができるサウナ付き客室・宿{n_outdoor}軒", "https://saunaoyado.com/articles/outdoor-air-bath-sauna-rooms.html"),
            ]
            for name_h, url_h in extra_hubs:
                if url_h not in existing_urls:
                    elems.append({"@type": "ListItem", "position": len(elems) + 1, "name": name_h, "url": url_h})
            for i, e in enumerate(elems):
                e["position"] = i + 1
            ld["itemListElement"] = elems
            ld["numberOfItems"] = len(elems)
            return f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
        return m.group(0)

    idx_upd = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _upd_idx_il, idx_upd, flags=re.S)
    if KEYPHRASE not in idx_upd:
        raise AssertionError("Keyphrase lost in index.html!")
    if idx_upd != idx_orig:
        idx_p.write_text(idx_upd, encoding="utf-8")
        changed.add("index.html")

    # ==========================================================================
    # articles/index.html: apply-agy-round6-fixes.py の正規再生成関数で95本すべてを同期
    # ==========================================================================
    r6_spec = importlib.util.spec_from_file_location("r6", ROOT / "apply-agy-round6-fixes.py")
    r6_mod = importlib.util.module_from_spec(r6_spec)
    r6_spec.loader.exec_module(r6_mod)
    art_idx_before = (ROOT / "articles" / "index.html").read_text(encoding="utf-8")
    r6_res = r6_mod.apply_task1b_regenerate_articles_index()
    art_idx_after = (ROOT / "articles" / "index.html").read_text(encoding="utf-8")
    if art_idx_after != art_idx_before:
        changed.add("articles/index.html")
    print("articles/index.html synced:", r6_res)

    # ==========================================================================
    # sitemap.xml: 新規4記事を追加し、変更ページの lastmod を 2026-12-08 に同期
    # ==========================================================================
    sm_p = ROOT / "sitemap.xml"
    sm_orig = sm_p.read_text(encoding="utf-8")
    sm_upd = sm_orig
    for sp in hub_specs:
        loc = f"https://saunaoyado.com/articles/{sp['fname']}"
        if f"<loc>{loc}</loc>" not in sm_upd:
            sm_upd = sm_upd.replace(
                "</urlset>",
                f"<url><loc>{loc}</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>",
                1,
            )

    # 今日更新した正規URLの lastmod を 2026-12-08 に更新
    updated_locs = {
        "https://saunaoyado.com/",
        "https://saunaoyado.com/articles/",
        "https://saunaoyado.com/search/",
        "https://saunaoyado.com/about.html",
        "https://saunaoyado.com/standards.html",
        "https://saunaoyado.com/area/hokkaido.html",
        "https://saunaoyado.com/area/okinawa.html",
    }
    for p in (ROOT / "area").glob("*/*.html"):
        if p.name not in ("hokkaido.html", "okinawa.html"):
            updated_locs.add(f"https://saunaoyado.com/{p.relative_to(ROOT)}")
    for rel_c in changed:
        if rel_c.endswith(".html") and rel_c not in ("index.html", "articles/index.html", "search/index.html"):
            updated_locs.add(f"https://saunaoyado.com/{rel_c}")

    for loc in updated_locs:
        sm_upd = re.sub(
            r"(<loc>" + re.escape(loc) + r"</loc><lastmod>)[0-9-]+(</lastmod>)",
            r"\g<1>2026-12-08\g<2>",
            sm_upd,
        )
    if sm_upd != sm_orig:
        sm_p.write_text(sm_upd, encoding="utf-8")
        changed.add("sitemap.xml")

    # ==========================================================================
    # seo-target-queries.md: 新設4大ハブと都道府県実軒数title化を正本対応表へ反映
    # ==========================================================================
    stq_p = ROOT / "seo-target-queries.md"
    stq_orig = stq_p.read_text(encoding="utf-8")
    addition_marker = "### 設備・形態4大総合ハブ（2026-12-08 agy P0新設）"
    addition_block = f"""### 設備・形態4大総合ハブ（2026-12-08 agy P0新設）

戦略正本は `seo-strategy-agy-20261208.md`（全12クラスタ・388クエリ網羅）、実装台帳は `seo-impl-ledger-20261208.md`。

| クエリ | 受け手ページ | 受け手の状態（2026-12-08 agyパス） |
|---|---|---|
| セルフロウリュ ホテル / セルフロウリュ 宿 / ロウリュ 客室サウナ | /articles/self-loyly-sauna-rooms.html | 公式確認済み{n_loyly}軒の総合ハブとして新設（Article + BreadcrumbList + ItemList + FAQPage JSON-LD 完備） |
| サウナ付き客室 水風呂あり / 水風呂付き 客室サウナ / 客室サウナ 水風呂 ホテル | /articles/cold-bath-sauna-rooms.html | 専用水風呂・チラー確認済み{n_water}軒の総合ハブとして新設（代替冷水浴{n_alt}軒との違いも明記） |
| 一棟貸し サウナ / サウナ付き ヴィラ / サウナ付き 貸別荘 / コテージ サウナ | /articles/villa-cottage-sauna-rooms.html | 棟・敷地内専用{n_villa}軒の総合ハブとして新設（地域別・人数/付帯設備ハブ接続） |
| 外気浴 客室サウナ / 外気浴付き サウナ ホテル / 客室サウナ ととのいスペース | /articles/outdoor-air-bath-sauna-rooms.html | 専用外気浴スペース確認済み{n_outdoor}軒の総合ハブとして新設（室内休憩{n_indoor}軒と区分明記） |
| <47都道府県> サウナ付き客室 / サウナ ホテル / 客室サウナ 旅館 | /area/<地方>/<都道府県>.html（北海道・沖縄は /area/ 直下） | 全47受け皿の title・og:title に実掲載軒数と「ホテル・旅館を比較」を反映、県内深掘り記事導線を追加 |
"""
    if addition_marker not in stq_orig:
        stq_upd = stq_orig.replace(
            "## 順位記録（GSCで月次更新）",
            addition_block + "\n## 順位記録（GSCで月次更新・初回は週次インデックス計測と併用）",
            1,
        )
        if stq_upd != stq_orig:
            stq_p.write_text(stq_upd, encoding="utf-8")
            changed.add("seo-target-queries.md")

    print(f"apply-seo-agy-20261208-p0b: updated {len(changed)} files -> {sorted(changed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
