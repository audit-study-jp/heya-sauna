#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-round4-fixes.py — サウなお宿 Round 4 修正パッチスクリプト（冪等）

対象レビュー: gemini-review3-20261208.md
修正項目（重要度順・全5件）:
  ■修正1: filter.js のネストコメント構文エラー（Uncaught SyntaxError）解消 + 生成元同期
  ■修正2: 公式サイト href への全角文字混入（50施設）の機械修復 + 生成元修正 + validate_site.py 検査追加
  ■修正3: 施設ページ FV6軸パネル（.hotel-spec6-panel）の「確認中」非表示化（確認済み2軸未満はパネル非表示）+ 生成元同期
  ■修正4: OTAリンク0施設の「準備中」内部文言除去・div 閉じ忘れ全件修復・#reserve の正直な公式サイト導線化（公式URL未確認施設は #reserve 非出力）
  ■修正5: /search/ フィルタバー（.search-bar）のモバイル（max-width: 768px）非スティッキー化（PC表示維持）

制約遵守:
  - 冪等（何度再実行しても同一結果となり壊れない）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および全アフィリエイトリンク href・VC計測ピクセル src は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 価格・施設情報は既存の確認済みデータのみ使用し、新しい事実やリンクを創作しない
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

EXCLUDE_DIRS = {
    "preview",
    "build",
    "critical-review-20261206",
    "critical-review-20261207-astra",
    "critical-review-20261207-fable",
}

AFFILIATE_REDIRECT_HOSTS = (
    "px.a8.net",
    "hb.afl.rakuten.co.jp",
    "ck.jp.ap.valuecommerce.com",
)

# 公式サイトURLとして扱わない外部ニュース配信・OTA・クラファン等の第三者ドメイン
NON_OFFICIAL_SITE_HOSTS = (
    "mapion.co.jp",
    "jiji.com",
    "tokyo-np.co.jp",
    "prtimes.jp",
    "ikyu.com",
    "rakuten.com",
    "agoda.com",
    "booking.com",
    "airbnb.com",
    "airbnb.jp",
    "makuake.com",
    "tomaribi.jp",
)

ASCII_HTTP_URL_PREFIX_RE = re.compile(
    r"^(https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+)(.*)$",
    re.S,
)

SVG_ICONS = {
    "place": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M3 8.5L10 3l7 5.5V17H3V8.5zm5 8.5v-5h4v5"/></svg>',
    "loyly": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M7 15c-1.5-2.5 1.5-4 .5-6.5-.7-1.6-1.5-2.3-1-4M11 15c-1.5-2.5 1.5-4 .5-6.5-.7-1.6-1.5-2.3-1-4M15 15c-1.2-2 1.2-3.2.4-5.2"/></svg>',
    "water": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M10 3.2c2.8 3.6 5 6.2 5 8.8a5 5 0 0 1-10 0c0-2.6 2.2-5.2 5-8.8z"/></svg>',
    "outdoor": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M3 9h10.5a2.5 2.5 0 1 0-2.2-3.7M3 12.5h12.5a2 2 0 1 1-1.8 2.9M3 16h7"/></svg>',
    "pair": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><circle cx="7.5" cy="6.8" r="2.3" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="13" cy="7.3" r="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="M3.5 16c0-2.4 1.8-4 4-4s4 1.6 4 4M12 16c.2-1.9 1.5-3.3 3.3-3.3 1.2 0 2.2.7 2.7 1.8"/></svg>',
    "room": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><rect x="3.5" y="4.5" width="13" height="11" rx="1.8" fill="none" stroke="currentColor" stroke-width="1.7"/><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M7 9.5h6M7 12.5h4"/></svg>',
}


def esc(x: object) -> str:
    return html_lib.escape(str(x), quote=True)


def has_non_ascii(s: str) -> bool:
    return any(ord(ch) > 127 for ch in s)


def iter_site_html_files() -> list[Path]:
    out: list[Path] = []
    for p in sorted(ROOT.rglob("*.html")):
        rel_parts = p.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in rel_parts):
            continue
        out.append(p)
    return out


def extract_affiliate_hrefs(text: str) -> list[str]:
    res: list[str] = []
    for m in re.finditer(r"<a\b([^>]*)>", text, re.I):
        attrs = m.group(1)
        hm = re.search(r'href="([^"]+)"', attrs)
        if not hm:
            continue
        href = hm.group(1)
        if any(h in href for h in AFFILIATE_REDIRECT_HOSTS) or re.search(r'\brel="[^"]*\bsponsored\b', attrs):
            res.append(href)
    return res


def extract_vc_pixel_srcs(text: str) -> list[str]:
    return re.findall(r'src="(https://ad\.jp\.ap\.valuecommerce\.com/[^"]+)"', text)


def balance_parens(s: str) -> str:
    """全角括弧「（」「）」の開閉整合を保証する。未閉鎖の「（...」は開き括弧位置から末尾まで削除。"""
    s = (s or "").strip()
    has_ellipsis = s.endswith("…")
    core = s[:-1] if has_ellipsis else s
    out: list[str] = []
    stack: list[int] = []
    for ch in core:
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
        return "".join(out).rstrip("（／・、 　")
    res = "".join(out)
    if has_ellipsis:
        res += "…"
    return res


# ==============================================================================
# ■修正1: filter.js のネストコメント構文エラー解消 + 生成元スクリプト同期
# ==============================================================================
def apply_fix1_filter_js() -> dict[str, object]:
    stats: dict[str, object] = {
        "filter_js_fixed": False,
        "generators_fixed": [],
    }

    fjs = ROOT / "filter.js"
    if fjs.exists():
        t = fjs.read_text(encoding="utf-8")
        orig = t
        # 外側ブロックコメント /* ... */ 内部で /* agy-pass-b2-filter-v1 */ がコメントを閉じていた不具合を修正
        t = t.replace("/* agy-pass-b2-filter-v1 */", "* agy-pass-b2-filter-v1")
        if t != orig:
            fjs.write_text(t, encoding="utf-8")
            stats["filter_js_fixed"] = True

    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        gt = gt.replace("/* agy-pass-b2-filter-v1 */", "* agy-pass-b2-filter-v1")
        gt = gt.replace(
            "var AREA_LABEL = { hokkaido: '北海道地方',",
            "var AREA_LABEL = { hokkaido: '北海道',",
        )
        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")
            stats["generators_fixed"].append("apply-agy-pass-b2.py")

    return stats


# ==============================================================================
# ■修正2: 公式サイト href への全角文字混入修復 + 生成元修正 + validate_site.py 検査追加
# ==============================================================================
def is_valid_restored_http_url(url: str) -> bool:
    if not url or has_non_ascii(url):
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


def repair_related_links_html(html_text: str) -> tuple[str, int, int, int]:
    """ページ内の href 全角文字混入を修復し、関連リンク内の未リンク公式URLがあればASCII範囲のみでリンク化する。
    戻り値: (更新後HTML, 修復した壊れhref数, リンク解除フォールバック数, 新規リンク化数)
    """
    repaired = 0
    unlinked_fallback = 0
    newly_linked = 0

    # 1. 関連リンク内のベタ書き公式URL（公式発表ページ: https://... 等）をASCII URI文字のみでリンク化
    def _linkify_plain_li(m: re.Match) -> str:
        nonlocal newly_linked
        prefix = m.group(1).strip()
        url = m.group(2).strip()
        tail = m.group(3) or ""
        if not is_valid_restored_http_url(url):
            return m.group(0)
        newly_linked += 1
        return f'<li>{prefix}: <a href="{url}" target="_blank" rel="noopener">{url} ↗</a>{tail}</li>'

    def _patch_rel_ul(um: re.Match) -> str:
        head, ul_inner, foot = um.group(1), um.group(2), um.group(3)
        ul_inner = re.sub(
            r"<li>(公式サイト|公式予約ページ|公式発表ページ|公式ページ|公式):\s*(https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+)([^<]*)</li>",
            _linkify_plain_li,
            ul_inner,
        )
        return head + ul_inner + foot

    html_text = re.sub(
        r"(<h2>関連リンク</h2>\s*<ul>)(.*?)(</ul>)",
        _patch_rel_ul,
        html_text,
        flags=re.S,
    )

    # 2. <a ... href="...">...</a> のうち href に非ASCII（全角文字等）が含まれるものを機械スキャンして修復
    def _fix_anchor(am: re.Match) -> str:
        nonlocal repaired, unlinked_fallback
        pre_attrs, href_val, post_attrs, inner_html = (
            am.group(1),
            am.group(2),
            am.group(3),
            am.group(4),
        )
        if not has_non_ascii(href_val):
            return am.group(0)
        # アフィリエイトリンクは一切変更しない安全ガード
        if any(h in href_val for h in AFFILIATE_REDIRECT_HOSTS) or "sponsored" in (pre_attrs + post_attrs):
            return am.group(0)

        m_ascii = ASCII_HTTP_URL_PREFIX_RE.match(href_val)
        if m_ascii:
            clean_url = m_ascii.group(1)
            leaked_tail = m_ascii.group(2)
            plain_inner = re.sub(r"<[^>]+>", "", inner_html)
            # 表示テキスト側に同じクリーンURLが含まれていることを確認できた場合のみ復元
            if is_valid_restored_http_url(clean_url) and (
                clean_url in plain_inner or html_lib.unescape(clean_url) in html_lib.unescape(plain_inner)
            ):
                repaired += 1
                new_inner = inner_html
                if leaked_tail and leaked_tail in new_inner:
                    new_inner = new_inner.replace(leaked_tail, "", 1)
                    new_inner = re.sub(r"\s+↗", " ↗", new_inner)
                return f'<a{pre_attrs}href="{clean_url}"{post_attrs}>{new_inner}</a>{leaked_tail}'

        # 既存表示テキスト等から確実に復元できない場合は推測でURLを作らずテキスト表記に戻す
        unlinked_fallback += 1
        plain_fallback = re.sub(r"\s*↗\s*$", "", re.sub(r"<[^>]+>", "", inner_html)).strip()
        return plain_fallback

    html_text = re.sub(
        r'<a(\b[^>]*?\s)href="([^"]*)"([^>]*)>(.*?)</a>',
        _fix_anchor,
        html_text,
        flags=re.S,
    )
    return html_text, repaired, unlinked_fallback, newly_linked


NEW_LINKIFY_RELATED_LINKS_SRC = '''def linkify_related_links(rel_block: str) -> str:
    """関連リンク内の公式URLをASCII URI許容文字のみでリンク化し、全角括弧等のhref混入を修復・防止する（冪等）。"""
    def _repair_existing(am: re.Match) -> str:
        pre, href_val, post, inner = am.group(1), am.group(2), am.group(3), am.group(4)
        if not any(ord(ch) > 127 for ch in href_val):
            return am.group(0)
        mm = re.match(r"^(https?://[A-Za-z0-9._~:/?#\\[\\]@!$&'()*+,;=%-]+)(.*)$", href_val, re.S)
        if mm:
            clean_url, leaked = mm.group(1), mm.group(2)
            new_inner = inner.replace(leaked, "", 1) if leaked in inner else inner
            new_inner = re.sub(r"\\s+↗", " ↗", new_inner)
            return f'<a{pre}href="{clean_url}"{post}>{new_inner}</a>{leaked}'
        return re.sub(r"\\s*↗\\s*$", "", re.sub(r"<[^>]+>", "", inner)).strip()

    rel_block = re.sub(
        r'<a(\\b[^>]*?\\s)href="([^"]*)"([^>]*)>(.*?)</a>',
        _repair_existing,
        rel_block,
        flags=re.S,
    )

    def _repl(m: re.Match) -> str:
        prefix = m.group(1).strip()
        url = m.group(2).strip()
        tail = m.group(3) or ""
        return f'<li>{prefix}: <a href="{url}" target="_blank" rel="noopener">{url} ↗</a>{tail}</li>'

    return re.sub(
        r"<li>(公式サイト|公式予約ページ|公式発表ページ|公式ページ|公式):\\s*(https?://[A-Za-z0-9._~:/?#\\[\\]@!$&'()*+,;=%-]+)([^<]*)</li>",
        _repl,
        rel_block,
    )
'''

VALIDATE_ROUND4_BLOCK = '''# agy-round4-checks:start
# 13. href 全角・非ASCII文字混入検査 & div 開閉整合検査 & 内部「準備中」メモ露出検査 (Round 4 / 2026-12-08 追加):
# - 全HTMLの href 属性値に全角文字（（）、・、日本語等）が含まれていたら不一致とする
# - 全HTMLで <div> と </div> の開閉数が一致しない箇所があれば不一致とする
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    t_no_comment = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t_no_script = re.sub(r"<(script|style)[^>]*>.*?</\\1>", "", t_no_comment, flags=re.S | re.I)
    for hm in re.finditer(r"""\\bhref\\s*=\\s*(?:"([^"]*)"|'([^']*)')""", t_no_script, re.I):
        href_val = hm.group(1) if hm.group(1) is not None else hm.group(2)
        if any(ord(ch) > 127 for ch in href_val):
            errors.append(f"{rel}: href 属性値に全角・非ASCII文字が含まれています ({href_val[:90]})")
    div_opens = len(re.findall(r"<div\\b[^>]*>", t_no_script, re.I))
    div_closes = len(re.findall(r"</div\\s*>", t_no_script, re.I))
    if div_opens != div_closes:
        errors.append(f"{rel}: <div> 開閉数不一致 (<div={div_opens} != </div>={div_closes})")
    if str(rel).startswith("hotel/") and "agodaリンクは準備中" in t_no_script:
        errors.append(f"{rel}: 内部文言「agodaリンクは準備中」が残存しています")
# agy-round4-checks:end
'''


def apply_fix2_official_hrefs() -> dict[str, object]:
    stats: dict[str, object] = {
        "hotel_files_repaired": 0,
        "hotel_hrefs_repaired": 0,
        "hotel_hrefs_unlinked_fallback": 0,
        "hotel_plain_urls_linked": 0,
        "template_placeholders_fixed": 0,
        "generator_fixed": False,
        "validate_site_updated": False,
    }

    # 1. 全施設ページ (hotel/*.html) を機械スキャンして修復
    for hp in sorted((ROOT / "hotel").glob("*.html")):
        t = hp.read_text(encoding="utf-8")
        new_t, rep_n, unl_n, lnk_n = repair_related_links_html(t)
        if new_t != t:
            hp.write_text(new_t, encoding="utf-8")
        if rep_n > 0:
            stats["hotel_files_repaired"] += 1
            stats["hotel_hrefs_repaired"] += rep_n
        stats["hotel_hrefs_unlinked_fallback"] += unl_n
        stats["hotel_plain_urls_linked"] += lnk_n

    # 2. TEMPLATE-hotel.html の href="../area/{{エリアslug}}.html" を ASCII プレースホルダへ修正
    tpl = ROOT / "TEMPLATE-hotel.html"
    if tpl.exists():
        tt = tpl.read_text(encoding="utf-8")
        orig_tt = tt
        tt, n_tpl = re.subn(r'href="\.\./area/\{\{エリアslug\}\}\.html"', 'href="../area/{{area_slug}}.html"', tt)
        if tt != orig_tt:
            tpl.write_text(tt, encoding="utf-8")
            stats["template_placeholders_fixed"] = n_tpl

    # 3. 生成元 apply-agy-pass-b2.py の linkify_related_links() を修正
    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        gt = re.sub(
            r"def linkify_related_links\(rel_block: str\) -> str:.*?(?=\nFEATURE_H2_SET\s*=)",
            lambda _: NEW_LINKIFY_RELATED_LINKS_SRC + "\n\n",
            gt,
            flags=re.S,
        )
        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")
            stats["generator_fixed"] = True

    # 4. validate_site.py に href 全角文字混入検査（＋ div 開閉整合検査）を追加
    vp = ROOT / "validate_site.py"
    if vp.exists():
        vt = vp.read_text(encoding="utf-8")
        orig_vt = vt
        if "# agy-round4-checks:start" in vt:
            vt = re.sub(
                r"# agy-round4-checks:start.*?# agy-round4-checks:end\n?",
                lambda _: VALIDATE_ROUND4_BLOCK,
                vt,
                flags=re.S,
            )
        else:
            anchor = 'print(f"検査: 掲載{PAGES}軒'
            assert anchor in vt, "validate_site.py anchor not found"
            vt = vt.replace(anchor, VALIDATE_ROUND4_BLOCK + "\n" + anchor, 1)
        if vt != orig_vt:
            vp.write_text(vt, encoding="utf-8")
            stats["validate_site_updated"] = True

    return stats


# ==============================================================================
# ■修正3: FV6軸パネルの「確認中」非表示化（確認済み2軸未満はパネル自体を非出力）+ 生成元同期
# ==============================================================================
def confirmed_pair_swim_label(f: dict) -> str:
    """第5軸（2人利用・衣類）で確認済みの事実（サウナ2名同時利用可 / 水着着用）のみを返す。未確認なら空文字。"""
    parts: list[str] = []
    if f.get("sauna_pair_ok"):
        parts.append("サウナ2名同時利用可")
    swim = (f.get("swimwear_note") or "").strip()
    if swim and "確認中" not in swim and "未確認" not in swim:
        parts.append(swim)
    return "・".join(parts)


def is_confirmed_axis_value(val: str, status: str | None = None) -> bool:
    v = (val or "").strip()
    if not v:
        return False
    if status is not None and status == "unknown":
        return False
    if "確認中" in v or "未確認" in v:
        return False
    return True


def build_clean_spec6_panel(f: dict) -> tuple[str, int]:
    """確認済みの軸のみを含むFVパネルHTMLを生成する。確認済み軸が2未満の場合はパネル自体を出さない。"""
    place_val = balance_parens(f.get("sauna_place_label") or "")
    loyly_val = balance_parens(f.get("loyly_axis_label") or "")
    water_val = balance_parens(f.get("water_axis_label") or "")
    outdoor_val = balance_parens(f.get("outdoor_axis_label") or "")
    pair_val = balance_parens(confirmed_pair_swim_label(f))
    room_val = balance_parens(f.get("target_room_axis_label") or "")

    candidates = [
        ("place", "設置形態", place_val, is_confirmed_axis_value(place_val)),
        ("loyly", "ロウリュ", loyly_val, is_confirmed_axis_value(loyly_val, f.get("loyly_status"))),
        ("water", "水風呂", water_val, is_confirmed_axis_value(water_val, f.get("water_status"))),
        ("outdoor", "外気浴", outdoor_val, is_confirmed_axis_value(outdoor_val, f.get("outdoor_status"))),
        ("pair", "2人利用・衣類", pair_val, is_confirmed_axis_value(pair_val)),
        ("room", "対象客室条件", room_val, is_confirmed_axis_value(room_val)),
    ]

    badges: list[str] = []
    for icon_key, label, val, ok in candidates:
        if not ok:
            continue
        badges.append(
            f'<div class="hs6-badge">'
            f'<span class="hs6-badge__head">{SVG_ICONS[icon_key]}<span class="hs6-badge__k">{esc(label)}</span></span>'
            f'<strong class="hs6-badge__v">{esc(val)}</strong>'
            f'</div>'
        )

    if len(badges) < 2:
        # 2軸未満はパネル自体を出さない（再実行位置保持用の空コメントのみ残す）
        return ("<!-- agy-b2-spec6:start --><!-- agy-b2-spec6:end -->", len(badges))

    panel_html = (
        "<!-- agy-b2-spec6:start -->"
        f'<section class="hotel-spec6-panel hotel-spec6-panel--c{len(badges)}" data-spec-visual data-spec6-panel aria-label="サウナスペック早見パネル">'
        '<div class="hotel-spec6-grid">'
        + "".join(badges)
        + "</div></section>"
        "<!-- agy-b2-spec6:end -->"
    )
    return (panel_html, len(badges))


NEW_BUILD_HOTEL_SPEC6_PANEL_SRC = '''def build_hotel_spec6_panel(f: dict) -> str:
    """ファーストビュー（H1直下）のサウナスペック早見パネルを生成する（確認済み軸のみ表示、2軸未満は非表示）。"""
    def _ok(val: str, st: str | None = None) -> bool:
        v = (val or "").strip()
        if not v or (st is not None and st == "unknown"):
            return False
        return ("確認中" not in v) and ("未確認" not in v)

    pair_parts: list[str] = []
    if f.get("sauna_pair_ok"):
        pair_parts.append("サウナ2名同時利用可")
    swim = (f.get("swimwear_note") or "").strip()
    if swim and "確認中" not in swim and "未確認" not in swim:
        pair_parts.append(swim)
    pair_val = "・".join(pair_parts)

    axes = [
        ("place", "設置形態", f.get("sauna_place_label", ""), _ok(f.get("sauna_place_label", ""))),
        ("loyly", "ロウリュ", f.get("loyly_axis_label", ""), _ok(f.get("loyly_axis_label", ""), f.get("loyly_status"))),
        ("water", "水風呂", f.get("water_axis_label", ""), _ok(f.get("water_axis_label", ""), f.get("water_status"))),
        ("outdoor", "外気浴", f.get("outdoor_axis_label", ""), _ok(f.get("outdoor_axis_label", ""), f.get("outdoor_status"))),
        ("pair", "2人利用・衣類", pair_val, _ok(pair_val)),
        ("room", "対象客室条件", f.get("target_room_axis_label", ""), _ok(f.get("target_room_axis_label", ""))),
    ]
    badges = []
    for icon_key, label, val, is_ok in axes:
        if not is_ok:
            continue
        badges.append(
            f'<div class="hs6-badge">'
            f'<span class="hs6-badge__head">{SVG_ICONS[icon_key]}<span class="hs6-badge__k">{esc(label)}</span></span>'
            f'<strong class="hs6-badge__v">{esc(val)}</strong>'
            f'</div>'
        )
    if len(badges) < 2:
        return "<!-- agy-b2-spec6:start --><!-- agy-b2-spec6:end -->"
    return (
        "<!-- agy-b2-spec6:start -->"
        f'<section class="hotel-spec6-panel hotel-spec6-panel--c{len(badges)}" data-spec-visual data-spec6-panel aria-label="サウナスペック早見パネル">'
        '<div class="hotel-spec6-grid">'
        + "".join(badges)
        + "</div></section>"
        "<!-- agy-b2-spec6:end -->"
    )
'''


def apply_fix3_spec6_panels() -> dict[str, object]:
    stats: dict[str, object] = {
        "hotel_panels_updated": 0,
        "panels_rendered": 0,
        "panels_hidden_lt2": 0,
        "hidden_lt2_slugs": [],
        "facilities_json_synced": False,
        "generator_fixed": False,
    }

    fac_path = ROOT / "facilities.json"
    data = json.loads(fac_path.read_text(encoding="utf-8"))
    orig_json_txt = fac_path.read_text(encoding="utf-8")

    # facilities.json 内の軸ラベルも未閉鎖括弧が残らないよう整合させ、pair_swim_axis_label も確認済み仕様へ同期
    for f in data["facilities"]:
        for key in ("sauna_place_label", "sauna_axis_label", "loyly_axis_label", "water_axis_label", "outdoor_axis_label", "target_room_axis_label", "price_axis_label"):
            if isinstance(f.get(key), str):
                f[key] = balance_parens(f[key])
        f["pair_swim_axis_label"] = confirmed_pair_swim_label(f)

    new_json_txt = json.dumps(data, ensure_ascii=False, indent=1)
    if new_json_txt != orig_json_txt:
        fac_path.write_text(new_json_txt, encoding="utf-8")
        stats["facilities_json_synced"] = True

    fac_by_slug = {f["slug"]: f for f in data["facilities"]}

    for hp in sorted((ROOT / "hotel").glob("*.html")):
        slug = hp.stem
        f = fac_by_slug.get(slug)
        if not f:
            continue
        t = hp.read_text(encoding="utf-8")
        orig = t
        panel_html, n_axes = build_clean_spec6_panel(f)
        if n_axes < 2:
            stats["panels_hidden_lt2"] += 1
            stats["hidden_lt2_slugs"].append(slug)
        else:
            stats["panels_rendered"] += 1

        if "<!-- agy-b2-spec6:start -->" in t:
            t = re.sub(
                r"<!-- agy-b2-spec6:start -->.*?<!-- agy-b2-spec6:end -->",
                lambda _: panel_html,
                t,
                count=1,
                flags=re.S,
            )
        if t != orig:
            hp.write_text(t, encoding="utf-8")
            stats["hotel_panels_updated"] += 1

    # 生成元 apply-agy-pass-b2.py の build_hotel_spec6_panel() も同じ仕様へ更新
    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        gt = re.sub(
            r"def build_hotel_spec6_panel\(f: dict\) -> str:.*?(?=\ndef score_scene_stage\()",
            lambda _: NEW_BUILD_HOTEL_SPEC6_PANEL_SRC + "\n\n",
            gt,
            flags=re.S,
        )
        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")
            stats["generator_fixed"] = True

    return stats


# ==============================================================================
# ■修正4: OTAリンク0施設の「準備中」除去・div 閉じ忘れ全件修復・正直な公式サイト導線設置
# ==============================================================================
def extract_confirmed_official_url(html_text: str, reserve_inner: str) -> str | None:
    """施設ページ内の既存データから、確認済み公式サイト（または公式直予約ページ）URLのみを取得する。
    プレスリリース配信サイト・外部OTA・クラファン・URLなし施設は None を返す（推測・捏造は一切しない）。
    """
    def _is_official_candidate(url: str, context_note: str = "") -> bool:
        if not is_valid_restored_http_url(url):
            return False
        host = urlparse(url).netloc.lower()
        if any( host == bad or host.endswith("." + bad) for bad in NON_OFFICIAL_SITE_HOSTS ):
            return False
        if any(h in host for h in AFFILIATE_REDIRECT_HOSTS):
            return False
        if any(kw in context_note for kw in ("公式発表", "運営受託の発表", "プレスリリース", "ホスト提供情報")):
            # chillnn 等の公式直予約ページは許容、ニュース発表記事は除外
            if "chillnn.com" not in host:
                return False
        return True

    # 1. 既に #reserve 内に非アフィリエイトの公式サイトボタンが存在する場合
    for href in re.findall(r'href="(https?://[^"]+)"', reserve_inner):
        if _is_official_candidate(href):
            return href

    # 2. 関連リンク内の「公式サイト:」「公式予約ページ:」「公式ページ:」「公式:」から取得
    rel_m = re.search(r"<h2>関連リンク</h2>\s*<ul>(.*?)</ul>", html_text, re.S)
    if rel_m:
        for li in re.findall(r"<li>(.*?)</li>", rel_m.group(1), re.S):
            m_li = re.match(r"\s*(公式サイト|公式予約ページ|公式ページ|公式):\s*(.*)$", li, re.S)
            if not m_li:
                continue
            rest = m_li.group(2)
            hm = re.search(r'href="(https?://[^"]+)"', rest)
            if not hm:
                continue
            url = hm.group(1)
            plain_note = re.sub(r"<[^>]+>", "", rest).replace(url, "").replace("↗", "").strip()
            if _is_official_candidate(url, plain_note):
                return url

    return None


def count_div_balance(html_text: str) -> tuple[int, int]:
    t_no_comment = re.sub(r"<!--.*?-->", "", html_text, flags=re.S)
    t_no_script = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t_no_comment, flags=re.S | re.I)
    opens = len(re.findall(r"<div\b[^>]*>", t_no_script, re.I))
    closes = len(re.findall(r"</div\s*>", t_no_script, re.I))
    return opens, closes


ARTICLE_PENDING_REPLACEMENTS = [
    ("なお、この宿のagoda予約リンクは準備中です。", ""),
    ("この宿のagoda予約リンクは準備中です。", ""),
    ("なお、この施設は当サイトからの予約リンクが準備中のため、", ""),
    ("agodaの予約リンクも準備中です。", ""),
    ("agodaの予約リンクは準備中のため、", ""),
]


def apply_fix4_reserve_and_divs() -> dict[str, object]:
    stats: dict[str, object] = {
        "non_ota_hotels_total": 0,
        "non_ota_official_cta_set": 0,
        "non_ota_reserve_removed_no_official": 0,
        "non_ota_removed_slugs": [],
        "hotel_div_mismatches_fixed": 0,
        "area_div_mismatches_fixed": 0,
        "index_closing_section_restored": False,
        "reader_pages_pending_text_removed": 0,
        "template_pending_text_removed": False,
        "generators_fixed": [],
        "remaining_div_mismatch_files": [],
    }

    # 1. 施設ページ (hotel/*.html): OTAリンク0施設の #reserve 是正＋「準備中」除去＋cta-slot 閉じ忘れ修復
    reserve_re = re.compile(
        r'<section class="hotel-cta-b2" id="reserve"[^>]*>(.*?)</section>\n?',
        re.S,
    )
    for hp in sorted((ROOT / "hotel").glob("*.html")):
        t = hp.read_text(encoding="utf-8")
        orig = t
        before_opens, before_closes = count_div_balance(t)

        rm = reserve_re.search(t)
        if not rm:
            # 既に公式サイトURL未確認のため #reserve を非出力にした施設の再実行時カウント
            aff_anywhere = extract_affiliate_hrefs(t)
            if not aff_anywhere:
                stats["non_ota_hotels_total"] += 1
                stats["non_ota_reserve_removed_no_official"] += 1
                stats["non_ota_removed_slugs"].append(hp.stem)
            continue

        res_inner = rm.group(1)
        has_ota = bool(extract_affiliate_hrefs(res_inner))
        if has_ota:
            continue

        stats["non_ota_hotels_total"] += 1
        off_url = extract_confirmed_official_url(t, res_inner)

        if off_url:
            stats["non_ota_official_cta_set"] += 1
            rc_m = re.search(r'<div class="room-confirm"[^>]*>.*?</div>', res_inner, re.S)
            rc_line = (rc_m.group(0) + "\n") if rc_m else ""
            new_reserve = (
                '<section class="hotel-cta-b2" id="reserve" aria-label="予約と対象客室の確認">\n'
                f"{rc_line}"
                f'<div class="cta-slot"><a class="btn gold" href="{off_url}" target="_blank" rel="noopener">公式サイトで空室・料金を確認</a>'
                "<p>空室・料金は公式サイトでご確認ください。</p></div>\n"
                "</section>\n"
            )
            t = t[: rm.start()] + new_reserve + t[rm.end() :]
        else:
            stats["non_ota_reserve_removed_no_official"] += 1
            stats["non_ota_removed_slugs"].append(hp.stem)
            t = t[: rm.start()] + t[rm.end() :]

        if t != orig:
            hp.write_text(t, encoding="utf-8")
            after_opens, after_closes = count_div_balance(t)
            if before_opens != before_closes and after_opens == after_closes:
                stats["hotel_div_mismatches_fixed"] += 1

    # 2. 都道府県ページ (area/*/*.html 全47件): <!-- agy-b2-pref-compare:end --> 直後の孤立 </div> 除去
    for pf in sorted(ROOT.glob("area/*/*.html")):
        t = pf.read_text(encoding="utf-8")
        before_o, before_c = count_div_balance(t)
        if before_o != before_c:
            new_t = re.sub(
                r"(<!-- agy-b2-pref-compare:end -->)\s*</div>",
                r"\1",
                t,
                count=1,
            )
            if new_t != t:
                pf.write_text(new_t, encoding="utf-8")
                after_o, after_c = count_div_balance(new_t)
                if after_o == after_c:
                    stats["area_div_mismatches_fixed"] += 1

    # 3. トップページ (index.html): patch-fable2 が欠落させた .closing の開始タグ (<section class="closing">...<div class="closing-inner">) 復元
    idx_p = ROOT / "index.html"
    if idx_p.exists():
        it = idx_p.read_text(encoding="utf-8")
        before_o, before_c = count_div_balance(it)
        broken_closing = '<h2>次の休み、どこでととのう。</h2><p>まだ白いままの週末に、扉の向こうの静けさを、ひとつ書き込んでみませんか。</p><a class="btn gold" href="#areas">エリアから宿を探す</a></div></section>'
        restored_closing = (
            '<section class="closing"><img class="bg" src="assets/closing-real.jpg" alt="" loading="lazy">'
            '<div class="closing-inner">'
            + broken_closing
        )
        if before_o != before_c and broken_closing in it and '<section class="closing">' not in it:
            it2 = it.replace(broken_closing, restored_closing, 1)
            idx_p.write_text(it2, encoding="utf-8")
            stats["index_closing_section_restored"] = True

    # 4. 記事・県ページの本文に露出した「agodaの予約リンクは準備中」等の内部文言を除去
    for p in iter_site_html_files():
        if p.name in ("contact.html", "disclosure.html", "TEMPLATE-hotel.html"):
            continue
        t = p.read_text(encoding="utf-8")
        orig = t
        for old_s, new_s in ARTICLE_PENDING_REPLACEMENTS:
            if old_s in t:
                t = t.replace(old_s, new_s)
        if t != orig:
            p.write_text(t, encoding="utf-8")
            stats["reader_pages_pending_text_removed"] += 1

    # TEMPLATE-hotel.html のプレースホルダCTAからも「agodaの予約リンクは準備中です」「準備中（リンクなし）」を除去
    tpl = ROOT / "TEMPLATE-hotel.html"
    if tpl.exists():
        tt = tpl.read_text(encoding="utf-8")
        orig_tt = tt
        tt = re.sub(
            r'<div class="cta-slot"><div class="cta-title">agodaの予約リンクは準備中です</div>.*?<span class="cta-pending">準備中（リンクなし）</span></div>',
            '<div class="cta-slot"><a class="btn gold" href="{{official_url}}" target="_blank" rel="noopener">公式サイトで空室・料金を確認</a><p>空室・料金は公式サイトでご確認ください。</p></div>',
            tt,
            flags=re.S,
        )
        if tt != orig_tt:
            tpl.write_text(tt, encoding="utf-8")
            stats["template_pending_text_removed"] = True

    # 5. 生成元スクリプト群の再発防止修正
    for art_gen in (
        "build-article-kochi.py",
        "build-article-kumamoto.py",
        "build-article-mie.py",
        "build-article-okayama.py",
        "build-article-tokushima.py",
    ):
        gp = ROOT / art_gen
        if not gp.exists():
            continue
        gt = gp.read_text(encoding="utf-8")
        orig_gt = gt
        for old_s, new_s in ARTICLE_PENDING_REPLACEMENTS:
            gt = gt.replace(old_s, new_s)
        if gt != orig_gt:
            gp.write_text(gt, encoding="utf-8")
            stats["generators_fixed"].append(art_gen)

    pf2 = ROOT / "patch-fable2-20261208.py"
    if pf2.exists():
        gt = pf2.read_text(encoding="utf-8")
        orig_gt = gt
        gt = gt.replace(
            "start = t.find('<h2 id=\"read\">'); end = t.find('<h2', start + 10)",
            "start = t.find('<h2 id=\"read\">'); end = t.find('<section class=\"closing', start + 10)",
        )
        if gt != orig_gt:
            pf2.write_text(gt, encoding="utf-8")
            stats["generators_fixed"].append("patch-fable2-20261208.py")

    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        gt = pb2.read_text(encoding="utf-8")
        orig_gt = gt
        # (a) area/*/*.html の <!-- agy-b2-pref-compare:end --> 直後の孤立 </div> を残さない
        old_pref_sub = (
            '        if "<!-- agy-b2-pref-compare:start -->" in t:\n'
            '            t = re.sub(\n'
            '                r"<!-- agy-b2-pref-compare:start -->.*?<!-- agy-b2-pref-compare:end -->",\n'
            '                lambda _: block,\n'
            '                t,\n'
            '                count=1,\n'
            '                flags=re.S,\n'
            '            )'
        )
        new_pref_sub = (
            '        if "<!-- agy-b2-pref-compare:start -->" in t:\n'
            '            t = re.sub(\n'
            '                r"<!-- agy-b2-pref-compare:start -->.*?<!-- agy-b2-pref-compare:end -->(?:\\s*</div>)?",\n'
            '                lambda _: block,\n'
            '                t,\n'
            '                count=1,\n'
            '                flags=re.S,\n'
            '            )'
        )
        gt = gt.replace(old_pref_sub, new_pref_sub)

        # (b) cta-slot のネスト <div> で途中切断しないようバランス抽出関数に差し替え
        old_cta_extract = '    cta_slots = re.findall(r\'<div class="cta-slot"[^>]*>.*?</div>\', body, re.S)'
        new_cta_extract = (
            '    def _extract_balanced_divs(src: str, cls_name: str) -> list[str]:\n'
            '        res_divs: list[str] = []\n'
            '        for m_d in re.finditer(rf\'<div class="{re.escape(cls_name)}"[^>]*>\', src):\n'
            '            pos, depth = m_d.end(), 1\n'
            '            for tok_m in re.finditer(r"(</div\\s*>|<div\\b[^>]*>)", src[pos:], re.I):\n'
            '                if tok_m.group(1).lower().startswith("</div"):\n'
            '                    depth -= 1\n'
            '                    if depth == 0:\n'
            '                        res_divs.append(src[m_d.start() : pos + tok_m.end()])\n'
            '                        break\n'
            '                else:\n'
            '                    depth += 1\n'
            '        return res_divs\n'
            '    cta_slots = [c for c in _extract_balanced_divs(body, "cta-slot") if "準備中" not in c]'
        )
        gt = gt.replace(old_cta_extract, new_cta_extract)

        old_cta_group = (
            '    cta_group = [x for x in (room_confirm_block, cta_slot_block, price_note_block) if x]\n'
            '    if cta_group:\n'
            '        parts.append(\'<section class="hotel-cta-b2" id="reserve" aria-label="予約と対象客室の確認">\\n\' + "\\n".join(cta_group) + "\\n</section>")'
        )
        new_cta_group = (
            '    cta_group = [x for x in (room_confirm_block, cta_slot_block, price_note_block) if x]\n'
            '    if cta_slot_block and cta_group:\n'
            '        parts.append(\'<section class="hotel-cta-b2" id="reserve" aria-label="予約と対象客室の確認">\\n\' + "\\n".join(cta_group) + "\\n</section>")'
        )
        gt = gt.replace(old_cta_group, new_cta_group)

        if gt != orig_gt:
            pb2.write_text(gt, encoding="utf-8")
            stats["generators_fixed"].append("apply-agy-pass-b2.py")

    # 6. 全HTMLの div 開閉整合を最終機械スキャン
    for p in iter_site_html_files():
        o, c = count_div_balance(p.read_text(encoding="utf-8", errors="ignore"))
        if o != c:
            stats["remaining_div_mismatch_files"].append((str(p.relative_to(ROOT)), o, c))

    return stats


# ==============================================================================
# ■修正5: /search/ スティッキーバーのモバイル遮蔽是正（max-width: 768px で非スティッキー化）
# ==============================================================================
ROUND4_CSS_BLOCK = """/* agy-round4-fixes:start */
/* ============================================================
   agy Round 4 Fixes (2026-12-08)
   1. /search/ フィルタバー (.search-bar): モバイル (max-width: 768px) で position: sticky を解除し
      高さ1,228pxのバーによる画面遮蔽を解消（PC表示の sticky は現行維持）
   2. /search/ 並び替えセレクト (#f-sort): タップ領域 min-height: 44px を確保
   3. 施設ページ FVパネル (.hotel-spec6-panel): 確認済み2軸・4軸時のデスクトップ2列均等配置
   ============================================================ */
.search-bar select,
#f-sort {
  min-height: 44px;
  font-size: 15px;
  font-weight: 500;
  color: var(--ink, #2b211a);
  background: var(--surface, #fffdf8);
  border: 1px solid var(--line, #e0d2ba);
  border-radius: 4px;
  padding: 8px 36px 8px 12px;
  max-width: 100%;
  cursor: pointer;
}
.search-bar select:focus-visible,
#f-sort:focus-visible {
  outline: 2px solid var(--accent, #9e4709);
  outline-offset: 2px;
}

.hotel-spec6-panel--c2 .hotel-spec6-grid,
.hotel-spec6-panel--c4 .hotel-spec6-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

@media (max-width: 768px) {
  .filter-bar.search-bar,
  .search-bar {
    position: static;
    top: auto;
    z-index: auto;
  }
}

@media (max-width: 480px) {
  .hotel-spec6-panel--c2 .hotel-spec6-grid,
  .hotel-spec6-panel--c4 .hotel-spec6-grid {
    grid-template-columns: 1fr;
  }
}
/* agy-round4-fixes:end */
"""


def apply_fix5_mobile_search_bar() -> dict[str, object]:
    sp = ROOT / "style.css"
    t = sp.read_text(encoding="utf-8")
    orig = t
    if "/* agy-round4-fixes:start */" in t:
        t = re.sub(
            r"/\* agy-round4-fixes:start \*/.*?/\* agy-round4-fixes:end \*/\n?",
            lambda _: ROUND4_CSS_BLOCK,
            t,
            flags=re.S,
        )
    else:
        t = t.rstrip() + "\n\n" + ROUND4_CSS_BLOCK
    changed = t != orig
    if changed:
        sp.write_text(t, encoding="utf-8")
    return {"style_css_updated": changed}


# ==============================================================================
# メイン実行 & 保全アサーション
# ==============================================================================
def main() -> int:
    html_targets = iter_site_html_files()
    before_aff: dict[Path, list[str]] = {}
    before_vc: dict[Path, list[str]] = {}
    before_a8: dict[Path, int] = {}

    for p in html_targets:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        before_aff[p] = extract_affiliate_hrefs(txt)
        before_vc[p] = extract_vc_pixel_srcs(txt)
        before_a8[p] = txt.count(A8MAT)

    res1 = apply_fix1_filter_js()
    res2 = apply_fix2_official_hrefs()
    res3 = apply_fix3_spec6_panels()
    res4 = apply_fix4_reserve_and_divs()
    res5 = apply_fix5_mobile_search_bar()

    # 事後保全アサーション: アフィリエイトURL・VC計測src・a8mat・DESIGN.mdキーフレーズが1文字も変化していないことを検証
    violations: list[str] = []
    for p in html_targets:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if extract_affiliate_hrefs(txt) != before_aff[p]:
            violations.append(f"{p.relative_to(ROOT)}: アフィリエイトリンク href が変化しました")
        if extract_vc_pixel_srcs(txt) != before_vc[p]:
            violations.append(f"{p.relative_to(ROOT)}: VC計測ピクセル src が変化しました")
        if txt.count(A8MAT) != before_a8[p]:
            violations.append(f"{p.relative_to(ROOT)}: a8mat 出現数が変化しました")

    design_txt = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
    index_txt = (ROOT / "index.html").read_text(encoding="utf-8")
    if KEYPHRASE not in design_txt or KEYPHRASE not in index_txt:
        violations.append("キーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」が欠落しました")

    if res4["remaining_div_mismatch_files"]:
        violations.append(f"div 閉じ忘れ/過剰が残存: {res4['remaining_div_mismatch_files'][:5]}")

    if violations:
        for v in violations:
            print("ASSERTION FAILED:", v, file=sys.stderr)
        return 1

    summary = {
        "fix1_filter_js": res1,
        "fix2_official_hrefs": res2,
        "fix3_spec6_panels": res3,
        "fix4_reserve_and_divs": res4,
        "fix5_mobile_search_bar": res5,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
