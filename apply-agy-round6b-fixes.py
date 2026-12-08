#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-round6b-fixes.py — サウなお宿 Round 6b 修正パッチスクリプト（冪等）

実装内容:
  1. トップ index.html の #read セクション軽量化と生成元の修正
     - #read 内の area/ への重複カードを除外（エリア導線は既存の #areas が担う）。
     - 各カテゴリ（特集／エリア深掘り／選び方・入り方ガイド）の代表カードを先頭6枚までに絞り、
       カテゴリ末尾に「すべての記事を見る →」（href="articles/"）リンクを配置。
     - トップの他セクション（ヒーロー、検索、エリア一覧、施設一覧等）は1バイトも変更しない。
     - 生成元 patch-fable2-20261208.py / generate_site_data.py を #read の表示前提（area/ 除外・
       先頭6枚・実表示件数計算・末尾 /articles/ 導線）に合わせて更新。

  2. area/ 配下ページのヘッダー・フッター標準化と生成元の修正
     - hotel/ の現行ページ1件（hotel/9hotel-tenjin.html）から標準ヘッダー（SVGロゴ含む）・
       標準フッター（assets/mark.svg 含む3カラム構成）を機械抽出し、area/ 配下各ページの
       階層深さ（area/*.html は ../、area/<地方>/*.html は ../../）に合わせて相対パスを調整して置換。
     - ページ本文（<main>〜</main>）および既存リンク先は一切変更しない。
     - 安全に置換できない構造のページがあれば無理に触らず対象外として記録・報告する。
     - 生成元 generate_site_data.py の gen_pref_pages() にも同じ標準ヘッダー・標準フッターを反映。

制約遵守:
  - 冪等（何度実行しても同一結果になる）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」と既存アフィリエイトリンクの href は変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 新しい事実・URL を創作しない
"""
from __future__ import annotations

import json
from pathlib import Path
import py_compile
import re
import sys

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"
MAX_CARDS_PER_CAT = 6
READ_MORE_HTML = '<p class="read-cat-more"><a href="articles/">すべての記事を見る →</a></p>'
CATEGORY_ORDER = ["特集", "エリア深掘り", "選び方・入り方ガイド"]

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


def iter_site_html_files() -> list[Path]:
    out: list[Path] = []
    for p in sorted(ROOT.rglob("*.html")):
        rel_parts = p.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in rel_parts):
            continue
        out.append(p)
    return out


def extract_affiliate_hrefs(html_text: str) -> list[str]:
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


def verify_constraints(
    before_aff: dict[Path, tuple[list[str], list[str], int]],
    index_prefix_before: str,
    index_suffix_before: str,
) -> None:
    for p, (aff_b, vc_b, a8_b) in before_aff.items():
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
        raise AssertionError(f"キーフレーズ「{KEYPHRASE}」が欠落しています")

    rs = index_html.find('<h2 id="read">')
    re_ = index_html.find('<section class="closing', rs + 10) if rs != -1 else -1
    if rs == -1 or re_ == -1:
        raise AssertionError("index.html の #read セクション境界が見つかりません")
    if index_html[:rs] != index_prefix_before:
        raise AssertionError("index.html の #read より前のセクションに変更が混入しています")
    if index_html[re_:] != index_suffix_before:
        raise AssertionError("index.html の #read より後のセクションに変更が混入しています")


# ==============================================================================
# Task 1: トップ index.html #read 軽量化 + CSS + 生成元修正
# ==============================================================================
def extract_balanced_cards(segment: str) -> list[str]:
    """<div class="card...">...</div> をネスト深さバランスで正確に抽出する。"""
    cards: list[str] = []
    i = segment.find('<div class="card')
    while i != -1:
        depth = 0
        j = i
        n = len(segment)
        while j < n:
            if segment.startswith("<div", j) and (j + 4 < n and segment[j + 4] in (" ", ">", "\t", "\n")):
                depth += 1
            elif segment.startswith("</div>", j):
                depth -= 1
                if depth == 0:
                    j += 6
                    break
            j += 1
        cards.append(segment[i:j])
        i = segment.find('<div class="card', j)
    return cards


def is_area_card(card_html: str) -> bool:
    """カードの主要リンク先が area/ を指しているか判定する。"""
    m = re.search(r'<h3>\s*<a\b[^>]*\bhref=["\']([^"\']+)["\']', card_html, re.I)
    if not m:
        m = re.search(r'\bhref=["\']([^"\']+)["\']', card_html, re.I)
    if not m:
        return False
    href = m.group(1).strip()
    while href.startswith("./"):
        href = href[2:]
    href = href.lstrip("/")
    return href.startswith("area/")


def classify_card_fallback(card_html: str) -> str:
    tm = re.search(r"<h3><a[^>]*>([^<]+)", card_html)
    title = tm.group(1) if tm else ""
    if any(k in title for k in ("ガイド", "選び方", "入り方・ととのい方", "確認したい")):
        return "選び方・入り方ガイド"
    pm = re.search(r"<p>([^<]{0,12})", card_html)
    lead = pm.group(1) if pm else ""
    if "エリア深掘り" in lead:
        return "エリア深掘り"
    return "特集"


def apply_task1_index_read() -> dict[str, object]:
    index_path = ROOT / "index.html"
    t = index_path.read_text(encoding="utf-8")
    rs = t.find('<h2 id="read">')
    re_ = t.find('<section class="closing', rs + 10) if rs != -1 else -1
    if rs == -1 or re_ == -1:
        raise RuntimeError("index.html に #read セクションまたは .closing セクションが見つかりません")

    seg = t[rs:re_]
    links_before = len(re.findall(r"<a\b", seg, re.I))
    bytes_before = len(t.encode("utf-8"))

    first_cat = seg.find('<h3 class="read-cat">')
    first_card = seg.find('<div class="card')
    cut_pos = min(x for x in (first_cat, first_card) if x != -1)
    head = seg[:cut_pos].rstrip()

    groups: dict[str, list[str]] = {c: [] for c in CATEGORY_ORDER}
    if first_cat != -1:
        chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', seg[first_cat:])
        for ci in range(1, len(chunks), 2):
            h_txt = chunks[ci]
            b_txt = chunks[ci + 1] if ci + 1 < len(chunks) else ""
            cm = re.search(r'<h3 class="read-cat">\s*([^<（]+)', h_txt)
            cat_name = cm.group(1).strip() if cm else "特集"
            if cat_name not in groups:
                groups[cat_name] = []
            groups[cat_name].extend(extract_balanced_cards(b_txt))
    else:
        for card in extract_balanced_cards(seg):
            groups[classify_card_fallback(card)].append(card)

    cat_stats: dict[str, dict[str, int]] = {}
    out_lines: list[str] = [head, ""]
    removed_area_total = 0

    for cat_name in CATEGORY_ORDER:
        raw_cards = groups.get(cat_name, [])
        area_cards = [c for c in raw_cards if is_area_card(c)]
        article_cards = [c for c in raw_cards if not is_area_card(c)]
        kept_cards = article_cards[:MAX_CARDS_PER_CAT]
        removed_area_total += len(area_cards)
        cat_stats[cat_name] = {
            "before_total": len(raw_cards),
            "removed_area": len(area_cards),
            "articles_available": len(article_cards),
            "after_kept": len(kept_cards),
        }
        if kept_cards:
            out_lines.append(f'<h3 class="read-cat">{cat_name}（{len(kept_cards)}本）</h3>')
            out_lines.extend(kept_cards)
            out_lines.append(READ_MORE_HTML)
            out_lines.append("")

    new_seg = "\n".join(out_lines).rstrip() + "\n"
    new_t = t[:rs] + new_seg + t[re_:]
    changed = new_t != t
    if changed:
        index_path.write_text(new_t, encoding="utf-8")

    links_after = len(re.findall(r"<a\b", new_seg, re.I))
    bytes_after = len(new_t.encode("utf-8"))

    # style.css に .read-cat-more スタイルを冪等追加
    css_path = ROOT / "style.css"
    css = css_path.read_text(encoding="utf-8")
    css_block = (
        "/* agy-round6b-fixes:start */\n"
        ".read-cat-more {\n"
        "  margin: 10px 0 24px;\n"
        "  text-align: right;\n"
        "}\n"
        ".read-cat-more a {\n"
        "  display: inline-flex;\n"
        "  align-items: center;\n"
        "  min-height: 44px;\n"
        "  padding: 6px 14px;\n"
        "  font-size: 14.5px;\n"
        "  font-weight: 700;\n"
        "  color: var(--accent-deep);\n"
        "  text-decoration: none;\n"
        "  border: 1px solid var(--line);\n"
        "  border-radius: 999px;\n"
        "  background: var(--surface);\n"
        "}\n"
        ".read-cat-more a:hover,\n"
        ".read-cat-more a:focus-visible {\n"
        "  background: var(--accent-soft);\n"
        "  border-color: var(--accent);\n"
        "  color: var(--accent-deep);\n"
        "}\n"
        "/* agy-round6b-fixes:end */"
    )
    if "/* agy-round6b-fixes:start */" in css:
        new_css = re.sub(
            r"/\* agy-round6b-fixes:start \*/.*?/\* agy-round6b-fixes:end \*/",
            css_block,
            css,
            flags=re.S,
        )
    else:
        new_css = css.rstrip() + "\n\n" + css_block + "\n"
    css_changed = new_css != css
    if css_changed:
        css_path.write_text(new_css, encoding="utf-8")

    # patch-fable2-20261208.py の #read 生成ロジックを6枚制限・area/除外・末尾 /articles/ 導線付きへ冪等更新
    fable2_path = ROOT / "patch-fable2-20261208.py"
    f2_changed = False
    if fable2_path.exists():
        f2 = fable2_path.read_text(encoding="utf-8")
        new_f2_read_block = """# ---------- F-P2-1: categorize top reading section (round6b: area/除外・代表6枚・/articles/導線) ----------
t = rp('index.html')
if '<h2 id="read">' in t:
    start = t.find('<h2 id="read">'); end = t.find('<section class="closing', start + 10)
    seg = t[start:end]
    # split cards by balancing divs
    cards, i = [], seg.find('<div class="card')
    _fc = seg.find('<h3 class="read-cat">')
    head = seg[:min(i, _fc) if _fc != -1 else i].rstrip()
    if '<h3 class="read-cat">' in seg:
        _chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', seg[_fc:])
        order = ['特集', 'エリア深掘り', '選び方・入り方ガイド']
        groups = {c: [] for c in order}
        for _ci in range(1, len(_chunks), 2):
            _cm = re.search(r'<h3 class="read-cat">\\s*([^<（]+)', _chunks[_ci])
            _cname = _cm.group(1).strip() if _cm else '特集'
            _b = _chunks[_ci + 1] if _ci + 1 < len(_chunks) else ''
            _bi = _b.find('<div class="card')
            while _bi != -1:
                _d, _bj = 0, _bi
                while _bj < len(_b):
                    if _b.startswith('<div', _bj): _d += 1
                    elif _b.startswith('</div>', _bj):
                        _d -= 1
                        if _d == 0: _bj += 6; break
                    _bj += 1
                groups.setdefault(_cname, []).append(_b[_bi:_bj]); _bi = _b.find('<div class="card', _bj)
    else:
        while i != -1:
            depth, j = 0, i
            while j < len(seg):
                if seg.startswith('<div', j): depth += 1
                elif seg.startswith('</div>', j):
                    depth -= 1
                    if depth == 0: j += 6; break
                j += 1
            cards.append(seg[i:j]); i = seg.find('<div class="card', j)
        def cat(card):
            title = re.search(r'<h3><a[^>]*>([^<]+)', card)
            title = title.group(1) if title else ''
            if any(k in title for k in ['ガイド', '選び方', '入り方・ととのい方', '確認したい']):
                return '選び方・入り方ガイド'
            p = re.search(r'<p>([^<]{0,12})', card)
            lead = p.group(1) if p else ''
            if 'エリア深掘り' in lead: return 'エリア深掘り'
            return '特集'
        order = ['特集', 'エリア深掘り', '選び方・入り方ガイド']
        groups = {c: [x for x in cards if cat(x) == c] for c in order}
    def _is_area(card_html):
        _m = re.search(r'href=["\\']([^"\\']+)["\\']', card_html)
        _h = (_m.group(1).lstrip('./').lstrip('/') if _m else '')
        return _h.startswith('area/')
    out = [head]
    kept_counts = {}
    for c in order:
        kept = [x for x in groups.get(c, []) if not _is_area(x)][:6]
        kept_counts[c] = len(kept)
        if kept:
            out.append(f'<h3 class="read-cat">{c}（{len(kept)}本）</h3>')
            out.extend(kept)
            out.append('<p class="read-cat-more"><a href="articles/">すべての記事を見る →</a></p>')
    t = t[:start] + '\\n'.join(out) + '\\n' + t[end:]
    wp('index.html', t)
    print('read cards categorized (max 6, no area/):', kept_counts)
"""
        new_f2, n_sub = re.subn(
            r"# ---------- F-P2-1: categorize top reading section.*?# ---------- F-P3-2: howto taxonomy ----------",
            lambda _m: new_f2_read_block + "\n# ---------- F-P3-2: howto taxonomy ----------",
            f2,
            count=1,
            flags=re.S,
        )
        if n_sub == 1 and new_f2 != f2:
            fable2_path.write_text(new_f2, encoding="utf-8")
            f2_changed = True
        py_compile.compile(str(fable2_path), doraise=True)

    return {
        "index_changed": changed,
        "css_changed": css_changed,
        "patch_fable2_changed": f2_changed,
        "links_before": links_before,
        "links_after": links_after,
        "removed_area_cards": removed_area_total,
        "bytes_before": bytes_before,
        "bytes_after": bytes_after,
        "categories": cat_stats,
    }


# ==============================================================================
# Task 2: area/ 配下ページのヘッダー・フッター標準化 + generate_site_data.py 修正
# ==============================================================================
def load_standard_header_footer_from_hotel() -> tuple[str, str, str]:
    """hotel/ の現行ページ1件から標準 <header class="site"> と <footer class="site"> を取得する。"""
    hotel_files = sorted((ROOT / "hotel").glob("*.html"))
    if not hotel_files:
        raise RuntimeError("hotel/*.html が見つかりません")
    sample_path = hotel_files[0]
    sample_text = sample_path.read_text(encoding="utf-8")

    hm = re.search(r'<header class="site">.*?</header>', sample_text, re.S)
    fm = re.search(r'<footer class="site">.*?</footer>', sample_text, re.S)
    if not hm or not fm:
        raise RuntimeError(f"{sample_path.relative_to(ROOT)} から標準ヘッダー/フッターを抽出できません")

    std_header = hm.group(0)
    std_footer = fm.group(0)

    if "<svg" not in std_header and "mark.svg" not in std_header:
        raise RuntimeError(f"{sample_path.relative_to(ROOT)} のヘッダーにSVGロゴが含まれていません")
    if "mark.svg" not in std_footer or "foot-grid" not in std_footer:
        raise RuntimeError(f"{sample_path.relative_to(ROOT)} のフッターに mark.svg / foot-grid が含まれていません")

    return str(sample_path.relative_to(ROOT)), std_header, std_footer


def adapt_block_for_area_page(
    block_depth1: str,
    depth: int,
    area_slug: str | None = None,
    is_region_index: bool = False,
    is_header: bool = False,
) -> str:
    """hotel/ (depth=1, '../') 基準のブロックを指定階層の相対パスとエリア現在地属性に合わせて変換する。"""
    prefix = "../" * depth
    out = block_depth1.replace('href="../', f'href="{prefix}').replace('src="../', f'src="{prefix}')
    if is_header and area_slug:
        out = out.replace('<details class="nav-areas">', '<details class="nav-areas is-current">', 1)
        aria_val = "page" if is_region_index else "true"
        target_link = f'<a href="{prefix}area/{area_slug}.html">'
        out = out.replace(target_link, f'<a href="{prefix}area/{area_slug}.html" aria-current="{aria_val}">', 1)
    return out


def count_div_balance(fragment: str) -> tuple[int, int]:
    clean = re.sub(r"<!--.*?-->", "", fragment, flags=re.S)
    clean = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", clean, flags=re.S | re.I)
    opens = len(re.findall(r"<div\b[^>]*>", clean, re.I))
    closes = len(re.findall(r"</div\s*>", clean, re.I))
    return opens, closes


def apply_task2_area_header_footer() -> dict[str, object]:
    sample_rel, std_header_d1, std_footer_d1 = load_standard_header_footer_from_hotel()

    area_files = sorted((ROOT / "area").rglob("*.html"))
    pref_updated: list[str] = []
    pref_already_ok: list[str] = []
    region_updated: list[str] = []
    region_already_ok: list[str] = []
    skipped: list[dict[str, str]] = []

    for p in area_files:
        rel = p.relative_to(ROOT)
        rel_str = rel.as_posix()
        parts = rel.parts  # ('area', 'kanto.html') or ('area', 'kanto', 'tokyo.html')
        depth = len(parts) - 1
        is_region_index = len(parts) == 2
        area_slug = p.stem if is_region_index else parts[1]

        t = p.read_text(encoding="utf-8")
        h_matches = list(re.finditer(r'<header class="site">.*?</header>', t, re.S))
        f_matches = list(re.finditer(r'<footer class="site">.*?</footer>', t, re.S))
        m_open = t.find("<main")
        m_close = t.find("</main>")

        if len(h_matches) != 1 or len(f_matches) != 1:
            skipped.append({
                "file": rel_str,
                "reason": f"header({len(h_matches)}) または footer({len(f_matches)}) が単一ではありません",
            })
            continue

        hm = h_matches[0]
        fm = f_matches[0]
        if m_open == -1 or m_close == -1 or not (hm.end() <= m_open < m_close < fm.start()):
            skipped.append({
                "file": rel_str,
                "reason": "<header> / <main> / <footer> の順序境界が標準と異なります",
            })
            continue

        old_h = hm.group(0)
        old_f = fm.group(0)
        if extract_affiliate_hrefs(old_h) or extract_affiliate_hrefs(old_f):
            skipped.append({
                "file": rel_str,
                "reason": "既存ヘッダーまたはフッター内にアフィリエイトリンクが含まれています",
            })
            continue

        h_op, h_cl = count_div_balance(old_h)
        f_op, f_cl = count_div_balance(old_f)
        if h_op != h_cl or f_op != f_cl:
            skipped.append({
                "file": rel_str,
                "reason": f"既存 header/footer の div 開閉数が不均衡です (H:{h_op}/{h_cl}, F:{f_op}/{f_cl})",
            })
            continue

        new_h = adapt_block_for_area_page(
            std_header_d1,
            depth=depth,
            area_slug=area_slug,
            is_region_index=is_region_index,
            is_header=True,
        )
        new_f = adapt_block_for_area_page(
            std_footer_d1,
            depth=depth,
            area_slug=area_slug,
            is_region_index=is_region_index,
            is_header=False,
        )

        nh_op, nh_cl = count_div_balance(new_h)
        nf_op, nf_cl = count_div_balance(new_f)
        if nh_op != nh_cl or nf_op != nf_cl:
            raise AssertionError(f"標準テンプレの div 開閉数不整合: H={nh_op}/{nh_cl}, F={nf_op}/{nf_cl}")

        # <header> と <footer> のみを機械置換し、<head>・<main>...</main>・末尾 <script> は1バイトも変更しない
        head_part = t[: hm.start()]
        middle_part = t[hm.end() : fm.start()]
        tail_part = t[fm.end() :]
        new_t = head_part + new_h + middle_part + new_f + tail_part

        # 本文不変の厳密検証
        new_m_open = new_t.find("<main")
        new_m_close = new_t.find("</main>") + len("</main>")
        if t[m_open : m_close + len("</main>")] != new_t[new_m_open:new_m_close]:
            raise AssertionError(f"{rel_str}: <main> 本文に変化が生じました")

        if new_t != t:
            p.write_text(new_t, encoding="utf-8")
            if is_region_index:
                region_updated.append(rel_str)
            else:
                pref_updated.append(rel_str)
        else:
            if is_region_index:
                region_already_ok.append(rel_str)
            else:
                pref_already_ok.append(rel_str)

    # 生成元 generate_site_data.py への反映
    gen_path = ROOT / "generate_site_data.py"
    gt = gen_path.read_text(encoding="utf-8")
    orig_gt = gt

    # hotel/ 標準ヘッダーから <svg ...>...</svg> をそのまま取得
    svg_m = re.search(r"<svg\b.*?</svg>", std_header_d1, re.S)
    if not svg_m:
        raise RuntimeError("標準ヘッダーから <svg> を抽出できません")
    logo_svg = svg_m.group(0)

    # depth=2 用標準フッター (../../)
    std_footer_d2 = adapt_block_for_area_page(std_footer_d1, depth=2, is_header=False)

    # 1) gen_pref_pages 内の文字のみロゴに SVG ロゴを反映（冪等）
    old_gen_logo = '<header class="site"><div class="bar"><a class="logo" href="../../index.html"><span class="wordmark">'
    new_gen_logo = f'<header class="site"><div class="bar"><a class="logo" href="../../index.html">{logo_svg}<span class="wordmark">'
    if old_gen_logo in gt:
        gt = gt.replace(old_gen_logo, new_gen_logo, 1)

    # 2) gen_pref_pages 内の1行簡易フッターを標準3カラムフッター（mark.svg 含む）へ置換（冪等）
    old_gen_footer = (
        '<footer class="site"><div class="foot-inner"><div class="foot-bottom">'
        '<span>サウなお宿 編集部</span><span><a href="../../about.html">運営者情報</a>｜'
        '<a href="../../privacy.html">プライバシーポリシー</a>｜'
        '<a href="../../disclosure.html">広告・PR表記について</a>｜'
        '<a href="../../contact.html">お問い合わせ</a></span></div></div></footer>'
    )
    if old_gen_footer in gt:
        gt = gt.replace(old_gen_footer, std_footer_d2, 1)

    # 3) generate_site_data.py の #read 件数同期ブロックも area/ 混入ゼロ・先頭6枚上限前提の注記と実数計算を維持
    old_read_comment = "        # agy-round5: read-cat 見出し件数を実カード数に自動同期"
    new_read_comment = "        # agy-round5/round6b: read-cat 見出し件数（代表最大6枚・area/重複除外後）を実カード数に自動同期"
    if old_read_comment in gt:
        gt = gt.replace(old_read_comment, new_read_comment, 1)

    gen_changed = gt != orig_gt
    if gen_changed:
        gen_path.write_text(gt, encoding="utf-8")
    py_compile.compile(str(gen_path), doraise=True)

    # 生成元更新後の検証: generate_site_data.py に SVG ロゴと mark.svg 標準フッターが入っていること
    gt_after = gen_path.read_text(encoding="utf-8")
    if logo_svg not in gt_after or 'src="../../assets/mark.svg"' not in gt_after or "foot-grid" not in gt_after:
        raise AssertionError("generate_site_data.py に標準ヘッダー(SVG)または標準フッター(mark.svg/foot-grid)が反映されていません")

    return {
        "template_source": sample_rel,
        "total_area_html": len(area_files),
        "pref_updated": len(pref_updated),
        "pref_already_ok": len(pref_already_ok),
        "region_updated": len(region_updated),
        "region_already_ok": len(region_already_ok),
        "skipped": skipped,
        "generate_site_data_changed": gen_changed,
    }


def main() -> int:
    before_aff = snapshot_affiliates()

    idx_before = (ROOT / "index.html").read_text(encoding="utf-8")
    rs0 = idx_before.find('<h2 id="read">')
    re0 = idx_before.find('<section class="closing', rs0 + 10) if rs0 != -1 else -1
    if rs0 == -1 or re0 == -1:
        raise RuntimeError("index.html の #read 境界が取得できません")
    idx_prefix_before = idx_before[:rs0]
    idx_suffix_before = idx_before[re0:]

    res1 = apply_task1_index_read()
    res2 = apply_task2_area_header_footer()

    verify_constraints(before_aff, idx_prefix_before, idx_suffix_before)

    report = {
        "task1_index_read": res1,
        "task2_area_header_footer": res2,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
