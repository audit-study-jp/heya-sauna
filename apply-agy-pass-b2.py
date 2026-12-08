#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-pass-b2.py — サウなお宿 agy Pass B2 実装パッチスクリプト（冪等）

実装内容:
■3. 都道府県ページの「6軸スペック比較カード／テーブル」とフィルタ刷新
  - 既存の施設確認済みスペック（hotel/*.html の table.spec + data/sauna-type.json）を機械抽出し、
    facilities.json に6軸比較用の確認済みフィールドとして統合（未確認項目は「確認中」、捏造なし）。
  - /area/ 配下の全都道府県ページ（47件 + 単一県地方トップの area/hokkaido.html, area/okinawa.html）に、
    facilities.json のデータから6軸（価格帯／サウナ種別／水風呂／ロウリュ／外気浴／定員・2名同時利用可否）を
    表示する比較カード一覧＋横スクロール比較テーブル（表示切替対応）を実装。
  - filter.js および search/index.html・都道府県ページのフィルタUIを拡張し、既存の絞り込み機能を壊さず
    価格帯・サウナ種別・水風呂・ロウリュ・外気浴（＋2名同時利用可）での絞り込みと並べ替えに対応。

■4. 施設個別ページ（/hotel/*.html 全265件）の構成再編
  - ファーストビュー（H1・PR表記直下）に「6軸サウナスペック視覚パネル」（客室内/貸切、ロウリュ可否、
    水風呂の分類、外気浴の有無、2人同時入室・水着要否、対象客室条件）を CSS バッジ＋インラインSVGで自動生成。
  - 冒頭の早すぎるCTA（予約ボタン群＋重複 room-confirm）を撤去し、場面描写とスペックの後へ配置
    （ページ下部の予約導線と全アフィリエイトリンク URL・a8mat を完全保全）。
  - リード文とスペック表・箇条書きの重複を解消し、その施設の既存ページ内の確認済み文章のみを並べ替え・
    再構成して「場面描写（到着→サウナ→水風呂→外気浴→ととのう）→スペック→CTA」の流れへ再編。
  - 必要なCSSは style.css 末尾に新規クラス名（-b2 / hotel-spec6-* / pref-*）で追記し既存クラス上書きを回避。

制約遵守:
  - 冪等（何度再実行しても同一結果となり壊れない）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および全アフィリエイトリンク href は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 価格・施設情報は既存の確認済みデータのみ使い、新しい事実を創作しない
"""
from __future__ import annotations

import html as html_lib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"

AFFILIATE_HOST_MARKERS = (
    "px.a8.net",
    "hb.afl.rakuten.co.jp",
    "ck.jp.ap.valuecommerce.com",
    "agoda.com",
    "booking.com",
    "ikyu.com",
    "travel.rakuten.co.jp",
)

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
PRICE_GROUP = {
    "under15000": "u30",
    "15000-30000": "u30",
    "under30000": "u30",
    "30000-50000": "mid",
    "over50000": "o50",
}

# 既存ページ本文に対象サウナの水着・サウナ着着用が公式確認済みとして明記されている9施設
# （館内共用スパのみ水着着用の施設は混同防止のため含めない）
CONFIRMED_SWIMWEAR = {
    "arkwood-terrace-zao": "要水着着用",
    "j-island-awaji": "要水着・サウナ着",
    "kamome-pool-house": "要水着・サウナウェア",
    "ocean-bridge-awaji": "要水着・サウナ着",
    "ocean-retreat-naruto": "要水着着用",
    "ohm-nirasaki": "要水着・ポンチョ",
    "rosh-nankoku": "要水着（持参）",
    "sunset-spa-aji": "要水着着用",
    "ume-yamazoe": "要水着着用",
}


def esc(x: object) -> str:
    return html_lib.escape(html_lib.unescape(str(x)), quote=True)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def has_affiliate_link_in_page(text: str) -> bool:
    t_c = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    t_c = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t_c, flags=re.S | re.I)
    for _m in re.finditer(r'<a\b([^>]*)>', t_c, re.I):
        _at = _m.group(1)
        if any(_mk in _at for _mk in ('a8mat', 'px.a8.net', 'valuecommerce.com', 'afl.rakuten.co.jp', 'moshimo.com', 'linksynergy.com')):
            return True
        if re.search(r'\brel\s*=\s*["\x27][^"\x27]*\bsponsored\b', _at, re.I):
            return True
    return False


def extract_affiliate_url_set(text: str) -> set[str]:
    urls = set()
    for href in re.findall(r'href="([^"]+)"', text):
        if any(m in href for m in AFFILIATE_HOST_MARKERS):
            urls.add(href)
    return urls


def truncate_clean(s: str, limit: int = 30) -> str:
    s = (s or "").strip()
    def _bal(txt: str) -> str:
        out, st = [], []
        for ch in txt:
            if ch == "（": st.append(len(out)); out.append(ch)
            elif ch == "）":
                if st: st.pop(); out.append(ch)
            else: out.append(ch)
        if st: out = out[:st[0]]
        return "".join(out)
    s = _bal(s).strip(" 　・／、")
    if len(s) <= limit:
        return s
    cut = s[:limit]
    if cut.count("（") != cut.count("）"):
        return _bal(cut).rstrip("（・／、 　")
    for sep in ("。", "／", "・", "、"):
        idx = cut.rfind(sep)
        if idx >= limit // 2 and cut[:idx].count("（") == cut[:idx].count("）"):
            return cut[:idx].rstrip("・／、 ") + "…"
    return _bal(cut).rstrip("（・／、 　") + "…"


def parse_capacity_from_texts(*texts: str) -> int | None:
    joined = " ".join(t for t in texts if t)
    if not joined:
        return None
    caps: list[int] = []
    for a, b in re.findall(r"定員(?:最大)?\s*(\d+)(?:\s*[〜~\-]\s*(\d+))?\s*名", joined):
        caps.append(int(b) if b else int(a))
    caps += [int(x) for x in re.findall(r"最大(?:定員)?\s*(\d+)\s*名", joined)]
    caps += [int(x) for x in re.findall(r"(\d+)\s*名まで", joined)]
    caps += [int(x) for x in re.findall(r"ベッド計\s*(\d+)\s*名分", joined)]
    return max(caps) if caps else None


def extract_capacity_phrase(*texts: str) -> str:
    for t in texts:
        if not t:
            continue
        m = re.search(r"(定員(?:最大)?\s*\d+(?:\s*[〜~\-]\s*\d+)?\s*名)", t)
        if m:
            return m.group(1).replace(" ", "")
        m = re.search(r"(最大(?:定員)?\s*\d+\s*名)", t)
        if m:
            return "定員" + m.group(1).replace(" ", "")
        m = re.search(r"(\d+\s*名まで)", t)
        if m:
            return "定員" + m.group(1).replace(" ", "")
        m = re.search(r"(ベッド計\s*\d+\s*名分)", t)
        if m:
            return m.group(1).replace(" ", "")
    return ""


def classify_sauna_place(sauna_type: str, sauna_spec: str) -> tuple[str, str]:
    parts = (sauna_type or "").split()
    places = []
    if "room" in parts:
        places.append("客室内")
    if "villa" in parts:
        places.append("一棟・敷地内専用")
    if places and "private" in parts and "room" in parts:
        place_short = "客室内＋貸切"
    elif places:
        place_short = "・".join(places)
    elif "private" in parts:
        place_short = "専用・貸切"
    else:
        place_short = "確認中"

    spec = (sauna_spec or "").strip()
    if not spec or any(k in spec for k in ("確認中", "未確認")):
        detail = "種別確認中"
    else:
        # 出典注記などを落として簡潔化
        d = re.sub(r"（(?:公式|運営|楽天|一休)[^）]*）", "", spec).strip()
        d = d.split("。")[0].strip()
        detail = truncate_clean(d, 26)

    if place_short == "確認中":
        return ("確認中", detail if detail != "種別確認中" else "確認中")
    if detail == "種別確認中":
        return (place_short, place_short)
    return (place_short, f"{place_short}｜{detail}")


def classify_loyly(raw: str) -> tuple[str, str]:
    v = (raw or "").strip()
    if not v:
        return ("unknown", "確認中")
    if v.startswith("不可") or "スチーム式のため対象外" in v:
        return ("no", "対象外（スチーム）" if "スチーム" in v else "不可")
    if any(k in v for k in ("確認中", "未確認", "明記なし", "表記なし", "記載なし", "確認できず")):
        return ("unknown", "確認中")
    if v.startswith("可"):
        if "ボタン式" in v:
            return ("yes", "ロウリュ可（ボタン式）")
        if any(k in v for k in ("アロマ", "フレグランス", "茶", "薬草", "よもぎ", "ハーブ")):
            return ("yes", "セルフロウリュ可（アロマ）")
        return ("yes", "セルフロウリュ可")
    if "ボタン式ロウリュ" in v:
        return ("yes", "ロウリュ可（ボタン式）")
    if any(k in v for k in ("で可", "は可", "セルフロウリュ可", "ロウリュ用アロマあり")):
        if any(p in v for p in ("B棟", "スーペリア", "ロイヤルSaunaツイン")):
            return ("yes", "対象客室・棟で可")
        return ("yes", "セルフロウリュ可")
    return ("unknown", "確認中")


def classify_water(raw: str) -> tuple[str, str]:
    v = (raw or "").strip()
    if not v:
        return ("unknown", "確認中")
    if v.startswith("なし"):
        if "シャワー" in v:
            return ("alt", "水風呂なし（冷水シャワー）")
        return ("no", "なし")
    if (
        v.startswith("客室は確認中")
        or v.startswith("客室は公式で明記")
        or v == "貸切は13℃"
        or v == "個室露天風呂（ゲルマニウム・ラドンを取り入れた温泉成分）"
    ):
        return ("unknown", "確認中")
    if v.startswith("客室はチラー付きシャワー"):
        return ("alt", "チラーシャワー（貸切に水風呂）")
    if any(k in v for k in ("プライベートプールを水風呂", "プールを水風呂（cold bath）として利用可")):
        return ("alt", "専用プールを水風呂利用")
    if "琵琶湖を水風呂として泳ぐ" in v:
        return ("alt", "琵琶湖利用（専用槽なし）")
    if any(k in v for k in ("ジャグジー付き半露天風呂を温浴・クールダウン", "屋外ジャグジーを温浴のほかサウナ後の水浴")):
        return ("alt", "半露天・ジャグジー冷水利用")
    if any(k in v for k in ("確認中", "未確認", "明記なし", "明記はなし", "記載なし", "表記なし", "確認できず")):
        if "プール" in v and ("クールダウン" in v or "冷まし先" in v):
            return ("alt", "プールでクールダウン")
        if "シャワー" in v and "明記はなし" in v:
            return ("alt", "シャワー（専用槽は確認中）")
        return ("unknown", "確認中")

    tm = re.search(r"((?:約|常時)?\d+(?:\.\d+)?(?:\s*[〜~\-]\s*\d+(?:\.\d+)?)?\s*[℃度])", v)
    temp_s = tm.group(1).replace("度", "℃").replace(" ", "") if tm else ""
    if any(k in v for k in ("バスタブ", "内湯に冷水", "大型バスでの冷水浴", "露天風呂を水風呂", "陶器風呂を水風呂")):
        if "チラー" in v:
            return ("chiller", f"浴槽チラー冷水（{temp_s}）" if temp_s else "浴槽チラー冷水")
        return ("yes", "浴槽冷水利用（氷可）" if "氷" in v else "浴槽冷水利用")
    if "チラー" in v:
        return ("chiller", f"チラー水風呂（{temp_s}）" if temp_s else "チラー付き水風呂")
    if any(k in v for k in ("湧水", "湧き水", "地下水", "天然水", "井戸水", "川の水", "仕込み水", "洞爺湖の水")):
        return ("yes", f"天然水・湧水水風呂（{temp_s}）" if temp_s else "天然水・湧水水風呂")
    if "アイスバス" in v or "氷" in v:
        return ("yes", f"水風呂あり（{temp_s}・氷可）" if temp_s else "アイスバス・氷調整可")
    if temp_s:
        return ("chiller", f"水風呂あり（{temp_s}）")
    return ("yes", "専用水風呂あり")


def classify_outdoor(raw: str) -> tuple[str, str]:
    v = (raw or "").strip()
    if not v:
        return ("unknown", "確認中")
    if any(
        k in v
        for k in (
            "外気浴の公式明記は確認中",
            "外気浴専用スペースの公式明記は確認中",
            "屋外スペースかどうかは確認中",
            "客室ページに外気浴スペースの明記なし",
            "過ごし方は公式予約画面で確認",
        )
    ):
        if "ととのい椅子あり" in v or "整いスペースあり" in v:
            return ("indoor", "休憩椅子あり（外気浴は確認中）")
        return ("unknown", "確認中")
    if any(k in v for k in ("確認中", "未確認", "記載なし", "明記なし")):
        return ("unknown", "確認中")
    if any(
        k in v
        for k in (
            "外気浴", "テラス", "ウッドデッキ", "デッキ", "バルコニー", "ベランダ",
            "ルーフトップ", "屋上", "屋外", "庭", "縁側", "海辺", "星空", "サンルーム",
            "ハンモック", "焚き火",
        )
    ):
        for place in ("ウッドデッキ", "テラス", "デッキ", "バルコニー", "ベランダ", "屋上", "庭", "縁側", "海辺"):
            if place in v:
                return ("yes", f"あり（{place}）")
        return ("yes", "外気浴スペースあり")
    if any(k in v for k in ("インフィニティチェア", "ととのい", "リクライニング", "客室内で休憩", "リラックススペース", "サウナポンチョ")):
        return ("indoor", "室内インフィニティチェア" if "インフィニティチェア" in v else "室内ととのいスペース")
    return ("unknown", "確認中")


def format_price_axis(fac: dict) -> tuple[str, str]:
    pmin = fac.get("price_min")
    elig = fac.get("price_budget_eligible", True)
    pband = fac.get("price_band", "unknown")
    basis = (fac.get("price_basis") or "").strip()
    punit = (fac.get("price_unit") or "").strip()

    band_map = {
        "under15000": "〜3万円",
        "15000-30000": "〜3万円",
        "under30000": "〜3万円",
        "30000-50000": "3〜5万円",
        "over50000": "5万円〜",
    }
    if pmin is not None and elig:
        b_label = band_map.get(pband, "")
        unit_hint = "／2名・1室目安" if punit == "1名あたり" else ("／1棟目安" if "棟" in punit else "／1室目安")
        if b_label:
            return ("confirmed", f"{int(pmin):,}円〜（{b_label}{unit_hint}）")
        return ("confirmed", f"{int(pmin):,}円〜")
    if pmin is not None and basis:
        head = basis.split("（")[0].strip()
        return ("ref", truncate_clean(head or f"{int(pmin):,}円〜", 26))
    return ("unknown", "確認中")


def format_capacity_pair_axis(fac: dict, room_size_cap: str) -> tuple[str, str]:
    """都道府県ページ用の第6軸（定員・2名同時利用可否）と施設ページ用の第5軸（2人同時入室・水着要否）を構築。"""
    basis_str = "／".join(fac.get("couple_basis") or [])
    cap_phrase = extract_capacity_phrase(room_size_cap, basis_str)
    pair_ok = bool(fac.get("sauna_pair_ok"))
    couple_fit = bool(fac.get("couple_fit"))
    slug = fac["slug"]
    swim = CONFIRMED_SWIMWEAR.get(slug, "")

    # 都道府県ページ第6軸: 定員・2名同時利用可否
    parts_area = []
    if pair_ok:
        parts_area.append("サウナ2名同時利用可")
    elif couple_fit:
        parts_area.append("2名宿泊可（同時人数は確認中）")
    else:
        parts_area.append("2名利用：確認中")
    if cap_phrase:
        parts_area.append(cap_phrase)
    area_label = "｜".join(parts_area)

    # 施設ページ第5軸: 2人同時入室・水着要否
    parts_hotel = []
    if pair_ok:
        parts_hotel.append("サウナ2名同時利用可")
    elif couple_fit:
        parts_hotel.append("2名宿泊可（同時入室は確認中）")
    else:
        parts_hotel.append("2名入室：確認中")
    if swim:
        parts_hotel.append(swim)
    hotel_label = "・".join(parts_hotel)

    return (area_label, hotel_label)


def parse_hotel_specs(html_text: str) -> dict[str, str]:
    specs: dict[str, str] = {}
    for th, td in re.findall(r"<tr><th>(.*?)</th><td>(.*?)</td></tr>", html_text, re.S):
        k = strip_tags(th)
        v = strip_tags(td)
        if k and k not in specs:
            specs[k] = v
    return specs


# ==============================================================================
# Step 1: facilities.json への既存確認済み6軸データ統合
# ==============================================================================
def enrich_facilities_json() -> dict:
    fac_path = ROOT / "facilities.json"
    data = json.loads(fac_path.read_text(encoding="utf-8"))
    stype_map = json.loads((ROOT / "data" / "sauna-type.json").read_text(encoding="utf-8"))

    for f in data["facilities"]:
        slug = f["slug"]
        hp = ROOT / f["url"]
        ht = hp.read_text(encoding="utf-8")
        specs = parse_hotel_specs(ht)

        st = stype_map.get(slug, "")
        sauna_raw = specs.get("サウナ種別") or specs.get("サウナの形") or ""
        place_short, sauna_card_label = classify_sauna_place(st, sauna_raw)

        loyly_raw = specs.get("セルフロウリュ", "")
        loyly_status, loyly_label = classify_loyly(loyly_raw)

        water_raw = specs.get("水風呂") or specs.get("水風呂・風呂") or ""
        water_status, water_label = classify_water(water_raw)

        outdoor_raw = specs.get("外気浴・休憩") or specs.get("外気浴・客室") or ""
        outdoor_status, outdoor_label = classify_outdoor(outdoor_raw)

        room_raw = (
            specs.get("対象客室")
            or specs.get("対象")
            or specs.get("客室")
            or specs.get("客室タイプ")
            or ""
        )
        if not room_raw:
            rc_m = re.search(r'data-room-confirm[^>]*>\s*<p>予約するのはこの部屋：([^<]+)</p>', ht)
            if rc_m:
                room_raw = rc_m.group(1).strip()
            elif slug == "giraffe-nakasu-haku":
                room_raw = "館内貸切サウナ（予約制・別料金）"
            elif specs.get("施設規模"):
                room_raw = specs["施設規模"]

        room_short = truncate_clean(re.sub(r"（(?:公式|運営)[^）]*）", "", room_raw).split("。")[0], 30) if room_raw else "確認中"

        size_cap_raw = specs.get("広さ・定員") or specs.get("定員・棟数") or ""
        cap_num = parse_capacity_from_texts(" ".join(f.get("couple_basis") or []), size_cap_raw, room_raw)
        eff_cap = max(cap_num or 0, 2 if f.get("couple_fit") else 0) or None

        price_status, price_label = format_price_axis(f)
        cap_area_label, pair_swim_label = format_capacity_pair_axis(f, size_cap_raw)

        # a8 URL（既存ページからそのまま取得・改変なし）
        a8_m = re.search(r'href="(https://px\.a8\.net/[^"]+)"', ht)
        a8_url = a8_m.group(1) if a8_m else ""

        # 設備充実度スコア（並べ替え用：確認済み項目数）
        spec_score = (
            (1 if "room" in st.split() or "villa" in st.split() else 0)
            + (1 if water_status in ("yes", "chiller") else 0)
            + (1 if loyly_status == "yes" else 0)
            + (1 if outdoor_status == "yes" else 0)
            + (1 if f.get("sauna_pair_ok") else 0)
        )

        f["sauna_type"] = st or "unknown"
        f["sauna_place_label"] = place_short
        f["sauna_spec"] = sauna_raw if sauna_raw else "確認中"
        f["sauna_axis_label"] = sauna_card_label
        f["water_bath"] = water_raw if water_raw else "確認中"
        f["water_status"] = water_status
        f["water_axis_label"] = water_label
        f["loyly"] = loyly_raw if loyly_raw else "確認中"
        f["loyly_status"] = loyly_status
        f["loyly_axis_label"] = loyly_label
        f["outdoor_air"] = outdoor_raw if outdoor_raw else "確認中"
        f["outdoor_status"] = outdoor_status
        f["outdoor_axis_label"] = outdoor_label
        f["target_room"] = room_raw if room_raw else "確認中"
        f["target_room_axis_label"] = room_short if room_short else "確認中"
        f["capacity_max"] = eff_cap
        f["capacity_axis_label"] = cap_area_label
        f["pair_swim_axis_label"] = pair_swim_label
        f["swimwear_note"] = CONFIRMED_SWIMWEAR.get(slug, "")
        f["price_status"] = price_status
        f["price_axis_label"] = price_label
        f["spec_confirmed_score"] = spec_score
        if a8_url:
            f["agoda_a8_url"] = a8_url

    new_json = json.dumps(data, ensure_ascii=False, indent=1)
    if fac_path.read_text(encoding="utf-8") != new_json:
        fac_path.write_text(new_json, encoding="utf-8")
    return data


# ==============================================================================
# Step 2: filter.js 拡張 + search/index.html 拡張（後方互換維持）
# ==============================================================================
FILTER_JS_CONTENT = """/* ============================================================
   サウなお宿 filter.js — その場で絞り込み・並べ替え（ページ遷移なし）
   * agy-pass-b2-filter-v1
   既存機能（人数 / 予算デュアルスライダー / 地域・都道府県連動 / サウナ種別 / URL同期）を
   100%維持したまま、都道府県ページ・検索ページの6軸絞り込み＆並べ替え＆カード/表切替に拡張:
   - 価格帯チップ: [data-filter-pband="all"|"u30"|"mid"|"o50"|"confirmed"]
   - サウナ種別: [data-filter-type="all"|"room"|"villa"|"private"|"other"]
   - 水風呂: [data-filter-water="all"|"yes"|"chiller"]
   - ロウリュ: [data-filter-loyly="all"|"yes"]
   - 外気浴: [data-filter-outdoor="all"|"yes"]
   - 2名同時利用: [data-filter-pair="all"|"yes"]
   - 並べ替え: [data-filter-sort] (default / price / price-asc / price-desc / spec-rich / capacity-asc)
   - 表示切替: [data-view-toggle="cards"|"table"] + [data-compare-tbody] 行連動
   ============================================================ */
(function () {
  var AREA_LABEL = { hokkaido: '北海道', tohoku: '東北地方', kanto: '関東地方', chubu: '中部地方', kansai: '関西地方', chugoku: '中国地方', shikoku: '四国地方', kyushu: '九州地方', okinawa: '沖縄' };
  var PEOPLE_LABEL = { 1: '1人で', 2: '2人で', 3: '3人で', 4: '4人以上' };
  var TYPE_LABEL = { room: '客室内サウナ', villa: '棟・敷地内専用', private: '貸切・プライベート' };
  var PBAND_LABEL = { u30: '1泊3万円未満', mid: '1泊3〜5万円', o50: '1泊5万円以上', confirmed: '料金確認済み' };

  function setup(root) {
    var items = Array.prototype.slice.call(root.querySelectorAll('[data-fac-item]'));
    if (!items.length) return;
    var status = root.querySelector('[data-filter-status]');
    var empty = root.querySelector('[data-filter-empty]');
    var STOPS = [];
    try { STOPS = JSON.parse(root.getAttribute('data-price-stops') || '[]'); } catch (e) {}
    var PREF_AREA = {};
    try { PREF_AREA = JSON.parse(root.getAttribute('data-pref-area') || '{}'); } catch (e) {}
    var range = root.querySelector('[data-filter-price-range]');
    var minRange = root.querySelector('[data-filter-price-min-range]');
    var peopleSel = root.querySelector('[data-filter-people-select]');
    var areaSel = root.querySelector('[data-filter-area-select]');
    var prefSel = root.querySelector('[data-filter-pref-select]');
    var output = root.querySelector('[data-price-output]');
    var minTag = root.querySelector('[data-price-min-tag]');
    var unknownBox = root.querySelector('[data-filter-unknown-price]');
    var unknownCount = root.querySelector('[data-unknown-price-count]');
    var compareTbody = root.querySelector('[data-compare-tbody]');
    var rowMap = {};
    if (compareTbody) {
      Array.prototype.forEach.call(compareTbody.querySelectorAll('[data-compare-row]'), function (tr) {
        rowMap[tr.getAttribute('data-compare-row')] = tr;
      });
    }

    var state = {
      people: 'all', scene: 'all', min: null, max: null,
      area: 'all', pref: 'all', type: 'all',
      pband: 'all', water: 'all', loyly: 'all', outdoor: 'all', pair: 'all',
      unknown: false, showTypeUnknown: false, sort: 'default'
    };
    var sortSel = root.querySelector('[data-filter-sort]');
    var origOrder = items.slice();
    var syncFns = [];

    function intOrNull(v) { var n = parseInt(v, 10); return (isFinite(n) && n > 0) ? n : null; }
    (function readURL() {
      var q = new URLSearchParams(location.search);
      var p = intOrNull(q.get('people'));
      if (p && p <= 4) state.people = String(p);
      else if (q.get('who') === 'couple') state.people = '2';
      if (q.get('maxprice') !== null || q.get('minprice') !== null) {
        state.max = intOrNull(q.get('maxprice'));
        state.min = intOrNull(q.get('minprice'));
      } else {
        var lp = q.get('price');
        if (lp === 'u30') { if (range) state.max = 29999; else state.pband = 'u30'; }
        else if (lp === 'mid') { if (range) { state.min = 30000; state.max = 49999; } else state.pband = 'mid'; }
        else if (lp === 'o50') { if (range) state.min = 50000; else state.pband = 'o50'; }
      }
      var pb = q.get('pband');
      if (['u30', 'mid', 'o50', 'confirmed'].indexOf(pb) >= 0) state.pband = pb;
      if (q.get('unknown') === '1') state.unknown = true;
      var pref = q.get('pref');
      if (pref && PREF_AREA[pref]) { state.pref = pref; state.area = PREF_AREA[pref]; }
      else if (AREA_LABEL[q.get('area')]) state.area = q.get('area');
      var t = q.get('type');
      if (['room', 'villa', 'private', 'other'].indexOf(t) >= 0) state.type = t;
      var w = q.get('water');
      if (['yes', 'chiller'].indexOf(w) >= 0) state.water = w;
      if (q.get('loyly') === 'yes') state.loyly = 'yes';
      if (q.get('outdoor') === 'yes') state.outdoor = 'yes';
      if (q.get('pair') === 'yes') state.pair = 'yes';
      var srt = q.get('sort');
      if (['price', 'price-asc', 'price-desc', 'spec-rich', 'capacity-asc'].indexOf(srt) >= 0) state.sort = srt;
      if (q.get('who') === 'couple' && !range && root.querySelector('[data-filter-scene]')) state.scene = 'couple';
    })();

    function priceOn() { return state.min !== null || state.max !== null; }
    function writeQuery() {
      var q = new URLSearchParams();
      if (state.people !== 'all') q.set('people', state.people);
      if (state.scene !== 'all') q.set('who', 'couple');
      if (state.max !== null) q.set('maxprice', state.max);
      if (state.min !== null) q.set('minprice', state.min);
      if (priceOn() && state.unknown) q.set('unknown', '1');
      if (state.pband !== 'all') q.set('pband', state.pband);
      if (state.area !== 'all') q.set('area', state.area);
      if (state.pref !== 'all') q.set('pref', state.pref);
      if (state.type !== 'all') q.set('type', state.type);
      if (state.water !== 'all') q.set('water', state.water);
      if (state.loyly !== 'all') q.set('loyly', state.loyly);
      if (state.outdoor !== 'all') q.set('outdoor', state.outdoor);
      if (state.pair !== 'all') q.set('pair', state.pair);
      if (state.sort !== 'default') q.set('sort', state.sort);
      try { history.replaceState(null, '', q.toString() ? '?' + q.toString() : location.pathname); } catch (e) {}
    }

    items.forEach(function (it) {
      if (it.classList.contains('pref-card-b2')) return;
      if (!it.getAttribute('data-price-min') && !it.querySelector('.badge-price-unknown')) {
        var b = document.createElement('span');
        b.className = 'badge-price-unknown';
        b.setAttribute('title', '公式情報で料金を確認できていません。選んだ予算に合うかは未確認です。');
        b.textContent = '料金未確認';
        it.appendChild(b);
      }
    });

    function stopIndexFor(max) {
      if (max === null) return STOPS.length;
      for (var i = 0; i < STOPS.length; i++) if (STOPS[i] >= max) return i;
      return STOPS.length;
    }
    function minIndexFor(min) {
      if (min === null) return 0;
      for (var i = 0; i < STOPS.length; i++) if (STOPS[i] >= min) return i + 1;
      return STOPS.length;
    }
    function fmt(n) { return n.toLocaleString('ja-JP'); }
    function syncPriceControls() {
      if (range) {
        var idx = stopIndexFor(state.max);
        range.value = idx;
        range.setAttribute('aria-valuetext', state.max === null ? '上限なし' : fmt(state.max) + '円まで');
        range.style.setProperty('--fill', (STOPS.length ? (idx / STOPS.length) * 100 : 100) + '%');
      }
      if (minRange) {
        var midx = minIndexFor(state.min);
        minRange.value = midx;
        minRange.setAttribute('aria-valuetext', state.min === null ? '下限なし' : fmt(state.min) + '円以上');
        minRange.style.setProperty('--fill', (STOPS.length ? (midx / STOPS.length) * 100 : 0) + '%');
      }
      if (output) output.textContent = (state.min === null ? '下限なし' : fmt(state.min) + '円') + ' 〜 ' + (state.max === null ? '上限なし' : fmt(state.max) + '円');
      if (minTag) {
        minTag.hidden = state.min === null;
        if (state.min !== null) minTag.textContent = fmt(state.min) + '円以上 ×';
      }
      if (unknownBox) {
        unknownBox.disabled = !priceOn();
        unknownBox.checked = !priceOn() || state.unknown;
      }
    }
    function syncSelects() {
      if (peopleSel && peopleSel.value !== String(state.people)) peopleSel.value = String(state.people);
      if (areaSel && areaSel.value !== String(state.area)) areaSel.value = String(state.area);
      if (sortSel && sortSel.value !== String(state.sort)) {
        if (state.sort === 'price' && sortSel.querySelector('option[value="price-asc"]') && !sortSel.querySelector('option[value="price"]')) {
          sortSel.value = 'price-asc';
        } else {
          sortSel.value = String(state.sort);
        }
      }
      if (prefSel) {
        Array.prototype.forEach.call(prefSel.options, function (o) {
          var oa = o.getAttribute('data-area');
          var hide = state.area !== 'all' && oa && oa !== state.area;
          o.hidden = hide; o.disabled = hide;
        });
        if (prefSel.value !== String(state.pref)) prefSel.value = String(state.pref);
      }
    }

    function sortItems(list) {
      var mode = state.sort;
      if (mode === 'default') return origOrder;
      return list.slice().sort(function (a, b) {
        if (mode === 'price' || mode === 'price-asc') {
          var pa = a.getAttribute('data-price-min'), pb = b.getAttribute('data-price-min');
          if (pa === null && pb === null) return origOrder.indexOf(a) - origOrder.indexOf(b);
          if (pa === null) return 1;
          if (pb === null) return -1;
          return (parseInt(pa, 10) - parseInt(pb, 10)) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        if (mode === 'price-desc') {
          var pa2 = a.getAttribute('data-price-min'), pb2 = b.getAttribute('data-price-min');
          if (pa2 === null && pb2 === null) return origOrder.indexOf(a) - origOrder.indexOf(b);
          if (pa2 === null) return 1;
          if (pb2 === null) return -1;
          return (parseInt(pb2, 10) - parseInt(pa2, 10)) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        if (mode === 'spec-rich') {
          var sa = parseInt(a.getAttribute('data-spec-score') || '0', 10);
          var sb = parseInt(b.getAttribute('data-spec-score') || '0', 10);
          return (sb - sa) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        if (mode === 'capacity-asc') {
          var ca = parseInt(a.getAttribute('data-capacity') || '999', 10);
          var cb = parseInt(b.getAttribute('data-capacity') || '999', 10);
          return (ca - cb) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        return origOrder.indexOf(a) - origOrder.indexOf(b);
      });
    }

    function apply() {
      var shown = 0, nPrice = 0, u = 0, uShown = 0;
      var on = priceOn();
      items.forEach(function (it) {
        var ok = true;
        if (state.scene !== 'all' && it.getAttribute('data-couple') !== '1') ok = false;
        if (ok && state.people !== 'all') {
          var cap = parseInt(it.getAttribute('data-capacity') || '0', 10);
          if (!(cap >= parseInt(state.people, 10))) ok = false;
        }
        if (ok && state.area !== 'all' && it.getAttribute('data-area') !== state.area) ok = false;
        if (ok && state.pref !== 'all' && it.getAttribute('data-pref') !== state.pref) ok = false;
        if (ok && state.type !== 'all') {
          var stAttr = it.getAttribute('data-sauna-type') || '';
          if (!(stAttr.split(' ').indexOf(state.type) >= 0 || (state.showTypeUnknown && stAttr.split(' ').indexOf('unknown') >= 0))) ok = false;
        }
        if (ok && state.pband !== 'all') {
          if (state.pband === 'confirmed') {
            if (it.getAttribute('data-price-confirmed') !== '1' && !it.getAttribute('data-price-min')) ok = false;
          } else {
            var hasEligiblePrice = it.getAttribute('data-price-min') !== null;
            if (!hasEligiblePrice || it.getAttribute('data-price-group') !== state.pband) ok = false;
          }
        }
        if (ok && state.water !== 'all') {
          var wAttr = it.getAttribute('data-water') || '';
          if (state.water === 'yes') {
            if (wAttr !== 'yes' && wAttr !== 'chiller') ok = false;
          } else if (wAttr !== state.water) {
            ok = false;
          }
        }
        if (ok && state.loyly !== 'all' && it.getAttribute('data-loyly') !== 'yes') ok = false;
        if (ok && state.outdoor !== 'all' && it.getAttribute('data-outdoor') !== 'yes') ok = false;
        if (ok && state.pair !== 'all' && it.getAttribute('data-pair') !== '1') ok = false;

        var show;
        if (!ok) show = false;
        else if (!on) { show = true; nPrice++; }
        else {
          var pm = it.getAttribute('data-price-min');
          if (pm === null) { u++; show = state.unknown; if (show) uShown++; }
          else {
            var v = parseInt(pm, 10);
            show = (state.max === null || v <= state.max) && (state.min === null || v >= state.min);
            if (show) nPrice++;
          }
        }
        it.style.display = show ? '' : 'none';
        var slug = it.getAttribute('data-slug');
        if (slug && rowMap[slug]) rowMap[slug].style.display = show ? '' : 'none';
        if (show) shown++;
      });

      root.classList.toggle('is-budget-filtered', on);
      if (unknownCount) unknownCount.textContent = u;
      if (empty) {
        empty.hidden = shown !== 0;
        if (shown === 0) {
          var hint = empty.querySelector('[data-filter-empty-hint]');
          if (hint) {
            var parts = [];
            if (on) parts.push('予算（' + (state.min === null ? '下限なし' : fmt(state.min) + '円') + ' 〜 ' + (state.max === null ? '上限なし' : fmt(state.max) + '円') + '）');
            if (state.pband !== 'all') parts.push('価格帯（' + (PBAND_LABEL[state.pband] || '') + '）');
            if (state.people !== 'all') parts.push('人数（' + (PEOPLE_LABEL[state.people] || '') + '）');
            if (state.pref !== 'all') parts.push('都道府県');
            else if (state.area !== 'all') parts.push('地域（' + (AREA_LABEL[state.area] || '') + '）');
            if (state.type !== 'all') parts.push(TYPE_LABEL[state.type] || 'サウナ種別');
            if (state.water !== 'all') parts.push('水風呂あり');
            if (state.loyly !== 'all') parts.push('ロウリュ可');
            if (state.outdoor !== 'all') parts.push('外気浴あり');
            if (state.pair !== 'all') parts.push('サウナ2名同時可');
            hint.textContent = parts.length ? 'いま重なっている条件は ' + parts.join('・') + ' です。条件を1つ外すと候補が戻ります。' : '';
          }
        }
      }
      syncSelects();
      if (status) {
        var total = items.length;
        var labels = [];
        if (state.scene === 'couple') labels.push('カップル・夫婦向け');
        if (state.people !== 'all') labels.push(PEOPLE_LABEL[state.people] || '');
        if (state.area !== 'all') labels.push(AREA_LABEL[state.area] || '');
        if (state.pref !== 'all') {
          var prefName = '';
          var pb2 = root.querySelector('[data-filter-pref="' + state.pref + '"]');
          if (pb2) prefName = pb2.textContent.replace(/[0-9０-９]+\s*$/, '').trim();
          if (!prefName && prefSel) {
            var po = prefSel.querySelector('option[value="' + state.pref + '"]');
            if (po) prefName = po.textContent.replace(/（\d+軒）\s*$/, '').trim();
          }
          if (prefName) labels.push(prefName);
        }
        if (state.type !== 'all') labels.push(TYPE_LABEL[state.type] || 'サウナ種別');
        if (state.pband !== 'all') labels.push(PBAND_LABEL[state.pband] || '価格帯');
        if (state.water !== 'all') labels.push(state.water === 'chiller' ? 'チラー・水温明記' : '水風呂あり');
        if (state.loyly !== 'all') labels.push('ロウリュ可');
        if (state.outdoor !== 'all') labels.push('外気浴あり');
        if (state.pair !== 'all') labels.push('サウナ2名同時可');
        var head = labels.length ? labels.join('・') + 'の宿 ' : '';
        if (!on) {
          status.textContent = (labels.length ? head + shown + '軒' : '全' + total + '軒') + 'を表示中' + (labels.length ? '（全' + total + '軒中）' : '');
        } else if (state.unknown) {
          status.textContent = head + shown + '軒を表示中：料金確認済み' + nPrice + '軒＋料金未確認' + uShown + '軒（全' + total + '軒）';
        } else {
          status.textContent = head + '料金確認済みの' + nPrice + '軒を表示中。料金未確認の' + u + '軒は非表示です（全' + total + '軒）';
        }
      }
      syncPriceControls();
      if (sortSel || compareTbody) {
        var ordered = sortItems(items);
        var parent = items[0] && items[0].parentNode;
        if (parent) ordered.forEach(function (it) { parent.appendChild(it); });
        if (compareTbody) {
          ordered.forEach(function (it) {
            var s = it.getAttribute('data-slug');
            if (s && rowMap[s]) compareTbody.appendChild(rowMap[s]);
          });
        }
      }
      root.querySelectorAll('[data-sub-for]').forEach(function (row) {
        row.hidden = row.getAttribute('data-sub-for') !== state.area;
      });
    }

    function wire(attr, key, after, allowToggleOff) {
      var btns = Array.prototype.slice.call(root.querySelectorAll('[' + attr + ']'));
      if (!btns.length) return function () {};
      function sync() {
        btns.forEach(function (b) {
          var on2 = b.getAttribute(attr) === state[key];
          b.classList.toggle('is-active', on2);
          b.setAttribute('aria-pressed', on2 ? 'true' : 'false');
        });
      }
      btns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          if (btn.disabled) return;
          var val = btn.getAttribute(attr);
          if (allowToggleOff && val !== 'all' && state[key] === val) state[key] = 'all';
          else state[key] = val;
          if (after) after();
          sync(); apply(); writeQuery(); syncTypeNote();
        });
      });
      sync();
      syncFns.push(sync);
      return sync;
    }
    var typeNote = root.querySelector('#type-unknown-note');
    var typeToggle = root.querySelector('#type-unknown-toggle');
    function syncTypeNote() { if (typeNote) typeNote.hidden = state.type === 'all'; }
    if (typeToggle) typeToggle.addEventListener('click', function () { state.showTypeUnknown = !state.showTypeUnknown; typeToggle.setAttribute('aria-pressed', state.showTypeUnknown ? 'true' : 'false'); apply(); });
    syncTypeNote();

    wire('data-filter-scene', 'scene', null, true);
    wire('data-filter-people', 'people', null, false);
    wire('data-filter-area', 'area', function () { state.pref = 'all'; syncPref(); }, false);
    var syncPref = wire('data-filter-pref', 'pref', null, true);
    wire('data-filter-type', 'type', null, true);
    wire('data-filter-pband', 'pband', null, true);
    wire('data-filter-water', 'water', null, true);
    wire('data-filter-loyly', 'loyly', null, true);
    wire('data-filter-outdoor', 'outdoor', null, true);
    wire('data-filter-pair', 'pair', null, true);

    var viewBtns = Array.prototype.slice.call(root.querySelectorAll('[data-view-toggle]'));
    if (viewBtns.length) {
      viewBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          var mode = btn.getAttribute('data-view-toggle') || 'cards';
          root.setAttribute('data-view-mode', mode);
          viewBtns.forEach(function (b) {
            var active = b.getAttribute('data-view-toggle') === mode;
            b.classList.toggle('is-active', active);
            b.setAttribute('aria-pressed', active ? 'true' : 'false');
          });
        });
      });
    }

    if (range) {
      range.addEventListener('input', function () {
        var idx = parseInt(range.value, 10);
        state.max = idx >= STOPS.length ? null : STOPS[idx];
        if (state.max !== null && state.min !== null && state.min > state.max) state.min = state.max;
        apply();
      });
      range.addEventListener('change', function () { writeQuery(); });
    }
    if (minRange) {
      minRange.addEventListener('input', function () {
        var idx = parseInt(minRange.value, 10);
        state.min = idx <= 0 ? null : STOPS[idx - 1];
        if (state.min !== null && state.max !== null && state.min > state.max) state.max = state.min;
        apply();
      });
      minRange.addEventListener('change', function () { writeQuery(); });
    }
    if (peopleSel) peopleSel.addEventListener('change', function () { state.people = peopleSel.value; apply(); writeQuery(); });
    if (areaSel) areaSel.addEventListener('change', function () { state.area = areaSel.value; state.pref = 'all'; apply(); writeQuery(); });
    if (prefSel) prefSel.addEventListener('change', function () {
      state.pref = prefSel.value;
      if (state.pref !== 'all') {
        var po = prefSel.querySelector('option[value="' + state.pref + '"]');
        if (po && po.getAttribute('data-area')) state.area = po.getAttribute('data-area');
      }
      apply(); writeQuery();
    });
    if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; apply(); writeQuery(); });
    var clearPriceBtn = root.querySelector('[data-clear-price]');
    if (clearPriceBtn) clearPriceBtn.addEventListener('click', function () { state.min = null; state.max = null; state.pband = 'all'; syncFns.forEach(function (fn) { fn(); }); apply(); writeQuery(); });
    var clearAreaBtn = root.querySelector('[data-clear-area]');
    if (clearAreaBtn) clearAreaBtn.addEventListener('click', function () { state.area = 'all'; state.pref = 'all'; syncFns.forEach(function (fn) { fn(); }); apply(); writeQuery(); });
    var clearPeopleBtn = root.querySelector('[data-clear-people]');
    if (clearPeopleBtn) clearPeopleBtn.addEventListener('click', function () {
      state.people = 'all'; state.scene = 'all'; state.pair = 'all';
      syncFns.forEach(function (fn) { fn(); });
      apply(); writeQuery();
    });
    Array.prototype.forEach.call(root.querySelectorAll('[data-clear-all-filters]'), function (btn) {
      btn.addEventListener('click', function () {
        state.people = 'all'; state.scene = 'all'; state.min = null; state.max = null;
        state.area = 'all'; state.pref = 'all'; state.type = 'all';
        state.pband = 'all'; state.water = 'all'; state.loyly = 'all'; state.outdoor = 'all'; state.pair = 'all';
        state.sort = 'default';
        syncFns.forEach(function (fn) { fn(); });
        apply(); writeQuery(); syncTypeNote();
      });
    });
    if (minTag) minTag.addEventListener('click', function () { state.min = null; apply(); writeQuery(); });
    if (unknownBox) unknownBox.addEventListener('change', function () { state.unknown = unknownBox.checked; apply(); writeQuery(); });
    window.addEventListener('pageshow', function () { apply(); });
    apply();
  }

  document.querySelectorAll('[data-filter-root]').forEach(setup);
})();
"""


def update_filter_js() -> bool:
    p = ROOT / "filter.js"
    old = p.read_text(encoding="utf-8")
    if old != FILTER_JS_CONTENT:
        p.write_text(FILTER_JS_CONTENT, encoding="utf-8")
        return True
    return False


def update_search_page(data: dict) -> bool:
    sp = ROOT / "search" / "index.html"
    t = sp.read_text(encoding="utf-8")
    orig = t
    fac_by_slug = {f["slug"]: f for f in data["facilities"]}

    n_water = sum(1 for f in data["facilities"] if f["water_status"] in ("yes", "chiller"))
    n_chiller = sum(1 for f in data["facilities"] if f["water_status"] == "chiller")
    n_loyly = sum(1 for f in data["facilities"] if f["loyly_status"] == "yes")
    n_outdoor = sum(1 for f in data["facilities"] if f["outdoor_status"] == "yes")
    n_pair = sum(1 for f in data["facilities"] if f.get("sauna_pair_ok"))

    # 1. 各 <li class="fac-item" ...> に data-water / data-loyly / data-outdoor / data-pair / data-price-confirmed / data-spec-score を付与（冪等）
    def _patch_li(m: re.Match) -> str:
        attrs = m.group(1)
        inner = m.group(2)
        hm = re.search(r'href="\.\./hotel/([\w-]+)\.html"', inner)
        if not hm:
            return m.group(0)
        slug = hm.group(1)
        f = fac_by_slug.get(slug)
        if not f:
            return m.group(0)
        # 既存の拡張 data-* を一旦除去してから決定論的に付与
        for k in ("data-water", "data-loyly", "data-outdoor", "data-pair", "data-price-confirmed", "data-spec-score", "data-slug"):
            attrs = re.sub(rf'\s+{k}="[^"]*"', "", attrs)
        pconf = "1" if f.get("price_min") is not None else "0"
        pair = "1" if f.get("sauna_pair_ok") else "0"
        extra = (
            f' data-slug="{slug}"'
            f' data-water="{f["water_status"]}"'
            f' data-loyly="{f["loyly_status"]}"'
            f' data-outdoor="{f["outdoor_status"]}"'
            f' data-pair="{pair}"'
            f' data-price-confirmed="{pconf}"'
            f' data-spec-score="{f["spec_confirmed_score"]}"'
        )
        return f"<li{attrs}{extra}>{inner}</li>"

    t = re.sub(r'(<li class="fac-item"[^>]*>)((?:(?!</li>).)*)</li>', lambda m: _patch_li(re.match(r"<li([^>]*)>(.*)</li>", m.group(0), re.S)), t, flags=re.S)

    # 2. 検索バー内に水風呂・ロウリュ・外気浴フィルタ行を追加（冪等マーカーで置換）
    spec_filter_block = (
        '<!-- agy-b2-search-specs:start -->'
        '<div class="filter-row filter-row-specs-b2">'
        '<span class="filter-label">設備で絞る</span>'
        f'<button type="button" class="chip" data-filter-water="yes" aria-pressed="false">水風呂あり（{n_water}）</button>'
        f'<button type="button" class="chip" data-filter-water="chiller" aria-pressed="false">チラー・水温明記（{n_chiller}）</button>'
        f'<button type="button" class="chip" data-filter-loyly="yes" aria-pressed="false">ロウリュ可（{n_loyly}）</button>'
        f'<button type="button" class="chip" data-filter-outdoor="yes" aria-pressed="false">外気浴あり（{n_outdoor}）</button>'
        f'<button type="button" class="chip" data-filter-pair="yes" aria-pressed="false">サウナ2名同時可（{n_pair}）</button>'
        '</div>'
        '<!-- agy-b2-search-specs:end -->'
    )
    if "<!-- agy-b2-search-specs:start -->" in t:
        t = re.sub(r"<!-- agy-b2-search-specs:start -->.*?<!-- agy-b2-search-specs:end -->", spec_filter_block, t, flags=re.S)
    else:
        t = re.sub(
            r'(<div class="filter-row"><span class="filter-label">サウナ</span>.*?</div>)',
            r"\1\n" + spec_filter_block,
            t,
            count=1,
            flags=re.S,
        )

    # 3. 並び替えセレクトの拡張（既存 value="default" と value="price" は維持）
    sort_html = (
        '<select id="f-sort" data-filter-sort>'
        '<option value="default">予約リンク・料金確認済みを優先</option>'
        '<option value="price">確認額が安い順（予算対象の宿が先）</option>'
        '<option value="price-desc">確認額が高い順（予算対象の宿が先）</option>'
        '<option value="spec-rich">サウナ設備の確認項目が多い順</option>'
        '<option value="capacity-asc">定員が少ない順（ふたり・少人数向け優先）</option>'
        '</select>'
    )
    t = re.sub(r'<select id="f-sort" data-filter-sort>.*?</select>', sort_html, t, count=1, flags=re.S)

    if t != orig:
        sp.write_text(t, encoding="utf-8")
        return True
    return False


# ==============================================================================
# Step 3: 都道府県ページの「6軸スペック比較カード／テーブル」＆フィルタ刷新
# ==============================================================================
def build_pref_comparison_block(lst: list[dict], rel_prefix: str) -> str:
    total = len(lst)
    n_room = sum(1 for f in lst if "room" in f["sauna_type"].split())
    n_villa = sum(1 for f in lst if "villa" in f["sauna_type"].split())
    n_priv = sum(1 for f in lst if "private" in f["sauna_type"].split())
    n_water = sum(1 for f in lst if f["water_status"] in ("yes", "chiller"))
    n_loyly = sum(1 for f in lst if f["loyly_status"] == "yes")
    n_outdoor = sum(1 for f in lst if f["outdoor_status"] == "yes")
    n_pair = sum(1 for f in lst if f.get("sauna_pair_ok"))

    elig = [f for f in lst if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    n_u30 = sum(1 for f in elig if PRICE_GROUP.get(f.get("price_band")) == "u30")
    n_mid = sum(1 for f in elig if PRICE_GROUP.get(f.get("price_band")) == "mid")
    n_o50 = sum(1 for f in elig if PRICE_GROUP.get(f.get("price_band")) == "o50")
    n_pconf = sum(1 for f in lst if f.get("price_min") is not None)

    def _chip(attr: str, val: str, label: str, cnt: int) -> str:
        dis = " disabled" if cnt == 0 else ""
        return f'<button type="button" class="chip chip-b2" {attr}="{val}" aria-pressed="false"{dis}>{label}<span class="chip-n">（{cnt}）</span></button>'

    pair_chip = _chip("data-filter-pair", "yes", "サウナ2名同時可", n_pair) if n_pair > 0 else ""

    filter_ui = (
        '<div class="filter-bar pref-filter-b2" role="region" aria-label="施設の絞り込みと並べ替え">\n'
        '<div class="pref-filter-b2__row">'
        '<span class="filter-label">サウナ種別</span>'
        f'<button type="button" class="chip chip-b2 is-active" data-filter-type="all" aria-pressed="true">すべて<span class="chip-n">（{total}）</span></button>'
        + _chip("data-filter-type", "room", "客室内", n_room)
        + _chip("data-filter-type", "villa", "一棟・敷地内専用", n_villa)
        + _chip("data-filter-type", "private", "貸切・プライベート", n_priv)
        + '</div>\n'
        '<div class="pref-filter-b2__row">'
        '<span class="filter-label">設備・条件</span>'
        + _chip("data-filter-water", "yes", "水風呂あり", n_water)
        + _chip("data-filter-loyly", "yes", "ロウリュ可", n_loyly)
        + _chip("data-filter-outdoor", "yes", "外気浴あり", n_outdoor)
        + pair_chip
        + '</div>\n'
        '<div class="pref-filter-b2__row">'
        '<span class="filter-label">価格帯</span>'
        '<button type="button" class="chip chip-b2 is-active" data-filter-pband="all" aria-pressed="true">すべて</button>'
        + _chip("data-filter-pband", "u30", "〜3万円", n_u30)
        + _chip("data-filter-pband", "mid", "3〜5万円", n_mid)
        + _chip("data-filter-pband", "o50", "5万円〜", n_o50)
        + _chip("data-filter-pband", "confirmed", "料金確認済み", n_pconf)
        + '</div>\n'
        '<div class="pref-filter-b2__toolbar">'
        '<div class="pref-view-switch-b2" role="group" aria-label="表示形式の切り替え">'
        '<button type="button" class="view-btn-b2 is-active" data-view-toggle="cards" aria-pressed="true">6軸カードで比較</button>'
        '<button type="button" class="view-btn-b2" data-view-toggle="table" aria-pressed="false">一覧テーブルで比較</button>'
        '</div>'
        '<div class="pref-sort-b2">'
        '<label for="pref-sort-sel">並び替え</label>'
        '<select id="pref-sort-sel" data-filter-sort>'
        '<option value="default">標準（予約リンク・料金確認済み優先）</option>'
        '<option value="price-asc">価格が安い順（確認済み優先）</option>'
        '<option value="price-desc">価格が高い順（確認済み優先）</option>'
        '<option value="spec-rich">サウナ設備の確認数が多い順</option>'
        '<option value="capacity-asc">定員が少ない順（少人数向け優先）</option>'
        '</select>'
        '<button type="button" class="pref-reset-b2" data-clear-all-filters>リセット</button>'
        '</div>'
        '</div>\n'
        '</div>\n'
    )

    cards_html = []
    rows_html = []

    for f in lst:
        slug = f["slug"]
        href = f"{rel_prefix}hotel/{slug}.html"
        pg = PRICE_GROUP.get(f.get("price_band"), "none")
        pconf = "1" if f.get("price_min") is not None else "0"
        pair = "1" if f.get("sauna_pair_ok") else "0"
        couple = "1" if f.get("couple_fit") else "0"

        attrs = (
            f' data-fac-item'
            f' data-slug="{slug}"'
            f' data-price-group="{pg}"'
            f' data-price-confirmed="{pconf}"'
            f' data-sauna-type="{esc(f["sauna_type"])}"'
            f' data-water="{f["water_status"]}"'
            f' data-loyly="{f["loyly_status"]}"'
            f' data-outdoor="{f["outdoor_status"]}"'
            f' data-pair="{pair}"'
            f' data-couple="{couple}"'
            f' data-spec-score="{f["spec_confirmed_score"]}"'
        )
        if f.get("price_min") is not None and f.get("price_budget_eligible", True):
            attrs += f' data-price-min="{int(f["price_min"])}"'
        if f.get("capacity_max"):
            attrs += f' data-capacity="{int(f["capacity_max"])}"'

        def _dd(val: str) -> str:
            cls = ' class="is-unconfirmed"' if val == "確認中" else ""
            return f"<dd{cls}>{esc(val)}</dd>"

        def _td(val: str) -> str:
            cls = ' class="is-unconfirmed"' if val == "確認中" else ""
            return f"<td{cls}>{esc(val)}</td>"

        place_tag = esc(f["sauna_place_label"])
        a8_url = f.get("agoda_a8_url", "")
        ota_link = (
            f'<a class="pref-card-b2__ota" href="{a8_url}" target="_blank" rel="sponsored noopener">Agodaで空室を確認 ↗</a>'
            if a8_url
            else ""
        )

        card = (
            f'<article class="pref-card-b2"{attrs}>'
            f'<div class="pref-card-b2__head">'
            f'<span class="pref-card-b2__place">{place_tag}</span>'
            f'<h3><a href="{href}">{esc(f["name"])}</a></h3>'
            f'<p class="pref-card-b2__loc">{esc(f["location"])}</p>'
            f'<p class="pref-card-b2__room"><span>対象客室：</span>{esc(f["target_room_axis_label"])}</p>'
            f'</div>'
            f'<dl class="pref-spec6-dl">'
            f'<div class="ps6-item"><dt>価格帯</dt>{_dd(f["price_axis_label"])}</div>'
            f'<div class="ps6-item"><dt>サウナ種別</dt>{_dd(f["sauna_axis_label"])}</div>'
            f'<div class="ps6-item"><dt>水風呂</dt>{_dd(f["water_axis_label"])}</div>'
            f'<div class="ps6-item"><dt>ロウリュ</dt>{_dd(f["loyly_axis_label"])}</div>'
            f'<div class="ps6-item"><dt>外気浴</dt>{_dd(f["outdoor_axis_label"])}</div>'
            f'<div class="ps6-item"><dt>定員・2名同時</dt>{_dd(f["capacity_axis_label"])}</div>'
            f'</dl>'
            f'<div class="pref-card-b2__foot">'
            f'<a class="pref-card-b2__more" href="{href}">対象客室とスペックを見る →</a>'
            f'{ota_link}'
            f'</div>'
            f'</article>'
        )
        cards_html.append(card)

        row = (
            f'<tr data-compare-row="{slug}">'
            f'<th scope="row" class="pt6-name"><a href="{href}">{esc(f["name"])}</a>'
            f'<span class="pt6-room">対象：{esc(f["target_room_axis_label"])}</span></th>'
            f'{_td(f["price_axis_label"])}'
            f'{_td(f["sauna_axis_label"])}'
            f'{_td(f["water_axis_label"])}'
            f'{_td(f["loyly_axis_label"])}'
            f'{_td(f["outdoor_axis_label"])}'
            f'{_td(f["capacity_axis_label"])}'
            f'</tr>'
        )
        rows_html.append(row)

    block = (
        '<!-- agy-b2-pref-compare:start -->\n'
        '<div class="pref-compare-root-b2" data-filter-root data-view-mode="cards">\n'
        + filter_ui
        + '<p class="filter-status" data-filter-status aria-live="polite"></p>\n'
        + '<div class="pref-empty-b2" data-filter-empty hidden>'
          '<p>選択した条件にすべて一致する宿はこのエリアでは確認できていません。<span data-filter-empty-hint></span></p>'
          '<p><button type="button" data-clear-all-filters>条件をすべて解除する</button></p>'
          '</div>\n'
        + '<div class="pref-cards-grid-b2" data-view-pane="cards">\n'
        + "\n".join(cards_html)
        + '\n</div>\n'
        + '<div class="table-wrap pref-table-wrap-b2" data-view-pane="table">\n'
        + '<table class="compare pref-compare-table-b2">'
          '<thead><tr>'
          '<th scope="col">施設名・対象客室</th>'
          '<th scope="col">価格帯</th>'
          '<th scope="col">サウナ種別</th>'
          '<th scope="col">水風呂</th>'
          '<th scope="col">ロウリュ</th>'
          '<th scope="col">外気浴</th>'
          '<th scope="col">定員・2名同時</th>'
          '</tr></thead>'
          '<tbody data-compare-tbody>\n'
        + "\n".join(rows_html)
        + '\n</tbody></table>\n</div>\n'
        + '</div>\n'
        + '<!-- agy-b2-pref-compare:end -->'
    )
    return block


def pref_sort_key(f: dict) -> tuple:
    rank = (
        0 if f.get("has_agoda_a8") and f.get("price_min") is not None
        else 1 if f.get("has_agoda_a8")
        else 2 if f.get("price_min") is not None
        else 3
    )
    return (rank, f["name"])


def update_prefecture_pages(data: dict) -> int:
    facs = data["facilities"]
    changed = 0

    # 1. area/<region>/<pref>.html (全47件)
    for pf in sorted(ROOT.glob("area/*/*.html")):
        area_slug = pf.parent.name
        pref_slug = pf.stem
        pref_jp = SLUG_PREF.get(pref_slug)
        if not pref_jp:
            continue
        lst = sorted(
            [f for f in facs if f["area"] == area_slug and f["prefecture"] == pref_jp],
            key=pref_sort_key,
        )
        if not lst:
            continue

        t = pf.read_text(encoding="utf-8")
        orig = t
        block = build_pref_comparison_block(lst, rel_prefix="../../")

        if "<!-- agy-b2-pref-compare:start -->" in t:
            t = re.sub(
                r"<!-- agy-b2-pref-compare:start -->.*?<!-- agy-b2-pref-compare:end -->(?:\s*</div>)?",
                lambda _: block,
                t,
                count=1,
                flags=re.S,
            )
        else:
            # <div data-filter-root> ... </div>\n</div> を丸ごと置換
            t = re.sub(
                r'<div data-filter-root>.*?<div class="grid">.*?</div>\s*</div>',
                lambda _: block,
                t,
                count=1,
                flags=re.S,
            )

        if "../../filter.js" not in t:
            t = t.replace('<script src="../../motion.js" defer></script>', '<script src="../../motion.js" defer></script><script src="../../filter.js" defer></script>')

        if t != orig:
            pf.write_text(t, encoding="utf-8")
            changed += 1

    # 2. 単一県地方トップ (area/hokkaido.html, area/okinawa.html) も canonical 都道府県ページとして同期
    for area_slug, pref_jp in [("hokkaido", "北海道"), ("okinawa", "沖縄県")]:
        ap = ROOT / "area" / f"{area_slug}.html"
        if not ap.exists():
            continue
        lst = sorted(
            [f for f in facs if f["area"] == area_slug and f["prefecture"] == pref_jp],
            key=pref_sort_key,
        )
        t = ap.read_text(encoding="utf-8")
        orig = t
        inner_block = build_pref_comparison_block(lst, rel_prefix="../")
        wrapped = (
            f'<!-- phase2-p1-5:start -->'
            f'<section class="area-facs" id="pref-{area_slug}" aria-label="{AREA_NAME[area_slug]}の掲載施設一覧">'
            f'<h2>{AREA_NAME[area_slug]}の掲載施設6軸比較（全{len(lst)}軒）</h2>\n'
            f'{inner_block}\n'
            f'</section><!-- phase2-p1-5:end -->'
        )
        if "<!-- phase2-p1-5:start -->" in t:
            t = re.sub(
                r"<!-- phase2-p1-5:start -->.*?<!-- phase2-p1-5:end -->",
                lambda _: wrapped,
                t,
                count=1,
                flags=re.S,
            )
        if "../filter.js" not in t:
            t = t.replace('<script src="../motion.js" defer></script>', '<script src="../motion.js" defer></script><script src="../filter.js" defer></script>')

        if t != orig:
            ap.write_text(t, encoding="utf-8")
            changed += 1

    return changed


# ==============================================================================
# Step 4: 施設個別ページ（/hotel/*.html 全265件）の構成再編
# ==============================================================================
SVG_ICONS = {
    "place": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M3 8.5L10 3l7 5.5V17H3V8.5zm5 8.5v-5h4v5"/></svg>',
    "loyly": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M7 15c-1.5-2.5 1.5-4 .5-6.5-.7-1.6-1.5-2.3-1-4M11 15c-1.5-2.5 1.5-4 .5-6.5-.7-1.6-1.5-2.3-1-4M15 15c-1.2-2 1.2-3.2.4-5.2"/></svg>',
    "water": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M10 3.2c2.8 3.6 5 6.2 5 8.8a5 5 0 0 1-10 0c0-2.6 2.2-5.2 5-8.8z"/></svg>',
    "outdoor": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M3 9h10.5a2.5 2.5 0 1 0-2.2-3.7M3 12.5h12.5a2 2 0 1 1-1.8 2.9M3 16h7"/></svg>',
    "pair": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><circle cx="7.5" cy="6.8" r="2.3" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="13" cy="7.3" r="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="M3.5 16c0-2.4 1.8-4 4-4s4 1.6 4 4M12 16c.2-1.9 1.5-3.3 3.3-3.3 1.2 0 2.2.7 2.7 1.8"/></svg>',
    "room": '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><rect x="3.5" y="4.5" width="13" height="11" rx="1.8" fill="none" stroke="currentColor" stroke-width="1.7"/><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M7 9.5h6M7 12.5h4"/></svg>',
}


def build_hotel_spec6_panel(f: dict) -> str:
    """ファーストビュー（H1直下）のサウナスペック早見パネルを生成する（確認済み軸のみ表示、2軸未満は非表示）。"""
    def _ok(val: str, st: str | None = None) -> bool:
        v = (val or "").strip()
        if not v or (st is not None and st == "unknown"):
            return False
        return ("確認中" not in v) and ("未確認" not in v)

    pair_parts: list[str] = []
    if f.get("sauna_pair_ok"):
        pair_parts.append("サウナ2名同時利用可")
    swim = (f.get("swimwear_note") or "").strip()
    if swim and "確認中" not in swim and "未確認" not in swim:
        pair_parts.append(swim)
    pair_val = "・".join(pair_parts)

    axes = [
        ("place", "設置形態", f.get("sauna_place_label", ""), _ok(f.get("sauna_place_label", ""))),
        ("loyly", "ロウリュ", f.get("loyly_axis_label", ""), _ok(f.get("loyly_axis_label", ""), f.get("loyly_status"))),
        ("water", "水風呂", f.get("water_axis_label", ""), _ok(f.get("water_axis_label", ""), f.get("water_status"))),
        ("outdoor", "外気浴", f.get("outdoor_axis_label", ""), _ok(f.get("outdoor_axis_label", ""), f.get("outdoor_status"))),
        ("pair", "2人利用・衣類", pair_val, _ok(pair_val)),
        ("room", "対象客室条件", f.get("target_room_axis_label", ""), _ok(f.get("target_room_axis_label", ""))),
    ]
    badges = []
    for icon_key, label, val, is_ok in axes:
        if not is_ok:
            continue
        badges.append(
            f'<div class="hs6-badge">'
            f'<span class="hs6-badge__head">{SVG_ICONS[icon_key]}<span class="hs6-badge__k">{esc(label)}</span></span>'
            f'<strong class="hs6-badge__v">{esc(val)}</strong>'
            f'</div>'
        )
    if len(badges) < 2:
        return "<!-- agy-b2-spec6:start --><!-- agy-b2-spec6:end -->"
    return (
        "<!-- agy-b2-spec6:start -->"
        f'<section class="hotel-spec6-panel hotel-spec6-panel--c{len(badges)}" data-spec-visual data-spec6-panel aria-label="サウナスペック早見パネル">'
        '<div class="hotel-spec6-grid">'
        + "".join(badges)
        + "</div></section>"
        "<!-- agy-b2-spec6:end -->"
    )



def score_scene_stage(txt: str) -> int:
    """既存の文章・箇条書きを『到着(0) → サウナ(1) → 水風呂(2) → 外気浴(3) → ととのう・滞在(4)』へ並べる順序スコア。"""
    t = strip_tags(txt)
    has_access = bool(re.search(r"(徒歩\d|車で(?:約)?\d|空港|駅から|ICから|チェックイン|交差点|立地|拠点|無料送迎|古書店巡り)", t))
    has_water = bool(re.search(r"(水風呂|チラー|冷水|アイスバス|cold plunge|湧水|湧き水|地下水|天然水|水深\d|氷の提供|氷で温度|琵琶湖を水風呂|湖に飛び込む|プールへ飛び込)", t))
    has_outdoor = bool(re.search(r"(外気浴|インフィニティチェア|ととのい(?:椅子|チェア|スペース)|リクライニングチェア|ウッドデッキ|バルコニー|海風|山の空気|夕日が見え)", t))
    has_sauna = bool(re.search(r"(\d+℃|ロウリュ|ストーブ|HARVIA|HUUM|iki|薪|バレル|フィンランド|スチーム|ミスト|アースバッグ|アロマ|蒸気|竹炭|岩盤サウナ)", t))
    has_after = bool(re.search(r"(完結|往復|動線|二段構え|モール温泉|大浴場|オールインクルーシブ|好きな時間|24時間|比べ|両極|選択肢)", t))

    if has_access and not (has_sauna or has_water or has_outdoor):
        return 0  # 到着・立地
    if has_sauna and not has_water and not has_outdoor:
        return 1  # サウナ・熱
    if has_water and not has_outdoor:
        return 2  # 水風呂
    if has_outdoor and not has_sauna:
        return 3  # 外気浴・休憩
    if has_sauna and (has_water or has_outdoor):
        return 2  # サウナ→水風呂→外気浴の一連
    if has_after:
        return 4  # ととのう・余韻
    return 0  # 導入・建物の佇まい


def content_tokens(txt: str) -> set[str]:
    """重複判定用の内容語（2文字以上の漢字・カタカナ・英数字列）集合を抽出する。"""
    clean = strip_tags(txt)
    clean = re.sub(r"(公式(?:サイト|発表|予約|ページ|表記)?|運営(?:会社|発表)?|明記|確認済み|確認でき[たて]|案内していま[すし])", "", clean)
    toks = set(re.findall(r"[一-龥]{2,}|[ァ-ヶー]{2,}|[A-Za-z0-9]+(?:\.[0-9]+)?(?:℃|㎡|室|棟|名|分)?", clean))
    return {x for x in toks if x not in ("サウナ", "プライベートサウナ", "客室サウナ", "客室", "ホテル", "ヴィラ", "タイプ", "利用", "対象", "部屋")}


def is_redundant_against(sent_plain: str, pool_texts: list[str]) -> bool:
    stoks = content_tokens(sent_plain)
    if not stoks:
        return True
    pool_toks: set[str] = set()
    for p in pool_texts:
        pool_toks |= content_tokens(p)
    if not pool_toks:
        return False
    overlap = len(stoks & pool_toks) / len(stoks)
    return overlap >= 0.75 and len(stoks) <= 9


def deduplicate_and_order_scene(lead_inner_html: str, feature_h2: str, ol_inner_html: str, stay_para_html: str | None) -> str:
    """既存ページ内の確認済み文章のみを使い、重複を解消して『到着→サウナ→水風呂→外気浴→ととのう』の場面ブロックに再構成する。"""
    # 1. <ol><li> の抽出・純粋な価格監査メモ項目の除去・ステージ順ソート
    raw_lis = [x.strip() for x in re.findall(r"<li[^>]*>(.*?)</li>", ol_inner_html, re.S) if x.strip()]
    filtered_lis: list[str] = []
    for li in raw_lis:
        plain = strip_tags(li)
        if len(raw_lis) > 1 and re.search(
            r"^(?:公式予約で価格確認済み|価格が公式に明示されている|公式タイトルでの明示|公式予約ページの設備欄で確認)。",
            plain,
        ):
            continue
        filtered_lis.append(li)
    if not filtered_lis:
        filtered_lis = raw_lis

    scored_lis = sorted(
        [(score_scene_stage(li), idx, li) for idx, li in enumerate(filtered_lis)],
        key=lambda x: (x[0], x[1]),
    )
    ordered_lis = [x[2] for x in scored_lis]
    ol_plain_list = [strip_tags(x) for x in ordered_lis]

    # 2. リード文を文単位に分解し、スペック表および <ol> との重複文を整理（最低1文は必ず維持）
    # インライン <strong> 等を保持しつつ句点で分割
    raw_sents = [s.strip() for s in re.split(r"(?<=。)\s*", lead_inner_html.strip()) if s.strip()]
    processed_sents: list[str] = []
    for s in raw_sents:
        sp = strip_tags(s)
        # 価格のみの繰り返し文（スペック表「料金／価格」と重複）
        if re.match(r"^(?:価格は|料金は|宿泊料は)[^。]+。?$", sp):
            continue
        # 内部メタ文
        if "住所まで公式に出ているので" in sp:
            continue
        # 「サウナが付くのは〇〇で、〜」の冗長な対象客室前置きを自然な場面文へ整理（新しい事実の追加なし）
        if re.match(r"^サウナが付くのは[^、]{2,42}で、", sp):
            trimmed = re.sub(r"^サウナが付くのは(?:<[^>]+>)*[^、]{2,42}(?:<[^>]+>)*で、", "", s).strip()
            if len(strip_tags(trimmed)) >= 14:
                s = trimmed
                sp = strip_tags(s)
        # 「公式サイトは『サウナ→水風呂→外気浴』の流れを部屋で完結できると案内しています。」の伝聞重複整理
        s = re.sub(
            r"^公式サイトは(?:<strong>)?「([^」]+)」(?:</strong>)?の流れを部屋で完結できると案内しています。",
            r"部屋のなかで<strong>\1</strong>の流れがそのまま完結します。",
            s,
        )
        sp = strip_tags(s)
        processed_sents.append(s)

    if not processed_sents:
        processed_sents = raw_sents

    # スペック表の「対象客室」だけを述べる短文や、<ol> と内容語が75%以上重複する文を除去（ただし全消去はしない）
    final_lead_sents: list[str] = []
    for idx, s in enumerate(processed_sents):
        sp = strip_tags(s)
        remaining_possible = len(final_lead_sents) + (len(processed_sents) - idx - 1)
        is_pure_room_decl = bool(
            re.match(r"^(?:サウナが付くのは、?|対象は、?)[^。]{2,48}です。$", sp)
            and not re.search(r"(オーシャンビュー|最上階|古民家|別荘|一棟まるごと|犬と泊まれる)", sp)
        )
        if remaining_possible >= 1 and (is_pure_room_decl or is_redundant_against(sp, ol_plain_list)):
            continue
        # 残った冒頭対象宣言は場面の導入語へ軽く整える（事実不変）
        s = re.sub(r"^サウナが付くのは、?", "滞在の舞台は", s)
        s = re.sub(r"^対象は、?", "滞在の舞台は", s)
        final_lead_sents.append(s)

    if not final_lead_sents:
        # リード文全体が <ol> と完全重複していた場合（例: 9hotel-tenjin 等）：
        # stay_para があればそれを導入リードに昇格、無ければ先頭1文のみ簡潔に残し <ol> 側の重複 li を削る
        if stay_para_html and strip_tags(stay_para_html):
            final_lead_sents = [stay_para_html.strip()]
            stay_para_html = None
        else:
            lead0 = re.sub(r"^サウナが付くのは、?", "滞在の舞台は", processed_sents[0])
            lead0 = re.sub(r"^対象は、?", "滞在の舞台は", lead0)
            final_lead_sents = [lead0]
            # 採用した lead0 と完全重複する li があれば <ol> 側から除外（最低1件は残す）
            dedup_lis = [li for li in ordered_lis if not is_redundant_against(strip_tags(li), [strip_tags(lead0)])]
            if dedup_lis:
                ordered_lis = dedup_lis

    # リード文も到着→サウナ→水風呂→外気浴の順になるよう安定ソート
    scored_lead = sorted(
        [(score_scene_stage(s), idx, s) for idx, s in enumerate(final_lead_sents)],
        key=lambda x: (x[0], x[1]),
    )
    lead_joined = "".join(x[2] for x in scored_lead)

    stay_block = ""
    if stay_para_html and strip_tags(stay_para_html):
        stay_plain = strip_tags(stay_para_html)
        if not is_redundant_against(stay_plain, [strip_tags(lead_joined)] + [strip_tags(x) for x in ordered_lis]):
            stay_block = f'\n<p class="scene-stay-b2">{stay_para_html.strip()}</p>'

    li_joined = "\n".join(f"<li>{li}</li>" for li in ordered_lis)
    return (
        f'<section class="hotel-scene-b2" data-scene-flow>'
        f'<p class="lead">{lead_joined}</p>\n'
        f'<h2>{feature_h2}</h2>\n'
        f'<ol class="scene-flow-b2">\n{li_joined}\n</ol>'
        f'{stay_block}'
        f'</section>'
    )


def linkify_related_links(rel_block: str) -> str:
    """関連リンク内の公式URLをASCII URI許容文字のみでリンク化し、全角括弧等のhref混入を修復・防止する（冪等）。"""
    def _repair_existing(am: re.Match) -> str:
        pre, href_val, post, inner = am.group(1), am.group(2), am.group(3), am.group(4)
        if not any(ord(ch) > 127 for ch in href_val):
            return am.group(0)
        mm = re.match(r"^(https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+)(.*)$", href_val, re.S)
        if mm:
            clean_url, leaked = mm.group(1), mm.group(2)
            new_inner = inner.replace(leaked, "", 1) if leaked in inner else inner
            new_inner = re.sub(r"\s+↗", " ↗", new_inner)
            return f'<a{pre}href="{clean_url}"{post}>{new_inner}</a>{leaked}'
        return re.sub(r"\s*↗\s*$", "", re.sub(r"<[^>]+>", "", inner)).strip()

    rel_block = re.sub(
        r'<a(\b[^>]*?\s)href="([^"]*)"([^>]*)>(.*?)</a>',
        _repair_existing,
        rel_block,
        flags=re.S,
    )

    def _repl(m: re.Match) -> str:
        prefix = m.group(1).strip()
        url = m.group(2).strip()
        tail = m.group(3) or ""
        return f'<li>{prefix}: <a href="{url}" target="_blank" rel="noopener">{url} ↗</a>{tail}</li>'

    return re.sub(
        r"<li>(公式サイト|公式予約ページ|公式発表ページ|公式ページ|公式):\s*(https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+)([^<]*)</li>",
        _repl,
        rel_block,
    )



FEATURE_H2_SET = {
    "注目すべきポイント",
    "この宿の見どころ",
    "宿の個性",
    "サウナまわりの魅力",
    "滞在の楽しみ",
    "ここがいい",
    "気になるところ",
    "部屋でととのう時間",
}


def dedupe_same_pref_against_same_area(same_pref_raw: str, same_area_raw: str, self_filename: str = "") -> str:
    """既存の『同じエリアのサウナ付き客室』リストと重複する宿を .same-pref-hotels から除去（空ならセクションごと除去）。"""
    if not same_pref_raw:
        return ""
    area_fns: set[str] = set()
    if self_filename:
        area_fns.add(self_filename)
    for _href in re.findall(r'href=["\']([^"\']+)["\']', same_area_raw or "", re.I):
        _fn = Path(_href.split("#")[0].split("?")[0]).name
        if _fn:
            area_fns.add(_fn)
    _ul_m = re.search(r"<ul[^>]*>(.*?)</ul>", same_pref_raw, re.S | re.I)
    if not _ul_m:
        return ""
    _kept: list[str] = []
    _seen: set[str] = set()
    for _li_m in re.finditer(r"<li\b[^>]*>.*?</li>", _ul_m.group(1), re.S | re.I):
        _li = _li_m.group(0)
        _hm = re.search(r'href=["\']([^"\']+)["\']', _li, re.I)
        _fn = Path(_hm.group(1).split("#")[0].split("?")[0]).name if _hm else ""
        if _fn and (_fn in area_fns or _fn in _seen):
            continue
        if _fn:
            _seen.add(_fn)
        _kept.append(_li)
    if not _kept:
        return ""
    return (
        "<!-- agy-r5-same-pref:start -->"
        '<section class="same-pref-hotels" data-same-pref>'
        "<h2>同じ都道府県の他のサウナ付きの宿</h2>"
        f'<ul>{"".join(_kept)}</ul>'
        "</section>"
        "<!-- agy-r5-same-pref:end -->"
    )


def restructure_hotel_page(hp: Path, fac: dict) -> bool:
    t = hp.read_text(encoding="utf-8")
    orig = t

    m_main = re.search(r"(<main[^>]*>)(.*?)(</main>)", t, re.S)
    if not m_main:
        return False
    main_open, body, main_close = m_main.group(1), m_main.group(2), m_main.group(3)

    # 既存の B2 生成6軸パネルがあれば一旦除去して再生成に備える
    body = re.sub(r"<!-- agy-b2-spec6:start -->.*?<!-- agy-b2-spec6:end -->\s*", "", body, flags=re.S)

    # 1. ファーストビュー固定要素の抽出
    crumb_m = re.search(r'<nav class="crumb"[^>]*>.*?</nav>', body, re.S)
    h1_m = re.search(r"<h1>.*?</h1>", body, re.S)
    price_line_m = re.search(r'<p class="price-line">.*?</p>', body, re.S)
    meta_pr_m = re.search(r'<p class="meta">※この記事はアフィリエイト広告を含みます。</p>', body, re.S)

    if not (crumb_m and h1_m):
        return False

    # 2. 場面描写の材料抽出（既存ページ内テキストのみ）
    lead_m = re.search(r'<p class="lead">(.*?)</p>', body, re.S)
    if not lead_m:
        return False

    feat_m = None
    for h2_title in FEATURE_H2_SET:
        fm = re.search(rf"<h2>({re.escape(h2_title)})</h2>\s*<ol[^>]*>(.*?)</ol>", body, re.S)
        if fm:
            feat_m = fm
            break
    if not feat_m:
        return False

    stay_m = re.search(r"<h2>スペックから読み解く滞在のポイント</h2>\s*<p[^>]*>(.*?)</p>", body, re.S)
    if not stay_m:
        stay_m = re.search(r'<p class="scene-stay-b2">(.*?)</p>', body, re.S)
    stay_html = stay_m.group(1) if stay_m else None

    # 3. 客室タイプの違い（richmond-sendai 等、存在する場合のみ保全）
    room_diff_m = re.search(r"(<h2>客室タイプの違い</h2>.*?)(?=<h2>|<section|<!--|$)", body, re.S)
    room_diff_block = room_diff_m.group(1).strip() if room_diff_m else ""

    # 4. スペック表＋カップル確認表示の抽出
    spec_m = re.search(r"<h2>スペック</h2>\s*(<table class=\"spec\">.*?</table>)", body, re.S)
    if not spec_m:
        return False
    couple_m = re.search(r'<p class="couple-confirm"[^>]*>.*?</p>', body, re.S)

    # 5. 注意点セクションの抽出
    caution_m = re.search(r"(<h2>注意点</h2>\s*<ul[^>]*>.*?</ul>)", body, re.S)
    caution_block = caution_m.group(1).strip() if caution_m else ""

    # 6. 予約導線（room-confirm + cta-slot + cta-price-note）を1セットに集約し後半へ配置
    #    下部の cta-slot を優先採用（上下ともアフィリURL集合は完全一致を確認済み）
    room_confirms = re.findall(r'<div class="room-confirm"[^>]*>.*?</div>', body, re.S)
    def _extract_balanced_divs(src: str, cls_name: str) -> list[str]:
        res_divs: list[str] = []
        for m_d in re.finditer(rf'<div class="{re.escape(cls_name)}"[^>]*>', src):
            pos, depth = m_d.end(), 1
            for tok_m in re.finditer(r"(</div\s*>|<div\b[^>]*>)", src[pos:], re.I):
                if tok_m.group(1).lower().startswith("</div"):
                    depth -= 1
                    if depth == 0:
                        res_divs.append(src[m_d.start() : pos + tok_m.end()])
                        break
                else:
                    depth += 1
        return res_divs
    cta_slots = [c for c in _extract_balanced_divs(body, "cta-slot") if "準備中" not in c]
    price_notes = re.findall(r'<p class="cta-price-note"[^>]*>.*?</p>', body, re.S)

    room_confirm_block = room_confirms[-1] if room_confirms else ""
    cta_slot_block = cta_slots[-1] if cta_slots else ""
    price_note_block = price_notes[0] if price_notes else ""

    # 7. 下部回遊セクション（area-agoda / 同じエリア / 関連リンク）
    area_agoda_m = re.search(r'<section class="card area-agoda"[^>]*>.*?</section>', body, re.S)
    same_pref_m = re.search(r"((?:<!-- agy-r5-same-pref:start -->\s*)?<section\b[^>]*class=\"[^\"]*\bsame-pref-hotels\b[^\"]*\"[^>]*>.*?</section>(?:\s*<!-- agy-r5-same-pref:end -->)?)", body, re.S)
    same_area_m = re.search(r"(<h2>同じエリアのサウナ付き客室</h2>\s*<ul>.*?</ul>)", body, re.S)
    rel_links_m = re.search(r"(<h2>関連リンク</h2>\s*<ul>.*?</ul>)", body, re.S)

    if not rel_links_m:
        return False

    # 8. 新構成の組み立て：
    #    パンくず → H1 → (価格帯行) → PR表記 → 6軸サウナスペック視覚パネル
    #    → 場面描写（到着→サウナ→水風呂→外気浴→ととのう）
    #    → (客室タイプの違い) → スペック → 注意点 → CTA（予約導線） → 下部回遊・関連リンク
    spec6_panel = build_hotel_spec6_panel(fac)
    scene_section = deduplicate_and_order_scene(
        lead_m.group(1),
        feat_m.group(1),
        feat_m.group(2),
        stay_html,
    )
    rel_links_block = linkify_related_links(rel_links_m.group(1).strip())

    parts = [
        crumb_m.group(0),
        h1_m.group(0),
    ]
    if price_line_m:
        parts.append(price_line_m.group(0))
    if has_affiliate_link_in_page(t):
        parts.append(meta_pr_m.group(0) if meta_pr_m else '<p class="meta">※この記事はアフィリエイト広告を含みます。</p>')
    parts.append(spec6_panel)
    parts.append(scene_section)
    if room_diff_block:
        parts.append(room_diff_block)
    parts.append(f"<h2>スペック</h2>\n{spec_m.group(1)}")
    if couple_m:
        parts.append(couple_m.group(0))
    if caution_block:
        parts.append(caution_block)

    cta_group = [x for x in (room_confirm_block, cta_slot_block, price_note_block) if x]
    if cta_group:
        parts.append('<section class="hotel-cta-b2" id="reserve" aria-label="予約と対象客室の確認">\n' + "\n".join(cta_group) + "\n</section>")

    if area_agoda_m:
        parts.append(area_agoda_m.group(0))
    if same_pref_m:
        _deduped_sp = dedupe_same_pref_against_same_area(
            same_pref_m.group(1).strip(),
            same_area_m.group(1) if same_area_m else '',
            hp.name,
        )
        if _deduped_sp:
            parts.append(_deduped_sp)
    if same_area_m:
        parts.append(same_area_m.group(1).strip())
    parts.append(rel_links_block)

    new_main = main_open + "\n" + "\n".join(parts) + "\n" + main_close
    new_t = t[:m_main.start()] + new_main + t[m_main.end():]

    if new_t != orig:
        hp.write_text(new_t, encoding="utf-8")
        return True
    return False


# ==============================================================================
# Step 5: style.css 末尾への新規クラスCSS追記（既存クラスの上書き事故回避）
# ==============================================================================
PASS_B2_CSS = """/* agy-pass-b2:start */
/* ============================================================
   agy Pass B2 (2026-12-08):
   - 都道府県ページ 6軸スペック比較カード／テーブル＆フィルタUI (.pref-*-b2)
   - 施設個別ページ 6軸サウナスペック視覚パネル＆場面描写→スペック→CTA構成 (.hotel-*-b2 / .hs6-*)
   - 新規クラス名のみを使用し、既存クラスの上書きを回避
   ============================================================ */

/* --- 検索ページ追加設備フィルタ行 --- */
.filter-row-specs-b2{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:8px;
}

/* --- 都道府県ページ: フィルタ・並べ替えバー --- */
.pref-compare-root-b2{
  margin:20px 0 32px;
}
.pref-filter-b2{
  display:flex;
  flex-direction:column;
  gap:10px;
  padding:16px;
  background:var(--surface,#fffdf8);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
}
.pref-filter-b2__row{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:8px;
}
.pref-filter-b2__row .filter-label{
  min-width:5.8em;
  font-size:13.5px;
  font-weight:700;
  color:var(--ink,#2b211a);
}
.chip-b2[disabled]{
  opacity:.46;
  cursor:not-allowed;
}
.pref-filter-b2__toolbar{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  padding-top:10px;
  margin-top:2px;
  border-top:1px solid var(--line,#e0d2ba);
}
.pref-view-switch-b2{
  display:inline-flex;
  flex-wrap:wrap;
  gap:6px;
}
.view-btn-b2{
  font:inherit;
  font-size:13.5px;
  font-weight:700;
  min-height:44px;
  padding:8px 14px;
  background:var(--bg,#f7f1e5);
  color:var(--ink,#2b211a);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
  cursor:pointer;
}
.view-btn-b2.is-active{
  background:var(--accent,#9e4709);
  border-color:var(--accent,#9e4709);
  color:#fff;
}
.pref-sort-b2{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:8px;
}
.pref-sort-b2 label{
  font-size:13.5px;
  font-weight:700;
  color:var(--ink,#2b211a);
}
.pref-sort-b2 select{
  font:inherit;
  font-size:14px;
  min-height:44px;
  padding:8px 12px;
  background:var(--surface,#fffdf8);
  color:var(--ink,#2b211a);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
}
.pref-reset-b2{
  font:inherit;
  font-size:13.5px;
  font-weight:600;
  min-height:44px;
  padding:8px 14px;
  background:transparent;
  color:var(--accent-deep,#7a3906);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
  cursor:pointer;
}
.pref-reset-b2:hover{
  background:var(--accent-soft,#f3e5cc);
}

/* 表示モード切り替え（JS有効時） */
.pref-compare-root-b2[data-view-mode="cards"] [data-view-pane="table"]{
  display:none;
}
.pref-compare-root-b2[data-view-mode="table"] [data-view-pane="cards"]{
  display:none;
}

/* --- 都道府県ページ: 6軸スペック比較カード --- */
.pref-cards-grid-b2{
  display:grid;
  grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));
  gap:16px;
  margin-top:14px;
}
.pref-card-b2{
  display:flex;
  flex-direction:column;
  justify-content:space-between;
  background:var(--surface,#fffdf8);
  border:1px solid var(--line,#e0d2ba);
  border-top:3px solid var(--accent,#9e4709);
  border-radius:4px;
  padding:18px;
}
.pref-card-b2__head h3{
  font-family:var(--serif);
  font-size:18px;
  line-height:1.4;
  margin:8px 0 6px;
}
.pref-card-b2__head h3 a{
  color:var(--ink,#2b211a);
  text-decoration:none;
}
.pref-card-b2__head h3 a:hover{
  color:var(--accent,#9e4709);
  text-decoration:underline;
}
.pref-card-b2__place{
  display:inline-block;
  font-size:13px;
  font-weight:700;
  padding:3px 10px;
  background:var(--accent-soft,#f3e5cc);
  color:var(--accent-deep,#7a3906);
  border:1px solid var(--line,#e0d2ba);
  border-radius:3px;
}
.pref-card-b2__loc{
  font-size:13.5px;
  color:var(--muted,#68584b);
  margin:0 0 6px;
  line-height:1.5;
}
.pref-card-b2__room{
  font-size:13.5px;
  color:var(--ink,#2b211a);
  background:var(--bg,#f7f1e5);
  padding:6px 10px;
  border-radius:3px;
  margin:0 0 12px;
  line-height:1.5;
}
.pref-card-b2__room span{
  font-weight:700;
  color:var(--accent-deep,#7a3906);
}
.pref-spec6-dl{
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:8px;
  margin:0 0 14px;
}
.ps6-item{
  border:1px solid var(--line,#e0d2ba);
  background:#fffdf8;
  padding:8px 10px;
  border-radius:3px;
}
.ps6-item dt{
  font-size:13px;
  font-weight:700;
  color:var(--muted,#68584b);
  margin:0 0 2px;
}
.ps6-item dd{
  margin:0;
  font-size:13.5px;
  font-weight:600;
  color:var(--ink,#2b211a);
  line-height:1.45;
}
.ps6-item dd.is-unconfirmed,
.pref-compare-table-b2 td.is-unconfirmed{
  color:var(--muted,#68584b);
  font-weight:400;
}
.pref-card-b2__foot{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  padding-top:10px;
  border-top:1px solid var(--line,#e0d2ba);
}
.pref-card-b2__more{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:8px 14px;
  background:var(--accent,#9e4709);
  color:#fff!important;
  font-size:14px;
  font-weight:700;
  border-radius:4px;
  text-decoration:none!important;
}
.pref-card-b2__more:hover{
  background:var(--accent-deep,#7a3906);
}
.pref-card-b2__ota{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:6px 10px;
  font-size:13px;
  font-weight:600;
  color:var(--accent-deep,#7a3906);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
  text-decoration:none;
}
.pref-card-b2__ota:hover{
  background:var(--accent-soft,#f3e5cc);
}

/* --- 都道府県ページ: 6軸比較テーブル --- */
.pref-table-wrap-b2{
  margin-top:14px;
  overflow-x:auto;
}
.pref-compare-table-b2{
  width:100%;
  min-width:760px;
  border-collapse:collapse;
  background:var(--surface,#fffdf8);
}
.pref-compare-table-b2 th,
.pref-compare-table-b2 td{
  padding:10px 12px;
  font-size:13.5px;
  line-height:1.5;
  text-align:left;
  vertical-align:top;
  border-bottom:1px solid var(--line,#e0d2ba);
}
.pref-compare-table-b2 thead th{
  background:var(--bg,#f7f1e5);
  color:var(--ink,#2b211a);
  font-weight:700;
  white-space:nowrap;
}
.pref-compare-table-b2 .pt6-name{
  min-width:210px;
}
.pref-compare-table-b2 .pt6-name a{
  display:inline-flex;
  align-items:center;
  min-height:36px;
  font-weight:700;
  color:var(--accent-deep,#7a3906);
}
.pref-compare-table-b2 .pt6-room{
  display:block;
  font-size:13px;
  font-weight:400;
  color:var(--muted,#68584b);
  margin-top:2px;
}
.pref-empty-b2{
  margin:14px 0;
  padding:16px;
  background:var(--surface,#fffdf8);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
}

/* --- 施設個別ページ: 6軸サウナスペック視覚パネル（ファーストビュー） --- */
.hotel-spec6-panel{
  margin:14px 0 22px;
  padding:14px;
  background:var(--surface,#fffdf8);
  border:1px solid var(--line,#e0d2ba);
  border-left:4px solid var(--accent,#9e4709);
  border-radius:4px;
}
.hotel-spec6-grid{
  display:grid;
  grid-template-columns:repeat(3,minmax(0,1fr));
  gap:10px;
}
.hs6-badge{
  display:flex;
  flex-direction:column;
  gap:4px;
  padding:10px 12px;
  background:var(--bg,#f7f1e5);
  border:1px solid var(--line,#e0d2ba);
  border-radius:4px;
}
.hs6-badge.is-unconfirmed{
  background:#faf6ee;
  border-style:dashed;
}
.hs6-badge__head{
  display:inline-flex;
  align-items:center;
  gap:5px;
  color:var(--accent-deep,#7a3906);
}
.hs6-badge.is-unconfirmed .hs6-badge__head{
  color:var(--muted,#68584b);
}
.hs6-badge__k{
  font-size:13px;
  font-weight:700;
  letter-spacing:.02em;
}
.hs6-badge__v{
  font-size:14px;
  font-weight:700;
  line-height:1.45;
  color:var(--ink,#2b211a);
}
.hs6-badge.is-unconfirmed .hs6-badge__v{
  font-weight:500;
  color:var(--muted,#68584b);
}

/* --- 施設個別ページ: 場面描写・予約導線セクション --- */
.hotel-scene-b2{
  margin:0 0 28px;
}
.scene-flow-b2{
  padding-left:1.35em;
  line-height:1.8;
}
.scene-flow-b2 li{
  margin-bottom:10px;
}
.scene-stay-b2{
  margin:16px 0 0;
  padding:12px 16px;
  background:var(--surface,#fffdf8);
  border-left:3px solid var(--accent,#9e4709);
  line-height:1.8;
}
.hotel-cta-b2{
  margin:28px 0 32px;
}

@media (max-width:768px){
  .hotel-spec6-grid{
    grid-template-columns:repeat(2,minmax(0,1fr));
  }
  .pref-filter-b2__toolbar{
    flex-direction:column;
    align-items:stretch;
  }
  .pref-sort-b2 select{
    flex:1 1 auto;
  }
}
@media (max-width:480px){
  .pref-spec6-dl{
    grid-template-columns:1fr;
  }
  .hotel-spec6-grid{
    grid-template-columns:1fr;
  }
}
/* agy-pass-b2:end */
"""


def update_style_css() -> bool:
    sp = ROOT / "style.css"
    t = sp.read_text(encoding="utf-8")
    orig = t
    if "/* agy-pass-b2:start */" in t:
        t = re.sub(r"/\* agy-pass-b2:start \*/.*?/\* agy-pass-b2:end \*/\n?", lambda _: PASS_B2_CSS, t, flags=re.S)
    else:
        t = t.rstrip() + "\n\n" + PASS_B2_CSS
    if t != orig:
        sp.write_text(t, encoding="utf-8")
        return True
    return False


# ==============================================================================
# メイン実行＆安全検証
# ==============================================================================
def main() -> int:
    # 事前スナップショット（アフィリエイトURL集合・a8mat・キーフレーズ保全確認用）
    target_htmls = (
        sorted((ROOT / "hotel").glob("*.html"))
        + sorted(ROOT.glob("area/*/*.html"))
        + [ROOT / "area" / "hokkaido.html", ROOT / "area" / "okinawa.html", ROOT / "search" / "index.html", ROOT / "index.html"]
    )
    before_aff: dict[Path, set[str]] = {}
    before_a8: dict[Path, bool] = {}
    for p in target_htmls:
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            before_aff[p] = extract_affiliate_url_set(txt)
            before_a8[p] = A8MAT in txt

    # 1. facilities.json の既存確認済み6軸データ統合
    data = enrich_facilities_json()
    fac_map = {f["slug"]: f for f in data["facilities"]}

    # 2. filter.js と search/index.html の拡張
    fjs_changed = update_filter_js()
    search_changed = update_search_page(data)

    # 3. 都道府県ページの6軸スペック比較カード／テーブル＆フィルタ刷新
    pref_changed = update_prefecture_pages(data)

    # 4. 施設個別ページ全265件の構成再編
    hotel_changed = 0
    for hp in sorted((ROOT / "hotel").glob("*.html")):
        slug = hp.stem
        fac = fac_map.get(slug)
        if not fac:
            continue
        if restructure_hotel_page(hp, fac):
            hotel_changed += 1

    # 5. style.css 追記
    css_changed = update_style_css()

    # 事後保全アサーション（アフィリエイトURL集合・a8mat・キーフレーズ）
    violations: list[str] = []
    for p in target_htmls:
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        after_urls = extract_affiliate_url_set(txt)
        if after_urls != before_aff[p]:
            violations.append(f"{p.relative_to(ROOT)}: アフィリエイトURL集合が変化 before={len(before_aff[p])} after={len(after_urls)}")
        if (A8MAT in txt) != before_a8[p]:
            violations.append(f"{p.relative_to(ROOT)}: a8mat 保全違反")

    idx_txt = (ROOT / "index.html").read_text(encoding="utf-8")
    design_txt = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
    if KEYPHRASE not in idx_txt or KEYPHRASE not in design_txt:
        violations.append("キーフレーズ保全違反")

    if violations:
        for v in violations:
            print("ERROR:", v, file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "facilities_enriched": len(data["facilities"]),
                "filter_js_updated": fjs_changed,
                "search_updated": search_changed,
                "pref_pages_updated": pref_changed,
                "hotel_pages_updated": hotel_changed,
                "style_css_updated": css_changed,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
