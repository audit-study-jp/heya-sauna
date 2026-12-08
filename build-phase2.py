#!/usr/bin/env python3
"""Phase2 (Fable design 2026-12-06) application:
 P1-2 sauna-type classification (from spec table原文 only, no inference),
 P1-5 area pages direct facility listing,
 P1-1 /search/ page generation + top quick-filter separation.
 Photo slot CSS/template support is handled separately (no dummy images).
"""
import csv, html, json, re
from pathlib import Path

ROOT = Path(__file__).parent
AREA_ORDER = ["hokkaido","tohoku","kanto","chubu","kansai","chugoku","shikoku","kyushu","okinawa"]
AREA_LABEL = {"hokkaido":"北海道地方","tohoku":"東北地方","kanto":"関東地方","chubu":"中部地方","kansai":"関西地方","chugoku":"中国地方","shikoku":"四国地方","kyushu":"九州地方","okinawa":"沖縄"}
PRICE_GROUP = {"under15000":"u30","15000-30000":"u30","30000-50000":"mid","over50000":"o50"}
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]

def esc(x): return html.escape(str(x), quote=True)

# ---------- P1-2 classification ----------
HOLD = ["なし","無し","ありません","不可","除く"]
UNKNOWN = ["確認中","確認できなかった","不明"]
RULES = [("room",["客室サウナ","客室内","客室付","部屋付","部屋サウナ","室内サウナ","全室","各室"]),
         ("villa",["棟専用","一棟","1棟","ヴィラ","離れ","貸別荘","コテージ"]),
         ("private",["貸切","貸し切り","プライベート"])]
overrides_path = ROOT/"data"/"sauna-type-overrides.json"
overrides = json.loads(overrides_path.read_text()) if overrides_path.exists() else {}

def classify(text):
    # 2026-12-07 unit17: HOLD/UNKNOWN words in the spec row usually negate a detail
    # (loyly, heat source, one building type), not the sauna itself. A positive
    # type hit wins; HOLD only when the row says the sauna itself is absent.
    vals, hits = [], []
    for val, kws in RULES:
        m = [k for k in kws if k in text]
        if m: vals.append(val); hits += m
    if vals:
        return (" ".join(vals), hits)
    if "サウナなし" in text or "サウナはありません" in text:
        return ("HOLD", [])
    if any(k in text for k in UNKNOWN):
        return ("unknown", [k for k in UNKNOWN if k in text])
    return ("other", hits)

rows, type_map = [], {}
for hp in sorted((ROOT/"hotel").glob("*.html")):
    slug = hp.stem
    t = hp.read_text(encoding="utf-8")
    m = re.search(r"サウナ種別</th><td>(.*?)</td>", t, re.S)
    raw = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
    val, hits = classify(raw)
    if slug in overrides: val, hits = overrides[slug], ["override"]
    if val != "HOLD": type_map[slug] = val
    rows.append({"slug": slug, "原文": raw, "判定": val, "一致語": "・".join(hits)})
(ROOT/"build").mkdir(exist_ok=True)
with open(ROOT/"build"/"sauna-type-review.csv","w",newline="",encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["slug","原文","判定","一致語"]); w.writeheader(); w.writerows(rows)
(ROOT/"data").mkdir(exist_ok=True)
(ROOT/"data"/"sauna-type.json").write_text(json.dumps(type_map, ensure_ascii=False, indent=1), encoding="utf-8")
from collections import Counter
cnt = Counter()
for v in type_map.values():
    for x in v.split(): cnt[x]+=1
n_other_unique = sum(1 for v in type_map.values() if v=="other")
print("classification counts(per-value):", dict(cnt), "other-only:", n_other_unique, "total classified:", len(type_map), "HOLD:", sum(1 for r in rows if r['判定']=='HOLD'))

data = json.loads((ROOT/"facilities.json").read_text(encoding="utf-8"))
facs = data["facilities"]
def sort_key(f):
    a = AREA_ORDER.index(f["area"]) if f["area"] in AREA_ORDER else 99
    p = PREFS.index(f["prefecture"]) if f["prefecture"] in PREFS else 99
    return (a,p,f["name"])
facs = sorted(facs, key=sort_key)
total = len(facs)

# pref slug mapping from existing pref pages
pref_slug = {}  # (area, prefecture_name) -> slug
for area in AREA_ORDER:
    d = ROOT/"area"/area
    if not d.is_dir(): continue
    for pf in d.glob("*.html"):
        t = pf.read_text(encoding="utf-8")
        m = re.search(r"<title>([^<]+?)のサウナ付き客室", t)
        if m: pref_slug[(area, m.group(1))] = pf.stem

# ---------- P1-5 area pages ----------
for area in AREA_ORDER:
    ap = ROOT/"area"/f"{area}.html"
    if not ap.exists(): continue
    t = ap.read_text(encoding="utf-8")
    t = re.sub(r"<!-- phase2-p1-5:start -->.*?<!-- phase2-p1-5:end -->", "", t, flags=re.S)
    afacs = [f for f in facs if f["area"]==area]
    prefs_in = []
    for f in afacs:
        if f["prefecture"] not in prefs_in: prefs_in.append(f["prefecture"])
    jump = "".join(f'<a href="#pref-{pref_slug.get((area,p),area)}">{esc(p)}（{sum(1 for f in afacs if f["prefecture"]==p)}）</a>' for p in prefs_in)
    groups = []
    for p in prefs_in:
        slug = pref_slug.get((area,p), area)
        lis = "".join(f'<li class="area-fac"><a href="../hotel/{f["slug"]}.html">{esc(f["name"])}</a><span class="area-fac-loc">{esc(f.get("location") or p)}</span></li>' for f in afacs if f["prefecture"]==p)
        groups.append(f'<h3 id="pref-{slug}">{esc(p)}の宿（{sum(1 for f in afacs if f["prefecture"]==p)}軒）</h3><ul class="area-fac-list">{lis}</ul>')
    block = (f'<!-- phase2-p1-5:start --><section class="area-facs" aria-label="{AREA_LABEL[area]}の掲載施設一覧">'
             f'<h2>{AREA_LABEL[area]}の掲載施設（全{len(afacs)}軒）</h2>'
             f'<nav class="pref-jump" aria-label="都道府県へ移動">{jump}</nav>' + "".join(groups) + "</section><!-- phase2-p1-5:end -->")
    if '<aside class="editor-memo">' in t:
        t = t.replace('<aside class="editor-memo">', block + '<aside class="editor-memo">', 1)
    else:
        t = t.replace("</main>", block + "</main>", 1)
    # nav: add 探す link
    if 'href="../search/"' not in t:
        t = t.replace('<a href="../about.html">運営者情報</a>', '<a href="../search/">探す</a><a href="../about.html">運営者情報</a>', 1)
    ap.write_text(t, encoding="utf-8")
    print("P1-5", area, len(afacs))

# ---------- P1-1 /search/ ----------
def type_counts():
    c = Counter()
    for f in facs:
        for x in type_map.get(f["slug"],"").split(): c[x]+=1
    return c
tc = type_counts()
n_couple = sum(1 for f in facs if f.get("couple_fit"))
items = []
for f in facs:
    pg = PRICE_GROUP.get(f.get("price_band"), "none")
    attrs = f' data-fac-item data-price-group="{pg}" data-area="{f["area"]}"'
    st = type_map.get(f["slug"])
    if st: attrs += f' data-sauna-type="{st}"'
    if f.get("couple_fit"): attrs += ' data-couple="1"'
    badges = ""
    if f.get("couple_fit") and f.get("couple_basis"):
        b = f["couple_basis"][0] + (" ほか" if len(f["couple_basis"])>1 else "")
        badges += f'<span class="fac-badge couple">2人OK｜{esc(b)}</span>'
    if f.get("price_min") is not None:
        badges += f'<span class="fac-badge price">1泊最安の目安 {f["price_min"]:,}円〜</span>'
    items.append(f'<li class="fac-item"{attrs}><a class="fac-name" href="../{f["url"]}">{esc(f["name"])}</a><span class="fac-meta">{esc(f.get("prefecture") or f.get("area_name") or "")}</span>{badges}</li>')
area_chips = "".join(f'<button type="button" class="chip" data-filter-area="{a}" aria-pressed="false">{AREA_LABEL[a]}（{sum(1 for f in facs if f["area"]==a)}）</button>' for a in AREA_ORDER)
type_chips = "".join(f'<button type="button" class="chip" data-filter-type="{v}" aria-pressed="false">{label}（{tc.get(v,0)}）</button>' for v,label in [("room","客室にサウナ"),("villa","棟・ヴィラ専用"),("private","貸切・プライベート"),("other","その他の形式")])
n_type_unknown = tc.get("unknown",0)
search_html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>サウナ付きの宿を条件で探す｜サウなお宿</title><meta name="description" content="サウナ付き客室とプライベートサウナのある宿{total}軒を、誰と・予算・地域・サウナの種類で絞り込める検索ページ。公式情報の確認ベースで掲載しています。">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="website"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="サウナ付きの宿を条件で探す｜サウなお宿"><meta property="og:description" content="サウナ付き客室とプライベートサウナのある宿{total}軒を条件で絞り込めます。"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/search/"><meta property="og:url" content="https://saunaoyado.com/search/"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage","name":"サウナ付きの宿を条件で探す","url":"https://saunaoyado.com/search/","isPartOf":{{"@type":"WebSite","name":"サウなお宿","url":"https://saunaoyado.com/"}}}}</script></head>
<body>
<header class="site"><div class="bar"><a class="logo" href="../index.html"><svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0f3524"/><g fill="none" stroke="#f3e9d2" stroke-width="3.4" stroke-linecap="round"><path d="M32 39c-3.5-5.5 3.5-8.5 1-14-1.8-4-5-5.5-4.5-10"/><path d="M20.5 39.5c-2.8-4.5 2.8-7 1-11.5"/><path d="M43.5 39.5c-2.8-4.5 2.8-7 1-11.5"/></g><g fill="#f3e9d2"><rect x="15" y="45" width="34" height="3.6" rx="1.8"/><rect x="15" y="50.5" width="34" height="3.6" rx="1.8"/></g></svg><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a><nav aria-label="メインメニュー"><a href="../search/" aria-current="page">探す</a><details class="nav-areas"><summary>エリア</summary><div class="nav-areas-panel"><a href="../area/hokkaido.html">北海道地方</a><a href="../area/tohoku.html">東北地方</a><a href="../area/kanto.html">関東地方</a><a href="../area/chubu.html">中部地方</a><a href="../area/kansai.html">関西地方</a><a href="../area/chugoku.html">中国地方</a><a href="../area/shikoku.html">四国地方</a><a href="../area/kyushu.html">九州地方</a><a href="../area/okinawa.html">沖縄</a><a class="all" href="../index.html#areas">すべてのエリア</a></div></details><a href="../articles/couples-sauna-rooms.html">ふたりで</a><details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel"><a href="../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a><a href="../articles/budget-under-30000.html">1泊30,000円未満（11軒）</a><a href="../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（13軒）</a><a href="../articles/budget-over-50000.html">1泊50,000円以上（28軒）</a></div></details><a href="../index.html#read">読みもの</a><a href="../about.html">運営者情報</a><a class="lang" href="../en/" lang="en" hreflang="en">English</a></nav></div></header>
<main>
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">条件で探す</span></nav>
<h1>条件で探す</h1>
<p>{total}軒を、誰と・予算・地域・サウナの種類で絞れます。</p>
<div data-filter-root>
<div class="filter-bar search-bar">
<div class="filter-row"><span class="filter-label">誰と</span><button type="button" class="chip is-active" data-filter-scene="all" aria-pressed="true">すべて</button><button type="button" class="chip" data-filter-scene="couple" aria-pressed="false">カップル・夫婦で（{n_couple}軒）</button></div>
<div class="filter-row"><span class="filter-label">予算</span><button type="button" class="chip is-active" data-filter-price="all" aria-pressed="true">指定なし</button><button type="button" class="chip" data-filter-price="u30" aria-pressed="false">〜30,000円</button><button type="button" class="chip" data-filter-price="mid" aria-pressed="false">30,000円〜50,000円</button><button type="button" class="chip" data-filter-price="o50" aria-pressed="false">50,000円〜</button></div>
<div class="filter-row"><span class="filter-label">地域</span><button type="button" class="chip is-active" data-filter-area="all" aria-pressed="true">すべて</button>{area_chips}</div>
<div class="filter-row"><span class="filter-label">サウナ</span><button type="button" class="chip is-active" data-filter-type="all" aria-pressed="true">すべて</button>{type_chips}</div>
</div>
<p class="filter-note" id="type-unknown-note" hidden>サウナ種別を確認中の宿が{n_type_unknown}軒あります。 <button type="button" id="type-unknown-toggle" aria-pressed="false">確認中も表示</button></p>
<p class="filter-status" data-filter-status aria-live="polite"></p>
<p><a href="../search/">条件をすべて外す</a></p>
<p data-filter-empty hidden>この条件に合う宿はまだありません。条件をひとつ外してみてください。</p>
<ul class="fac-list">
{chr(10).join(items)}
</ul>
</div>
</main>
<footer class="site"><div class="foot-inner"><p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p><p><a href="../index.html">トップへ戻る</a></p></div></footer>
<script src="../filter.js" defer></script>
<script src="../motion.js" defer></script>
</body></html>
"""
(ROOT/"search").mkdir(exist_ok=True)
(ROOT/"search"/"index.html").write_text(search_html, encoding="utf-8")
print("search total", total, "type counts", dict(tc))

# ---------- P1-1 top separation ----------
idxp = ROOT/"index.html"
idx = idxp.read_text(encoding="utf-8")
m = re.search(r"<!-- browse-section:start -->.*?<!-- browse-section:end -->", idx, re.S)
print("browse markers found:", bool(m))
if m:
    area_links = "".join(f'<a class="chip" href="search/?area={a}">{AREA_LABEL[a]}</a>' for a in AREA_ORDER)
    quick = f"""<!-- browse-section:start -->
<section class="browse-v8" id="browse" aria-label="条件で探す">
<h2>日々の喧騒を忘れて、大切な人と最高のととのいを。</h2>
<p class="section-lead">ふつうのサウナは男女別で、せっかくの旅行でも、ととのう時間まで別々になってしまう。客室にサウナがあれば、誰の目も気にすることなく、大切な人と二人きりで一緒にサウナに入れる。条件に合う宿は、検索ページでそのまま絞り込めます。</p>
<nav class="quick-filter" aria-label="条件で探す">
<p class="quick-filter__label">条件で探す</p>
<div class="quick-filter__row"><span class="quick-filter__axis">誰と</span><a class="chip" href="search/?who=couple">カップル・夫婦で</a></div>
<div class="quick-filter__row"><span class="quick-filter__axis">予算</span><a class="chip" href="search/?price=u30">〜30,000円</a><a class="chip" href="search/?price=mid">30,000円〜50,000円</a><a class="chip" href="search/?price=o50">50,000円〜</a></div>
<div class="quick-filter__row"><span class="quick-filter__axis">地域</span>{area_links}</div>
<a class="quick-filter__all" href="search/">全{total}軒から探す</a>
</nav>
</section>
<!-- browse-section:end -->"""
    idx = idx[:m.start()] + quick + idx[m.end():]
    if 'href="search/"' not in idx.split("</header>")[0]:
        idx = idx.replace('<a href="about.html">運営者情報</a>', '<a href="search/">探す</a><a href="about.html">運営者情報</a>', 1)
    idxp.write_text(idx, encoding="utf-8")
    print("top separated, fac-items now:", idx.count("data-fac-item"))
print("done")
