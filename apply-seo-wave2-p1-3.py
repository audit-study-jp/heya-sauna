#!/usr/bin/env python3
# P1-3: hotel/*.html 関連リンク節へ、施設条件に応じた4大ハブへのボトムアップリンクを追加
import json, re
from pathlib import Path
ROOT = Path(__file__).parent
facs = json.loads((ROOT/"facilities.json").read_text(encoding="utf-8"))["facilities"]
HUBS = [
    ("loyly", lambda f: f.get("loyly_status")=="yes", "self-loyly-sauna-rooms", "セルフロウリュができるサウナ付き客室・宿102軒"),
    ("water", lambda f: f.get("water_status") in ("yes","chiller"), "cold-bath-sauna-rooms", "水風呂付きのサウナ付き客室・宿138軒"),
    ("villa", lambda f: "villa" in str(f.get("sauna_type","")), "villa-cottage-sauna-rooms", "一棟貸し・ヴィラのサウナ付きの宿79軒"),
    ("outdoor", lambda f: f.get("outdoor_status")=="yes", "outdoor-air-bath-sauna-rooms", "外気浴ができるサウナ付き客室・宿90軒"),
]
changed=[]
for f in facs:
    p = ROOT/"hotel"/f"{f['slug']}.html"
    if not p.exists():
        print("MISSING", p); continue
    t = p.read_text(encoding="utf-8")
    adds=[]
    for key, cond, slug, label in HUBS:
        if cond(f) and f"{slug}.html" not in t:
            adds.append(f'<li><a href="../articles/{slug}.html">{label}</a></li>')
    if not adds:
        continue
    m = re.search(r'(<h2[^>]*>[^<]*関連リンク[^<]*</h2>\s*<ul>)', t)
    if not m:
        print("NO_REL", f['slug']); continue
    t2 = t[:m.end()] + "\n" + "\n".join(adds) + t[m.end():]
    p.write_text(t2, encoding="utf-8")
    changed.append(f['slug'])
print(f"changed {len(changed)}")
print("\n".join(changed))
