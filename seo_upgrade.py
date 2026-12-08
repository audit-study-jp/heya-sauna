#!/usr/bin/env python3
"""サウなお宿 SEO総仕上げ 2026-12-05: sitemap/robots, canonical/OG, JSON-LD,
title統一, 見出し階層, 内部リンク, alt/lazy, CTA2箇所化。a8mat文字列は不変更。"""
import re, json, html, pathlib, collections

ROOT = pathlib.Path(__file__).parent
BASE = "https://saunaoyado.com"
LASTMOD = "2026-12-05"
AREAS = {  # slug -> 表示名
    "hokkaido": "北海道地方", "tohoku": "東北地方", "kanto": "関東地方", "chubu": "中部地方",
    "kansai": "関西地方", "chugoku": "中国地方", "shikoku": "四国地方", "kyushu": "九州地方",
    "okinawa": "沖縄",
}
pages = sorted(p for p in ROOT.rglob("*.html")
               if p.name != "TEMPLATE-hotel.html" and "preview" not in str(p))

def rel_url(p):
    r = str(p.relative_to(ROOT))
    return f"{BASE}/" if r == "index.html" else f"{BASE}/{r}"

def esc(s):
    return html.escape(html.unescape(str(s)), quote=True)

# ---- 施設データ収集（パンくず→エリア、h1→施設名、スペック表→所在地） ----
_fac_json_list = json.loads((ROOT / 'facilities.json').read_text(encoding='utf-8')).get('facilities', []) if (ROOT / 'facilities.json').exists() else []
_fac_official_map = {f['slug'] + '.html': f['official_url'] for f in _fac_json_list if f.get('official_url')}
_fac_by_pref = collections.defaultdict(list)
for _f in _fac_json_list:
    if _f.get('prefecture'): _fac_by_pref[_f['prefecture']].append(_f)
_fac_pref_map = {f['slug'] + '.html': f.get('prefecture', '') for f in _fac_json_list}
hotels = {}  # filename -> dict
for h in sorted((ROOT / "hotel").glob("*.html")):
    t = h.read_text(encoding="utf-8")
    name = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", t).group(1)).strip())
    m = re.search(r'href="\.\./area/(\w+)\.html">([^<]+)の宿一覧', t)
    area_slug, area_name = m.group(1), m.group(2)
    addr = ""
    am = re.search(r"<th>所在地・アクセス</th><td>(.*?)</td>", t)
    if am:
        addr = re.sub(r"<[^>]+>", "", am.group(1)).split("／")[0].strip()
    desc = re.search(r'name="description" content="(.*?)"', t).group(1)
    cta = re.search(r'<div class="cta-slot">.*?</div>\s*(?=<h2>|</main>)', t, re.S)
    hotels[h.name] = dict(name=name, area=area_slug, area_name=area_name,
                          address=addr, desc=desc, file=h,
                          cta_html=cta.group(0) if cta else None)
by_area = collections.defaultdict(list)
for fn, d in hotels.items():
    by_area[d["area"]].append(fn)
for v in by_area.values():
    v.sort()

changed = []

def save(p, old, new):
    if new != old:
        p.write_text(new, encoding="utf-8")
        changed.append(str(p.relative_to(ROOT)))

# ---- 1. sitemap.xml / robots.txt ----
urls = []
for p in pages:
    u = rel_url(p)
    pri = "1.0" if u == BASE + "/" else ("0.8" if "/area/" in u or "/hotel/" in u else "0.5")
    urls.append((u, pri))
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, pri in urls:
    sm.append(f"<url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod><priority>{pri}</priority></url>")
sm.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n\nSitemap: https://saunaoyado.com/sitemap.xml\n", encoding="utf-8")
changed += ["sitemap.xml", "robots.txt"]

def ld_block(objs):
    parts = []
    for o in objs:
        parts.append('<script type="application/ld+json">'
                     + json.dumps(o, ensure_ascii=False) + "</script>")
    return "".join(parts)

def breadcrumb(items):  # [(name, url)]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "name": n, "item": u} for i, (n, u) in enumerate(items)]}

# ---- 各ページ処理 ----
for p in pages:
    rel = str(p.relative_to(ROOT))
    t = p.read_text(encoding="utf-8")
    orig = t
    url = rel_url(p)
    is_hotel = rel.startswith("hotel/")
    is_area = rel.startswith("area/")
    is_index = rel == "index.html"

    # 3. canonical + og:url（無ければ追加）
    if 'rel="canonical"' not in t:
        t = t.replace('<meta name="twitter:card"',
                      f'<link rel="canonical" href="{url}">'
                      f'<meta property="og:url" content="{url}">'
                      '<meta name="twitter:card"', 1)

    # 3. hotel title統一: 施設名｜エリアのサウナ付き客室｜サウなお宿
    if is_hotel:
        d = hotels[p.name]
        new_title = f"{d['name']}｜{d['area_name']}のサウナ付き客室｜サウなお宿"
        t = re.sub(r"<title>.*?</title>", f"<title>{esc(new_title)}</title>", t, count=1)
        t = re.sub(r'(<meta property="og:title" content=").*?(")',
                   lambda m: m.group(1) + esc(new_title) + m.group(2), t, count=1)
    if rel == "articles/hisoca-ikebukuro.html":
        new_title = "hotel hisoca ikebukuro（池袋）｜全室サウナ付きの宿｜サウなお宿"
        t = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", t, count=1)
        t = re.sub(r'(<meta property="og:title" content=").*?(")',
                   lambda m: m.group(1) + new_title + m.group(2), t, count=1)

    # 2. JSON-LD
    if "application/ld+json" not in t:
        objs = []
        if is_index:
            objs = [
                {"@context": "https://schema.org", "@type": "WebSite",
                 "name": "サウなお宿", "url": BASE + "/",
                 "description": "客室サウナ・プライベートサウナ付きの宿だけを集めた図鑑。"},
                {"@context": "https://schema.org", "@type": "Organization",
                 "name": "サウなお宿", "url": BASE + "/",
                 "logo": BASE + "/assets/logo.svg"},
            ]
        elif is_hotel:
            d = hotels[p.name]
            biz = {"@context": "https://schema.org", "@type": "LodgingBusiness",
                   "name": d["name"], "url": url, "description": d["desc"]}
            if _fac_official_map.get(p.name):
                biz["sameAs"] = [_fac_official_map[p.name]]
            if d["address"]:
                biz["address"] = {"@type": "PostalAddress",
                                  "addressCountry": "JP", "streetAddress": d["address"]}
            objs = [biz, breadcrumb([
                ("トップ", BASE + "/"),
                (f"{d['area_name']}の宿一覧", f"{BASE}/area/{d['area']}.html"),
                (d["name"], url)])]
        elif is_area:
            slug = p.stem
            items = []
            for fn in by_area.get(slug, []):
                items.append({"@type": "ListItem", "position": len(items) + 1,
                              "name": hotels[fn]["name"],
                              "url": f"{BASE}/hotel/{fn}"})
            objs = [breadcrumb([("トップ", BASE + "/"),
                                (f"{AREAS[slug]}の客室サウナ付きホテル", url)]),
                    {"@context": "https://schema.org", "@type": "ItemList",
                     "name": f"{AREAS[slug]}の客室サウナ付きホテル",
                     "itemListElement": items}]
        elif rel.startswith("articles/"):
            h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", t).group(1)).strip()
            objs = [{"@context": "https://schema.org", "@type": "Article",
                     "headline": h1, "url": url},
                    breadcrumb([("トップ", BASE + "/"), (h1, url)])]
        else:
            h1m = re.search(r"<h1>(.*?)</h1>", t)
            if h1m:
                h1 = re.sub(r"<[^>]+>", "", h1m.group(1)).strip()
                objs = [breadcrumb([("トップ", BASE + "/"), (h1, url)])]
        if objs:
            t = t.replace("</head>", ld_block(objs) + "</head>", 1)

    # 4. 見出し階層: フッター h4 -> h2（CSSは style.css 側で同等スタイルを追加）
    t = t.replace("<footer class=\"site\">", "<footer class=\"site\">", 1)
    foot_i = t.find('<footer class="site">')
    if foot_i >= 0:
        head_part, foot_part = t[:foot_i], t[foot_i:]
        foot_part = foot_part.replace("<h4>", "<h2>").replace("</h4>", "</h2>")
        t = head_part + foot_part

    # 6. 画像: alt欠落補完 + loading lazy（ヒーロー除く）
    def img_fix(m):
        tag = m.group(0)
        if "alt=" not in tag:
            tag = tag[:-1] + ' alt="サウなお宿のロゴマーク">'
        if "hero-sauna" not in tag and "loading=" not in tag:
            tag = tag[:-1] + ' loading="lazy">'
        return tag
    t = re.sub(r"<img[^>]*>", img_fix, t)

    # 5+7. hotel: ファーストビュー付近CTA追加 + 同エリア他施設リンク
    if is_hotel:
        d = hotels[p.name]
        if t.count('class="cta-slot"') < 2 and d["cta_html"]:
            # 書き出し直後に既存CTAと同一部品を複製（リンク文字列は複製のみ・改変なし）
            t = re.sub(r'(<p class="lead">.*?</p>)',
                       r"\1" + d["cta_html"], t, count=1, flags=re.S)
        _pref_cur = _fac_pref_map.get(p.name, "")
        _peers_p = sorted(_fac_by_pref.get(_pref_cur, []), key=lambda x: x["slug"]) if _pref_cur else []
        if len(_peers_p) > 1 and "同じ都道府県の他のサウナ付きの宿" not in t:
            _ci = next((i for i, x in enumerate(_peers_p) if x["slug"] + ".html" == p.name), 0)
            _rot = [_peers_p[(_ci + off) % len(_peers_p)] for off in range(1, len(_peers_p))][:6]
            _plis = "".join(f'<li><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a></li>' for x in _rot)
            _pblk = f'<!-- agy-r5-same-pref:start --><section class="same-pref-hotels" data-same-pref><h2>同じ都道府県の他のサウナ付きの宿</h2><ul>{_plis}</ul></section><!-- agy-r5-same-pref:end -->\n'
            _anc = "<h2>同じエリアのサウナ付き客室</h2>" if "<h2>同じエリアのサウナ付き客室</h2>" in t else "<h2>関連リンク</h2>"
            if _anc in t: t = t.replace(_anc, _pblk + _anc, 1)
        others = [fn for fn in by_area[d["area"]] if fn != p.name]
        if others and "同じエリアのサウナ付き客室" not in t:
            lis = "".join(
                f'<li><a href="{fn}">{esc(hotels[fn]["name"])}</a></li>' for fn in others)
            block = (f'<h2>同じエリアのサウナ付き客室</h2><ul>{lis}</ul>')
            if "<h2>関連リンク</h2>" in t:
                t = t.replace("<h2>関連リンク</h2>", block + "<h2>関連リンク</h2>", 1)
            else:
                t = t.replace("</main>", block + "</main>", 1)

    # 8. motion.js 未設置ページへ defer で追加
    if "motion.js" not in t:
        src = "motion.js" if "/" not in rel else "../motion.js"
        t = t.replace("</body>", f'<script src="{src}" defer></script></body>', 1)

    save(p, orig, t)

# style.css: フッター見出し h2 用に h4 と同一スタイルを追加
css_p = ROOT / "style.css"
css = css_p.read_text(encoding="utf-8")
if "footer.site h2{" not in css:
    css += "\n/* SEO総仕上げ2026-12-05: フッター見出しをh2化したためh4と同一スタイルを適用 */\nfooter.site h2{font-size:13px;letter-spacing:.12em;color:#a8c8ae;margin:4px 0 10px;font-weight:700}\n"
    css_p.write_text(css, encoding="utf-8")
    changed.append("style.css")

print("changed files:", len(set(changed)))
for c in sorted(set(changed)):
    print(" ", c)
