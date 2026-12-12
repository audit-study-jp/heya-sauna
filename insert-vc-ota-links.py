#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Insert/Update ValueCommerce 4-OTA MyLink buttons (JTB 2.09%, Ikyu 1.10%, Yahoo! Travel 1.10%, Jalan 1.10%)
for non-Agoda facilities defined in data/vc-ota-url-map.json.

Strict safety guards:
  1. Never touches any page with Agoda A8 link (a8mat=4BGK7W+GFT3SY+4X1W+BW8O2); verifies total A8 count before & after.
  2. JTB URLs always append utm_source=vcdom&utm_medium=affiliate before URL-encoding.
  3. Yahoo! Travel rejects /domestic_hotel URLs and enforces strict https://travel.yahoo.co.jp/000XXXXX/ format.
  4. Button display order strictly: JTB -> 一休.com -> Yahoo!トラベル -> じゃらんnet -> 公式サイト.
  5. Preserves existing official site URL with label '公式サイト' (never converts official URL to Agoda).
  6. Ensures bidirectional PR disclosure consistency: inserts '<p class="meta">※この記事はアフィリエイト広告を含みます。</p>'
     right after <h1>...</h1> if not already present.
  7. Idempotent: re-running yields identical HTML.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAP_PATH = ROOT / "data" / "vc-ota-url-map.json"
A8_MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"

VC_SID = "3791743"
VC_PIDS = {
    "jtb": "892773293",     # 税込 2.09% (最優先)
    "ikyu": "892769613",    # 税込 1.10%
    "yahoo": "892773295",   # 税込 1.10%
    "jalan": "892773294",   # 税込 1.10%
}
OTA_ORDER = ("jtb", "ikyu", "yahoo", "jalan")
OTA_LABELS = {
    "jtb": "JTB",
    "ikyu": "一休.com",
    "yahoo": "Yahoo!トラベル",
    "jalan": "じゃらんnet",
}


def validate_and_normalize_dest(ota_key: str, raw_url: str) -> str:
    u = raw_url.strip()
    if ota_key == "jtb":
        if not re.match(r"^https://www\.jtb\.co\.jp/kokunai-hotel/htl/[A-Za-z0-9]+/$", u):
            raise ValueError(f"Invalid JTB facility URL: {u}")
        if "utm_source=vcdom" not in u:
            sep = "&" if "?" in u else "?"
            u = f"{u}{sep}utm_source=vcdom&utm_medium=affiliate"
        return u
    if ota_key == "yahoo":
        if "/domestic_hotel" in u:
            raise ValueError(f"Yahoo! Travel /domestic_hotel URL is ineligible: {u}")
        if not re.match(r"^https://travel\.yahoo\.co\.jp/000\d{5}/$", u):
            raise ValueError(f"Yahoo! Travel URL must match https://travel.yahoo.co.jp/000xxxxx/: {u}")
        return u
    if ota_key == "ikyu":
        if not re.match(r"^https://www\.ikyu\.com/\d{8}/$", u):
            raise ValueError(f"Invalid Ikyu URL: {u}")
        return u
    if ota_key == "jalan":
        if not re.match(r"^https://www\.jalan\.net/yad\d+/$", u):
            raise ValueError(f"Invalid Jalan URL: {u}")
        return u
    raise ValueError(f"Unknown OTA key: {ota_key}")


def build_vc_mylink_url(ota_key: str, raw_dest_url: str) -> str:
    pid = VC_PIDS[ota_key]
    dest = validate_and_normalize_dest(ota_key, raw_dest_url)
    encoded = urllib.parse.quote(dest, safe="")
    return f"https://ck.jp.ap.valuecommerce.com/servlet/referral?sid={VC_SID}&pid={pid}&vc_url={encoded}"


def build_vc_li(ota_key: str, raw_dest_url: str) -> str:
    pid = VC_PIDS[ota_key]
    href = build_vc_mylink_url(ota_key, raw_dest_url).replace("&", "&amp;")
    pixel = f"https://ad.jp.ap.valuecommerce.com/servlet/gifbanner?sid={VC_SID}&amp;pid={pid}"
    label = OTA_LABELS[ota_key]
    return (
        f'<li><a href="{href}" target="_blank" rel="sponsored noopener nofollow">'
        f'<span class="rs-name">{label}</span><span class="rs-act">空室と総額を見る →</span></a>'
        f'<img src="{pixel}" height="1" width="0" border="0" alt=""></li>'
    )


def extract_official_url(cta_block: str, full_html: str) -> str:
    # 1. Existing official link inside reserve-list
    m = re.search(
        r'<a\s+href="([^"]+)"[^>]*>\s*<span class="rs-name">公式サイト</span>',
        cta_block,
        re.S,
    )
    if m:
        return m.group(1).strip()
    # 2. Existing single official button <a class="btn gold" href="...">公式サイト...</a>
    m = re.search(r'<a\s+class="btn[^"]*"\s+href="([^"]+)"[^>]*>[^<]*公式[^<]*</a>', cta_block, re.S)
    if m:
        u = m.group(1).strip()
        if A8_MAT not in u and "valuecommerce.com" not in u:
            return u
    # 3. Fallback: 公式サイト link in 関連リンク
    m = re.search(r'公式サイト:\s*<a\s+href="([^"]+)"', full_html)
    if m:
        u = m.group(1).strip()
        if A8_MAT not in u and "valuecommerce.com" not in u:
            return u
    return ""


def count_site_a8() -> int:
    total = 0
    for p in ROOT.rglob("*.html"):
        if any(part in ("preview", "build") for part in p.relative_to(ROOT).parts):
            continue
        total += p.read_text(encoding="utf-8", errors="ignore").count(A8_MAT)
    return total


def main() -> None:
    cfg = json.loads(MAP_PATH.read_text(encoding="utf-8"))
    fac_map: dict = cfg["facilities"]

    a8_before = count_site_a8()
    updated = 0
    new_monetized = 0
    ota_counts = {k: 0 for k in OTA_ORDER}

    for slug, info in sorted(fac_map.items()):
        p = ROOT / "hotel" / f"{slug}.html"
        if not p.exists():
            raise FileNotFoundError(f"Missing hotel page: {p}")
        orig = p.read_text(encoding="utf-8")
        if A8_MAT in orig:
            raise RuntimeError(f"SAFETY ABORT: {slug} contains Agoda A8 link; expected non-Agoda facility!")

        otas = info.get("otas") or {}
        if not otas:
            continue

        # Validate all OTA URLs first and build list items in strict order
        rows = []
        for k in OTA_ORDER:
            if k in otas and otas[k]:
                rows.append(build_vc_li(k, otas[k]))
                ota_counts[k] += 1

        if not rows:
            continue

        def replace_cta(m: re.Match) -> str:
            block = m.group(0)
            off_url = extract_official_url(block, orig)
            all_rows = list(rows)
            if off_url:
                all_rows.append(
                    f'<li><a href="{off_url}" target="_blank" rel="noopener">'
                    f'<span class="rs-name">公式サイト</span><span class="rs-act">空室と総額を見る →</span></a></li>'
                )
            return (
                '<div class="cta-slot">'
                '<p class="cta-title">予約先を比べる</p>'
                '<ul class="reserve-list">' + "".join(all_rows) + '</ul>'
                '<p>価格は各予約サイトの表示が正本です。日程・人数を指定して、リンク先で総額を確認してください。</p>'
                '</div>'
            )

        txt, n_sub = re.subn(r'<div class="cta-slot">.*?</div>', replace_cta, orig, flags=re.S)
        if n_sub == 0:
            raise RuntimeError(f"No .cta-slot found in {slug}")

        # Ensure PR disclosure right after <h1>...</h1>
        if "アフィリエイト広告を含みます" not in txt:
            txt2, n_h1 = re.subn(
                r"(</h1>\s*)",
                r'\1<p class="meta">※この記事はアフィリエイト広告を含みます。</p>\n',
                txt,
                count=1,
            )
            if n_h1 != 1:
                raise RuntimeError(f"Could not insert PR meta after <h1> in {slug}")
            txt = txt2

        if txt != orig:
            p.write_text(txt, encoding="utf-8")
            updated += 1
            if not info.get("prev_vc"):
                new_monetized += 1
            print(f"[UPDATED] {slug:28s} -> {[k for k in OTA_ORDER if k in otas]}")
        else:
            print(f"[UNCHANGED] {slug:28s}")

    a8_after = count_site_a8()
    if a8_before != a8_after:
        raise RuntimeError(f"SAFETY ABORT: A8 count changed! before={a8_before} after={a8_after}")

    print(
        f"\nDone: {updated} files updated ({new_monetized} newly monetized from zero-OTA), "
        f"total VC-wired in blank-64={len(fac_map)}, OTA counts={ota_counts}, "
        f"site A8 count preserved={a8_after}"
    )


if __name__ == "__main__":
    main()
