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
AREA_LABEL = {"hokkaido":"北海道","tohoku":"東北地方","kanto":"関東地方","chubu":"中部地方","kansai":"関西地方","chugoku":"中国地方","shikoku":"四国地方","kyushu":"九州地方","okinawa":"沖縄"}
PRICE_GROUP = {"under15000":"u30","15000-30000":"u30","30000-50000":"mid","over50000":"o50"}
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]
STOPS = [15000,20000,25000,30000,40000,50000,60000,80000,100000,150000]

def esc(x): return html.escape(html.unescape(str(x)), quote=True)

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
    # P1-5 (Astra 2026-12-07): 表示は「場所」と「利用条件」の2軸に分ける。
    # room=客室内 / villa=棟・敷地内専用 (場所), private=貸切利用 (条件)。
    # private のみで場所が特定できない場合は、場所を「専用スペース（場所は施設ページで確認）」とする。
    def type_badges(slug):
        parts = type_map_global.get(slug, "").split()
        out = []
        places = []
        if "room" in parts: places.append("客室内")
        if "villa" in parts: places.append("棟・敷地内専用")
        if places:
            out.append(f'<span class="fac-badge stype">場所：{"・".join(places)}</span>')
        elif "private" in parts:
            out.append('<span class="fac-badge stype">場所：専用スペース（詳細は施設ページ）</span>')
        if "private" in parts:
            out.append('<span class="fac-badge stype">利用条件：貸切・プライベート</span>')
        if "other" in parts:
            out.append('<span class="fac-badge stype">その他の形式</span>')
        return "".join(out)
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    band_counts = {"u30": sum(1 for f in elig if f["price_band"] in ("under15000","15000-30000","under30000")),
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
            badges += '<span class="fac-badge agoda">Agodaで空室・総額を確認</span>'
        badges += type_badges(f["slug"])
        if f.get("couple_fit") and f.get("couple_basis"):
            b = f["couple_basis"][0] + (" ほか" if len(f["couple_basis"])>1 else "")
            badges += f'<span class="fac-badge couple">2名宿泊可｜{esc(b)}</span>'
        if f.get("sauna_pair_ok"):
            badges += '<span class="fac-badge couple">サウナ2名同時利用可（公式確認）</span>'
        if f.get("price_min") is not None:
            # P1 unit13 + P1-2/P2-3 (Astra): 予算判定に使う比較額を先頭に出し、
            # 公式の原表記 (単位・条件) をその後に続ける。判定対象外の施設は
            # 比較額を主価格として出さない。
            if f.get("price_budget_eligible", True):
                badges += f'<span class="fac-badge price">確認額 {f["price_min"]:,}円〜｜公式表記：{esc(f.get("price_basis") or "")}</span>'
            else:
                badges += f'<span class="fac-badge price">料金の公式表記：{esc(f.get("price_basis") or "")}</span>'
                badges += '<span class="fac-badge stype">条件が揃わないため予算フィルタ対象外</span>'
        items.append(f'<li class="fac-item"{attrs}><a class="fac-name" href="../{f["url"]}">{esc(f["name"])}</a><span class="fac-meta">{esc(f.get("prefecture") or f.get("area_name") or "")}</span>{badges}</li>')

    # unit21: 1人で と 2人で の件数が同一の間は 1人で を出さない（同一結果の重複軸を隠す。JS側の people=1 受け口は残す）
    # search-ux 2026-12-07: 人数・地域・都道府県はチップでなくセレクト（プルダウン）にする。
    people_axis = [(n, label) for n, label in [(1,"1人で"),(2,"2人で"),(3,"3人で"),(4,"4人以上")]
                   if not (n == 1 and people_counts[1] == people_counts[2])]
    people_options = f'<option value="all">指定なし（全{total}軒）</option>' + "".join(
        f'<option value="{n}">{label}（{people_counts[n]}軒）</option>'
        for n, label in people_axis)
    area_options = f'<option value="all">すべての地域（全{total}軒）</option>' + "".join(
        f'<option value="{a}">{AREA_LABEL[a]}（{sum(1 for f in facs if f["area"]==a)}軒）</option>' for a in AREA_ORDER)
    pref_options = '<option value="all">すべての都道府県</option>'
    for a in AREA_ORDER:
        prefs_in = []
        for f in facs:
            if f["area"] == a and f["prefecture"] not in prefs_in: prefs_in.append(f["prefecture"])
        for p in prefs_in:
            slug_p = pref_slug.get((a, p), "")
            if not slug_p: continue
            pref_options += f'<option value="{slug_p}" data-area="{a}">{esc(p)}（{sum(1 for f in facs if f["area"]==a and f["prefecture"]==p)}軒）</option>'
    sub_html = ""
    # unit17 (2026-12-07): "other" was fully reclassified to 0; drop empty type chips
    type_chips = "".join(f'<button type="button" class="chip" data-filter-type="{v}" aria-pressed="false">{label}（{tc.get(v,0)}）</button>' for v,label in [("room","場所：客室内"),("villa","場所：棟・敷地内専用"),("private","利用条件：貸切・プライベート"),("other","その他の形式")] if tc.get(v,0) > 0)
    # P2-2 (Astra): 種別確認中が0軒の間は、選んでも候補が増えないトグルを生成しない
    type_unknown_note = (f'<p class="filter-note" id="type-unknown-note" hidden>サウナ種別を確認中の宿が{n_type_unknown}軒あります。 <button type="button" id="type-unknown-toggle" aria-pressed="false">確認中も表示</button></p>' if n_type_unknown > 0 else "")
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
<header class="site"><div class="bar"><a class="logo" href="../index.html"><svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0f3524"/><g fill="none" stroke="#f3e9d2" stroke-width="3.4" stroke-linecap="round"><path d="M32 39c-3.5-5.5 3.5-8.5 1-14-1.8-4-5-5.5-4.5-10"/><path d="M20.5 39.5c-2.8-4.5 2.8-7 1-11.5"/><path d="M43.5 39.5c-2.8-4.5 2.8-7 1-11.5"/></g><g fill="#f3e9d2"><rect x="15" y="45" width="34" height="3.6" rx="1.8"/><rect x="15" y="50.5" width="34" height="3.6" rx="1.8"/></g></svg><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a><nav aria-label="メインメニュー"><a href="../search/" aria-current="page">探す</a><details class="nav-areas"><summary>エリア</summary><div class="nav-areas-panel"><a href="../area/hokkaido.html">北海道</a><a href="../area/tohoku.html">東北地方</a><a href="../area/kanto.html">関東地方</a><a href="../area/chubu.html">中部地方</a><a href="../area/kansai.html">関西地方</a><a href="../area/chugoku.html">中国地方</a><a href="../area/shikoku.html">四国地方</a><a href="../area/kyushu.html">九州地方</a><a href="../area/okinawa.html">沖縄</a><a class="all" href="../index.html#areas">すべてのエリア</a></div></details><a href="../articles/couples-sauna-rooms.html">ふたりで</a><details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel"><a href="../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a><a href="../articles/budget-under-30000.html">1泊30,000円未満（{band_counts["u30"]}軒）</a><a href="../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（{band_counts["mid"]}軒）</a><a href="../articles/budget-over-50000.html">1泊50,000円以上（{band_counts["o50"]}軒）</a></div></details><a href="../articles/">読みもの</a><a href="../about.html">運営者情報</a><a class="lang" href="../en/" lang="en" hreflang="en">English</a></nav></div></header>
<main>
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">条件で探す</span></nav>
<h1>条件で探す</h1>
<p>{total}軒を、人数・予算・地域・サウナの種類で絞れます。</p>
<p class="filter-note">並び順：予約リンク・料金確認済みを優先（おすすめ順ではありません）。下の「並び替え」で、予算判定に使う確認額が安い順にもできます。</p>
<div data-filter-root data-price-stops="{stops_json}" data-pref-area="{pref_area_json}">
<div class="filter-bar search-bar">
<div class="filter-row"><span class="filter-label">サウナ</span><button type="button" class="chip is-active" data-filter-type="all" aria-pressed="true">すべて</button>{type_chips}</div>
<div class="filter-row ux-row"><label class="filter-label" for="f-area">地域</label><select id="f-area" data-filter-area-select>{area_options}</select><label class="filter-label" for="f-pref">都道府県</label><select id="f-pref" data-filter-pref-select>{pref_options}</select><span class="filter-note-inline">地域を選ぶと、その地域の都道府県だけが選べるようになります。</span></div>
<div class="filter-row ux-row"><label class="filter-label" for="f-people">人数（宿泊）</label><select id="f-people" data-filter-people-select>{people_options}</select><span class="filter-note-inline">対象客室の定員を公式で確認できた宿から絞ります。「2人で」は2名で泊まれる宿で、サウナに2名同時に入れる宿とは別です（同時利用が確認できた宿には「サウナ2名同時利用可」と表示しています）</span></div>
<div class="filter-row filter-price ux-price"><span class="filter-label" id="f-price-label">予算（1泊の確認額）</span><div class="dual-range" role="group" aria-labelledby="f-price-label"><label class="dual-range__lab" for="f-price-min">下限</label><input type="range" id="f-price-min" data-filter-price-min-range min="0" max="{len(STOPS)}" step="1" value="0" aria-valuetext="下限なし"><label class="dual-range__lab" for="f-price-max">上限</label><input type="range" id="f-price-max" data-filter-price-range min="0" max="{len(STOPS)}" step="1" value="{len(STOPS)}" aria-valuetext="上限なし"></div><output id="f-price-out" data-price-output for="f-price-min f-price-max">下限なし 〜 上限なし</output><button type="button" class="price-min-tag" data-price-min-tag hidden></button></div>
<div class="filter-row"><label class="check"><input type="checkbox" data-filter-unknown-price checked disabled> 料金未確認の宿も含める（<span data-unknown-price-count>{total-len(prices)}</span>軒）</label><span class="filter-note-inline">料金を確認できたのは{len(prices)}軒。そのうち、対象客室・人数条件・サウナ追加料の扱いが揃い、金額を比べられる{len(elig)}軒だけが予算の対象です。</span></div>
<div class="filter-row"><label class="filter-label" for="f-sort">並び替え</label><select id="f-sort" data-filter-sort><option value="default">予約リンク・料金確認済みを優先</option><option value="price">確認額が安い順（予算対象の宿が先）</option></select></div>
</div>
{type_unknown_note}
<p class="filter-status" data-filter-status aria-live="polite"></p>
<p><a href="../search/">条件をすべて外す</a></p>
<div data-filter-empty hidden><p>この条件に合う宿はまだありません。<span data-filter-empty-hint></span></p><p><button type="button" data-clear-price>予算の条件だけ外す</button> <button type="button" data-clear-people>人数の条件だけ外す</button> <button type="button" data-clear-area>地域・都道府県の条件だけ外す</button> <a href="../search/">すべての条件を外す</a></p></div>
<ul class="fac-list">
{chr(10).join(items)}
</ul>
<p class="filter-note">人数の対象は、対象客室の定員を公式情報で確認できた宿だけです。定員を確認できていない宿は、人数を指定すると表示されません。「2人で」は2名で泊まれることの確認で、サウナ室に2名同時に入れることの確認ではありません（同時利用は別表示）。予算は、公式確認できた{len(prices)}軒のうち、対象客室・人数条件・サウナ追加料の扱いが揃い、同じ条件で比べられる{len(elig)}軒だけが対象です。比べられない宿はカードに公式表記を表示しますが、予算フィルタには入れていません。カードの「確認額」は予算判定に使う金額で、公式の原表記（単位・条件）を併記しています。表示は公式サイトの料金で、Agodaの総額は日程・人数・税の扱いで異なります。</p>
</div>
</main>
<footer class="site"><div class="foot-inner"><p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p><p><a href="../index.html">トップへ戻る</a></p></div></footer>
<script src="../filter.js?v=20261206f2" defer></script>
<script src="../motion.js" defer></script>
</body></html>
"""
    (ROOT/"search"/"index.html").write_text(search_html, encoding="utf-8")
    print("search/index.html regenerated")

    # P2-1/導線 (Astra): トップの3軒は「Agoda順の先頭3軒」ではなく、サウナの
    # 場所が違う代表として選ぶ (客室内 / 棟・敷地内専用 / 貸切)。地域も分ける。
    rep_pool = [x for x in facs if x.get("has_agoda_a8") and x.get("price_min") is not None and x.get("price_budget_eligible", True)]
    rep_items = []
    picked = []
    for want in ("room", "villa", "private"):
        for f in rep_pool:
            if f["slug"] in [p["slug"] for p in picked]: continue
            if want not in type_map.get(f["slug"], "").split(): continue
            if any(p["area"] == f["area"] for p in picked) and len(picked) < 2: continue
            picked.append(f); break
    for f in picked[:3]:
        b = ""
        b += '<span class="fac-badge agoda">Agodaで空室・総額を確認</span>'
        b += type_badges(f["slug"])
        if f.get("couple_fit") and f.get("couple_basis"): b += f'<span class="fac-badge couple">2名宿泊可｜{esc(f["couple_basis"][0])}</span>'
        if f.get("sauna_pair_ok"): b += '<span class="fac-badge couple">サウナ2名同時利用可（公式確認）</span>'
        b += f'<span class="fac-badge price">確認額 {f["price_min"]:,}円〜｜公式表記：{esc(f.get("price_basis") or "")}</span>'
        rep_items.append(f'<li class="fac-item"><a class="fac-name" href="{f["url"]}">{esc(f["name"])}</a><span class="fac-meta">{esc(f.get("prefecture") or "")}</span>{b}</li>')

    # ---- top quick filter ----
    idxp = ROOT/"index.html"
    idx = idxp.read_text(encoding="utf-8")
    m = re.search(r"<!-- browse-section:start -->.*?<!-- browse-section:end -->", idx, re.S)
    assert m, "browse markers not found in index.html"
    # search-ux 2026-12-07: トップも検索ページと同じ操作感にする。
    # 人数・地域・都道府県はセレクト、予算は下限〜上限の双方向スライダー。
    # ライブ件数は quick-search.js が下記 JSON (実データ由来) で数える。数値のハードコードなし。
    qf_data = [{"p": (f["price_min"] if (f.get("price_min") is not None and f.get("price_budget_eligible", True)) else None),
                "c": (f["_eff"] or 0), "a": f["area"], "s": (f["_pref_slug"] or "")} for f in facs]
    qf_json = html.escape(json.dumps({"stops": STOPS, "facs": qf_data}, ensure_ascii=False), quote=True)
    quick = f"""<!-- browse-section:start -->
<section class="browse-v8" id="browse" aria-label="条件で探す">
<h2>日々の喧騒を忘れて、大切な人と最高のととのいを。</h2>
<p class="section-lead">ふつうのサウナは男女別で、せっかくの旅行でも、ととのう時間まで別々になってしまう。泊まる部屋や棟に専用のサウナがあれば、誰の目も気にすることなく、ふたりのペースで熱と水を行き来できる。サウナ室に2人同時に入れるかどうかは宿ごとに違うため、公式確認できた宿には「サウナ2名同時利用可」と分けて表示しています。条件に合う宿は、検索ページでそのまま絞り込めます。</p>
<form class="quick-filter qf" id="quick-filter" data-qf="{qf_json}" aria-label="条件で探す">
<p class="quick-filter__label">条件で探す</p>
<div class="qf-grid">
<div class="qf-field"><label for="qf-people">人数</label><select id="qf-people">{people_options}</select></div>
<div class="qf-field"><label for="qf-area">地域</label><select id="qf-area">{area_options}</select></div>
<div class="qf-field"><label for="qf-pref">都道府県</label><select id="qf-pref">{pref_options}</select></div>
</div>
<div class="qf-field qf-price"><span class="qf-price-label" id="qf-price-label">予算（1泊の確認額）</span>
<div class="dual-range" role="group" aria-labelledby="qf-price-label"><label class="dual-range__lab" for="qf-price-min">下限</label><input type="range" id="qf-price-min" min="0" max="{len(STOPS)}" step="1" value="0" aria-valuetext="下限なし"><label class="dual-range__lab" for="qf-price-max">上限</label><input type="range" id="qf-price-max" min="0" max="{len(STOPS)}" step="1" value="{len(STOPS)}" aria-valuetext="上限なし"></div>
<p class="qf-price-out"><output id="qf-price-out" for="qf-price-min qf-price-max">下限なし 〜 上限なし</output><span class="filter-note-inline">金額を比べられるのは料金の単位まで確認できた{len(elig)}軒です</span></p>
<label class="check"><input type="checkbox" id="qf-unknown" checked> 料金未確認の宿も含める</label>
</div>
<p class="qf-count" aria-live="polite">この条件で <strong id="qf-count">{total}</strong> 軒</p>
<p class="qf-zero" id="qf-zero" hidden>この条件に合う宿はまだありません。予算の幅を広げるか、都道府県を「すべての都道府県」に戻すと候補が戻ります。</p>
<a class="btn qf-go" id="qf-go" href="search/">この条件で探す</a>
</form>
<script src="quick-search.js?v=20261207" defer></script>
<h3>サウナの場所が違う3軒を比べる</h3>
<p class="filter-note">客室内・棟専用・館内貸切では、部屋を出ずに入れるかどうかが変わります。場所の違う代表3軒を置いています。全件は検索ページにあります。</p>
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

# fable2 (2026-12-08): search thumbs are added by patch-fable2-20261208.py (data-sauna-type -> kanji thumb). Re-run it after regenerating search/index.html.

# fable2 (2026-12-08): search thumbs are added by patch-fable2-20261208.py (data-sauna-type -> kanji thumb). Re-run it after regenerating search/index.html.
