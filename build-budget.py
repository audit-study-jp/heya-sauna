#!/usr/bin/env python3
"""サウなお宿 「予算から探す」ハブ生成スクリプト (v1, 2026-12-06)

役割:
  1. facilities.json (price-data.json マージ済み) から予算帯ハブ3ページを生成する
     - articles/budget-under-30000.html    (〜30,000円: under15000 + 15000-30000)
     - articles/budget-30000-50000.html     (30,000円以上50,000円未満)
     - articles/budget-over-50000.html      (50,000円以上)
  2. index.html の予算セクション (budget-section マーカー間) を実数で再生成する
  3. sitemap.xml にハブ3URLが無ければ追加する

料金の正本は price-data.json。金額は公式確認済みの対象客室1泊最安目安のみ。
帯のデータモデルは4帯 (under15000 / 15000-30000 / 30000-50000 / over50000)。
UI は under15000 の確認済みが1軒のみのため、v1 では下2帯を「〜30,000円」に統合する。
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).parent
DATE = "2026-12-07"
BASE = "https://saunaoyado.com"

HUBS = [
    {
        "file": "budget-under-30000.html",
        "bands": ["under15000", "15000-30000"],
        "label": "1泊 〜30,000円",
        "label_long": "1泊30,000円未満",
        "lead": "都市型ホテルの客室サウナから、素泊まりの小さな宿、一棟貸しまで。初めての客室サウナにも選びやすい帯です。",
    },
    {
        "file": "budget-30000-50000.html",
        "bands": ["30000-50000"],
        "label": "1泊 30,000円〜50,000円",
        "label_long": "1泊30,000円以上50,000円未満",
        "lead": "一棟貸しのヴィラや、客室サウナ付きのスイートが入り始める帯。週末のご褒美に選びやすい価格帯です。",
    },
    {
        "file": "budget-over-50000.html",
        "bands": ["over50000"],
        "label": "1泊 50,000円〜",
        "label_long": "1泊50,000円以上",
        "lead": "最上ランクの客室サウナが集まる帯。記念日の宿泊や、サウナそのものを目的にする旅に。",
    },
]

def esc(x):
    return x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

HEADER = """<header class="site"><div class="bar"><a class="logo" href="../index.html"><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a><nav aria-label="メインメニュー"><a href="../search/">探す</a><details class="nav-areas"><summary>エリア</summary><div class="nav-areas-panel"><a href="../area/hokkaido.html">北海道地方</a><a href="../area/tohoku.html">東北地方</a><a href="../area/kanto.html">関東地方</a><a href="../area/chubu.html">中部地方</a><a href="../area/kansai.html">関西地方</a><a href="../area/chugoku.html">中国地方</a><a href="../area/shikoku.html">四国地方</a><a href="../area/kyushu.html">九州地方</a><a href="../area/okinawa.html">沖縄</a><a class="all" href="../index.html#areas">すべてのエリア</a></div></details><a href="../articles/couples-sauna-rooms.html">ふたりで</a><details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel"><a href="../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a><a href="../articles/budget-under-30000.html">1泊30,000円未満（{u30}軒）</a><a href="../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（{mid}軒）</a><a href="../articles/budget-over-50000.html">1泊50,000円以上（{o50}軒）</a></div></details><a href="../index.html#read">読みもの</a><a href="../about.html">運営者情報</a><a class="lang" href="../en/" lang="en" hreflang="en">English</a></nav></div></header>"""

FOOTER = """<footer class="site"><div class="foot-inner"><div class="foot-grid"><div><a class="foot-logo" href="../index.html"><img src="../assets/mark.svg" alt="" width="34" height="34" loading="lazy">サウな<em>お宿</em></a><p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p></div><div><h2>エリアから探す</h2><ul><li><a href="../area/hokkaido.html">北海道地方</a></li><li><a href="../area/tohoku.html">東北地方</a></li><li><a href="../area/kanto.html">関東地方</a></li><li><a href="../area/chubu.html">中部地方</a></li><li><a href="../area/kansai.html">関西地方</a></li><li><a href="../area/chugoku.html">中国地方</a></li><li><a href="../area/shikoku.html">四国地方</a></li><li><a href="../area/kyushu.html">九州地方</a></li><li><a href="../area/okinawa.html">沖縄</a></li></ul></div><div><h2>このサイトについて</h2><ul><li><a href="../about.html">運営者情報</a></li><li><a href="../privacy.html">プライバシーポリシー</a></li><li><a href="../disclosure.html">広告・PR表記について</a></li><li><a href="../contact.html">お問い合わせ</a></li></ul></div></div><div class="foot-bottom"><span>サウなお宿 編集部</span><span>掲載情報は各ページ記載の公式確認日時点のものです</span></div></div></footer><script src="../motion.js" defer></script></body></html>"""

BASIS_NOTE = """<h2>料金の見方</h2>
<p>カード先頭の「確認額」は、このページの予算判定に使った金額です。対象客室について公式サイト・運営発表・公式予約表示で確認した1泊の目安で、1名あたり表示の施設は、対象客室の利用人数で合計した金額にそろえています（公式の原表記と換算の内訳はカードに併記）。サウナ利用が別料金で、その金額まで確認できない施設は、合計が確定しないため予算帯には入れていません。料金は時期・曜日・プランで変わります。実際の総額は、各施設ページのリンク先で、同じ日付・人数・対象客室を指定してご確認ください。</p>
<p>内訳（{DATE}集計）: 掲載全{total}軒のうち、料金を公式確認できたのは{confirmed}軒。そのうち、対象客室・人数条件・サウナ追加料の扱いが揃い、同じ条件で比べられる{eligible}軒だけを予算帯に掲載しています。残りの{excluded}軒は、単位や人数条件が確定しないため帯の外に置いています（各施設ページと検索カードには公式表記を表示）。料金未確認の施設は<a href="sauna-rooms-nationwide.html">全国まとめ</a>や<a href="../index.html#areas">エリアから探す</a>でご覧ください。目的からの選び方は<a href="choose-by-purpose-and-budget.html">目的別・予算別に選ぶサウナ付き客室</a>にまとめています。表示は公式サイトの料金で、Agodaの総額は日程・人数・税の扱いで異なります。</p>"""

def hub_page(hub, facs, total, confirmed, eligible_n=0, excluded_n=0):
    items = sorted([f for f in facs if f["price_band"] in hub["bands"] and f.get("price_budget_eligible", True)], key=lambda f: f["price_min"])
    n = len(items)
    title = f"サウナ付き客室を予算から探す｜{hub['label_long']}の宿 {n}軒｜サウなお宿"
    desc = (f"サウナ付き客室のある宿を予算で探す一覧。{hub['label_long']}の宿 {n}軒を、"
            "公式確認済みの対象客室1泊最安の目安つきで紹介します。料金未確認の施設は含みません。")
    url = f"{BASE}/articles/{hub['file']}"
    ld_article = json.dumps({"@context": "https://schema.org", "@type": "Article",
        "headline": f"予算から探すサウナ付き客室｜{hub['label_long']}の宿",
        "url": url, "author": {"@type": "Organization", "name": "サウなお宿 編集部"},
        "datePublished": DATE, "dateModified": DATE}, ensure_ascii=False)
    ld_bc = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "トップ", "item": f"{BASE}/"},
        {"@type": "ListItem", "position": 2, "name": "読みもの", "item": f"{BASE}/#read"},
        {"@type": "ListItem", "position": 3, "name": f"予算から探す｜{hub['label_long']}", "item": url}]}, ensure_ascii=False)
    ld_il = json.dumps({"@context": "https://schema.org", "@type": "ItemList",
        "name": f"{hub['label_long']}のサウナ付き客室のある宿", "numberOfItems": n,
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f["name"],
                             "url": f"{BASE}/{f['url']}"} for i, f in enumerate(items)]}, ensure_ascii=False)
    cards = []
    for f in items:
        note = f"<p>公式表記：{esc(f['price_basis'])}</p>"
        if f.get("price_note"):
            note += f"<p>{esc(f['price_note'])}</p>"
        cards.append(
            f'<div class="card"><h3><a href="../{f["url"]}">{esc(f["name"])}</a></h3>'
            f"<p>{esc(f['location'])}</p>"
            f'<p class="card-price"><strong>確認額 {f["price_min"]:,}円〜</strong>（対象客室の1泊目安）</p>{note}</div>')
    header = HEADER.format(u30=sum(1 for f in facs if f['price_band'] in ('under15000','15000-30000','under30000') and f.get('price_budget_eligible', True)), mid=sum(1 for f in facs if f['price_band']=='30000-50000' and f.get('price_budget_eligible', True)), o50=sum(1 for f in facs if f['price_band']=='over50000' and f.get('price_budget_eligible', True)))
    others = [h for h in HUBS if h["file"] != hub["file"]]
    others_html = "・".join(f'<a href="{h["file"]}">{h["label"]}</a>' for h in others)
    return f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{BASE}/assets/ogp.jpg"><link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld_article}</script><script type="application/ld+json">{ld_bc}</script><script type="application/ld+json">{ld_il}</script></head><body>
{header}
<main>
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><span class="current">予算から探す｜{hub['label_long']}</span></nav>
<h1>予算から探す｜{hub['label_long']}のサウナ付き客室</h1>
<p>{hub['lead']}このページの宿は、<strong>予算判定に使う確認額が安い順</strong>に並べています（{DATE}集計・料金確認済み{confirmed}軒のうち、同じ条件で比べられる{eligible_n}軒から、この帯は{n}軒）。</p>
<div class="grid">
{chr(10).join(cards)}
</div>
<p>ほかの予算帯: {others_html}</p>
{BASIS_NOTE.format(total=total, confirmed=confirmed, eligible=eligible_n, excluded=excluded_n, DATE=DATE)}
<p>掲載情報は各施設ページ記載の公式確認日時点のものです。最新の料金と空室は各施設の公式サイトと予約先でご確認ください。</p>
</main>
{FOOTER}
"""

def main():
    data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = data["facilities"]
    total = data["individual_pages"]
    confirmed = data["price_confirmed"]
    eligible_n = sum(1 for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True))
    excluded_n = confirmed - eligible_n
    for hub in HUBS:
        out = ROOT / "articles" / hub["file"]
        out.write_text(hub_page(hub, facs, total, confirmed, eligible_n, excluded_n), encoding="utf-8")
        n = sum(1 for f in facs if f["price_band"] in hub["bands"] and f.get("price_budget_eligible", True))
        print("wrote", out.name, n)

    # index.html の予算セクションを再生成
    counts = {h["file"]: sum(1 for f in facs if f["price_band"] in h["bands"] and f.get("price_budget_eligible", True)) for h in HUBS}
    section = f"""<!-- budget-section:start -->
<section class="budget-v8" aria-label="予算から探す"><h2>予算から探す</h2><p class="section-lead">一泊の目安から、行き先を絞る。料金を公式確認できた{confirmed}軒のうち、同じ条件で比べられる{eligible_n}軒を3つの価格帯に並べました（単位や人数条件が異なる残り{excluded_n}軒は各施設ページ・検索ページに公式表記を掲載）。</p><div class="grid"><div class="card rv"><span class="badge">{counts['budget-under-30000.html']}軒</span><h3><a href="articles/budget-under-30000.html">1泊 〜30,000円</a></h3><p>都市型の客室サウナから素泊まりの小さな宿まで。初めての客室サウナにも選びやすい帯です。</p></div><div class="card rv"><span class="badge">{counts['budget-30000-50000.html']}軒</span><h3><a href="articles/budget-30000-50000.html">1泊 30,000円〜50,000円</a></h3><p>一棟貸しのヴィラや客室サウナ付きスイートが入り始める、週末のご褒美の帯です。</p></div><div class="card rv"><span class="badge">{counts['budget-over-50000.html']}軒</span><h3><a href="articles/budget-over-50000.html">1泊 50,000円〜</a></h3><p>最上ランクの客室サウナが集まる帯。記念日や、サウナそのものが目的の旅に。</p></div></div><p class="rhythm-note">※金額は公式確認済みの対象客室1泊最安の目安です（{DATE}時点）。料金未確認の施設は順次確認中です。実際の総額は公式サイトと予約画面でご確認ください。</p></section>
<!-- budget-section:end -->"""
    idx = ROOT / "index.html"
    t = idx.read_text(encoding="utf-8")
    pat = re.compile(r"<!-- budget-section:start -->.*?<!-- budget-section:end -->", re.S)
    if pat.search(t):
        t = pat.sub(lambda _: section, t)
    else:
        anchor = '<h2 id="areas">エリアから探す</h2>'
        assert anchor in t, "anchor not found"
        t = t.replace(anchor, section + "\n" + anchor, 1)
    idx.write_text(t, encoding="utf-8")
    print("index.html budget section updated:", counts)

    # sitemap にハブを追加
    sm_path = ROOT / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    added = []
    for hub in HUBS:
        loc = f"{BASE}/articles/{hub['file']}"
        if loc not in sm:
            entry = f"<url><loc>{loc}</loc><lastmod>{DATE}</lastmod><priority>0.7</priority></url>"
            sm = sm.replace("</urlset>", entry + "</urlset>")
            added.append(hub["file"])
    if added:
        sm_path.write_text(sm, encoding="utf-8")
    print("sitemap added:", added)

if __name__ == "__main__":
    main()
