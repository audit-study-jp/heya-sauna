#!/usr/bin/env python3
"""Fable構造レビュー実施フェーズ A-2 (2026-12-06)
Agoda未設置の施設ページ (222軒) に「同じエリアでagoda予約できる宿（PR）」ブロックを挿入する。
- 選定: 同じ都道府県のAgoda設置済み宿 → 同じエリアの順で最大3軒 (facilities.json の並び順で固定)
- 配置: 2つ目の cta-slot の直後 (次の <h2 の直前)
- pending ページでは CTA② 本文の直後に Fable の追記文も入れる
- 冪等: 'area-agoda' を含むページはスキップ
文案・構造の正本: fable-structure-review-20261206.md の実施フェーズ設計 (design-output-1)。
"""
import json, re, sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent

LEADIN = '<p>同じエリアでagoda予約できる宿は、この下にまとめています。</p>'
NOTE = '※予約リンクの設置状況で選んでおり、おすすめ順ではありません。サウなお宿はアフィリエイト広告（PR）を利用しており、リンク先の施設ページにはagodaの広告リンクがあります。'


def build_block(fac, cands):
    lis = []
    for c in cands:
        href = c["url"].split("/")[-1]
        lis.append(
            f'<li><a href="{escape(href)}"><span class="area-agoda-name">{escape(c["name"])}</span>'
            f'<span class="area-agoda-loc">{escape(c["location"])}</span></a></li>'
        )
    return (
        '<section class="card area-agoda" aria-labelledby="area-agoda-h">'
        '<h2 id="area-agoda-h" class="area-agoda-title">同じエリアでagoda予約できる宿<span class="pr-label">PR</span></h2>'
        f'<p class="area-agoda-lead">{escape(fac["area_name"])}エリアで、agodaの予約リンクを設置済みの宿です。'
        f'同じ{escape(fac["prefecture"])}の宿があれば先に並べています。リンク先は当サイトの施設ページです。</p>'
        f'<ul class="area-agoda-list">{"".join(lis)}</ul>'
        f'<p class="area-agoda-note">{NOTE}</p></section>'
    )


def main():
    data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = data["facilities"]
    agoda = [f for f in facs if f.get("has_agoda_a8")]
    inserted = 0
    leadin_added = 0
    skipped = []
    for fac in facs:
        if fac.get("has_agoda_a8"):
            continue
        page = ROOT / fac["url"]
        t = page.read_text(encoding="utf-8")
        if "area-agoda" in t:
            skipped.append((fac["slug"], "already"))
            continue
        # P1 unit11 (2026-12-06): exclude facilities already linked elsewhere on this page
        elsewhere = set(re.findall(r'href="([\w-]+)\.html"', t)) | set(re.findall(r'href="\.\./hotel/([\w-]+)\.html"', t))
        same_pref = [c for c in agoda if c["prefecture"] == fac["prefecture"] and c["slug"] != fac["slug"] and c["slug"] not in elsewhere]
        same_area = [c for c in agoda if c["area"] == fac["area"] and c["prefecture"] != fac["prefecture"] and c["slug"] not in elsewhere]
        cands = (same_pref + same_area)[:3]
        if not cands:
            skipped.append((fac["slug"], "no-candidates"))
            continue
        # 2つ目の cta-slot の開始位置 → その次の <h2 の直前に挿入
        starts = [m.start() for m in _find_slots(t)]
        if len(starts) < 2:
            skipped.append((fac["slug"], f"slots={len(starts)}"))
            continue
        h2pos = t.find("<h2", starts[1])
        if h2pos == -1:
            skipped.append((fac["slug"], "no-h2-after-slot2"))
            continue
        block = build_block(fac, cands)
        t = t[:h2pos] + block + "\n" + t[h2pos:]
        # pending の CTA② に追記 (スロット2タイトルがある場合のみ)
        marker = '予約前の確認は公式サイトで（agodaリンクは準備中）'
        mi = t.find(marker)
        if mi != -1:
            endp = t.find("</p>", mi)
            if endp != -1:
                t = t[: endp + 4] + LEADIN + t[endp + 4 :]
                leadin_added += 1
        page.write_text(t, encoding="utf-8")
        inserted += 1
    print(f"blocks inserted: {inserted}, lead-in added: {leadin_added}")
    if skipped:
        print("SKIPPED:", skipped)
    return 0


def _find_slots(t):
    import re
    return re.finditer(r'<div class="cta-slot">', t)


if __name__ == "__main__":
    sys.exit(main())
