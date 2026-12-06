#!/usr/bin/env python3
"""Fable構造レビュー実施フェーズ E (2026-12-06)
全施設ページのスペック表「公式確認日」行へ「掲載基準と確認方法」(standards.html) へのリンクを追加する。
冪等: 既に standards.html を含む行はスキップ。
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent
PAT = re.compile(r'(<tr><th>公式確認日</th><td>)(.*?)(</td></tr>)', re.S)
LINK = '<br><a href="../standards.html">掲載基準と確認方法</a>'


def main():
    total = 0
    pages = 0
    for p in sorted((ROOT / "hotel").glob("*.html")):
        t = p.read_text(encoding="utf-8")

        def rep(m):
            if "standards.html" in m.group(2):
                return m.group(0)
            return m.group(1) + m.group(2) + LINK + m.group(3)

        t2, n = PAT.subn(rep, t)
        if n and t2 != t:
            p.write_text(t2, encoding="utf-8")
            total += n
            pages += 1
    print(f"standards links added: {total} across pages: {pages}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
