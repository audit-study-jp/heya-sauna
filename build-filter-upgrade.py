#!/usr/bin/env python3
"""検索フィルタ改修 (2026-12-06 まお指摘3点 / Fable設計 filter-upgrade-fable-output-20261206.md)
 1. 誰と軸 -> 人数軸 (1人で/2人で/3人で/4人以上)。判定材料は公式確認済み couple_basis から
    機械解析した定員最大値 + couple_fit (定員2以上が公式確認済み) のみ。捏造しない。
 2. 予算軸 -> 停止点スライダー (上限指定)。STOPS は料金確認済み53軒の実価格帯から設計。
 3. 地域軸 -> 地方の下に都道府県チップ (件数つき) を展開する二段構え。
対象: search/index.html の再生成 + index.html トップのクイックフィルタ差し替え。
"""
import html, json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
AREA_ORDER = ["hokkaido","tohoku","kanto","chubu","kansai","chugoku","shikoku","kyushu","okinawa"]
AREA_LABEL = {"hokkaido":"北海道","tohoku":"東北","kanto":"関東","chubu":"中部","kansai":"関西","chugoku":"中国","shikoku":"四国","kyushu":"九州","okinawa":"沖縄"}
PRICE_GROUP = {"under15000":"u30","15000-30000":"u30","30000-50000":"mid","over50000":"o50"}
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]
STOPS = [15000,20000,25000,30000,40000,50000,60000,80000,100000,150000]

def esc(x): return html.escape(str(x), quote=True)

def parse_capacity(basis):
    """couple_basis (公式確認済み記載) から定員最大値を機械解析する。取れなければ None。"""
    if not basis: return None
    s = " ".join(basis)
    caps = []
    for a, b in re.findall(r'定員(?:最大)?\s*(\d+)(?:\s*[〜~\-]\s*(\d+))?\s*名', s):
        caps.append(int(b) if b else int(a))
    caps += [int(x) for x in re.findall(r'最大\s*(\d+)\s*名', s)]
    caps += [int(x) for x in re.findall(r'(\d+)\s*名まで', s)]
    caps += [int(x) for x in re.findall(r'(\d+)\s*名分', s)]
    return max(caps) if caps else None

def main():
    data = json.loads((ROOT/"facilities.json").read_text(encoding="utf-8"))
    facs = data["facilities"]
    type_map = json.loads((ROOT/"data"/"sauna-type.json").read_text(encoding="utf-8"))
    type_map_global = type_map
    def agoda_rank(f):
        # P1 unit10: Agoda-linked + price-confirmed first (ordering basis is noted on the page)
        if f.get("has_agoda_a8") and f.get("price_min") is not None: return 0
        if f.get("has_agoda_a8"): return 1
        if f.get("price_min") is not None: return 2
        return 3
    def sort_key(f):
        a = AREA_ORDER.index(f["area"]) if f["area"] in AREA_ORDER else 99
        p = PREFS.index(f["prefecture"]) if f["prefecture"] in PREFS else 99
        return (agoda_rank(f), a, p, f["name"])
    facs = sorted(facs, key=sort_key)
    total = len(facs)
    TYPE_LABEL = {"room": "客室サウナ", "villa": "棟・ヴィラ専用サウナ", "private": "貸切・プライベートサウナ", "other": "その他の形式", "unknown": "種別確認中"}
    def type_label(slug):
        parts = type_map_global.get(slug, "").split()
        return "＋".join(TYPE_LABEL.get(x, x) for x in parts) if parts else ""
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    band_counts = {"u30": sum(1 for f in elig if f["price_band"] in ("under15000","15000-30000")),
                   "mid": sum(1 for f in elig if f["price_band"] == "30000-50000"),
                   "o50": sum(1 for f in elig if f["price_band"] == "over50000")}

    # pref slug from existing pref pages (build-phase2 と同じ導出)
    pref_slug = {}
    for area in AREA_ORDER:
        d = ROOT/"area"/area
        if not d.is_dir(): continue
        for pf in d.glob("*.html"):
            t = pf.read_text(encoding="utf-8")
            m = re.search(r"<title>([^<]+?)のサウナ付き客室", t)
            if m: pref_slug[(area, m.group(1))] = pf.stem

    for f in facs:
        cap = parse_capacity(f.get("couple_basis"))
        f["_cap"] = cap
        eff = max(cap or 0, 2 if f.get("couple_fit") else 0)
        f["_eff"] = eff if eff else None
        f["_pref_slug"] = pref_slug.get((f["area"], f["prefecture"]))
    n_cap_parsed = sum(1 for f in facs if f["_cap"])
    n_couple = sum(1 for f in facs if f.get("couple_fit"))
    people_counts = {n: sum(1 for f in facs if (f["_eff"] or 0) >= n) for n in (1,2,3,4)}
    prices = sorted(f["price_min"] for f in facs if f.get("price_min") is not None)
    assert STOPS[0] >= prices[0], "STOPS[0] must be >= min price"
    print(f"total={total} capacity_parsed={n_cap_parsed} couple={n_couple} people={people_counts}")
    print(f"price_confirmed={len(prices)} min={prices[0]} max={prices[-1]}")

    tc = Counter()
    for f in facs:
        for x in type_map.get(f["slug"], "").split(): tc[x] += 1
    n_type_unknown = tc.get("unknown", 0)

    items = []
    for f in facs:
        pg = PRICE_GROUP.get(f.get("price_band"), "none")
        attrs = f' data-fac-item data-price-group="{pg}" data-area="{f["area"]}"'
        if f["_pref_slug"]: attrs += f' data-pref="{f["_pref_slug"]}"'
        if f["_eff"]: attrs += f' data-capacity="{f["_eff"]}"'
        if f.get("price_min") is not None and f.get("price_budget_eligible", True): attrs += f' data-price-min="{f["price_min"]}"'
        st = type_map.get(f["slug"])
        if st: attrs += f' data-sauna-type="{st}"'
        if f.get("couple_fit"): attrs += ' data-couple="1"'
        badges = ""
        if f.get("has_agoda_a8"):
            badges += '<span class="fac-badge agoda">Agoda予約可</span>'
        tl = type_label(f["slug"])
        if tl:
            badges += f'<span class="fac-badge stype">{esc(tl)}</span>'
        if f.get("couple_fit") and f.get("couple_basis"):
            b = f["couple_basis"][0] + (" ほか" if len(f["couple_basis"])>1 else "")
            badges += f'<span class="fac-badge couple">2人OK｜{esc(b)}</span>'
        if f.get("price_min") is not None:
            # P1 unit13: show the official basis (unit/conditions), not a bare amount
            badges += f'<span class="fac-badge price">1泊最安の目安 {esc(f.get("price_basis") or str(f["price_min"]))}</span>'
            if not f.get("price_budget_eligible", True):
                badges += '<span class="fac-badge stype">単位未確認のため予算フィルタ対象外</span>'
        items.append(f'<li class="fac-item"{attrs}><a class="fac-name" href="../{f["url"]}">{esc(f["name"])}</a><span class="fac-meta">{esc(f.get("prefecture") or f.get("area_name") or "")}</span>{badges}</li>')

    # unit21: 1人で と 2人で の件数が同一の間は 1人で チップを出さない（同一結果の重複軸を隠す。JS側の people=1 受け口は残す）
    people_axis = [(n, label) for n, label in [(1,"1人で"),(2,"2人で"),(3,"3人で"),(4,"4人以上")]
                   if not (n == 1 and people_counts[1] == people_counts[2])]
    people_chips = "".join(
        f'<button type="button" class="chip" data-filter-people="{n}" aria-pressed="false">{label}（{people_counts[n]}軒）</button>'
        for n, label in people_axis)
    area_chips = "".join(f'<button type="button" class="chip" data-filter-area="{a}" aria-pressed="false">{AREA_LABEL[a]}（{sum(1 for f in facs if f["area"]==a)}）</button>' for a in AREA_ORDER)
    # pref sub-rows
    sub_rows = []
    for a in AREA_ORDER:
        prefs_in = []
        for f in facs:
            if f["area"] == a and f["prefecture"] not in prefs_in: prefs_in.append(f["prefecture"])
        if len(prefs_in) <= 1: continue
        chips = "".join(
            f'<button type="button" class="chip chip--sub" data-filter-pref="{pref_slug.get((a,p),"")}" aria-pressed="false">{esc(p)}<span class="chip-n">{sum(1 for f in facs if f["area"]==a and f["prefecture"]==p)}</span></button>'
            for p in prefs_in)
        sub_rows.append(f'<div class="filter-row chip-sub" data-sub-for="{a}" hidden><span class="filter-label">{AREA_LABEL[a]}の都道府県</span><button type="button" class="chip chip--sub is-active" data-filter-pref="all" aria-pressed="true">{AREA_LABEL[a]}すべて</button>{chips}</div>')
    sub_html = "\n".join(sub_rows)
    # unit17 (2026-12-07): "other" was fully reclassified to 0; drop empty type chips
    type_chips = "".join(f'<button type="button" class="chip" data-filter-type="{v}" aria-pressed="false">{label}（{tc.get(v,0)}）</button>' for v,label in [("room","客室にサウナ"),("villa","棟・ヴィラ専用"),("private","貸切・プライベート"),("other","その他の形式")] if tc.get(v,0) > 0)
    stops_json = json.dumps(STOPS)
    pref_area = {}
    for f in facs:
        if f["_pref_slug"]: pref_area[f["_pref_slug"]] = f["area"]
    pref_area_json = html.escape(json.dumps(pref_area), quote=True)

    search_html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>サウナ付きの宿を条件で探す｜サウなお宿</title><meta name="description" content="サウナ付き客室とプライベートサウナのある宿{total}軒を、人数・予算・地域・サウナの種類で絞り込める検索ページ。公式情報の確認ベースで掲載しています。">
<link rel="stylesheet" href="../style.css?v=20261206f2"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="website"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="サウナ付きの宿を条件で探す｜サウなお宿"><meta property="og:description" content="サウナ付き客室とプライベートサウナのある宿{total}軒を条件で絞り込めます。"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/search/"><meta property="og:url" content="https://saunaoyado.com/search/"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage","name":"サウナ付きの宿を条件で探す","url":"https://saunaoyado.com/search/","isPartOf":{{"@type":"WebSite","name":"サウなお宿","url":"https://saunaoyado.com/"}}}}</script></head>
<body>
<header class="site"><div class="bar"><a class="logo" href="../index.html"><svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0f3524"/><g fill="none" stroke="#f3e9d2" stroke-width="3.4" stroke-linecap="round"><path d="M32 39c-3.5-5.5 3.5-8.5 1-14-1.8-4-5-5.5-4.5-10"/><path d="M20.5 39.5c-2.8-4.5 2.8-7 1-11.5"/><path d="M43.5 39.5c-2.8-4.5 2.8-7 1-11.5"/></g><g fill="#f3e9d2"><rect x="15" y="45" width="34" height="3.6" rx="1.8"/><rect x="15" y="50.5" width="34" height="3.6" rx="1.8"/></g></svg><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a><nav aria-label="メインメニュー"><a href="../search/" aria-current="page">探す</a><details class="nav-areas"><summary>エリア</summary><div class="nav-areas-panel"><a href="../area/hokkaido.html">北海道</a><a href="../area/tohoku.html">東北</a><a href="../area/kanto.html">関東</a><a href="../area/chubu.html">中部</a><a href="../area/kansai.html">関西</a><a href="../area/chugoku.html">中国</a><a href="../area/shikoku.html">四国</a><a href="../area/kyushu.html">九州</a><a href="../area/okinawa.html">沖縄</a><a class="all" href="../index.html#areas">すべてのエリア</a></div></details><a href="../articles/couples-sauna-rooms.html">ふたりで</a><details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel"><a href="../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a><a href="../articles/budget-under-30000.html">1泊30,000円未満（{band_counts["u30"]}軒）</a><a href="../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（{band_counts["mid"]}軒）</a><a href="../articles/budget-over-50000.html">1泊50,000円以上（{band_counts["o50"]}軒）</a></div></details><a href="../index.html#read">読みもの</a><a href="../about.html">運営者情報</a><a class="lang" href="../en/" lang="en" hreflang="en">English</a></nav></div></header>
<main>
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">条件で探す</span></nav>
<h1>条件で探す</h1>
<p>{total}軒を、人数・予算・地域・サウナの種類で絞れます。</p>
<p class="filter-note">並び順は、Agodaの予約リンクがあり料金も確認できている宿を前にしています（おすすめ順ではなく、予約と料金がその場で確認できる順です）。条件を指定すると、その条件の中でも同じ考え方で並びます。</p>
<div data-filter-root data-price-stops="{stops_json}" data-pref-area="{pref_area_json}">
<div class="filter-bar search-bar">
<div class="filter-row"><span class="filter-label">人数</span><button type="button" class="chip is-active" data-filter-people="all" aria-pressed="true">すべて</button>{people_chips}<span class="filter-note-inline">公式で定員を確認できた宿から絞ります</span></div>
<div class="filter-row filter-price"><label class="filter-label" for="f-price">予算の上限</label><input type="range" id="f-price" data-filter-price-range min="0" max="{len(STOPS)}" step="1" value="{len(STOPS)}" aria-valuetext="上限なし"><output id="f-price-out" data-price-output for="f-price">上限なし</output><button type="button" class="price-min-tag" data-price-min-tag hidden></button></div>
<div class="filter-row"><label class="check"><input type="checkbox" data-filter-unknown-price checked disabled> 料金未確認の宿も含める（<span data-unknown-price-count>{total-len(prices)}</span>軒）</label><span class="filter-note-inline">料金を確認できたのは{len(prices)}軒（{prices[0]:,}円〜{prices[-1]:,}円）。上限を決めると、この中から探します。</span></div>
<div class="filter-row"><span class="filter-label">地域</span><button type="button" class="chip is-active" data-filter-area="all" aria-pressed="true">すべて</button>{area_chips}</div>
{sub_html}
<div class="filter-row"><span class="filter-label">サウナ</span><button type="button" class="chip is-active" data-filter-type="all" aria-pressed="true">すべて</button>{type_chips}</div>
</div>
<p class="filter-note" id="type-unknown-note" hidden>サウナ種別を確認中の宿が{n_type_unknown}軒あります。 <button type="button" id="type-unknown-toggle" aria-pressed="false">確認中も表示</button></p>
<p class="filter-status" data-filter-status aria-live="polite"></p>
<p><a href="../search/">条件をすべて外す</a></p>
<p data-filter-empty hidden>この条件に合う宿はまだありません。条件をひとつ外してみてください。</p>
<ul class="fac-list">
{chr(10).join(items)}
</ul>
<p class="filter-note">人数の対象は、対象客室の定員を公式情報で確認できた宿だけです（2人で入れることが確認できた宿は「2人で」まで対象）。定員を確認できていない宿は、人数を指定すると表示されません。予算は対象客室の1泊最安の目安で、公式確認できた{len(prices)}軒のうち、価格の単位（1名あたり／1室あたり／1棟あたり等）が公式表記で確認できる{len(elig)}軒だけが対象です。単位を確認できない宿はカードに金額の根拠を表示しますが、予算フィルタには入れていません。表示は公式サイトの料金で、Agodaの総額は日程・人数・税の扱いで異なります。</p>
</div>
</main>
<footer class="site"><div class="foot-inner"><p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p><p><a href="../index.html">トップへ戻る</a></p></div></footer>
<script src="../filter.js?v=20261206f2" defer></script>
<script src="../motion.js" defer></script>
</body></html>
"""
    (ROOT/"search"/"index.html").write_text(search_html, encoding="utf-8")
    print("search/index.html regenerated")

    rep_items = []
    for f in [x for x in facs if x.get("has_agoda_a8") and x.get("price_min") is not None and x.get("price_budget_eligible", True)][:3]:
        b = ""
        b += '<span class="fac-badge agoda">Agoda予約可</span>'
        tl = type_label(f["slug"])
        if tl: b += f'<span class="fac-badge stype">{esc(tl)}</span>'
        if f.get("couple_fit") and f.get("couple_basis"): b += f'<span class="fac-badge couple">2人OK｜{esc(f["couple_basis"][0])}</span>'
        b += f'<span class="fac-badge price">1泊最安の目安 {esc(f.get("price_basis") or "")}</span>'
        rep_items.append(f'<li class="fac-item"><a class="fac-name" href="{f["url"]}">{esc(f["name"])}</a><span class="fac-meta">{esc(f.get("prefecture") or "")}</span>{b}</li>')

    # ---- top quick filter ----
    idxp = ROOT/"index.html"
    idx = idxp.read_text(encoding="utf-8")
    m = re.search(r"<!-- browse-section:start -->.*?<!-- browse-section:end -->", idx, re.S)
    assert m, "browse markers not found in index.html"
    area_links = "".join(f'<a class="chip" href="search/?area={a}">{AREA_LABEL[a]}</a>' for a in AREA_ORDER)
    people_links = "".join(f'<a class="chip" href="search/?people={n}">{label}</a>' for n, label in people_axis)
    quick = f"""<!-- browse-section:start -->
<section class="browse-v8" id="browse" aria-label="条件で探す">
<h2>日々の喧騒を忘れて、大切な人と最高のととのいを。</h2>
<p class="section-lead">ふつうのサウナは男女別で、せっかくの旅行でも、ととのう時間まで別々になってしまう。客室にサウナがあれば、誰の目も気にすることなく、大切な人と二人きりで一緒にサウナに入れる。条件に合う宿は、検索ページでそのまま絞り込めます。</p>
<nav class="quick-filter" aria-label="条件で探す">
<p class="quick-filter__label">条件で探す</p>
<div class="quick-filter__row"><span class="quick-filter__axis">人数</span>{people_links}</div>
<div class="quick-filter__row"><span class="quick-filter__axis">予算</span><a class="chip" href="search/?maxprice=30000">〜30,000円（{band_counts['u30']}軒）</a><a class="chip" href="articles/budget-30000-50000.html">30,000〜50,000円（{band_counts['mid']}軒）</a><a class="chip" href="articles/budget-over-50000.html">50,000円〜（{band_counts['o50']}軒）</a><span class="filter-note-inline">料金の単位まで確認できた{len(elig)}軒から</span></div>
<div class="quick-filter__row"><span class="quick-filter__axis">地域</span>{area_links}</div>
<a class="quick-filter__all" href="search/">全{total}軒から探す</a>
</nav>
<h3>まず候補になる宿</h3>
<p class="filter-note">Agodaの予約リンクがあり、料金の単位まで確認できている宿から3軒だけ置いています。全件は検索ページにあります。</p>
<ul class="fac-list">
{chr(10).join(rep_items)}
</ul>
</section>
<!-- browse-section:end -->"""
    idx = idx[:m.start()] + quick + idx[m.end():]
    idxp.write_text(idx, encoding="utf-8")
    print("index.html quick filter updated")

if __name__ == "__main__":
    main()
