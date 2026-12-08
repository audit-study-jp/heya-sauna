#!/usr/bin/env python3
"""P2-3/G ナビゲーション再構成の一括適用 (Fable仕様: ~/workspace/fable-design-work/p2g-design-output.md)
- 全ページの header.site 内の最初の <nav> を単一テンプレートへ置換する (冪等)。
- 予算は Fable のフォールバック条件 (選び方記事から予算帯3本へ辿れない) に該当したため details 形式。
- 対象外: google*.html (所有権確認ファイル, ヘッダーなし)。
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent
AREAS = [("hokkaido","北海道地方"),("tohoku","東北地方"),("kanto","関東地方"),("chubu","中部地方"),
         ("kansai","関西地方"),("chugoku","中国地方"),("shikoku","四国地方"),("kyushu","九州地方"),("okinawa","沖縄")]
BANDS = [("budget-under-30000.html","1泊30,000円未満"),
         ("budget-30000-50000.html","1泊30,000円以上50,000円未満"),
         ("budget-over-50000.html","1泊50,000円以上")]

def ja_nav(R, current=None, is_top=False):
    # current: ('search',) ('area',slug) ('pref',slug) ('couple',) ('about',)
    #          ('budget_top',) ('budget',file)
    cur = lambda kind, val=None: current and current[0]==kind and (val is None or current[1]==val)
    areas = "".join(
        f'<a href="{R}area/{s}.html"{" aria-current=\"page\"" if cur("area",s) else " aria-current=\"true\"" if cur("pref",s) else ""}>{n}</a>'
        for s,n in AREAS)
    bands = f'<a href="{R}articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a>' + "".join(
        f'<a href="{R}articles/{f}"{" aria-current=\"page\"" if cur("budget",f) else ""}>{label}</a>'
        for f,label in BANDS)
    areas_href = "#areas" if is_top else f"{R}index.html#areas"
    read_href = "#read" if is_top else f"{R}index.html#read"
    return (
      '<nav aria-label="メインメニュー">'
      f'<a href="{R}search/"{" aria-current=\"page\"" if cur("search") else ""}>探す</a>'
      f'<details class="nav-areas{" is-current" if cur("area") or cur("pref") else ""}"><summary>エリア</summary>'
      f'<div class="nav-areas-panel">{areas}<a class="all" href="{areas_href}">すべてのエリア</a></div></details>'
      f'<a href="{R}articles/couples-sauna-rooms.html"{" aria-current=\"page\"" if cur("couple") else ""}>ふたりで</a>'
      f'<details class="nav-budget{" is-current" if cur("budget_top") or cur("budget") else ""}"><summary>予算で</summary>'
      f'<div class="nav-areas-panel">{bands}</div></details>'
      f'<a href="{read_href}">読みもの</a>'
      f'<a href="{R}about.html"{" aria-current=\"page\"" if cur("about") else ""}>運営者情報</a>'
      f'<a class="lang" href="{R}en/" lang="en" hreflang="en">English</a>'
      '</nav>')

def en_nav():
    areas = "".join(f'<a href="../area/{s}.html">{n}</a>' for s,n in
                    [("hokkaido","Hokkaido"),("kanto","Kanto"),("kansai","Kansai"),("kyushu","Kyushu"),("okinawa","Okinawa")])
    return ('<nav aria-label="Main menu"><details class="nav-areas"><summary>Areas</summary>'
            f'<div class="nav-areas-panel">{areas}</div></details>'
            '<a class="lang" href="../index.html" lang="ja" hreflang="ja">日本語</a></nav>')

def context_for(rel):
    parts = rel.split("/")
    if rel == "en/index.html": return ("../", "en")
    if rel == "index.html": return ("", None)
    if rel == "search/index.html": return ("../", ("search",))
    if rel == "about.html": return ("", ("about",))
    if rel == "TEMPLATE-hotel.html": return ("../", None)
    if len(parts)==2 and parts[0]=="area": return ("../", ("area", parts[1][:-5]))
    if len(parts)==3 and parts[0]=="area": return ("../../", ("pref", parts[1]))
    if rel == "articles/couples-sauna-rooms.html": return ("../", ("couple",))
    if rel == "articles/choose-by-purpose-and-budget.html": return ("../", ("budget_top",))
    if rel.startswith("articles/budget-") and rel.endswith(".html"):
        return ("../", ("budget", parts[1]))
    if len(parts)==2 and parts[0] in ("hotel","articles"): return ("../", None)
    return ("", None)  # ルート直下のその他ページ

def main():
    changed, skipped, errors = [], [], []
    top_logo = None
    idx = (ROOT/"index.html").read_text(encoding="utf-8")
    m = re.search(r'<a class="logo" href="index\.html">.*?</a>', idx, re.S)
    top_logo = m.group(0)
    for p in sorted(ROOT.rglob("*.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("google"): skipped.append(rel); continue
        t = p.read_text(encoding="utf-8")
        hm = re.search(r'<header class="site">.*?</header>', t, re.S)
        if not hm: errors.append(rel); continue
        header = hm.group(0)
        R, current = context_for(rel)
        new_nav = en_nav() if current=="en" else ja_nav(R, current, is_top=(rel=="index.html"))
        new_header, n = re.subn(r'<nav[^>]*>.*?</nav>', new_nav, header, count=1, flags=re.S)
        if n != 1: errors.append(rel+" (nav)"); continue
        nt = t[:hm.start()] + new_header + t[hm.end():]
        if rel == "search/index.html" and "<svg" not in new_header.split("<nav")[0]:
            logo = top_logo.replace('href="index.html"', 'href="../index.html"')
            nt = re.sub(r'<a class="logo" href="\.\./index\.html">.*?</a>', logo, nt, count=1, flags=re.S)
        if rel == "index.html":
            nt, n2 = re.subn(r'<h2>特集・読みもの</h2>', '<h2 id="read">特集・読みもの</h2>', nt, count=1)
            if n2 != 1: errors.append("index.html (id=read)")
        if nt != t:
            p.write_text(nt, encoding="utf-8"); changed.append(rel)
    print(f"changed={len(changed)} skipped={skipped} errors={errors}")
    return changed, errors

if __name__ == "__main__":
    main()
