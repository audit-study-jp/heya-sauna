#!/usr/bin/env python3
"""サウなお宿 トップページ「その場で絞り込み」セクション生成スクリプト (2026-12-06)

役割:
  1. index.html のヒーロー直下に、絞り込みセクション (browse-section マーカー間) を生成する
     - シーン軸: カップル・夫婦で (facilities.json の couple_fit / couple_basis が正本)
     - 予算軸: price_band を UI 3帯 (u30 / mid / o50) に畳む。料金未確認は予算指定時に非表示
     - 地域軸: facilities.json の area (サイトの9エリア区分) を data-area 属性で付与し AND 連動
     - 絞り込みは filter.js がクライアントサイドで実行 (ページ遷移なし)
  2. index.html に filter.js の script タグが無ければ追加する

見出しは まお作のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」(文言変更不可)。
リードは対比構造 (ふつうのサウナは男女別で別々 vs 客室サウナは二人きりで一緒に) で書く。
データの正本は facilities.json (generate_site_data.py が hotel/*.html から再生成する)。
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).parent
AREA_ORDER = ["hokkaido", "tohoku", "kanto", "chubu", "kansai", "chugoku", "shikoku", "kyushu", "okinawa"]
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]
PRICE_GROUP = {"under15000": "u30", "15000-30000": "u30", "30000-50000": "mid", "over50000": "o50"}
AREA_LABEL = {"hokkaido": "北海道", "tohoku": "東北", "kanto": "関東", "chubu": "中部", "kansai": "関西", "chugoku": "中国", "shikoku": "四国", "kyushu": "九州", "okinawa": "沖縄"}
KEY_PHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"

def esc(x):
    return x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def main():
    data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = data["facilities"]
    total = len(facs)
    n_couple = sum(1 for f in facs if f.get("couple_fit"))
    n_price = sum(1 for f in facs if f.get("price_band") != "unknown")

    def sort_key(f):
        a = AREA_ORDER.index(f["area"]) if f["area"] in AREA_ORDER else 99
        p = PREFS.index(f["prefecture"]) if f["prefecture"] in PREFS else 99
        return (a, p, f["name"])
    facs = sorted(facs, key=sort_key)

    items = []
    for f in facs:
        pg = PRICE_GROUP.get(f.get("price_band"), "none")
        attrs = f' data-fac-item data-price-group="{pg}" data-area="{f["area"]}"'
        if f.get("couple_fit"):
            attrs += ' data-couple="1"'
        meta = f.get("prefecture") or f.get("area_name") or ""
        badges = ""
        if f.get("couple_fit") and f.get("couple_basis"):
            b = f["couple_basis"][0] + (" ほか" if len(f["couple_basis"]) > 1 else "")
            badges += f'<span class="fac-badge couple">2人OK｜{esc(b)}</span>'
        if f.get("price_min") is not None:
            badges += f'<span class="fac-badge price">1泊最安の目安 {f["price_min"]:,}円〜</span>'
        items.append(
            f'<li class="fac-item"{attrs}><a class="fac-name" href="{f["url"]}">{esc(f["name"])}</a>'
            f'<span class="fac-meta">{esc(meta)}</span>{badges}</li>')
    items_html = "\n".join(items)

    area_chips = "".join(
        f'<button type="button" class="chip" data-filter-area="{a}" aria-pressed="false">{AREA_LABEL[a]}</button>'
        for a in AREA_ORDER)
    area_bar = (f'<span class="filter-label">地域</span>'
                f'<button type="button" class="chip is-active" data-filter-area="all" aria-pressed="true">指定なし</button>'
                f'{area_chips}')

    section = f"""<!-- browse-section:start -->
<section class="browse-v8" id="browse" aria-label="条件で探す">
<div data-filter-root>
<h2>{KEY_PHRASE}</h2>
<p class="section-lead">ふつうのサウナは男女別で、せっかくの旅行でも、ととのう時間まで別々になってしまう。客室にサウナがあれば、誰の目も気にすることなく、大切な人と二人きりで一緒にサウナに入れる。全{total}軒の中から、2人で一緒に入れることが公式情報で確認できた宿だけに、その場で絞り込めます。予算の目安や地域でも絞れます。</p>
<div class="filter-bar"><span class="filter-label">誰と</span><button type="button" class="chip is-active" data-filter-scene="all" aria-pressed="true">すべて</button><button type="button" class="chip" data-filter-scene="couple" aria-pressed="false">カップル・夫婦で（{n_couple}軒）</button><span class="filter-label">予算（1泊の目安）</span><button type="button" class="chip is-active" data-filter-price="all" aria-pressed="true">指定なし</button><button type="button" class="chip" data-filter-price="u30" aria-pressed="false">〜30,000円</button><button type="button" class="chip" data-filter-price="mid" aria-pressed="false">30,000円〜50,000円</button><button type="button" class="chip" data-filter-price="o50" aria-pressed="false">50,000円〜</button>{area_bar}</div>
<p class="filter-status" data-filter-status aria-live="polite"></p>
<ul class="fac-list">
{items_html}
</ul>
<p class="filter-empty" data-filter-empty hidden>この条件に合う宿は、まだ確認できていません。条件を変えてお試しください。</p>
<p class="filter-note">「カップル・夫婦で」の対象は、対象客室にサウナがあり、その客室に2名で泊まれること（定員2名以上）を公式情報で確認できた宿だけです。ととのいチェアが2台ある／水風呂と湯船の2槽がある、といった「2人で一緒に過ごせる条件」もあわせて確認しています（詳しくは各宿の「2人OK」バッジと<a href="articles/couples-sauna-rooms.html">特集「カップル・夫婦で楽しむサウナ付き客室」</a>にまとめています）。予算の対象は料金を公式確認できた{n_price}軒のみで、金額未確認の宿は予算を指定すると表示されません。金額は対象客室の1泊最安の目安です。</p>
</div>
</section>
<!-- browse-section:end -->"""

    idx = ROOT / "index.html"
    t = idx.read_text(encoding="utf-8")
    pat = re.compile(r"<!-- browse-section:start -->.*?<!-- browse-section:end -->", re.S)
    if pat.search(t):
        t = pat.sub(lambda _: section, t)
    else:
        anchor = '<section class="intro-v8">'
        assert anchor in t, "anchor (intro-v8) not found"
        t = t.replace(anchor, section + "\n" + anchor, 1)
    if "filter.js" not in t:
        t = t.replace('<script src="motion.js" defer></script>',
                      '<script src="motion.js" defer></script><script src="filter.js" defer></script>', 1)
    idx.write_text(t, encoding="utf-8")
    print(f"index.html browse section updated: total={total} couple={n_couple} price_confirmed={n_price}")

if __name__ == "__main__":
    main()
