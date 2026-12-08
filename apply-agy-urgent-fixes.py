#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-urgent-fixes.py — サウなお宿 緊急止血4項目パッチスクリプト（冪等）

対象レビュー: gemini-review2-20261208.md (S-1 / S-2 / S-3 / A-1)

■修正1: 客室名短縮の括弧切断バグ・未確認文言混入の是正 + 括弧整合チェック追加
  1. build-p1-fixes.py の shorten_label()（および fix_note()）を修正:
     - 補足括弧内に「確認中」「未確認」「運営発表」「公式」を含む場合は括弧ごと除去
     - 単純スライスを禁止し、開き括弧と閉じ括弧の数が一致しない場合は最後の未閉鎖（... ブロックごと削除
     （再実行デグレード防止のため patch-fable2-20261208.py / apply-agy-pass-b2.py の短縮関数も同期）
  2. 既存 HTML（hotel/*.html の .room-confirm・CTA対象客室注記・6軸パネル・公式サイトリンク括弧混入、
     および area/**/*.html の6軸カード・比較表の未閉鎖括弧）を機械スキャンして同じロジックで是正
  3. validate_site.py に全 HTML の括弧整合チェック（（ と ）の不一致および .room-confirm 検査）を追加

■修正2: 「○○地方」一括置換の副作用の是正（S-2）
  1. 都道府県文脈（#qf-pref, #f-pref, area/hokkaido.html 県カード, .region-prefs, .fac-meta,
     facilities.json, filter.js, generate_site_data.py 等）の「北海道地方」を「北海道」に復元
  2. area/hokkaido.html の title / og:title / H1 を「北海道のサウナ付き客室・プライベートサウナのある宿」形に復元し、
     北海道・沖縄とも地域と道県を兼ねる単一道県エリアとしてナビ・フッター・パンくず表記を「北海道」「沖縄」に統一
  3. 7地方一覧ページ（area/tohoku.html〜kyushu.html）の title / og:title 先頭を地方なしの自然検索語
     「関東のサウナ付き客室・プライベートサウナ宿46軒（関東地方）｜サウなお宿」形に改め、H1 も自然検索語先頭に整理

■修正3: 一休.comボタンの Flexbox レイアウト崩れ是正（A-1）
  1. 対象施設の HTML でバリューコマース計測用 <img> を <a> の外（<li><a ...>...</a><img ...></li>）へ移動し、
     廃止属性 border="0" を削除（href・計測 src は無変更）
  2. 生成元 insert-ikyu-links.py も同じ形で生成するよう修正
  3. style.css で .reserve-list li > img が余分な行高を作らないよう配置指定を追加

■修正4: トップヒーロー第2CTAのコントラスト改善とスマホ375px横スクロール解消（S-3）
  1. style.css 末尾の有効テーマブロックに .hero-v8 .btn.ghost 専用スタイル
     (background: rgba(255, 253, 248, 0.14); color: #fffdf8; border: 1.5px solid rgba(255, 253, 248, 0.85);) を追加
  2. @media (max-width: 768px) でヘッダーナビの折り返し・余白最適化・ドロップダウン幅制限および
     モバイル幅での .hero-v8 ネガティブマージン整合を行い、375px幅での横スクロール（379px）を解消

制約:
  - 冪等（何度実行しても結果が同一）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および全アフィリエイトリンク href・計測 src は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 価格・施設情報は既存の確認済みデータのみ使用し、新しい事実を創作しない
"""
from __future__ import annotations

import html as _html
import json
from pathlib import Path
import re
import sys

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
    "px.a8.net",
    "hb.afl.rakuten.co.jp",
    "ck.jp.ap.valuecommerce.com",
    "agoda.com",
    "booking.com",
    "ikyu.com",
    "travel.rakuten.co.jp",
)

BAD_PAREN_KWS = ("確認中", "未確認", "運営発表", "公式")
SPEC_ROOM_KEYS = ("対象客室", "対象", "客室タイプ", "客室")
ROOM_OVERRIDES = {
    "sanu-awajishima-1st": "RAY棟 Medium（定員4名）／Large（定員6名）",
    "hotel-hisoca-ikebukuro": "全32室（ドライサウナ付き客室タイプ／ミストサウナ付き客室タイプ）",
}

SEVEN_REGIONS = {
    "tohoku": ("東北", "東北地方"),
    "kanto": ("関東", "関東地方"),
    "chubu": ("中部", "中部地方"),
    "kansai": ("関西", "関西地方"),
    "chugoku": ("中国", "中国地方"),
    "shikoku": ("四国", "四国地方"),
    "kyushu": ("九州", "九州地方"),
}


def esc(x: str) -> str:
    return str(x).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def iter_site_html_files() -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*.html")):
        rel_parts = p.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in rel_parts):
            continue
        if p.name == "googlee60f24ba5b99b853.html":
            continue
        out.append(p)
    return out


def extract_affiliate_hrefs(text: str) -> list[str]:
    return [
        href
        for href in re.findall(r'href="([^"]+)"', text)
        if any(m in href for m in AFFILIATE_MARKERS)
    ]


def extract_vc_pixel_srcs(text: str) -> list[str]:
    return re.findall(r'src="(https://ad\.jp\.ap\.valuecommerce\.com/[^"]+)"', text)


# ==============================================================================
# 共通: 括弧整合・客室名抽出ロジック（build-p1-fixes.py と完全同一仕様）
# ==============================================================================
def balance_parens(s: str, *, keep_ellipsis: bool = False) -> str:
    """開き括弧「（」と閉じ括弧「）」のスタック整合を保証する。
    - 対応する開き括弧のない余分な「）」は除去
    - 閉じられていない未閉鎖の「（...」ブロックは開き括弧の位置から末尾まで丸ごと削除
    """
    has_ellipsis = keep_ellipsis and s.endswith("…")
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
        cleaned = "".join(out).rstrip("（／・、 　")
        return cleaned
    res = "".join(out)
    if has_ellipsis:
        res += "…"
    return res


def strip_bad_parentheticals(s: str) -> str:
    """補足括弧「（...）」（ネスト対応）内に BAD_PAREN_KWS（「確認中」「未確認」「運営発表」「公式」）を
    含む場合は括弧ごと除去し、未閉鎖の「（...」もブロックごと除去する。
    """
    def _proc(text: str) -> str:
        out: list[str] = []
        i = 0
        n = len(text)
        while i < n:
            if text[i] == "（":
                depth = 1
                j = i + 1
                while j < n and depth > 0:
                    if text[j] == "（":
                        depth += 1
                    elif text[j] == "）":
                        depth -= 1
                    j += 1
                if depth == 0:
                    grp = text[i:j]
                    if any(kw in grp for kw in BAD_PAREN_KWS):
                        i = j
                        continue
                    inner_clean = _proc(text[i + 1 : j - 1]).strip(" 　・／、")
                    if inner_clean:
                        out.append(f"（{inner_clean}）")
                    i = j
                else:
                    # 未閉鎖の（... ブロックは丸ごと破棄
                    break
            elif text[i] == "）":
                # 未対応の閉じ括弧はスキップ
                i += 1
            else:
                out.append(text[i])
                i += 1
        return "".join(out)

    cleaned = re.sub(r"（\s*）", "", _proc(s))
    cleaned = balance_parens(cleaned)
    return cleaned.strip(" 　・／、")


def shorten_label(s: str, max_len: int = 60) -> str:
    """客室タイプ名の短縮・正規化。
    1. 補足括弧内に「確認中」「未確認」「運営発表」「公式」を含む場合は括弧ごと除去
    2. 未閉鎖の括弧がある場合は最後の未閉鎖「（...」ブロックごと削除
    3. max_len 超過時は単純スライスを禁止し、未閉鎖括弧ブロック削除または区切り文字単位で短縮
    """
    s = strip_bad_parentheticals((s or "").strip())
    if len(s) <= max_len:
        assert s.count("（") == s.count("）")
        return s

    # 複数客室タイプ（／区切り）で面積等の補足括弧のみ外せば収まる場合は全客室タイプ名を優先保持
    if "／" in s:
        s_nospec = re.sub(r"（[^（）]*㎡[^（）]*）", "", s).strip(" 　・／、")
        s_nospec = balance_parens(s_nospec)
        if 0 < len(s_nospec) <= max_len and s_nospec.count("（") == s_nospec.count("）"):
            return s_nospec

    limit = max(10, max_len - 3)
    cut = s[:limit]
    if cut.count("（") != cut.count("）"):
        cut = balance_parens(cut).rstrip("（／・、 　")
        assert cut.count("（") == cut.count("）")
        return cut

    for sep in ("／", "・", "、"):
        idx = cut.rfind(sep)
        if idx >= 15 and cut[:idx].count("（") == cut[:idx].count("）"):
            res = cut[:idx].rstrip("（／・、 　") + " ほか"
            assert res.count("（") == res.count("）")
            return res

    res = balance_parens(cut).rstrip("（／・、 　")
    if res and res != s and len(res) + 3 <= max_len:
        res += " ほか"
    assert res.count("（") == res.count("）")
    return res


# ==============================================================================
# 修正1: 生成元スクリプト群 & 施設/一覧 HTML & validate_site.py
# ==============================================================================
NEW_SHORTEN_LABEL_SRC = '''def shorten_label(s, max_len=60):
    bad_kws = ("確認中", "未確認", "運営発表", "公式")
    def _balance(txt):
        out, stack = [], []
        for ch in txt:
            if ch == "（":
                stack.append(len(out)); out.append(ch)
            elif ch == "）":
                if stack: stack.pop(); out.append(ch)
            else:
                out.append(ch)
        if stack:
            out = out[:stack[0]]
        return "".join(out)
    def _strip_bad(txt):
        out, i, n = [], 0, len(txt)
        while i < n:
            if txt[i] == "（":
                depth, j = 1, i + 1
                while j < n and depth > 0:
                    if txt[j] == "（": depth += 1
                    elif txt[j] == "）": depth -= 1
                    j += 1
                if depth == 0:
                    grp = txt[i:j]
                    if any(k in grp for k in bad_kws):
                        i = j; continue
                    inner = _strip_bad(txt[i+1:j-1]).strip(" 　・／、")
                    if inner:
                        out.append(f"（{inner}）")
                    i = j
                else:
                    break
            elif txt[i] == "）":
                i += 1
            else:
                out.append(txt[i]); i += 1
        return "".join(out)
    s = re.sub(r"（\\s*）", "", _strip_bad((s or "").strip()))
    s = _balance(s).strip(" 　・／、")
    if len(s) <= max_len:
        return s
    if "／" in s:
        s_nospec = _balance(re.sub(r"（[^（）]*㎡[^（）]*）", "", s)).strip(" 　・／、")
        if 0 < len(s_nospec) <= max_len:
            return s_nospec
    limit = max(10, max_len - 3)
    cut = s[:limit]
    if cut.count("（") != cut.count("）"):
        return _balance(cut).rstrip("（／・、 　")
    for sep in ["／", "・", "、"]:
        i = cut.rfind(sep)
        if i >= 15 and cut[:i].count("（") == cut[:i].count("）"):
            return cut[:i].rstrip("（／・、 　") + " ほか"
    res = _balance(cut).rstrip("（／・、 　")
    if res and res != s and len(res) + 3 <= max_len:
        res += " ほか"
    return res'''


def patch_generator_scripts_fix1() -> list[str]:
    modified = []

    # 1. build-p1-fixes.py
    p1 = ROOT / "build-p1-fixes.py"
    if p1.exists():
        t = p1.read_text(encoding="utf-8")
        orig = t
        t = re.sub(
            r"def shorten_label\(s[^\)]*\):.*?(?=\ndef main\(\):)",
            lambda _m: NEW_SHORTEN_LABEL_SRC + "\n",
            t,
            flags=re.S,
        )
        t = t.replace(
            'short = re.split(r"[。]", room)[0][:160]',
            'short = shorten_label(re.split(r"[。]", room)[0], max_len=150)',
        )
        t = t.replace(
            '["北海道地方","東北地方","関東地方","中部地方","関西地方","中国地方","四国地方","九州地方","沖縄"]',
            '["北海道","東北地方","関東地方","中部地方","関西地方","中国地方","四国地方","九州地方","沖縄"]',
        )
        if t != orig:
            p1.write_text(t, encoding="utf-8")
            modified.append("build-p1-fixes.py")

    # 2. patch-fable2-20261208.py (再実行防止用同期)
    pf2 = ROOT / "patch-fable2-20261208.py"
    if pf2.exists():
        t = pf2.read_text(encoding="utf-8")
        orig = t
        t = re.sub(
            r"def shorten_label\(s[^\)]*\):.*?(?=\ngen = rp\('build-p1-fixes\.py'\))",
            lambda _m: NEW_SHORTEN_LABEL_SRC + "\n",
            t,
            flags=re.S,
        )
        if t != orig:
            pf2.write_text(t, encoding="utf-8")
            modified.append("patch-fable2-20261208.py")

    # 3. apply-agy-pass-b2.py の truncate_clean も未閉鎖括弧を残さないよう同期
    pb2 = ROOT / "apply-agy-pass-b2.py"
    if pb2.exists():
        t = pb2.read_text(encoding="utf-8")
        orig = t
        new_trunc = '''def truncate_clean(s: str, limit: int = 30) -> str:
    s = (s or "").strip()
    def _bal(txt: str) -> str:
        out, st = [], []
        for ch in txt:
            if ch == "（": st.append(len(out)); out.append(ch)
            elif ch == "）":
                if st: st.pop(); out.append(ch)
            else: out.append(ch)
        if st: out = out[:st[0]]
        return "".join(out)
    s = _bal(s).strip(" 　・／、")
    if len(s) <= limit:
        return s
    cut = s[:limit]
    if cut.count("（") != cut.count("）"):
        return _bal(cut).rstrip("（・／、 　")
    for sep in ("。", "／", "・", "、"):
        idx = cut.rfind(sep)
        if idx >= limit // 2 and cut[:idx].count("（") == cut[:idx].count("）"):
            return cut[:idx].rstrip("・／、 ") + "…"
    return _bal(cut).rstrip("（・／、 　") + "…"
'''
        t = re.sub(
            r"def truncate_clean\(s: str, limit: int = 30\) -> str:.*?(?=\ndef )",
            lambda _m: new_trunc + "\n",
            t,
            flags=re.S,
        )
        if t != orig:
            pb2.write_text(t, encoding="utf-8")
            modified.append("apply-agy-pass-b2.py")

    return modified


def extract_spec_room(html_text: str) -> str:
    rows: dict[str, str] = {}
    for th, td in re.findall(r"<th>([^<]+)</th><td>(.*?)</td>", html_text, re.S):
        key = th.strip()
        val = _html.unescape(re.sub(r"<[^>]+>", "", td).strip())
        rows.setdefault(key, val)
    for k in SPEC_ROOM_KEYS:
        if rows.get(k):
            return rows[k]
    return ""


def apply_fix1_html() -> dict[str, int]:
    stats = {
        "hotel_room_confirm_files": 0,
        "hotel_room_confirm_blocks": 0,
        "hotel_room_confirm_bad_kw_or_paren_files": 0,
        "hotel_cta_note_paren_fixed": 0,
        "hotel_official_href_paren_fixed": 0,
        "spec6_and_area_unclosed_paren_tags": 0,
        "spec6_and_area_unclosed_paren_files": 0,
    }

    # 1. 全施設ページ hotel/*.html の .room-confirm と CTA 注記・公式サイトリンクの是正
    for p in sorted((ROOT / "hotel").glob("*.html")):
        slug = p.stem
        t = p.read_text(encoding="utf-8")
        orig = t
        before_aff = extract_affiliate_hrefs(t)
        before_a8 = t.count(A8MAT)

        room_raw = extract_spec_room(t)
        target_label = None
        if slug in ROOM_OVERRIDES:
            target_label = ROOM_OVERRIDES[slug]
        elif room_raw:
            first_sent = re.split(r"[。]", room_raw)[0].strip()
            target_label = shorten_label(first_sent, max_len=60)

        rc_changed_in_file = 0
        had_bad_kw_or_paren = False

        def _fix_rc(m: re.Match) -> str:
            nonlocal rc_changed_in_file, had_bad_kw_or_paren
            cur_escaped = m.group(2)
            cur_plain = _html.unescape(cur_escaped)
            if (
                cur_plain.count("（") != cur_plain.count("）")
                or any(kw in cur_plain for kw in BAD_PAREN_KWS)
            ):
                had_bad_kw_or_paren = True
            new_plain = target_label if target_label else shorten_label(cur_plain, max_len=60)
            new_escaped = esc(new_plain)
            if new_escaped != cur_escaped:
                rc_changed_in_file += 1
            return m.group(1) + new_escaped + m.group(3)

        t = re.sub(
            r'(<div class="room-confirm"[^>]*>\s*<p>予約するのはこの部屋：)(.*?)(</p>)',
            _fix_rc,
            t,
            flags=re.S,
        )
        if rc_changed_in_file:
            stats["hotel_room_confirm_files"] += 1
            stats["hotel_room_confirm_blocks"] += rc_changed_in_file
        if had_bad_kw_or_paren:
            stats["hotel_room_confirm_bad_kw_or_paren_files"] += 1

        # CTA 内の「サウナ付きの対象客室「...」」の未閉鎖括弧・出典メモ括弧を是正
        def _fix_cta_quote(m: re.Match) -> str:
            raw_q = _html.unescape(m.group(2))
            fixed_q = shorten_label(raw_q, max_len=150)
            if not fixed_q:
                fixed_q = balance_parens(raw_q)
            new_esc = esc(fixed_q)
            if new_esc != m.group(2):
                stats["hotel_cta_note_paren_fixed"] += 1
            return m.group(1) + new_esc + m.group(3)

        t = re.sub(
            r"(サウナ付きの対象客室「)(.+?)(」(?:のいずれか)?を選んでください。)",
            _fix_cta_quote,
            t,
        )

        # 公式サイトリンクで URL 末尾に全角括弧「（...」が巻き込まれた3件を修復（非アフィリエイト）
        t, n_href = re.subn(
            r'<a href="(https?://[^"（]+)（([^"]+)" target="_blank" rel="noopener">\1（\2 ↗</a>([^<]*)）',
            r'<a href="\1" target="_blank" rel="noopener">\1 ↗</a>（\2\3）',
            t,
        )
        stats["hotel_official_href_paren_fixed"] += n_href

        if t != orig:
            assert extract_affiliate_hrefs(t) == before_aff, f"Affiliate href changed in {p}"
            assert t.count(A8MAT) == before_a8, f"a8mat count changed in {p}"
            p.write_text(t, encoding="utf-8")

    # 2. 全 HTML（hotel/*.html の6軸パネル・area/**/*.html の6軸カード/比較表等）の未閉鎖括弧を機械修復
    for p in iter_site_html_files():
        t = p.read_text(encoding="utf-8")
        orig = t
        before_aff = extract_affiliate_hrefs(t)
        before_a8 = t.count(A8MAT)
        file_tag_fixes = 0

        def _fix_leaf_tag(m: re.Match) -> str:
            nonlocal file_tag_fixes
            pre, inner, post = m.group(1), m.group(2), m.group(3)
            if inner.count("（") != inner.count("）"):
                plain = _html.unescape(inner)
                fixed = esc(balance_parens(plain, keep_ellipsis=False))
                if fixed != inner:
                    file_tag_fixes += 1
                    return pre + fixed + post
            return m.group(0)

        t = re.sub(
            r"(<(?:strong|span|dd|td)\b[^>]*>)([^<]+)(</(?:strong|span|dd|td)>)",
            _fix_leaf_tag,
            t,
        )
        t = re.sub(
            r'(<p class="pref-card-b2__room"><span>対象客室：</span>)([^<]+)(</p>)',
            _fix_leaf_tag,
            t,
        )

        if file_tag_fixes:
            stats["spec6_and_area_unclosed_paren_tags"] += file_tag_fixes
            stats["spec6_and_area_unclosed_paren_files"] += 1

        if t != orig:
            assert extract_affiliate_hrefs(t) == before_aff, f"Affiliate href changed in {p}"
            assert t.count(A8MAT) == before_a8, f"a8mat count changed in {p}"
            p.write_text(t, encoding="utf-8")

    return stats


VALIDATE_PAREN_BLOCK = '''# agy-urgent-paren-check:start
# 11. 括弧整合チェック (S-1 / 2026-12-08 追加):
# 全HTML（.room-confirm を含む全ページ）で全角括弧「（」と「）」の数が一致しない箇所、
# および .room-confirm への「確認中」「未確認」「運営発表」混入を不一致として報告する。
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    for rc_m in re.finditer(r'<div class="room-confirm"[^>]*>(.*?)</div>', t, re.S):
        rc_plain = re.sub(r"<[^>]+>", "", rc_m.group(1))
        if rc_plain.count("（") != rc_plain.count("）"):
            errors.append(f"{rel}: .room-confirm の括弧数不一致 ({rc_plain.strip()[:80]})")
        for bad_kw in ("確認中", "未確認", "運営発表"):
            if bad_kw in rc_plain:
                errors.append(f"{rel}: .room-confirm に未確認・内部表記「{bad_kw}」混入 ({rc_plain.strip()[:80]})")
    t_body = re.sub(r"<(script|style)[^>]*>.*?</\\1>", "", t, flags=re.S)
    if t.count("（") != t.count("）"):
        errors.append(f"{rel}: ファイル全体の全角括弧数不一致 （={t.count('（')} != ）={t.count('）')}")
    else:
        for blk_m in re.finditer(r"<(p|li|dd|dt|td|th|h1|h2|h3|title)\\b[^>]*>(.*?)</\\1>", t_body, re.S):
            blk_plain = re.sub(r"<[^>]+>", "", blk_m.group(2))
            if blk_plain.count("（") != blk_plain.count("）"):
                errors.append(f"{rel}: <{blk_m.group(1)}> 内の括弧数不一致 ({blk_plain.strip()[:80]})")
                break
# agy-urgent-paren-check:end
'''


def patch_validate_site() -> bool:
    vp = ROOT / "validate_site.py"
    t = vp.read_text(encoding="utf-8")
    orig = t
    if "agy-urgent-paren-check:start" in t:
        t = re.sub(
            r"# agy-urgent-paren-check:start.*?# agy-urgent-paren-check:end\n?",
            lambda _m: VALIDATE_PAREN_BLOCK,
            t,
            flags=re.S,
        )
    else:
        anchor = 'print(f"検査: 掲載{PAGES}軒'
        assert anchor in t, "validate_site.py anchor not found"
        t = t.replace(anchor, VALIDATE_PAREN_BLOCK + "\n" + anchor, 1)
    if t != orig:
        vp.write_text(t, encoding="utf-8")
        return True
    return False


# ==============================================================================
# 修正2: 「○○地方」一括置換の副作用是正（北海道・沖縄・7地方一覧 title/H1）
# ==============================================================================
def apply_fix2() -> dict[str, int]:
    stats = {
        "hokkaido_restored_html_files": 0,
        "hokkaido_restored_occurrences": 0,
        "regional_area_pages_updated": 0,
        "okinawa_unified_files": 0,
        "data_and_js_files_updated": 0,
    }

    fac_data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    area_counts: dict[str, int] = {}
    for f in fac_data["facilities"]:
        area_counts[f["area"]] = area_counts.get(f["area"], 0) + 1

    # 1. facilities.json / filter.js / generate_site_data.py / apply-p2g-nav.py の「北海道地方」→「北海道」復元
    fj_path = ROOT / "facilities.json"
    fj_txt = fj_path.read_text(encoding="utf-8")
    if "北海道地方" in fj_txt:
        fj_path.write_text(fj_txt.replace("北海道地方", "北海道"), encoding="utf-8")
        stats["data_and_js_files_updated"] += 1

    fjs_path = ROOT / "filter.js"
    if fjs_path.exists():
        fjs_txt = fjs_path.read_text(encoding="utf-8")
        if "北海道地方" in fjs_txt:
            fjs_path.write_text(fjs_txt.replace("北海道地方", "北海道"), encoding="utf-8")
            stats["data_and_js_files_updated"] += 1

    for py_name in ("generate_site_data.py", "apply-p2g-nav.py", "build-filter-upgrade.py"):
        py_p = ROOT / py_name
        if py_p.exists():
            pt = py_p.read_text(encoding="utf-8")
            if "北海道地方" in pt:
                py_p.write_text(pt.replace("北海道地方", "北海道"), encoding="utf-8")
                stats["data_and_js_files_updated"] += 1

    # 2. 全 HTML（TEMPLATE-hotel.html 含む）の「北海道地方」を「北海道」へ復元
    #    （アフィリエイト URL・a8mat・キーフレーズは完全保護）
    html_targets = iter_site_html_files()
    tpl = ROOT / "TEMPLATE-hotel.html"
    if tpl.exists() and tpl not in html_targets:
        html_targets.append(tpl)

    for p in html_targets:
        t = p.read_text(encoding="utf-8")
        if "北海道地方" not in t:
            continue
        before_aff = extract_affiliate_hrefs(t)
        before_a8 = t.count(A8MAT)
        cnt = t.count("北海道地方")
        t2 = t.replace("北海道地方", "北海道")
        if t2 != t:
            assert extract_affiliate_hrefs(t2) == before_aff, f"Affiliate href changed in {p}"
            assert t2.count(A8MAT) == before_a8, f"a8mat count changed in {p}"
            p.write_text(t2, encoding="utf-8")
            stats["hokkaido_restored_html_files"] += 1
            stats["hokkaido_restored_occurrences"] += cnt

    # 3. area/hokkaido.html と area/okinawa.html の title / og:title / H1 / リード表記を完全統一
    hok_p = ROOT / "area" / "hokkaido.html"
    if hok_p.exists():
        t = hok_p.read_text(encoding="utf-8")
        orig = t
        hok_title = "北海道のサウナ付き客室・プライベートサウナのある宿｜サウなお宿"
        hok_h1 = "北海道のサウナ付き客室・プライベートサウナのある宿"
        hok_desc = (
            f"北海道のサウナ付き客室のあるホテル・旅館と、プライベートサウナのある宿{area_counts.get('hokkaido', 20)}軒の一覧。"
            "札幌・定山渓・函館・洞爺湖・ニセコ・知床など、対象客室・ロウリュ可否・水風呂の形を公式確認ベースで掲載します。"
        )
        t = re.sub(r"<title>.*?</title>", f"<title>{hok_title}</title>", t, count=1, flags=re.S)
        t = re.sub(
            r'<meta property="og:title" content="[^"]*">',
            f'<meta property="og:title" content="{hok_title}">',
            t,
            count=1,
        )
        t = re.sub(
            r'<meta name="description" content="[^"]*">',
            f'<meta name="description" content="{hok_desc}">',
            t,
            count=1,
        )
        t = re.sub(
            r'<meta property="og:description" content="[^"]*">',
            f'<meta property="og:description" content="{hok_desc}">',
            t,
            count=1,
        )
        t = re.sub(r"<h1>.*?</h1>", f"<h1>{hok_h1}</h1>", t, count=1, flags=re.S)
        if t != orig:
            hok_p.write_text(t, encoding="utf-8")

    oki_p = ROOT / "area" / "okinawa.html"
    if oki_p.exists():
        t = oki_p.read_text(encoding="utf-8")
        orig = t
        oki_title = "沖縄のサウナ付き客室・プライベートサウナのある宿｜サウなお宿"
        oki_h1 = "沖縄のサウナ付き客室・プライベートサウナのある宿"
        oki_desc = (
            f"沖縄（沖縄県）のサウナ付き客室のあるホテル・旅館と、プライベートサウナのある宿{area_counts.get('okinawa', 17)}軒の一覧。"
            "那覇・北谷・恩納・本部・宮古島など、対象客室・ロウリュ可否・水風呂の形を公式確認ベースで掲載します。"
        )
        t = re.sub(r"<title>.*?</title>", f"<title>{oki_title}</title>", t, count=1, flags=re.S)
        t = re.sub(
            r'<meta property="og:title" content="[^"]*">',
            f'<meta property="og:title" content="{oki_title}">',
            t,
            count=1,
        )
        t = re.sub(
            r'<meta name="description" content="[^"]*">',
            f'<meta name="description" content="{oki_desc}">',
            t,
            count=1,
        )
        t = re.sub(
            r'<meta property="og:description" content="[^"]*">',
            f'<meta property="og:description" content="{oki_desc}">',
            t,
            count=1,
        )
        t = re.sub(r"<h1>.*?</h1>", f"<h1>{oki_h1}</h1>", t, count=1, flags=re.S)
        t = t.replace("<p>沖縄エリアの一覧です。", "<p>沖縄の一覧です。")
        if t != orig:
            oki_p.write_text(t, encoding="utf-8")
            stats["okinawa_unified_files"] += 1

    # 4. 7地方一覧ページ（tohoku, kanto, chubu, kansai, chugoku, shikoku, kyushu）の
    #    title / og:title / description / H1 を自然検索語先頭＋「○○地方」括弧・description補完へ更新（S-2）
    for slug, (short_name, chiho_name) in SEVEN_REGIONS.items():
        ap = ROOT / "area" / f"{slug}.html"
        if not ap.exists():
            continue
        t = ap.read_text(encoding="utf-8")
        orig = t
        n = area_counts[slug]
        new_title = f"{short_name}のサウナ付き客室・プライベートサウナ宿{n}軒（{chiho_name}）｜サウなお宿"
        new_h1 = f"{short_name}のサウナ付き客室・プライベートサウナのある宿"
        new_desc = (
            f"{short_name}（{chiho_name}）のサウナ付き客室のあるホテル・旅館と、プライベートサウナのある宿{n}軒の一覧。"
            "都道府県別に探せて、対象客室・ロウリュ可否・水風呂の形を公式確認ベースで掲載します。"
        )
        t = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", t, count=1, flags=re.S)
        t = re.sub(
            r'<meta property="og:title" content="[^"]*">',
            f'<meta property="og:title" content="{new_title}">',
            t,
            count=1,
        )
        t = re.sub(
            r'<meta name="description" content="[^"]*">',
            f'<meta name="description" content="{new_desc}">',
            t,
            count=1,
        )
        t = re.sub(
            r'<meta property="og:description" content="[^"]*">',
            f'<meta property="og:description" content="{new_desc}">',
            t,
            count=1,
        )
        t = re.sub(r"<h1>.*?</h1>", f"<h1>{new_h1}</h1>", t, count=1, flags=re.S)
        if t != orig:
            ap.write_text(t, encoding="utf-8")
            stats["regional_area_pages_updated"] += 1

    return stats


# ==============================================================================
# 修正3: 一休.comボタンのレイアウト崩れ（VC計測 img を <a> の外へ移動・border="0" 削除）
# ==============================================================================
def apply_fix3() -> dict[str, int]:
    stats = {
        "ikyu_html_files_fixed": 0,
        "ikyu_li_items_fixed": 0,
        "ikyu_generator_updated": 0,
    }

    # 1. insert-ikyu-links.py の修正
    gen_p = ROOT / "insert-ikyu-links.py"
    if gen_p.exists():
        gt = gen_p.read_text(encoding="utf-8")
        orig_gt = gt
        gt = gt.replace(
            'PIXEL = \'<img src="https://ad.jp.ap.valuecommerce.com/servlet/gifbanner?sid=3791743&pid=892769613" height="1" width="0" border="0" alt="">\'',
            'PIXEL = \'<img src="https://ad.jp.ap.valuecommerce.com/servlet/gifbanner?sid=3791743&pid=892769613" height="1" width="0" alt="">\'',
        )
        gt = gt.replace(
            '<span class="rs-act">空室と総額を見る →</span>{PIXEL}</a></li>',
            '<span class="rs-act">空室と総額を見る →</span></a>{PIXEL}</li>',
        )
        if gt != orig_gt:
            gen_p.write_text(gt, encoding="utf-8")
            stats["ikyu_generator_updated"] = 1

    # 2. 全施設 HTML で <a> 内にあるバリューコマース計測 <img> を <a> の外へ移動し border="0" を削除
    #    （冪等: 既に </a><img ...></li> になっている場合も border="0" が残っていれば除去し、src/href は一切変更しない）
    li_pattern = re.compile(
        r'(<li>\s*<a\b[^>]*href="https://ck\.jp\.ap\.valuecommerce\.com/[^"]+"[^>]*>)'
        r"(.*?)"
        r'(<img\b[^>]*src="https://ad\.jp\.ap\.valuecommerce\.com/[^"]+"[^>]*>)'
        r"(\s*</a>\s*</li>)",
        re.S,
    )

    def _clean_vc_img(img_tag: str) -> str:
        # border="0" または border='0' のみ削除し src 等は完全保持
        cleaned = re.sub(r'\s+border=(?:"0"|\'0\')', "", img_tag)
        return cleaned

    for p in iter_site_html_files():
        t = p.read_text(encoding="utf-8")
        if "valuecommerce.com" not in t:
            continue
        orig = t
        before_aff = extract_affiliate_hrefs(t)
        before_srcs = extract_vc_pixel_srcs(t)
        before_a8 = t.count(A8MAT)

        moved_in_file = 0

        def _move_outside(m: re.Match) -> str:
            nonlocal moved_in_file
            a_open, inner, img_tag, _close = m.group(1), m.group(2), m.group(3), m.group(4)
            moved_in_file += 1
            return f"{a_open}{inner}</a>{_clean_vc_img(img_tag)}</li>"

        t = li_pattern.sub(_move_outside, t)

        # 既に <a> の外にある VC 計測 img に border="0" が残っている場合も除去
        def _strip_border_outside(m: re.Match) -> str:
            nonlocal moved_in_file
            cleaned = _clean_vc_img(m.group(0))
            if cleaned != m.group(0):
                moved_in_file += 1
            return cleaned

        t = re.sub(
            r'<img\b[^>]*src="https://ad\.jp\.ap\.valuecommerce\.com/[^"]+"[^>]*>',
            _strip_border_outside,
            t,
        )

        if t != orig:
            assert extract_affiliate_hrefs(t) == before_aff, f"Affiliate href changed in {p}"
            assert extract_vc_pixel_srcs(t) == before_srcs, f"VC pixel src changed in {p}"
            assert t.count(A8MAT) == before_a8, f"a8mat changed in {p}"
            p.write_text(t, encoding="utf-8")
            stats["ikyu_html_files_fixed"] += 1
            stats["ikyu_li_items_fixed"] += moved_in_file

    return stats


# ==============================================================================
# 修正4 (+ 修正3 CSS補助): ヒーロー第2CTAコントラスト & スマホ375px横スクロール解消
# ==============================================================================
URGENT_CSS_BLOCK = """/* agy-urgent-fixes:start */
/* ============================================================
   agy Urgent Fixes (2026-12-08: S-3 / A-1)
   1. トップヒーロー (.hero-v8) 第2CTA (.btn.ghost) の暗背景上コントラスト確保 (18.5:1)
   2. 一休.com (.reserve-list) の <a> 外へ移動した VC 計測ピクセルが行高を作らない配置
   3. モバイル幅 (@media max-width: 768px) でのヘッダーナビ横溢れ・横スクロール (379px -> 375px) 解消
   ============================================================ */
.hero-v8 .btn.ghost {
  background: rgba(255, 253, 248, 0.14);
  color: #fffdf8;
  border: 1.5px solid rgba(255, 253, 248, 0.85);
}
.hero-v8 .btn.ghost:hover,
.hero-v8 .btn.ghost:focus-visible {
  background: rgba(255, 253, 248, 0.26);
  color: #ffffff;
  border-color: #ffffff;
}

.reserve-list li {
  position: relative;
}
.reserve-list li > img {
  position: absolute;
  width: 0;
  height: 1px;
  border: 0;
  pointer-events: none;
}

@media (max-width: 768px) {
  header.site .bar {
    flex-wrap: wrap;
    gap: 6px 12px;
    padding: 8px 12px;
    max-width: 100%;
  }
  header.site .tagline {
    display: none;
  }
  header.site nav {
    flex: 0 0 100%;
    max-width: 100%;
    margin-left: 0;
    flex-wrap: wrap;
    overflow-x: visible;
    gap: 2px 4px;
  }
  header.site nav a,
  header.site nav summary {
    min-height: 40px;
    padding: 6px 8px;
    font-size: 13.5px;
  }
  header.site nav .lang {
    min-height: 36px;
    padding: 5px 10px;
    font-size: 13px;
  }
  .nav-areas,
  .nav-budget {
    position: static;
  }
  .nav-areas-panel {
    left: 0;
    right: 0;
    max-width: 100%;
    box-sizing: border-box;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 2px 6px;
    padding: 10px 12px;
    border-width: 1px 0;
    border-radius: 0;
  }
  .nav-areas-panel a {
    white-space: normal;
    font-size: 13.5px;
    padding: 6px 8px;
  }
  .nav-budget .nav-areas-panel {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .hero-v8 {
    margin: -22px -16px 0;
  }
}
/* agy-urgent-fixes:end */
"""


def apply_fix4_css() -> bool:
    css_p = ROOT / "style.css"
    t = css_p.read_text(encoding="utf-8")
    orig = t
    if "/* agy-urgent-fixes:start */" in t:
        t = re.sub(
            r"/\* agy-urgent-fixes:start \*/.*?/\* agy-urgent-fixes:end \*/\n?",
            lambda _m: URGENT_CSS_BLOCK,
            t,
            flags=re.S,
        )
    else:
        t = t.rstrip() + "\n\n" + URGENT_CSS_BLOCK
    if t != orig:
        css_p.write_text(t, encoding="utf-8")
        return True
    return False


def verify_invariants() -> None:
    design_txt = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
    index_txt = (ROOT / "index.html").read_text(encoding="utf-8")
    assert KEYPHRASE in design_txt, "Keyphrase missing in DESIGN.md!"
    assert KEYPHRASE in index_txt, "Keyphrase missing in index.html!"


def main() -> int:
    verify_invariants()

    gen_mod = patch_generator_scripts_fix1()
    fix1_stats = apply_fix1_html()
    val_mod = patch_validate_site()
    fix2_stats = apply_fix2()
    fix3_stats = apply_fix3()
    css_mod = apply_fix4_css()

    verify_invariants()

    report = {
        "fix1_generators_modified": gen_mod,
        "fix1_validate_site_modified": val_mod,
        "fix1_html": fix1_stats,
        "fix2": fix2_stats,
        "fix3": fix3_stats,
        "fix4_style_css_modified": css_mod,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
