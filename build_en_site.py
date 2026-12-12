#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sauna Oyado English Directory Static Site Builder (/en/)
Single source of truth: facilities.json (verified 266 stays) + price-data.json + data/en-facilities-meta.json

Generates:
  - en/facilities-en.json        (interactive finder index for all 266 stays)
  - en/index.html                (English home: Tattoo-Friendly Private Sauna & Onsen Ryokans in Japan)
  - en/hotel/{slug}.html         (266 individual English property pages)
  - en/area/{region-or-pref}.html (9 regions + 45 prefectures = 54 pages covering all 47 prefectures)
  - en/guides/index.html + 5 high-intent comparison guides
Updates safely (idempotent):
  - Bidirectional hreflang links on JP index.html, hotel/*.html (266), area/*.html (9), area/*/*.html (45)
  - sitemap.xml (preserves all existing JP URLs, adds all /en/ URLs with <image:image> for 10 permitted stays)

Never touches docs/photo-permission-ledger.md or photo-permission-ledger.md.
Strictly blocks discontinued facilities (boxy-awaji, villa-mon-temps-awaji).
"""
from __future__ import annotations

import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://saunaoyado.com"
TODAY = "2026-12-12"
A8_MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
FORBIDDEN_SLUGS = {"boxy-awaji", "merivas-motobu", "villa-mon-temps-awaji"}

REGIONS = [
    ("hokkaido", "Hokkaido", "北海道", "Sapporo, Jozankei Onsen, Niseko, Furano, Shiretoko & Lake Akan"),
    ("tohoku", "Tohoku", "東北地方", "Sendai, Akiu Onsen, Zao, Morioka, Yamagata & Lake Inawashiro"),
    ("kanto", "Kanto", "関東地方", "Tokyo, Hakone, Yugawara, Nikko, Nasu, Kusatsu & Chiba Coast"),
    ("chubu", "Chubu", "中部地方", "Mt. Fuji, Kawaguchiko, Atami, Izu, Karuizawa, Hakuba, Takayama & Kanazawa"),
    ("kansai", "Kansai", "関西地方", "Kyoto, Osaka, Arima Onsen, Kobe, Awaji Island, Lake Biwa, Nara & Shirahama"),
    ("chugoku", "Chugoku", "中国地方", "Hiroshima, Onomichi Shimanami, Shimonoseki, Matsue, Izumo & Yubara Onsen"),
    ("shikoku", "Shikoku", "四国地方", "Shodoshima, Takamatsu, Kotohira, Dogo Onsen, Naruto & Niyodo River"),
    ("kyushu", "Kyushu", "九州地方", "Fukuoka, Itoshima, Beppu, Yufuin, Kurokawa Onsen, Takeo, Nagasaki & Kirishima"),
    ("okinawa", "Okinawa", "沖縄", "Naha, Chatan, Motobu, Kouri Island, Miyako Island & Kume Island"),
]
REGION_BY_SLUG = {r[0]: r for r in REGIONS}

# Prefecture Japanese -> (slug, English name, region_slug, short travel highlight)
PREFECTURES: dict[str, tuple[str, str, str, str]] = {
    "北海道": ("hokkaido", "Hokkaido", "hokkaido", "Sapporo, Jozankei Onsen, Niseko, Otaru, Furano & Shiretoko"),
    "青森県": ("aomori", "Aomori", "tohoku", "Shirakami-Sanchi & Fukaura coastal retreats"),
    "岩手県": ("iwate", "Iwate", "tohoku", "Morioka, Hanamaki, Tono & Iwaizumi"),
    "宮城県": ("miyagi", "Miyagi", "tohoku", "Sendai, Akiu Onsen & Zao Togatta Onsen"),
    "秋田県": ("akita", "Akita", "tohoku", "Yokote snow-country sauna stays"),
    "山形県": ("yamagata", "Yamagata", "tohoku", "Kaminoyama Onsen, Yonezawa & Mogami"),
    "福島県": ("fukushima", "Fukushima", "tohoku", "Lake Inawashiro, Koriyama, Soma & Sukagawa"),
    "茨城県": ("ibaraki", "Ibaraki", "kanto", "Mito, Oarai Coast & Yuki"),
    "栃木県": ("tochigi", "Tochigi", "kanto", "Nikko, Kinugawa Onsen & Nasu Highlands"),
    "群馬県": ("gunma", "Gunma", "kanto", "Kusatsu Onsen, Minakami & Kitakaruizawa"),
    "埼玉県": ("saitama", "Saitama", "kanto", "Saitama-Shintoshin, Chichibu & Kawajima"),
    "千葉県": ("chiba", "Chiba", "kanto", "Kamogawa, Katsuura, Kujukuri & Kisarazu"),
    "東京都": ("tokyo", "Tokyo", "kanto", "Toranomon, Shinjuku, Asakusa, Meguro, Azabu, Ikebukuro & Okutama"),
    "神奈川県": ("kanagawa", "Kanagawa (Hakone & Yokohama)", "kanto", "Hakone Sengokuhara, Gora, Kowakudani, Yugawara & Shin-Yokohama"),
    "新潟県": ("niigata", "Niigata", "chubu", "Myoko Kogen, Tokamachi Satoyama, Tsukioka Onsen & Niigata City"),
    "富山県": ("toyama", "Toyama", "chubu", "Tateyama, Toyama City & Namerikawa"),
    "石川県": ("ishikawa", "Ishikawa (Kanazawa & Kaga)", "chubu", "Kanazawa & Yamanaka Onsen"),
    "福井県": ("fukui", "Fukui (Awara Onsen)", "chubu", "Awara Onsen, Echizen Coast & Fukui City"),
    "山梨県": ("yamanashi", "Yamanashi (Mt. Fuji & Kawaguchiko)", "chubu", "Lake Kawaguchiko, Lake Yamanakako, Oshino & Yatsugatake"),
    "長野県": ("nagano", "Nagano (Karuizawa & Hakuba)", "chubu", "Karuizawa, Hakuba, Lake Nojiri, Togakushi & Kurohime"),
    "岐阜県": ("gifu", "Gifu (Takayama & Gero)", "chubu", "Hida Takayama, Gero Onsen, Gujo & Yoro"),
    "静岡県": ("shizuoka", "Shizuoka (Atami, Izu & Gotemba)", "chubu", "Atami Onsen, Izu Kogen, Nishi-Izu, Gotemba & Shizuoka City"),
    "愛知県": ("aichi", "Aichi (Nagoya)", "chubu", "Nagoya Nishiki & Yatomi"),
    "三重県": ("mie", "Mie (Ise-Shima)", "chubu", "Ise-Shima National Park & Toba"),
    "滋賀県": ("shiga", "Shiga (Lake Biwa)", "kansai", "Lake Biwa, Takashima, Makino & Hikone"),
    "京都府": ("kyoto", "Kyoto", "kansai", "Central Kyoto, Amanohashidate & Ine"),
    "大阪府": ("osaka", "Osaka", "kansai", "Namba, Dotonbori, Tennoji, USJ Area & Fushio Onsen"),
    "兵庫県": ("hyogo", "Hyogo (Kobe, Arima & Awaji Island)", "kansai", "Arima Onsen, Kinosaki Onsen, Kobe Sannomiya, Himeji & Awaji Island"),
    "奈良県": ("nara", "Nara", "kansai", "Nara Station, Naramachi & Yamazoe"),
    "和歌山県": ("wakayama", "Wakayama (Shirahama)", "kansai", "Shirahama Onsen & Wakayama City"),
    "鳥取県": ("tottori", "Tottori", "chugoku", "Kaike Onsen & Uradome Coast"),
    "島根県": ("shimane", "Shimane", "chugoku", "Matsue Shinjiko Onsen, Izumo Taisha & Tsuwano"),
    "岡山県": ("okayama", "Okayama", "chugoku", "Yubara Onsen, Hiruzen Highlands & Okayama City"),
    "広島県": ("hiroshima", "Hiroshima", "chugoku", "Hiroshima City, Shimanami Kaido & Seto Inland Sea"),
    "山口県": ("yamaguchi", "Yamaguchi", "chugoku", "Shimonoseki Kanmon Strait, Nagato Yumoto Onsen & Hagi"),
    "徳島県": ("tokushima", "Tokushima", "shikoku", "Naruto Strait & Anan Coast"),
    "香川県": ("kagawa", "Kagawa (Shodoshima & Takamatsu)", "shikoku", "Shodoshima Island, Takamatsu, Kotohira & Mitoyo"),
    "愛媛県": ("ehime", "Ehime (Matsuyama & Dogo)", "shikoku", "Matsuyama, Higashi-Dogo Onsen & Toon"),
    "高知県": ("kochi", "Kochi", "shikoku", "Kochi City, Niyodo River & Nankoku"),
    "福岡県": ("fukuoka", "Fukuoka (Hakata, Tenjin & Itoshima)", "kyushu", "Tenjin, Hakata, Nakasu & Itoshima Coast"),
    "佐賀県": ("saga", "Saga (Takeo & Ureshino Onsen)", "kyushu", "Takeo Onsen & Ureshino Onsen"),
    "長崎県": ("nagasaki", "Nagasaki (Unzen Onsen)", "kyushu", "Nagasaki City & Unzen Onsen"),
    "熊本県": ("kumamoto", "Kumamoto (Kurokawa Onsen & Amakusa)", "kyushu", "Kurokawa Onsen, Aso & Amakusa"),
    "大分県": ("oita", "Oita (Beppu & Yufuin Onsen)", "kyushu", "Beppu Onsen, Yufuin Onsen & Hita Onsen"),
    "宮崎県": ("miyazaki", "Miyazaki", "kyushu", "Miyazaki City & Aoshima"),
    "鹿児島県": ("kagoshima", "Kagoshima (Kirishima Onsen)", "kyushu", "Kirishima Onsen & Kagoshima Tenmonkan"),
    "沖縄県": ("okinawa", "Okinawa", "okinawa", "Naha, Chatan, Motobu, Kouri Island, Miyako Island & Kume Island"),
}

POPULAR_EN_DESTINATIONS = [
    ("tokyo", "Tokyo", "In-room saunas in Toranomon, Shinjuku, Asakusa, Meguro & Azabu"),
    ("kanagawa", "Hakone & Kanagawa", "Private sauna ryokans in Sengokuhara, Gora, Kowakudani & Yugawara"),
    ("yamanashi", "Mt. Fuji & Kawaguchiko", "Private sauna villas around Lake Kawaguchiko, Yamanakako & Oshino"),
    ("shizuoka", "Atami, Izu & Gotemba", "Onsen villas and Mt. Fuji foothills with private saunas"),
    ("kyoto", "Kyoto", "Central Kyoto boutique hotels and coastal Kyoto retreats"),
    ("osaka", "Osaka", "Urban private sauna rooms in Namba, Dotonbori, Tennoji & USJ area"),
    ("hyogo", "Arima Onsen, Kobe & Awaji", "Historic hot spring ryokans and Setouchi private sauna villas"),
    ("hokkaido", "Hokkaido", "Sapporo Susukino, Jozankei Onsen, Niseko, Furano & Shiretoko"),
    ("nagano", "Karuizawa & Hakuba", "Alpine forest sauna cabins and luxury Karuizawa suites"),
    ("oita", "Beppu & Yufuin Onsen", "Kyushu hot spring sanctuaries with private sauna rooms"),
    ("fukuoka", "Fukuoka & Itoshima", "City sauna suites in Hakata/Tenjin and coastal villas"),
    ("okinawa", "Okinawa & Miyako Island", "Private pool & sauna resorts across Okinawa main island and Miyako"),
]


def clean_room_label(raw: str) -> str:
    """Strip internal Japanese editorial/verification notes before rendering on public /en/ pages."""
    s = (raw or "").strip()
    if not s:
        return ""
    s = re.sub(r"。[^。]*(?:確認中|未確認|運営発表|準備中)[^。]*$", "", s)
    s = re.sub(r"（(?:詳細は)?(?:確認中|未確認|運営発表|準備中)）", "", s)
    s = re.sub(r"[・／/]\s*(?:運営発表|確認中|未確認|準備中)", "", s)
    return s.strip()


def esc(s: Any) -> str:
    return html.escape(str(s or ""), quote=True)


def en_agoda_url(ja_url: str) -> str:
    """Convert existing verified A8 Agoda URL to English landing page while preserving a8mat."""
    if not ja_url:
        return ""
    if A8_MAT not in ja_url:
        raise ValueError(f"Unexpected Agoda A8 URL without a8mat: {ja_url}")
    return ja_url.replace("%2Fja-jp%2F", "%2F")


def extract_jp_extras(slug: str) -> tuple[str, str]:
    """Extract verified date (YYYY-MM-DD) and fallback source URL from existing JP hotel HTML."""
    jp_path = ROOT / "hotel" / f"{slug}.html"
    txt = jp_path.read_text(encoding="utf-8")
    # Verified date
    m_date = re.search(r"<th>公式確認日</th><td>(\d{4})年(\d{1,2})月(\d{1,2})日", txt)
    verified_date = f"{int(m_date.group(1)):04d}-{int(m_date.group(2)):02d}-{int(m_date.group(3)):02d}" if m_date else "2026-12-06"
    # Fallback official/source link
    m_off = re.search(r'公式サイト[^<]*<a[^>]*href="([^"]+)"', txt)
    fallback_url = m_off.group(1).strip() if m_off else ""
    return verified_date, fallback_url


def sauna_type_en(st: str) -> tuple[str, str, str]:
    """Return (short_badge, detail_label, filter_group)."""
    if st == "room":
        return ("In-Room Sauna", "Private sauna inside your guest room", "room")
    if st == "room private":
        return ("In-Room + Private", "Private in-room sauna plus bookable private sauna facility", "room")
    if st == "villa":
        return ("Private Villa Sauna", "Exclusive sauna for your entire private villa / cabin", "villa")
    if st == "villa private":
        return ("Private Villa + Bookable", "Private villa sauna plus bookable private sauna", "villa")
    return ("Bookable Private Sauna", "Private-use sauna reserved exclusively for your party", "private")


def water_en(status: str) -> tuple[str, str]:
    if status == "chiller":
        return ("Chilled Cold Plunge", "Dedicated cold plunge with chiller (verified)")
    if status == "yes":
        return ("Private Cold Plunge", "Dedicated cold plunge bath (verified)")
    if status == "alt":
        return ("Cold Water Bath", "In-room tub / cold-water bath available for cooling down")
    return ("Check Official Site", "Cold plunge details not listed on the official page — please check before booking")


def loyly_en(status: str) -> tuple[str, str]:
    if status == "yes":
        return ("Self-Löyly OK", "Self-löyly (pouring water onto hot sauna stones) verified")
    if status == "no":
        return ("Dry Sauna", "Dry sauna (no löyly water pouring)")
    return ("Check Official Site", "Löyly policy not listed on the official page — please confirm at check-in")


def outdoor_en(status: str) -> tuple[str, str]:
    if status == "yes":
        return ("Open-Air Rest", "Dedicated open-air rest space, terrace, or balcony verified")
    if status == "indoor":
        return ("Indoor Rest Area", "Indoor cool-down lounge / rest chairs verified")
    return ("Check Official Site", "Open-air rest setup not listed on the official page")


def price_en(fac: dict[str, Any], p_entry: dict[str, Any] | None) -> tuple[str, str]:
    pmin = fac.get("price_min")
    if pmin is None:
        return ("Live Rates Online", "Official rates vary by date and room plan — check live availability below")
    checked = (p_entry or {}).get("price_checked") or "2026-12-07"
    unit = (p_entry or {}).get("price_unit") or ""
    unit_en = "per room / villa" if ("1室" in unit or "1棟" in unit or "1名" in unit) else "per stay"
    short = f"From ¥{int(pmin):,}/night"
    detail = f"From ¥{int(pmin):,} per night ({unit_en} minimum verified on official source as of {checked}; taxes/seasons vary)"
    return (short, detail)


def logo_svg() -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 64 64" aria-hidden="true">'
        '<rect width="64" height="64" rx="14" fill="#0f3524"/>'
        '<g fill="none" stroke="#f3e9d2" stroke-width="3.4" stroke-linecap="round">'
        '<path d="M32 39c-3.5-5.5 3.5-8.5 1-14-1.8-4-5-5.5-4.5-10"/>'
        '<path d="M20.5 39.5c-2.8-4.5 2.8-7 1-11.5"/>'
        '<path d="M43.5 39.5c-2.8-4.5 2.8-7 1-11.5"/>'
        '</g>'
        '<g fill="#f3e9d2"><rect x="15" y="45" width="34" height="3.6" rx="1.8"/>'
        '<rect x="15" y="50.5" width="34" height="3.6" rx="1.8"/></g></svg>'
    )


def render_head(
    *,
    title: str,
    description: str,
    canonical: str,
    root_prefix: str,
    en_prefix: str,
    og_type: str = "website",
    og_image: str = f"{SITE_URL}/assets/ogp.jpg",
    ja_url: str | None = None,
    json_lds: list[dict[str, Any]] | None = None,
) -> str:
    alt_links = ""
    if ja_url:
        alt_links = (
            f'<link rel="alternate" hreflang="ja" href="{esc(ja_url)}">'
            f'<link rel="alternate" hreflang="en" href="{esc(canonical)}">'
            f'<link rel="alternate" hreflang="x-default" href="{esc(ja_url)}">'
        )
    else:
        alt_links = (
            f'<link rel="alternate" hreflang="en" href="{esc(canonical)}">'
            f'<link rel="alternate" hreflang="x-default" href="{esc(canonical)}">'
        )

    ld_tags = "".join(
        f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'
        for obj in (json_lds or [])
    )

    return (
        '<!DOCTYPE html>\n'
        '<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{esc(title)}</title>'
        f'<meta name="description" content="{esc(description)}">\n'
        f'<link rel="stylesheet" href="{root_prefix}style.css">'
        f'<link rel="stylesheet" href="{en_prefix}en.css">'
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">'
        f'<link rel="icon" href="{root_prefix}assets/favicon.svg" type="image/svg+xml">'
        f'<link rel="icon" href="{root_prefix}favicon.ico" sizes="any">'
        f'<link rel="icon" href="{root_prefix}assets/favicon-32.png" sizes="32x32" type="image/png">'
        f'<link rel="apple-touch-icon" href="{root_prefix}assets/icon-180.png">'
        '<meta name="theme-color" content="#f7f1e5">'
        f'<link rel="canonical" href="{esc(canonical)}">'
        f'{alt_links}'
        f'<meta property="og:type" content="{esc(og_type)}">'
        '<meta property="og:site_name" content="Sauna Oyado">'
        '<meta property="og:locale" content="en_US">'
        '<meta property="og:locale:alternate" content="ja_JP">'
        f'<meta property="og:title" content="{esc(title)}">'
        f'<meta property="og:description" content="{esc(description)}">'
        f'<meta property="og:image" content="{esc(og_image)}">'
        f'<meta property="og:url" content="{esc(canonical)}">'
        '<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:image" content="{esc(og_image)}">'
        f'{ld_tags}'
        '</head><body>\n'
    )


def render_header(*, en_prefix: str, ja_switch_href: str) -> str:
    return (
        f'<header class="site"><div class="bar">'
        f'<a class="logo" href="{en_prefix}index.html">{logo_svg()}'
        f'<span class="wordmark">Sauna <em>Oyado</em></span>'
        f'<span class="tagline">Japan Private Sauna Stays</span></a>\n'
        f'<nav aria-label="Main menu">'
        f'<a href="{en_prefix}index.html#finder">Find a Stay</a>'
        f'<details class="nav-areas"><summary>Areas</summary><div class="nav-areas-panel">'
        f'<a href="{en_prefix}area/tokyo.html">Tokyo</a>'
        f'<a href="{en_prefix}area/kanagawa.html">Hakone &amp; Kanagawa</a>'
        f'<a href="{en_prefix}area/yamanashi.html">Mt. Fuji &amp; Kawaguchiko</a>'
        f'<a href="{en_prefix}area/shizuoka.html">Atami &amp; Izu</a>'
        f'<a href="{en_prefix}area/kyoto.html">Kyoto</a>'
        f'<a href="{en_prefix}area/osaka.html">Osaka</a>'
        f'<a href="{en_prefix}area/hyogo.html">Arima, Kobe &amp; Awaji</a>'
        f'<a href="{en_prefix}area/hokkaido.html">Hokkaido</a>'
        f'<a href="{en_prefix}area/kyushu.html">Kyushu Onsen</a>'
        f'<a href="{en_prefix}area/okinawa.html">Okinawa</a>'
        f'<a class="all" href="{en_prefix}index.html#regions">All 47 Prefectures</a>'
        f'</div></details>'
        f'<a href="{en_prefix}guides/">Guides</a>'
        f'<a href="{en_prefix}guides/tattoo-friendly-sauna-cold-plunge-japan.html">Tattoo-Friendly</a>'
        f'<a class="lang" href="{esc(ja_switch_href)}" lang="ja" hreflang="ja">日本語</a>'
        f'</nav></div></header>\n'
    )


def render_footer(*, root_prefix: str, en_prefix: str, ja_switch_href: str, cf_token: str) -> str:
    cf_script = (
        f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
        f'data-cf-beacon=\'{{"token": "{cf_token}"}}\'></script>'
        if cf_token else ""
    )
    return (
        f'<footer class="site"><div class="foot-inner"><div class="foot-grid">'
        f'<div><a class="foot-logo" href="{en_prefix}index.html">Sauna <em>Oyado</em></a>'
        f'<p class="foot-desc">Independent Japan directory covering 266 verified stays with private in-room saunas, private villa saunas, or guests-only bookable saunas across all 47 prefectures.</p></div>'
        f'<div><h2>Popular Areas</h2><ul>'
        f'<li><a href="{en_prefix}area/tokyo.html">Tokyo</a></li>'
        f'<li><a href="{en_prefix}area/kanagawa.html">Hakone &amp; Kanagawa</a></li>'
        f'<li><a href="{en_prefix}area/yamanashi.html">Mt. Fuji &amp; Kawaguchiko</a></li>'
        f'<li><a href="{en_prefix}area/shizuoka.html">Atami &amp; Izu</a></li>'
        f'<li><a href="{en_prefix}area/kyoto.html">Kyoto</a></li>'
        f'<li><a href="{en_prefix}area/hokkaido.html">Hokkaido</a></li>'
        f'<li><a href="{en_prefix}area/kyushu.html">Kyushu Onsen</a></li>'
        f'<li><a href="{en_prefix}area/okinawa.html">Okinawa</a></li>'
        f'</ul></div>'
        f'<div><h2>Guides &amp; About</h2><ul>'
        f'<li><a href="{en_prefix}guides/">All English Guides</a></li>'
        f'<li><a href="{en_prefix}guides/tattoo-friendly-sauna-cold-plunge-japan.html">Tattoo-Friendly Sauna Guide</a></li>'
        f'<li><a href="{en_prefix}guides/hakone-mt-fuji-private-sauna-ryokans.html">Hakone &amp; Mt. Fuji Guide</a></li>'
        f'<li><a href="{esc(ja_switch_href)}" lang="ja" hreflang="ja">日本語版 (Japanese)</a></li>'
        f'<li><a href="{root_prefix}about.html">About Editorial Standards (JP)</a></li>'
        f'<li><a href="{root_prefix}disclosure.html">Advertising Policy (JP)</a></li>'
        f'</ul></div>'
        f'</div><div class="foot-bottom">'
        f'<span>© Sauna Oyado Editorial Team</span>'
        f'<span>All specifications verified from official property sources; confirm current room terms when booking.</span>'
        f'</div></div></footer>'
        f'<script src="{root_prefix}motion.js" defer></script>{cf_script}</body></html>\n'
    )


def render_stay_card(item: dict[str, Any], hotel_prefix: str, img_prefix: str) -> str:
    chips = [f'<span class="spec-chip">{esc(item["sauna_badge"])}</span>']
    if item["water_status"] == "chiller":
        chips.append('<span class="spec-chip">Chiller Cold Plunge</span>')
    elif item["water_status"] == "yes":
        chips.append('<span class="spec-chip">Cold Plunge</span>')
    if item["loyly_status"] == "yes":
        chips.append('<span class="spec-chip">Self-Löyly</span>')
    if item["outdoor_status"] == "yes":
        chips.append('<span class="spec-chip">Open-Air Rest</span>')
    if item["price_min"] is not None:
        chips.append(f'<span class="spec-chip">From ¥{int(item["price_min"]):,}</span>')

    thumb = ""
    if item["photos_en"]:
        p0 = item["photos_en"][0]
        thumb = (
            f'<div class="en-stay-card__thumb"><a href="{hotel_prefix}{esc(item["slug"])}.html">'
            f'<img src="{img_prefix}{esc(p0["src"])}" alt="{esc(p0["alt_en"])}" loading="lazy" decoding="async">'
            f'</a></div>'
        )

    photo_badge = (
        f'<span class="badge warm">Official Photos ({len(item["photos_en"])})</span>'
        if item["photos_en"] else ""
    )
    agoda_btn = (
        f'<a class="en-stay-card__btn" href="{esc(item["agoda_en_url"])}" target="_blank" rel="sponsored noopener">Check Agoda →</a>'
        if item["agoda_en_url"] else ""
    )

    return (
        f'<article class="en-stay-card">{thumb}'
        f'<div class="en-stay-card__top">'
        f'<span class="badge">{esc(item["pref_en"])}</span>{photo_badge}</div>'
        f'<h3><a href="{hotel_prefix}{esc(item["slug"])}.html">{esc(item["name_en"])}</a></h3>'
        f'<p class="en-stay-card__jp">{esc(item["subarea_en"])}</p>'
        f'<div class="spec-chips">{"".join(chips)}</div>'
        f'<div class="en-stay-card__actions">'
        f'<a class="en-stay-card__btn secondary" href="{hotel_prefix}{esc(item["slug"])}.html">View Details</a>'
        f'{agoda_btn}'
        f'</div></article>'
    )


def update_jp_hreflang(file_path: Path, ja_url: str, en_url: str, en_rel_nav: str | None = None) -> bool:
    """Idempotently add or update bidirectional hreflang tags on JP HTML pages without breaking structure."""
    if not file_path.exists():
        return False
    orig = file_path.read_text(encoding="utf-8")
    txt = orig
    # Remove any existing hreflang link tags to avoid duplicates
    txt = re.sub(r'<link\b[^>]*\bhreflang=["\'](?:ja|en|x-default)["\'][^>]*>', "", txt, flags=re.I)
    alt_block = (
        f'<link rel="alternate" hreflang="ja" href="{ja_url}">'
        f'<link rel="alternate" hreflang="en" href="{en_url}">'
        f'<link rel="alternate" hreflang="x-default" href="{ja_url}">'
    )
    m_canon = re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*>', txt, flags=re.I)
    if m_canon:
        pos = m_canon.end()
        txt = txt[:pos] + alt_block + txt[pos:]
    else:
        txt = txt.replace("</head>", alt_block + "</head>", 1)

    if en_rel_nav:
        txt = re.sub(
            r'<a\s+class="lang"\s+href="[^"]*"\s+lang="en"\s+hreflang="en">English</a>',
            f'<a class="lang" href="{en_rel_nav}" lang="en" hreflang="en">English</a>',
            txt,
            count=1,
        )

    if txt != orig:
        file_path.write_text(txt, encoding="utf-8")
        return True
    return False


def update_sitemap(en_entries: list[dict[str, Any]]) -> None:
    """Preserve all existing non-/en/ URLs in sitemap.xml and append/refresh all /en/ URLs."""
    sm_path = ROOT / "sitemap.xml"
    sm_txt = sm_path.read_text(encoding="utf-8")
    # Remove any existing /en/ <url> blocks
    sm_txt = re.sub(
        r'\n?<url><loc>https://saunaoyado\.com/en(?:/[^<]*)?</loc>.*?</url>',
        "",
        sm_txt,
        flags=re.S,
    )
    lines = []
    for ent in en_entries:
        img_xml = ""
        for ph in ent.get("images", []):
            img_xml += (
                f'<image:image><image:loc>{SITE_URL}/{esc(ph["src"])}</image:loc>'
                f'<image:title>{esc(ph["alt_en"])}</image:title></image:image>'
            )
        prio_xml = f'<priority>{ent["priority"]}</priority>' if ent.get("priority") else ""
        lines.append(
            f'<url><loc>{esc(ent["loc"])}</loc><lastmod>{ent["lastmod"]}</lastmod>{prio_xml}{img_xml}</url>'
        )
    insert_block = "\n".join(lines) + "\n"
    if "</urlset>" not in sm_txt:
        raise RuntimeError("Invalid sitemap.xml: missing </urlset>")
    sm_txt = sm_txt.replace("</urlset>", insert_block + "</urlset>", 1)
    sm_path.write_text(sm_txt, encoding="utf-8")


def main() -> None:
    facs_raw = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    prices_raw = json.loads((ROOT / "price-data.json").read_text(encoding="utf-8"))["facilities"]
    en_meta = json.loads((ROOT / "data" / "en-facilities-meta.json").read_text(encoding="utf-8"))
    cf_token = json.loads((ROOT / "analytics-config.json").read_text(encoding="utf-8")).get("cloudflare_web_analytics_token", "")

    facs = facs_raw["facilities"]
    if len(facs) != 265:
        raise RuntimeError(f"Expected exactly 265 verified facilities, found {len(facs)}")

    slugs_seen = set()
    items: list[dict[str, Any]] = []
    for f in facs:
        slug = f["slug"]
        if slug in FORBIDDEN_SLUGS:
            raise RuntimeError(f"FORBIDDEN facility detected: {slug}")
        if slug in slugs_seen:
            raise RuntimeError(f"Duplicate slug: {slug}")
        slugs_seen.add(slug)

        meta = en_meta["facilities"].get(slug)
        if not meta:
            raise RuntimeError(f"Missing English metadata for slug: {slug}")

        pref_ja = f["prefecture"]
        if pref_ja not in PREFECTURES:
            raise RuntimeError(f"Unknown prefecture: {pref_ja}")
        pref_slug, pref_en, region_slug, pref_blurb = PREFECTURES[pref_ja]
        pref_short = pref_en.split(" (")[0].strip()
        region_en = REGION_BY_SLUG[region_slug][1]

        verified_date, fallback_src = extract_jp_extras(slug)
        official_url = (f.get("official_url") or fallback_src or "").strip()
        p_entry = prices_raw.get(slug)
        sauna_badge, sauna_detail, type_group = sauna_type_en(f.get("sauna_type", "private"))
        water_badge, water_detail = water_en(f.get("water_status", "unknown"))
        loyly_badge, loyly_detail = loyly_en(f.get("loyly_status", "unknown"))
        outdoor_badge, outdoor_detail = outdoor_en(f.get("outdoor_status", "unknown"))
        price_badge, price_detail = price_en(f, p_entry)
        if meta.get("price_detail_en"):
            price_detail = meta["price_detail_en"]

        photos_en = []
        for ph in (f.get("photos") or []):
            pm = en_meta["photos"].get(ph["src"])
            if not pm:
                raise RuntimeError(f"Missing English photo metadata for {ph['src']}")
            photos_en.append({
                "src": ph["src"],
                "scene": ph["scene"],
                "scene_en": pm["scene_en"],
                "alt_en": pm["alt_en"],
                "credit_en": pm["credit_en"],
            })

        agoda_en = en_agoda_url(f.get("agoda_a8_url", "")) if f.get("has_agoda_a8") else ""

        items.append({
            "slug": slug,
            "name_en": meta["name_en"],
            "name_ja": f["name"],
            "subarea_en": meta["subarea_en"],
            "pref_ja": pref_ja,
            "pref_slug": pref_slug,
            "pref_en": pref_en,
            "pref_short": pref_short,
            "pref_blurb": pref_blurb,
            "region": region_slug,
            "region_en": region_en,
            "sauna_type": f.get("sauna_type", "private"),
            "sauna_badge": sauna_badge,
            "sauna_detail": sauna_detail,
            "type_group": type_group,
            "water_status": f.get("water_status", "unknown"),
            "water_badge": water_badge,
            "water_detail": water_detail,
            "loyly_status": f.get("loyly_status", "unknown"),
            "loyly_badge": loyly_badge,
            "loyly_detail": loyly_detail,
            "outdoor_status": f.get("outdoor_status", "unknown"),
            "outdoor_badge": outdoor_badge,
            "outdoor_detail": outdoor_detail,
            "target_room_ja": clean_room_label(f.get("target_room", "")),
            "capacity_max": f.get("capacity_max") or 0,
            "couple_fit": bool(f.get("couple_fit")),
            "sauna_pair_ok": bool(f.get("sauna_pair_ok")),
            "price_min": f.get("price_min"),
            "price_band": f.get("price_band", "unknown"),
            "price_badge": price_badge,
            "price_detail": price_detail,
            "desc_note_en": meta.get("desc_note_en", ""),
            "agoda_en_url": agoda_en,
            "official_url": official_url,
            "verified_date": verified_date,
            "photos_en": photos_en,
            "spec_score": int(f.get("spec_confirmed_score") or 0),
        })

    # Sort order for listings: official photos first, then Agoda + spec_score + cold plunge + price confirmed
    def sort_key(it: dict[str, Any]) -> tuple[Any, ...]:
        return (
            0 if it["photos_en"] else 1,
            0 if it["agoda_en_url"] else 1,
            0 if it["water_status"] in ("chiller", "yes") else 1,
            -it["spec_score"],
            it["name_en"].lower(),
        )

    items_sorted = sorted(items, key=sort_key)
    by_slug = {it["slug"]: it for it in items}
    by_region: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_pref: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for it in items_sorted:
        by_region[it["region"]].append(it)
        by_pref[it["pref_slug"]].append(it)

    # Stats
    total_count = len(items)
    cold_count = sum(1 for it in items if it["water_status"] in ("yes", "chiller"))
    loyly_count = sum(1 for it in items if it["loyly_status"] == "yes")
    open_count = sum(1 for it in items if it["outdoor_status"] == "yes")
    agoda_count = sum(1 for it in items if it["agoda_en_url"])
    photo_stays = [it for it in items_sorted if it["photos_en"]]
    photo_total = sum(len(it["photos_en"]) for it in photo_stays)

    # Ensure output dirs
    en_dir = ROOT / "en"
    en_hotel_dir = en_dir / "hotel"
    en_area_dir = en_dir / "area"
    en_guides_dir = en_dir / "guides"
    for d in (en_dir, en_hotel_dir, en_area_dir, en_guides_dir):
        d.mkdir(parents=True, exist_ok=True)

    # Clean stale hotel pages if any
    for old_f in en_hotel_dir.glob("*.html"):
        if old_f.stem not in by_slug:
            old_f.unlink()

    sitemap_entries: list[dict[str, Any]] = []

    # ------------------------------------------------------------
    # 1. Write en/facilities-en.json for interactive client finder
    # ------------------------------------------------------------
    finder_payload = {
        "generated": TODAY,
        "total": total_count,
        "facilities": [
            {
                "slug": it["slug"],
                "name_en": it["name_en"],
                "name_ja": it["name_ja"],
                "subarea_en": it["subarea_en"],
                "region": it["region"],
                "region_en": it["region_en"],
                "pref_slug": it["pref_slug"],
                "pref_en": it["pref_en"],
                "sauna_badge": it["sauna_badge"],
                "type_group": it["type_group"],
                "water": it["water_status"],
                "loyly": it["loyly_status"],
                "outdoor": it["outdoor_status"],
                "price_min": it["price_min"],
                "agoda_url": it["agoda_en_url"],
                "photo_count": len(it["photos_en"]),
                "thumb": it["photos_en"][0]["src"] if it["photos_en"] else "",
            }
            for it in items_sorted
        ],
    }
    (en_dir / "facilities-en.json").write_text(
        json.dumps(finder_payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    # ------------------------------------------------------------
    # 2. Generate 266 English property pages: en/hotel/{slug}.html
    # ------------------------------------------------------------
    for it in items:
        slug = it["slug"]
        en_url = f"{SITE_URL}/en/hotel/{slug}.html"
        ja_url = f"{SITE_URL}/hotel/{slug}.html"
        pref_page = f"../area/{it['pref_slug']}.html"
        reg_page = f"../area/{it['region']}.html"

        # Determine OGP image
        og_img = f"{SITE_URL}/{it['photos_en'][0]['src']}" if it["photos_en"] else f"{SITE_URL}/assets/ogp.jpg"
        for ph in it["photos_en"]:
            if ph["scene"] == "sauna":
                og_img = f"{SITE_URL}/{ph['src']}"
                break

        # Title & Meta description
        feature_bits = [it["sauna_badge"]]
        if it["water_status"] in ("chiller", "yes"):
            feature_bits.append("Cold Plunge")
        if it["loyly_status"] == "yes":
            feature_bits.append("Self-Löyly")
        if it["outdoor_status"] == "yes":
            feature_bits.append("Open-Air Rest")
        feat_str = ", ".join(feature_bits)
        title = f"{it['name_en']} ({it['pref_short']}) — Tattoo-Friendly {it['sauna_badge']} | Sauna Oyado"
        desc = (
            f"{it['name_en']} in {it['subarea_en']}, Japan: verified {feat_str}. "
            f"100% tattoo-friendly private sauna stay. {it['price_badge']}."
            + (f" {it['desc_note_en']}" if it.get("desc_note_en") else "")
        )

        # LodgingBusiness JSON-LD
        amenities = [
            {"@type": "LocationFeatureSpecification", "name": "Private Sauna", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Tattoo-Friendly Private Use", "value": True},
        ]
        if it["water_status"] in ("chiller", "yes"):
            amenities.append({"@type": "LocationFeatureSpecification", "name": "Private Cold Plunge", "value": True})
        if it["loyly_status"] == "yes":
            amenities.append({"@type": "LocationFeatureSpecification", "name": "Self-Löyly", "value": True})
        if it["outdoor_status"] == "yes":
            amenities.append({"@type": "LocationFeatureSpecification", "name": "Open-Air Rest Area", "value": True})

        lodging_ld: dict[str, Any] = {
            "@context": "https://schema.org",
            "@type": "LodgingBusiness",
            "name": it["name_en"],
            "alternateName": it["name_ja"],
            "url": en_url,
            "inLanguage": "en",
            "description": desc,
            "address": {
                "@type": "PostalAddress",
                "addressCountry": "JP",
                "addressRegion": it["pref_short"],
                "addressLocality": it["subarea_en"],
            },
            "amenityFeature": amenities,
        }
        if it["photos_en"]:
            lodging_ld["image"] = [f"{SITE_URL}/{ph['src']}" for ph in it["photos_en"]]
        if it["price_min"] is not None:
            lodging_ld["priceRange"] = f"From JPY {int(it['price_min']):,}/night"
        if it["official_url"]:
            lodging_ld["sameAs"] = [it["official_url"]]

        crumb_items = [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/en/"},
            {"@type": "ListItem", "position": 2, "name": it["region_en"], "item": f"{SITE_URL}/en/area/{it['region']}.html"},
        ]
        if it["pref_slug"] != it["region"]:
            crumb_items.append(
                {"@type": "ListItem", "position": 3, "name": it["pref_en"], "item": f"{SITE_URL}/en/area/{it['pref_slug']}.html"}
            )
            crumb_items.append({"@type": "ListItem", "position": 4, "name": it["name_en"], "item": en_url})
        else:
            crumb_items.append({"@type": "ListItem", "position": 3, "name": it["name_en"], "item": en_url})

        crumb_ld = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": crumb_items,
        }

        # Spec 6 panel
        cap_badge = (
            f"Up to {it['capacity_max']} guests (2-person sauna verified)"
            if it["sauna_pair_ok"] and it["capacity_max"]
            else (f"Up to {it['capacity_max']} guests" if it["capacity_max"] else "Couples / Private group")
        )
        spec6_html = (
            '<section class="hotel-spec6-panel" aria-label="Private sauna quick specs">'
            '<div class="hotel-spec6-grid">'
            f'<div class="hs6-badge"><span class="hs6-badge__head"><span class="hs6-badge__k">Sauna Type</span></span><strong class="hs6-badge__v">{esc(it["sauna_badge"])}</strong></div>'
            f'<div class="hs6-badge"><span class="hs6-badge__head"><span class="hs6-badge__k">Cold Plunge</span></span><strong class="hs6-badge__v">{esc(it["water_badge"])}</strong></div>'
            f'<div class="hs6-badge"><span class="hs6-badge__head"><span class="hs6-badge__k">Self-Löyly</span></span><strong class="hs6-badge__v">{esc(it["loyly_badge"])}</strong></div>'
            f'<div class="hs6-badge"><span class="hs6-badge__head"><span class="hs6-badge__k">Open-Air Rest</span></span><strong class="hs6-badge__v">{esc(it["outdoor_badge"])}</strong></div>'
            f'<div class="hs6-badge"><span class="hs6-badge__head"><span class="hs6-badge__k">Capacity</span></span><strong class="hs6-badge__v">{esc(cap_badge)}</strong></div>'
            f'<div class="hs6-badge"><span class="hs6-badge__head"><span class="hs6-badge__k">Official Rate</span></span><strong class="hs6-badge__v">{esc(it["price_badge"])}</strong></div>'
            '</div></section>'
        )

        # Official Photo Gallery (only for the 10 permitted facilities / 30 WebP photos)
        gallery_html = ""
        if it["photos_en"]:
            figs = []
            for idx, ph in enumerate(it["photos_en"]):
                loading_attr = 'fetchpriority="high"' if idx == 0 else 'loading="lazy" decoding="async"'
                figs.append(
                    f'<figure class="photo-gallery__item photo-gallery__item--permission" data-scene="{esc(ph["scene"])}">'
                    f'<div class="photo-gallery__media">'
                    f'<img class="photo-gallery__img" src="../../{esc(ph["src"])}" alt="{esc(ph["alt_en"])}" width="876" height="480" {loading_attr}>'
                    f'</div>'
                    f'<figcaption class="photo-gallery__caption">'
                    f'<span class="photo-gallery__scene">{esc(ph["scene_en"])}</span>'
                    f'<span class="photo-gallery__credit">Photo courtesy of {esc(ph["credit_en"])}</span>'
                    f'</figcaption></figure>'
                )
            gallery_html = (
                f'<section class="photo-gallery photo-gallery--count-{len(figs)}" aria-label="Official property photos">'
                f'<div class="photo-gallery__grid">{"".join(figs)}</div></section>'
            )

        # Highlights / Summary (strictly factual from verified fields)
        bullets = [
            f'<li><strong>Private, tattoo-friendly setup:</strong> {esc(it["sauna_detail"])}. Because the sauna belongs exclusively to your room or private booking, you can enjoy heat sessions freely regardless of tattoos and together with your partner or friends.</li>',
            f'<li><strong>Cold plunge &amp; cooling:</strong> {esc(it["water_detail"])}.</li>',
            f'<li><strong>Löyly &amp; open-air rest:</strong> {esc(it["loyly_detail"])}. {esc(it["outdoor_detail"])}.</li>',
        ]
        if it["target_room_ja"]:
            bullets.append(
                f'<li><strong>Target room / villa to select:</strong> <code>{esc(it["target_room_ja"])}</code> (keep this Japanese room name handy when selecting your room plan on booking sites).</li>'
            )

        # CTA Box (Agoda A8 4.0% if available, else Official Source)
        if it["agoda_en_url"]:
            top_pr_meta = '<p class="meta">Disclosure: This page contains affiliate links (PR). Bookings via Agoda may earn us a commission at no extra cost to you.</p>'
            room_confirm_html = (
                f'<div class="room-confirm"><p><strong>Target Room / Plan to Book:</strong> {esc(it["target_room_ja"])}</p>'
                f'<p>Booking links open the property overview page. Be sure to select the private sauna room or villa listed above.</p></div>'
                if it["target_room_ja"] else ""
            )
            official_row = (
                f'<li><a href="{esc(it["official_url"])}" target="_blank" rel="noopener"><span class="rs-name">Official Website / Source</span><span class="rs-act">View official details ↗</span></a></li>'
                if it["official_url"] else ""
            )
            cta_html = (
                '<section class="hotel-cta-b2" id="reserve" aria-label="Check rates and availability">'
                f'{room_confirm_html}'
                '<div class="cta-slot"><p class="cta-title">Check Rates &amp; Availability</p>'
                '<ul class="reserve-list">'
                f'<li><a href="{esc(it["agoda_en_url"])}" target="_blank" rel="sponsored noopener"><span class="rs-name">Agoda</span><span class="rs-act">Check Rates &amp; Availability on Agoda →</span></a></li>'
                f'{official_row}'
                '</ul>'
                '<p class="en-browser-tip"><strong>Booking Tip:</strong> Please complete your reservation in your web browser (rather than switching to the mobile app) to ensure consistent total-price display and partner referral tracking.</p>'
                '<p class="en-disclosure-note">Affiliate Disclosure (PR): The Agoda button above is an affiliate link. Live rates and taxes vary by travel date and occupancy.</p>'
                '</div></section>'
            )
        else:
            top_pr_meta = ""
            off_btn = (
                f'<ul class="reserve-list"><li><a href="{esc(it["official_url"])}" target="_blank" rel="noopener"><span class="rs-name">Official Website / Source</span><span class="rs-act">Check official rates &amp; availability ↗</span></a></li></ul>'
                if it["official_url"]
                else '<p>Please search the property name above directly to confirm live availability and rates.</p>'
            )
            cta_html = (
                '<section class="hotel-cta-b2" id="reserve" aria-label="Official property information">'
                '<div class="cta-slot"><p class="cta-title">Official Property Source</p>'
                f'{off_btn}'
                '<p class="en-disclosure-note">Verify room name, sauna hours, and current rates directly on the official page before booking.</p>'
                '</div></section>'
            )

        # Nearby stays in same prefecture / region
        same_pref = [x for x in by_pref[it["pref_slug"]] if x["slug"] != slug][:6]
        if len(same_pref) < 4:
            extra = [x for x in by_region[it["region"]] if x["slug"] != slug and x not in same_pref][: (6 - len(same_pref))]
            same_pref.extend(extra)
        nearby_li = "".join(
            f'<li><a href="{esc(x["slug"])}.html">{esc(x["name_en"])}</a> ({esc(x["subarea_en"])})</li>'
            for x in same_pref
        )

        # Breadcrumb nav
        if it["pref_slug"] != it["region"]:
            crumb_nav = (
                f'<nav class="crumb"><a href="../index.html">Home</a><span class="sep">›</span>'
                f'<a href="{reg_page}">{esc(it["region_en"])}</a><span class="sep">›</span>'
                f'<a href="{pref_page}">{esc(it["pref_en"])}</a><span class="sep">›</span>'
                f'<span class="current">{esc(it["name_en"])}</span></nav>'
            )
        else:
            crumb_nav = (
                f'<nav class="crumb"><a href="../index.html">Home</a><span class="sep">›</span>'
                f'<a href="{reg_page}">{esc(it["region_en"])}</a><span class="sep">›</span>'
                f'<span class="current">{esc(it["name_en"])}</span></nav>'
            )

        official_spec_cell = (
            f'<a href="{esc(it["official_url"])}" target="_blank" rel="noopener">{esc(it["official_url"])} ↗</a>'
            if it["official_url"] else "Verified via official Japanese booking listing"
        )

        body = (
            render_head(
                title=title,
                description=desc,
                canonical=en_url,
                root_prefix="../../",
                en_prefix="../",
                og_type="article",
                og_image=og_img,
                ja_url=ja_url,
                json_lds=[lodging_ld, crumb_ld],
            )
            + render_header(en_prefix="../", ja_switch_href=f"../../hotel/{slug}.html")
            + '<main>\n'
            + crumb_nav + "\n"
            + f'<h1>{esc(it["name_en"])}</h1>\n'
            + f'<p class="en-jp-subname">{esc(it["subarea_en"])}, Japan · Japanese name: <span lang="ja">{esc(it["name_ja"])}</span></p>\n'
            + top_pr_meta + "\n"
            + '<div class="en-tattoo-banner">'
            + '<p class="en-tattoo-banner__title"><span class="badge">100% Tattoo-Friendly Private Sauna</span> '
            + f'<span>{esc(it["sauna_badge"])}</span></p>'
            + '<p>Enjoy your private sauna without public-bath tattoo restrictions or gender separation. If this property also operates a shared public bath, separate public-bath rules may apply.</p>'
            + '</div>\n'
            + spec6_html + "\n"
            + gallery_html + "\n"
            + '<section class="hotel-scene-b2"><h2>Key Sauna Highlights</h2>'
            + f'<ul class="check">{"".join(bullets)}</ul></section>\n'
            + '<h2>Verified Specifications</h2>\n'
            + '<table class="spec">'
            + f'<tr><th>Property Name (JP)</th><td lang="ja">{esc(it["name_ja"])}</td></tr>'
            + f'<tr><th>Location</th><td>{esc(it["subarea_en"])}, Japan</td></tr>'
            + f'<tr><th>Sauna Setup</th><td>{esc(it["sauna_detail"])}</td></tr>'
            + f'<tr><th>Cold Plunge</th><td>{esc(it["water_detail"])}</td></tr>'
            + f'<tr><th>Self-Löyly / Aufguss</th><td>{esc(it["loyly_detail"])}</td></tr>'
            + f'<tr><th>Open-Air Rest</th><td>{esc(it["outdoor_detail"])}</td></tr>'
            + (f'<tr><th>Target Room (JP)</th><td lang="ja">{esc(it["target_room_ja"])}</td></tr>' if it["target_room_ja"] else "")
            + f'<tr><th>Verified Official Rate</th><td>{esc(it["price_detail"])}</td></tr>'
            + f'<tr><th>Official Source</th><td>{official_spec_cell}</td></tr>'
            + f'<tr><th>Last Verified</th><td>{esc(it["verified_date"])} (Official Japanese source check)</td></tr>'
            + '</table>\n'
            + cta_html + "\n"
            + f'<h2>More Private Sauna Stays in {esc(it["pref_en"])} &amp; Nearby</h2>'
            + f'<ul>{nearby_li}</ul>\n'
            + '<h2>Explore Further</h2><ul>'
            + f'<li><a href="{pref_page}">All Private Sauna Stays in {esc(it["pref_en"])}</a></li>'
            + f'<li><a href="{reg_page}">All Private Sauna Stays in {esc(it["region_en"])}</a></li>'
            + '<li><a href="../guides/tattoo-friendly-sauna-cold-plunge-japan.html">Complete Guide: 100% Tattoo-Friendly Private Sauna &amp; Cold Plunge Stays in Japan</a></li>'
            + f'<li><a href="../../hotel/{slug}.html" lang="ja" hreflang="ja">Read the full Japanese property page (日本語ページを見る)</a></li>'
            + '</ul>\n</main>\n'
            + render_footer(root_prefix="../../", en_prefix="../", ja_switch_href=f"../../hotel/{slug}.html", cf_token=cf_token)
        )
        (en_hotel_dir / f"{slug}.html").write_text(body, encoding="utf-8")

        sitemap_entries.append({
            "loc": en_url,
            "lastmod": TODAY,
            "priority": "0.8" if (it["photos_en"] or it["agoda_en_url"]) else "0.7",
            "images": it["photos_en"],
        })

        # Sync bidirectional hreflang onto JP hotel page
        update_jp_hreflang(
            ROOT / "hotel" / f"{slug}.html",
            ja_url=ja_url,
            en_url=en_url,
            en_rel_nav=f"../en/hotel/{slug}.html",
        )

    # ------------------------------------------------------------
    # 3. Generate Area pages: 9 regions + 45 prefectures = 54 pages
    # ------------------------------------------------------------
    area_targets: list[dict[str, Any]] = []
    for reg_slug, reg_en, reg_ja, reg_blurb in REGIONS:
        area_targets.append({
            "slug": reg_slug,
            "name_en": reg_en,
            "blurb": reg_blurb,
            "region_slug": reg_slug,
            "region_en": reg_en,
            "is_region": True,
            "ja_url": f"{SITE_URL}/area/{reg_slug}.html",
            "ja_rel": f"../../area/{reg_slug}.html",
            "ja_file": ROOT / "area" / f"{reg_slug}.html",
            "items": by_region[reg_slug],
        })
    for pref_ja, (pref_slug, pref_en, reg_slug, pref_blurb) in PREFECTURES.items():
        if pref_slug in ("hokkaido", "okinawa"):
            continue  # Already covered by region pages with same slug
        area_targets.append({
            "slug": pref_slug,
            "name_en": pref_en,
            "blurb": pref_blurb,
            "region_slug": reg_slug,
            "region_en": REGION_BY_SLUG[reg_slug][1],
            "is_region": False,
            "ja_url": f"{SITE_URL}/area/{reg_slug}/{pref_slug}.html",
            "ja_rel": f"../../area/{reg_slug}/{pref_slug}.html",
            "ja_file": ROOT / "area" / reg_slug / f"{pref_slug}.html",
            "items": by_pref[pref_slug],
        })

    for at in area_targets:
        a_slug = at["slug"]
        a_items = at["items"]
        en_url = f"{SITE_URL}/en/area/{a_slug}.html"
        ja_url = at["ja_url"]
        a_cold = sum(1 for x in a_items if x["water_status"] in ("yes", "chiller"))
        a_loyly = sum(1 for x in a_items if x["loyly_status"] == "yes")
        a_open = sum(1 for x in a_items if x["outdoor_status"] == "yes")
        a_agoda = sum(1 for x in a_items if x["agoda_en_url"])

        title = f"Private Sauna Hotels & Onsen Ryokans in {at['name_en']} ({len(a_items)} Stays) | Sauna Oyado"
        desc = (
            f"Browse {len(a_items)} verified tattoo-friendly private sauna hotels, villas, and ryokans in {at['name_en']}, Japan "
            f"({at['blurb']}). {a_cold} with cold plunge, {a_loyly} with self-löyly."
        )

        item_list_ld = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"Private Sauna Stays in {at['name_en']}",
            "numberOfItems": len(a_items),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": x["name_en"],
                    "url": f"{SITE_URL}/en/hotel/{x['slug']}.html",
                }
                for idx, x in enumerate(a_items)
            ],
        }
        crumb_els = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/en/"}]
        if not at["is_region"]:
            crumb_els.append({"@type": "ListItem", "position": 2, "name": at["region_en"], "item": f"{SITE_URL}/en/area/{at['region_slug']}.html"})
            crumb_els.append({"@type": "ListItem", "position": 3, "name": at["name_en"], "item": en_url})
            crumb_nav = (
                f'<nav class="crumb"><a href="../index.html">Home</a><span class="sep">›</span>'
                f'<a href="{at["region_slug"]}.html">{esc(at["region_en"])}</a><span class="sep">›</span>'
                f'<span class="current">{esc(at["name_en"])}</span></nav>'
            )
        else:
            crumb_els.append({"@type": "ListItem", "position": 2, "name": at["name_en"], "item": en_url})
            crumb_nav = (
                f'<nav class="crumb"><a href="../index.html">Home</a><span class="sep">›</span>'
                f'<span class="current">{esc(at["name_en"])}</span></nav>'
            )

        # Sub-prefecture pills if region page
        sub_pills = ""
        if at["is_region"] and a_slug not in ("hokkaido", "okinawa"):
            reg_prefs = [
                (ps, pe, len(by_pref[ps]))
                for _, (ps, pe, rs, _) in PREFECTURES.items()
                if rs == a_slug and by_pref[ps]
            ]
            reg_prefs.sort(key=lambda x: -x[2])
            pills = "".join(
                f'<a class="chip" href="{ps}.html">{esc(pe)} ({cnt})</a>'
                for ps, pe, cnt in reg_prefs
            )
            sub_pills = f'<div class="filter-bar"><span class="filter-label">Prefectures:</span>{pills}</div>'

        pr_line = (
            '<p class="meta">Affiliate Disclosure (PR): Agoda booking links on this page are affiliate links. Please complete reservations in your web browser for consistent partner tracking.</p>'
            if a_agoda > 0 else ""
        )

        cards_html = "".join(render_stay_card(x, "../hotel/", "../../") for x in a_items)

        other_regions = "".join(
            f'<a class="chip" href="{r[0]}.html">{esc(r[1])} ({len(by_region[r[0]])})</a>'
            for r in REGIONS if r[0] != at["region_slug"]
        )

        # Area -> Related English Guides internal links (including Winter 2026-27 guides)
        area_guide_map: dict[str, list[tuple[str, str]]] = {
            "hokkaido": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("japan-ski-trip-private-sauna-chalets-hokkaido-nagano", "Japan Ski Trip Stays with Private Sauna: Niseko, Rusutsu & Hakuba"),
                ("tattoo-friendly-sauna-cold-plunge-japan", "100% Tattoo-Friendly Private Sauna & Cold Plunge Stays in Japan"),
            ],
            "nagano": [
                ("japan-ski-trip-private-sauna-chalets-hokkaido-nagano", "Japan Ski Trip Stays with Private Sauna: Niseko, Rusutsu & Hakuba"),
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("luxury-onsen-ryokans-private-sauna-japan", "Luxury Onsen Ryokans & Villas in Japan with Private Sauna & Open-Air Bath"),
            ],
            "gunma": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("japan-ski-trip-private-sauna-chalets-hokkaido-nagano", "Japan Ski Trip Stays with Private Sauna: Niseko, Rusutsu & Hakuba"),
            ],
            "niigata": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("japan-ski-trip-private-sauna-chalets-hokkaido-nagano", "Japan Ski Trip Stays with Private Sauna: Niseko, Rusutsu & Hakuba"),
            ],
            "yamagata": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("tattoo-friendly-sauna-cold-plunge-japan", "100% Tattoo-Friendly Private Sauna & Cold Plunge Stays in Japan"),
            ],
            "kanagawa": [
                ("tattoo-friendly-private-sauna-onsen-near-tokyo", "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)"),
                ("hakone-mt-fuji-private-sauna-ryokans", "Best Tattoo-Friendly Private Sauna Ryokans in Hakone & Near Mt. Fuji"),
                ("luxury-onsen-ryokans-private-sauna-japan", "Luxury Onsen Ryokans & Villas in Japan with Private Sauna & Open-Air Bath"),
            ],
            "yamanashi": [
                ("tattoo-friendly-private-sauna-onsen-near-tokyo", "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)"),
                ("hakone-mt-fuji-private-sauna-ryokans", "Best Tattoo-Friendly Private Sauna Ryokans in Hakone & Near Mt. Fuji"),
            ],
            "shizuoka": [
                ("tattoo-friendly-private-sauna-onsen-near-tokyo", "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)"),
                ("hakone-mt-fuji-private-sauna-ryokans", "Best Tattoo-Friendly Private Sauna Ryokans in Hakone & Near Mt. Fuji"),
            ],
            "hyogo": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("kyoto-osaka-kansai-private-sauna-stays", "Best Private Sauna Hotels & Ryokans in Kyoto, Osaka, Arima Onsen & Kansai"),
            ],
            "tokyo": [
                ("tokyo-private-in-room-sauna-hotels", "Tokyo Hotels with Private In-Room Sauna & Cold Plunge"),
                ("tattoo-friendly-private-sauna-onsen-near-tokyo", "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)"),
            ],
            "kyoto": [
                ("kyoto-osaka-kansai-private-sauna-stays", "Best Private Sauna Hotels & Ryokans in Kyoto, Osaka, Arima Onsen & Kansai"),
            ],
            "osaka": [
                ("kyoto-osaka-kansai-private-sauna-stays", "Best Private Sauna Hotels & Ryokans in Kyoto, Osaka, Arima Onsen & Kansai"),
            ],
            "kanto": [
                ("tattoo-friendly-private-sauna-onsen-near-tokyo", "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)"),
                ("tokyo-private-in-room-sauna-hotels", "Tokyo Hotels with Private In-Room Sauna & Cold Plunge"),
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
            ],
            "chubu": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
                ("japan-ski-trip-private-sauna-chalets-hokkaido-nagano", "Japan Ski Trip Stays with Private Sauna: Niseko, Rusutsu & Hakuba"),
                ("tattoo-friendly-private-sauna-onsen-near-tokyo", "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)"),
            ],
            "tohoku": [
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
            ],
            "kansai": [
                ("kyoto-osaka-kansai-private-sauna-stays", "Best Private Sauna Hotels & Ryokans in Kyoto, Osaka, Arima Onsen & Kansai"),
                ("winter-snow-private-sauna-ryokans-japan", "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)"),
            ],
        }
        rel_guides = area_guide_map.get(a_slug, [])
        rel_guides_html = ""
        if rel_guides:
            rg_li = "".join(
                f'<li><a href="../guides/{gs}.html">{esc(gt)}</a></li>'
                for gs, gt in rel_guides
            )
            rel_guides_html = f'<h2>Related Comparison Guides</h2><ul>{rg_li}<li><a href="../guides/index.html">Browse all Japan private sauna guides</a></li></ul>\n'

        page_html = (
            render_head(
                title=title,
                description=desc,
                canonical=en_url,
                root_prefix="../../",
                en_prefix="../",
                ja_url=ja_url,
                json_lds=[item_list_ld, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumb_els}],
            )
            + render_header(en_prefix="../", ja_switch_href=at["ja_rel"])
            + '<main>\n'
            + crumb_nav + "\n"
            + f'<h1>Private Sauna Stays in {esc(at["name_en"])}</h1>\n'
            + f'<p class="lead">{len(a_items)} verified tattoo-friendly private sauna hotels, villas, and ryokans across {esc(at["blurb"])}.</p>\n'
            + f'<div class="en-trust-strip">'
            + f'<div class="en-trust-card"><strong>{len(a_items)} Verified Stays</strong><span>In-room, private villa, or guests-only bookable saunas</span></div>'
            + f'<div class="en-trust-card"><strong>{a_cold} with Cold Plunge</strong><span>Verified private cold-water baths &amp; chillers</span></div>'
            + f'<div class="en-trust-card"><strong>{a_loyly} with Self-Löyly</strong><span>Pour water onto hot stones at your own pace</span></div>'
            + f'<div class="en-trust-card"><strong>{a_open} with Open-Air Rest</strong><span>Private terraces, balconies, or garden decks</span></div>'
            + '</div>\n'
            + pr_line + "\n"
            + sub_pills + "\n"
            + f'<section class="en-stay-grid" aria-label="Property listings in {esc(at["name_en"])}">{cards_html}</section>\n'
            + rel_guides_html
            + '<h2>Explore Other Regions of Japan</h2>'
            + f'<div class="filter-bar">{other_regions}</div>\n'
            + '</main>\n'
            + render_footer(root_prefix="../../", en_prefix="../", ja_switch_href=at["ja_rel"], cf_token=cf_token)
        )
        (en_area_dir / f"{a_slug}.html").write_text(page_html, encoding="utf-8")

        sitemap_entries.append({
            "loc": en_url,
            "lastmod": TODAY,
            "priority": "0.8" if at["is_region"] or a_slug in ("tokyo", "kanagawa", "yamanashi", "shizuoka", "kyoto", "osaka", "hyogo", "nagano", "oita", "fukuoka") else "0.7",
        })

        # Sync bidirectional hreflang onto JP area page
        en_rel_for_jp = f"../en/area/{a_slug}.html" if at["is_region"] else f"../../en/area/{a_slug}.html"
        update_jp_hreflang(at["ja_file"], ja_url=ja_url, en_url=en_url, en_rel_nav=en_rel_for_jp)

    # ------------------------------------------------------------
    # 4. Generate 8 High-CV English Comparison Guides (3 Winter Seasonal + 5 Core) + guides/index.html
    # ------------------------------------------------------------
    def pick_items(slugs: list[str]) -> list[dict[str, Any]]:
        out = []
        for s in slugs:
            if s not in by_slug:
                raise RuntimeError(f"Unknown slug in English guide: {s}")
            out.append(by_slug[s])
        return out

    def render_cards_grid(slugs: list[str]) -> str:
        return '<section class="en-stay-grid">' + "".join(
            render_stay_card(by_slug[s], "../hotel/", "../../") for s in slugs
        ) + '</section>\n'

    # Guide 1 (Winter 2026): Tattoo-Friendly Private Sauna & Onsen Near Tokyo (12 stays)
    g1_hakone = ["hakone-fuga", "kitanokaze-saryo", "sengokuhara-cocon", "rakuten-terrace-hakone-kowakudani", "rakuten-villa-hakone-gora"]
    g1_fuji = ["awaumi-kawaguchiko", "tsumugi-kawaguchiko", "rakuten-stay-villa-kawaguchiko-mori", "grandome-oshino", "edit-seven-gotemba"]
    g1_atami = ["hakuunsou-yugawara", "ishinoya-atami"]
    g1_all = g1_hakone + g1_fuji + g1_atami

    g1_compare_rows = [
        ("hakone-fuga", "Hakone Sengokuhara", "~95 min from Shinjuku (Romancecar + bus)", "Private open-air onsen bath", "Check Official Site", "From ¥71,280/night"),
        ("kitanokaze-saryo", "Hakone Sengokuhara", "~95 min from Shinjuku", "Private open-air onsen + sky terrace", "Private Cold Plunge", "From ¥125,000/night"),
        ("sengokuhara-cocon", "Hakone Sengokuhara", "~95 min from Shinjuku", "Private open-air onsen (all 5 suites)", "Private Cold Plunge", "From ¥72,000/night"),
        ("rakuten-terrace-hakone-kowakudani", "Hakone Kowakudani", "~100 min from Shinjuku", "Private onsen bath + terrace", "Private Cold Plunge", "From ¥46,000/night"),
        ("rakuten-villa-hakone-gora", "Hakone Gora", "~105 min from Shinjuku", "Private natural onsen (B02–B06)", "Private Cold Plunge", "Live Rates Online"),
        ("awaumi-kawaguchiko", "Lake Kawaguchiko", "~115 min from Shinjuku (Fuji Excursion)", "Private natural onsen bath (all 16 villas)", "Private Cold Plunge", "From ¥42,000/night"),
        ("tsumugi-kawaguchiko", "Lake Kawaguchiko", "~120 min from Shinjuku", "Private natural onsen (all 5 villas)", "Check Official Site", "Live Rates Online"),
        ("rakuten-stay-villa-kawaguchiko-mori", "Lake Kawaguchiko", "~115 min from Shinjuku", "Private bath + in-room sauna", "Check Official Site", "Live Rates Online"),
        ("grandome-oshino", "Mt. Fuji Oshino", "~120 min from Shinjuku", "Private natural onsen + wood-fired sauna", "Private Cold Plunge", "From ¥107,250/night"),
        ("edit-seven-gotemba", "Fuji Gotemba", "~95 min from Shinjuku (highway bus)", "Private suite bath + Mt. Fuji access", "Chilled Cold Plunge", "Live Rates Online"),
        ("hakuunsou-yugawara", "Yugawara Onsen", "~75 min from Tokyo (JR + taxi)", "Private river-view open-air onsen", "Private Cold Plunge", "From ¥61,600/night"),
        ("ishinoya-atami", "Atami Onsen", "~55 min from Tokyo (Kodama Shinkansen)", "Private ocean-view onsen suite", "Private Cold Plunge", "From ¥26,400/night"),
    ]
    g1_table_rows = "".join(
        f'<tr><td><a href="../hotel/{s}.html">{esc(by_slug[s]["name_en"])}</a></td>'
        f'<td>{esc(area)}</td><td>{esc(time_s)}</td><td>{esc(onsen)}</td><td>{esc(cold)}</td><td>{esc(tier)}</td></tr>'
        for s, area, time_s, onsen, cold, tier in g1_compare_rows
    )
    g1_body_html = (
        '<h2>Why In-Room Sauna + Private Onsen Solves Japan\'s Tattoo Rules</h2>\n'
        '<div class="en-guide-prose">'
        '<p>Many classic Japanese hot spring towns around Hakone, Kawaguchiko, and Atami still enforce strict no-tattoo policies in shared public baths (<em>daiyokujo</em>) and separate men and women. Booking a guest room or standalone villa that includes <strong>both a private in-room sauna and your own private bath or natural onsen</strong> eliminates every restriction at once.</p>'
        '<p>Unlike our broader <a href="hakone-mt-fuji-private-sauna-ryokans.html">26-stay Hakone &amp; Mt. Fuji regional catalog</a>, this curated winter shortlist focuses exclusively on <strong>12 verified properties reachable within 45 to 120 minutes from central Tokyo or Shinjuku</strong>, pairing crisp winter open-air rest with private thermal soaking and 100% Agoda online booking availability.</p>'
        '</div>\n'
        '<h2>Quick Comparison Table: Travel Time from Tokyo, Onsen Type, Cold Plunge &amp; Nightly Tier</h2>\n'
        '<div class="en-compare-wrap"><table class="en-compare-table">'
        '<thead><tr><th>Property</th><th>Area</th><th>From Tokyo / Shinjuku</th><th>Private Bath / Onsen</th><th>Cold Plunge</th><th>Verified Tier</th></tr></thead>'
        f'<tbody>{g1_table_rows}</tbody></table></div>\n'
        '<h2>Hakone: Traditional Onsen Ryokans &amp; Forest Villas (90 min from Shinjuku)</h2>\n'
        '<p class="section-lead">Take the Odakyu Romancecar from Shinjuku to Hakone-Yumoto or the Tokaido Shinkansen to Odawara. All five stays below sit in the highland onsen districts of Sengokuhara, Kowakudani, and Gora.</p>\n'
        + render_cards_grid(g1_hakone)
        + '<h2>Lake Kawaguchiko &amp; Mt. Fuji Views: Winter Crisp-Air Sauna Villas</h2>\n'
        '<p class="section-lead">December through February delivers the clearest Mt. Fuji visibility of the year. Step out of a private Finnish or wood-fired sauna into sub-zero mountain air around Kawaguchiko, Oshino, and Gotemba.</p>\n'
        + render_cards_grid(g1_fuji)
        + '<h2>Atami &amp; Yugawara: 45-Min Shinkansen Coastal Onsen Retreats</h2>\n'
        '<p class="section-lead">For the shortest rail hop from Tokyo Station, Atami and neighboring Yugawara pair mild coastal winters with private natural hot springs and verified cold plunges.</p>\n'
        + render_cards_grid(g1_atami)
        + '<h2>Booking Tips for Winter 2026–2027 (Browser Booking Note &amp; Peak Dates)</h2>\n'
        '<div class="en-guide-prose"><ul>'
        '<li><strong>Select the exact Japanese room name:</strong> Several ryokans (such as Hakone Fuga, Hakuunsou, and ISHINOYA Atami) only include private saunas in specific suites. Check the Japanese room name listed on each Sauna Oyado property page before finalizing checkout.</li>'
        '<li><strong>Peak winter dates sell out 60–90 days ahead:</strong> New Year (Dec 29–Jan 4), Lunar New Year, and Saturday nights in January–February fill first for 1-to-5-room luxury ryokans.</li>'
        '<li><strong>Web browser booking tip:</strong> Please book via your web browser (not the Agoda mobile app) to preserve full room-name visibility, total-price comparison, and partner tracking.</li>'
        '<li><strong>Explore full regional pages:</strong> Browse all stays in <a href="../area/kanagawa.html">Kanagawa (Hakone &amp; Yugawara)</a>, <a href="../area/yamanashi.html">Yamanashi (Mt. Fuji &amp; Kawaguchiko)</a>, and <a href="../area/shizuoka.html">Shizuoka (Atami, Izu &amp; Gotemba)</a>.</li>'
        '</ul></div>\n'
    )

    # Guide 2 (Winter 2026-27): Best Winter Snow Private Sauna & Onsen Ryokans in Japan (18 stays)
    g2_hokkaido = ["club-jozankei", "suizan-tei-jozankei", "kuriya-suizan", "suigan-honkan", "classe-hotel-otaru", "yumoto-noboribetsu", "kitakobushi-shiretoko", "hokkaido-hotel"]
    g2_nagano_gunma = ["glamday-yamanofumoto", "essence-karuizawa", "earthboat-ueda-onsen", "rakuten-villa-kusatsu", "kusatsu-now"]
    g2_niigata_yamagata = ["kahou-tsukioka", "satoyama-jujo-sen", "koyo-kaminoyama", "echo-yonezawa"]
    g2_kinosaki = ["mikiya-kinosaki"]
    g2_all = g2_hokkaido + g2_nagano_gunma + g2_niigata_yamagata + g2_kinosaki

    g2_body_html = (
        '<h2>What Makes Japanese Winter "Yukimi" Sauna &amp; Onsen Unique</h2>\n'
        '<div class="en-guide-prose">'
        '<p>In Japan, soaking in a steaming outdoor hot spring while snow falls around you is called <strong>yukimi-buro</strong> (snow-viewing bath). Pairing yukimi-buro with a private in-room sauna creates an unforgettable winter contrast ritual: deep Finnish heat, crisp sub-zero snow-air cool-downs on your private balcony or terrace, and immediate warm-up in mineral-rich natural hot spring water—all 100% tattoo-friendly.</p>'
        '</div>\n'
        '<div class="en-compare-wrap"><table class="en-compare-table">'
        '<thead><tr><th>Snow Region</th><th>Best Yukimi Snow Window</th><th>Gateway Access</th><th>Verified Stays in Guide</th></tr></thead>'
        '<tbody>'
        '<tr><td><a href="../area/hokkaido.html">Hokkaido (Jozankei, Otaru, Noboribetsu, Shiretoko, Obihiro)</a></td><td>Mid-Dec – Late Mar</td><td>New Chitose Airport (CTS) / Sapporo</td><td>8 stays</td></tr>'
        '<tr><td><a href="../area/nagano.html">Nagano</a> &amp; <a href="../area/gunma.html">Gunma (Kusatsu / Karuizawa / Ueda)</a></td><td>Late Dec – Mid-Mar</td><td>Hokuriku Shinkansen / JR Kusatsu Express</td><td>5 stays</td></tr>'
        '<tr><td><a href="../area/niigata.html">Niigata</a> &amp; <a href="../area/yamagata.html">Yamagata (Snow Country)</a></td><td>Late Dec – Late Mar</td><td>Joetsu / Yamagata Shinkansen (2–2.5h from Tokyo)</td><td>4 stays</td></tr>'
        '<tr><td><a href="../area/hyogo.html">Hyogo (Kinosaki Onsen)</a></td><td>Jan – Feb</td><td>JR Limited Express from Kyoto / Osaka (~2.5h)</td><td>1 stay (steam sauna suite)</td></tr>'
        '</tbody></table></div>\n'
        '<h2>Hokkaido Snow Onsen Sanctuaries (Jozankei, Otaru, Noboribetsu, Shiretoko, Obihiro)</h2>\n'
        '<p class="section-lead">Hokkaido leads Japan in winter snow reliability. Jozankei Onsen sits just 50–60 minutes from central Sapporo, while Noboribetsu, Otaru, Obihiro, and UNESCO-listed Shiretoko deliver dramatic winter landscapes.</p>\n'
        + render_cards_grid(g2_hokkaido)
        + '<h2>Nagano &amp; Gunma Alpine Retreats (Karuizawa, Ueda, Kusatsu, Minakami)</h2>\n'
        '<p class="section-lead">High-elevation hot spring resorts at 1,000m–1,200m deliver dry alpine snow and easy rail connections from Tokyo. Kusatsu Onsen is renowned for some of Japan\'s most potent natural acidic spring water.</p>\n'
        + render_cards_grid(g2_nagano_gunma)
        + '<h2>Snow Country Classics: Niigata &amp; Yamagata (Tsukioka, Tokamachi, Kaminoyama, Yonezawa)</h2>\n'
        '<p class="section-lead">Japan\'s famous <em>Yukiguni</em> (Snow Country) along the Sea of Japan side piles meters of powder snow onto traditional ryokan roofs and century-old wooden kominka houses.</p>\n'
        + render_cards_grid(g2_niigata_yamagata)
        + '<h2>Western Japan Snow Onsen Gem: Kinosaki Onsen (Mikiya)</h2>\n'
        '<p class="section-lead">For travelers based in Kyoto or Osaka, historic Kinosaki Onsen offers rare snowy winters in Kansai. Note that Mikiya\'s Special Room 22 features an in-room <strong>steam sauna</strong> (not a dry Finnish sauna) alongside its storied ryokan architecture. See also our <a href="kyoto-osaka-kansai-private-sauna-stays.html">Kyoto, Osaka &amp; Kansai Private Sauna Guide</a>.</p>\n'
        + render_cards_grid(g2_kinosaki)
        + '<h2>Winter Packing &amp; Rail Pass Access Guide (JR East / Hokkaido / Shinkansen)</h2>\n'
        '<div class="en-guide-prose"><ul>'
        '<li><strong>Rail access without winter driving:</strong> Jozankei (direct bus from Sapporo), Kusatsu (JR Limited Express + bus), Tsukioka/Tokamachi (Joetsu Shinkansen), Kaminoyama/Yonezawa (Yamagata Shinkansen), and Kinosaki Onsen (JR Kinosaki Express from Kyoto) are all reachable without renting a snow-tire car.</li>'
        '<li><strong>Planning a ski-focused multi-night stay?</strong> Pair this ryokan guide with our dedicated <a href="japan-ski-trip-private-sauna-chalets-hokkaido-nagano.html">Japan Ski Trip Private Sauna Chalets &amp; Cabins Guide (Niseko, Rusutsu, Furano, Hakuba &amp; Myoko)</a>.</li>'
        '<li><strong>Booking note:</strong> Please book via web browser (not the Agoda app) to preserve full room-type comparison and partner tracking.</li>'
        '</ul></div>\n'
    )

    # Guide 3 (Winter 2026-27): Japan Ski Trip Stays with Private Sauna (12 stays, 100% Agoda)
    g3_hokkaido = ["niseko-northern-annupuri", "sanu-niseko-1st", "erusa-rusutsu", "rusutsu-resort-wellness", "rakuten-stay-villa-furano", "dansetsu-sapporo"]
    g3_nagano = ["earthboat-hakuba", "sui-hakuba", "earthboat-kurohime", "hotel-soboku"]
    g3_gunma = ["earthboat-minakami-hodaigi", "earthboat-minakami-fujiwara"]
    g3_all = g3_hokkaido + g3_nagano + g3_gunma

    g3_matrix_rows = [
        ("niseko-northern-annupuri", "Niseko Annupuri (Ski-in area)", "In-room sauna (new Dec 2025)", "Up to 2", "Private Cold Plunge + Winter Air"),
        ("sanu-niseko-1st", "Niseko Grand Hirafu / Annupuri area", "Private cabin sauna (all units)", "Up to 6", "Snow-deck open-air rest"),
        ("erusa-rusutsu", "Rusutsu Resort", "Private villa sauna (HARVIA stove)", "Up to 6", "Private winter terrace"),
        ("rusutsu-resort-wellness", "Rusutsu Resort (Hotel)", "In-room barrel sauna (HARVIA stove)", "Up to 2", "Private Cold Plunge"),
        ("rakuten-stay-villa-furano", "Furano Ski Resort", "Private villa sauna (up to 100°C)", "Up to 10", "Cold Plunge (Type A) + snow deck"),
        ("dansetsu-sapporo", "Sapporo (Teine / Kokusai day-trip base)", "In-room Finnish sauna", "Up to 4", "Chilled Cold Plunge"),
        ("earthboat-hakuba", "Hakuba Valley", "Wood-fired Finnish sauna (self-löyly)", "Up to 3", "Private Cold Plunge + snow deck"),
        ("sui-hakuba", "Hakuba Valley (Lake Aoki)", "Private lakeside villa sauna (löyly)", "Up to 4", "Lakeside winter open-air rest"),
        ("earthboat-kurohime", "Kurohime Kogen / Myoko corridor", "Wood-fired Finnish sauna", "Up to 6", "Private Cold Plunge + snow deck"),
        ("hotel-soboku", "Myoko Kogen (Akakura / Suginohara)", "Private villa sauna (all 9 villas)", "Up to 5", "Private Cold Plunge + self-löyly"),
        ("earthboat-minakami-hodaigi", "Minakami Hodaigi Ski Resort (slopeside)", "Wood-fired Finnish sauna", "Up to 3", "Private Cold Plunge + slopeside snow"),
        ("earthboat-minakami-fujiwara", "Minakami Fujiwara Ski Resort (mid-slope)", "Wood-fired Finnish sauna", "Up to 3", "Private Cold Plunge + slopeside snow"),
    ]
    g3_table_html = "".join(
        f'<tr><td><a href="../hotel/{s}.html">{esc(by_slug[s]["name_en"])}</a></td>'
        f'<td>{esc(resort)}</td><td>{esc(stove)}</td><td>{esc(cap)}</td><td>{esc(plunge)}</td></tr>'
        for s, resort, stove, cap, plunge in g3_matrix_rows
    )
    g3_body_html = (
        '<h2>Why Private Sauna Is the Ultimate Japan Powder-Ski Recovery</h2>\n'
        '<div class="en-guide-prose">'
        '<p>After six hours skiing deep Japow in Niseko, Rusutsu, Furano, Hakuba, or Myoko, nothing recovers tired legs faster than stepping straight into your own private Finnish or wood-fired sauna—without waiting in line at a crowded resort bathhouse or worrying about public-bath tattoo rules. Every property below is <strong>100% verified from official Japanese sources and currently bookable online via Agoda</strong>, making 3-to-7-night group ski stays easy to compare and reserve.</p>'
        '</div>\n'
        '<h2>Hokkaido Powder Belt: Niseko, Rusutsu, Furano &amp; Sapporo Base</h2>\n'
        '<p class="section-lead">From ski-adjacent Niseko Annupuri suites and 6-to-10-guest Furano &amp; Rusutsu villas to a chiller-equipped Sapporo base for Teine and Sapporo Kokusai powder days. See all <a href="../area/hokkaido.html">Hokkaido private sauna stays</a>.</p>\n'
        + render_cards_grid(g3_hokkaido)
        + '<h2>Nagano &amp; Myoko Alps: Hakuba, Kurohime, Togakushi &amp; Myoko Kogen</h2>\n'
        '<p class="section-lead">Combine Japan\'s legendary Northern Alps ski terrain with lakeside villas and wood-fired sauna cabins across <a href="../area/nagano.html">Nagano</a> and <a href="../area/niigata.html">Niigata (Myoko)</a>.</p>\n'
        + render_cards_grid(g3_nagano)
        + '<h2>Gunma Backcountry &amp; Tokyo Weekend Ski: Minakami</h2>\n'
        '<p class="section-lead">Just ~75 minutes from Tokyo via the Joetsu Shinkansen to Jomo-Kogen Station, <a href="../area/gunma.html">Gunma\'s Minakami valley</a> puts wood-fired Earthboat sauna cabins directly on the Hodaigi and Fujiwara ski slopes.</p>\n'
        + render_cards_grid(g3_gunma)
        + '<h2>Comparison Matrix: Nearest Ski Resort, Sauna Stove Type, Group Capacity &amp; Snow Plunge</h2>\n'
        '<div class="en-compare-wrap"><table class="en-compare-table">'
        '<thead><tr><th>Property</th><th>Nearest Ski Area</th><th>Sauna Stove / Format</th><th>Max Guests</th><th>Cold Plunge &amp; Snow Recovery</th></tr></thead>'
        f'<tbody>{g3_table_html}</tbody></table></div>\n'
        '<div class="en-guide-callout"><strong>Combining Ski Days with a Traditional Snow Onsen Ryokan?</strong> Pair your chalet stay with 1–2 nights from our <a href="winter-snow-private-sauna-ryokans-japan.html">Best Winter Snow Private Sauna &amp; Onsen Ryokans in Japan (18 Stays)</a>. Please book via web browser (not the Agoda app) to preserve price comparison tracking.</div>\n'
    )

    guides_def = [
        {
            "slug": "tattoo-friendly-private-sauna-onsen-near-tokyo",
            "seasonal": True,
            "kicker": "Winter 2026–27 Near Tokyo",
            "title": "Tattoo-Friendly Private Sauna & Onsen Ryokans Near Tokyo (2026)",
            "meta_desc": "Compare 12 verified ryokans & villas within 2 hours of Tokyo (Hakone, Mt. Fuji, Kawaguchiko, Atami, Yugawara) featuring BOTH private in-room sauna and private onsen bath—100% tattoo-friendly.",
            "lead": "Escape Tokyo in 45 to 120 minutes for a 100% tattoo-friendly winter retreat combining a private in-room sauna with your own private bath or natural hot spring across Hakone, Lake Kawaguchiko, Mt. Fuji Oshino, Gotemba, Atami, and Yugawara.",
            "items": pick_items(g1_all),
            "custom_body_html": g1_body_html,
            "faqs": [
                ("Are all 12 stays within 2 hours of Tokyo by public transit?",
                 "Yes. Atami and Yugawara are 45–75 minutes from Tokyo Station via Shinkansen or JR Tokaido Line; Hakone is ~90–105 minutes from Shinjuku via Odakyu Romancecar; and Lake Kawaguchiko / Gotemba are roughly 95–120 minutes via Fuji Excursion train or direct highway bus."),
                ("Do all rooms at these ryokans include a private sauna?",
                 "Some villa resorts (such as Sengokuhara Cocon, AWAUMI Kawaguchiko, and Tsumugi Kawaguchiko) equip every unit, whereas larger ryokans only include private saunas in designated suites. Always match the exact Japanese room name shown on our property pages when booking."),
            ],
        },
        {
            "slug": "winter-snow-private-sauna-ryokans-japan",
            "seasonal": True,
            "kicker": "Winter 2026–27 Yukimi Guide",
            "title": "Best Winter Snow Private Sauna & Onsen Ryokans in Japan (2026–27)",
            "meta_desc": "Experience snow-view outdoor baths (yukimi-buro) and private in-room saunas in Hokkaido, Nagano, Kusatsu, Niigata, Yamagata & Kinosaki. 18 verified tattoo-friendly winter stays.",
            "lead": "Step from your own private Finnish or steam sauna straight into snowy mountain air and steaming mineral hot springs. We verified 18 tattoo-friendly winter ryokans and cabins across Hokkaido, Nagano, Kusatsu, Niigata, Yamagata, and Kinosaki Onsen.",
            "items": pick_items(g2_all),
            "custom_body_html": g2_body_html,
            "faqs": [
                ("When is the best month for snow-view (yukimi) private onsen and sauna in Japan?",
                 "January and February offer the highest snow reliability across all four regions (Hokkaido, Nagano/Kusatsu, Niigata/Yamagata, and Kinosaki). Hokkaido and northern alpine valleys often maintain deep snow from mid-December through late March."),
                ("Can tattooed travelers enjoy these snow ryokans without restrictions?",
                 "Yes. Every stay listed includes a private sauna inside your room, villa, or exclusive suite so public-bath tattoo rules do not interfere with your sauna session. Check individual property rules only if you also plan to visit shared main baths."),
            ],
        },
        {
            "slug": "japan-ski-trip-private-sauna-chalets-hokkaido-nagano",
            "seasonal": True,
            "kicker": "Winter 2026–27 Ski Recovery",
            "title": "Japan Ski Trip Stays with Private Sauna: Niseko, Rusutsu & Hakuba",
            "meta_desc": "Après-ski recovery with your own wood-fired or Finnish sauna. Compare 12 verified private sauna chalets, cabins & ski hotels in Niseko, Rusutsu, Furano, Hakuba, Myoko & Minakami.",
            "lead": "Designed for multi-night powder trips in Hokkaido, the Nagano Alps, Myoko Kogen, and Minakami. All 12 chalets, wood-fired sauna cabins, and ski-base hotels below are officially verified and bookable online via Agoda for seamless 3-to-7-night ski stays.",
            "items": pick_items(g3_all),
            "custom_body_html": g3_body_html,
            "faqs": [
                ("Which Japan ski stays have wood-fired private saunas with snow plunge?",
                 "Earthboat Hakuba, Earthboat Village Kurohime, Earthboat Minakami Hodaigi, and Earthboat Minakami Fujiwara all feature private wood-fired Finnish saunas with self-löyly and dedicated cold plunge / snow-deck cooling."),
                ("Which chalets fit larger ski groups of 4 to 10 guests?",
                 "Rakuten STAY VILLA Furano sleeps up to 10 guests, SANU 2nd Home Niseko 1st, Erusa Rusutsu, and Earthboat Kurohime accommodate up to 6, and HOTEL SOBOKU (Myoko) sleeps up to 5 per villa."),
            ],
        },
        {
            "slug": "hakone-mt-fuji-private-sauna-ryokans",
            "kicker": "Regional Comparison Guide",
            "title": "Best Tattoo-Friendly Private Sauna Ryokans in Hakone & Near Mt. Fuji",
            "meta_desc": "Compare verified private sauna ryokans and villas in Hakone, Lake Kawaguchiko, Gotemba, Atami, and Izu. 100% tattoo-friendly in-room saunas, cold plunges, and Agoda booking links.",
            "lead": "Hakone, Lake Kawaguchiko, Gotemba, and Atami/Izu are Japan's premier hot spring escapes within 1 to 2 hours of Tokyo. Because every stay below features a private sauna inside your guest room or villa, travelers with tattoos and couples can enjoy authentic Japanese sauna-and-onsen rituals with zero public-bath restrictions.",
            "top_callout_html": '<div class="en-guide-callout"><strong>Looking for a curated winter shortlist?</strong> Compare our top 12 stays within 2 hours of Tokyo featuring BOTH private sauna and private onsen in <a href="tattoo-friendly-private-sauna-onsen-near-tokyo.html">Tattoo-Friendly Private Sauna &amp; Onsen Ryokans Near Tokyo (2026)</a>.</div>',
            "items": [
                it for it in items_sorted
                if it["pref_slug"] in ("kanagawa", "yamanashi", "shizuoka")
            ],
            "faqs": [
                ("Are private sauna ryokans in Hakone and Mt. Fuji tattoo-friendly?",
                 "Yes. When the sauna and bath belong exclusively to your room or private villa, Japanese public-bath tattoo rules do not apply. Always check separate rules only if you plan to enter a shared main bath."),
                ("How far are Hakone and Kawaguchiko from Tokyo?",
                 "Hakone and Atami are roughly 45 to 90 minutes from central Tokyo by Shinkansen or Odakyu Romancecar. Lake Kawaguchiko is about 2 hours by highway bus or limited express train from Shinjuku."),
            ],
        },
        {
            "slug": "tokyo-private-in-room-sauna-hotels",
            "kicker": "City Sauna Guide",
            "title": "Tokyo Hotels with Private In-Room Sauna & Cold Plunge",
            "meta_desc": "All 12 verified Tokyo hotels and stays with private in-room saunas or private sauna suites across Toranomon, Shinjuku, Asakusa, Meguro, Azabu, Ikebukuro, and Okutama.",
            "lead": "Skip crowded city bathhouses and public-bath tattoo bans. These verified Tokyo hotels let you step directly from a private Finnish sauna into your own cold plunge and bed — in Toranomon, Shinjuku, Asakusa, Azabu, Meguro, Ikebukuro, and nature-rich Okutama.",
            "top_callout_html": '<div class="en-guide-callout"><strong>Adding a 1-night hot spring trip from Tokyo?</strong> See our <a href="tattoo-friendly-private-sauna-onsen-near-tokyo.html">12 Tattoo-Friendly Private Sauna &amp; Onsen Ryokans Near Tokyo (45–120 min)</a> or head north for snow in our <a href="winter-snow-private-sauna-ryokans-japan.html">Winter Snow Ryokans Guide</a>.</div>',
            "items": by_pref["tokyo"],
            "faqs": [
                ("Can couples use private in-room saunas together in Tokyo?",
                 "Yes. Unlike gender-separated Japanese sento and public hotel saunas, in-room and private-suite saunas let couples enjoy heat, löyly, and cool-down sessions together on their own schedule."),
                ("Do I need to select a specific room type when booking on Agoda?",
                 "Yes. Most city hotels only equip selected suites or dedicated sauna rooms with private saunas. Each Sauna Oyado property page lists the exact Japanese room name to choose at checkout."),
            ],
        },
        {
            "slug": "luxury-onsen-ryokans-private-sauna-japan",
            "kicker": "Luxury & Official Photo Picks",
            "title": "Luxury Onsen Ryokans & Villas in Japan with Private Sauna & Open-Air Bath",
            "meta_desc": "Handpicked luxury Japanese onsen ryokans and private sauna villas featuring verified official photos, dedicated cold plunges, self-löyly, and open-air baths across Japan.",
            "lead": "Combining historic Japanese hot spring hospitality with modern Nordic sauna engineering, these luxury ryokans and private villas offer verified official photo galleries, dedicated cold plunges, open-air rest decks, and transparent rate benchmarks.",
            "top_callout_html": '<div class="en-guide-callout"><strong>Visiting in winter (Dec–Mar)?</strong> Explore our seasonal <a href="winter-snow-private-sauna-ryokans-japan.html">Best Winter Snow Private Sauna &amp; Onsen Ryokans in Japan (18 Stays)</a> and <a href="japan-ski-trip-private-sauna-chalets-hokkaido-nagano.html">Ski Trip Private Sauna Chalets</a>.</div>',
            "items": [
                it for it in items_sorted
                if it["photos_en"] or (it["price_min"] is not None and int(it["price_min"]) >= 50000 and it["water_status"] in ("yes", "chiller"))
            ][:24],
            "faqs": [
                ("Are the photos shown on these pages official property photographs?",
                 "Yes. Every photograph displayed on Sauna Oyado is published with direct written permission from the property and carries an explicit 'Photo courtesy of' credit."),
                ("What is the typical nightly budget for a luxury private-sauna ryokan in Japan?",
                 "Verified luxury onsen ryokans and entire-villa sauna stays generally start from JPY 50,000 to JPY 160,000+ per room or villa per night, often including multi-course kaiseki dinner and breakfast."),
            ],
        },
        {
            "slug": "tattoo-friendly-sauna-cold-plunge-japan",
            "kicker": "International Traveler Essential",
            "title": "100% Tattoo-Friendly Private Sauna & Cold Plunge Stays in Japan",
            "meta_desc": "Complete guide to enjoying authentic Japanese sauna, chiller cold plunge, and self-löyly with tattoos. Compare verified private sauna + cold plunge stays across Japan.",
            "lead": "Public onsen and traditional Japanese bathhouses frequently prohibit visible tattoos and separate guests by gender. Booking a stay with a private in-room sauna and dedicated cold plunge eliminates both barriers completely — giving you 24-hour control over temperature, self-löyly, and open-air rest.",
            "top_callout_html": '<div class="en-guide-callout"><strong>Planning a quick Tokyo escape or winter snow trip?</strong> Compare <a href="tattoo-friendly-private-sauna-onsen-near-tokyo.html">12 Tattoo-Friendly Sauna &amp; Onsen Ryokans Near Tokyo</a> or <a href="winter-snow-private-sauna-ryokans-japan.html">18 Winter Snow Onsen Ryokans Across Japan</a>.</div>',
            "items": [
                it for it in items_sorted
                if it["water_status"] == "chiller" or (it["water_status"] == "yes" and it["loyly_status"] == "yes" and it["outdoor_status"] == "yes")
            ][:36],
            "faqs": [
                ("Why is a private in-room sauna the safest choice for tattooed travelers in Japan?",
                 "Even in towns that are gradually relaxing public onsen rules, individual ryokans still enforce strict tattoo bans in shared baths. A private in-room or private-villa sauna guarantees 100% access with zero awkwardness at check-in."),
                ("What does 'chiller cold plunge' mean in Japan?",
                 "A chiller-equipped cold plunge actively cools the water to crisp temperatures (often 10°C–16°C) year-round, rather than relying on tap water temperature."),
            ],
        },
        {
            "slug": "kyoto-osaka-kansai-private-sauna-stays",
            "kicker": "Kansai Region Guide",
            "title": "Best Private Sauna Hotels & Ryokans in Kyoto, Osaka, Arima Onsen & Kansai",
            "meta_desc": "Compare verified private sauna hotels, historic ryokans, and Setouchi villas across Kyoto, Osaka, Kobe Sannomiya, Arima Onsen, Kinosaki, Awaji Island, Nara, and Lake Biwa.",
            "lead": "Kansai blends Japan's cultural capitals (Kyoto and Nara) with vibrant Osaka urban suites, legendary Arima and Kinosaki hot springs, and island sauna villas on Awaji Island and Lake Biwa. Here are the top verified private sauna stays across the region.",
            "top_callout_html": '<div class="en-guide-callout"><strong>Chasing snow from Kyoto or Osaka?</strong> Kinosaki Onsen\'s Mikiya is featured alongside Hokkaido, Nagano, and Niigata in our <a href="winter-snow-private-sauna-ryokans-japan.html">Best Winter Snow Private Sauna &amp; Onsen Ryokans in Japan (2026–27)</a>.</div>',
            "items": by_region["kansai"][:30],
            "faqs": [
                ("Which Kansai destination is best for combining sightseeing with a private sauna?",
                 "Stay in central Kyoto or Osaka (Namba / Dotonbori / Tennoji) for city sightseeing, or add 1–2 nights in Arima Onsen, Kinosaki Onsen, Lake Biwa, or Awaji Island for resort-style private sauna villas."),
            ],
        },
    ]

    for g in guides_def:
        g_slug = g["slug"]
        g_items = g["items"]
        en_url = f"{SITE_URL}/en/guides/{g_slug}.html"
        g_agoda = sum(1 for x in g_items if x["agoda_en_url"])
        g_og = f"{SITE_URL}/{g_items[0]['photos_en'][0]['src']}" if (g_items and g_items[0]["photos_en"]) else f"{SITE_URL}/assets/ogp.jpg"

        article_ld = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": g["title"],
            "description": g["meta_desc"],
            "inLanguage": "en",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "author": {"@type": "Organization", "name": "Sauna Oyado Editorial Team"},
            "publisher": {"@type": "Organization", "name": "Sauna Oyado", "url": f"{SITE_URL}/en/"},
            "mainEntityOfPage": en_url,
            "image": g_og,
        }
        item_list_ld = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": g["title"],
            "numberOfItems": len(g_items),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": x["name_en"],
                    "url": f"{SITE_URL}/en/hotel/{x['slug']}.html",
                }
                for idx, x in enumerate(g_items)
            ],
        }
        crumb_ld = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/en/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{SITE_URL}/en/guides/"},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": en_url},
            ],
        }

        if g.get("custom_body_html"):
            main_sections_html = g["custom_body_html"]
        else:
            cards_html = "".join(render_stay_card(x, "../hotel/", "../../") for x in g_items)
            main_sections_html = (
                (g.get("top_callout_html", "") + "\n" if g.get("top_callout_html") else "")
                + f'<h2>Verified Stays ({len(g_items)} Properties)</h2>'
                + f'<section class="en-stay-grid">{cards_html}</section>\n'
            )

        faq_html = "".join(
            f'<div class="en-faq-item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>'
            for q, a in g["faqs"]
        )
        pr_html = (
            '<p class="en-browser-tip"><strong>Affiliate Disclosure (PR) &amp; Booking Tip:</strong> Agoda links below are affiliate links. For reliable pricing and partner tracking, please complete your reservation in your web browser (not the Agoda mobile app).</p>'
            if g_agoda > 0 else ""
        )
        other_guides = "".join(
            f'<li><a href="{og["slug"]}.html">{esc(og["title"])}</a></li>'
            for og in guides_def if og["slug"] != g_slug
        )

        g_html = (
            render_head(
                title=f"{g['title']} | Sauna Oyado",
                description=g["meta_desc"],
                canonical=en_url,
                root_prefix="../../",
                en_prefix="../",
                og_type="article",
                og_image=g_og,
                json_lds=[article_ld, item_list_ld, crumb_ld],
            )
            + render_header(en_prefix="../", ja_switch_href="../../articles/")
            + '<main>\n'
            + '<nav class="crumb"><a href="../index.html">Home</a><span class="sep">›</span>'
            + '<a href="index.html">Guides</a><span class="sep">›</span>'
            + f'<span class="current">{esc(g["title"])}</span></nav>\n'
            + '<section class="en-guide-hero">'
            + f'<p class="kicker">{esc(g["kicker"])}</p>'
            + f'<h1>{esc(g["title"])}</h1>'
            + f'<p class="lead">{esc(g["lead"])}</p>'
            + f'<div class="en-guide-meta"><span>{len(g_items)} verified stays compared</span><span>Updated {TODAY}</span><span>100% official-source verified</span></div>'
            + '</section>\n'
            + pr_html + "\n"
            + main_sections_html
            + '<h2>Frequently Asked Questions</h2>'
            + f'<div class="en-faq-list">{faq_html}</div>\n'
            + '<h2>More Japan Private Sauna Guides</h2>'
            + f'<ul>{other_guides}<li><a href="../index.html#finder">Search all {total_count} verified private sauna stays in Japan</a></li></ul>\n'
            + '</main>\n'
            + render_footer(root_prefix="../../", en_prefix="../", ja_switch_href="../../articles/", cf_token=cf_token)
        )
        (en_guides_dir / f"{g_slug}.html").write_text(g_html, encoding="utf-8")
        sitemap_entries.append({"loc": en_url, "lastmod": TODAY, "priority": "0.9" if g.get("seasonal") else "0.8"})

    # Guides index page: en/guides/index.html
    winter_guides = [g for g in guides_def if g.get("seasonal")]
    core_guides = [g for g in guides_def if not g.get("seasonal")]
    winter_banner_cards_guides = "".join(
        f'<article class="en-winter-card">'
        f'<div class="card-top"><span class="badge">{esc(g["kicker"])}</span><span class="spec-chip">{len(g["items"])} stays</span></div>'
        f'<h3><a href="{g["slug"]}.html">{esc(g["title"])}</a></h3>'
        f'<p>{esc(g["meta_desc"])}</p>'
        f'<a class="card-more" href="{g["slug"]}.html">Read winter guide</a>'
        f'</article>'
        for g in winter_guides
    )
    guide_cards = "".join(
        f'<article class="card">'
        f'<div class="card-top"><span class="badge">{esc(g["kicker"])}</span><span class="spec-chip">{len(g["items"])} stays</span></div>'
        f'<h3><a href="{g["slug"]}.html">{esc(g["title"])}</a></h3>'
        f'<p>{esc(g["meta_desc"])}</p>'
        f'<a class="card-more" href="{g["slug"]}.html">Read comparison guide</a>'
        f'</article>'
        for g in core_guides
    )
    guides_index_url = f"{SITE_URL}/en/guides/"
    guides_index_html = (
        render_head(
            title="Japan Private Sauna & Onsen Ryokan Guides (Tattoo-Friendly) | Sauna Oyado",
            description="Curated English comparison guides to Japan's best winter snow ryokans, ski-trip sauna chalets, Tokyo & Mt. Fuji onsen retreats, and tattoo-friendly cold plunge villas.",
            canonical=guides_index_url,
            root_prefix="../../",
            en_prefix="../",
            json_lds=[{
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "Japan Private Sauna & Onsen Ryokan Guides",
                "url": guides_index_url,
                "inLanguage": "en",
            }],
        )
        + render_header(en_prefix="../", ja_switch_href="../../articles/")
        + '<main>\n'
        + '<nav class="crumb"><a href="../index.html">Home</a><span class="sep">›</span><span class="current">Guides</span></nav>\n'
        + '<h1>Japan Private Sauna &amp; Onsen Ryokan Guides</h1>\n'
        + '<p class="lead">Destination and seasonal comparison guides built strictly from our verified 266-property Japan private sauna dataset.</p>\n'
        + '<section class="en-winter-banner" aria-label="Seasonal Winter 2026-27 Guides">'
        + '<p class="kicker">SEASONAL WINTER 2026–27 SPECIALS</p>'
        + '<h2>Winter Snow Onsen, Ski Chalets &amp; Tokyo Weekend Guides</h2>'
        + '<p>Our newest winter comparison guides for international travelers: snow-viewing (yukimi) ryokans, Niseko &amp; Hakuba ski chalets, and 100% tattoo-friendly onsen + sauna escapes within 2 hours of Tokyo.</p>'
        + f'<div class="en-winter-grid">{winter_banner_cards_guides}</div>'
        + '</section>\n'
        + '<h2>Year-Round Regional &amp; Feature Guides</h2>\n'
        + f'<div class="grid">{guide_cards}</div>\n'
        + '</main>\n'
        + render_footer(root_prefix="../../", en_prefix="../", ja_switch_href="../../articles/", cf_token=cf_token)
    )
    (en_guides_dir / "index.html").write_text(guides_index_html, encoding="utf-8")
    sitemap_entries.append({"loc": guides_index_url, "lastmod": TODAY, "priority": "0.8"})

    # ------------------------------------------------------------
    # 5. Generate English Home Page: en/index.html
    # ------------------------------------------------------------
    en_home_url = f"{SITE_URL}/en/"
    ja_home_url = f"{SITE_URL}/"

    # Official photo showcase (10 permitted properties / 30 WebP photos)
    showcase_cards = []
    for it in photo_stays:
        p0 = next((p for p in it["photos_en"] if p["scene"] == "sauna"), it["photos_en"][0])
        chips = [f'<span class="spec-chip">{esc(it["sauna_badge"])}</span>']
        if it["water_status"] in ("yes", "chiller"):
            chips.append('<span class="spec-chip">Cold Plunge</span>')
        if it["loyly_status"] == "yes":
            chips.append('<span class="spec-chip">Self-Löyly</span>')
        if it["outdoor_status"] == "yes":
            chips.append('<span class="spec-chip">Open-Air Rest</span>')
        showcase_cards.append(
            f'<article class="en-photo-card">'
            f'<div class="en-photo-card__media"><a href="hotel/{esc(it["slug"])}.html">'
            f'<img src="../{esc(p0["src"])}" alt="{esc(p0["alt_en"])}" loading="lazy" decoding="async">'
            f'</a><span class="en-photo-card__badge">{len(it["photos_en"])} Official Photos</span></div>'
            f'<div class="en-photo-card__body">'
            f'<span class="en-photo-card__loc">{esc(it["pref_en"])} · {esc(it["subarea_en"])}</span>'
            f'<h3><a href="hotel/{esc(it["slug"])}.html">{esc(it["name_en"])}</a></h3>'
            f'<div class="spec-chips">{"".join(chips)}</div>'
            f'<span class="en-photo-card__credit">Photo courtesy of {esc(p0["credit_en"])}</span>'
            f'</div></article>'
        )

    popular_dest_cards = "".join(
        f'<article class="card">'
        f'<div class="card-top"><span class="badge">{len(by_pref[slug] if slug in by_pref else by_region[slug])} stays</span></div>'
        f'<h3><a href="area/{slug}.html">{esc(label)}</a></h3>'
        f'<p>{esc(desc)}</p>'
        f'<a class="card-more" href="area/{slug}.html">Explore {esc(label)}</a>'
        f'</article>'
        for slug, label, desc in POPULAR_EN_DESTINATIONS
    )

    # All 9 regions + 47 prefectures directory block
    region_groups_html = []
    for reg_slug, reg_en, _, reg_blurb in REGIONS:
        r_count = len(by_region[reg_slug])
        if reg_slug in ("hokkaido", "okinawa"):
            pills_html = f'<a class="chip" href="area/{reg_slug}.html">{esc(reg_en)} ({r_count} stays)</a>'
        else:
            p_list = [
                (ps, pe, len(by_pref[ps]))
                for _, (ps, pe, rs, _) in PREFECTURES.items()
                if rs == reg_slug and by_pref[ps]
            ]
            p_list.sort(key=lambda x: -x[2])
            pills_html = "".join(
                f'<a class="chip" href="area/{ps}.html">{esc(pe)} ({cnt})</a>'
                for ps, pe, cnt in p_list
            )
        region_groups_html.append(
            f'<div class="en-pref-group">'
            f'<h3><a href="area/{reg_slug}.html">{esc(reg_en)}</a><span class="badge">{r_count} stays</span></h3>'
            f'<p class="meta">{esc(reg_blurb)}</p>'
            f'<div class="en-pref-pills">{pills_html}</div>'
            f'</div>'
        )

    home_winter_cards = "".join(
        f'<article class="en-winter-card">'
        f'<div class="card-top"><span class="badge">{esc(g["kicker"])}</span><span class="spec-chip">{len(g["items"])} stays</span></div>'
        f'<h3><a href="guides/{g["slug"]}.html">{esc(g["title"])}</a></h3>'
        f'<p>{esc(g["meta_desc"])}</p>'
        f'<a class="card-more" href="guides/{g["slug"]}.html">Open winter guide</a>'
        f'</article>'
        for g in winter_guides
    )
    home_guide_cards = "".join(
        f'<article class="card">'
        f'<div class="card-top"><span class="badge">{esc(g["kicker"])}</span><span class="spec-chip">{len(g["items"])} stays</span></div>'
        f'<h3><a href="guides/{g["slug"]}.html">{esc(g["title"])}</a></h3>'
        f'<p>{esc(g["meta_desc"])}</p>'
        f'<a class="card-more" href="guides/{g["slug"]}.html">Open guide</a>'
        f'</article>'
        for g in core_guides
    )

    region_options = "".join(
        f'<option value="{r[0]}">{esc(r[1])} ({len(by_region[r[0]])})</option>'
        for r in REGIONS
    )

    home_lds = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Sauna Oyado — Private Sauna & Onsen Ryokans in Japan",
            "url": en_home_url,
            "inLanguage": "en",
            "description": f"100% tattoo-friendly directory of {total_count} verified Japanese hotels, villas, and onsen ryokans with private in-room saunas, cold plunges, and open-air baths across all 47 prefectures.",
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Japan Private Sauna & Onsen Ryokan Regions",
            "numberOfItems": len(REGIONS),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": f"{r[1]} Private Sauna Stays",
                    "url": f"{SITE_URL}/en/area/{r[0]}.html",
                }
                for i, r in enumerate(REGIONS)
            ],
        },
    ]

    en_index_html = (
        render_head(
            title="Private Sauna & Onsen Ryokans in Japan — 100% Tattoo-Friendly In-Room Saunas, Cold Plunges & Open-Air Baths | Sauna Oyado",
            description=f"Discover {total_count} verified Japanese hotels, villas, and onsen ryokans with private in-room saunas, cold plunges ({cold_count} stays), and self-löyly ({loyly_count} stays) across all 47 prefectures. 100% tattoo-friendly private use.",
            canonical=en_home_url,
            root_prefix="../",
            en_prefix="",
            ja_url=ja_home_url,
            json_lds=home_lds,
        )
        + render_header(en_prefix="", ja_switch_href="../index.html")
        + '<main>\n'
        + '<section class="hero-v8"><img class="hero-v8-bg" src="../assets/hero-real.jpg" alt="Private wooden sauna inside a Japanese ryokan stay">'
        + '<div class="hero-v8-inner">'
        + '<p class="kicker">SAUNA OYADO JAPAN — 266 VERIFIED STAYS ACROSS 47 PREFECTURES</p>'
        + '<h1>Private Sauna &amp; Onsen Ryokans<br>in <span class="accent">Japan</span>.</h1>'
        + '<p class="hero-v8-sub">100% Tattoo-Friendly In-Room Saunas, Dedicated Cold Plunges &amp; Open-Air Baths — every stay verified from official Japanese sources.</p>'
        + '<div class="hero-cta"><a class="btn" href="#finder">Search All 266 Stays</a><a class="btn ghost" href="#guides">Read Curated Guides</a></div>'
        + '</div></section>\n'
        + '<div class="en-trust-strip">'
        + '<div class="en-trust-card"><strong>100% Tattoo-Friendly Private Use</strong><span>No shared public-bath tattoo bans — your sauna belongs exclusively to your room or private booking.</span></div>'
        + '<div class="en-trust-card"><strong>Couples &amp; Private Groups Welcome</strong><span>Enjoy authentic Finnish-Japanese sauna and cold-plunge cycles together without gender separation.</span></div>'
        + f'<div class="en-trust-card"><strong>{cold_count} Cold Plunges · {loyly_count} Self-Löyly</strong><span>Structured specs for sauna type, chiller cold plunge, open-air rest, and verified room names.</span></div>'
        + f'<div class="en-trust-card"><strong>{agoda_count} Direct Agoda Booking Links</strong><span>Compare live availability &amp; rates online with exact Japanese room names included.</span></div>'
        + '</div>\n'
        + f'<section class="stats-v7" aria-label="Directory numbers">'
        + f'<div class="stat-v7"><span class="stat-num">{total_count}</span><span class="stat-label">Verified Stays</span></div>'
        + '<div class="stat-v7"><span class="stat-num">47</span><span class="stat-label">Prefectures Covered</span></div>'
        + f'<div class="stat-v7"><span class="stat-num">{cold_count}</span><span class="stat-label">Cold Plunge Verified</span></div>'
        + f'<div class="stat-v7"><span class="stat-num">{photo_total}</span><span class="stat-label">Permitted Official Photos</span></div>'
        + '</section>\n'
        + '<h2 id="finder">Interactive 266-Stay Finder <span class="h2-note">Filter by region, cold plunge, self-löyly &amp; official photos</span></h2>\n'
        + '<section class="en-finder" id="en-finder" data-src="facilities-en.json" aria-label="Interactive stay finder">'
        + '<div class="en-finder__controls">'
        + f'<div class="en-finder__field"><label for="enf-region">Region</label><select id="enf-region"><option value="all">All Regions ({total_count})</option>{region_options}</select></div>'
        + '<div class="en-finder__field"><label for="enf-pref">Prefecture</label><select id="enf-pref"><option value="all">All Prefectures</option></select></div>'
        + '<div class="en-finder__field"><label for="enf-type">Sauna Format</label><select id="enf-type"><option value="all">All Private Formats</option><option value="room">In-Room Sauna</option><option value="villa">Private Villa / Cabin</option><option value="private">Bookable Private Sauna</option></select></div>'
        + '<div class="en-finder__field"><label for="enf-q">Keyword / Area</label><input type="search" id="enf-q" placeholder="Hakone, Tokyo, Kyoto, Onsen..."></div>'
        + '</div>'
        + '<div class="en-finder__toggles">'
        + '<label><input type="checkbox" id="enf-cold"> Cold Plunge Verified</label>'
        + '<label><input type="checkbox" id="enf-loyly"> Self-Löyly OK</label>'
        + '<label><input type="checkbox" id="enf-open"> Open-Air Rest</label>'
        + '<label><input type="checkbox" id="enf-photos"> Official Photos (10 stays)</label>'
        + '<label><input type="checkbox" id="enf-agoda"> Bookable on Agoda</label>'
        + '</div>'
        + '<div class="en-finder__meta"><strong id="enf-count">Loading 266 verified stays...</strong><button type="button" id="enf-reset" class="chip">Reset filters</button></div>'
        + '<div class="en-finder__results" id="enf-results"></div>'
        + '<div class="en-finder__more" id="enf-more-wrap" hidden><button type="button" id="enf-more-btn" class="btn ghost">Show more</button></div>'
        + '</section>\n'
        + '<h2 id="official-photos">Official Photo Gallery Picks <span class="h2-note">10 properties · 30 permitted official photographs</span></h2>\n'
        + '<p class="section-lead">Explore real interior photographs of private saunas, cold plunges, and open-air terraces published with direct permission from each Japanese property.</p>\n'
        + f'<section class="en-photo-grid">{"".join(showcase_cards)}</section>\n'
        + '<section class="en-winter-banner" id="winter-guides" aria-label="Seasonal Winter 2026-27 Guides">'
        + '<p class="kicker">SEASONAL WINTER 2026–27 SPECIALS</p>'
        + '<h2>Winter Snow Onsen, Ski Chalets &amp; Tokyo Weekend Guides</h2>'
        + '<p>Plan your 2026–27 Japan winter trip with 100% tattoo-friendly private saunas: snow-viewing (yukimi) onsen ryokans, Niseko &amp; Hakuba ski chalets, and private onsen retreats within 2 hours of Tokyo.</p>'
        + f'<div class="en-winter-grid">{home_winter_cards}</div>'
        + '</section>\n'
        + '<h2 id="guides">Curated English Comparison Guides</h2>\n'
        + '<p class="section-lead">Start with our destination and feature guides tailored for international travelers visiting Japan.</p>\n'
        + f'<section class="grid">{home_guide_cards}</section>\n'
        + '<h2 id="destinations">Top International Destinations</h2>\n'
        + f'<section class="grid">{popular_dest_cards}</section>\n'
        + '<h2 id="regions">Browse All 9 Regions &amp; 47 Prefectures</h2>\n'
        + f'<section>{"".join(region_groups_html)}</section>\n'
        + '<p class="pr-note">Affiliate Disclosure (PR): Property pages with Agoda booking buttons contain affiliate links. We may earn a commission at no extra cost to you if you book via your web browser. See our <a href="../disclosure.html">advertising disclosure (JP)</a>.</p>\n'
        + '</main>\n'
        + '<script src="directory.js" defer></script>\n'
        + render_footer(root_prefix="../", en_prefix="", ja_switch_href="../index.html", cf_token=cf_token)
    )
    (en_dir / "index.html").write_text(en_index_html, encoding="utf-8")

    # Add en/ home at front of sitemap entries
    sitemap_entries.insert(0, {"loc": en_home_url, "lastmod": TODAY, "priority": "0.9"})

    # Ensure JP root index.html has bidirectional hreflang
    update_jp_hreflang(ROOT / "index.html", ja_url=ja_home_url, en_url=en_home_url)

    # Update sitemap.xml
    update_sitemap(sitemap_entries)

    print(
        f"Built English directory successfully: "
        f"1 home + {len(items)} hotels + {len(area_targets)} areas + {len(guides_def)+1} guides = {len(sitemap_entries)} pages"
    )


if __name__ == "__main__":
    main()
