#!/usr/bin/env python3
"""Fable構造レビュー実施フェーズ A-1 (2026-12-06)
Agoda未設置ページの「準備中」CTAスロット文案を、Fable設計の新文案へ差し替える。
- 対象: hotel/*.html の pending スロット (タイトル+本文+cta-pendingピル) 430件 (215ページ×2)
- 1件目 (結論直後) → CTA①文案 / 2件目 (注意点の後) → CTA②文案
- Agoda設置済み・公式リンク設置済みのスロットには触らない。
文案の正本: fable-structure-review-20261206.md の実施フェーズ設計 (design-output-1)。
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent

PAT = re.compile(
    r'<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>.*?</p><span class="cta-pending">agodaリンク準備中</span></div>',
    re.S,
)

PR_NOTE = '<p>※サウなお宿はアフィリエイト広告（PR）を利用しています。このページに予約リンク（広告）はまだありません。</p>'
PILL = '<span class="cta-pending">準備中（リンクなし）</span>'

SLOT1 = (
    '<div class="cta-slot"><div class="cta-title">agodaの予約リンクは準備中です</div>'
    '<p>このページから予約には進めません。日程が決まっている場合は、公式サイト（施設名で検索）で、スペック表にある棟・客室の空室と総額を確認してください。</p>'
    + PR_NOTE + PILL + '</div>'
)
SLOT2 = (
    '<div class="cta-slot"><div class="cta-title">予約前の確認は公式サイトで（agodaリンクは準備中）</div>'
    '<p>agodaの予約リンクは準備中のため、このページから予約には進めません。公式サイト（施設名で検索）で、スペック表の棟・客室名と上の注意点を照らし合わせ、空室と総額を確認してください。</p>'
    + PR_NOTE + PILL + '</div>'
)


def main():
    total = 0
    pages = 0
    anomalies = []
    for p in sorted((ROOT / "hotel").glob("*.html")):
        t = p.read_text(encoding="utf-8")
        matches = PAT.findall(t)
        if not matches:
            continue
        if len(matches) != 2:
            anomalies.append((p.name, len(matches)))
            continue
        # 順序つき置換: 1件目→SLOT1, 2件目→SLOT2
        spans = [m.span() for m in PAT.finditer(t)]
        out = []
        last = 0
        for i, (a, b) in enumerate(spans):
            out.append(t[last:a])
            out.append(SLOT1 if i == 0 else SLOT2)
            last = b
        out.append(t[last:])
        p.write_text("".join(out), encoding="utf-8")
        total += len(spans)
        pages += 1
    print(f"replaced slots: {total} across pages: {pages}")
    if anomalies:
        print("ANOMALIES (slot count != 2):", anomalies)
    return 0


if __name__ == "__main__":
    sys.exit(main())
