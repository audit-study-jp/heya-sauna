#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-seo-agy-20261208-p0a.py — サウなお宿 SEO実装パッチ第1弾（既存ページ最適化・冪等）

対象施策:
  - P0-1: 都道府県47受け皿ページ（area/*/*.html 45件 + area/hokkaido.html + area/okinawa.html）の
          title / og:title に実掲載軒数と「ホテル・旅館を比較」を反映（generate_site_data.py 同期）
  - P0-3(既存分):
      (a) 自己canonical記事内の旧都道府県記事（articles/<県>-sauna-rooms.html 等）向き非正規リンクを
          正規の /area/ URL へ一括付け替え
      (b) 自己canonical全記事の BreadcrumbList JSON-LD 第2階層 (#read) を /articles/ へ正規化し、
          可視パンくず (.crumb) にも「特集・読みもの」中間ノードを統一追加
      (c) 都道府県ページから該当県内のエリア深掘り記事（16本）への内部リンク追加
      (d) トップ index.html の WebSite JSON-LD 強化、search/index.html の title/og/BreadcrumbList 強化
  - P0-4(既存分):
      (a) hotel/*.html の title 60字超 5件を60字以内へ簡潔化
      (b) hotel/*.html の description 60字未満 22件・160字超 1件を公式確認済み事実のみで85〜145字へ最適化
      (c) 自己canonical articles/*.html の description 160字超 15件を120〜155字へ適正化
      (d) about.html / standards.html の title・description 拡充、standards.html の og:url 不一致修正、
          AboutPage / WebPage JSON-LD 追加
"""
from __future__ import annotations

import html as html_lib
import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"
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

PREF_SLUG = {
    "北海道": "hokkaido", "青森県": "aomori", "岩手県": "iwate", "宮城県": "miyagi",
    "秋田県": "akita", "山形県": "yamagata", "福島県": "fukushima",
    "茨城県": "ibaraki", "栃木県": "tochigi", "群馬県": "gunma", "埼玉県": "saitama",
    "千葉県": "chiba", "東京都": "tokyo", "神奈川県": "kanagawa",
    "新潟県": "niigata", "富山県": "toyama", "石川県": "ishikawa", "福井県": "fukui",
    "山梨県": "yamanashi", "長野県": "nagano", "岐阜県": "gifu", "静岡県": "shizuoka",
    "愛知県": "aichi", "三重県": "mie",
    "滋賀県": "shiga", "京都府": "kyoto", "大阪府": "osaka", "兵庫県": "hyogo",
    "奈良県": "nara", "和歌山県": "wakayama",
    "鳥取県": "tottori", "島根県": "shimane", "岡山県": "okayama", "広島県": "hiroshima",
    "山口県": "yamaguchi",
    "徳島県": "tokushima", "香川県": "kagawa", "愛媛県": "ehime", "高知県": "kochi",
    "福岡県": "fukuoka", "佐賀県": "saga", "長崎県": "nagasaki", "熊本県": "kumamoto",
    "大分県": "oita", "宮崎県": "miyazaki", "鹿児島県": "kagoshima", "沖縄県": "okinawa",
}


def iter_site_html_files() -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*.html")):
        if any(part in EXCLUDE_DIRS for part in p.relative_to(ROOT).parts):
            continue
        out.append(p)
    return out


def extract_affiliate_hrefs(html_text: str) -> list[str]:
    res = []
    tc = re.sub(r"<!--.*?-->", "", html_text, flags=re.S)
    tc = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", tc, flags=re.S | re.I)
    for m in re.finditer(r"<a\b([^>]*)>", tc, re.I):
        attrs = m.group(1)
        hm = re.search(r'href="([^"]*)"', attrs, re.I) or re.search(r"href='([^']*)'", attrs, re.I)
        href = hm.group(1) if hm else ""
        if any(mk in attrs for mk in AFFILIATE_MARKERS) or re.search(r'\brel\s*=\s*["\'][^"\']*\bsponsored\b', attrs, re.I):
            res.append(href)
    return res


def snapshot_affiliates():
    return {
        p: (extract_affiliate_hrefs(t := p.read_text(encoding="utf-8")), t.count(A8MAT))
        for p in iter_site_html_files()
    }


def verify_affiliates(before):
    for p, (aff_b, a8_b) in before.items():
        t = p.read_text(encoding="utf-8")
        if extract_affiliate_hrefs(t) != aff_b:
            raise AssertionError(f"{p.relative_to(ROOT)}: affiliate href changed!")
        if t.count(A8MAT) != a8_b:
            raise AssertionError(f"{p.relative_to(ROOT)}: a8mat count changed!")
    if KEYPHRASE not in (ROOT / "index.html").read_text(encoding="utf-8"):
        raise AssertionError("Keyphrase missing from index.html!")


def set_title_and_og(html_text: str, new_title_plain: str) -> str:
    esc_t = html_lib.escape(new_title_plain, quote=True)
    html_text = re.sub(r"<title>.*?</title>", f"<title>{esc_t}</title>", html_text, count=1, flags=re.S)
    html_text = re.sub(
        r'(<meta\b[^>]*property=["\']og:title["\'][^>]*content=["\'])[^"\']*(["\'])',
        rf"\g<1>{esc_t}\g<2>",
        html_text,
        count=1,
    )
    return html_text


def set_desc_and_og(html_text: str, new_desc_plain: str, sync_lodging_ld: bool = False) -> str:
    esc_d = html_lib.escape(new_desc_plain, quote=True)
    html_text = re.sub(
        r'(<meta\b[^>]*name=["\']description["\'][^>]*content=["\'])[^"\']*(["\'])',
        rf"\g<1>{esc_d}\g<2>",
        html_text,
        count=1,
    )
    html_text = re.sub(
        r'(<meta\b[^>]*property=["\']og:description["\'][^>]*content=["\'])[^"\']*(["\'])',
        rf"\g<1>{esc_d}\g<2>",
        html_text,
        count=1,
    )
    if sync_lodging_ld:
        def _upd_ld(m: re.Match) -> str:
            raw = m.group(1).strip()
            try:
                ld = json.loads(raw)
            except Exception:
                return m.group(0)
            if isinstance(ld, dict) and ld.get("@type") == "LodgingBusiness":
                ld["description"] = new_desc_plain
                return f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
            return m.group(0)
        html_text = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _upd_ld, html_text, flags=re.S)
    return html_text


def main() -> int:
    snap = snapshot_affiliates()
    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = fac_data["facilities"]
    changed_files: set[str] = set()

    def write_if_changed(p: Path, new_t: str, orig_t: str):
        if new_t != orig_t:
            p.write_text(new_t, encoding="utf-8")
            changed_files.add(str(p.relative_to(ROOT)))

    # ==========================================================================
    # 1. P0-1: 都道府県47受け皿ページ title / og:title 実軒数＆比較化
    # ==========================================================================
    for pref, pslug in PREF_SLUG.items():
        lst = [f for f in facs if f.get("prefecture") == pref]
        if not lst:
            continue
        area_slug = lst[0]["area"]
        cnt = len(lst)
        if pref == "北海道":
            target_p = ROOT / "area" / "hokkaido.html"
            new_title = f"北海道のサウナ付き客室・プライベートサウナ宿{cnt}軒｜ホテル・旅館を比較｜サウなお宿"
        elif pref == "沖縄県":
            target_p = ROOT / "area" / "okinawa.html"
            new_title = f"沖縄県のサウナ付き客室・プライベートサウナ宿{cnt}軒｜ホテル・旅館・ヴィラを比較｜サウなお宿"
        else:
            target_p = ROOT / "area" / area_slug / f"{pslug}.html"
            new_title = f"{pref}のサウナ付き客室・プライベートサウナ宿{cnt}軒｜ホテル・旅館を比較｜サウなお宿"
        if target_p.exists():
            orig = target_p.read_text(encoding="utf-8")
            upd = set_title_and_og(orig, new_title)
            write_if_changed(target_p, upd, orig)

    # generate_site_data.py の title テンプレートも同期（先祖返り防止）
    gsd_p = ROOT / "generate_site_data.py"
    if gsd_p.exists():
        gsd_orig = gsd_p.read_text(encoding="utf-8")
        gsd_upd = gsd_orig.replace(
            'page_title = f"{pref}のサウナ付き客室とプライベートサウナのあるホテル・宿｜サウなお宿"',
            'page_title = f"{pref}のサウナ付き客室・プライベートサウナ宿{len(lst)}軒｜ホテル・旅館を比較｜サウなお宿"',
        )
        write_if_changed(gsd_p, gsd_upd, gsd_orig)

    # ==========================================================================
    # 2. P0-3(c): 都道府県ページ → 県内エリア深掘り記事への文脈リンク追加
    # ==========================================================================
    SUBAREA_LINKS = {
        "area/hokkaido.html": [("../articles/jozankei-sauna-rooms.html", "定山渓温泉のサウナ付きの宿5軒を見る")],
        "area/tohoku/aomori.html": [("../../articles/aomori-akita-sauna-rooms.html", "青森・秋田の蔵サウナ宿2軒の比較記事を読む")],
        "area/tohoku/akita.html": [("../../articles/aomori-akita-sauna-rooms.html", "青森・秋田の蔵サウナ宿2軒の比較記事を読む")],
        "area/kanto/tochigi.html": [("../../articles/nasu-sauna-rooms.html", "那須のサウナ付きの宿3軒を深掘りする")],
        "area/kanto/gunma.html": [
            ("../../articles/minakami-sauna-rooms.html", "みなかみのサウナ付きの宿3軒"),
            ("../../articles/karuizawa-sauna-rooms.html", "軽井沢・北軽井沢のサウナ付きの宿3軒"),
        ],
        "area/kanto/kanagawa.html": [("../../articles/hakone-yugawara-sauna-rooms.html", "箱根・湯河原の客室サウナ7軒の見分け方")],
        "area/chubu/yamanashi.html": [("../../articles/fujigoko-sauna-rooms.html", "富士五湖（河口湖・山中湖・忍野）の6軒を比較する")],
        "area/chubu/nagano.html": [("../../articles/karuizawa-sauna-rooms.html", "軽井沢・北軽井沢のサウナ付きの宿3軒を見る")],
        "area/chubu/shizuoka.html": [
            ("../../articles/atami-sauna-rooms.html", "熱海の客室サウナ4軒"),
            ("../../articles/izu-sauna-rooms.html", "伊豆・御殿場・静岡の5軒"),
        ],
        "area/kansai/hyogo.html": [
            ("../../articles/awaji-sauna-rooms.html", "淡路島のサウナ付き宿の選び方"),
            ("../../articles/kobe-sauna-rooms.html", "神戸（三宮・舞子・有馬）の3軒"),
        ],
        "area/kansai/nara.html": [("../../articles/nara-city-sauna-rooms.html", "奈良市内のサウナ付きの宿3軒を比較する")],
        "area/kansai/wakayama.html": [("../../articles/shirahama-sauna-rooms.html", "白浜のサウナ付きヴィラ3軒を棟構成で比べる")],
        "area/shikoku/kagawa.html": [("../../articles/aji-sauna-villas.html", "高松・庵治の海辺サウナヴィラ2軒を比べる")],
        "area/kyushu/fukuoka.html": [("../../articles/itoshima-sauna-rooms.html", "糸島の一棟貸しサウナヴィラ4軒を比較する")],
        "area/okinawa.html": [("../articles/miyakojima-sauna-rooms.html", "宮古島のサウナ付きの宿3軒を深掘りする")],
    }
    for rel_p, link_items in SUBAREA_LINKS.items():
        ap = ROOT / rel_p
        if not ap.exists():
            continue
        orig = ap.read_text(encoding="utf-8")
        missing_links = [(h, lbl) for h, lbl in link_items if Path(h).name not in orig]
        if not missing_links:
            continue
        anchors = "｜".join(f'<a href="{h}">{lbl}</a>' for h, lbl in missing_links)
        block = f'<p class="hub-links subarea-links" data-seo-subarea>エリア深掘り記事: {anchors}</p>'
        if 'data-seo-subarea' not in orig:
            if '<p class="hub-links">' in orig:
                upd = orig.replace('<p class="hub-links">', block + "\n" + '<p class="hub-links">', 1)
            else:
                upd = orig.replace("</main>", block + "\n</main>", 1)
            write_if_changed(ap, upd, orig)

    # ==========================================================================
    # 3. P0-3(a): 非正規（canonical統合済み）URLへの内部リンクを正規URLへ一括付替
    # ==========================================================================
    # 非自己canonicalページのマップを構築
    non_self_to_canon_rel: dict[str, str] = {}
    for p in iter_site_html_files():
        rel = str(p.relative_to(ROOT))
        if p.name == "TEMPLATE-hotel.html":
            continue
        t = p.read_text(encoding="utf-8")
        cm = re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)["\']', t, re.I)
        if not cm:
            continue
        c_url = cm.group(1).strip()
        exp_url = "https://saunaoyado.com/" if rel == "index.html" else (
            "https://saunaoyado.com/" + rel[:-len("index.html")] if rel.endswith("/index.html") else "https://saunaoyado.com/" + rel
        )
        if c_url != exp_url and c_url.startswith("https://saunaoyado.com/"):
            target_rel = c_url[len("https://saunaoyado.com/"):]
            if target_rel == "":
                target_rel = "index.html"
            elif target_rel.endswith("/"):
                target_rel += "index.html"
            non_self_to_canon_rel[rel] = target_rel

    for p in iter_site_html_files():
        rel = str(p.relative_to(ROOT))
        if rel in non_self_to_canon_rel or p.name == "TEMPLATE-hotel.html":
            continue
        orig = p.read_text(encoding="utf-8")
        base_dir = str(Path(rel).parent)
        if base_dir == ".":
            base_dir = ""

        def _fix_href(m: re.Match) -> str:
            pre, href_val, post = m.group(1), m.group(2), m.group(3)
            if href_val.startswith(("http://", "https://", "mailto:", "tel:", "//", "#", "{{")):
                return m.group(0)
            path_part, sep, frag = href_val.partition("#")
            path_only, qsep, qpart = path_part.partition("?")
            if not path_only:
                return m.group(0)
            resolved = posixpath.normpath(posixpath.join(base_dir, path_only))
            if resolved in non_self_to_canon_rel:
                canon_tgt = non_self_to_canon_rel[resolved]
                new_rel = posixpath.relpath(canon_tgt, base_dir or ".")
                rebuilt = new_rel + (qsep + qpart if qsep else "") + (sep + frag if sep else "")
                return f"{pre}{rebuilt}{post}"
            return m.group(0)

        upd = re.sub(r'(\bhref=["\'])([^"\']+)(["\'])', _fix_href, orig)
        write_if_changed(p, upd, orig)

    # ==========================================================================
    # 4. P0-3(b): 自己canonical記事のパンくず（JSON-LD & 可視 .crumb）正規化
    # ==========================================================================
    for ap in sorted((ROOT / "articles").glob("*.html")):
        if ap.name == "index.html":
            continue
        rel = f"articles/{ap.name}"
        if rel in non_self_to_canon_rel:
            continue
        orig = ap.read_text(encoding="utf-8")
        upd = orig

        # JSON-LD BreadcrumbList の position 2 を /articles/ へ正規化
        def _fix_bc_ld(m: re.Match) -> str:
            raw = m.group(1).strip()
            try:
                ld = json.loads(raw)
            except Exception:
                return m.group(0)
            if isinstance(ld, dict) and ld.get("@type") == "BreadcrumbList":
                elems = ld.get("itemListElement") or []
                for el in elems:
                    if isinstance(el, dict) and el.get("position") == 2:
                        if el.get("item") in ("https://saunaoyado.com/#read", "https://saunaoyado.com/index.html#read"):
                            el["name"] = "特集・読みもの一覧"
                            el["item"] = "https://saunaoyado.com/articles/"
                return f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
            return m.group(0)

        upd = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _fix_bc_ld, upd, flags=re.S)

        # 可視パンくず (.crumb) に <a href="index.html">特集・読みもの</a> が無ければ3階層化
        h1m = re.search(r"<h1[^>]*>(.*?)</h1>", upd, re.S)
        h1_plain = html_lib.unescape(re.sub(r"<[^>]+>", "", h1m.group(1))).strip() if h1m else ap.stem
        h1_short = re.split(r"\s*(?:—|——|｜|\|)\s*", h1_plain)[0].strip()
        if h1_short.count("（") != h1_short.count("）"):
            h1_short = h1_plain
        esc_h1 = html_lib.escape(h1_short, quote=True)
        new_crumb = (
            f'<nav class="crumb" aria-label="パンくず">'
            f'<a href="../index.html">トップ</a><span class="sep">›</span>'
            f'<a href="index.html">特集・読みもの</a><span class="sep">›</span>'
            f'<span class="current">{esc_h1}</span></nav>'
        )
        cm_nav = re.search(r'<nav class="crumb"[^>]*>.*?</nav>', upd, re.S)
        if cm_nav and 'href="index.html"' not in cm_nav.group(0) and 'href="../articles/"' not in cm_nav.group(0):
            upd = upd[:cm_nav.start()] + new_crumb + upd[cm_nav.end():]

        write_if_changed(ap, upd, orig)

    # ==========================================================================
    # 5. P0-3(d): index.html の WebSite JSON-LD 強化 & search/index.html 強化
    # ==========================================================================
    idx_p = ROOT / "index.html"
    idx_orig = idx_p.read_text(encoding="utf-8")
    idx_upd = idx_orig.replace(
        '{"@context": "https://schema.org", "@type": "WebSite", "name": "サウなお宿", "url": "https://saunaoyado.com/", "description": "客室サウナ・プライベートサウナ付きの宿だけを集めた図鑑。"}',
        '{"@context": "https://schema.org", "@type": "WebSite", "name": "サウなお宿", "alternateName": "サウなお宿 — サウナ付き客室の図鑑", "url": "https://saunaoyado.com/", "inLanguage": "ja", "description": "泊まる客室そのものにサウナが付いている「サウナ付き客室」のホテル・旅館と、一棟貸し・館内貸切のプライベートサウナのある宿265軒を、対象客室・ロウリュ可否・水風呂の形まで公式情報の確認ベースで比較できる図鑑。"}',
    )
    write_if_changed(idx_p, idx_upd, idx_orig)

    srch_p = ROOT / "search" / "index.html"
    srch_orig = srch_p.read_text(encoding="utf-8")
    srch_upd = set_title_and_og(
        srch_orig,
        "サウナ付き客室・プライベートサウナ宿を条件で探す｜水風呂・ロウリュ・予算で比較｜サウなお宿",
    )
    srch_upd = srch_upd.replace(
        'property="og:description" content="サウナ付き客室とプライベートサウナのある宿265軒を条件で絞り込めます。"',
        'property="og:description" content="サウナ付き客室とプライベートサウナのある宿265軒を、人数・予算・地域・サウナの種類で絞り込める検索ページ。公式情報の確認ベースで掲載しています。"',
    )
    bc_search = (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},'
        '{"@type":"ListItem","position":2,"name":"条件で探す","item":"https://saunaoyado.com/search/"}'
        ']}</script>'
    )
    if '"BreadcrumbList"' not in srch_upd:
        srch_upd = srch_upd.replace("</head>", bc_search + "</head>", 1)
    write_if_changed(srch_p, srch_upd, srch_orig)

    # ==========================================================================
    # 6. P0-4(a)(b): hotel/*.html の title 60字超5件 & description 過不足23件
    # ==========================================================================
    HOTEL_TITLE_FIXES = {
        "canalis-baycourt": "CANALIS Baycourt（大阪・南港）｜全16室サウナ・水風呂付き客室｜サウなお宿",
        "good-nature-kyoto": "GOOD NATURE HOTEL KYOTO（京都・四条河原町）｜テラス付きサウナ客室｜サウなお宿",
        "higenos-gujo": "一棟貸し sauna & villa Higenos（岐阜・郡上）｜天然水風呂とサウナ｜サウなお宿",
        "sanrriott-south-villa": "Universal front villa Sanrriott（大阪・桜島）｜一棟貸切サウナ｜サウなお宿",
        "taniike-so": "TANIIKE SO -谷池荘-（兵庫・南あわじ）｜プール＆サウナ付き一棟貸しヴィラ｜サウなお宿",
    }
    for slug, new_t in HOTEL_TITLE_FIXES.items():
        hp = ROOT / "hotel" / f"{slug}.html"
        if hp.exists():
            orig = hp.read_text(encoding="utf-8")
            write_if_changed(hp, set_title_and_og(orig, new_t), orig)

    HOTEL_DESC_FIXES = {
        "9hotel-tenjin": "福岡県福岡市・天神／中洲の9HOTEL TENJIN。温度調整できる客室サウナ付きのデラックスツイン・デラックスクイーンと、1階の予約制プライベートサウナを公式サイト確認ベースで掲載しています。",
        "androoms-naha": "沖縄県那覇市のホテル・アンドルームス那覇ポート。最上階1室限定の「サウナ付プレミアツイン」にあるHARVIA製ストーブ（約80℃・セルフロウリュ可）と水温16.5℃のチラー冷水設備を公式確認ベースで掲載。",
        "annex-umine": "大分県別府市・鉄輪温泉の別館うみね。全23棟の完全独立型ヴィラすべてに低温サウナ（最高70℃前後・ロウリュ可）、専用水風呂、ウッドデッキ・プライベートガーデンが備わる仕様を公式情報で確認して掲載。",
        "arima-nebi": "兵庫県神戸市・有馬温泉の有馬温泉 nebi。全6室すべてに金泉露天風呂とプライベートサウナを備え、内湯に冷水を張って水風呂として使えるスモールラグジュアリー宿の仕様を公式サイト確認ベースで掲載。",
        "asunowa-fukui": "福井県福井市の足羽川リトアート asunowa。建物の最上階を貸し切る「Sauna Suite」（216㎡）の浴室内に設けられたプライベートサウナの仕様と、対象客室選びの注意点を公式確認ベースで掲載。",
        "dansetsu-sapporo": "北海道札幌市の暖雪 札幌。セルフロウリュ可のフィンランド式客室サウナを備える「サウナ付きスイート」（2室・チラー付き水風呂あり）と「サウナ付きプレミアツイン」（12室）の計14室を公式確認ベースで掲載。",
        "hakkei-yubara": "岡山県真庭市・湯原温泉の湯原温泉 八景。客室内ではなく館内施設として完全予約制で利用できる貸切個室サウナ「風の湯」の仕様と、予約前に確認したいポイントを公式サイト確認ベースで掲載しています。",
        "kanohotel-soga": "千葉県千葉市・蘇我のかのほてる＆CABIN 千葉蘇我。全室オーシャンビューで水風呂を完備したサウナ付宿泊客室（15室）と、セルフロウリュ可・水風呂15〜17℃の時間貸しサウナ（6室）を公式確認ベースで掲載。",
        "kirinosato": "鹿児島県・霧島温泉郷の霧島雲海の森 銘水の宿 霧の里。特別室「天降川」「霧島川」に備わるメトス社ジール採用の客室サウナ、地下200mの天然水を使う飲める天然水風呂、源泉かけ流し露天風呂を公式確認ベースで掲載。",
        "kuriya-suizan": "北海道札幌市南区・定山渓温泉の料理宿「厨翠山」。第一寶亭留グループの一軒で、122㎡の広さを持つ「檜内風呂＆サウナ付特別客室」（定員最大6名）の対象客室条件と確認状況を公式サイトベースで掲載。",
        "kusatsu-now": "群馬県・草津温泉の草津ナウリゾートホテル。標高1,200mの専用バルコニーにバレルサウナ・水風呂・外気浴スペースと露天風呂を備える対象客室（3タイプ・計4室）の仕様を公式サイト確認ベースで掲載。",
        "maikovilla-kobe": "兵庫県神戸市・舞子のシーサイドホテル舞子ビラ神戸。新館SPAタワーのプライベートサウナ設置客室に備わるHARVIA社製ストーブ（セルフロウリュ可）、チラー付き水風呂、サウナポンチョ備品を公式発表ベースで掲載。",
        "moana-coast": "徳島県鳴門市のリゾートホテル モアナコースト。モアナ棟8室・ヴィラ棟8室の全16室にセルフロウリュ可のプライベートサウナを備え、ヴィラ棟リトリートルームには水風呂も付く仕様を公式確認ベースで掲載。",
        "new-akan-hotel": "北海道釧路市・阿寒湖温泉のニュー阿寒ホテル。シャングリラ館「貴賓室」（定員2〜6名）に備わる完全個室のプライベートサウナと、ホテルオリジナルアロマ水でのセルフロウリュ仕様を公式確認ベースで掲載。",
        "otanisanso": "山口県長門市・長門湯本温泉の大谷山荘。2室限定の「大谷山荘スイート」に備わるセルフロウリュ対応サウナ・水風呂・専用テラスと源泉かけ流し露天風呂の仕様を公式サイト確認ベースで掲載しています。",
        "oyu-kaike": "鳥取県米子市・皆生温泉のおーゆホテル。客室内ではなく完全貸切で利用できるプライベートサウナ付き貸切風呂（智頭杉・レッドシリカ使用、セルフロウリュ可、かけ流し水風呂・外気浴あり）を公式確認ベースで掲載。",
        "sengokuhara-cocon": "神奈川県箱根町・仙石原の仙石原古今。全5室のオールスイートすべてにセルフロウリュ可のプライベートサウナと温度調整できる水風呂を標準装備した客室仕様と公式料金目安を公式サイト確認ベースで掲載。",
        "soratomori": "愛媛県松山市・東道後温泉郷の東道後のそらともり。水風呂・外気浴チェア・アロマ水付きのサウナスイート「ARCH」「MERI」と、メトス監修でセルフロウリュ可のスーペリアサウナ（2室）の違いを公式確認ベースで掲載。",
        "sunset-spa-aji": "香川県高松市庵治町の1日1組限定一棟貸しヴィラ「Sunset SPA Resort AJI by SETO CLAS」。2026年2月開業、屋外プライベートサウナ（適温80〜100℃・水着着用）と水深約1mのL字型プール、定員6名の仕様をホスト公式情報で確認。",
        "the-hive-tateyama": "富山県・立山の「土の中の貸切サウナホテル」The Hive。1組1棟の一棟貸しスタイルで滞在できる貸切サウナの公式確認情報と、予約前に確かめておきたい水風呂・ロウリュの確認状況を掲載しています。",
        "y-hotel-hiroshima": "広島県広島市のY-HOTEL。対象客室「Room.51」「Room.54」に宿泊すると無料で利用できる客室プライベートサウナの公式確認情報と、予約時の部屋タイプ指定の注意点を掲載しています。",
        "yuluumu-mito": "茨城県水戸市のSPA＆ごはん ゆるうむ（宿泊棟）。温浴施設に併設された全3棟の「サウナ付きコテージ」でプライベートサウナに入れる宿泊仕様と、対象棟の選び方を公式サイト確認ベースで掲載しています。",
        "yumotoso-kurokawa": "熊本県阿蘇郡・黒川温泉の旅館 湯本荘。2室限定のサウナ付き特別室「かえで」「さくら」に備わる選べるフレグランス付きセルフロウリュサウナ、専用水風呂、外気浴スペースの仕様を公式確認ベースで掲載。",
    }
    for slug, new_d in HOTEL_DESC_FIXES.items():
        assert 75 <= len(new_d) <= 155, f"{slug} desc len={len(new_d)}"
        assert new_d.count("（") == new_d.count("）"), f"{slug} paren mismatch"
        hp = ROOT / "hotel" / f"{slug}.html"
        if hp.exists():
            orig = hp.read_text(encoding="utf-8")
            write_if_changed(hp, set_desc_and_og(orig, new_d, sync_lodging_ld=True), orig)

    # ==========================================================================
    # 7. P0-4(c): 自己canonical記事の 160字超 description 15件を120〜155字へ適正化
    # ==========================================================================
    ARTICLE_DESC_FIXES = {
        "aji-sauna-villas.html": "香川県高松市庵治町のサウナ付き一棟貸しヴィラ2軒、Sunset SPA Resort AJI（L字プール）とNAGISATO VILLA CLOVER（犬同伴可）を、冷まし方と定員の違いで公式確認ベースで比較します。",
        "four-person-sauna-rooms.html": "対象客室の定員が最大4名と公式確認できたサウナ付きの宿19軒を、都市ホテル6軒・温泉地7軒・一棟貸しヴィラ6軒に分けて紹介。110℃の埼玉、湖水浴の洞爺湖、天然水風呂の郡上まで設備差を比較します。",
        "hanroten-sauna-rooms.html": "対象客室に半露天風呂があることを公式確認できたサウナ付きの宿7軒を紹介。熱海・由布院・奈良・鳴門・淡路・伊豆高原・かみのやままで、半露天風呂とサウナ・水風呂の組み合わせの違いで選びやすく整理しました。",
        "highland-sauna-rooms.html": "高原の立地で外気浴や滞在を楽しめるサウナ付きの宿11軒を紹介。標高1,000m超のみなかみ宝台樹・上田温泉のEarthboat、氷入り水風呂の妙高SOBOKU、蒜山・伊豆高原・軽井沢まで公式確認ベースで比較。",
        "infinity-chair-sauna-rooms.html": "外気浴にインフィニティチェアがあると公式確認できたサウナ付きの宿12軒を紹介。チラー水風呂12℃の仙台、90℃客室サウナの熱海、川水風呂の郡上、Earthboatの9拠点と、リクライニングチェア確認宿3軒を比較。",
        "itoshima-sauna-rooms.html": "福岡県糸島市で棟専用サウナを公式確認できた一棟貸し・ヴィラ4軒を比較。チラー付き水風呂のCOCO VILLA糸島、テラスバレルのCODE ROOMS、100℃超とアイスバスの愛犬ヴィラ、屋上サウナのStar-Sevenを紹介。",
        "jozankei-sauna-rooms.html": "札幌・定山渓温泉で客室サウナを公式確認できた宿5軒を比較。地上45m展望サウナと水風呂15〜20℃のミリオーネ、122㎡特別客室の厨翠山、翠山亭倶楽部、翠山亭、翠巌 本館の対象客室と設備差を整理しました。",
        "miyakojima-sauna-rooms.html": "沖縄・宮古島で客室・棟のサウナを公式確認できた宿3軒を比較。薪バレルと天然湧き水水風呂のTHE PANALI、全12室バレルのZUMI TERRACE、屋上ドライと浴室スチームのPaniPaniを水風呂の違いで紹介します。",
        "nara-city-sauna-rooms.html": "奈良市内で客室・棟のサウナを公式確認できた宿3軒を比較。JR奈良駅徒歩5分でセルフロウリュと水風呂があるHOTEL MAI SAKURA MIYABI.、壺型水風呂の一棟貸しえにし奈良三条、町家の今昔荘 奈良を紹介します。",
        "nasu-sauna-rooms.html": "栃木県・那須で客室・棟のサウナを公式確認できた宿3軒を比較。全19棟が薪ストーブのフィンランド式サウナを備えるEarthboat Nasu、八溝杉「サ房」と地下水13〜15℃の那須別邸 回、ヴィラ5棟の那須ユートピアを紹介。",
        "opened-2026-sauna-rooms.html": "2026年に新規開業したサウナ付きの宿21軒を、一棟貸し・ヴィラ13軒とホテル8軒に分けて紹介。池袋hisoca、神戸BASE LAYER、韮崎ohm、河口湖 郷-GO-に加え、2026年に新客室が誕生した3軒も整理しました。",
        "steam-sauna-rooms.html": "客室でスチームサウナに入れる宿6軒を公式確認ベースで紹介。城崎温泉・三木屋の特別室、The Okura Tokyoヘリテージウイングの全室スチーム、金沢・つる幸の離れ、宮古島PaniPaniのドライ併用まで比較します。",
        "swimsuit-sauna-rooms.html": "対象のサウナで水着着用が公式案内されている宿7軒を紹介。無料レンタルありの奈良・山添村、淡路の1日1組ヴィラ、鳴門のテントサウナ、持参前提の高知・南国など、レンタル有無と対象範囲まで整理しました。",
        "three-person-sauna-rooms.html": "対象客室の定員が最大3名と公式確認できたサウナ付きの宿17軒を、街のホテル6軒・温泉地とリゾート7軒・一棟貸し4軒に分けて紹介。那覇・霧島・小豆島や定員3名のEarthboat各拠点まで設備差を比較します。",
        "top-floor-sauna-rooms.html": "サウナ付き客室が建物の最上階・ペントハウスにある宿9軒を紹介。地上45mから渓谷を望む定山渓ミリオーネ、最上階1室限定の那覇・札幌アンドルームス、216㎡貸切の福井asunowa、御殿場・天草まで公式確認ベースで比較。",
    }
    for fname, new_d in ARTICLE_DESC_FIXES.items():
        assert 95 <= len(new_d) <= 155, f"{fname} desc len={len(new_d)}"
        assert new_d.count("（") == new_d.count("）"), f"{fname} paren mismatch"
        ap = ROOT / "articles" / fname
        if ap.exists():
            orig = ap.read_text(encoding="utf-8")
            write_if_changed(ap, set_desc_and_og(orig, new_d), orig)

    # ==========================================================================
    # 8. P0-4(d): about.html & standards.html の E-E-A-T メタデータ・JSON-LD・og:url 修正
    # ==========================================================================
    about_p = ROOT / "about.html"
    if about_p.exists():
        orig = about_p.read_text(encoding="utf-8")
        upd = set_title_and_og(orig, "運営者情報・編集方針｜公式情報で確かめるサウナ付き客室の図鑑｜サウなお宿")
        upd = set_desc_and_og(
            upd,
            "サウナ付き客室とプライベートサウナ宿の専門図鑑「サウなお宿」の運営者情報と編集方針。公式サイト等の一次情報による対象客室・水風呂・ロウリュの確認方法と分類基準を公開しています。",
        )
        about_ld = (
            '<script type="application/ld+json">'
            '{"@context":"https://schema.org","@type":"AboutPage","name":"運営者情報・編集方針｜サウなお宿",'
            '"url":"https://saunaoyado.com/about.html",'
            '"about":{"@type":"Organization","name":"サウなお宿 編集部","url":"https://saunaoyado.com/"}}'
            '</script>'
        )
        if '"AboutPage"' not in upd:
            upd = upd.replace("</head>", about_ld + "</head>", 1)
        write_if_changed(about_p, upd, orig)

    std_p = ROOT / "standards.html"
    if std_p.exists():
        orig = std_p.read_text(encoding="utf-8")
        upd = set_title_and_og(orig, "掲載基準と公式情報の確認方法｜対象客室・水風呂・料金の検証ルール｜サウなお宿")
        upd = set_desc_and_og(
            upd,
            "サウなお宿の掲載基準と一次情報の確認プロセス。大浴場のみの宿を除外する基準、対象客室名・室数・ロウリュ可否・水風呂・公式確認日の記載ルール、未確認項目の開示方針を説明します。",
        )
        upd = upd.replace(
            '<meta property="og:url" content="https://saunaoyado.com/about.html">',
            '<meta property="og:url" content="https://saunaoyado.com/standards.html">',
        )
        std_ld = (
            '<script type="application/ld+json">'
            '{"@context":"https://schema.org","@type":"WebPage","name":"掲載基準と公式情報の確認方法｜サウなお宿",'
            '"url":"https://saunaoyado.com/standards.html",'
            '"publisher":{"@type":"Organization","name":"サウなお宿 編集部","url":"https://saunaoyado.com/"}}'
            '</script>'
        )
        if '"@type":"WebPage"' not in upd and '"@type": "WebPage"' not in upd:
            upd = upd.replace("</head>", std_ld + "</head>", 1)
        write_if_changed(std_p, upd, orig)

    verify_affiliates(snap)
    print(f"apply-seo-agy-20261208-p0a: updated {len(changed_files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
