#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""エリアトップページ (area/*.html) の ItemList JSON-LD を、可視の施設リンク集合
(順序つき) から再生成する。生成器が ItemList を作らないトップページで LD が
古くなる drift (P2-4, Astra followup 2026-12-08) の恒常対策。
可視リンクが正。numberOfItems も実要素数に合わせる。冪等。"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).parent
changed = 0
for p in sorted((ROOT / "area").glob("*.html")):
    t = p.read_text(encoding="utf-8")
    hotels, seen = [], set()
    for href in re.findall(r'href="([^"#]+)"', t):
        m = re.fullmatch(r"(?:\.\./)?hotel/([a-z0-9-]+)\.html", href.split("?")[0])
        if m and m.group(1) not in seen:
            seen.add(m.group(1)); hotels.append(m.group(1))
    if not hotels: continue
    names = {}
    data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    for f in data["facilities"]: names[f["slug"]] = f["name"]
    els = [{"@type": "ListItem", "position": i + 1,
            "name": names.get(slug, slug),
            "item": f"https://saunaoyado.com/hotel/{slug}.html"}
           for i, slug in enumerate(hotels)]
    def repl(m):
        try: ld = json.loads(m.group(1))
        except Exception: return m.group(0)
        if not (isinstance(ld, dict) and ld.get("@type") == "ItemList"): return m.group(0)
        ld["numberOfItems"] = len(els); ld["itemListElement"] = els
        return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    nt = re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, t, flags=re.S)
    if nt != t:
        p.write_text(nt, encoding="utf-8"); changed += 1
        print(f"updated {p.relative_to(ROOT)}: ItemList {len(els)} hotels")
print(f"changed {changed} files")
