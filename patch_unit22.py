#!/usr/bin/env python3
"""Unit22 (P3): title/breadcrumb discipline.
1. Hotel pages with title >60 chars: shorten to "{name}｜{type label}｜サウなお宿",
   move the old selling segment into meta description (append if not present, desc<170 chars).
   og:title synced.
2. Articles: insert a "読みもの" node into BreadcrumbList JSON-LD (position 2).
3. Related-link anchor "{area}の客室サウナ付きホテル一覧" on non-room-type facility
   pages -> "{area}のサウナ付きの宿一覧".
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).parent
facs = {f["slug"]: f for f in json.loads((ROOT/"facilities.json").read_text(encoding="utf-8"))["facilities"]}
type_map = json.loads((ROOT/"data"/"sauna-type.json").read_text(encoding="utf-8"))
TYPE_LABEL = {"room": "客室サウナ", "villa": "棟・ヴィラ専用サウナ", "private": "貸切・プライベートサウナ"}

def type_label(slug):
    parts = [TYPE_LABEL[x] for x in type_map.get(slug, "").split() if x in TYPE_LABEL]
    return "＋".join(parts), parts

changed_titles, changed_crumbs, changed_anchors = [], [], []

for p in sorted((ROOT/"hotel").glob("*.html")):
    slug = p.stem
    f = facs.get(slug)
    if not f: continue
    t = p.read_text(encoding="utf-8")
    orig = t
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    if m and len(m.group(1)) > 60:
        old = m.group(1)
        parts = old.split("｜")
        mid = "｜".join(parts[1:-1]).strip() if len(parts) > 2 else ""
        label, _ = type_label(slug)
        name = f["name"]
        new = f"{name}｜{label}｜サウなお宿" if label else f"{name}｜サウなお宿"
        if label and len(new) > 60:
            first = type_label(slug)[1][0] if type_label(slug)[1] else ""
            new = f"{name}｜{first}｜サウなお宿" if first else new
        t = t.replace(f"<title>{old}</title>", f"<title>{new}</title>", 1)
        t = t.replace(f'property="og:title" content="{old}"', f'property="og:title" content="{new}"', 1)
        if mid:
            dm = re.search(r'(<meta name="description" content=")(.*?)(">)', t, re.S)
            if dm and mid[:10] not in dm.group(2) and len(dm.group(2)) < 170:
                nd = dm.group(2).rstrip("。") + "。" + mid.rstrip("。") + "。"
                t = t[:dm.start()] + dm.group(1) + nd + dm.group(3) + t[dm.end():]
                t = t.replace(f'property="og:description" content="{dm.group(2)}"',
                              f'property="og:description" content="{nd}"', 1)
        changed_titles.append((slug, len(old), len(new)))
    # anchor discipline
    _, parts = type_label(slug)
    if "room" not in type_map.get(slug, "").split():
        area_name = f.get("area_name", "")
        old_a = f"{area_name}の客室サウナ付きホテル一覧"
        if old_a in t:
            t = t.replace(old_a, f"{area_name}のサウナ付きの宿一覧")
            changed_anchors.append(slug)
    if t != orig:
        p.write_text(t, encoding="utf-8")

for p in sorted((ROOT/"articles").glob("*.html")):
    t = p.read_text(encoding="utf-8")
    if "BreadcrumbList" not in t or "読みもの" in t.split("BreadcrumbList")[1][:400] if "BreadcrumbList" in t else False:
        pass
    # operate on each JSON-LD script block containing BreadcrumbList
    def fix_block(m):
        block = m.group(0)
        try:
            data = json.loads(block)
        except Exception:
            return block
        graphs = data.get("@graph", [data]) if isinstance(data, dict) else []
        hit = False
        for g in graphs:
            if isinstance(g, dict) and g.get("@type") == "BreadcrumbList":
                items = g.get("itemListElement", [])
                if any(i.get("name") == "読みもの" for i in items): continue
                for i in items:
                    if i.get("position", 0) >= 2: i["position"] += 1
                items.insert(1, {"@type": "ListItem", "position": 2, "name": "読みもの",
                                 "item": "https://saunaoyado.com/#read"})
                hit = True
        if hit:
            return json.dumps(data, ensure_ascii=False)
        return block
    nt = re.sub(r'\{\s*"@context".*?\}\s*(?=</script>)', fix_block, t, flags=re.S)
    if nt != t:
        p.write_text(nt, encoding="utf-8")
        changed_crumbs.append(p.stem)

print("titles shortened:", len(changed_titles))
for s, a, b in changed_titles: print(" ", s, a, "->", b)
print("article breadcrumbs:", len(changed_crumbs))
print("anchors fixed:", len(changed_anchors))
