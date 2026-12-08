#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-round5-fixes.py — サウなお宿 Round 5 修正パッチスクリプト（冪等）

対象レビュー: gemini-review4-20261208.md
修正項目（全7件）:
  ■修正1: /search/ フィルタバーの全幅 position: static 化（769px以上の画面遮蔽解消）
          ＋ #f-sort / .filter-row / select / フィルタチップの max-width: 100% & box-sizing: border-box 徹底（375px横溢れ解消）
  ■修正2: style.css の .check { display: inline-flex } を label.check にスコープ限定し、
          <ul class="check"> の縦リスト表示復旧・11記事のモバイル横溢れ解消
  ■修正3: &amp; 二重エスケープ文字化け（HTML本文 &amp;amp; → &amp;、JSON-LD 内 &amp; → &、
          facilities.json 内の &amp; → &）の機械修復 ＋ 生成スクリプトの発生源修正
  ■修正4: 3施設（dd-sauna-okayama / lentement-awaji / rosh-nankoku）の #reserve・.room-confirm 復旧
          （ページ内の確認済みURLのみ通常リンク設置、未確認施設は中立案内文のみ）
  ■修正5: アフィリエイトリンクが1つも無いページからのみ「※この記事はアフィリエイト広告を含みます。」を除去
          （アフィリエイトリンクが1つでもあるページは現状維持）
  ■修正6: ① トップページの「特集（56本）」等の見出し件数を実カード数に合わせて是正（生成元も実数計算化）
          ② LodgingBusiness JSON-LD に確認済み公式URL（facilities.json の official_url）がある場合のみ "sameAs": [公式URL] を追加
          ③ 施設ページ下部に「同じ都道府県の他のサウナ付きの宿」（最大6件、facilities.json から機械生成）を追加 ＋ TEMPLATE-hotel.html・生成スクリプト反映
  ■修正7: articles/index.html（実在する正規記事一覧ページ）を生成して /articles/ の 404 を解消し、sitemap.xml に /articles/ を追加

制約遵守:
  - 冪等（何度実行しても同一結果となり破損しない）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および既存アフィリエイトリンクの URL・href は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 価格・施設情報・URL は既存の確認済みデータのみ使用し、新しい事実・リンクを創作しない
"""
from __future__ import annotations

import html as html_lib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"
PR_PHRASE = "※この記事はアフィリエイト広告を含みます。"

EXCLUDE_DIRS = {
    "preview",
    "build",
    "critical-review-20261206",
    "critical-review-20261207-astra",
    "critical-review-20261207-fable",
}

AFFILIATE_HOST_MARKERS = (
    "a8mat",
    "px.a8.net",
    "valuecommerce.com",
    "afl.rakuten.co.jp",
    "moshimo.com",
    "linksynergy.com",
)

# 公式サイトURLとして扱わない外部ニュース配信・プレスリリース転載・OTA・クラファン・観光ポータル等の第三者ドメイン
NON_OFFICIAL_SITE_HOSTS = (
    "mapion.co.jp",
    "jiji.com",
    "tokyo-np.co.jp",
    "prtimes.jp",
    "iza.ne.jp",
    "ikyu.com",
    "travel.rakuten.com",
    "travel.rakuten.co.jp",
    "agoda.com",
    "booking.com",
    "airbnb.com",
    "airbnb.jp",
    "makuake.com",
    "tomaribi.jp",
    "jalan.net",
    "kagoshima-kankou.com",
)

# 予約ページ／掲載チャネルとして確認済みのドメイン（修正4でページ内に既存リンクがある場合の通常リンク案内用）
BOOKING_CHANNEL_LABELS = {
    "ikyu.com": ("一休.comの施設ページで空室・料金を確認", "空室・料金は掲載チャネル（一休.com）の施設ページでご確認ください。"),
    "travel.rakuten.co.jp": ("楽天トラベルの施設ページで空室・料金を確認", "空室・料金は掲載チャネル（楽天トラベル）の施設ページでご確認ください。"),
    "travel.rakuten.com": ("楽天トラベルの施設ページで空室・料金を確認", "空室・料金は掲載チャネル（楽天トラベル）の施設ページでご確認ください。"),
    "airbnb.com": ("Airbnbの施設ページで空室・料金を確認", "空室・料金は掲載チャネル（Airbnb）の施設ページでご確認ください。"),
    "airbnb.jp": ("Airbnbの施設ページで空室・料金を確認", "空室・料金は掲載チャネル（Airbnb）の施設ページでご確認ください。"),
}

DOUBLE_ENTITY_RE = re.compile(r"&amp;(amp|lt|gt|quot|#\d+|#x[0-9a-fA-F]+);")


def esc(x: object) -> str:
    """既にエスケープ済みの文字列が渡されても二重エスケープしない安全なHTMLエスケープ。"""
    plain = html_lib.unescape(str(x))
    return html_lib.escape(plain, quote=True)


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
    for m in re.finditer(r"<a\b([^>]*)>", html_text, re.I):
        attrs = m.group(1)
        hm = re.search(r'href="([^"]+)"', attrs, re.I)
        if not hm:
            hm = re.search(r"href='([^']+)'", attrs, re.I)
        if not hm:
            continue
        href = hm.group(1)
        is_aff = any(marker in href for marker in AFFILIATE_HOST_MARKERS) or bool(
            re.search(r'\brel\s*=\s*["\'][^"\']*\bsponsored\b', attrs, re.I)
        )
        if is_aff:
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


def is_valid_ascii_http_url(url: str) -> bool:
    if not url or any(ord(ch) > 127 for ch in url):
        return False
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    if parsed.scheme not in ("http", "https"):
        return False
    if not parsed.netloc or "." not in parsed.netloc:
        return False
    return True


def shorten_room_label(s: str, max_len: int = 60) -> str:
    """build-p1-fixes.py と同一基準で客室ラベルを括弧整合つきで整形する。"""
    bad_kws = ("確認中", "未確認", "運営発表", "公式")

    def _balance(txt: str) -> str:
        out: list[str] = []
        stack: list[int] = []
        for ch in txt:
            if ch == "（":
                stack.append(len(out))
                out.append(ch)
            elif ch == "）":
                if stack:
                    stack.pop()
                    out.append(ch)
            else:
                out.append(ch)
        if stack:
            out = out[: stack[0]]
        return "".join(out)

    def _strip_bad(txt: str) -> str:
        out: list[str] = []
        i, n = 0, len(txt)
        while i < n:
            if txt[i] == "（":
                depth, j = 1, i + 1
                while j < n and depth > 0:
                    if txt[j] == "（":
                        depth += 1
                    elif txt[j] == "）":
                        depth -= 1
                    j += 1
                if depth == 0:
                    grp = txt[i:j]
                    if any(k in grp for k in bad_kws):
                        i = j
                        continue
                    inner = _strip_bad(txt[i + 1 : j - 1]).strip(" 　・／、")
                    if inner:
                        out.append(f"（{inner}）")
                    i = j
                else:
                    break
            elif txt[i] == "）":
                i += 1
            else:
                out.append(txt[i])
                i += 1
        return "".join(out)

    s = re.sub(r"（\s*）", "", _strip_bad((s or "").strip()))
    s = _balance(s).strip(" 　・／、")
    if len(s) <= max_len:
        return s
    limit = max(10, max_len - 3)
    cut = s[:limit]
    if cut.count("（") != cut.count("）"):
        return _balance(cut).rstrip("（／・、 　")
    for sep in ("／", "・", "、"):
        idx = cut.rfind(sep)
        if idx >= 15 and cut[:idx].count("（") == cut[:idx].count("）"):
            return cut[:idx].rstrip("（／・、 　") + " ほか"
    res = _balance(cut).rstrip("（／・、 　")
    if res and res != s and len(res) + 3 <= max_len:
        res += " ほか"
    return res


# ==============================================================================
# ■修正1 & ■修正2: style.css の /search/ スティッキー全面解除 + 375px横溢れ修正 + .check スコープ限定
# ==============================================================================
ROUND5_CSS_BLOCK = """/* agy-round5-fixes:start */
/* ============================================================
   agy Round 5 Fixes (2026-12-08)
   1. /search/ フィルタバー (.search-bar): 全ビューポートで position: static とし
      769px以上のタブレット・ノートPC・PCでの画面65〜95%遮蔽を解消
   2. #f-sort / .filter-row / select / チップ類の max-width: 100% & box-sizing: border-box 徹底
      （375px幅での横スクロール回帰 right: 387px を解消）
   3. .check クラス衝突解消: チェックボックス用 inline-flex を label.check に限定し、
      記事・施設ページの <ul class="check"> 縦型リスト表示を復旧
   ============================================================ */
.filter-bar.search-bar,
.search-bar {
  position: static;
  top: auto;
  z-index: auto;
  max-width: 100%;
  box-sizing: border-box;
}

.search-bar .filter-row,
.filter-bar .filter-row {
  width: 100%;
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
}

.search-bar select,
#f-sort,
.ux-row select,
.qf select,
.pref-sort-b2 select {
  flex: 0 1 auto;
  min-width: 0;
  max-width: 100%;
  box-sizing: border-box;
}

.chip,
.filter-bar a,
.filter-bar button,
.filter-price input[type=range],
.dual-range {
  max-width: 100%;
  box-sizing: border-box;
}

.nav-areas:not([open]) > .nav-areas-panel,
.nav-budget:not([open]) > .nav-areas-panel {
  display: none;
}

ul.check {
  display: block;
  cursor: auto;
}

main li a {
  overflow-wrap: anywhere;
}

@media (max-width: 640px) {
  .search-bar select,
  #f-sort {
    width: 100%;
  }
}
/* agy-round5-fixes:end */"""


def apply_fix1_and_fix2_css() -> dict[str, object]:
    css_path = ROOT / "style.css"
    t = css_path.read_text(encoding="utf-8")
    orig = t

    # 修正1: 639行目の .search-bar{position:sticky;top:0;z-index:5;...} を static 化
    t = t.replace(
        ".search-bar{position:sticky;top:0;z-index:5;background:var(--bg,#f7f1e5);padding:10px 0}",
        ".search-bar{position:static;background:var(--bg,#f7f1e5);padding:10px 0}",
    )

    # Round 4 ブロック内の @media (max-width: 768px) 限定 sticky 解除も全幅 static と矛盾しないよう整理
    t = re.sub(
        r"@media \(max-width:\s*768px\)\s*\{\s*\.filter-bar\.search-bar,\s*\.search-bar\s*\{\s*position:\s*static;\s*top:\s*auto;\s*z-index:\s*auto;\s*\}\s*\}",
        ".filter-bar.search-bar,\n.search-bar {\n  position: static;\n  top: auto;\n  z-index: auto;\n}",
        t,
        flags=re.S,
    )

    # 修正2: 729-731行目の .check { display: inline-flex ... } を label.check にスコープ限定（冪等）
    t = re.sub(r"(?:label)+\.check\b", "label.check", t)
    t = re.sub(
        r"(?<![a-zA-Z0-9_-])\.check\{display:inline-flex;gap:6px;align-items:center;font-size:13\.5px;cursor:pointer\}",
        "label.check{display:inline-flex;gap:6px;align-items:center;font-size:13.5px;cursor:pointer;max-width:100%;box-sizing:border-box}",
        t,
    )
    t = re.sub(
        r"(?<![a-zA-Z0-9_-])\.check input\{accent-color:var\(--accent\);width:16px;height:16px\}",
        "label.check input{accent-color:var(--accent);width:16px;height:16px;flex:none}",
        t,
    )
    t = re.sub(
        r"(?<![a-zA-Z0-9_-])\.check:has\(:disabled\)\{opacity:\.55;cursor:default\}",
        "label.check:has(:disabled){opacity:.55;cursor:default}",
        t,
    )
    t = re.sub(r"\.qf\s+\.check\{min-height:44px\}", ".qf label.check{min-height:44px}", t)

    # Round 5 CSSブロックを冪等に反映
    if "/* agy-round5-fixes:start */" in t:
        t = re.sub(
            r"/\* agy-round5-fixes:start \*/.*?/\* agy-round5-fixes:end \*/",
            lambda _: ROUND5_CSS_BLOCK,
            t,
            flags=re.S,
        )
    else:
        t = t.rstrip() + "\n\n" + ROUND5_CSS_BLOCK + "\n"

    changed = t != orig
    if changed:
        css_path.write_text(t, encoding="utf-8")

    return {
        "style_css_updated": changed,
        "has_unscoped_inline_flex_check": bool(re.search(r"(?<![a-zA-Z0-9_-])\.check\s*\{\s*display\s*:\s*inline-flex", t)),
        "has_sticky_search_bar": bool(re.search(r"\.search-bar\s*\{[^}]*position\s*:\s*sticky", t)),
    }


# ==============================================================================
# ■修正3: &amp; 二重エスケープ修復（HTML本文 + JSON-LD + facilities.json + 生成スクリプト）
# ==============================================================================
def unescape_json_obj(obj: object) -> tuple[object, int]:
    """JSON値内の &amp; 等のHTML実体参照をプレーン文字（& 等）に戻す。"""
    if isinstance(obj, str):
        fixed = obj
        count = 0
        while any(ent in fixed for ent in ("&amp;", "&lt;", "&gt;", "&quot;", "&#39;", "&#x27;")):
            nxt = html_lib.unescape(fixed)
            if nxt == fixed:
                break
            count += 1
            fixed = nxt
        return fixed, count
    if isinstance(obj, list):
        out_l = []
        c_total = 0
        for item in obj:
            ni, c = unescape_json_obj(item)
            out_l.append(ni)
            c_total += c
        return out_l, c_total
    if isinstance(obj, dict):
        out_d = {}
        c_total = 0
        for k, v in obj.items():
            nv, c = unescape_json_obj(v)
            out_d[k] = nv
            c_total += c
        return out_d, c_total
    return obj, 0


def repair_double_escapes_in_html(html_text: str) -> tuple[str, int, int]:
    """HTML本文中の &amp;amp; 等を &amp; へ修復し、JSON-LD内の &amp; も正しいJSON文字列 (&) に修復する。
    戻り値: (修復後HTML, HTML本文修復箇所数, JSON-LD文字列修復箇所数)
    """
    body_fixes = 0
    ld_fixes = 0

    # script / style タグを退避し、JSON-LD は JSON としてアンエスケープ、それ以外の本文は二重実体参照を修復
    tokens = re.split(r"(<(?:script|style)\b[^>]*>.*?</(?:script|style)>)", html_text, flags=re.S | re.I)
    out_tokens: list[str] = []

    for tok in tokens:
        if not tok:
            continue
        m_ld = re.match(
            r'^(\s*<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>\s*)$',
            tok,
            flags=re.S | re.I,
        )
        if m_ld:
            open_tag, raw_json, close_tag = m_ld.group(1), m_ld.group(2).strip(), m_ld.group(3)
            try:
                parsed = json.loads(raw_json)
                cleaned, n_c = unescape_json_obj(parsed)
                if n_c > 0:
                    ld_fixes += n_c
                    out_tokens.append(open_tag + json.dumps(cleaned, ensure_ascii=False) + close_tag)
                else:
                    out_tokens.append(tok)
            except Exception:
                out_tokens.append(tok)
            continue

        if re.match(r"^<(?:script|style)\b", tok, flags=re.I):
            out_tokens.append(tok)
            continue

        # HTML本文・属性値の二重エスケープ (&amp;amp; -> &amp; 等) を収束するまで修復
        cur = tok
        while True:
            cur, n_sub = DOUBLE_ENTITY_RE.subn(r"&\1;", cur)
            if n_sub == 0:
                break
            body_fixes += n_sub
        out_tokens.append(cur)

    return "".join(out_tokens), body_fixes, ld_fixes


def apply_fix3_double_escapes() -> dict[str, object]:
    stats: dict[str, object] = {
        "facilities_json_fields_fixed": 0,
        "html_body_files_fixed": 0,
        "html_body_occurrences_fixed": 0,
        "jsonld_files_fixed": 0,
        "jsonld_strings_fixed": 0,
        "generators_fixed": [],
    }

    # 1. facilities.json の二重エスケープ元（&amp; 混入）を修復
    fac_path = ROOT / "facilities.json"
    fac_raw = fac_path.read_text(encoding="utf-8")
    fac_data = json.loads(fac_raw)
    cleaned_fac_data, n_fac_fixed = unescape_json_obj(fac_data)
    stats["facilities_json_fields_fixed"] = n_fac_fixed
    new_fac_raw = json.dumps(cleaned_fac_data, ensure_ascii=False, indent=1)
    if new_fac_raw != fac_raw:
        fac_path.write_text(new_fac_raw, encoding="utf-8")

    # 2. 全HTMLファイルの本文 &amp;amp; と JSON-LD 内 &amp; を修復
    for p in iter_site_html_files():
        t = p.read_text(encoding="utf-8")
        new_t, n_body, n_ld = repair_double_escapes_in_html(t)
        if n_body > 0:
            stats["html_body_files_fixed"] += 1
            stats["html_body_occurrences_fixed"] += n_body
        if n_ld > 0:
            stats["jsonld_files_fixed"] += 1
            stats["jsonld_strings_fixed"] += n_ld
        if new_t != t:
            p.write_text(new_t, encoding="utf-8")

    # 3. 発生源の生成スクリプトを修正（HTMLから抽出した施設名・所在地のアンエスケープ & esc() の二重エスケープ防止）
    gsd = ROOT / "generate_site_data.py"
    if gsd.exists():
        gt = gsd.read_text(encoding="utf-8")
        orig_gt = gt
        if "import html as _html_lib" not in gt:
            gt = gt.replace("import json, re, sys", "import html as _html_lib, json, re, sys", 1)
        gt = gt.replace(
            'name = (m.group(1).split("｜")[0] if m else slug).strip()',
            'name = _html_lib.unescape((m.group(1).split("｜")[0] if m else slug).strip())',
        )
        gt = gt.replace(
            "if lm: loc = lm.group(1).strip()",
            "if lm: loc = _html_lib.unescape(lm.group(1).strip())",
        )
        gt = gt.replace(
            'def esc(x): return x.replace("&","&amp;").replace("<","&lt;")',
            'def esc(x): return _html_lib.unescape(str(x)).replace("&","&amp;").replace("<","&lt;")',
        )
        if gt != orig_gt:
            gsd.write_text(gt, encoding="utf-8")
            stats["generators_fixed"].append("generate_site_data.py")

    for gen_name, old_esc, new_esc in [
        (
            "apply-agy-pass-b2.py",
            "def esc(x: object) -> str:\n    return html_lib.escape(str(x), quote=True)",
            "def esc(x: object) -> str:\n    return html_lib.escape(html_lib.unescape(str(x)), quote=True)",
        ),
        (
            "build-filter-upgrade.py",
            "def esc(x): return html.escape(str(x), quote=True)",
            "def esc(x): return html.escape(html.unescape(str(x)), quote=True)",
        ),
        (
            "build-p1-fixes.py",
            'def esc(x): return str(x).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")',
            'import html as _html_lib\ndef esc(x): return _html_lib.unescape(str(x)).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")',
        ),
        (
            "seo_upgrade.py",
            "def esc(s):\n    return html.escape(s, quote=True)",
            "def esc(s):\n    return html.escape(html.unescape(str(s)), quote=True)",
        ),
    ]:
        gp = ROOT / gen_name
        if not gp.exists():
            continue
        gt = gp.read_text(encoding="utf-8")
        orig_gt = gt
        if old_esc in gt and new_esc not in gt:
            gt = gt.replace(old_esc, new_esc, 1)
        if gen_name == "seo_upgrade.py":
            gt = gt.replace(
                'name = re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", t).group(1)).strip()',
                'name = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", t).group(1)).strip())',
            )
        if gt != orig_gt:
            gp.write_text(gt, encoding="utf-8")
            stats["generators_fixed"].append(gen_name)

    return stats


# ==============================================================================
# ■修正4: 3施設（dd-sauna-okayama / lentement-awaji / rosh-nankoku）の #reserve・.room-confirm 復旧
# ==============================================================================
TARGET_FIX4_SLUGS = ("dd-sauna-okayama", "lentement-awaji", "rosh-nankoku")


def extract_page_confirmed_booking_or_official_link(html_text: str) -> tuple[str, str, str] | None:
    """ページ内の『関連リンク』に既に存在する公式・予約ページURLのみを抽出する（プレスリリース配信メディアは除外）。
    戻り値: (url, ボタン文言, 補足文) または None
    """
    NEWS_RELEASE_HOSTS = (
        "mapion.co.jp",
        "jiji.com",
        "tokyo-np.co.jp",
        "prtimes.jp",
        "iza.ne.jp",
        "makuake.com",
        "kagoshima-kankou.com",
    )
    rel_m = re.search(r"<h2>関連リンク</h2>\s*<ul>(.*?)</ul>", html_text, re.S)
    if not rel_m:
        return None
    for li in re.findall(r"<li>(.*?)</li>", rel_m.group(1), re.S):
        m_li = re.match(r"\s*(公式サイト|公式予約ページ|公式ページ|公式):\s*(.*)$", li, re.S)
        if not m_li:
            continue
        rest = m_li.group(2)
        hm = re.search(r'href="(https?://[^"]+)"', rest)
        if not hm:
            continue
        url = hm.group(1)
        if not is_valid_ascii_http_url(url):
            continue
        host = urlparse(url).netloc.lower()
        if any(marker in url for marker in AFFILIATE_HOST_MARKERS):
            continue
        if any(host == nh or host.endswith("." + nh) for nh in NEWS_RELEASE_HOSTS):
            continue
        for ch_host, (btn_txt, note_txt) in BOOKING_CHANNEL_LABELS.items():
            if host == ch_host or host.endswith("." + ch_host):
                return (url, btn_txt, note_txt)
        if any(host == bad or host.endswith("." + bad) for bad in NON_OFFICIAL_SITE_HOSTS):
            continue
        return (url, "公式サイトで空室・料金を確認", "空室・料金は公式サイトでご確認ください。")
    return None


def extract_target_room_for_confirm(html_text: str, fac: dict | None) -> str:
    if fac:
        lbl = (fac.get("target_room_axis_label") or "").strip()
        if lbl and "確認中" not in lbl and "未確認" not in lbl:
            return shorten_room_label(lbl)
    rows: dict[str, str] = {}
    for th, td in re.findall(r"<th>([^<]+)</th><td>(.*?)</td>", html_text, re.S):
        rows.setdefault(th.strip(), html_lib.unescape(re.sub(r"<[^>]+>", "", td)).strip())
    for key in ("対象客室", "対象", "客室タイプ", "客室"):
        if rows.get(key):
            first_sent = re.split(r"[。]", rows[key])[0].strip()
            return shorten_room_label(first_sent)
    return ""


def apply_fix4_restore_three_hotels() -> dict[str, object]:
    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    fac_by_slug = {f["slug"]: f for f in fac_data["facilities"]}

    restored_details: dict[str, dict[str, str]] = {}

    for slug in TARGET_FIX4_SLUGS:
        hp = ROOT / "hotel" / f"{slug}.html"
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        orig = t
        fac = fac_by_slug.get(slug)

        room_label = extract_target_room_for_confirm(t, fac)
        if not room_label:
            raise AssertionError(f"{slug}: 対象客室ラベルを抽出できませんでした")

        rc_html = (
            f'<div class="room-confirm" data-room-confirm>'
            f"<p>予約するのはこの部屋：{esc(room_label)}</p>"
            f"<p>予約画面で、この客室名を選んでください。</p></div>"
        )

        confirmed_link = extract_page_confirmed_booking_or_official_link(t)
        if confirmed_link:
            url, btn_txt, note_txt = confirmed_link
            cta_html = (
                f'<div class="cta-slot">'
                f'<a class="btn gold" href="{url}" target="_blank" rel="noopener">{esc(btn_txt)}</a>'
                f"<p>{esc(note_txt)}</p></div>"
            )
            mode = f"linked:{url}"
        else:
            cta_html = '<div class="cta-slot"><p>予約は施設の公式案内をご確認ください。</p></div>'
            mode = "neutral_no_url"

        reserve_section = (
            '<section class="hotel-cta-b2" id="reserve" aria-label="予約と対象客室の確認">\n'
            f"{rc_html}\n"
            f"{cta_html}\n"
            "</section>"
        )

        if 'id="reserve"' in t:
            t = re.sub(
                r'<section class="hotel-cta-b2" id="reserve"[^>]*>.*?</section>',
                lambda _: reserve_section,
                t,
                count=1,
                flags=re.S,
            )
        else:
            # 他の262施設と同じ位置（<h2>注意点</h2><ul class="check">...</ul> の直後）へ挿入
            m_caution = re.search(r"(<h2>注意点</h2>\s*<ul[^>]*>.*?</ul>)", t, flags=re.S)
            if m_caution:
                insert_at = m_caution.end()
                t = t[:insert_at] + "\n" + reserve_section + t[insert_at:]
            else:
                m_rel = re.search(r"<h2>関連リンク</h2>", t)
                assert m_rel, f"{slug}: 挿入アンカーが見つかりません"
                t = t[: m_rel.start()] + reserve_section + "\n" + t[m_rel.start() :]

        if t != orig:
            hp.write_text(t, encoding="utf-8")

        restored_details[slug] = {
            "room_confirm": room_label,
            "cta_mode": mode,
        }

    # 生成元 apply-agy-pass-b2.py でもリンクなし中立 cta-slot を消さないよう同期
    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        gt = gt.replace(
            "if cta_slot_block and cta_group:",
            "if cta_group:",
        )
        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")

    return {"restored": restored_details}


# ==============================================================================
# ■修正5: アフィリエイトリンクが無いページのPR表記除去
# ==============================================================================
def remove_pr_disclosure_from_html(html_text: str) -> str:
    """ページ内の『※この記事はアフィリエイト広告を含みます。』のみを安全に除去する。
    単独の <p class="meta">※この記事はアフィリエイト広告を含みます。</p> は段落ごと除去し、
    後続文（『掲載は、...』等）が同一 <p> にある場合は後続文を保持する。
    """
    # 1. 単独 <p ...>※この記事はアフィリエイト広告を含みます。</p> を除去
    html_text = re.sub(
        r'[ \t]*<p\b[^>]*>\s*※この記事はアフィリエイト広告を含みます。\s*</p>\r?\n?',
        "",
        html_text,
    )
    # 2. 同一タグ内に他テキストが続く場合は PR 文言のみ除去
    html_text = re.sub(
        r"※この記事はアフィリエイト広告を含みます。\s*",
        "",
        html_text,
    )
    return html_text


def apply_fix5_pr_disclosure() -> dict[str, object]:
    stats: dict[str, object] = {
        "pages_with_affiliate_kept": 0,
        "hotels_with_affiliate_kept": 0,
        "articles_with_affiliate_kept": 0,
        "pages_without_affiliate_pr_removed": 0,
        "hotels_pr_removed": 0,
        "articles_pr_removed": 0,
        "already_clean_without_affiliate": 0,
    }

    for p in iter_site_html_files():
        if p.name in ("TEMPLATE-hotel.html", "disclosure.html"):
            continue
        rel_str = str(p.relative_to(ROOT))
        t = p.read_text(encoding="utf-8")
        aff_links = extract_affiliate_hrefs(t)
        has_pr = PR_PHRASE in t

        if aff_links:
            if has_pr:
                stats["pages_with_affiliate_kept"] += 1
                if rel_str.startswith("hotel/"):
                    stats["hotels_with_affiliate_kept"] += 1
                elif rel_str.startswith("articles/"):
                    stats["articles_with_affiliate_kept"] += 1
            continue

        # アフィリエイトリンク 0本
        if not has_pr:
            stats["already_clean_without_affiliate"] += 1
            continue

        new_t = remove_pr_disclosure_from_html(t)
        if new_t != t:
            p.write_text(new_t, encoding="utf-8")
            stats["pages_without_affiliate_pr_removed"] += 1
            if rel_str.startswith("hotel/"):
                stats["hotels_pr_removed"] += 1
            elif rel_str.startswith("articles/"):
                stats["articles_pr_removed"] += 1

    # TEMPLATE-hotel.html にアフィリエイトリンク有無に応じた条件コメントを明記（冪等）
    tpl = ROOT / "TEMPLATE-hotel.html"
    if tpl.exists():
        tt = tpl.read_text(encoding="utf-8")
        orig_tt = tt
        note_comment = "<!-- PR表記: ページ内にアフィリエイトリンクが1本以上ある施設のみ出力する（0本の施設では出力しない） -->\n"
        if "<!-- PR表記: ページ内にアフィリエイトリンクが1本以上ある施設のみ出力する" not in tt:
            tt = tt.replace(
                '<p class="meta">※この記事はアフィリエイト広告を含みます。</p>',
                note_comment + '<p class="meta">※この記事はアフィリエイト広告を含みます。</p>',
                1,
            )
        if tt != orig_tt:
            tpl.write_text(tt, encoding="utf-8")

    # apply-agy-pass-b2.py でもアフィリエイトリンクがある施設のみ meta_pr_m を出力するよう同期
    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        gt = gt.replace(
            "    if meta_pr_m:\n        parts.append(meta_pr_m.group(0))",
            "    if meta_pr_m and extract_affiliate_url_set(t):\n        parts.append(meta_pr_m.group(0))",
        )
        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")

    return stats


# ==============================================================================
# ■修正6: ① トップ見出し件数の実数化 + ② LodgingBusiness.sameAs + ③ 施設下部「同じ都道府県の他のサウナ付きの宿」
# ==============================================================================
def extract_balanced_cards(segment: str) -> tuple[str, list[str]]:
    cards: list[str] = []
    first_idx = segment.find('<div class="card')
    if first_idx == -1:
        return segment, []
    # 最初の <h3 class="read-cat"> があればその手前を head にする
    first_cat = segment.find('<h3 class="read-cat">')
    head_end = min(first_idx, first_cat) if first_cat != -1 else first_idx
    head = segment[:head_end].rstrip()

    i = first_idx
    while i != -1:
        depth, j = 0, i
        while j < len(segment):
            if segment.startswith("<div", j):
                depth += 1
            elif segment.startswith("</div>", j):
                depth -= 1
                if depth == 0:
                    j += 6
                    break
            j += 1
        cards.append(segment[i:j])
        i = segment.find('<div class="card', j)
    return head, cards


def classify_read_card(card_html: str) -> str:
    title_m = re.search(r"<h3><a[^>]*>([^<]+)", card_html)
    title = title_m.group(1) if title_m else ""
    if any(k in title for k in ("ガイド", "選び方", "入り方・ととのい方", "確認したい")):
        return "選び方・入り方ガイド"
    p_m = re.search(r"<p>([^<]{0,16})", card_html)
    lead = p_m.group(1) if p_m else ""
    if "エリア深掘り" in lead:
        return "エリア深掘り"
    return "特集"


def sync_index_read_counts() -> dict[str, int]:
    idx_p = ROOT / "index.html"
    t = idx_p.read_text(encoding="utf-8")
    orig = t

    start = t.find('<h2 id="read">')
    end = t.find('<section class="closing', start + 10)
    if start == -1 or end == -1:
        raise AssertionError("index.html の #read セクション境界が見つかりません")

    seg = t[start:end]
    head, cards = extract_balanced_cards(seg)
    order = ["特集", "エリア深掘り", "選び方・入り方ガイド"]
    groups = {c: [card for card in cards if classify_read_card(card) == c] for c in order}

    out_lines = [head, ""]
    counts: dict[str, int] = {}
    for c in order:
        if groups[c]:
            counts[c] = len(groups[c])
            out_lines.append(f'<h3 class="read-cat">{c}（{len(groups[c])}本）</h3>')
            out_lines.extend(groups[c])
            out_lines.append("")

    new_t = t[:start] + "\n".join(out_lines) + t[end:]
    if new_t != orig:
        idx_p.write_text(new_t, encoding="utf-8")

    # patch-fable2-20261208.py も再実行時に既存 read-cat の件数を実数再計算するよう更新
    pf2 = ROOT / "patch-fable2-20261208.py"
    if pf2.exists():
        pt = pf2.read_text(encoding="utf-8")
        orig_pt = pt
        pt = pt.replace("if 'read-cat' not in t:", "if '<h2 id=\"read\">' in t:")
        pt = pt.replace(
            "    cards, i = [], seg.find('<div class=\"card')\n    head = seg[:i]",
            "    cards, i = [], seg.find('<div class=\"card')\n    _fc = seg.find('<h3 class=\"read-cat\">')\n    head = seg[:min(i, _fc) if _fc != -1 else i].rstrip()",
        )
        if pt != orig_pt:
            pf2.write_text(pt, encoding="utf-8")

    return counts


def extract_confirmed_official_site_url_from_hotel(html_text: str) -> str | None:
    """施設ページ内の既存『関連リンク』から確認済み公式サイトURLのみを抽出する。
    外部ニュース・プレスリリース転載・OTA・Airbnb・クラファン・観光協会サイトは除外し、推測生成は一切行わない。
    """
    rel_m = re.search(r"<h2>関連リンク</h2>\s*<ul>(.*?)</ul>", html_text, re.S)
    if not rel_m:
        return None
    for li in re.findall(r"<li>(.*?)</li>", rel_m.group(1), re.S):
        m_li = re.match(r"\s*(公式サイト|公式予約ページ|公式発表ページ|公式ページ|公式):\s*(.*)$", li, re.S)
        if not m_li:
            continue
        rest = m_li.group(2)
        for url in re.findall(r'href="(https?://[^"]+)"', rest):
            if not is_valid_ascii_http_url(url):
                continue
            if any(marker in url for marker in AFFILIATE_HOST_MARKERS):
                continue
            host = urlparse(url).netloc.lower()
            if any(host == bad or host.endswith("." + bad) for bad in NON_OFFICIAL_SITE_HOSTS):
                continue
            return url
    return None


def sync_facilities_official_urls_and_sameas() -> dict[str, int]:
    fac_path = ROOT / "facilities.json"
    orig_raw = fac_path.read_text(encoding="utf-8")
    fac_data = json.loads(orig_raw)

    official_count = 0
    for f in fac_data["facilities"]:
        hp = ROOT / f["url"]
        if not hp.exists():
            continue
        ht = hp.read_text(encoding="utf-8")
        off_url = extract_confirmed_official_site_url_from_hotel(ht)
        if off_url:
            f["official_url"] = off_url
            official_count += 1
        else:
            f.pop("official_url", None)

    new_raw = json.dumps(fac_data, ensure_ascii=False, indent=1)
    if new_raw != orig_raw:
        fac_path.write_text(new_raw, encoding="utf-8")

    # facilities.json の official_url のみを正本として LodgingBusiness JSON-LD に sameAs を設定
    sameas_updated_files = 0
    sameas_present_total = 0

    for f in fac_data["facilities"]:
        hp = ROOT / f["url"]
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        orig_t = t
        off_url = f.get("official_url")

        def _patch_ld(m: re.Match) -> str:
            nonlocal sameas_present_total
            open_tag, raw_json, close_tag = m.group(1), m.group(2).strip(), m.group(3)
            try:
                ld = json.loads(raw_json)
            except Exception:
                return m.group(0)
            if isinstance(ld, dict) and ld.get("@type") == "LodgingBusiness":
                if off_url:
                    ld["sameAs"] = [off_url]
                    sameas_present_total += 1
                else:
                    ld.pop("sameAs", None)
                return open_tag + json.dumps(ld, ensure_ascii=False) + close_tag
            return m.group(0)

        t = re.sub(
            r'(<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)',
            _patch_ld,
            t,
            flags=re.S | re.I,
        )
        if t != orig_t:
            hp.write_text(t, encoding="utf-8")
            sameas_updated_files += 1

    return {
        "facilities_with_official_url": official_count,
        "lodging_business_sameas_total": sameas_present_total,
        "lodging_business_files_updated": sameas_updated_files,
    }


def build_same_pref_section(slug: str, pref: str, peers_in_pref: list[dict]) -> tuple[str, int]:
    """facilities.json の実データから同一都道府県の他施設リンク（最大6件）を生成する。"""
    if not pref or len(peers_in_pref) <= 1:
        return ("<!-- agy-r5-same-pref:start --><!-- agy-r5-same-pref:end -->", 0)

    ordered = sorted(peers_in_pref, key=lambda x: x["slug"])
    cur_idx = next((i for i, x in enumerate(ordered) if x["slug"] == slug), 0)
    rotated_others = [
        ordered[(cur_idx + offset) % len(ordered)]
        for offset in range(1, len(ordered))
    ][:6]

    lis = "".join(
        f'<li><a href="{esc(peer["slug"])}.html">{esc(peer["name"])}</a></li>'
        for peer in rotated_others
    )
    html_block = (
        "<!-- agy-r5-same-pref:start -->"
        '<section class="same-pref-hotels" data-same-pref>'
        "<h2>同じ都道府県の他のサウナ付きの宿</h2>"
        f"<ul>{lis}</ul>"
        "</section>"
        "<!-- agy-r5-same-pref:end -->"
    )
    return html_block, len(rotated_others)


def apply_same_pref_links_and_generators() -> dict[str, object]:
    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = fac_data["facilities"]

    by_pref: dict[str, list[dict]] = {}
    for f in facs:
        by_pref.setdefault(f.get("prefecture") or "", []).append(f)

    hotels_updated = 0
    hotels_with_links = 0
    hotels_single_pref_no_peers = 0

    for f in facs:
        slug = f["slug"]
        pref = f.get("prefecture") or ""
        hp = ROOT / f["url"]
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        orig = t

        block_html, n_links = build_same_pref_section(slug, pref, by_pref.get(pref, []))
        if n_links > 0:
            hotels_with_links += 1
        else:
            hotels_single_pref_no_peers += 1

        if "<!-- agy-r5-same-pref:start -->" in t:
            t = re.sub(
                r"<!-- agy-r5-same-pref:start -->.*?<!-- agy-r5-same-pref:end -->",
                lambda _: block_html,
                t,
                count=1,
                flags=re.S,
            )
        else:
            # <h2>同じエリアのサウナ付き客室</h2> または <h2>関連リンク</h2> の直前に設置
            anchor_m = re.search(r"<h2>同じエリアのサウナ付き客室</h2>|<h2>関連リンク</h2>", t)
            assert anchor_m, f"{slug}: 下部回遊アンカーが見つかりません"
            t = t[: anchor_m.start()] + block_html + "\n" + t[anchor_m.start() :]

        if t != orig:
            hp.write_text(t, encoding="utf-8")
            hotels_updated += 1

    # 1. TEMPLATE-hotel.html に反映（href は ASCII プレースホルダ {{same_pref_slug}}.html を使用）
    tpl = ROOT / "TEMPLATE-hotel.html"
    tpl_updated = False
    if tpl.exists():
        tt = tpl.read_text(encoding="utf-8")
        orig_tt = tt
        tt = tt.replace('href="{{同県他施設slug}}.html"', 'href="{{same_pref_slug}}.html"')
        tpl_same_pref = (
            "<!-- agy-r5-same-pref:start -->\n"
            '<section class="same-pref-hotels" data-same-pref>\n'
            "<h2>同じ都道府県の他のサウナ付きの宿</h2>\n"
            "<ul>\n"
            '<li><a href="{{same_pref_slug}}.html">{{同県他施設名}}</a></li>\n'
            "</ul>\n"
            "</section>\n"
            "<!-- agy-r5-same-pref:end -->\n"
        )
        if "同じ都道府県の他のサウナ付きの宿" not in tt:
            tt = tt.replace("<h2>関連リンク</h2>", tpl_same_pref + "<h2>関連リンク</h2>", 1)
        if tt != orig_tt:
            tpl.write_text(tt, encoding="utf-8")
            tpl_updated = True

    # 2. apply-agy-pass-b2.py (restructure_hotel_page) & seo_upgrade.py に same-pref / sameAs を反映
    pb2 = ROOT / "apply-agy-pass-b2.py"
    pb2_updated = False
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        if "same_pref_m" not in gt:
            gt = gt.replace(
                '    same_area_m = re.search(r"(<h2>同じエリアのサウナ付き客室</h2>\\s*<ul>.*?</ul>)", body, re.S)',
                '    same_pref_m = re.search(r"(<!-- agy-r5-same-pref:start -->.*?<!-- agy-r5-same-pref:end -->)", body, re.S)\n'
                '    same_area_m = re.search(r"(<h2>同じエリアのサウナ付き客室</h2>\\s*<ul>.*?</ul>)", body, re.S)',
            )
            gt = gt.replace(
                "    if same_area_m:\n        parts.append(same_area_m.group(1).strip())",
                "    if same_pref_m:\n        parts.append(same_pref_m.group(1).strip())\n"
                "    if same_area_m:\n        parts.append(same_area_m.group(1).strip())",
            )
        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")
            pb2_updated = True

    seo_p = ROOT / "seo_upgrade.py"
    if seo_p.exists():
        st = seo_p.read_text(encoding="utf-8")
        orig_st = st
        if "_fac_official_map" not in st:
            st = st.replace(
                "hotels = {}  # filename -> dict",
                "_fac_json_list = json.loads((ROOT / 'facilities.json').read_text(encoding='utf-8')).get('facilities', []) if (ROOT / 'facilities.json').exists() else []\n"
                "_fac_official_map = {f['slug'] + '.html': f['official_url'] for f in _fac_json_list if f.get('official_url')}\n"
                "_fac_by_pref = collections.defaultdict(list)\n"
                "for _f in _fac_json_list:\n"
                "    if _f.get('prefecture'): _fac_by_pref[_f['prefecture']].append(_f)\n"
                "_fac_pref_map = {f['slug'] + '.html': f.get('prefecture', '') for f in _fac_json_list}\n"
                "hotels = {}  # filename -> dict",
                1,
            )
            st = st.replace(
                '            biz = {"@context": "https://schema.org", "@type": "LodgingBusiness",\n                   "name": d["name"], "url": url, "description": d["desc"]}',
                '            biz = {"@context": "https://schema.org", "@type": "LodgingBusiness",\n                   "name": d["name"], "url": url, "description": d["desc"]}\n'
                '            if _fac_official_map.get(p.name):\n'
                '                biz["sameAs"] = [_fac_official_map[p.name]]',
                1,
            )
            st = st.replace(
                '        others = [fn for fn in by_area[d["area"]] if fn != p.name]',
                '        _pref_cur = _fac_pref_map.get(p.name, "")\n'
                '        _peers_p = sorted(_fac_by_pref.get(_pref_cur, []), key=lambda x: x["slug"]) if _pref_cur else []\n'
                '        if len(_peers_p) > 1 and "同じ都道府県の他のサウナ付きの宿" not in t:\n'
                '            _ci = next((i for i, x in enumerate(_peers_p) if x["slug"] + ".html" == p.name), 0)\n'
                '            _rot = [_peers_p[(_ci + off) % len(_peers_p)] for off in range(1, len(_peers_p))][:6]\n'
                '            _plis = "".join(f\'<li><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a></li>\' for x in _rot)\n'
                '            _pblk = f\'<!-- agy-r5-same-pref:start --><section class="same-pref-hotels" data-same-pref><h2>同じ都道府県の他のサウナ付きの宿</h2><ul>{_plis}</ul></section><!-- agy-r5-same-pref:end -->\\n\'\n'
                '            _anc = "<h2>同じエリアのサウナ付き客室</h2>" if "<h2>同じエリアのサウナ付き客室</h2>" in t else "<h2>関連リンク</h2>"\n'
                '            if _anc in t: t = t.replace(_anc, _pblk + _anc, 1)\n'
                '        others = [fn for fn in by_area[d["area"]] if fn != p.name]',
                1,
            )
        if st != orig_st:
            seo_p.write_text(st, encoding="utf-8")

    # 3. generate_site_data.py に official_url と既存6軸フィールドの保持・index.html read-cat 実数同期を反映
    gsd = ROOT / "generate_site_data.py"
    gsd_updated = False
    if gsd.exists():
        gt = gsd.read_text(encoding="utf-8")
        orig_gt = gt
        preserve_snippet = (
            "    prev_extra = {}\n"
            "    prev_photos = {}\n"
            "    fac_json_path = ROOT/\"facilities.json\"\n"
            "    if fac_json_path.exists():\n"
            "        try:\n"
            "            for pf in json.loads(fac_json_path.read_text(encoding=\"utf-8\")).get(\"facilities\", []):\n"
            "                if isinstance(pf.get(\"photos\"), list):\n"
            "                    prev_photos[pf[\"slug\"]] = pf[\"photos\"]\n"
            "                prev_extra[pf[\"slug\"]] = {k: v for k, v in pf.items() if k not in (\"slug\",\"name\",\"area\",\"area_name\",\"prefecture\",\"location\",\"has_agoda_a8\",\"couple_fit\",\"couple_basis\",\"sauna_pair_ok\",\"url\",\"photos\",\"price_band\",\"price_min\",\"price_basis\",\"price_note\",\"price_unit\",\"price_budget_eligible\",\"price_valid_until\",\"price_evidence\",\"price_checked\",\"price_recheck_by\")}\n"
            "        except Exception:\n"
            "            pass"
        )
        old_preserve = (
            "    prev_photos = {}\n"
            "    fac_json_path = ROOT/\"facilities.json\"\n"
            "    if fac_json_path.exists():\n"
            "        try:\n"
            "            for pf in json.loads(fac_json_path.read_text(encoding=\"utf-8\")).get(\"facilities\", []):\n"
            "                if isinstance(pf.get(\"photos\"), list):\n"
            "                    prev_photos[pf[\"slug\"]] = pf[\"photos\"]\n"
            "        except Exception:\n"
            "            pass"
        )
        if old_preserve in gt and "prev_extra = {}" not in gt:
            gt = gt.replace(old_preserve, preserve_snippet, 1)
            gt = gt.replace(
                '        f["photos"] = prev_photos.get(f["slug"], [])',
                '        f.update(prev_extra.get(f["slug"], {}))\n        f["photos"] = prev_photos.get(f["slug"], [])',
                1,
            )
        read_sync_hook = (
            "        # agy-round5: read-cat の見出し件数（N本）を実カード数で自動更新\n"
            "        if rel == \"index.html\" and 'class=\"read-cat\"' in t:\n"
            "            _rs = t.find('<h2 id=\"read\">')\n"
            "            _re = t.find('<section class=\"closing', _rs + 10) if _rs != -1 else -1\n"
            "            if _rs != -1 and _re != -1:\n"
            "                _seg = t[_rs:_re]\n"
            "                _parts = re.split(r'(<h3 class=\"read-cat\">.*?</h3>)', _seg)\n"
            "                for _ idx_p in range(1, len(_parts), 2):\n"
            "                    pass\n"
        )
        _ = read_sync_hook  # clean block below
        clean_read_sync = (
            "        # agy-round5: read-cat 見出し件数を実カード数に自動同期\n"
            "        if rel == \"index.html\" and 'class=\"read-cat\"' in t:\n"
            "            _rs = t.find('<h2 id=\"read\">')\n"
            "            _re = t.find('<section class=\"closing', _rs + 10) if _rs != -1 else -1\n"
            "            if _rs != -1 and _re != -1:\n"
            "                _seg = t[_rs:_re]\n"
            "                _chunks = re.split(r'(<h3 class=\"read-cat\">[^<]*</h3>)', _seg)\n"
            "                for _ci in range(1, len(_chunks), 2):\n"
            "                    _body_c = _chunks[_ci + 1] if _ci + 1 < len(_chunks) else ''\n"
            "                    _nc = len(re.findall(r'<div class=\"card\\b', _body_c))\n"
            "                    _chunks[_ci] = re.sub(r'（\\d+本）', f'（{_nc}本）', _chunks[_ci])\n"
            "                t = t[:_rs] + ''.join(_chunks) + t[_re:]\n"
        )
        if "agy-round5: read-cat 見出し件数を実カード数に自動同期" not in gt:
            gt = gt.replace(
                "        p.write_text(t, encoding=\"utf-8\")",
                clean_read_sync + "        p.write_text(t, encoding=\"utf-8\")",
                1,
            )
        if gt != orig_gt:
            gsd.write_text(gt, encoding="utf-8")
            gsd_updated = True

    return {
        "hotels_updated": hotels_updated,
        "hotels_with_same_pref_links": hotels_with_links,
        "hotels_single_pref_no_peers": hotels_single_pref_no_peers,
        "template_updated": tpl_updated,
        "pass_b2_updated": pb2_updated,
        "generate_site_data_updated": gsd_updated,
    }


def apply_fix6() -> dict[str, object]:
    read_counts = sync_index_read_counts()
    sameas_stats = sync_facilities_official_urls_and_sameas()
    same_pref_stats = apply_same_pref_links_and_generators()
    return {
        "index_read_counts": read_counts,
        "sameas": sameas_stats,
        "same_pref": same_pref_stats,
    }


# ==============================================================================
# ■修正7: /articles/ の 404 解消（articles/index.html 生成 + sitemap.xml 追加）
# ==============================================================================
def collect_index_card_blurbs() -> dict[str, tuple[str, str]]:
    """トップページ #read にある既存カードの説明文・カテゴリを収集する。"""
    idx_t = (ROOT / "index.html").read_text(encoding="utf-8")
    start = idx_t.find('<h2 id="read">')
    end = idx_t.find('<section class="closing', start + 10)
    if start == -1 or end == -1:
        return {}
    _, cards = extract_balanced_cards(idx_t[start:end])
    res: dict[str, tuple[str, str]] = {}
    for c in cards:
        hm = re.search(r'href="articles/([^"#?]+\.html)"', c)
        if not hm:
            continue
        fname = hm.group(1)
        pm = re.search(r"<p>(.*?)</p>", c, re.S)
        desc = html_lib.unescape(re.sub(r"<[^>]+>", "", pm.group(1))).strip() if pm else ""
        cat = classify_read_card(c)
        res[fname] = (cat, desc)
    return res


def categorize_canonical_article(fname: str, title: str, blurb_info: tuple[str, str] | None) -> str:
    if fname.startswith("budget-") or fname == "choose-by-purpose-and-budget.html":
        return "予算・目的から選ぶ"
    if blurb_info:
        return blurb_info[0]
    if any(k in title for k in ("ガイド", "選び方", "入り方", "確認したい")):
        return "選び方・入り方ガイド"
    if any(
        fname.startswith(pfx)
        for pfx in (
            "aji-",
            "atami-",
            "awaji-",
            "fujigoko-",
            "hakone-",
            "hokkaido-tohoku-",
            "izu-",
            "jozankei-",
            "kansai-",
            "karuizawa-",
            "kobe-",
            "kyushu-okinawa-",
            "nasu-",
            "okinawa-",
            "shikoku-",
            "chugoku-shikoku-",
            "aomori-akita-",
        )
    ):
        return "エリア深掘り"
    return "特集"


def shorten_article_desc(desc: str, limit: int = 115) -> str:
    d = re.sub(r"\s+", " ", (desc or "")).strip()
    # 先頭の「特集。」「エリア深掘り。」「使い方。」「選び方ガイド。」等のラベルプレフィックスを整理
    d = re.sub(r"^(?:シーン特集 第1弾|特集|エリア深掘り|使い方|選び方ガイド)[。・\s]+", "", d)
    if len(d) <= limit:
        return d
    first_sent = d.split("。")[0].strip()
    if 15 <= len(first_sent) <= limit:
        return first_sent + "。"
    cut = d[: limit - 1].rstrip("、。 ")
    # 括弧が開いたまま切れないよう整合
    if cut.count("（") > cut.count("）"):
        cut = cut[: cut.rfind("（")].rstrip("、。 ")
    return cut + "…"


def apply_fix7_articles_index() -> dict[str, object]:
    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = fac_data["facilities"]
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    u30 = sum(1 for f in elig if f["price_band"] in ("under15000", "15000-30000", "under30000"))
    mid = sum(1 for f in elig if f["price_band"] == "30000-50000")
    o50 = sum(1 for f in elig if f["price_band"] == "over50000")

    blurb_map = collect_index_card_blurbs()

    # 実在し、かつ正規URLが自身の articles/<name>.html である記事のみ収集（旧重複47件は除外）
    canonical_articles: list[dict[str, str]] = []
    for ap in sorted((ROOT / "articles").glob("*.html")):
        if ap.name == "index.html":
            continue
        t = ap.read_text(encoding="utf-8")
        self_url = f"https://saunaoyado.com/articles/{ap.name}"
        cm = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"', t)
        if cm and cm.group(1).strip() != self_url:
            continue

        h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        title_m = re.search(r"<title>(.*?)</title>", t, re.S)
        if h1_m:
            raw_title = html_lib.unescape(re.sub(r"<[^>]+>", "", h1_m.group(1))).strip()
        elif title_m:
            raw_title = html_lib.unescape(title_m.group(1).split("｜サウなお宿")[0]).strip()
        else:
            raw_title = ap.stem

        dm = re.search(r'<meta\b[^>]*name="description"[^>]*content="([^"]*)"', t)
        meta_desc = html_lib.unescape(dm.group(1)).strip() if dm else ""

        blurb = blurb_map.get(ap.name)
        chosen_desc = shorten_article_desc(blurb[1] if (blurb and blurb[1]) else meta_desc)
        cat = categorize_canonical_article(ap.name, raw_title, blurb)

        canonical_articles.append(
            {
                "fname": ap.name,
                "url": self_url,
                "title": raw_title,
                "desc": chosen_desc,
                "category": cat,
            }
        )

    cat_order = ["予算・目的から選ぶ", "選び方・入り方ガイド", "エリア深掘り", "特集"]
    # index.html #read 掲載順を優先しつつ未掲載の正規記事も末尾に漏らさず並べる
    idx_order = list(blurb_map.keys())
    order_rank = {fn: i for i, fn in enumerate(idx_order)}

    grouped: dict[str, list[dict[str, str]]] = {c: [] for c in cat_order}
    for art in sorted(canonical_articles, key=lambda a: (order_rank.get(a["fname"], 9999), a["fname"])):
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
    articles_index_written = prev_txt != articles_index_html
    if articles_index_written:
        out_path.write_text(articles_index_html, encoding="utf-8")

    # sitemap.xml に https://saunaoyado.com/articles/ を冪等追加
    sm_path = ROOT / "sitemap.xml"
    sm_t = sm_path.read_text(encoding="utf-8")
    orig_sm = sm_t
    articles_hub_loc = "https://saunaoyado.com/articles/"
    if f"<loc>{articles_hub_loc}</loc>" not in sm_t:
        entry = f"<url><loc>{articles_hub_loc}</loc><lastmod>2026-12-08</lastmod><priority>0.7</priority></url>\n"
        if "<loc>https://saunaoyado.com/search/</loc>" in sm_t:
            sm_t = re.sub(
                r"(<url><loc>https://saunaoyado\.com/search/</loc>.*?</url>\n?)",
                r"\1" + entry,
                sm_t,
                count=1,
            )
        else:
            sm_t = sm_t.replace("</urlset>", entry + "</urlset>")
    sitemap_updated = sm_t != orig_sm
    if sitemap_updated:
        sm_path.write_text(sm_t, encoding="utf-8")

    return {
        "articles_index_written": articles_index_written,
        "canonical_articles_listed": total_arts,
        "by_category": {c: len(grouped[c]) for c in cat_order},
        "sitemap_updated": sitemap_updated,
        "in_sitemap": f"<loc>{articles_hub_loc}</loc>" in sm_t,
    }


# ==============================================================================
# validate_site.py への Round 5 機械検査追加（二重エスケープ・不実PR表記・トップ見出し件数・/articles/）
# ==============================================================================
VALIDATE_ROUND5_BLOCK = """# agy-round5-checks:start
# 14. Round 5 回帰防止検査 (2026-12-08 追加):
# - HTML本文の二重エスケープ (&amp;amp; 等) および facilities.json / JSON-LD 文字列内の &amp; 残存が 0 件であること
# - アフィリエイトリンクが0本のページに「※この記事はアフィリエイト広告を含みます。」が残っていないこと
# - トップページ #read の .read-cat 見出し件数（N本）が直下の実カード数と一致すること
# - articles/index.html が実在し、sitemap.xml に https://saunaoyado.com/articles/ が含まれること
_DOUBLE_ENT_RE = re.compile(r"&amp;(?:amp|lt|gt|quot|#\\d+|#x[0-9a-fA-F]+);")
_AFF_MARKERS = ("a8mat", "px.a8.net", "valuecommerce.com", "afl.rakuten.co.jp", "moshimo.com", "linksynergy.com")
for _f_item in facs:
    for _fk, _fv in _f_item.items():
        if isinstance(_fv, str) and "&amp;" in _fv:
            errors.append(f"facilities.json:{_f_item['slug']}.{_fk}: HTMLエスケープ文字列 &amp; が混入しています")
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    t_noscript = re.sub(r"<(script|style)[^>]*>.*?</\\1>", "", t, flags=re.S | re.I)
    if _DOUBLE_ENT_RE.search(t_noscript):
        errors.append(f"{rel}: HTML本文に二重エスケープ (&amp;amp; 等) が残存しています")
    for _ldm in re.finditer(r'<script type="application/ld\\+json">(.*?)</script>', t, re.S):
        if "&amp;" in _ldm.group(1):
            errors.append(f"{rel}: JSON-LD 内に &amp; が残存しています")
    if p.name not in ("TEMPLATE-hotel.html", "disclosure.html") and "※この記事はアフィリエイト広告を含みます。" in t:
        _has_aff = False
        for _am in re.finditer(r"<a\\b([^>]*)>", t, re.I):
            _at = _am.group(1)
            if any(_mk in _at for _mk in _AFF_MARKERS) or re.search(r'\\brel\\s*=\\s*["\\\'][^"\\\']*\\bsponsored\\b', _at, re.I):
                _has_aff = True
                break
        if not _has_aff:
            errors.append(f"{rel}: アフィリエイトリンクが0本なのにPR表記が残存しています")
_idx_t = texts.get(ROOT / "index.html", "")
_rs = _idx_t.find('<h2 id="read">')
_re = _idx_t.find('<section class="closing', _rs + 10) if _rs != -1 else -1
if _rs != -1 and _re != -1:
    _rchunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', _idx_t[_rs:_re])
    for _rci in range(1, len(_rchunks), 2):
        _rh = _rchunks[_rci]
        _rb = _rchunks[_rci + 1] if _rci + 1 < len(_rchunks) else ""
        _rm = re.search(r"（(\\d+)本）", _rh)
        _rcards = len(re.findall(r'<div class="card\\b', _rb))
        if _rm and int(_rm.group(1)) != _rcards:
            errors.append(f"index.html: {_rh} の件数 ({_rm.group(1)}) != 実カード数 ({_rcards})")
if not (ROOT / "articles" / "index.html").exists():
    errors.append("articles/index.html が存在しません (/articles/ が404になります)")
_sm_txt = (ROOT / "sitemap.xml").read_text(encoding="utf-8") if (ROOT / "sitemap.xml").exists() else ""
if "<loc>https://saunaoyado.com/articles/</loc>" not in _sm_txt:
    errors.append("sitemap.xml に https://saunaoyado.com/articles/ が含まれていません")
# agy-round5-checks:end
"""


def update_validate_site_checks() -> bool:
    vp = ROOT / "validate_site.py"
    if not vp.exists():
        return False
    vt = vp.read_text(encoding="utf-8")
    orig = vt
    if "# agy-round5-checks:start" in vt:
        vt = re.sub(
            r"# agy-round5-checks:start.*?# agy-round5-checks:end\n?",
            lambda _: VALIDATE_ROUND5_BLOCK,
            vt,
            flags=re.S,
        )
    else:
        anchor = 'print(f"検査: 掲載{PAGES}軒'
        assert anchor in vt, "validate_site.py anchor not found"
        vt = vt.replace(anchor, VALIDATE_ROUND5_BLOCK + "\n" + anchor, 1)
    if vt != orig:
        vp.write_text(vt, encoding="utf-8")
        return True
    return False


def main() -> int:
    aff_before = snapshot_affiliates()

    res1_2 = apply_fix1_and_fix2_css()
    res3 = apply_fix3_double_escapes()
    res4 = apply_fix4_restore_three_hotels()
    res5 = apply_fix5_pr_disclosure()
    res6 = apply_fix6()
    res7 = apply_fix7_articles_index()
    val_updated = update_validate_site_checks()

    verify_affiliates_preserved(aff_before)

    report = {
        "fix1_and_fix2_css": res1_2,
        "fix3_double_escapes": res3,
        "fix4_three_hotels": res4,
        "fix5_pr_disclosure": res5,
        "fix6_top_sameas_samepref": res6,
        "fix7_articles_index": res7,
        "validate_site_updated": val_updated,
        "affiliate_links_preserved": True,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
