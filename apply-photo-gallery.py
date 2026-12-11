#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-photo-gallery.py — サウなお宿 施設ページ写真ギャラリー受け皿パッチスクリプト（冪等）

役割:
  1. facilities.json の各施設に任意フィールド `photos`（配列、未設定時は []）のスキーマを整え、
     photos エントリがある施設についてスキーマ整合を検証する。
     各要素スキーマ:
       {
         "src": "画像URLまたはサイト内パス",
         "credit": "提供者名（表示は「写真提供: ○○」）",
         "alt": "代替テキスト",
         "scene": "arrival | room | sauna | coldbath | openair | other",
         "source_type": "permission | rakuten-api | vc | a8 | illustration"
       }
  2. hotel/*.html に対し、photos が1件以上ある施設のみ、ファーストビュー（タイトル・6軸パネル直後）
     かつ本文（滞在の楽しみ・場面描写）へ繋がる位置に .photo-gallery セクションを挿入・更新する。
     - 並び順は体験の流れ順（arrival → room → sauna → coldbath → openair → other）に安定ソート。
     - 各写真に「写真提供: {credit}」をキャプションとして付与。
     - source_type が rakuten-api の場合はクレジットを画像左下に重ねる構造（.photo-gallery__item--overlay / .photo-gallery__caption--overlay）で出力。
     - source_type が illustration の場合はキャプションに「イメージ」を明記し、実写真と誤認させない。
     - photos が空（または未設定）の施設にはギャラリーを一切出力せず、既存ブロックがあれば除去する。
  3. LodgingBusiness JSON-LD の `image` および OGP/Twitter カード画像を連動させる:
     - photos がある施設:
       - LodgingBusiness JSON-LD `image`: 実写写真の絶対URL配列（`["https://saunaoyado.com/photos/...", ...]`）。
       - `og:image` / `twitter:image`: 最も訴求力の高い実写カット（`scene == "sauna"` の先頭、無ければソート後の第1カット）の絶対URL。
     - photos が無い施設: 現行の https://saunaoyado.com/assets/ogp.jpg に保つ（テスト後に空へ戻した場合も元に戻る）。
  4. Core Web Vitals / 画像SEO属性:
     - `width="876" height="480"` を明示し、先頭画像へ `fetchpriority="high"`、2枚目以降へ `loading="lazy" decoding="async"` を付与。
  5. 都道府県一覧 (`area/*/*.html`) の対象施設カードへ「公式写真N枚」バッジ（許諾条件の施設ページ限定を遵守し、画像本体の転載は行わない）を冪等に同期する。
  6. style.css 末尾の /* photo-gallery:start */ 〜 /* photo-gallery:end */ ブロックを冪等に同期する
     （既存クラスの上書きは一切行わない）。

制約:
  - 冪等（何度実行しても結果が同一）
  - ダミー画像・プレースホルダー枠は一切出力しない
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および全アフィリエイトリンク href は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
"""
from __future__ import annotations

import html as _html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SITE_ORIGIN = "https://saunaoyado.com"
DEFAULT_LD_IMAGE = f"{SITE_ORIGIN}/assets/ogp.jpg"

A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"

AFFILIATE_MARKERS = (
    "px.a8.net",
    "hb.afl.rakuten.co.jp",
    "ck.jp.ap.valuecommerce.com",
    "agoda.com",
    "booking.com",
    "ikyu.com",
    "travel.rakuten.co.jp",
)

# 体験の流れ順: arrival → room → sauna → coldbath → openair → other
SCENE_ORDER: dict[str, int] = {
    "arrival": 0,
    "room": 1,
    "sauna": 2,
    "coldbath": 3,
    "openair": 4,
    "other": 5,
}

SCENE_LABELS: dict[str, str] = {
    "arrival": "到着・外観",
    "room": "客室",
    "sauna": "サウナ",
    "coldbath": "水風呂",
    "openair": "外気浴・休憩",
    "other": "",
}

VALID_SCENES = tuple(SCENE_ORDER.keys())
VALID_SOURCE_TYPES = ("permission", "rakuten-api", "vc", "a8", "illustration")

GALLERY_START = "<!-- photo-gallery:start -->"
GALLERY_END = "<!-- photo-gallery:end -->"

PHOTO_GALLERY_CSS = """/* photo-gallery:start */
/* ============================================================
   施設ページ写真ギャラリー受け皿 (.photo-gallery*, 2026-12-08)
   - photos が1件以上ある施設のみ apply-photo-gallery.py が挿入
   - スマホ1列・PC複数列、アスペクト比保持、クレジット可読性を確保
   - rakuten-api は画像左下にクレジットを重ねる構造 (.photo-gallery__item--overlay)
   - illustration はキャプションに「イメージ」を明記 (.photo-gallery__tag--illust)
   - 既存クラスの上書きなし（すべて .photo-gallery* の新規クラス）
   ============================================================ */
.photo-gallery {
  margin: 18px 0 26px;
}
.photo-gallery__grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
  align-items: start;
}
.photo-gallery--count-1 .photo-gallery__grid {
  grid-template-columns: minmax(0, 720px);
}
.photo-gallery--count-2 .photo-gallery__grid,
.photo-gallery--count-4 .photo-gallery__grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}
.photo-gallery--count-5 .photo-gallery__grid {
  grid-template-columns: repeat(6, minmax(0, 1fr));
}
.photo-gallery--count-5 .photo-gallery__item:nth-child(1),
.photo-gallery--count-5 .photo-gallery__item:nth-child(2) {
  grid-column: span 3;
}
.photo-gallery--count-5 .photo-gallery__item:nth-child(n+3) {
  grid-column: span 2;
}
.photo-gallery__item {
  margin: 0;
  position: relative;
  background: var(--surface, #fffdf8);
  border: 1px solid var(--line, #e0d2ba);
  border-radius: 4px;
  overflow: hidden;
}
.photo-gallery__media {
  position: relative;
  width: 100%;
  aspect-ratio: 876 / 480;
  overflow: hidden;
  background: var(--bg-soft, #efe5cf);
}
.photo-gallery--count-1 .photo-gallery__media {
  aspect-ratio: 876 / 480;
}
.photo-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  margin-left: 6px;
  padding: 2px 8px;
  font-size: 12px;
  font-weight: 700;
  line-height: 1.4;
  color: #0f3524;
  background: #e7f0ea;
  border: 1px solid #b8d0c0;
  border-radius: 3px;
  vertical-align: middle;
}
.photo-gallery__img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.photo-gallery__caption {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 4px 10px;
  padding: 8px 12px;
  font-size: 13px;
  line-height: 1.5;
  color: var(--muted, #68584b);
  background: var(--surface, #fffdf8);
  border-top: 1px solid var(--line-soft, #eadfc9);
}
.photo-gallery__scene {
  font-weight: 700;
  color: var(--accent-deep, #7a3906);
}
.photo-gallery__tag--illust {
  display: inline-flex;
  align-items: center;
  padding: 1px 8px;
  font-size: 13px;
  font-weight: 700;
  color: var(--accent-deep, #7a3906);
  background: var(--accent-soft, #f7e8d2);
  border: 1px solid var(--line, #e0d2ba);
  border-radius: 3px;
}
.photo-gallery__credit {
  color: var(--muted, #68584b);
  margin-left: auto;
}
.photo-gallery__caption--overlay {
  position: absolute;
  left: 8px;
  bottom: 8px;
  right: auto;
  max-width: calc(100% - 16px);
  z-index: 2;
  padding: 4px 10px;
  border-top: none;
  border-radius: 3px;
  background: rgba(23, 19, 16, 0.82);
  color: #fffdf8;
  justify-content: flex-start;
  gap: 4px 8px;
  overflow-wrap: anywhere;
}
.photo-gallery__caption--overlay .photo-gallery__scene {
  color: #f7ecc9;
}
.photo-gallery__caption--overlay .photo-gallery__credit {
  color: #fffdf8;
  margin-left: 0;
}

@media (max-width: 860px) {
  .photo-gallery__grid,
  .photo-gallery--count-5 .photo-gallery__grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
  }
  .photo-gallery--count-5 .photo-gallery__item:nth-child(n) {
    grid-column: span 1;
  }
  .photo-gallery--count-5 .photo-gallery__item:nth-child(5) {
    grid-column: span 2;
  }
  .photo-gallery--count-1 .photo-gallery__grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .photo-gallery__grid,
  .photo-gallery--count-2 .photo-gallery__grid,
  .photo-gallery--count-4 .photo-gallery__grid,
  .photo-gallery--count-5 .photo-gallery__grid {
    grid-template-columns: 1fr;
    gap: 14px;
  }
  .photo-gallery--count-5 .photo-gallery__item:nth-child(n) {
    grid-column: span 1;
  }
  .photo-gallery--count-1 .photo-gallery__media {
    aspect-ratio: 876 / 480;
  }
}
/* photo-gallery:end */"""


def esc_text(s: str) -> str:
    return _html.escape(str(s), quote=False)


def esc_attr(s: str) -> str:
    return _html.escape(str(s), quote=True)


def extract_affiliate_hrefs(text: str) -> list[str]:
    return [
        href
        for href in re.findall(r'href="([^"]+)"', text)
        if any(m in href for m in AFFILIATE_MARKERS)
    ]


def normalize_site_rel_path(src: str) -> str | None:
    """外部URLであれば None、サイト内パスであればルート相対パス（先頭スラッシュなし）を返す。"""
    s = src.strip()
    if not s:
        return None
    if s.startswith(("http://", "https://", "//", "data:")):
        return None
    if s.startswith(f"{SITE_ORIGIN}/"):
        return s[len(SITE_ORIGIN) + 1 :]
    while s.startswith("../"):
        s = s[3:]
    if s.startswith("./"):
        s = s[2:]
    s = s.lstrip("/")
    return s


def resolve_img_src_for_hotel(src: str) -> str:
    """hotel/*.html（1階層下）内の <img src="..."> に設定するパス・URLへ変換する。"""
    s = src.strip()
    if s.startswith(("http://", "https://", "//", "data:")):
        return s
    rel = normalize_site_rel_path(s)
    return f"../{rel}" if rel else s


def resolve_ld_image_url(src: str) -> str:
    """LodgingBusiness JSON-LD の `image` 向けに絶対URLへ変換する。"""
    s = src.strip()
    if s.startswith(("http://", "https://")):
        return s
    if s.startswith("//"):
        return "https:" + s
    rel = normalize_site_rel_path(s)
    return f"{SITE_ORIGIN}/{rel}" if rel else s


def validate_facility_photos(slug: str, photos: object) -> list[str]:
    """1施設分の photos 配列を検証し、エラーメッセージ配列を返す。"""
    errs: list[str] = []
    if photos is None:
        return errs
    if not isinstance(photos, list):
        errs.append(f"facilities.json:{slug}: photos が配列ではありません ({type(photos).__name__})")
        return errs
    for idx, ph in enumerate(photos):
        prefix = f"facilities.json:{slug}:photos[{idx}]"
        if not isinstance(ph, dict):
            errs.append(f"{prefix}: オブジェクトではありません")
            continue
        src = ph.get("src")
        credit = ph.get("credit")
        alt = ph.get("alt")
        scene = ph.get("scene")
        source_type = ph.get("source_type")

        if not isinstance(src, str) or not src.strip():
            errs.append(f"{prefix}: src が空です")
        else:
            rel = normalize_site_rel_path(src)
            if rel is not None:
                local_file = ROOT / rel.split("?")[0].split("#")[0]
                if not local_file.exists():
                    errs.append(f"{prefix}: サイト内画像ファイルが存在しません ({rel})")

        if not isinstance(credit, str) or not credit.strip():
            errs.append(f"{prefix}: credit が空です")
        if not isinstance(alt, str) or not alt.strip():
            errs.append(f"{prefix}: alt が空です")
        if not isinstance(scene, str) or scene not in VALID_SCENES:
            errs.append(f"{prefix}: scene が未定義の値です ({scene!r}; 許容値={VALID_SCENES})")
        if not isinstance(source_type, str) or source_type not in VALID_SOURCE_TYPES:
            errs.append(f"{prefix}: source_type が未定義の値です ({source_type!r}; 許容値={VALID_SOURCE_TYPES})")
    return errs


def sort_photos_by_experience(photos: list[dict]) -> list[dict]:
    """体験の流れ順（arrival → room → sauna → coldbath → openair → other）に安定ソートする。"""
    return sorted(photos, key=lambda p: SCENE_ORDER.get(str(p.get("scene", "")), 99))


def render_photo_gallery_html(photos: list[dict]) -> str:
    """ソート済みの photos（1件以上）からギャラリーセクションHTMLを生成する。"""
    sorted_photos = sort_photos_by_experience(photos)
    n = len(sorted_photos)
    if n == 0:
        return ""

    if n == 1:
        count_mod = "1"
    elif n == 2:
        count_mod = "2"
    elif n == 4:
        count_mod = "4"
    elif n == 5:
        count_mod = "5"
    else:
        count_mod = "multi"

    items_html: list[str] = []
    for idx, ph in enumerate(sorted_photos):
        src = resolve_img_src_for_hotel(ph["src"])
        alt = ph["alt"].strip()
        raw_credit = ph["credit"].strip()
        clean_credit = re.sub(r"^写真提供\s*[:：]\s*", "", raw_credit).strip() or raw_credit
        scene = ph["scene"].strip()
        source_type = ph["source_type"].strip()

        is_rakuten = source_type == "rakuten-api"
        is_illust = source_type == "illustration"

        item_classes = ["photo-gallery__item", f"photo-gallery__item--{source_type}"]
        if is_rakuten:
            item_classes.append("photo-gallery__item--overlay")
        cap_classes = ["photo-gallery__caption"]
        if is_rakuten:
            cap_classes.append("photo-gallery__caption--overlay")

        cap_parts: list[str] = []
        if is_illust:
            cap_parts.append('<span class="photo-gallery__tag photo-gallery__tag--illust">※画像はイメージです</span>')
            scene_label = SCENE_LABELS.get(scene, "")
            if scene_label:
                cap_parts.append(f'<span class="photo-gallery__scene">{esc_text(scene_label)}（イメージ）</span>')
        else:
            scene_label = SCENE_LABELS.get(scene, "")
            if scene_label:
                cap_parts.append(f'<span class="photo-gallery__scene">{esc_text(scene_label)}</span>')

        extra_caption = (ph.get("caption") or "").strip() if isinstance(ph.get("caption"), str) else ""
        if extra_caption:
            cap_parts.append(f'<span class="photo-gallery__note">{esc_text(extra_caption)}</span>')

        cap_parts.append(f'<span class="photo-gallery__credit">写真提供: {esc_text(clean_credit)}</span>')

        img_perf_attr = ' fetchpriority="high"' if idx == 0 else ' loading="lazy" decoding="async"'
        fig = (
            f'<figure class="{" ".join(item_classes)}" data-scene="{esc_attr(scene)}" data-source-type="{esc_attr(source_type)}">'
            f'<div class="photo-gallery__media">'
            f'<img class="photo-gallery__img" src="{esc_attr(src)}" alt="{esc_attr(alt)}" width="876" height="480"{img_perf_attr}>'
            f"</div>"
            f'<figcaption class="{" ".join(cap_classes)}">{"".join(cap_parts)}</figcaption>'
            f"</figure>"
        )
        items_html.append(fig)

    section_html = (
        f"{GALLERY_START}"
        f'<section class="photo-gallery photo-gallery--count-{count_mod}" data-photo-gallery data-photo-count="{n}" aria-label="施設の写真">'
        f'<div class="photo-gallery__grid">'
        + "".join(items_html)
        + "</div></section>"
        f"{GALLERY_END}"
    )
    return section_html


def pick_hero_og_image_url(sorted_photos: list[dict]) -> str:
    """SNS共有(og:image / twitter:image)向けの代表実写カットURLを選ぶ（sauna優先→第1実写→既定OGP）。"""
    real_photos = [p for p in sorted_photos if p.get("source_type") != "illustration"]
    if not real_photos:
        return DEFAULT_LD_IMAGE
    for p in real_photos:
        if p.get("scene") == "sauna":
            return resolve_ld_image_url(p["src"])
    return resolve_ld_image_url(real_photos[0]["src"])


def update_lodging_business_image(html_text: str, target_image_val: str | list[str]) -> str:
    """LodgingBusiness JSON-LD の `image` を target_image_val（実写URL配列または既定OGP文字列）に同期する。"""
    pattern = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)

    def _repl(m: re.Match[str]) -> str:
        raw = m.group(2).strip()
        try:
            ld = json.loads(raw)
        except Exception:
            return m.group(0)
        if isinstance(ld, dict) and ld.get("@type") == "LodgingBusiness":
            if ld.get("image") == target_image_val:
                return m.group(0)
            ld["image"] = target_image_val
            return m.group(1) + json.dumps(ld, ensure_ascii=False) + m.group(3)
        return m.group(0)

    return pattern.sub(_repl, html_text)


def update_og_and_twitter_image(html_text: str, target_og_url: str) -> str:
    """<meta property="og:image"> と <meta name="twitter:image"> を代表実写カットへ同期する。"""
    og_tag = f'<meta property="og:image" content="{esc_attr(target_og_url)}">'
    tw_tag = f'<meta name="twitter:image" content="{esc_attr(target_og_url)}">'

    if re.search(r'<meta\s+property="og:image"\s+content="[^"]*">', html_text):
        html_text = re.sub(
            r'<meta\s+property="og:image"\s+content="[^"]*">',
            lambda _: og_tag,
            html_text,
            count=1,
        )

    if re.search(r'<meta\s+name="twitter:image"\s+content="[^"]*">', html_text):
        html_text = re.sub(
            r'<meta\s+name="twitter:image"\s+content="[^"]*">',
            lambda _: tw_tag,
            html_text,
            count=1,
        )
    elif '<meta name="twitter:card" content="summary_large_image">' in html_text:
        html_text = html_text.replace(
            '<meta name="twitter:card" content="summary_large_image">',
            '<meta name="twitter:card" content="summary_large_image">' + tw_tag,
            1,
        )
    return html_text


def apply_gallery_to_hotel_html(html_text: str, photos: list[dict]) -> str:
    """施設HTML文字列に対し、ギャラリーセクションの挿入／更新／除去と JSON-LD・OGP/Twitter 画像連動を適用する。"""
    sorted_photos = sort_photos_by_experience(photos)
    existing_re = re.compile(
        r"\n?" + re.escape(GALLERY_START) + r".*?" + re.escape(GALLERY_END),
        re.S,
    )

    if sorted_photos:
        gallery_block = render_photo_gallery_html(sorted_photos)
        if GALLERY_START in html_text and GALLERY_END in html_text:
            replace_re = re.compile(
                re.escape(GALLERY_START) + r".*?" + re.escape(GALLERY_END),
                re.S,
            )
            html_text = replace_re.sub(lambda _: gallery_block, html_text, count=1)
        elif "<!-- agy-b2-spec6:end -->" in html_text:
            html_text = html_text.replace(
                "<!-- agy-b2-spec6:end -->",
                "<!-- agy-b2-spec6:end -->\n" + gallery_block,
                1,
            )
        elif "<!-- photo-gallery-slot" in html_text:
            slot_re = re.compile(r"(<!--\s*photo-gallery-slot.*?-->)", re.S)
            html_text = slot_re.sub(lambda m: m.group(1) + "\n" + gallery_block, html_text, count=1)
        elif '<section class="hotel-scene-b2"' in html_text:
            html_text = html_text.replace(
                '<section class="hotel-scene-b2"',
                gallery_block + '\n<section class="hotel-scene-b2"',
                1,
            )
        elif '<p class="lead">' in html_text:
            html_text = html_text.replace(
                '<p class="lead">',
                gallery_block + '\n<p class="lead">',
                1,
            )
        real_urls = [
            resolve_ld_image_url(p["src"])
            for p in sorted_photos
            if p.get("source_type") != "illustration"
        ]
        target_ld_image: str | list[str] = real_urls if real_urls else DEFAULT_LD_IMAGE
        target_og_image = pick_hero_og_image_url(sorted_photos)
    else:
        if GALLERY_START in html_text:
            html_text = existing_re.sub("", html_text)
        target_ld_image = DEFAULT_LD_IMAGE
        target_og_image = DEFAULT_LD_IMAGE

    html_text = update_lodging_business_image(html_text, target_ld_image)
    html_text = update_og_and_twitter_image(html_text, target_og_image)
    return html_text


def sync_pref_card_photo_badges(photo_counts: dict[str, int]) -> int:
    """都道府県一覧 (area/*/*.html) のカードへ公式写真ありバッジを冪等に同期する（写真本体の転載は行わない）。"""
    updated = 0
    pref_files = sorted((ROOT / "area").glob("*/*.html"))
    badge_strip_re = re.compile(r'<span class="photo-badge" data-photo-badge>.*?</span>')
    card_re = re.compile(
        r'(<article class="pref-card-b2"[^>]*data-slug="([^"]+)"[^>]*><div class="pref-card-b2__head"><span class="pref-card-b2__place">[^<]*</span>)',
        re.S,
    )
    for pf in pref_files:
        orig = pf.read_text(encoding="utf-8")
        # まず既存の photo-badge を除去してクリーンに再付与
        cleaned = badge_strip_re.sub("", orig)
        def _add_badge(m: re.Match[str]) -> str:
            slug = m.group(2)
            cnt = photo_counts.get(slug, 0)
            if cnt > 0:
                return f'{m.group(1)}<span class="photo-badge" data-photo-badge>公式写真{cnt}枚</span>'
            return m.group(1)
        new_txt = card_re.sub(_add_badge, cleaned)
        if new_txt != orig:
            pf.write_text(new_txt, encoding="utf-8")
            updated += 1
    return updated


def sync_style_css() -> bool:
    """style.css 末尾の photo-gallery 専用CSSブロックを冪等に同期する。"""
    css_path = ROOT / "style.css"
    orig = css_path.read_text(encoding="utf-8")
    t = orig
    if "/* photo-gallery:start */" in t and "/* photo-gallery:end */" in t:
        t = re.sub(
            r"/\* photo-gallery:start \*/.*?/\* photo-gallery:end \*/",
            lambda _: PHOTO_GALLERY_CSS,
            t,
            count=1,
            flags=re.S,
        )
    else:
        t = t.rstrip() + "\n\n" + PHOTO_GALLERY_CSS + "\n"
    if t != orig:
        css_path.write_text(t, encoding="utf-8")
        return True
    return False


def main() -> int:
    fac_path = ROOT / "facilities.json"
    orig_fac_raw = fac_path.read_text(encoding="utf-8")
    data = json.loads(orig_fac_raw)
    facilities = data.get("facilities", [])

    # 1. スキーマ初期化（未設定の施設に任意フィールド photos: [] を用意）＋事前検証
    schema_errors: list[str] = []
    for f in facilities:
        slug = f.get("slug", "<unknown>")
        if "photos" not in f:
            f["photos"] = []
        schema_errors.extend(validate_facility_photos(slug, f.get("photos")))

    if schema_errors:
        print(f"ERROR: photos スキーマ検証エラー ({len(schema_errors)}件):", file=sys.stderr)
        for err in schema_errors:
            print(" -", err, file=sys.stderr)
        return 1

    new_fac_raw = json.dumps(data, ensure_ascii=False, indent=1)
    fac_json_updated = False
    if new_fac_raw != orig_fac_raw:
        fac_path.write_text(new_fac_raw, encoding="utf-8")
        fac_json_updated = True

    # 2. 事前スナップショット（アフィリエイトリンク・a8mat・キーフレーズ保全確認）
    hotel_files = sorted((ROOT / "hotel").glob("*.html"))
    before_aff: dict[Path, list[str]] = {}
    before_a8: dict[Path, int] = {}
    for hp in hotel_files:
        txt = hp.read_text(encoding="utf-8")
        before_aff[hp] = extract_affiliate_hrefs(txt)
        before_a8[hp] = txt.count(A8MAT)

    # 3. style.css の同期
    css_updated = sync_style_css()

    # 4. 各施設ページへのギャラリー適用・JSON-LD連動
    fac_by_slug = {f["slug"]: f for f in facilities}
    pages_updated = 0
    pages_with_gallery = 0

    for hp in hotel_files:
        slug = hp.stem
        fac = fac_by_slug.get(slug)
        photos = (fac.get("photos") or []) if fac else []
        if photos:
            pages_with_gallery += 1

        orig_html = hp.read_text(encoding="utf-8")
        new_html = apply_gallery_to_hotel_html(orig_html, photos)
        if new_html != orig_html:
            hp.write_text(new_html, encoding="utf-8")
            pages_updated += 1

    # 4b. 都道府県一覧カードへ公式写真ありバッジを同期
    photo_counts = {
        f["slug"]: sum(1 for p in (f.get("photos") or []) if p.get("source_type") != "illustration")
        for f in facilities
    }
    pref_pages_updated = sync_pref_card_photo_badges(photo_counts)

    # 5. 事後保全アサーション
    violations: list[str] = []
    for hp in hotel_files:
        txt = hp.read_text(encoding="utf-8")
        if extract_affiliate_hrefs(txt) != before_aff[hp]:
            violations.append(f"{hp.relative_to(ROOT)}: アフィリエイトリンク href が変化しました")
        if txt.count(A8MAT) != before_a8[hp]:
            violations.append(f"{hp.relative_to(ROOT)}: a8mat 出現回数が変化しました")

    design_txt = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
    if KEYPHRASE not in design_txt:
        violations.append("DESIGN.md のキーフレーズが保全されていません")

    if violations:
        for v in violations:
            print("ERROR:", v, file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "facilities_total": len(facilities),
                "facilities_json_updated": fac_json_updated,
                "style_css_updated": css_updated,
                "pages_with_gallery": pages_with_gallery,
                "hotel_pages_updated": pages_updated,
                "pref_pages_updated": pref_pages_updated,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
