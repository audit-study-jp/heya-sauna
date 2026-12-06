#!/usr/bin/env python3
"""Cloudflare Web Analytics ビーコンを全ページへ冪等に挿入する。

使い方:
  1. analytics-config.json の cloudflare_web_analytics_token に
     Cloudflare ダッシュボードで発行したサイトトークンを入れる。
  2. python3 insert-analytics.py        （ドライラン: 対象件数だけ表示）
     python3 insert-analytics.py --apply （実際に書き込む）

- トークン未設定なら何もしない（安全な no-op）。
- 既にビーコンが入っているファイルはスキップする（冪等）。
- 対象はこのスクリプトと同じ階層以下の全 *.html（TEMPLATE-hotel.html と en/ 配下を含む）。
- 生成器（build-*.py 等）でページを再生成した後は、本スクリプトを再実行してから push すること。
  生成器側の文字列に直接埋め込む方式は取らない（引用符の衝突回避のため）。
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "analytics-config.json"
BEACON_SRC = "https://static.cloudflareinsights.com/beacon.min.js"


def load_token() -> str:
    try:
        data = json.loads(CONFIG.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"config load failed: {e}")
        return ""
    return (data.get("cloudflare_web_analytics_token") or "").strip()


def snippet(token: str) -> str:
    return (
        f'<script defer src="{BEACON_SRC}" '
        f'data-cf-beacon=\'{{"token": "{token}"}}\'></script>'
    )


def main() -> int:
    apply = "--apply" in sys.argv
    token = load_token()
    if not token:
        print("token not set in analytics-config.json -> nothing to do.")
        return 0

    targets, skipped = [], 0
    for path in sorted(ROOT.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        if BEACON_SRC in text:
            skipped += 1
            continue
        if "</body>" not in text:
            print(f"WARN no </body>: {path.relative_to(ROOT)}")
            continue
        targets.append(path)
        if apply:
            path.write_text(
                text.replace("</body>", snippet(token) + "</body>", 1),
                encoding="utf-8",
            )

    mode = "applied" if apply else "dry-run"
    print(f"[{mode}] beacon targets: {len(targets)}, already present: {skipped}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
