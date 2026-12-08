#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-pass-a.py — サウなお宿 SEO監査（agy Pass A）一括実装パッチスクリプト

実装内容:
■1. キーワードカニバリゼーションの解消
  - 都道府県ページの二重構造 (/area/<地方>/<県>.html と /articles/<県>-sauna-rooms.html) を /area/ 側へ一本化
    (沖縄は /area/okinawa.html へ直結):
    - articles側都道府県ページ (41件) の canonical / og:url を対応する /area/ URLへ変更
    - sitemap.xml から除外
    - サイト内の内部リンクを /area/ 側へ付け替え
    - articles側の固有解説本文（見出し・選び方・比較解説）を対応する /area/ ページへマージ
  - 地方重複記事 (/articles/kansai-sauna-rooms.html -> /area/kansai.html,
    /articles/shikoku-sauna-rooms.html -> /area/shikoku.html) も同様に /area/ 側へ統合・本文マージ
  - /area/hokkaido/hokkaido.html -> /area/hokkaido.html、
    /area/okinawa/okinawa.html -> /area/okinawa.html を地方トップ側正として canonical・sitemap・内部リンクを統一
  - 重複テーマ記事の統合:
    - /articles/under-30000-sauna-rooms.html -> /articles/budget-under-30000.html
    - /articles/winter-sauna-rooms.html -> /articles/snow-season-sauna-rooms.html
    - /articles/pool-after-sauna.html -> /articles/private-pool-sauna-rooms.html
  - 二重施設ページの統合:
    - /articles/hisoca-ikebukuro.html -> /hotel/hotel-hisoca-ikebukuro.html
  - seo-target-queries.md の地名系クエリの受け手表記を /area/ 側へ更新

■2. 構造化データの充実
  - 全265施設ページ (/hotel/*.html) のパンくず表示 (<nav class="crumb">) の都道府県階層欠落6件と
    北海道・沖縄の重複階層を正規化し、BreadcrumbList JSON-LD を画面表示のパンくずと完全一致させる
  - 全265施設ページの LodgingBusiness JSON-LD に、既存確認済みデータのみから
    image・address(addressRegion/postalCode)・geo(既存データに緯度経度がある場合のみ)・
    priceRange(価格確認済み83施設のみ)・amenityFeature(確認済みサウナ/ロウリュ/水風呂/外気浴/2名同時利用のみ) を追加
  - 地方トップ4件 (chubu/kansai/kanto/shikoku) の BreadcrumbList JSON-LD 混入要素も正規化

制約遵守:
  - 冪等（何度実行しても同じ結果になる）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および全アフィリエイトリンクURLは一切変更しない
  - DESIGN.md キーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 既存の確認済みデータに無い事実・数値・座標は一切捏造しない
"""
import json
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "https://saunaoyado.com"
TODAY = "2026-12-08"

PREF_SLUG = {
    "北海道": "hokkaido", "青森県": "aomori", "岩手県": "iwate", "宮城県": "miyagi",
    "秋田県": "akita", "山形県": "yamagata", "福島県": "fukushima",
    "茨城県": "ibaraki", "栃木県": "tochigi", "群馬県": "gunma", "埼玉県": "saitama",
    "千葉県": "chiba", "東京都": "tokyo", "神奈川県": "kanagawa",
    "新潟県": "niigata", "富山県": "toyama", "石川県": "ishikawa", "福井県": "fukui",
    "山梨県": "yamanashi", "長野県": "nagano", "岐阜県": "gifu", "静岡県": "shizuoka",
    "愛知県": "aichi", "三重県": "mie",
    "滋賀県": "shiga", "京都府": "kyoto", "大阪府": "osaka", "兵庫県": "hyogo",
    "奈良県": "nara", "和歌山県": "wakayama",
    "鳥取県": "tottori", "島根県": "shimane", "岡山県": "okayama", "広島県": "hiroshima",
    "山口県": "yamaguchi",
    "徳島県": "tokushima", "香川県": "kagawa", "愛媛県": "ehime", "高知県": "kochi",
    "福岡県": "fukuoka", "佐賀県": "saga", "長崎県": "nagasaki", "熊本県": "kumamoto",
    "大分県": "oita", "宮崎県": "miyazaki", "鹿児島県": "kagoshima",
    "沖縄県": "okinawa",
}
SLUG_PREF = {v: k for k, v in PREF_SLUG.items()}
AREA_NAME = {
    "hokkaido": "北海道地方", "tohoku": "東北地方", "kanto": "関東地方", "chubu": "中部地方",
    "kansai": "関西地方", "chugoku": "中国地方", "shikoku": "四国地方", "kyushu": "九州地方",
    "okinawa": "沖縄",
}

EXCLUDE_DIRS = {
    "preview", "build", "critical-review-20261206",
    "critical-review-20261207-astra", "critical-review-20261207-fable",
}


def iter_site_html():
    files = []
    for p in sorted(ROOT.rglob("*.html")):
        rel_parts = p.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in rel_parts):
            continue
        if p.name in ("TEMPLATE-hotel.html", "googlee60f24ba5b99b853.html"):
            continue
        files.append(p)
    return files


def build_canonical_map(facs):
    """統合元 (non-canonical site-relative path) -> 統合先 (canonical site-relative path)"""
    pref_to_area = {}
    for f in facs:
        if f.get("prefecture") and f.get("area"):
            pref_to_area[f["prefecture"]] = f["area"]

    cmap = {}
    # 1. 都道府県記事 (41件) -> /area/<地方>/<県>.html (沖縄は /area/okinawa.html)
    for pref, pslug in PREF_SLUG.items():
        art_rel = f"articles/{pslug}-sauna-rooms.html"
        if (ROOT / art_rel).exists():
            if pslug == "okinawa":
                cmap[art_rel] = "area/okinawa.html"
            else:
                cmap[art_rel] = f"area/{pref_to_area[pref]}/{pslug}.html"

    # 2. 北海道・沖縄の地方トップと県サブページの重複 -> 地方トップへ統一
    cmap["area/hokkaido/hokkaido.html"] = "area/hokkaido.html"
    cmap["area/okinawa/okinawa.html"] = "area/okinawa.html"

    # 3. 地方重複記事 -> 地方トップへ統一
    cmap["articles/kansai-sauna-rooms.html"] = "area/kansai.html"
    cmap["articles/shikoku-sauna-rooms.html"] = "area/shikoku.html"

    # 4. 重複テーマ記事の統合（充実側・ハブ側を正とする）
    cmap["articles/under-30000-sauna-rooms.html"] = "articles/budget-under-30000.html"
    cmap["articles/winter-sauna-rooms.html"] = "articles/snow-season-sauna-rooms.html"
    cmap["articles/pool-after-sauna.html"] = "articles/private-pool-sauna-rooms.html"

    # 5. 二重施設ページ
    cmap["articles/hisoca-ikebukuro.html"] = "hotel/hotel-hisoca-ikebukuro.html"
    return cmap, pref_to_area


def to_full_url(site_rel):
    if site_rel == "index.html":
        return f"{BASE}/"
    if site_rel.endswith("/index.html"):
        return f"{BASE}/{site_rel[:-len('index.html')]}"
    return f"{BASE}/{site_rel}"


def rel_href_between(from_rel, to_rel):
    from_dir = str(Path(from_rel).parent)
    if from_dir == ".":
        from_dir = ""
    if to_rel.endswith("/index.html"):
        target_dir = to_rel[:-len("/index.html")]
        rp = posixpath.relpath(target_dir, from_dir or ".")
        return rp + "/"
    return posixpath.relpath(to_rel, from_dir or ".")


def rewrite_fragment_links(html_frag, src_rel, dst_rel, cmap):
    """src_rel から抽出した HTML 断片内の相対リンクを dst_rel 基準かつ canonical 先へ変換する。"""
    src_dir = str(Path(src_rel).parent)
    if src_dir == ".":
        src_dir = ""

    def _repl(m):
        attr, raw = m.group(1), m.group(2)
        if raw.startswith(("http://", "https://", "mailto:", "tel:", "//", "#")):
            return m.group(0)
        frag = ""
        if "#" in raw:
            raw, frag = raw.split("#", 1)
            frag = "#" + frag
        query = ""
        if "?" in raw:
            raw, query = raw.split("?", 1)
            query = "?" + query
        if not raw:
            return m.group(0)

        is_dir = raw.endswith("/")
        joined = posixpath.normpath(posixpath.join(src_dir, raw))
        if is_dir and not joined.endswith("/index.html"):
            site_rel = f"{joined}/index.html"
        else:
            site_rel = joined
        site_rel = cmap.get(site_rel, site_rel)
        new_rel = rel_href_between(dst_rel, site_rel)
        return f'{attr}="{new_rel}{query}{frag}"'

    return re.sub(r'\b(href|src)="([^"]+)"', _repl, html_frag)


def extract_editorial_for_area(art_rel, dst_rel, cmap):
    """articles側の固有解説本文（.lead〜末尾）を抽出し、/area/ ページ埋め込み用に整形する。"""
    t = (ROOT / art_rel).read_text(encoding="utf-8")
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S)
    if not m:
        return ""
    body = m.group(1)

    # .lead 以降を抽出（パンくず・H1・PRメタ行は /area/ 側に既存のため除外）
    lm = re.search(r'<p class="lead">.*', body, re.S)
    if not lm:
        return ""
    frag = lm.group(0).strip()

    # リンクを dst_rel 基準 & canonical 先へ変換
    frag = rewrite_fragment_links(frag, art_rel, dst_rel, cmap)

    # マージ先自身のURLへの自己リンクを含む末尾段落の冒頭句を自然に整理
    self_href = rel_href_between(dst_rel, dst_rel)
    # パターンA: 「〇〇県内の一覧は<a href="self">...</a>、」
    frag = re.sub(
        r"[^<>。]*?一覧は<a href=\"" + re.escape(self_href) + r"\">[^<]*</a>[、。]\s*",
        "",
        frag,
    )
    # パターンB: 「一覧は<a href="self">...</a>にあります。」 / 「...並べるなら<a href="self">...</a>へ。」
    frag = re.sub(
        r"[^<>。]*?<a href=\"" + re.escape(self_href) + r"\">[^<]*</a>(?:にあります|へ)[、。]\s*",
        "",
        frag,
    )
    # 万一残った自己参照 <a> タグはテキスト化（自己リンク回避）
    frag = re.sub(
        r'<a href="' + re.escape(self_href) + r'">([^<]*)</a>',
        r"\1",
        frag,
    )
    # 空になった <p></p> があれば除去
    frag = re.sub(r"<p>\s*</p>", "", frag).strip()
    return frag


def merge_editorial_into_area(art_rel, dst_rel, cmap):
    """articles側の固有解説を /area/ 側へ冪等マージする。"""
    frag = extract_editorial_for_area(art_rel, dst_rel, cmap)
    if not frag:
        return False
    dst_path = ROOT / dst_rel
    t = dst_path.read_text(encoding="utf-8")
    orig = t

    block = (
        f'<!-- agy-editorial-merge:start -->\n'
        f'<section class="area-editorial" id="area-editorial" data-merged-from="{art_rel}">\n'
        f'{frag}\n'
        f'</section>\n'
        f'<!-- agy-editorial-merge:end -->'
    )

    if "<!-- agy-editorial-merge:start -->" in t:
        t = re.sub(
            r"<!-- agy-editorial-merge:start -->.*?<!-- agy-editorial-merge:end -->",
            lambda _: block,
            t,
            count=1,
            flags=re.S,
        )
    elif dst_rel in ("area/okinawa.html", "area/kansai.html", "area/shikoku.html"):
        # 地方トップ型: hub-links または area-next の直前に挿入
        anchor = '<p class="hub-links">' if '<p class="hub-links">' in t else '<nav class="area-next">'
        t = t.replace(anchor, block + "\n" + anchor, 1)
    else:
        # 都道府県ページ型: <nav class="area-next"> の直前に挿入
        if '<nav class="area-next">' in t:
            t = t.replace('<nav class="area-next">', block + '\n<nav class="area-next">', 1)
        else:
            t = t.replace("</main>", block + "\n</main>", 1)

    if t != orig:
        dst_path.write_text(t, encoding="utf-8")
        return True
    return False


def update_non_canonical_head(src_rel, dst_rel):
    """統合元ページの canonical と og:url を統合先 URL へ変更する。"""
    p = ROOT / src_rel
    t = p.read_text(encoding="utf-8")
    orig = t
    target_url = to_full_url(dst_rel)

    if 'rel="canonical"' in t:
        t = re.sub(
            r'<link rel="canonical" href="[^"]*">',
            f'<link rel="canonical" href="{target_url}">',
            t,
            count=1,
        )
    else:
        t = t.replace("</head>", f'<link rel="canonical" href="{target_url}"></head>', 1)

    if 'property="og:url"' in t:
        t = re.sub(
            r'<meta property="og:url" content="[^"]*">',
            f'<meta property="og:url" content="{target_url}">',
            t,
            count=1,
        )

    if t != orig:
        p.write_text(t, encoding="utf-8")
        return True
    return False


def parse_search_sauna_types():
    """search/index.html から各施設の既存確認済み data-sauna-type を取得する。"""
    s_path = ROOT / "search" / "index.html"
    if not s_path.exists():
        return {}
    t = s_path.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(
        r'<li class="fac-item"[^>]*data-sauna-type="([^"]*)"[^>]*>.*?href="\.\./hotel/([\w-]+)\.html"',
        t,
    ):
        stypes, slug = m.group(1).split(), m.group(2)
        out[slug] = stypes
    return out


def build_price_range(fac):
    """価格確認済みの施設のみ、既存の price_basis / price_min から priceRange 文字列を作る。"""
    if not fac or fac.get("price_band", "unknown") == "unknown":
        return None
    basis = (fac.get("price_basis") or "").strip()
    pmin = fac.get("price_min")
    elig = fac.get("price_budget_eligible", False)
    if not basis and pmin is None:
        return None

    head = basis.split("（")[0].strip() if basis else ""
    if elig and pmin is not None:
        pmin_s = f"{int(pmin):,}"
        if head and pmin_s in head:
            return head
        if head:
            return f"{head}（1泊1室・棟目安 {pmin_s}円〜）"
        return f"¥{pmin_s}〜"
    return head if head else basis


def is_confirmed_loyly(val):
    """スペック表『セルフロウリュ』行から、対象客室・棟でロウリュ可が公式確認済みか判定する。"""
    if not val:
        return None
    v = val.strip()
    if any(ng in v for ng in ("確認中", "未確認", "不可", "対象外")):
        return None
    if v.startswith("可"):
        if "ボタン式" in v:
            return "ロウリュ（ボタン式）"
        return "セルフロウリュ"
    confirmed_exact = {
        "B棟で可": "セルフロウリュ（対象棟）",
        "Harvia製ボタン式ロウリュストーブ（運営発表）": "ロウリュ（ボタン式）",
        "スーペリアサウナは可。スイート側はアロマ水あり": "セルフロウリュ",
        "ロウリュタイプで可": "セルフロウリュ",
        "客室はロイヤルSaunaツイン〜花京院〜が iki ストーブでセルフロウリュ可。Saunaツイン〜晩翠〜は温度ダイヤルで80/90/100℃に調整可。個室サウナも可（80/90/100℃に調整可）": "セルフロウリュ",
        "客室は可（公式ニュース表記）。貸切はボタン式ロウリュ": "セルフロウリュ",
    }
    return confirmed_exact.get(v)


def is_confirmed_water_bath(val):
    """スペック表『水風呂』行から、水風呂（冷水浴設備）が公式確認済みか判定する。"""
    if not val:
        return False
    v = val.strip()
    if any(ng in v for ng in (
        "確認中", "未確認", "明記なし", "記載なし", "明記はなし",
        "専用槽なし", "専用槽はなし", "専用の水風呂ではなく", "専用水風呂ではなく",
    )):
        return False
    if v.startswith("なし"):
        return False
    if v in ("貸切は13℃", "個室露天風呂（ゲルマニウム・ラドンを取り入れた温泉成分）"):
        return False
    if v.startswith("客室はチラー付きシャワー"):
        return False
    return True


def is_confirmed_gaikiyoku(val):
    """スペック表『外気浴・休憩』行から、外気浴スペースが公式確認済みか判定する。"""
    if not val:
        return False
    v = val.strip()
    if any(ng in v for ng in ("確認中", "未確認", "明記なし", "記載なし")):
        return False
    if v.startswith("なし"):
        return False
    if any(kw in v for kw in ("外気浴", "テラス", "バルコニー", "ウッドデッキ", "デッキ", "インフィニティチェア")):
        return True
    return False


def build_amenity_features(fac, specs, sauna_types):
    """既存確認済みデータのみから LocationFeatureSpecification リストを構築する。"""
    names = []

    # 1. サウナ設置形態（search/index.html の確認済み分類）
    if "room" in sauna_types:
        names.append("客室サウナ")
    if "villa" in sauna_types:
        names.append("棟・敷地内専用サウナ")
    if "private" in sauna_types:
        names.append("プライベートサウナ")
    if not names:
        names.append("プライベートサウナ")

    # 2. サウナ種別（スペック表で確認済みの具体種別のみ）
    sauna_spec = specs.get("サウナ種別") or specs.get("サウナの形") or ""
    if sauna_spec and "確認中" not in sauna_spec and "未確認" not in sauna_spec:
        if "バレルサウナ" in sauna_spec:
            names.append("バレルサウナ")
        if "フィンランド" in sauna_spec:
            names.append("フィンランド式サウナ")
        if "薪サウナ" in sauna_spec or "薪ストーブ" in sauna_spec:
            names.append("薪サウナ")
        if "スチームサウナ" in sauna_spec or "ミストサウナ" in sauna_spec:
            names.append("スチーム・ミストサウナ")

    # 3. ロウリュ
    loyly_name = is_confirmed_loyly(specs.get("セルフロウリュ", ""))
    if loyly_name:
        names.append(loyly_name)

    # 4. 水風呂
    water_spec = specs.get("水風呂") or specs.get("水風呂・風呂") or ""
    if is_confirmed_water_bath(water_spec):
        names.append("水風呂")

    # 5. 外気浴
    gaiki_spec = specs.get("外気浴・休憩") or specs.get("外気浴・客室") or ""
    if is_confirmed_gaikiyoku(gaiki_spec):
        names.append("外気浴スペース")

    # 6. サウナ2名同時利用可（facilities.json で公式確認済みのみ）
    if fac and fac.get("sauna_pair_ok"):
        names.append("サウナ2名同時利用可")

    # 重複排除（順序保持）
    seen = set()
    features = []
    for n in names:
        if n not in seen:
            seen.add(n)
            features.append({
                "@type": "LocationFeatureSpecification",
                "name": n,
                "value": True,
            })
    return features


def update_hotel_page(hp, fac, sauna_types):
    """施設ページの画面パンくず正規化 + LodgingBusiness / BreadcrumbList JSON-LD 充実化。"""
    t = hp.read_text(encoding="utf-8")
    orig = t
    rel = f"hotel/{hp.name}"
    page_url = to_full_url(rel)
    area_slug = fac["area"]
    area_jp = AREA_NAME[area_slug]
    pref_jp = fac["prefecture"]
    pref_slug = PREF_SLUG.get(pref_jp, "")

    # 1. hotel-hisoca-ikebukuro.html 内の統合元 hisoca 記事への自己参照リンク除去
    if hp.name == "hotel-hisoca-ikebukuro.html":
        t = re.sub(
            r'<li><a href="\.\./articles/hisoca-ikebukuro\.html">[^<]*</a></li>\s*',
            "",
            t,
        )

    # 2. 画面表示のパンくず (<nav class="crumb">) を正規化
    #    - 北海道・沖縄: 地方トップ (/area/hokkaido.html, /area/okinawa.html) への3階層に統一
    #    - その他7地方: トップ › <地方>の宿一覧 › <都道府県>の宿一覧 › <施設名> の4階層に統一
    cm = re.search(r'<nav class="crumb"[^>]*>(.*?)</nav>', t, re.S)
    cur_m = re.search(r'<span class="current">(.*?)</span>', cm.group(1)) if cm else None
    h1_m = re.search(r"<h1>(.*?)</h1>", t, re.S)
    cur_name = (
        cur_m.group(1).strip()
        if cur_m
        else (re.sub(r"<[^>]+>", "", h1_m.group(1)).strip() if h1_m else fac["name"])
    )

    if area_slug in ("hokkaido", "okinawa"):
        crumb_inner = (
            f'<a href="../index.html">トップ</a><span class="sep">›</span>'
            f'<a href="../area/{area_slug}.html">{area_jp}の宿一覧</a><span class="sep">›</span>'
            f'<span class="current">{cur_name}</span>'
        )
        bc_items = [
            ("トップ", f"{BASE}/"),
            (f"{area_jp}の宿一覧", f"{BASE}/area/{area_slug}.html"),
            (re.sub(r"<[^>]+>", "", cur_name), page_url),
        ]
    else:
        crumb_inner = (
            f'<a href="../index.html">トップ</a><span class="sep">›</span>'
            f'<a href="../area/{area_slug}.html">{area_jp}の宿一覧</a><span class="sep">›</span>'
            f'<a href="../area/{area_slug}/{pref_slug}.html">{pref_jp}の宿一覧</a><span class="sep">›</span>'
            f'<span class="current">{cur_name}</span>'
        )
        bc_items = [
            ("トップ", f"{BASE}/"),
            (f"{area_jp}の宿一覧", f"{BASE}/area/{area_slug}.html"),
            (f"{pref_jp}の宿一覧", f"{BASE}/area/{area_slug}/{pref_slug}.html"),
            (re.sub(r"<[^>]+>", "", cur_name), page_url),
        ]

    if cm:
        open_tag = re.match(r'<nav class="crumb"[^>]*>', cm.group(0)).group(0)
        t = t.replace(cm.group(0), f"{open_tag}{crumb_inner}</nav>", 1)

    # 3. スペック表とメタタグから既存確認済みデータを抽出
    specs = {}
    for th, td in re.findall(r"<tr><th>(.*?)</th><td>(.*?)</td></tr>", t, re.S):
        th_c = re.sub(r"<[^>]+>", "", th).strip()
        td_c = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", td)).strip()
        specs[th_c] = td_c

    og_img_m = re.search(r'<meta property="og:image" content="([^"]+)">', t)
    og_img = og_img_m.group(1).strip() if og_img_m else None

    desc_m = re.search(r'<meta name="description" content="([^"]*)">', t)
    desc_s = desc_m.group(1).strip() if desc_m else ""

    # 4. JSON-LD (LodgingBusiness + BreadcrumbList) を構築・更新
    new_bc_obj = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
            for i, (name, url) in enumerate(bc_items)
        ],
    }
    new_bc_tag = '<script type="application/ld+json">' + json.dumps(new_bc_obj, ensure_ascii=False) + "</script>"
    saw_bc = [False]

    def _replace_ld(m):
        raw = m.group(1).strip()
        try:
            ld = json.loads(raw)
        except Exception:
            return m.group(0)
        if not isinstance(ld, dict):
            return m.group(0)

        ltype = ld.get("@type")
        if ltype == "LodgingBusiness":
            new_ld = {
                "@context": "https://schema.org",
                "@type": "LodgingBusiness",
                "name": ld.get("name") or fac["name"],
                "url": page_url,
                "description": desc_s or ld.get("description", ""),
            }
            if og_img:
                new_ld["image"] = og_img

            # PostalAddress（既存所在地から確認済みの都道府県・郵便番号のみ付与）
            old_addr = ld.get("address") if isinstance(ld.get("address"), dict) else {}
            raw_loc = specs.get("所在地・アクセス", "") or fac.get("location", "")
            street = old_addr.get("streetAddress") or raw_loc.split("／")[0].strip()
            # 郵便番号が明記されている場合のみ抽出
            zip_m = re.search(r"〒?\s*(\d{3}-\d{4})", raw_loc)
            clean_street = re.sub(r"^〒\s*\d{3}-\d{4}\s*", "", street).strip()
            addr_obj = {
                "@type": "PostalAddress",
                "addressCountry": "JP",
            }
            if pref_jp:
                addr_obj["addressRegion"] = pref_jp
            if zip_m:
                addr_obj["postalCode"] = zip_m.group(1)
            if clean_street:
                addr_obj["streetAddress"] = clean_street
            new_ld["address"] = addr_obj

            # geo: 既存データに緯度経度が存在する場合のみ追加（捏造禁止）
            lat = fac.get("latitude") if fac.get("latitude") is not None else fac.get("lat")
            lon = fac.get("longitude") if fac.get("longitude") is not None else fac.get("lng")
            if lat is not None and lon is not None:
                new_ld["geo"] = {
                    "@type": "GeoCoordinates",
                    "latitude": lat,
                    "longitude": lon,
                }
            elif isinstance(ld.get("geo"), dict) and "latitude" in ld["geo"] and "longitude" in ld["geo"]:
                new_ld["geo"] = ld["geo"]

            # priceRange: 価格確認済み施設のみ追加
            pr = build_price_range(fac)
            if pr:
                new_ld["priceRange"] = pr

            # amenityFeature: 既存確認済み項目のみ追加
            am = build_amenity_features(fac, specs, sauna_types)
            if am:
                new_ld["amenityFeature"] = am

            return '<script type="application/ld+json">' + json.dumps(new_ld, ensure_ascii=False) + "</script>"

        if ltype == "BreadcrumbList":
            saw_bc[0] = True
            return new_bc_tag

        return m.group(0)

    t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _replace_ld, t, flags=re.S)
    if not saw_bc[0]:
        t = t.replace("</head>", new_bc_tag + "</head>", 1)

    if t != orig:
        hp.write_text(t, encoding="utf-8")
        return True
    return False


def polish_specific_pages():
    """統合先ページ自身の自己リンク・重複リンクや JSON-LD ItemList 整合を個別に整える。"""
    touched = []

    def _edit(rel, fn):
        p = ROOT / rel
        if not p.exists():
            return
        t = p.read_text(encoding="utf-8")
        nt = fn(t)
        if nt != t:
            p.write_text(nt, encoding="utf-8")
            touched.append(rel)

    # 1. area/hokkaido.html & area/okinawa.html: 県カードリンクをページ内アンカーへ
    _edit(
        "area/hokkaido.html",
        lambda t: t.replace('href="hokkaido/hokkaido.html"', 'href="#pref-hokkaido"'),
    )
    _edit(
        "area/okinawa.html",
        lambda t: t.replace('href="okinawa/okinawa.html"', 'href="#pref-okinawa"'),
    )

    # 2. area/kansai.html: 編集部メモ内の旧 kansai-sauna-rooms リンクをページ内マージ解説へ
    _edit(
        "area/kansai.html",
        lambda t: t.replace(
            '<a href="../articles/kansai-sauna-rooms.html">関西地方の深掘り記事</a>',
            '<a href="#area-editorial">関西地方の選び方ガイド</a>',
        ),
    )

    # 3. 地方トップ4件の BreadcrumbList JSON-LD に混入していた施設要素を2階層へ正規化
    for area_slug in ("chubu", "kansai", "kanto", "shikoku"):
        def _fix_area_bc(t, slug=area_slug):
            def _sub(m):
                ld = json.loads(m.group(1))
                if isinstance(ld, dict) and ld.get("@type") == "BreadcrumbList":
                    elems = ld.get("itemListElement") or []
                    if len(elems) > 2:
                        ld["itemListElement"] = elems[:2]
                        return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
                return m.group(0)
            return re.sub(r'<script type="application/ld\+json">(.*?)</script>', _sub, t, flags=re.S)
        _edit(f"area/{area_slug}.html", _fix_area_bc)

    # 4. articles/private-pool-sauna-rooms.html: 統合元 pool-after-sauna への自己リンク句を整理
    _edit(
        "articles/private-pool-sauna-rooms.html",
        lambda t: t.replace(
            'サウナのあとの水の特集は<a href="pool-after-sauna.html">サウナのあと、そのままプールへ入れる宿</a>、',
            "",
        ),
    )

    # 5. articles/snow-season-sauna-rooms.html: 統合元 winter-sauna-rooms への自己リンク句を整理
    _edit(
        "articles/snow-season-sauna-rooms.html",
        lambda t: t.replace(
            '<a href="winter-sauna-rooms.html">冬の客室サウナの楽しみ方</a>や',
            "",
        ),
    )

    # 6. articles/swimsuit-sauna-rooms.html: 同一文内で pool 2記事が重複しないよう整理
    _edit(
        "articles/swimsuit-sauna-rooms.html",
        lambda t: t.replace(
            '、サウナのあとのプールは<a href="pool-after-sauna.html">サウナのあと、そのままプールへ入れる宿</a>',
            "",
        ),
    )

    # 7. hisoca-ikebukuro.html への補足リンク（同項目内に既に施設リンクがある3記事）を整理
    _edit(
        "articles/choose-by-purpose-and-budget.html",
        lambda t: t.replace('詳しくは<a href="hisoca-ikebukuro.html">第1弾記事</a>へ。', ""),
    )
    _edit(
        "articles/how-to-choose-sauna-room.html",
        lambda t: t.replace('詳しくは<a href="hisoca-ikebukuro.html">第1弾記事</a>で解説しています。', ""),
    )
    _edit(
        "articles/weekend-sauna-trip-guide.html",
        lambda t: t.replace('読みものでは<a href="hisoca-ikebukuro.html">詳しい紹介記事</a>も用意しています。', ""),
    )

    # 8. index.html: #read 内で snow-season-sauna-rooms と重複する旧 winter-sauna-rooms カードを除去
    def _fix_index(t):
        if 'href="articles/snow-season-sauna-rooms.html"' in t:
            t = re.sub(
                r'<div class="card rv"><h3><a href="articles/winter-sauna-rooms\.html">.*?</div>\n?',
                "",
                t,
            )
        return t
    _edit("index.html", _fix_index)

    # 9. articles/sauna-rooms-nationwide.html: ItemList JSON-LD から重複2件を除外し連番・件数同期
    def _fix_nationwide(t):
        t = t.replace(
            '<p>都道府県別: <a href="../area/hokkaido/hokkaido.html">北海道地方（20軒）</a></p>\n',
            "",
        )
        t = t.replace(
            '<p>都道府県別: <a href="../area/okinawa/okinawa.html">沖縄県（17軒）</a></p>\n',
            "",
        )

        def _sub_ld(m):
            ld = json.loads(m.group(1))
            if isinstance(ld, dict) and ld.get("@type") == "ItemList":
                drop = {
                    f"{BASE}/area/hokkaido/hokkaido.html",
                    f"{BASE}/area/okinawa/okinawa.html",
                }
                kept = [
                    e for e in (ld.get("itemListElement") or [])
                    if e.get("url") not in drop
                ]
                for idx, e in enumerate(kept, 1):
                    e["position"] = idx
                ld["itemListElement"] = kept
                ld["numberOfItems"] = len(kept)
                return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
            return m.group(0)

        return re.sub(r'<script type="application/ld\+json">(.*?)</script>', _sub_ld, t, flags=re.S)

    _edit("articles/sauna-rooms-nationwide.html", _fix_nationwide)
    return touched


def retarget_internal_links_across_site(cmap):
    """全HTML内の内部リンクで統合元ページへ向いているものを統合先 (/area/・正側記事・施設ページ) へ付け替える。"""
    updated = []
    for p in iter_site_html():
        rel = str(p.relative_to(ROOT))
        t = p.read_text(encoding="utf-8")
        orig = t
        cur_dir = str(Path(rel).parent)
        if cur_dir == ".":
            cur_dir = ""

        # <head> と <body> を分離し、<head> 内の canonical / og:url / JSON-LD は個別に扱う
        if "</head>" in t:
            head_part, body_part = t.split("</head>", 1)
        else:
            head_part, body_part = "", t

        def _repl_href(m):
            quote, raw = m.group(1), m.group(2)
            if raw.startswith(("mailto:", "tel:", "javascript:", "#")):
                return m.group(0)

            # 絶対自サイトURLの場合
            if raw.startswith(f"{BASE}/"):
                sub = raw[len(f"{BASE}/"):]
                frag = ""
                if "#" in sub:
                    sub, frag = sub.split("#", 1)
                    frag = "#" + frag
                query = ""
                if "?" in sub:
                    sub, query = sub.split("?", 1)
                    query = "?" + query
                site_rel = sub if sub else "index.html"
                if site_rel in cmap:
                    return f'href={quote}{to_full_url(cmap[site_rel])}{query}{frag}{quote}'
                return m.group(0)

            if raw.startswith(("http://", "https://", "//")):
                return m.group(0)

            frag = ""
            if "#" in raw:
                raw_path, frag = raw.split("#", 1)
                frag = "#" + frag
            else:
                raw_path = raw
            query = ""
            if "?" in raw_path:
                raw_path, query = raw_path.split("?", 1)
                query = "?" + query
            if not raw_path:
                return m.group(0)

            is_dir = raw_path.endswith("/")
            norm = posixpath.normpath(posixpath.join(cur_dir, raw_path))
            site_rel = f"{norm}/index.html" if (is_dir and not norm.endswith("/index.html")) else norm
            if site_rel not in cmap:
                return m.group(0)

            target_site_rel = cmap[site_rel]
            # 自分自身へのリンクになる場合（統合元ページ以外の箇所）
            if target_site_rel == rel and not frag:
                return m.group(0)
            new_rel = rel_href_between(rel, target_site_rel)
            return f'href={quote}{new_rel}{query}{frag}{quote}'

        new_body = re.sub(r'\bhref=(["\'])([^"\']+)\1', _repl_href, body_part)
        t = (head_part + "</head>" + new_body) if head_part else new_body

        if t != orig:
            p.write_text(t, encoding="utf-8")
            updated.append(rel)
    return updated


def update_sitemap(cmap, modified_canonical_rels):
    """sitemap.xml から非正規URLを除外し、更新された正規URLの lastmod を更新する。"""
    sm_path = ROOT / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    orig = sm

    excluded_urls = {to_full_url(src_rel) for src_rel in cmap}
    modified_urls = {to_full_url(r) for r in modified_canonical_rels if r not in cmap}

    out_lines = []
    for line in sm.splitlines():
        m = re.search(r"<loc>([^<]+)</loc>", line)
        if m:
            loc = m.group(1).strip()
            if loc in excluded_urls:
                continue
            if loc in modified_urls:
                line = re.sub(r"(<lastmod>)[0-9-]+(</lastmod>)", rf"\g<1>{TODAY}\g<2>", line)
        out_lines.append(line)

    new_sm = "\n".join(out_lines) + "\n"
    if new_sm != orig:
        sm_path.write_text(new_sm, encoding="utf-8")
        return True
    return False


def update_seo_target_queries():
    """seo-target-queries.md の地名系クエリの受け手表記を /area/ 側へ更新する。"""
    p = ROOT / "seo-target-queries.md"
    t = p.read_text(encoding="utf-8")
    orig = t

    replacements = [
        (
            "| <都道府県> サウナ 宿 / サウナ付き客室 / サウナ ホテル | /articles/<都道府県>-sauna-rooms.html（全都道府県分あり）＋ /area/<地域>/<都道府県>.html | title は「<地名>で客室サウナ付きの宿を選ぶ｜<固有の見どころ>」型で固有化済み。重複なし |",
            "| <都道府県> サウナ 宿 / サウナ付き客室 / サウナ ホテル | /area/<地方>/<都道府県>.html（北海道地方は /area/hokkaido.html、沖縄は /area/okinawa.html） | /area/ 側へ完全一本化済み（旧 /articles/<都道府県>-sauna-rooms.html は解説本文を /area/ 側へマージし、canonical 設定・sitemap 除外・内部リンク付替済み） |",
        ),
        (
            "| 東京 サウナ付き 宿 | /articles/tokyo-sauna-rooms.html（12軒） | 固有 title 済み |",
            "| 東京 サウナ付き 宿 | /area/kanto/tokyo.html（12軒） | /area/ 側へ一本化・解説本文マージ済み |",
        ),
        (
            "| 大阪 サウナ付き 宿 | /articles/osaka-sauna-rooms.html（11軒） | 固有 title 済み |",
            "| 大阪 サウナ付き 宿 | /area/kansai/osaka.html（11軒） | /area/ 側へ一本化・解説本文マージ済み |",
        ),
        (
            "| 京都 サウナ付き 宿 | /articles/kyoto-sauna-rooms.html（4軒） | 固有 title 済み |",
            "| 京都 サウナ付き 宿 | /area/kansai/kyoto.html（4軒） | /area/ 側へ一本化・解説本文マージ済み |",
        ),
        (
            "| 別府 サウナ付き 宿 | /articles/oita-sauna-rooms.html（別府・由布院・日田 4軒） | 大分ページが受ける。別府単独ページは軒数不足のため作らない |",
            "| 別府 サウナ付き 宿 | /area/kyushu/oita.html（別府・由布院・日田 4軒） | 大分県ページ（/area/kyushu/oita.html、解説本文マージ済み）が受ける。別府単独ページは軒数不足のため作らない |",
        ),
    ]
    for old, new in replacements:
        if old in t:
            t = t.replace(old, new, 1)

    if t != orig:
        p.write_text(t, encoding="utf-8")
        return True
    return False


def main():
    data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    facs = data["facilities"]
    fac_by_slug = {f["slug"]: f for f in facs}
    cmap, _ = build_canonical_map(facs)
    sauna_type_map = parse_search_sauna_types()

    merged_areas = []
    canonicalized_sources = []

    # Step 1: 都道府県・地方重複記事 (43件) の固有解説本文を対応する /area/ ページへマージ
    for src_rel, dst_rel in sorted(cmap.items()):
        if src_rel.startswith("articles/") and dst_rel.startswith("area/"):
            if merge_editorial_into_area(src_rel, dst_rel, cmap):
                merged_areas.append(dst_rel)

    # Step 2: 統合元ページ (49件) の canonical / og:url を統合先へ変更
    for src_rel, dst_rel in sorted(cmap.items()):
        if update_non_canonical_head(src_rel, dst_rel):
            canonicalized_sources.append(src_rel)

    # Step 3: 個別ページの自己リンク・重複リンク・JSON-LD 整合を先に整形
    polished = polish_specific_pages()

    # Step 4: 全265施設ページのパンくず統一 & LodgingBusiness / BreadcrumbList JSON-LD 充実化
    updated_hotels = []
    for hp in sorted((ROOT / "hotel").glob("*.html")):
        slug = hp.stem
        fac = fac_by_slug.get(slug)
        if not fac:
            continue
        if update_hotel_page(hp, fac, sauna_type_map.get(slug, [])):
            updated_hotels.append(f"hotel/{hp.name}")

    # Step 5: サイト全体の内部リンクを正規URL側へ一括付け替え
    retargeted = retarget_internal_links_across_site(cmap)

    # Step 6: sitemap.xml から非正規URLを除外し lastmod を更新
    modified_canonical = set(merged_areas) | set(polished) | set(updated_hotels) | set(retargeted)
    sm_changed = update_sitemap(cmap, modified_canonical)

    # Step 7: seo-target-queries.md の地名系クエリ受け手を /area/ 側へ更新
    queries_changed = update_seo_target_queries()

    print(
        f"完了: 解説マージ={len(merged_areas)}件 / canonical変更={len(canonicalized_sources)}件 / "
        f"施設JSON-LD・パンくず更新={len(updated_hotels)}件 / 内部リンク付替={len(retargeted)}件 / "
        f"sitemap更新={sm_changed} / seo-target-queries更新={queries_changed}"
    )


if __name__ == "__main__":
    main()
