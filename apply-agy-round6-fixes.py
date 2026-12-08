#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-round6-fixes.py — サウなお宿 Round 6 修正パッチスクリプト（冪等）

実装内容:
  1. ナビ「読みもの」導線・記事一覧（articles/index.html）網羅化・検証
     (a) 全ページ共通ナビの「読みもの」リンク（index.html#read, /#read, ../index.html#read,
         ../../index.html#read 等）を相対パスを保ったまま articles/ 相当へ変更。
         トップページ（index.html）自身のページ内リンク #read は変更しない。
     (b) articles/index.html を自己 canonical を持つ正規記事すべて（現在89本）で再生成。
         既存のカテゴリ構成・デザインを踏襲し、各記事ページの <title> / <meta name="description">
         からタイトルと説明文を機械取得する。
     (c) validate_site.py に「articles/index.html が自己canonicalを持つ全記事を網羅しているか」の検査を追加。

  2. アフィリエイト広告（PR）表記の双方向整合・検証
     - 全ページを検査し、アフィリエイトリンク（a8mat / px.a8.net / valuecommerce.com /
       afl.rakuten.co.jp / rel="sponsored" 等）があるのに「アフィリエイト広告を含みます」表記が無いページへ
       既存パターン（冒頭 H1 直下の <p class="meta">※この記事はアフィリエイト広告を含みます。</p>）を挿入。
     - リンクが無いのに表記があるページからは表記を除去。
     - apply-agy-pass-b2.py にも同じ双方向ルールを反映。
     - validate_site.py に双方向の検査（リンクあり⇔表記あり）を追加。

  3. 施設ページの .same-pref-hotels と「同じエリアのサウナ付き客室」の重複排除
     - 既存の「同じエリアのサウナ付き客室」に載っている宿を .same-pref-hotels から除去し、
       .same-pref-hotels が空になる施設ではセクションごと除去。
     - 生成元 apply-agy-pass-b2.py にも同じ重複排除ロジックを反映。
     - validate_site.py にも重複0件・空セクション0件の検査を追加。

制約遵守:
  - 冪等（何度実行しても同一結果となり破損しない）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および既存アフィリエイトリンクの href は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 新しい事実・URL を創作しない
"""
from __future__ import annotations

import html as html_lib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"
PR_TAG = '<p class="meta">※この記事はアフィリエイト広告を含みます。</p>'
PR_SUBSTR = "アフィリエイト広告を含みます"

EXCLUDE_DIRS = {
    "preview",
    "build",
    "critical-review-20261206",
    "critical-review-20261207-astra",
    "critical-review-20261207-fable",
}

AFFILIATE_MARKERS = (
    "a8mat",
    "px.a8.net",
    "valuecommerce.com",
    "afl.rakuten.co.jp",
    "moshimo.com",
    "linksynergy.com",
)


def esc(x: object) -> str:
    """二重エスケープを起こさない安全なHTMLエスケープ。"""
    return html_lib.escape(html_lib.unescape(str(x)), quote=True)


def iter_site_html_files() -> list[Path]:
    out: list[Path] = []
    for p in sorted(ROOT.rglob("*.html")):
        rel_parts = p.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in rel_parts):
            continue
        out.append(p)
    return out


def extract_affiliate_hrefs(html_text: str) -> list[str]:
    """ページ内の <a ...> タグからアフィリエイトリンクの href 一覧を順序維持で抽出する。"""
    res: list[str] = []
    t_clean = re.sub(r"<!--.*?-->", "", html_text, flags=re.S)
    t_clean = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t_clean, flags=re.S | re.I)
    for m in re.finditer(r"<a\b([^>]*)>", t_clean, re.I):
        attrs = m.group(1)
        hm = re.search(r'href="([^"]*)"', attrs, re.I) or re.search(r"href='([^']*)'", attrs, re.I)
        href = hm.group(1) if hm else ""
        has_marker = any(mk in attrs for mk in AFFILIATE_MARKERS)
        has_sponsored = bool(re.search(r'\brel\s*=\s*["\'][^"\']*\bsponsored\b', attrs, re.I))
        if has_marker or has_sponsored:
            res.append(href)
    return res


def extract_vc_pixel_srcs(html_text: str) -> list[str]:
    return re.findall(r'src="(https://ad\.jp\.ap\.valuecommerce\.com/[^"]+)"', html_text)


def snapshot_affiliates() -> dict[Path, tuple[list[str], list[str], int]]:
    snap: dict[Path, tuple[list[str], list[str], int]] = {}
    for p in iter_site_html_files():
        t = p.read_text(encoding="utf-8")
        snap[p] = (extract_affiliate_hrefs(t), extract_vc_pixel_srcs(t), t.count(A8MAT))
    return snap


def verify_affiliates_preserved(before: dict[Path, tuple[list[str], list[str], int]]) -> None:
    for p, (aff_b, vc_b, a8_b) in before.items():
        if not p.exists():
            raise AssertionError(f"既存ファイルが消失しました: {p}")
        t = p.read_text(encoding="utf-8")
        aff_a = extract_affiliate_hrefs(t)
        vc_a = extract_vc_pixel_srcs(t)
        a8_a = t.count(A8MAT)
        if aff_a != aff_b:
            raise AssertionError(f"{p.relative_to(ROOT)}: アフィリエイトリンク href が変化しました")
        if vc_a != vc_b:
            raise AssertionError(f"{p.relative_to(ROOT)}: VC計測ピクセル src が変化しました")
        if a8_a != a8_b:
            raise AssertionError(f"{p.relative_to(ROOT)}: a8mat 出現数が変化しました ({a8_b} -> {a8_a})")

    design_md = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
    index_html = (ROOT / "index.html").read_text(encoding="utf-8")
    if KEYPHRASE not in design_md or KEYPHRASE not in index_html:
        raise AssertionError("キーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」が欠落しています")


# ==============================================================================
# 1-(a): 全ページ共通ナビの「読みもの」リンクを /articles/ 相当へ変更（index.html の #read は維持）
# ==============================================================================
NAV_READ_LINK_RE = re.compile(
    r'(<a\b[^>]*?\bhref=")((?:\.\./)+|\./|/|)index\.html#read("[^>]*>\s*読みもの\s*</a>)'
    r'|(<a\b[^>]*?\bhref=")((?:\.\./)+|\./|/)#read("[^>]*>\s*読みもの\s*</a>)'
)


def rewrite_nav_read_links_in_html(html_text: str) -> tuple[str, int]:
    count = 0

    def _repl(m: re.Match) -> str:
        nonlocal count
        count += 1
        if m.group(1) is not None:
            pre, rel_prefix, post = m.group(1), m.group(2), m.group(3)
        else:
            pre, rel_prefix, post = m.group(4), m.group(5), m.group(6)
        return f"{pre}{rel_prefix}articles/{post}"

    new_html = NAV_READ_LINK_RE.sub(_repl, html_text)
    return new_html, count


def apply_task1a_nav_read_links() -> dict[str, object]:
    updated_files: list[str] = []
    links_rewritten = 0
    already_articles_nav = 0
    top_hash_read_preserved = False

    for p in iter_site_html_files():
        rel = p.relative_to(ROOT)
        t = p.read_text(encoding="utf-8")
        if rel == Path("index.html"):
            # トップページ自身の #read は変更しない
            top_hash_read_preserved = '<a href="#read">読みもの</a>' in t
            continue

        new_t, n_rep = rewrite_nav_read_links_in_html(t)
        if n_rep > 0 and new_t != t:
            p.write_text(new_t, encoding="utf-8")
            updated_files.append(str(rel))
            links_rewritten += n_rep
        elif re.search(r'<a\b[^>]*href="[^"]*articles/(?:index\.html)?"[^>]*>\s*読みもの\s*</a>', t):
            already_articles_nav += 1

    # 生成スクリプト側の共通ナビ定義も同期（再実行時の先祖返り防止）
    synced_generators: list[str] = []
    p2g = ROOT / "apply-p2g-nav.py"
    if p2g.exists():
        gt = p2g.read_text(encoding="utf-8")
        new_gt = gt.replace(
            'read_href = "#read" if is_top else f"{R}index.html#read"',
            'read_href = "#read" if is_top else f"{R}articles/"',
        )
        if new_gt != gt:
            p2g.write_text(new_gt, encoding="utf-8")
            synced_generators.append("apply-p2g-nav.py")

    for gen_name, old_s, new_s in [
        ("generate_site_data.py", '<a href="../../index.html#read">読みもの</a>', '<a href="../../articles/">読みもの</a>'),
        ("build-budget.py", '<a href="../index.html#read">読みもの</a>', '<a href="../articles/">読みもの</a>'),
        ("build-filter-upgrade.py", '<a href="../index.html#read">読みもの</a>', '<a href="../articles/">読みもの</a>'),
        ("build-phase2.py", '<a href="../index.html#read">読みもの</a>', '<a href="../articles/">読みもの</a>'),
    ]:
        gp = ROOT / gen_name
        if gp.exists():
            gt = gp.read_text(encoding="utf-8")
            new_gt = gt.replace(old_s, new_s)
            if new_gt != gt:
                gp.write_text(new_gt, encoding="utf-8")
                synced_generators.append(gen_name)

    return {
        "html_files_updated": len(updated_files),
        "links_rewritten": links_rewritten,
        "already_pointing_to_articles": already_articles_nav,
        "top_index_hash_read_preserved": top_hash_read_preserved,
        "generators_synced": synced_generators,
        "sample_updated_files": updated_files[:10],
    }


# ==============================================================================
# 1-(b): articles/index.html を自己 canonical を持つ正規記事すべて（89本）で再生成
# ==============================================================================
AREA_DEEPDIVE_SLUGS = {
    "aji-sauna-villas.html": "選び方・入り方ガイド",  # 既存構成の「庵治で海を見ながら入るサウナ付きヴィラの選び方」を踏襲
}

AREA_DEEPDIVE_PREFIXES = (
    "aomori-akita-",
    "atami-",
    "awaji-",
    "chugoku-shikoku-",
    "fujigoko-",
    "hakone-",
    "hokkaido-tohoku-",
    "itoshima-",
    "izu-",
    "jozankei-",
    "kansai-",
    "karuizawa-",
    "kobe-",
    "kyushu-okinawa-",
    "minakami-",
    "miyakojima-",
    "nara-city-",
    "nasu-",
    "okinawa-",
    "shikoku-",
    "shirahama-",
)


def extract_existing_articles_index_layout() -> tuple[dict[str, str], list[str]]:
    """既存の articles/index.html から各記事の既存カテゴリ割り当てと並び順を取得する。"""
    cat_map: dict[str, str] = {}
    order_list: list[str] = []
    idx_path = ROOT / "articles" / "index.html"
    if not idx_path.exists():
        return cat_map, order_list
    t = idx_path.read_text(encoding="utf-8")
    for sec_m in re.finditer(r'<section\b[^>]*>\s*<h2 class="read-cat">([^<（]+)（\d+本）</h2>(.*?)</section>', t, re.S):
        cat_name = html_lib.unescape(sec_m.group(1)).strip()
        sec_body = sec_m.group(2)
        for hm in re.finditer(r'<h3><a href="([^"#?]+\.html)">', sec_body):
            fn = hm.group(1)
            cat_map[fn] = cat_name
            order_list.append(fn)
    return cat_map, order_list


def classify_article_category(fname: str, title: str, existing_cats: dict[str, str]) -> str:
    if fname in AREA_DEEPDIVE_SLUGS:
        return AREA_DEEPDIVE_SLUGS[fname]
    if fname.startswith("budget-") or fname == "choose-by-purpose-and-budget.html":
        return "予算・目的から選ぶ"
    if any(fname.startswith(pfx) for pfx in AREA_DEEPDIVE_PREFIXES):
        return "エリア深掘り"
    if fname in existing_cats:
        return existing_cats[fname]
    if any(k in title for k in ("ガイド", "選び方", "入り方", "確認したい")):
        return "選び方・入り方ガイド"
    return "特集"


def clean_article_title(raw_title: str) -> str:
    t = html_lib.unescape(re.sub(r"<[^>]+>", "", raw_title or "")).strip()
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s*[｜|]\s*サウなお宿\s*$", "", t).strip()
    return t


def clean_meta_description(raw_desc: str) -> str:
    d = html_lib.unescape(raw_desc or "").strip()
    d = re.sub(r"\s+", " ", d)
    return d


def collect_self_canonical_articles() -> list[dict[str, str]]:
    existing_cats, existing_order = extract_existing_articles_index_layout()
    order_rank = {fn: idx for idx, fn in enumerate(existing_order)}

    articles: list[dict[str, str]] = []
    for ap in sorted((ROOT / "articles").glob("*.html")):
        if ap.name == "index.html":
            continue
        t = ap.read_text(encoding="utf-8")
        self_url = f"https://saunaoyado.com/articles/{ap.name}"
        cm = re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)["\']', t, re.I)
        if not cm:
            cm = re.search(r'<link\b[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']', t, re.I)
        if not cm or cm.group(1).strip() != self_url:
            continue

        tm = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
        h1m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S | re.I)
        if tm and clean_article_title(tm.group(1)):
            title = clean_article_title(tm.group(1))
        elif h1m:
            title = clean_article_title(h1m.group(1))
        else:
            title = ap.stem

        dm = re.search(r'<meta\b[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', t, re.I)
        if not dm:
            dm = re.search(r'<meta\b[^>]*content=["\']([^"\']*)["\'][^>]*name=["\']description["\']', t, re.I)
        desc = clean_meta_description(dm.group(1)) if dm else ""

        cat = classify_article_category(ap.name, title, existing_cats)
        articles.append(
            {
                "fname": ap.name,
                "url": self_url,
                "title": title,
                "desc": desc,
                "category": cat,
                "rank": str(order_rank.get(ap.name, 9999)),
            }
        )

    articles.sort(key=lambda a: (int(a["rank"]), a["fname"]))
    return articles


def apply_task1b_regenerate_articles_index() -> dict[str, object]:
    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = fac_data["facilities"]
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    u30 = sum(1 for f in elig if f["price_band"] in ("under15000", "15000-30000", "under30000"))
    mid = sum(1 for f in elig if f["price_band"] == "30000-50000")
    o50 = sum(1 for f in elig if f["price_band"] == "over50000")

    canonical_articles = collect_self_canonical_articles()
    cat_order = ["予算・目的から選ぶ", "選び方・入り方ガイド", "エリア深掘り", "特集"]
    grouped: dict[str, list[dict[str, str]]] = {c: [] for c in cat_order}
    for art in canonical_articles:
        grouped[art["category"]].append(art)

    total_arts = len(canonical_articles)
    sections_html: list[str] = []
    ld_items: list[dict[str, object]] = []
    pos = 0

    for c in cat_order:
        items = grouped[c]
        if not items:
            continue
        cards_html: list[str] = []
        for a in items:
            pos += 1
            ld_items.append(
                {
                    "@type": "ListItem",
                    "position": pos,
                    "name": a["title"],
                    "url": a["url"],
                }
            )
            desc_p = f"<p>{esc(a['desc'])}</p>" if a["desc"] else ""
            cards_html.append(
                f'<div class="card"><h3><a href="{esc(a["fname"])}">{esc(a["title"])}</a></h3>{desc_p}</div>'
            )
        sections_html.append(
            f'<section aria-label="{esc(c)}">\n'
            f'<h2 class="read-cat">{esc(c)}（{len(items)}本）</h2>\n'
            f'<div class="grid">\n' + "\n".join(cards_html) + "\n</div>\n</section>"
        )

    ld_collection = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": "特集・読みもの一覧｜サウなお宿",
            "url": "https://saunaoyado.com/articles/",
            "description": f"客室サウナ・プライベートサウナ付きの宿に関する特集・エリア別まとめ・選び方ガイド全{total_arts}本の一覧。すべて公式情報の確認ベースで整理しています。",
            "isPartOf": {"@type": "WebSite", "name": "サウなお宿", "url": "https://saunaoyado.com/"},
        },
        ensure_ascii=False,
    )
    ld_breadcrumb = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
                {"@type": "ListItem", "position": 2, "name": "特集・読みもの一覧", "item": "https://saunaoyado.com/articles/"},
            ],
        },
        ensure_ascii=False,
    )
    ld_itemlist = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "サウなお宿 特集・読みもの一覧",
            "numberOfItems": len(ld_items),
            "itemListElement": ld_items,
        },
        ensure_ascii=False,
    )

    page_title = "特集・読みもの一覧｜客室サウナ・プライベートサウナ付きの宿｜サウなお宿"
    page_desc = f"サウナ付き客室とプライベートサウナのある宿をテーマ別・エリア別・予算別に探せる特集と選び方ガイド全{total_arts}本の一覧ページ。"

    articles_index_html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page_title)}</title><meta name="description" content="{esc(page_desc)}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><link rel="canonical" href="https://saunaoyado.com/articles/"><meta property="og:type" content="website"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{esc(page_title)}"><meta property="og:description" content="{esc(page_desc)}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><meta property="og:url" content="https://saunaoyado.com/articles/"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld_collection}</script><script type="application/ld+json">{ld_breadcrumb}</script><script type="application/ld+json">{ld_itemlist}</script></head><body>
<header class="site"><div class="bar"><a class="logo" href="../index.html"><img src="../assets/mark.svg" alt="" width="38" height="38"><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a>
<nav aria-label="メインメニュー"><a href="../search/">探す</a><details class="nav-areas"><summary>エリア</summary><div class="nav-areas-panel"><a href="../area/hokkaido.html">北海道</a><a href="../area/tohoku.html">東北地方</a><a href="../area/kanto.html">関東地方</a><a href="../area/chubu.html">中部地方</a><a href="../area/kansai.html">関西地方</a><a href="../area/chugoku.html">中国地方</a><a href="../area/shikoku.html">四国地方</a><a href="../area/kyushu.html">九州地方</a><a href="../area/okinawa.html">沖縄</a><a class="all" href="../index.html#areas">すべてのエリア</a></div></details><a href="../articles/couples-sauna-rooms.html">ふたりで</a><details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel"><a href="../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a><a href="../articles/budget-under-30000.html">1泊30,000円未満（{u30}軒）</a><a href="../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（{mid}軒）</a><a href="../articles/budget-over-50000.html">1泊50,000円以上（{o50}軒）</a></div></details><a href="../articles/" aria-current="page">読みもの</a><a href="../about.html">運営者情報</a><a class="lang" href="../en/" lang="en" hreflang="en">English</a></nav></div></header>
<main class="wrap">
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">特集・読みもの一覧</span></nav>
<h1>特集・読みもの一覧</h1>
<p class="lead">客室サウナ・プライベートサウナ付きの宿を条件や過ごし方から探せる全{total_arts}本の記事一覧。各記事とも公式サイトや公式発表で確認できた事実だけをもとに整理しています。</p>
{chr(10).join(sections_html)}
</main>
<footer class="site"><div class="foot-inner"><div class="foot-grid"><div><a class="foot-logo" href="../index.html"><img src="../assets/mark.svg" alt="" width="34" height="34" loading="lazy">サウな<em>お宿</em></a><p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p></div><div><h2>エリアから探す</h2><ul><li><a href="../area/hokkaido.html">北海道</a></li><li><a href="../area/tohoku.html">東北地方</a></li><li><a href="../area/kanto.html">関東地方</a></li><li><a href="../area/chubu.html">中部地方</a></li><li><a href="../area/kansai.html">関西地方</a></li><li><a href="../area/chugoku.html">中国地方</a></li><li><a href="../area/shikoku.html">四国地方</a></li><li><a href="../area/kyushu.html">九州地方</a></li><li><a href="../area/okinawa.html">沖縄</a></li></ul></div><div><h2>このサイトについて</h2><ul><li><a href="../about.html">運営者情報</a></li><li><a href="../privacy.html">プライバシーポリシー</a></li><li><a href="../disclosure.html">広告・PR表記について</a></li><li><a href="../contact.html">お問い合わせ</a></li></ul></div></div><div class="foot-bottom"><span>サウなお宿 編集部</span><span>掲載情報は各ページ記載の公式確認日時点のものです</span></div></div></footer><script src="../motion.js" defer></script><script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "f9394a9e18bf4fb493e555b1a6186a3e"}}'></script></body></html>
"""

    out_path = ROOT / "articles" / "index.html"
    prev_txt = out_path.read_text(encoding="utf-8") if out_path.exists() else None
    updated = prev_txt != articles_index_html
    if updated:
        out_path.write_text(articles_index_html, encoding="utf-8")

    return {
        "articles_index_updated": updated,
        "self_canonical_articles_count": total_arts,
        "by_category": {c: len(grouped[c]) for c in cat_order},
    }


# ==============================================================================
# 2: 全ページのアフィリエイトリンク有無 ⇔「アフィリエイト広告を含みます」表記の双方向整合
# ==============================================================================
def insert_pr_disclosure(html_text: str) -> str:
    """他ページの既存パターン（H1 直下、price-line がある場合はその直下の meta 位置）に合わせてPR表記を挿入する。"""
    if PR_SUBSTR in html_text:
        return html_text

    # H1 の直後に <p class="price-line">...</p> がある施設ページはその直後へ挿入
    m_h1_price = re.search(r"(<h1\b[^>]*>.*?</h1>\s*<p class=\"price-line\"[^>]*>.*?</p>)", html_text, re.S | re.I)
    if m_h1_price:
        pos = m_h1_price.end()
        return html_text[:pos] + "\n" + PR_TAG + html_text[pos:]

    m_h1 = re.search(r"<h1\b[^>]*>.*?</h1>", html_text, re.S | re.I)
    if m_h1:
        pos = m_h1.end()
        return html_text[:pos] + "\n" + PR_TAG + html_text[pos:]

    m_main = re.search(r"<main\b[^>]*>", html_text, re.I)
    if m_main:
        pos = m_main.end()
        return html_text[:pos] + "\n" + PR_TAG + html_text[pos:]

    return PR_TAG + "\n" + html_text


def remove_pr_disclosure(html_text: str) -> str:
    """リンクが無いページから「アフィリエイト広告を含みます」系表記を除去する。"""
    html_text = re.sub(
        r'[ \t]*<p\b[^>]*>\s*※この記事はアフィリエイト広告(?:（PR）)?を含みます。\s*</p>\r?\n?',
        "",
        html_text,
    )
    html_text = re.sub(
        r"※この記事はアフィリエイト広告(?:（PR）)?を含みます。\s*",
        "",
        html_text,
    )
    return html_text


def apply_task2_pr_disclosure() -> dict[str, object]:
    pr_added_files: list[str] = []
    pr_removed_files: list[str] = []
    ambiguous_pr_slot_cleaned: list[str] = []
    with_aff_and_pr = 0
    without_aff_and_no_pr = 0

    for p in iter_site_html_files():
        if p.name in ("TEMPLATE-hotel.html", "disclosure.html"):
            continue
        rel_str = str(p.relative_to(ROOT))
        t = p.read_text(encoding="utf-8")
        orig = t

        # area ページの曖昧な「含む場合があります」スロットを整理し、実リンク有無に基づく確定表記へ統一
        if '<div class="pr-slot">このページにはアフィリエイト広告（PR）を含む場合があります。</div>' in t:
            t = re.sub(
                r'[ \t]*<div class="pr-slot">このページにはアフィリエイト広告（PR）を含む場合があります。</div>\r?\n?',
                "",
                t,
            )
            ambiguous_pr_slot_cleaned.append(rel_str)

        has_aff = len(extract_affiliate_hrefs(t)) > 0
        has_pr = PR_SUBSTR in t

        if has_aff:
            if not has_pr:
                t = insert_pr_disclosure(t)
                pr_added_files.append(rel_str)
            with_aff_and_pr += 1
        else:
            if has_pr or "アフィリエイト広告（PR）を含みます" in t:
                t = remove_pr_disclosure(t)
                pr_removed_files.append(rel_str)
            without_aff_and_no_pr += 1

        if t != orig:
            p.write_text(t, encoding="utf-8")

    # apply-agy-pass-b2.py で meta_pr_m が元々無くてもアフィリリンクがあれば PR_TAG を出力するよう同期
    pb2 = ROOT / "apply-agy-pass-b2.py"
    pb2_pr_synced = False
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        old_pr_cond = (
            "    if meta_pr_m and extract_affiliate_url_set(t):\n"
            "        parts.append(meta_pr_m.group(0))"
        )
        new_pr_cond = (
            "    if has_affiliate_link_in_page(t):\n"
            "        parts.append(meta_pr_m.group(0) if meta_pr_m else '<p class=\"meta\">※この記事はアフィリエイト広告を含みます。</p>')"
        )
        if "def has_affiliate_link_in_page(" not in gt:
            helper_def = (
                "def has_affiliate_link_in_page(text: str) -> bool:\n"
                "    t_c = re.sub(r'<!--.*?-->', '', text, flags=re.S)\n"
                "    t_c = re.sub(r'<(script|style)[^>]*>.*?</\\1>', '', t_c, flags=re.S | re.I)\n"
                "    for _m in re.finditer(r'<a\\b([^>]*)>', t_c, re.I):\n"
                "        _at = _m.group(1)\n"
                "        if any(_mk in _at for _mk in ('a8mat', 'px.a8.net', 'valuecommerce.com', 'afl.rakuten.co.jp', 'moshimo.com', 'linksynergy.com')):\n"
                "            return True\n"
                "        if re.search(r'\\brel\\s*=\\s*[\"\\x27][^\"\\x27]*\\bsponsored\\b', _at, re.I):\n"
                "            return True\n"
                "    return False\n\n\n"
            )
            gt = gt.replace("def extract_affiliate_url_set(", helper_def + "def extract_affiliate_url_set(", 1)
        if old_pr_cond in gt:
            gt = gt.replace(old_pr_cond, new_pr_cond, 1)
            pb2.write_text(gt, encoding="utf-8")
            pb2_pr_synced = True

    return {
        "pr_added_count": len(pr_added_files),
        "pr_added_hotels": [f for f in pr_added_files if f.startswith("hotel/")],
        "pr_added_areas_count": sum(1 for f in pr_added_files if f.startswith("area/")),
        "pr_added_other": [f for f in pr_added_files if not f.startswith(("hotel/", "area/"))],
        "pr_removed_count": len(pr_removed_files),
        "pr_removed_files": pr_removed_files,
        "ambiguous_pr_slot_cleaned_count": len(ambiguous_pr_slot_cleaned),
        "total_pages_with_affiliate_and_pr": with_aff_and_pr,
        "total_pages_without_affiliate_and_no_pr": without_aff_and_no_pr,
        "pass_b2_pr_synced": pb2_pr_synced,
    }


# ==============================================================================
# 3: 施設ページの .same-pref-hotels と「同じエリアのサウナ付き客室」の重複排除 + apply-agy-pass-b2.py 反映
# ==============================================================================
SAME_PREF_BLOCK_RE = re.compile(
    r"(?:<!-- agy-r5-same-pref:start -->\s*)?"
    r'(<section\b[^>]*class="[^"]*\bsame-pref-hotels\b[^"]*"[^>]*>.*?</section>)'
    r"(?:\s*<!-- agy-r5-same-pref:end -->)?",
    re.S | re.I,
)
EMPTY_SAME_PREF_MARKER_RE = re.compile(
    r"[ \t]*<!-- agy-r5-same-pref:start -->\s*<!-- agy-r5-same-pref:end -->\r?\n?"
)


def _norm_hotel_href(href: str) -> str:
    clean = (href or "").split("#")[0].split("?")[0].strip()
    return Path(clean).name if clean else ""


def extract_same_area_hotel_names(html_text: str) -> set[str]:
    m = re.search(r"<h2>同じエリアのサウナ付き客室</h2>\s*<ul[^>]*>(.*?)</ul>", html_text, re.S | re.I)
    if not m:
        return set()
    names: set[str] = set()
    for href in re.findall(r'href=["\']([^"\']+)["\']', m.group(1), re.I):
        fn = _norm_hotel_href(href)
        if fn:
            names.add(fn)
    return names


def dedupe_same_pref_section_in_html(html_text: str, self_filename: str = "") -> tuple[str, int, bool]:
    """既存リスト『同じエリアのサウナ付き客室』に載っている宿を .same-pref-hotels から除去する。
    空になった場合は .same-pref-hotels セクションごと除去する。
    戻り値: (更新後HTML, 除去した重複宿リンク数, セクションごと除去したか)
    """
    same_area_set = extract_same_area_hotel_names(html_text)
    if self_filename:
        same_area_set.add(self_filename)

    removed_items = 0
    section_removed = False

    def _repl(m: re.Match) -> str:
        nonlocal removed_items, section_removed
        sec_html = m.group(1)
        ul_m = re.search(r"<ul[^>]*>(.*?)</ul>", sec_html, re.S | re.I)
        if not ul_m:
            section_removed = True
            return ""
        kept_lis: list[str] = []
        seen: set[str] = set()
        for li_m in re.finditer(r"<li\b[^>]*>.*?</li>", ul_m.group(1), re.S | re.I):
            li_html = li_m.group(0)
            hm = re.search(r'href=["\']([^"\']+)["\']', li_html, re.I)
            fn = _norm_hotel_href(hm.group(1)) if hm else ""
            if fn and (fn in same_area_set or fn in seen):
                removed_items += 1
                continue
            if fn:
                seen.add(fn)
            kept_lis.append(li_html)

        if not kept_lis:
            section_removed = True
            return ""

        return (
            "<!-- agy-r5-same-pref:start -->"
            '<section class="same-pref-hotels" data-same-pref>'
            "<h2>同じ都道府県の他のサウナ付きの宿</h2>"
            f'<ul>{"".join(kept_lis)}</ul>'
            "</section>"
            "<!-- agy-r5-same-pref:end -->"
        )

    new_html = SAME_PREF_BLOCK_RE.sub(_repl, html_text)
    # セクション除去後に余分な空行や空マーカーが残らないよう整形
    new_html = EMPTY_SAME_PREF_MARKER_RE.sub("", new_html)
    new_html = re.sub(r"\n{3,}", "\n\n", new_html)
    if section_removed:
        new_html = re.sub(r"\n\s*\n(<h2>同じエリアのサウナ付き客室</h2>)", r"\n\1", new_html)
    return new_html, removed_items, section_removed


PASS_B2_DEDUPE_HELPER = '''def dedupe_same_pref_against_same_area(same_pref_raw: str, same_area_raw: str, self_filename: str = "") -> str:
    """既存の『同じエリアのサウナ付き客室』リストと重複する宿を .same-pref-hotels から除去（空ならセクションごと除去）。"""
    if not same_pref_raw:
        return ""
    area_fns: set[str] = set()
    if self_filename:
        area_fns.add(self_filename)
    for _href in re.findall(r'href=["\\']([^"\\']+)["\\']', same_area_raw or "", re.I):
        _fn = Path(_href.split("#")[0].split("?")[0]).name
        if _fn:
            area_fns.add(_fn)
    _ul_m = re.search(r"<ul[^>]*>(.*?)</ul>", same_pref_raw, re.S | re.I)
    if not _ul_m:
        return ""
    _kept: list[str] = []
    _seen: set[str] = set()
    for _li_m in re.finditer(r"<li\\b[^>]*>.*?</li>", _ul_m.group(1), re.S | re.I):
        _li = _li_m.group(0)
        _hm = re.search(r'href=["\\']([^"\\']+)["\\']', _li, re.I)
        _fn = Path(_hm.group(1).split("#")[0].split("?")[0]).name if _hm else ""
        if _fn and (_fn in area_fns or _fn in _seen):
            continue
        if _fn:
            _seen.add(_fn)
        _kept.append(_li)
    if not _kept:
        return ""
    return (
        "<!-- agy-r5-same-pref:start -->"
        '<section class="same-pref-hotels" data-same-pref>'
        "<h2>同じ都道府県の他のサウナ付きの宿</h2>"
        f'<ul>{"".join(_kept)}</ul>'
        "</section>"
        "<!-- agy-r5-same-pref:end -->"
    )
'''


def sync_pass_b2_same_pref_dedupe() -> bool:
    pb2 = ROOT / "apply-agy-pass-b2.py"
    if not pb2.exists():
        return False
    gt = pb2.read_text(encoding="utf-8")
    orig = gt

    if "def dedupe_same_pref_against_same_area(" not in gt:
        gt = gt.replace(
            "def restructure_hotel_page(hp: Path, fac: dict) -> bool:",
            PASS_B2_DEDUPE_HELPER + "\n\ndef restructure_hotel_page(hp: Path, fac: dict) -> bool:",
            1,
        )

    # same_pref_m の抽出をマーカー有無どちらでも拾えるように更新
    gt = gt.replace(
        '    same_pref_m = re.search(r"(<!-- agy-r5-same-pref:start -->.*?<!-- agy-r5-same-pref:end -->)", body, re.S)',
        '    same_pref_m = re.search(r"((?:<!-- agy-r5-same-pref:start -->\\s*)?<section\\b[^>]*class=\\"[^\\"]*\\bsame-pref-hotels\\b[^\\"]*\\"[^>]*>.*?</section>(?:\\s*<!-- agy-r5-same-pref:end -->)?)", body, re.S)',
    )

    old_append = (
        "    if same_pref_m:\n"
        "        parts.append(same_pref_m.group(1).strip())\n"
        "    if same_area_m:\n"
        "        parts.append(same_area_m.group(1).strip())"
    )
    new_append = (
        "    if same_pref_m:\n"
        "        _deduped_sp = dedupe_same_pref_against_same_area(\n"
        "            same_pref_m.group(1).strip(),\n"
        "            same_area_m.group(1) if same_area_m else '',\n"
        "            hp.name,\n"
        "        )\n"
        "        if _deduped_sp:\n"
        "            parts.append(_deduped_sp)\n"
        "    if same_area_m:\n"
        "        parts.append(same_area_m.group(1).strip())"
    )
    if old_append in gt:
        gt = gt.replace(old_append, new_append, 1)

    if gt != orig:
        pb2.write_text(gt, encoding="utf-8")
        return True
    return False


def apply_task3_dedupe_same_pref() -> dict[str, object]:
    hotels_modified = 0
    duplicate_items_removed = 0
    sections_emptied_and_removed = 0
    sections_remaining = 0
    modified_files: list[str] = []
    emptied_files: list[str] = []

    for hp in sorted((ROOT / "hotel").glob("*.html")):
        t = hp.read_text(encoding="utf-8")
        new_t, n_rem, sec_rem = dedupe_same_pref_section_in_html(t, self_filename=hp.name)
        if new_t != t:
            hp.write_text(new_t, encoding="utf-8")
            hotels_modified += 1
            modified_files.append(f"hotel/{hp.name}")
        duplicate_items_removed += n_rem
        if sec_rem:
            sections_emptied_and_removed += 1
            emptied_files.append(f"hotel/{hp.name}")
        if 'class="same-pref-hotels"' in new_t:
            sections_remaining += 1

    pb2_updated = sync_pass_b2_same_pref_dedupe()

    return {
        "hotel_files_modified": hotels_modified,
        "duplicate_links_removed": duplicate_items_removed,
        "sections_emptied_and_removed": sections_emptied_and_removed,
        "sections_remaining": sections_remaining,
        "emptied_files": emptied_files,
        "sample_modified_files": modified_files[:10],
        "apply_agy_pass_b2_updated": pb2_updated,
    }


# ==============================================================================
# validate_site.py への Round 6 検査追加
#   - 1(c): articles/index.html が自己canonicalを持つ全記事を過不足なく網羅しているか
#   - 2: 全ページのアフィリエイトリンク有無 ⇔「アフィリエイト広告を含みます」表記の双方向検査
#   - 3: 施設ページの .same-pref-hotels と「同じエリアのサウナ付き客室」の重複0件・空セクション0件検査
# ==============================================================================
VALIDATE_ROUND6_BLOCK = """# agy-round6-checks:start
# 15. Round 6 回帰防止検査 (2026-12-08 追加):
# - (1c) articles/index.html が自己 canonical を持つ全記事を過不足なく網羅していること
# - (2)  全ページのアフィリエイトリンク有無 ⇔「アフィリエイト広告を含みます」表記の双方向一致
# - (3)  hotel/*.html の .same-pref-hotels と「同じエリアのサウナ付き客室」に重複宿リンクが無く、空の .same-pref-hotels も無いこと
_R6_AFF_MARKERS = ("a8mat", "px.a8.net", "valuecommerce.com", "afl.rakuten.co.jp", "moshimo.com", "linksynergy.com")

# (1c) articles/index.html の自己 canonical 記事網羅検査
_self_canon_articles = set()
for _ap in sorted((ROOT / "articles").glob("*.html")):
    if _ap.name == "index.html":
        continue
    _at = texts.get(_ap, "")
    _self_u = f"https://saunaoyado.com/articles/{_ap.name}"
    _cm = re.search(r'<link\\b[^>]*rel=["\\\']canonical["\\\'][^>]*href=["\\\']([^"\\\']+)["\\\']', _at, re.I)
    if not _cm:
        _cm = re.search(r'<link\\b[^>]*href=["\\\']([^"\\\']+)["\\\'][^>]*rel=["\\\']canonical["\\\']', _at, re.I)
    if _cm and _cm.group(1).strip() == _self_u:
        _self_canon_articles.add(_ap.name)

_art_idx_t = texts.get(ROOT / "articles" / "index.html", "")
_art_idx_cards = set(re.findall(r'<div class="card"><h3><a href="([^"#?]+\\.html)">', _art_idx_t))
_missing_in_art_idx = sorted(_self_canon_articles - _art_idx_cards)
_extra_in_art_idx = sorted(_art_idx_cards - _self_canon_articles)
if _missing_in_art_idx:
    errors.append(f"articles/index.html: 自己canonical記事の掲載漏れ {len(_missing_in_art_idx)}件 ({_missing_in_art_idx[:10]})")
if _extra_in_art_idx:
    errors.append(f"articles/index.html: 非自己canonical記事の混入 {len(_extra_in_art_idx)}件 ({_extra_in_art_idx[:10]})")

# (1a) 共通ナビ「読みもの」に #read 向きが残っていないこと（トップ index.html 自身の #read は維持されていること）
for _p, _t in texts.items():
    _rel = _p.relative_to(ROOT)
    if _rel == Path("index.html"):
        if not re.search(r'<a\\b[^>]*href="#read"[^>]*>\\s*読みもの\\s*</a>', _t):
            errors.append("index.html: トップページ自身の共通ナビ「読みもの」ページ内リンク (#read) が失われています")
        continue
    if re.search(r'<a\\b[^>]*href="[^"]*#read"[^>]*>\\s*読みもの\\s*</a>', _t):
        errors.append(f"{_rel}: 共通ナビ「読みもの」が #read のまま残っています (/articles/ 向きが必要)")

# (1c-extra) articles/index.html の各カテゴリ見出し件数（N本）と実カード数の一致
for _sec_m in re.finditer(r'<section\\b[^>]*>\\s*<h2 class="read-cat">([^<（]+)（(\\d+)本）</h2>(.*?)</section>', _art_idx_t, re.S):
    _cat_n = int(_sec_m.group(2))
    _real_n = len(re.findall(r'<div class="card">', _sec_m.group(3)))
    if _cat_n != _real_n:
        errors.append(f"articles/index.html: カテゴリ「{_sec_m.group(1)}」見出し件数 ({_cat_n}本) != 実カード数 ({_real_n}本)")

# (2) アフィリエイトリンク有無 ⇔「アフィリエイト広告を含みます」表記の双方向検査
for _p, _t in texts.items():
    if _p.name in ("TEMPLATE-hotel.html", "disclosure.html"):
        continue
    _rel = _p.relative_to(ROOT)
    _tc = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
    _tc = re.sub(r"<(script|style)[^>]*>.*?</\\1>", "", _tc, flags=re.S | re.I)
    _has_aff = False
    for _am in re.finditer(r"<a\\b([^>]*)>", _tc, re.I):
        _attrs = _am.group(1)
        if any(_mk in _attrs for _mk in _R6_AFF_MARKERS) or re.search(r'\\brel\\s*=\\s*["\\\'][^"\\\']*\\bsponsored\\b', _attrs, re.I):
            _has_aff = True
            break
    _has_pr_exact = "アフィリエイト広告を含みます" in _tc
    _has_pr_any = bool(re.search(r"アフィリエイト広告(?:（PR）)?を含(?:みます|む場合があります)", _tc))
    if _has_aff and not _has_pr_exact:
        errors.append(f"{_rel}: アフィリエイトリンクがあるのに「アフィリエイト広告を含みます」の表記がありません")
    elif (not _has_aff) and _has_pr_any:
        errors.append(f"{_rel}: アフィリエイトリンクが無いのに「アフィリエイト広告を含みます」等の表記が残っています")

# (3) 施設ページ .same-pref-hotels と「同じエリアのサウナ付き客室」の重複・空セクション検査
for _p, _t in texts.items():
    _rel = _p.relative_to(ROOT)
    if not str(_rel).startswith("hotel/"):
        continue
    _spm = re.search(r'<section\\b[^>]*class="[^"]*\\bsame-pref-hotels\\b[^"]*"[^>]*>(.*?)</section>', _t, re.S | re.I)
    if not _spm:
        continue
    _sp_fns = [Path(_h.split("#")[0].split("?")[0]).name for _h in re.findall(r'href=["\\\']([^"\\\']+)["\\\']', _spm.group(1), re.I)]
    if not _sp_fns:
        errors.append(f"{_rel}: 空の .same-pref-hotels セクションが残っています")
    _sam = re.search(r"<h2>同じエリアのサウナ付き客室</h2>\\s*<ul[^>]*>(.*?)</ul>", _t, re.S | re.I)
    _sa_fns = {Path(_h.split("#")[0].split("?")[0]).name for _h in re.findall(r'href=["\\\']([^"\\\']+)["\\\']', _sam.group(1), re.I)} if _sam else set()
    _dups = sorted(set(_sp_fns) & _sa_fns)
    if _dups:
        errors.append(f"{_rel}: .same-pref-hotels と「同じエリアのサウナ付き客室」に重複宿があります ({_dups})")
# agy-round6-checks:end
"""


def update_validate_site_checks() -> bool:
    vp = ROOT / "validate_site.py"
    if not vp.exists():
        return False
    vt = vp.read_text(encoding="utf-8")
    orig = vt
    if "# agy-round6-checks:start" in vt:
        vt = re.sub(
            r"# agy-round6-checks:start.*?# agy-round6-checks:end\n?",
            lambda _: VALIDATE_ROUND6_BLOCK,
            vt,
            flags=re.S,
        )
    else:
        anchor = 'print(f"検査: 掲載{PAGES}軒'
        assert anchor in vt, "validate_site.py anchor not found"
        vt = vt.replace(anchor, VALIDATE_ROUND6_BLOCK + "\n" + anchor, 1)
    if vt != orig:
        vp.write_text(vt, encoding="utf-8")
        return True
    return False


def main() -> int:
    aff_before = snapshot_affiliates()

    res_1a = apply_task1a_nav_read_links()
    res_1b = apply_task1b_regenerate_articles_index()
    res_2 = apply_task2_pr_disclosure()
    res_3 = apply_task3_dedupe_same_pref()
    val_updated = update_validate_site_checks()

    verify_affiliates_preserved(aff_before)

    report = {
        "task1a_nav_read_links": res_1a,
        "task1b_articles_index": res_1b,
        "task2_pr_disclosure": res_2,
        "task3_same_pref_dedupe": res_3,
        "validate_site_updated": val_updated,
        "affiliate_links_and_keyphrase_preserved": True,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
