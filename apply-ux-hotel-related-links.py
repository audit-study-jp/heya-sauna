#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-ux-hotel-related-links.py — 単位5 デザイン／UX監査（施設ページ下部「関連リンク」の重複解消と都道府県6軸比較一覧への回遊導線整備・冪等）"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
AFF_MARKERS = ("a8mat", "px.a8.net", "valuecommerce.com", "afl.rakuten.co.jp", "moshimo.com", "linksynergy.com")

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
    "大分県": "oita", "宮崎県": "miyazaki", "鹿児島県": "kagoshima",
    "沖縄県": "okinawa",
}


def extract_affs(text: str) -> tuple[list[str], int]:
    hrefs = []
    for m in re.finditer(r"<a\b([^>]*)>", text, re.I):
        at = m.group(1)
        if any(mk in at for mk in AFF_MARKERS) or re.search(r'\brel\s*=\s*["\'][^"\']*\bsponsored\b', at, re.I):
            hm = re.search(r'href=["\']([^"\']*)["\']', at, re.I)
            hrefs.append(hm.group(1) if hm else "")
    return hrefs, text.count(A8MAT)


def main() -> int:
    facs = {f["slug"]: f for f in json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))["facilities"]}

    removed_same_pref_dup = 0
    removed_rel_dup = 0
    added_pref_link = 0
    touched_files = 0

    for hp in sorted((ROOT / "hotel").glob("*.html")):
        slug = hp.stem
        f = facs.get(slug)
        if not f:
            continue
        orig = hp.read_text(encoding="utf-8")
        aff_before = extract_affs(orig)

        spm = re.search(r'<section\b[^>]*class="[^"]*\bsame-pref-hotels\b[^"]*"[^>]*>(.*?)</section>', orig, re.S | re.I)
        same_pref_hrefs = set(re.findall(r'href=["\']([^"\']+\.html)["\']', spm.group(1), re.I)) if spm else set()

        rm = re.search(r"(<h2>関連リンク</h2>\s*<ul>)(.*?)(</ul>)", orig, re.S)
        if not rm:
            continue

        ul_inner = rm.group(2)
        li_items = re.findall(r"<li\b[^>]*>.*?</li>", ul_inner, re.S)
        if not li_items:
            continue

        seen_internal_hrefs: set[str] = set()
        kept_lis: list[str] = []

        for li in li_items:
            # 公式サイト行やアフィリリンク行は無条件で保持
            if "公式サイト" in li or any(mk in li for mk in AFF_MARKERS) or "sponsored" in li:
                kept_lis.append(li)
                continue
            hrefs = re.findall(r'href=["\']([^"\']+)["\']', li)
            if len(hrefs) == 1:
                h = hrefs[0]
                if not h.startswith(("http://", "https://", "//", "mailto:", "tel:")):
                    if h in same_pref_hrefs:
                        removed_same_pref_dup += 1
                        continue
                    if h in seen_internal_hrefs:
                        removed_rel_dup += 1
                        continue
                    seen_internal_hrefs.add(h)
            kept_lis.append(li)

        area = f.get("area", "")
        pref = f.get("prefecture", "")
        if area not in ("hokkaido", "okinawa") and pref in PREF_SLUG:
            pref_href = f"../area/{area}/{PREF_SLUG[pref]}.html"
            if pref_href not in seen_internal_hrefs and not any(pref_href in x for x in kept_lis):
                new_li = f'<li><a href="{pref_href}">{pref}のサウナ付きの宿一覧（6軸比較）</a></li>'
                # 地方一覧リンクの直前、なければ公式サイト行の直前に挿入
                ins_pos = None
                for idx, item in enumerate(kept_lis):
                    if f"../area/{area}.html" in item:
                        ins_pos = idx
                        break
                if ins_pos is None:
                    for idx, item in enumerate(kept_lis):
                        if "公式サイト" in item:
                            ins_pos = idx
                            break
                if ins_pos is None:
                    kept_lis.append(new_li)
                else:
                    kept_lis.insert(ins_pos, new_li)
                added_pref_link += 1

        new_ul = rm.group(1) + "\n" + "\n".join(kept_lis) + "\n" + rm.group(3)
        new_txt = orig[: rm.start()] + new_ul + orig[rm.end() :]

        aff_after = extract_affs(new_txt)
        assert aff_before == aff_after, f"Affiliate mismatch in {slug}"

        if new_txt != orig:
            hp.write_text(new_txt, encoding="utf-8")
            touched_files += 1

    print(
        json.dumps(
            {
                "touched_files": touched_files,
                "removed_same_pref_dup": removed_same_pref_dup,
                "removed_rel_dup": removed_rel_dup,
                "added_pref_link": added_pref_link,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
