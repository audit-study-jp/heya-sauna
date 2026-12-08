#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""中国地方ラベル修正 (2026-12-08, まお指摘): 地名としての単独「中国地方」を「中国地方」へ。
- 対象: 公開HTML全件 / filter.js等のJS / facilities.json / 生成・記事ビルド等の .py ソース
- 壊さない: 既存の「中国地方」、URLパス (chugoku)、施設名・住所・価格、a8mat文字列
- 「中国地方」は「中国地方エリア」とせず「中国地方」に畳む
使い方: python3 fix-chugoku-label.py [--dry-run]
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent
DRY = "--dry-run" in sys.argv
SKIP_DIRS = {"preview", "build", "critical-review-20261206",
             "critical-review-20261207-astra", "critical-review-20261207-fable",
             "__pycache__"}
SELF = Path(__file__).name

def fix(text: str) -> str:
    # 既存の「中国地方」を保護
    text = text.replace("中国地方", "\x00CHUGOKU\x00")
    # 中国地方 → 中国地方 (「中国地方エリア」の重複を避ける)
    text = text.replace("中国地方", "\x00CHUGOKU\x00")
    # 残る単独「中国地方」はすべて地名としての中国地方
    text = re.sub(r"中国地方(?!地方)", "中国地方", text)
    return text.replace("\x00CHUGOKU\x00", "中国地方")

targets = []
for pat in ("*.html", "*.js", "*.py"):
    for p in ROOT.rglob(pat):
        rel = p.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if p.name == SELF:
            continue
        targets.append(p)
targets.append(ROOT / "facilities.json")

changed = {}
total = 0
for p in sorted(targets):
    t = p.read_text(encoding="utf-8", errors="ignore")
    n = t.count("中国地方") - t.count("中国地方") - t.count("中国地方")
    new = fix(t)
    if new != t:
        changed[str(p.relative_to(ROOT))] = n
        total += n
        if not DRY:
            p.write_text(new, encoding="utf-8")
print(f"{'DRY-RUN ' if DRY else ''}変更ファイル {len(changed)} 件 / 置換 {total} 件")
for k, v in changed.items():
    print(f"  {k}: {v}")
