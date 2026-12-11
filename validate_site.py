#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""公開前検査 (P1-3, Astra 2026-12-07 で新設)。
生成後の HTML を対象に、入口表示件数 = 実データ / 遷移先の結果数を機械照合する。
使い方: python3 validate_site.py  -> 不一致があれば一覧を出し exit 1。
検査:
 1. 「266軒」の残存 (掲載数は個別ページ数 265 が正。補欠込み総数を掲載数として出さない)
 2. 「2人OK」「2人で入れることを確認した宿」の残存 (P1-1 の意味混線表現)
 3. 検索ページの説明文の件数 (料金確認済み / 予算判定可能) が facilities.json 実数と一致
 4. 予算ハブ3ページのカード数・ナビ件数・内訳 (確認済み = 判定可能 + 対象外) が実数と一致し、
    3帯の合計 = 判定可能数 になる
 5. カップル特集の title/description の軒数が couple_fit 実数と一致
 6. 全 HTML の JSON-LD が構文的に正しく、ItemList の numberOfItems が実要素数と一致
 7. 内部リンク切れ 0 件 (相対リンクの実在チェック)
 8. a8mat 文字列が施設ページで欠落していない (アフィリリンク保全)
 12. facilities.json の photos スキーマ検査およびギャラリー描画・イラスト「イメージ」表記検査
"""
import glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
A8 = "4BGK7W+GFT3SY+4X1W+BW8O2"
errors = []

data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
facs = data["facilities"]
PAGES = data["individual_pages"]
CONFIRMED = data["price_confirmed"]
ELIG = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
BANDS = {
    "budget-under-30000": sum(1 for f in ELIG if f["price_band"] in ("under15000", "15000-30000", "under30000")),
    "budget-30000-50000": sum(1 for f in ELIG if f["price_band"] == "30000-50000"),
    "budget-over-50000": sum(1 for f in ELIG if f["price_band"] == "over50000"),
}
COUPLE = sum(1 for f in facs if f.get("couple_fit"))

html_files = [p for p in ROOT.rglob("*.html")
              if not any(part in ("preview", "build", "critical-review-20261206",
                                  "critical-review-20261207-astra", "critical-review-20261207-fable")
                         for part in p.relative_to(ROOT).parts)]
texts = {p: p.read_text(encoding="utf-8", errors="ignore") for p in html_files}

# 1-2. 陳腐化・混線表現
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    if PAGES != 266 and "266軒" in t:
        errors.append(f"{rel}: 「266軒」残存 (掲載数は {PAGES}軒 が正)")
    if "2人OK" in t:
        errors.append(f"{rel}: 「2人OK」残存 (2名宿泊可 / サウナ2名同時利用可 に分離済みのはず)")
    if "2人で入れることを確認した宿" in t:
        errors.append(f"{rel}: 「2人で入れることを確認した宿」残存")

# 3. 検索ページ
s = texts[ROOT / "search" / "index.html"]
m = re.search(r"公式確認できた(\d+)軒のうち", s)
if not m or int(m.group(1)) != CONFIRMED:
    errors.append(f"search/index.html: 料金確認済み件数 {m.group(1) if m else 'なし'} != 実数 {CONFIRMED}")
m = re.search(r"比べられる(\d+)軒だけが対象", s)
if not m or int(m.group(1)) != len(ELIG):
    errors.append(f"search/index.html: 予算判定可能件数 {m.group(1) if m else 'なし'} != 実数 {len(ELIG)}")
n_items = s.count("data-fac-item")
if n_items != PAGES:
    errors.append(f"search/index.html: 結果アイテム {n_items} != 掲載 {PAGES}")
for slug, n in BANDS.items():
    for mm in re.finditer(re.escape(slug) + r"\.html\">1泊[^<]*?（(\d+)軒）", s):
        if int(mm.group(1)) != n:
            errors.append(f"search/index.html: 予算ナビ {slug} {mm.group(1)} != 実数 {n}")

# 4. 予算ハブ
for slug, n in BANDS.items():
    p = ROOT / "articles" / f"{slug}.html"
    t = texts[p]
    cards = t.count('<p class="card-price">')
    if cards != n:
        errors.append(f"articles/{slug}.html: カード {cards} != 実数 {n}")
    m = re.search(r"この帯は(\d+)軒", t)
    if not m or int(m.group(1)) != n:
        errors.append(f"articles/{slug}.html: 本文の帯件数 {m.group(1) if m else 'なし'} != 実数 {n}")
if sum(BANDS.values()) != len(ELIG):
    errors.append(f"予算帯合計 {sum(BANDS.values())} != 判定可能 {len(ELIG)}")
hub = texts[ROOT / "articles" / "budget-under-30000.html"]
m = re.search(r"料金を公式確認できたのは(\d+)軒。そのうち、[^。]*比べられる(\d+)軒だけを予算帯に掲載しています。残りの(\d+)軒", hub)
if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (CONFIRMED, len(ELIG), CONFIRMED - len(ELIG)):
    errors.append(f"budget-under-30000: 内訳文が実数と不一致: {m.groups() if m else 'なし'} (実数 {CONFIRMED}/{len(ELIG)}/{CONFIRMED-len(ELIG)})")

# 5. カップル特集
c = texts[ROOT / "articles" / "couples-sauna-rooms.html"]
m = re.search(r"公式で確認した(\d+)軒", c)
if not m or int(m.group(1)) != COUPLE:
    errors.append(f"couples: title軒数 {m.group(1) if m else 'なし'} != 実数 {COUPLE}")
m = re.search(r"掲載(\d+)軒のうち、確認できた(\d+)軒", c)
if not m or (int(m.group(1)), int(m.group(2))) != (PAGES, COUPLE):
    errors.append(f"couples: description軒数 {m.groups() if m else 'なし'} != 実数 {PAGES}/{COUPLE}")

# 6. JSON-LD
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        raw = mm.group(1).strip()
        if raw in ("", "None"):
            errors.append(f"{rel}: 空の JSON-LD")
            continue
        try:
            ld = json.loads(raw)
        except Exception as e:
            errors.append(f"{rel}: JSON-LD 構文エラー {e}")
            continue
        if isinstance(ld, dict) and ld.get("@type") == "ItemList" and "numberOfItems" in ld:
            n_el = len(ld.get("itemListElement") or [])
            if int(ld["numberOfItems"]) != n_el:
                errors.append(f"{rel}: ItemList numberOfItems {ld['numberOfItems']} != 要素数 {n_el}")
            # P2-4 (Astra followup 2026-12-08): ID 集合一致まで照合を拡張。
            # - 全 ItemList: 要素 URL が指す実ファイルが存在すること。
            # - 一覧ページ (area/** と予算ハブ) は、可視の施設リンク集合と ItemList の
            #   施設 ID 集合が完全一致すること (LD だけ古い/可視だけ多い drift を検出)。
            def _site_path(u, base_dir):
                if not u: return None
                if u.startswith("https://saunaoyado.com/"):
                    return u[len("https://saunaoyado.com/"):]
                if u.startswith(("http://", "https://", "//")): return None
                import posixpath
                return posixpath.normpath(posixpath.join(base_dir, u.split("#")[0].split("?")[0]))
            base_dir = str(rel.parent) if str(rel.parent) != "." else ""
            item_paths = []
            for e in (ld.get("itemListElement") or []):
                if isinstance(e, dict):
                    it = e.get("item") or {}
                    u = (it.get("@id") or it.get("url")) if isinstance(it, dict) else (it if isinstance(it, str) else None)
                    if not u: u = e.get("url")
                    sp = _site_path(u, base_dir)
                    if sp: item_paths.append(sp)
            for sp in item_paths:
                tgt = ROOT / sp
                if sp.endswith("/"): tgt = tgt / "index.html"
                if not tgt.exists():
                    errors.append(f"{rel}: ItemList 要素の実ファイルなし {sp}")
            is_list_page = (str(rel).startswith("area/") or
                            (len(rel.parts) == 2 and rel.parts[0] == "articles" and rel.name.startswith("budget-")))
            if is_list_page:
                vis_hotels = set()
                for href in re.findall(r'href="([^"#]+)"', t):
                    sp = _site_path(href, base_dir)
                    if sp and sp.startswith("hotel/"): vis_hotels.add(sp)
                ld_hotels = {sp for sp in item_paths if sp.startswith("hotel/")}
                if vis_hotels != ld_hotels:
                    errors.append(f"{rel}: ItemList 施設ID集合 != 可視リンク集合 "
                                  f"(LDのみ {sorted(ld_hotels - vis_hotels)} / 可視のみ {sorted(vis_hotels - ld_hotels)})")

# 7. 内部リンク
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    for href in re.findall(r'href="([^"#]+)(?:#[^"]*)?"', t):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "//")):
            continue
        if "{{" in href:
            continue  # TEMPLATE-hotel.html のプレースホルダは対象外
        href = href.split("?")[0]
        if not href:
            continue
        target = (p.parent / href).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            continue
        if href.endswith("/"):
            target = target / "index.html"
        if not target.exists():
            errors.append(f"{rel}: リンク切れ {href}")

# 8. a8mat 保全 (元々あったページで欠落していないか)
for f in facs:
    t = texts.get(ROOT / f["url"], "")
    if f.get("has_agoda_a8") and A8 not in t:
        errors.append(f"{f['url']}: a8mat 欠落")

# 9. 時限・発表時点価格の期限切れ検知 (F-P1-2, Fable 2026-12-07 / 期限管理を機械化 2026-12-07 13:50便)
# - price_valid_until: 宿泊対象期間の終了日。過ぎたら予算判定可能のまま置いてはいけない
#   (generate_site_data.py も生成時に自動で対象外へ落とす)。
# - price_recheck_by: 終了日が明記されない時限プラン (アニバーサリー等) の再確認期限。
#   過ぎたら再確認するまでエラーにする。
# - 時限キーワードを含む価格は、上記いずれかがあるか、予算対象外＋「発表時点」の
#   注記があるものだけを許す。
import datetime as _dt
_TODAY = _dt.date.today().isoformat()
TIMEBOUND_KW = ("記念プラン", "開業時", "開業記念", "新設記念", "完成発表",
                "限定プラン", "アニバーサリー", "特別プラン")
_price = json.loads((ROOT / "price-data.json").read_text(encoding="utf-8"))["facilities"]
for slug, v in _price.items():
    basis = v.get("price_basis") or ""
    note = v.get("price_note") or ""
    vu = v.get("price_valid_until")
    rb = v.get("price_recheck_by")
    if vu and vu < _TODAY and v.get("price_budget_eligible"):
        errors.append(f"price-data:{slug}: 期限切れ価格 (〜{vu}) が予算判定可能なまま (F-P1-2)")
    if rb and rb < _TODAY and v.get("price_budget_eligible"):
        errors.append(f"price-data:{slug}: 再確認期限 ({rb}) を過ぎた価格が予算判定可能なまま (P2-5: 生成時に自動除外されるはず)")
    if any(k in basis for k in TIMEBOUND_KW):
        managed = bool(vu or rb) or (not v.get("price_budget_eligible") and "発表時点" in note)
        if not managed:
            errors.append(f"price-data:{slug}: 時限価格に期限管理 (valid_until/recheck_by) がない (F-P1-2)")


# 10. 文章の単調さチェック (2026-12-07 文体ルール / 知識適用の実物検証 第1号)
# 警告 (エラーではない): (a) 同一文末パターンの3連続 (b) 施設紹介段落がスペック列挙のみで場面の一文を含まない疑い
warnings = []
_END_PATTERNS = ["ください","でした","ました","です","ます","ません","あります","います","なります","されます","できます","だ","である"]
_SCENE_WORDS = ("窓","眺","景色","展望","湖","森","海","空","風","朝","夕","夜","テラス","屋上","庭","蔵","洞窟","井戸","仕込み","湯気","蒸気","火","光","静け","香り","フレグランス","渓谷","島","プール","温泉","露天")
_EDITORIAL_WORDS = ("思う","嬉しい","いい","たまらない","ぐっと","行きたい","驚","頼もしい","魅力","理由","ポイント","おすすめ","外せません","正解","安心感","贅沢","非日常","印象")
def _ending(sentence):
    st = sentence.strip().rstrip("。！？!?")
    for pat in _END_PATTERNS:
        if st.endswith(pat):
            return pat
    return "その他"
def _plain(html_frag):
    return re.sub(r"<[^>]+>", "", html_frag)
for ap in sorted((ROOT / "articles").glob("*.html")):
    at = texts.get(ap, "")
    paras = re.findall(r"<p[^>]*>(.*?)</p>", at, re.S)
    for pi, frag in enumerate(paras):
        plain = _plain(frag)
        sents = [x for x in re.split(r"(?<=[。！？])", plain) if x.strip()]
        ends = [_ending(x) for x in sents]
        run = 1
        for i in range(1, len(ends)):
            run = run + 1 if ends[i] == ends[i-1] and ends[i] != "その他" else 1
            if run == 3:
                warnings.append(f"articles/{ap.name} 段落{pi+1}: 文末「{ends[i]}」が3連続")
        if 'href="../hotel/' in frag or "href='../hotel/" in frag:
            has_spec = bool(re.search(r"\d+\s*(℃|㎡|室|棟|名|分|%)|定員|水深", plain))
            has_scene = any(w in plain for w in _SCENE_WORDS) or any(w in plain for w in _EDITORIAL_WORDS)
            if has_spec and not has_scene:
                warnings.append(f"articles/{ap.name} 段落{pi+1}: 施設紹介がスペック列挙のみの疑い (場面の一文なし)")

# agy-urgent-paren-check:start
# 11. 括弧整合チェック (S-1 / 2026-12-08 追加):
# 全HTML（.room-confirm を含む全ページ）で全角括弧「（」と「）」の数が一致しない箇所、
# および .room-confirm への「確認中」「未確認」「運営発表」混入を不一致として報告する。
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    for rc_m in re.finditer(r'<div class="room-confirm"[^>]*>(.*?)</div>', t, re.S):
        rc_plain = re.sub(r"<[^>]+>", "", rc_m.group(1))
        if rc_plain.count("（") != rc_plain.count("）"):
            errors.append(f"{rel}: .room-confirm の括弧数不一致 ({rc_plain.strip()[:80]})")
        for bad_kw in ("確認中", "未確認", "運営発表"):
            if bad_kw in rc_plain:
                errors.append(f"{rel}: .room-confirm に未確認・内部表記「{bad_kw}」混入 ({rc_plain.strip()[:80]})")
    t_body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t, flags=re.S)
    if t.count("（") != t.count("）"):
        errors.append(f"{rel}: ファイル全体の全角括弧数不一致 （={t.count('（')} != ）={t.count('）')}")
    else:
        for blk_m in re.finditer(r"<(p|li|dd|dt|td|th|h1|h2|h3|title)\b[^>]*>(.*?)</\1>", t_body, re.S):
            blk_plain = re.sub(r"<[^>]+>", "", blk_m.group(2))
            if blk_plain.count("（") != blk_plain.count("）"):
                errors.append(f"{rel}: <{blk_m.group(1)}> 内の括弧数不一致 ({blk_plain.strip()[:80]})")
                break
# agy-urgent-paren-check:end

# photo-gallery-check:start
# 12. 施設写真 (photos) スキーマ・ギャラリー描画検査 (2026-12-08 追加):
# - photos エントリがある場合: credit と alt が空でないこと、scene と source_type が定義済みの値であること、
#   source_type が illustration の場合は alt またはキャプションに「イメージ」を含むこと。
# - photos が空の施設に空枠ギャラリーが残っていないこと。
PHOTO_SCENES = ("arrival", "room", "sauna", "coldbath", "openair", "other")
PHOTO_SCENE_ORDER = {k: i for i, k in enumerate(PHOTO_SCENES)}
PHOTO_SOURCE_TYPES = ("permission", "rakuten-api", "vc", "a8", "illustration")
for f in facs:
    slug = f.get("slug", "")
    hp = ROOT / f["url"]
    ht = texts.get(hp, "")
    photos = f.get("photos")
    if photos is None:
        photos_list = []
    elif not isinstance(photos, list):
        errors.append(f"facilities.json:{slug}: photos が配列ではありません ({type(photos).__name__})")
        continue
    else:
        photos_list = photos

    fig_matches = list(re.finditer(
        r'<figure\b[^>]*class="[^"]*\bphoto-gallery__item\b[^"]*"[^>]*>(.*?)</figure>',
        ht,
        re.S,
    ))

    if not photos_list:
        if fig_matches or 'class="photo-gallery' in ht:
            errors.append(f"{f['url']}: photos が空なのにギャラリーHTMLが出力されています")
        continue

    if len(fig_matches) != len(photos_list):
        errors.append(
            f"{f['url']}: facilities.json の photos ({len(photos_list)}件) と描画ギャラリー要素数 ({len(fig_matches)}件) が不一致"
        )

    indexed_photos = []
    for idx, ph in enumerate(photos_list):
        pfx = f"facilities.json:{slug}:photos[{idx}]"
        if not isinstance(ph, dict):
            errors.append(f"{pfx}: オブジェクトではありません")
            continue
        src = ph.get("src")
        credit = ph.get("credit")
        alt = ph.get("alt")
        scene = ph.get("scene")
        source_type = ph.get("source_type")

        if not isinstance(src, str) or not src.strip():
            errors.append(f"{pfx}: src が空です")
        elif not src.strip().startswith(("http://", "https://", "//", "data:")):
            s_rel = src.strip()
            if s_rel.startswith("https://saunaoyado.com/"):
                s_rel = s_rel[len("https://saunaoyado.com/"):]
            while s_rel.startswith("../"):
                s_rel = s_rel[3:]
            if s_rel.startswith("./"):
                s_rel = s_rel[2:]
            s_rel = s_rel.lstrip("/").split("?")[0].split("#")[0]
            if s_rel and not (ROOT / s_rel).exists():
                errors.append(f"{pfx}: サイト内画像が存在しません ({s_rel})")

        if not isinstance(credit, str) or not credit.strip():
            errors.append(f"{pfx}: credit が空です")
        if not isinstance(alt, str) or not alt.strip():
            errors.append(f"{pfx}: alt が空です")
        if not isinstance(scene, str) or scene not in PHOTO_SCENES:
            errors.append(f"{pfx}: scene が定義済みの値ではありません ({scene!r})")
        if not isinstance(source_type, str) or source_type not in PHOTO_SOURCE_TYPES:
            errors.append(f"{pfx}: source_type が定義済みの値ではありません ({source_type!r})")

        indexed_photos.append((idx, ph))

    sorted_indexed = sorted(
        indexed_photos,
        key=lambda item: PHOTO_SCENE_ORDER.get(str(item[1].get("scene", "")), 99),
    )
    for s_pos, (orig_idx, ph) in enumerate(sorted_indexed):
        pfx = f"facilities.json:{slug}:photos[{orig_idx}]"
        html_cap_plain = ""
        if s_pos < len(fig_matches):
            cap_m = re.search(r"<figcaption\b[^>]*>(.*?)</figcaption>", fig_matches[s_pos].group(1), re.S)
            if cap_m:
                html_cap_plain = _plain(cap_m.group(1)).strip()
                if "写真提供:" not in html_cap_plain:
                    errors.append(f"{f['url']}: ギャラリー要素[{s_pos}] のキャプションに「写真提供:」がありません")
        if ph.get("source_type") == "illustration":
            alt_s = ph.get("alt") if isinstance(ph.get("alt"), str) else ""
            cap_s = ph.get("caption") if isinstance(ph.get("caption"), str) else ""
            if ("イメージ" not in alt_s) and ("イメージ" not in cap_s) and ("イメージ" not in html_cap_plain):
                errors.append(f"{pfx}: source_type=illustration ですが alt またはキャプションに「イメージ」を含みません")
# photo-gallery-check:end

# agy-round4-checks:start
# 13. href 全角・非ASCII文字混入検査 & div 開閉整合検査 & 内部「準備中」メモ露出検査 (Round 4 / 2026-12-08 追加):
# - 全HTMLの href 属性値に全角文字（（）、・、日本語等）が含まれていたら不一致とする
# - 全HTMLで <div> と </div> の開閉数が一致しない箇所があれば不一致とする
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    t_no_comment = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t_no_script = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t_no_comment, flags=re.S | re.I)
    for hm in re.finditer(r"""\bhref\s*=\s*(?:"([^"]*)"|'([^']*)')""", t_no_script, re.I):
        href_val = hm.group(1) if hm.group(1) is not None else hm.group(2)
        if any(ord(ch) > 127 for ch in href_val):
            errors.append(f"{rel}: href 属性値に全角・非ASCII文字が含まれています ({href_val[:90]})")
    div_opens = len(re.findall(r"<div\b[^>]*>", t_no_script, re.I))
    div_closes = len(re.findall(r"</div\s*>", t_no_script, re.I))
    if div_opens != div_closes:
        errors.append(f"{rel}: <div> 開閉数不一致 (<div={div_opens} != </div>={div_closes})")
    if str(rel).startswith("hotel/") and "agodaリンクは準備中" in t_no_script:
        errors.append(f"{rel}: 内部文言「agodaリンクは準備中」が残存しています")
# agy-round4-checks:end

# agy-round5-checks:start
# 14. Round 5 回帰防止検査 (2026-12-08 追加):
# - HTML本文の二重エスケープ (&amp;amp; 等) および facilities.json / JSON-LD 文字列内の &amp; 残存が 0 件であること
# - アフィリエイトリンクが0本のページに「※この記事はアフィリエイト広告を含みます。」が残っていないこと
# - トップページ #read の .read-cat 見出し件数（N本）が直下の実カード数と一致すること
# - articles/index.html が実在し、sitemap.xml に https://saunaoyado.com/articles/ が含まれること
_DOUBLE_ENT_RE = re.compile(r"&amp;(?:amp|lt|gt|quot|#\d+|#x[0-9a-fA-F]+);")
_AFF_MARKERS = ("a8mat", "px.a8.net", "valuecommerce.com", "afl.rakuten.co.jp", "moshimo.com", "linksynergy.com")
for _f_item in facs:
    for _fk, _fv in _f_item.items():
        if isinstance(_fv, str) and "&amp;" in _fv:
            errors.append(f"facilities.json:{_f_item['slug']}.{_fk}: HTMLエスケープ文字列 &amp; が混入しています")
for p, t in texts.items():
    rel = p.relative_to(ROOT)
    t_noscript = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t, flags=re.S | re.I)
    if _DOUBLE_ENT_RE.search(t_noscript):
        errors.append(f"{rel}: HTML本文に二重エスケープ (&amp;amp; 等) が残存しています")
    for _ldm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        if "&amp;" in _ldm.group(1):
            errors.append(f"{rel}: JSON-LD 内に &amp; が残存しています")
    if p.name not in ("TEMPLATE-hotel.html", "disclosure.html") and "※この記事はアフィリエイト広告を含みます。" in t:
        _has_aff = False
        for _am in re.finditer(r"<a\b([^>]*)>", t, re.I):
            _at = _am.group(1)
            if any(_mk in _at for _mk in _AFF_MARKERS) or re.search(r'\brel\s*=\s*["\'][^"\']*\bsponsored\b', _at, re.I):
                _has_aff = True
                break
        if not _has_aff:
            errors.append(f"{rel}: アフィリエイトリンクが0本なのにPR表記が残存しています")
_idx_t = texts.get(ROOT / "index.html", "")
_rs = _idx_t.find('<h2 id="read">')
_re = _idx_t.find('<section class="closing', _rs + 10) if _rs != -1 else -1
if _rs != -1 and _re != -1:
    _rchunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', _idx_t[_rs:_re])
    for _rci in range(1, len(_rchunks), 2):
        _rh = _rchunks[_rci]
        _rb = _rchunks[_rci + 1] if _rci + 1 < len(_rchunks) else ""
        _rm = re.search(r"（(\d+)本）", _rh)
        _rcards = len(re.findall(r'<div class="card\b', _rb))
        if _rm and int(_rm.group(1)) != _rcards:
            errors.append(f"index.html: {_rh} の件数 ({_rm.group(1)}) != 実カード数 ({_rcards})")
if not (ROOT / "articles" / "index.html").exists():
    errors.append("articles/index.html が存在しません (/articles/ が404になります)")
_sm_txt = (ROOT / "sitemap.xml").read_text(encoding="utf-8") if (ROOT / "sitemap.xml").exists() else ""
if "<loc>https://saunaoyado.com/articles/</loc>" not in _sm_txt:
    errors.append("sitemap.xml に https://saunaoyado.com/articles/ が含まれていません")
# agy-round5-checks:end

# agy-round6-checks:start
# 15. Round 6 回帰防止検査 (2026-12-08 追加):
# - (1c) articles/index.html が自己 canonical を持つ全記事を過不足なく網羅していること
# - (2)  全ページのアフィリエイトリンク有無 ⇔「アフィリエイト広告を含みます」表記の双方向一致
# - (3)  hotel/*.html の .same-pref-hotels と「同じエリアのサウナ付き客室」に重複宿リンクが無く、空の .same-pref-hotels も無いこと
_R6_AFF_MARKERS = ("a8mat", "px.a8.net", "valuecommerce.com", "afl.rakuten.co.jp", "moshimo.com", "linksynergy.com")

# (1c) articles/index.html の自己 canonical 記事網羅検査
_self_canon_articles = set()
for _ap in sorted((ROOT / "articles").glob("*.html")):
    if _ap.name == "index.html":
        continue
    _at = texts.get(_ap, "")
    _self_u = f"https://saunaoyado.com/articles/{_ap.name}"
    _cm = re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)["\']', _at, re.I)
    if not _cm:
        _cm = re.search(r'<link\b[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']', _at, re.I)
    if _cm and _cm.group(1).strip() == _self_u:
        _self_canon_articles.add(_ap.name)

_art_idx_t = texts.get(ROOT / "articles" / "index.html", "")
_art_idx_cards = set(re.findall(r'<div class="card"><h3><a href="([^"#?]+\.html)">', _art_idx_t))
_missing_in_art_idx = sorted(_self_canon_articles - _art_idx_cards)
_extra_in_art_idx = sorted(_art_idx_cards - _self_canon_articles)
if _missing_in_art_idx:
    errors.append(f"articles/index.html: 自己canonical記事の掲載漏れ {len(_missing_in_art_idx)}件 ({_missing_in_art_idx[:10]})")
if _extra_in_art_idx:
    errors.append(f"articles/index.html: 非自己canonical記事の混入 {len(_extra_in_art_idx)}件 ({_extra_in_art_idx[:10]})")

# (1a) 共通ナビ「読みもの」に #read 向きが残っていないこと（トップ index.html 自身の #read は維持されていること）
for _p, _t in texts.items():
    _rel = _p.relative_to(ROOT)
    if _rel == Path("index.html"):
        if not re.search(r'<a\b[^>]*href="#read"[^>]*>\s*読みもの\s*</a>', _t):
            errors.append("index.html: トップページ自身の共通ナビ「読みもの」ページ内リンク (#read) が失われています")
        continue
    if re.search(r'<a\b[^>]*href="[^"]*#read"[^>]*>\s*読みもの\s*</a>', _t):
        errors.append(f"{_rel}: 共通ナビ「読みもの」が #read のまま残っています (/articles/ 向きが必要)")

# (1c-extra) articles/index.html の各カテゴリ見出し件数（N本）と実カード数の一致
for _sec_m in re.finditer(r'<section\b[^>]*>\s*<h2 class="read-cat">([^<（]+)（(\d+)本）</h2>(.*?)</section>', _art_idx_t, re.S):
    _cat_n = int(_sec_m.group(2))
    _real_n = len(re.findall(r'<div class="card">', _sec_m.group(3)))
    if _cat_n != _real_n:
        errors.append(f"articles/index.html: カテゴリ「{_sec_m.group(1)}」見出し件数 ({_cat_n}本) != 実カード数 ({_real_n}本)")

# (2) アフィリエイトリンク有無 ⇔ PR表記の双方向検査 (JP / EN 分岐対応)
for _p, _t in texts.items():
    if _p.name in ("TEMPLATE-hotel.html", "disclosure.html"):
        continue
    _rel = _p.relative_to(ROOT)
    _is_en = _rel.parts and _rel.parts[0] == "en"
    _tc = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
    _tc = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", _tc, flags=re.S | re.I)
    _has_aff = False
    for _am in re.finditer(r"<a\b([^>]*)>", _tc, re.I):
        _attrs = _am.group(1)
        if any(_mk in _attrs for _mk in _R6_AFF_MARKERS) or re.search(r'\brel\s*=\s*["\'][^"\']*\bsponsored\b', _attrs, re.I):
            _has_aff = True
            break
    if _is_en:
        # en/index.html renders Agoda affiliate buttons dynamically via directory.js
        _has_en_pr = bool(re.search(r"Affiliate Disclosure \(PR\)|contains affiliate links|are affiliate links", _tc, re.I))
        if _rel == Path("en/index.html"):
            if not _has_en_pr:
                errors.append(f"{_rel}: 英語トップに Affiliate Disclosure 表記がありません")
        elif _has_aff and not _has_en_pr:
            errors.append(f"{_rel}: アフィリエイトリンクがあるのに英語 Affiliate Disclosure 表記がありません")
        elif (not _has_aff) and _has_en_pr:
            errors.append(f"{_rel}: アフィリエイトリンクが無いのに英語 Affiliate Disclosure 表記が残っています")
    else:
        _has_pr_exact = "アフィリエイト広告を含みます" in _tc
        _has_pr_any = bool(re.search(r"アフィリエイト広告(?:（PR）)?を含(?:みます|む場合があります)", _tc))
        if _has_aff and not _has_pr_exact:
            errors.append(f"{_rel}: アフィリエイトリンクがあるのに「アフィリエイト広告を含みます」の表記がありません")
        elif (not _has_aff) and _has_pr_any:
            errors.append(f"{_rel}: アフィリエイトリンクが無いのに「アフィリエイト広告を含みます」等の表記が残っています")

# (3) 施設ページ .same-pref-hotels と「同じエリアのサウナ付き客室」の重複・空セクション検査
for _p, _t in texts.items():
    _rel = _p.relative_to(ROOT)
    if not str(_rel).startswith("hotel/"):
        continue
    _spm = re.search(r'<section\b[^>]*class="[^"]*\bsame-pref-hotels\b[^"]*"[^>]*>(.*?)</section>', _t, re.S | re.I)
    if not _spm:
        continue
    _sp_fns = [Path(_h.split("#")[0].split("?")[0]).name for _h in re.findall(r'href=["\']([^"\']+)["\']', _spm.group(1), re.I)]
    if not _sp_fns:
        errors.append(f"{_rel}: 空の .same-pref-hotels セクションが残っています")
    _sam = re.search(r"<h2>同じエリアのサウナ付き客室</h2>\s*<ul[^>]*>(.*?)</ul>", _t, re.S | re.I)
    _sa_fns = {Path(_h.split("#")[0].split("?")[0]).name for _h in re.findall(r'href=["\']([^"\']+)["\']', _sam.group(1), re.I)} if _sam else set()
    _dups = sorted(set(_sp_fns) & _sa_fns)
    if _dups:
        errors.append(f"{_rel}: .same-pref-hotels と「同じエリアのサウナ付き客室」に重複宿があります ({_dups})")
# agy-round6-checks:end

# 13. sitemap / 記事一覧の収録漏れ (2026-12-09 追加: 県別記事47本の欠落回帰の再発防止)
_sm_path = ROOT / "sitemap.xml"
_sm = _sm_path.read_text(encoding="utf-8") if _sm_path.exists() else ""
_ai_path = ROOT / "articles" / "index.html"
_ai = _ai_path.read_text(encoding="utf-8") if _ai_path.exists() else ""
for _ap in sorted((ROOT / "articles").glob("*.html")):
    if _ap.name == "index.html":
        continue
    _loc = f"https://saunaoyado.com/articles/{_ap.name}"
    # canonical 統合済み記事 (県別記事など、正本へ canonical を向けた47本) は
    # sitemap / 記事一覧へ載せないのが正 (round6 検査 1c と同基準)
    _at = texts.get(_ap, "")
    _cm = re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)["\']', _at, re.I) or \
        re.search(r'<link\b[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']', _at, re.I)
    if not _cm or _cm.group(1).strip() != _loc:
        continue
    if _loc not in _sm:
        errors.append(f"sitemap.xml: 自己canonical記事 {_ap.name} が未収録")
    if f'href="{_ap.name}"' not in _ai:
        errors.append(f"articles/index.html: 自己canonical記事 {_ap.name} が未掲載")

# 16. /en/ 英語ディレクトリ・国際SEO・ぷらど2施設非存在検査 (2026-12-12 追加)
import xml.etree.ElementTree as _ET
_FORBIDDEN_TERMS = ("boxy-awaji", "villa-mon-temps-awaji", "ぷらど")
for _p, _t in texts.items():
    _rel = _p.relative_to(ROOT)
    for _ft in _FORBIDDEN_TERMS:
        if _ft in _t:
            errors.append(f"{_rel}: 削除済み禁止語「{_ft}」が残存しています")
for _ft in _FORBIDDEN_TERMS:
    if _ft in _sm:
        errors.append(f"sitemap.xml: 削除済み禁止語「{_ft}」が残存しています")
try:
    _ET.fromstring(_sm)
except Exception as _xe:
    errors.append(f"sitemap.xml: XML構文エラー ({_xe})")

_en_hotel_files = sorted((ROOT / "en" / "hotel").glob("*.html")) if (ROOT / "en" / "hotel").exists() else []
_fac_slugs = {f["slug"] for f in facs}
_en_hotel_slugs = {p.stem for p in _en_hotel_files}
if len(_en_hotel_files) != PAGES or _en_hotel_slugs != _fac_slugs:
    errors.append(
        f"en/hotel/: 英語施設ページ数 ({len(_en_hotel_files)}) != 正規施設数 ({PAGES}) "
        f"(不足 {sorted(_fac_slugs - _en_hotel_slugs)[:5]} / 余剰 {sorted(_en_hotel_slugs - _fac_slugs)[:5]})"
    )

_EN_LEAK_WORDS = ("確認中", "未確認", "運営発表", "準備中", "TODO", "TBD")
_en_html_files = [p for p in html_files if p.relative_to(ROOT).parts[0] == "en"]
for _ep in _en_html_files:
    _erel = _ep.relative_to(ROOT)
    _et = texts[_ep]
    if '<html lang="en">' not in _et:
        errors.append(f"{_erel}: <html lang=\"en\"> がありません")
    if 'property="og:locale" content="en_US"' not in _et:
        errors.append(f"{_erel}: og:locale=en_US がありません")
    _ebody = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", _et, flags=re.S | re.I)
    for _lw in _EN_LEAK_WORDS:
        if _lw in _ebody:
            errors.append(f"{_erel}: 英語ページに内部用語「{_lw}」がリークしています")
    # sitemap check for every /en/ page
    if _erel.name == "index.html":
        _eloc = f"https://saunaoyado.com/{_erel.parent.as_posix()}/"
    else:
        _eloc = f"https://saunaoyado.com/{_erel.as_posix()}"
    if f"<loc>{_eloc}</loc>" not in _sm:
        errors.append(f"sitemap.xml: 英語ページ {_eloc} が未収録")

for _f in facs:
    _slug = _f["slug"]
    _ehp = ROOT / "en" / "hotel" / f"{_slug}.html"
    _jhp = ROOT / "hotel" / f"{_slug}.html"
    _eht = texts.get(_ehp, "")
    _jht = texts.get(_jhp, "")
    if _f.get("has_agoda_a8") and A8 not in _eht:
        errors.append(f"en/hotel/{_slug}.html: Agoda a8mat 欠落")
    _expected_en_u = f"https://saunaoyado.com/en/hotel/{_slug}.html"
    _expected_ja_u = f"https://saunaoyado.com/hotel/{_slug}.html"
    if f'hreflang="en" href="{_expected_en_u}"' not in _jht:
        errors.append(f"hotel/{_slug}.html: 日本語→英語 hreflang 欠落")
    if f'hreflang="ja" href="{_expected_ja_u}"' not in _eht:
        errors.append(f"en/hotel/{_slug}.html: 英語→日本語 hreflang 欠落")
    _ph_list = _f.get("photos") or []
    if _ph_list:
        if "Photo courtesy of " not in _eht:
            errors.append(f"en/hotel/{_slug}.html: 許諾写真の英語クレジット (Photo courtesy of) 欠落")
        _ld_match = re.search(r'<script type="application/ld\+json">(\{"@context":\s*"https://schema\.org",\s*"@type":\s*"LodgingBusiness".*?)</script>', _eht, re.S)
        if not _ld_match:
            errors.append(f"en/hotel/{_slug}.html: LodgingBusiness JSON-LD 欠落")
        else:
            _ld_obj = json.loads(_ld_match.group(1))
            _ld_imgs = _ld_obj.get("image") or []
            if len(_ld_imgs) != len(_ph_list):
                errors.append(f"en/hotel/{_slug}.html: JSON-LD image配列 ({len(_ld_imgs)}) != 許諾写真数 ({len(_ph_list)})")

print(f"検査: 掲載{PAGES}軒 / 英語施設{len(_en_hotel_files)}軒 / 料金確認{CONFIRMED}軒 / 予算判定可能{len(ELIG)}軒 {BANDS} / カップル{COUPLE}軒 / HTML {len(html_files)}件 (うち /en/ {len(_en_html_files)}件)")
if errors:
    print(f"不一致 {len(errors)} 件:")
    for e in errors[:60]:
        print(" -", e)
    sys.exit(1)
print(f"単調さ警告 {len(warnings)} 件:")
for w in warnings[:80]:
    print(" - [warn]", w)
print("不一致 0 件 / 内部リンク切れ 0 件")
