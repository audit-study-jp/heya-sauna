#!/usr/bin/env python3
"""サウなお宿 掲載データ正本の生成スクリプト (v7, 2026-12-06)

役割:
  1. hotel/*.html と area/*.html から施設一覧を機械抽出し facilities.json を再生成する
  2. facilities.json の実数で index.html / en/index.html の数字表示
     (data-gen 属性を持つ要素) を書き換える。数字を HTML に手書き固定しないための仕組み。

施設追加手順 (DESIGN.md v7 にも明記):
  施設ページ追加 + エリアページ反映 -> python3 generate_site_data.py -> 件数一致を確認 -> push
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]
AREAS = {"hokkaido":"北海道","tohoku":"東北","kanto":"関東","chubu":"中部","kansai":"関西","chugoku":"中国","shikoku":"四国","kyushu":"九州","okinawa":"沖縄"}
SUPPLEMENTARY = 1  # 補欠掲載1軒 (個別ページなし。index/関西カード表記が正本)

# カップル・夫婦向け判定 (2026-12-06 追加)。正本は「施設ページ本文を文脈確認した採用リスト」。
# 基準: 施設ページの公式確認済み記載から、次のいずれかを確認できること。
#   A ととのいチェア類が2台ある (2人で並んで休める)
#   B 水風呂と湯船など風呂が2槽ある (2人で行き来できる)
#   C 対象客室の定員が2名 (2名利用が仕様の客室)
# 機械パターンは新規候補の検出専用で、VERIFIED に無いヒットは警告のみ (自動採用しない)。
COUPLE_VERIFIED = {
    "richmond-sendai": ["インフィニティチェア2台（晩翠・花京院）", "水風呂と湯船の2槽"],
    "milione-jozankei": ["テラスにリクライニングチェア2台"],
    "hakone-fuga": ["テラスにととのいチェア2脚"],
    "hokkaido-hotel": ["テラスにととのい椅子2脚"],
    "androoms-sapporo": ["プレミアツイン定員2名", "貸切個室サウナも定員2名"],
    "base-layer-kobe": ["SAUNA QUEEN ROOM 定員2名・クイーンベッド"],
    "ci-koriyama": ["特別室は52.6㎡・各定員2名"],
    "dansetsu-sapporo": ["サウナ付きプレミアツイン（39㎡）が定員2名"],
    "fav-lux-miyazaki": ["40㎡キング・定員2名のサウナ付き客室"],
    "good-nature-kyoto": ["ガーデンビューテラスルーム定員2名・1日1室限定"],
    "hotel-mazarium": ["サウナツイン定員2名"],
    "hotel-nansui": ["Premium Sauna Suite 86㎡・定員2名（全33室中1室）"],
    "ishinoya-atami": ["サウナ定員2名"],
    "lien-tono": ["1泊2名まで・1日1組の古民家"],
    "tennojaku-amakusa": ["スイート定員2名"],
    "zumi-terrace-miyako": ["バレルサウナは定員2名推奨"],
}

def couple_candidates(text):
    """機械検出 (候補のみ)。施設ページHTMLから couple らしい記載を探す。"""
    t = re.sub(r"<script.*?</script>", " ", text, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    found = []
    for m in re.finditer(r"[^。]{0,40}(チェア|イス|椅子)[^。]{0,40}", t):
        if re.search(r"(2台|２台|2脚|２脚|2つ|２つ|二人分|2人分)", m.group(0)):
            found.append("chair2"); break
    if re.search(r"(水風呂と湯船|湯船も別に|2槽構成|水風呂・湯船)", t):
        found.append("tub2")
    m = re.search(r"<th>広さ・定員</th><td>([^<]+)</td>", text)
    if m and re.search(r"(定員|サウナ定員)\s*(2名|２名)|〜\s*(2名|２名)", m.group(1)):
        found.append("cap2")
    return found

def main():
    # slug -> area
    slug_area = {}
    for slug in AREAS:
        texts = [(ROOT/"area"/f"{slug}.html").read_text(encoding="utf-8")]
        sub = ROOT/"area"/slug
        if sub.exists(): texts += [q.read_text(encoding="utf-8") for q in sub.glob("*.html")]
        for text in texts:
            for s in set(re.findall(r'href="(?:\.\./)+hotel/([\w-]+)\.html"', text)):
                slug_area[s] = slug
    # v8: 施設ページ自身のパンくずのエリアリンクも正本に使う (都道府県不明施設の救済)
    for path in sorted((ROOT/"hotel").glob("*.html")):
        t0 = path.read_text(encoding="utf-8")
        cm = re.search(r'class="crumb".*?href="\.\./area/([a-z]+)\.html"', t0, re.S)
        m0 = cm
        if m0 and m0.group(1) in AREAS: slug_area.setdefault(path.stem, m0.group(1))
    facilities = []
    for path in sorted((ROOT/"hotel").glob("*.html")):
        slug = path.stem
        text = path.read_text(encoding="utf-8")
        m = re.search(r"<title>([^<]+)</title>", text)
        name = (m.group(1).split("｜")[0] if m else slug).strip()
        loc = ""
        lm = re.search(r"<th>所在地・アクセス</th><td>([^<]+)</td>", text)
        if lm: loc = lm.group(1).strip()
        # 郵便番号等で始まる所在地でも拾えるよう、先頭24字以内で最も早く現れる都道府県名を採用
        cand = [(loc.find(p), p) for p in PREFS if 0 <= loc.find(p) <= 24]
        pref = min(cand)[1] if cand else ""
        if not pref:
            # 都道府県名が省略され政令市名で始まる所在地のフォールバック（市→都道府県は一意）
            CITY_PREF = {"札幌市":"北海道","仙台市":"宮城県","さいたま市":"埼玉県","千葉市":"千葉県","横浜市":"神奈川県","川崎市":"神奈川県","相模原市":"神奈川県","新潟市":"新潟県","静岡市":"静岡県","浜松市":"静岡県","名古屋市":"愛知県","京都市":"京都府","大阪市":"大阪府","堺市":"大阪府","神戸市":"兵庫県","岡山市":"岡山県","広島市":"広島県","北九州市":"福岡県","福岡市":"福岡県","熊本市":"熊本県"}
            for city, cp in CITY_PREF.items():
                if loc.startswith(city): pref = cp; break
            if not pref and (loc.startswith("福岡・") or loc.startswith("福岡（")): pref = "福岡県"
        basis = COUPLE_VERIFIED.get(slug, [])
        cand = couple_candidates(text)
        if cand and not basis:
            print(f"COUPLE-CANDIDATE (要文脈確認・自動採用しない): {slug} {cand}", file=sys.stderr)
        facilities.append({
            "slug": slug, "name": name,
            "area": slug_area.get(slug, ""), "area_name": AREAS.get(slug_area.get(slug, ""), ""),
            "prefecture": pref, "location": loc,
            "has_agoda_a8": "a8mat" in text,
            "couple_fit": bool(basis),
            "couple_basis": basis,
            "url": f"hotel/{slug}.html",
        })
    # 料金データ (price-data.json が正本。手作業でキュレーションした公式確認済み料金のみ)
    # を facilities へマージする。再生成しても消えないよう、ここで毎回合成する。
    price_path = ROOT/"price-data.json"
    price_map = {}
    if price_path.exists():
        price_map = json.loads(price_path.read_text(encoding="utf-8")).get("facilities", {})
    for f in facilities:
        pd = price_map.get(f["slug"])
        if pd:
            f["price_band"] = pd["price_band"]
            f["price_min"] = pd["price_min"]
            f["price_basis"] = pd["price_basis"]
            if pd.get("price_note"): f["price_note"] = pd["price_note"]
        else:
            f["price_band"] = "unknown"
            f["price_min"] = None
            f["price_basis"] = ""
    by_band = {}
    for b in ["under15000", "15000-30000", "30000-50000", "over50000", "unknown"]:
        by_band[b] = sum(1 for f in facilities if f["price_band"] == b)
    by_area = {k: sum(1 for f in facilities if f["area"] == k) for k in AREAS}
    prefs = sorted({f["prefecture"] for f in facilities if f["prefecture"]})
    data = {
        "generated_from": "hotel/*.html + area/*.html (mechanical extraction)",
        "individual_pages": len(facilities),
        "supplementary": SUPPLEMENTARY,
        "total": len(facilities) + SUPPLEMENTARY,
        "areas": len(AREAS),
        "prefectures": len(prefs),
        "prefecture_list": prefs,
        "agoda_linked": sum(1 for f in facilities if f["has_agoda_a8"]),
        "by_area": by_area,
        "price_confirmed": len(facilities) - by_band["unknown"],
        "by_price_band": by_band,
        "facilities": facilities,
    }
    (ROOT/"facilities.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    # data-gen 属性の数字を実数へ差し替える
    repl = {
        "total": str(data["total"]), "pages": str(data["individual_pages"]),
        "supplementary": str(SUPPLEMENTARY), "areas": str(data["areas"]),
        "prefectures": str(data["prefectures"]), "agoda": str(data["agoda_linked"]),
    }
    for rel in ["index.html", "en/index.html"]:
        p = ROOT/rel
        if not p.exists(): continue
        t = p.read_text(encoding="utf-8")
        for key, val in repl.items():
            t = re.sub(rf'(<[^>]*data-gen="{key}"[^>]*>)[^<]*', rf'\g<1>{val}', t)
        for slug, cnt in by_area.items():
            t = re.sub(rf'(<[^>]*data-gen-area="{slug}"[^>]*>)[^<]*', rf'\g<1>{cnt}', t)
        p.write_text(t, encoding="utf-8")
    gen_pref_pages(data)
    print(json.dumps({k: data[k] for k in ["individual_pages","supplementary","total","areas","prefectures","agoda_linked","by_area"]}, ensure_ascii=False))
    return 0


PREF_SLUG = {"北海道":"hokkaido","青森県":"aomori","岩手県":"iwate","宮城県":"miyagi","秋田県":"akita","山形県":"yamagata","福島県":"fukushima","茨城県":"ibaraki","栃木県":"tochigi","群馬県":"gunma","埼玉県":"saitama","千葉県":"chiba","東京都":"tokyo","神奈川県":"kanagawa","新潟県":"niigata","富山県":"toyama","石川県":"ishikawa","福井県":"fukui","山梨県":"yamanashi","長野県":"nagano","岐阜県":"gifu","静岡県":"shizuoka","愛知県":"aichi","三重県":"mie","滋賀県":"shiga","京都府":"kyoto","大阪府":"osaka","兵庫県":"hyogo","奈良県":"nara","和歌山県":"wakayama","鳥取県":"tottori","島根県":"shimane","岡山県":"okayama","広島県":"hiroshima","山口県":"yamaguchi","徳島県":"tokushima","香川県":"kagawa","愛媛県":"ehime","高知県":"kochi","福岡県":"fukuoka","佐賀県":"saga","長崎県":"nagasaki","熊本県":"kumamoto","大分県":"oita","宮崎県":"miyazaki","鹿児島県":"kagoshima","沖縄県":"okinawa"}

def esc(x): return x.replace("&","&amp;").replace("<","&lt;")

def gen_pref_pages(data):
    """v8: 都道府県ページ生成 + エリアページを都道府県一覧へ階層化 + sitemap更新"""
    facs = data["facilities"]
    made = []
    for area_slug, area_name in AREAS.items():
        prefs = sorted({f["prefecture"] for f in facs if f["area"]==area_slug and f["prefecture"]})
        # 都道府県ページ
        for pref in prefs:
            lst = [f for f in facs if f["area"]==area_slug and f["prefecture"]==pref]
            def a8link(f):
                hp = ROOT/"hotel"/f'{f["slug"]}.html'
                if not hp.exists(): return ""
                m = re.search(r'href="(https://px\.a8\.net/[^"]+)"', hp.read_text(encoding="utf-8"))
                return f'<p><a href="{m.group(1)}" target="_blank" rel="sponsored noopener">agodaで総額を確認</a></p>' if m else ""
            PRICE_GROUP = {"under15000": "u30", "15000-30000": "u30", "30000-50000": "mid", "over50000": "o50"}
            def fac_attrs(f):
                a = f' data-fac-item data-price-group="{PRICE_GROUP.get(f.get("price_band"), "none")}"'
                if f.get("couple_fit"): a += ' data-couple="1"'
                return a
            rows = "".join(f'<div class="card"{fac_attrs(f)}><h3><a href="../../hotel/{f["slug"]}.html">{esc(f["name"])}</a></h3><p>{esc(f["location"])}</p>{a8link(f)}</div>\n' for f in lst)
            n_couple = sum(1 for f in lst if f.get("couple_fit"))
            if n_couple:
                filter_open = ('<div data-filter-root>\n'
                    '<div class="filter-bar"><span class="filter-label">絞り込み</span>'
                    f'<button type="button" class="chip is-active" data-filter-scene="all" aria-pressed="true">すべて（{len(lst)}軒）</button>'
                    f'<button type="button" class="chip" data-filter-scene="couple" aria-pressed="false">カップル・夫婦で（{n_couple}軒）</button></div>\n'
                    '<p class="filter-status" data-filter-status aria-live="polite"></p>\n')
                filter_close = '</div>\n'
            else:
                filter_open = ""; filter_close = ""
            page_url = f"https://saunaoyado.com/area/{area_slug}/{PREF_SLUG[pref]}.html"
            page_title = f"{pref}のサウナ付き客室とプライベートサウナのあるホテル・宿｜サウなお宿"
            page_desc = f"{pref}でサウナ付き客室のあるホテル・旅館と、館内で貸切利用できるプライベートサウナのある宿{len(lst)}軒を、公式情報の確認ベースで紹介します。対象客室・ロウリュ可否・水風呂の形まで確認できます。"
            ld_bc = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
                {"@type": "ListItem", "position": 2, "name": f"{area_name}の宿一覧", "item": f"https://saunaoyado.com/area/{area_slug}.html"},
                {"@type": "ListItem", "position": 3, "name": f"{pref}の宿一覧", "item": page_url}]}, ensure_ascii=False)
            ld_il = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": f"{pref}のサウナ付き客室とプライベートサウナのある宿", "numberOfItems": len(lst), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": f["name"], "url": f"https://saunaoyado.com/hotel/{f['slug']}.html"} for i, f in enumerate(lst)]}, ensure_ascii=False)
            html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title}</title><meta name="description" content="{page_desc}">
<link rel="stylesheet" href="../../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../../favicon.ico\" sizes=\"any\"><link rel="apple-touch-icon" href="../../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="website"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{page_title}"><meta property="og:description" content="{page_desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="{page_url}"><meta property="og:url" content="{page_url}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld_bc}</script><script type="application/ld+json">{ld_il}</script></head><body>
<header class="site"><div class="bar"><a class="logo" href="../../index.html"><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a><nav><a href="../{area_slug}.html">{area_name}</a><a href="../../about.html">運営者情報</a><span class="lang-switch"><a href="../../index.html">日本語</a><a href="../../en/index.html" hreflang="en">English</a></span></nav></div></header>
<main>
<nav class="crumb" aria-label="パンくず"><a href="../../index.html">トップ</a><span class="sep">›</span><a href="../{area_slug}.html">{area_name}の宿一覧</a><span class="sep">›</span><span class="current">{pref}の宿一覧</span></nav>
<h1>{pref}のサウナ付き客室とプライベートサウナのある宿</h1>
<p>{pref}で泊まれる、客室そのものにサウナが付いた「サウナ付き客室」の宿と、館内で貸切利用できるプライベートサウナのある宿、計{len(lst)}軒を掲載しています（{area_name}エリア）。各施設ページで対象客室・ロウリュ可否・水風呂の形と公式確認日を確認できます。</p>
<p class="hub-links">全国から探す: <a href="../../articles/sauna-rooms-nationwide.html">サウナ付き客室のある宿 全国まとめ</a>｜<a href="../../articles/private-sauna-hotels.html">プライベートサウナのあるホテル・宿まとめ</a></p>
<div class="pr-slot">このページにはアフィリエイト広告（PR）を含む場合があります。</div>
{filter_open}<div class="grid">
{rows}</div>
{filter_close}<nav class="area-next"><a href="../{area_slug}.html">← {area_name}の都道府県一覧へ戻る</a></nav>
</main>
<footer class="site"><div class="foot-inner"><div class="foot-bottom"><span>サウなお宿 編集部</span><span><a href="../../about.html">運営者情報</a>｜<a href="../../privacy.html">プライバシーポリシー</a>｜<a href="../../disclosure.html">広告・PR表記について</a>｜<a href="../../contact.html">お問い合わせ</a></span></div></div></footer>
<script src="../../motion.js" defer></script><script src="../../filter.js" defer></script></body></html>
"""
            out = ROOT/"area"/area_slug/f"{PREF_SLUG[pref]}.html"
            out.parent.mkdir(exist_ok=True); out.write_text(html, encoding="utf-8"); made.append(f"area/{area_slug}/{PREF_SLUG[pref]}.html")
        # エリアページ: 施設表/既存pref-list を都道府県一覧へ差し替え
        ap = ROOT/"area"/f"{area_slug}.html"
        if ap.exists() and prefs:
            t = ap.read_text(encoding="utf-8")
            items = ""
            for pref in prefs:
                lst = [f for f in facs if f["area"]==area_slug and f["prefecture"]==pref]
                names = "、".join(esc(f["name"].split("（")[0]) for f in lst[:3])
                items += f'<div class="card"><span class="badge">{len(lst)}軒</span><h3><a href="{area_slug}/{PREF_SLUG[pref]}.html">{pref}</a></h3><p>{names}{" ほか" if len(lst)>3 else ""}</p></div>\n'
            block = f'<h2>都道府県から探す</h2><div class="grid pref-list">\n{items}</div>'
            if '<div class="grid pref-list">' in t:
                t = re.sub(r'<h2>都道府県から探す</h2><div class="grid pref-list">.*?</div>\s*(?=<p class="filter-note">|<aside|<nav class="area-next")', block+"\n", t, flags=re.S)
            elif '<div class="table-wrap">' in t:
                t = re.sub(r'<div class="table-wrap">.*?</table></div>', block, t, flags=re.S, count=1)
            t = t.replace("../index.html#compare", f"{area_slug}.html")
            ap.write_text(t, encoding="utf-8")
    # sitemap に都道府県ページを追加
    sm = ROOT/"sitemap.xml"
    if sm.exists():
        t = sm.read_text(encoding="utf-8")
        for rel in made:
            loc = f"https://saunaoyado.com/{rel}"
            if loc not in t:
                t = t.replace("</urlset>", f'<url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>0.7</priority></url>' + chr(10) + '</urlset>')
        sm.write_text(t, encoding="utf-8")
    print("pref pages generated:", len(made))
    return made

if __name__ == "__main__":
    sys.exit(main())
