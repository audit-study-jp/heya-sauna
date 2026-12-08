#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply-agy-pass-b1.py — サウなお宿 agy Pass B1 実装パッチスクリプト（冪等）

実装内容:
■5. 数値矛盾と内部メモ露出の是正（全ページ機械スキャン）
  - トップページ（index.html）の「料金確認83軒」と予算内訳（60軒 = 8 + 15 + 37）の不整合を
    facilities.json の実数（price_confirmed / price_budget_eligible）に合わせて是正。
    build-budget.py のトップ予算セクション生成テンプレートも同期。
  - 記事・特集・地方ページ・トップ記事カード・英語版トップに残る古い軒数（北海道20軒、東北17軒、
    四国15軒・香川7軒、中国県別内訳、海が見える宿19軒、熱海4軒、富士五湖6軒、週末ガイド265軒、
    47都道府県）を現在の実数に同期。
  - 「補欠掲載」「（公式予約エンジンのプラン一覧）」「（運営の公式物件一覧表示）」「（運営会社公式発表の客室情報表）」
    「（ヒルトン公式サイト）」「表示が正本です」「根拠」「空白県」等の内部調査メモ・作業メモ文言、
    廃止済み比較表への言及、施設ページの括弧切れ（room-confirm / spec-visual）を全ページスキャンで除去・是正。

■6. 可読性・使いやすさ
  - スマホ表示を含む最小文字サイズを 13px 以上に引き上げ（style.css の 11〜12.5px / .7〜.78em 指定を是正）。
  - アクセント色・ミュート色のコントラストを WCAG AA（4.5:1 以上）へ改善（ライトテーマ背景 #f7f1e5 の世界観を
    維持した濃度調整: --accent #9e4709 [対#f7f1e5 5.56:1 / 対白文字ボタン 6.25:1]、
    --accent-deep #7a3906、--muted #68584b [対#f7f1e5 6.05:1]、暗背景ヒーロー上のゴーストボタン視認性も改善）。
  - 都道府県リンク（.region-prefs a / .pref-jump a）や主要リンクのタップ領域を 44px 以上に確保。

制約遵守:
  - 冪等（何度再実行しても同一結果になり壊れない）
  - a8mat 文字列「4BGK7W+GFT3SY+4X1W+BW8O2」および全アフィリエイトリンク URL は一切変更しない
  - DESIGN.md のキーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更しない
  - 価格・施設情報は既存の確認済みデータのみ使い、新しい事実を創作しない
"""
from collections import Counter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"
KEYPHRASE = "日々の喧騒を忘れて、大切な人と最高のととのいを。"

EXCLUDE_DIRS = {
    "preview",
    "build",
    "critical-review-20261206",
    "critical-review-20261207-astra",
    "critical-review-20261207-fable",
}

AFFILIATE_HOST_MARKERS = (
    "px.a8.net",
    "hb.afl.rakuten.co.jp",
    "ck.jp.ap.valuecommerce.com",
    "agoda.com",
    "booking.com",
    "ikyu.com",
    "travel.rakuten.co.jp",
)


def iter_html_files():
    out = []
    for p in sorted(ROOT.rglob("*.html")):
        rel_parts = p.relative_to(ROOT).parts
        if any(part in EXCLUDE_DIRS for part in rel_parts):
            continue
        if p.name in ("TEMPLATE-hotel.html", "googlee60f24ba5b99b853.html"):
            continue
        out.append(p)
    return out


def extract_affiliate_urls(text: str) -> list[str]:
    urls = []
    for href in re.findall(r'href="([^"]+)"', text):
        if any(m in href for m in AFFILIATE_HOST_MARKERS):
            urls.append(href)
    return urls


def clean_memo_text(s: str, *, allow_official_source_tag: bool = False) -> str:
    """読者向けテキストから内部調査メモ・システム名・監査用語を除去・自然化する。"""
    # 1. 完全除去する内部調査括弧・作業メモ
    remove_exact = [
        "（当サイトでは価格帯バッジは付けていません）",
        "（運営会社公式発表の客室情報表）",
        "（公式予約Triplaウィジェットの客室情報）",
        "（公式客室ページのスイートルーム定員表示。公式予約Triplaの当該客室情報と広さ・寝具構成が一致）",
        "（公式サイトのご宿泊人数2〜6名・公式予約エンジンでも最大6名）",
        "（公式料金表に2名〜6名の人数別料金設定）",
        "（Rakuten STAY公式の客室詳細）",
        "（公式FACILITYページ）",
        "（公式客室ページ／運営発表）",
        "（公式予約エンジンのプラン一覧）",
        "、公式予約エンジンのプラン一覧",
        "、公式予約プラン一覧",
        "（公式予約エンジン）",
        "（運営の公式物件一覧表示）",
        "（運営の公式物件一覧）",
        "（運営会社の開業資料）",
        "（番地は掲載情報で確認できなかったため市までで表記）",
        "（公式LP対象プラン）",
    ]
    for pat in remove_exact:
        s = s.replace(pat, "")

    if not allow_official_source_tag:
        extra_parens = [
            "（一休.comの施設提供情報）",
            "（楽天トラベルの施設提供情報）",
            "（楽天トラベルの施設ページ表記）",
            "（NAVITIME掲載の施設情報）",
            "（公式サイト記載）",
            "（公式サイトの交通案内）",
            "（いずれも運営会社発表）",
            "（運営会社発表）",
            "（運営会社の発表）",
            "（発表）",
        ]
        for pat in extra_parens:
            s = s.replace(pat, "")
        # URL直後ではない（ヒルトン公式サイト）のみ除去
        s = re.sub(r"(?<![A-Za-z0-9/_-])（ヒルトン公式サイト）", "", s)

    # 2. 電話番号同一メモ（楽天トラベル調査メモ）の除去
    s = re.sub(
        r"。?連絡先の電話番号は同じ岩屋のOcean Bridge Awajiと同一（楽天トラベルの施設ページ表記）?",
        "",
        s,
    )
    s = re.sub(
        r"。?連絡先の電話番号は同じ岩屋のOcean Bridge Awajiと同一",
        "",
        s,
    )

    # 3. 括弧内の調査メモ混入を自然な表記へ整理
    s = s.replace("（公式サイトのアクセス表記。洲本の東海岸）", "（洲本の東海岸）")
    s = s.replace(
        "（大阪湾を望む東向きの高台。神戸から車で約60分・大阪から約90分＝公式発表）",
        "（大阪湾を望む東向きの高台。神戸から車で約60分・大阪から約90分）",
    )
    s = s.replace("（要予約。公式・運営会社発表）", "（要予約）")
    s = s.replace("（プールの水風呂利用可否は要確認）", "（プールの水風呂利用可否は予約前にご確認ください）")

    # 4. 内部システム名・予約エンジン・ポータル表現を自然な読者向け表現へ置換
    replacements = [
        ("価格は各予約サイトの表示が正本です。", "最新の料金は各予約サイトの表示をご確認ください。"),
        ("／公式予約エンジン489banの客室別プラン一覧で単位を確認", "／公式予約サイト"),
        ("／公式予約エンジン489banの客室別プラン一覧", "／公式予約サイト"),
        ("・公式予約エンジンの基準価格", "・公式予約サイトの基準料金"),
        ("・公式予約エンジン", "・公式予約サイト"),
        ("公式予約エンジンのプラン一覧（日付指定なし）で確認", "公式予約サイトで確認"),
        ("公式予約エンジンのプラン一覧で確認", "公式予約サイトで確認"),
        ("公式予約エンジン（公式サイトから直結）の日付未定表示で確認", "公式予約サイトで確認"),
        ("税の扱いは公式予約エンジンに明記なし", "税の扱いは公式予約サイトに明記なし"),
        ("公式予約エンジンで料金を確認", "公式予約サイトで料金を確認"),
        ("公式予約エンジン", "公式予約サイト"),
        ("公式予約のプラン一覧", "公式予約サイト"),
        ("公式プラン一覧", "公式予約サイト"),
        ("プラン一覧に税込・税別の明記はなし", "税込・税別の明記なし"),
        ("消費税の表記はプラン一覧で確認できなかった", "消費税の扱いは公式表示に明記がありません"),
        ("運営の公式物件一覧、楽天トラベルの施設提供情報で確認", "公式案内で確認"),
        ("運営の公式物件一覧表示", "公式案内"),
        ("運営の公式物件一覧で", "公式案内で"),
        ("運営の公式物件一覧", "公式案内"),
        ("運営会社の開業資料（郡家4405）", "公式案内（郡家4405）"),
        ("同ポータルの一覧ページでは", "予約サイト一覧では"),
        ("同ポータルの一覧表示と", "予約サイト一覧表示と"),
        ("運営ポータル一覧では", "予約サイト一覧では"),
        ("ポータル表示は", "予約サイト表示は"),
        ("ヒルトン公式サイトに「", "公式案内に「"),
        ("ヒルトン公式サイトとホテルの", "公式サイトとホテルの"),
        ("駅からは離れているため車での来訪をじゃらんが案内", "駅からは離れているため車での来訪が便利です"),
        ("最寄りは八栗駅で車での来訪をホストが推奨", "最寄りは八栗駅で車での来訪が便利です"),
        # 監査用語「根拠」の自然化
        ("公式サイト・公式予約表示・運営会社の公式発表だけを根拠にします", "公式サイト・公式予約表示・運営会社の公式発表だけで確認します"),
        ("「24時間」は施設ごとに根拠が違います", "「24時間」は施設ごとに確認元が異なります"),
        ("「深め」「深さがある」という公式の表現が根拠だ", "「深め」「深さがある」という公式の表現で確認している"),
        ("客室ページの確認根拠側で6名と取れているが", "公式の客室案内で6名と確認できているが"),
        ("距離と「全室サウナ付き」の2点だけを根拠に載せている", "距離と「全室サウナ付き」の2点を確認して載せている"),
        # 「空白県」や制作作業ログの是正
        ("この1軒で秋田県の空白が解け、当サイトの空白県は和歌山のみになりました。", "秋田県内で確認できた1日1組の蔵サウナ宿です。"),
        ("この1軒で、当サイトの空白県は和歌山県のみになりました。", "秋田県内で確認できた1日1組の蔵サウナ宿です。"),
        (
            "和歌山県は当サイト最後の空白県でした。この掲載で全都道府県のうち客室サウナ確認済みの県が揃い、空白県は解消しました。",
            "南紀白浜エリアで全棟プライベートサウナを備えた一棟貸しヴィラです。",
        ),
        (
            "今回の追加で、札幌の奥座敷・定山渓には第一寶亭留グループの4軒が並びました。",
            "札幌の奥座敷・定山渓には第一寶亭留グループの4軒が並んでいます。",
        ),
        ("新掲載の山添村と桜ノ宮の宿からリンクしています。", ""),
        ("新掲載の本部・南城のヴィラからリンクしています。", ""),
        ('トップの<a href="../index.html">全国の比較表</a>からどうぞ。', '<a href="../search/">条件検索ページ</a>からどうぞ。'),
    ]
    for old, new in replacements:
        s = s.replace(old, new)

    # 運営予約ポータル「リゾートグランピングドットコム」の各種調査メモ表記を自然化
    s = re.sub(
        r"運営予約ポータル「リゾートグランピングドットコム」の(?:施設詳細ページの料金表|施設詳細・部屋タイプ表|施設詳細の部屋タイプ表|施設詳細表|棟別料金表|料金表)",
        "公式予約サイトの料金表",
        s,
    )
    s = re.sub(
        r"運営予約ポータル「リゾートグランピングドットコム」(?:の施設一覧表示|の施設表示|の一覧表示|一覧表示|の一覧)",
        "公式予約サイト表示",
        s,
    )

    # 5. 番地未確認の内部言い訳文を除去
    s = re.sub(
        r"番地は(?:公式拠点ページ|公式サイト|公式|掲載情報)?で?(?:確認できなかった|未確認の|確認が取れていない)ため[^。<]*。",
        "",
        s,
    )

    # 句点の重複などを軽く整える
    s = re.sub(r"。。+", "。", s)
    return s


def clean_json_ld_blocks(html: str) -> str:
    """JSON-LD 内の文字列値だけを安全にクレンジングし、構文を保証する。"""

    def _walk(obj):
        if isinstance(obj, str):
            if obj.startswith(("http://", "https://", "/")):
                return obj
            return clean_memo_text(obj).strip()
        if isinstance(obj, list):
            return [_walk(x) for x in obj]
        if isinstance(obj, dict):
            return {k: _walk(v) for k, v in obj.items()}
        return obj

    def _repl(m):
        raw = m.group(1).strip()
        try:
            data = json.loads(raw)
        except Exception:
            return m.group(0)
        cleaned = _walk(data)
        if cleaned == data:
            return m.group(0)
        return '<script type="application/ld+json">' + json.dumps(cleaned, ensure_ascii=False) + "</script>"

    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', _repl, html, flags=re.S)


def strip_unbalanced_parens(s: str) -> str:
    """文字列末尾で途切れた未閉鎖の『（...』を安全に整える。"""
    s = s.strip()
    while s.count("（") > s.count("）"):
        idx = s.rfind("（")
        if idx == -1:
            break
        s = s[:idx].rstrip("・／、。 ")
    # 逆に閉じ括弧だけ余っている場合
    while s.count("）") > s.count("（"):
        idx = s.rfind("）")
        if idx == -1:
            break
        s = (s[:idx] + s[idx + 1 :]).strip()
    # 空括弧の除去
    s = s.replace("（）", "").strip()
    return s


def summarize_spec_chip(val: str, max_len: int = 38) -> str:
    """施設ページの spec-visual チップ用に、出典メモや途切れ括弧のない簡潔な要約を作る。"""
    v = re.sub(r"<[^>]+>", "", val)
    v = clean_memo_text(v)
    # 出典・補足説明の長すぎる括弧（公式…、運営…、脚が心臓より…等）を整理
    v = re.sub(r"（[^）]*(?:公式|運営|楽天|一休|じゃらん|ニュースレター|脚が心臓|近隣への配慮|未確認)[^）]*）", "", v)
    v = strip_unbalanced_parens(v)
    if re.search(r"確認できなかったため確認中|明記なし.*確認中|^確認中$", v):
        # 括弧付きの有用補足があれば残す
        m_note = re.search(r"（([^）]+)）", v)
        if m_note and len(m_note.group(1)) <= 22:
            return f"確認中（{m_note.group(1)}）"
        return "確認中"
    # 最初の文に絞る
    first = v.split("。")[0].strip()
    if len(first) <= max_len:
        return strip_unbalanced_parens(first)
    # 区切り文字で自然に切る
    cut = first[:max_len]
    for sep in ("／", "・", "、", "（"):
        idx = cut.rfind(sep)
        if idx >= 8:
            cut = cut[:idx]
            break
    return strip_unbalanced_parens(cut)


def clean_room_label(room_td: str, sauna_td: str) -> str:
    """スペック表の『対象客室』『サウナ種別』から壊れのない客室確認ラベルを生成する。"""
    r = clean_memo_text(re.sub(r"<[^>]+>", "", room_td)).split("。")[0].strip()
    r = re.sub(r"（(?:公式|運営)[^）]*）", "", r).strip()
    r = strip_unbalanced_parens(r)

    st = clean_memo_text(re.sub(r"<[^>]+>", "", sauna_td)).split("。")[0].strip()
    st = re.sub(r"（(?:公式|運営)[^）]*）", "", st).strip()
    st = strip_unbalanced_parens(st)

    if len(r) > 58:
        cut = r[:55]
        for sep in ("／", "・", "、", "（"):
            i = cut.rfind(sep)
            if i >= 16:
                cut = cut[:i]
                break
        r = strip_unbalanced_parens(cut) + " ほか"

    if st and "確認中" not in st and st not in r and len(r) + len(st) <= 56:
        return f"{r}（{st}）"
    return r


def fix_hotel_page(html: str) -> str:
    """施設ページの CTA 対象客室メモ・room-confirm 括弧切れ・spec-visual 途切れを修復する。"""
    # 1. CTA内の対象客室名から出典括弧を除去
    def _cta_room_repl(m):
        inner = m.group(1)
        inner = re.sub(r"（(?:運営会社の公式発表|運営発表|公式発表|公式サイト|公式トップで明記|公式客室ページに明記)）", "", inner).strip()
        return f"サウナ付きの対象客室「{inner}」"

    html = re.sub(r"サウナ付きの対象客室「([^」]+)」", _cta_room_repl, html)

    # スペック表の行を取得
    rows = dict(re.findall(r"<tr><th>([^<]+)</th><td>(.*?)</td></tr>", html, flags=re.S))
    room_raw = rows.get("対象客室") or rows.get("対象") or ""
    sauna_raw = rows.get("サウナ種別") or rows.get("サウナ") or ""

    # 2. room-confirm 内の壊れた行や確認中混入を修復
    if room_raw:
        clean_label = clean_room_label(room_raw, sauna_raw)

        def _rc_repl(m):
            cur = m.group(1)
            needs_fix = (
                cur.count("（") != cur.count("）")
                or "確認中" in cur
                or any(k in cur for k in ("運営発表", "公式発表", "公式LP", "予約エンジン", "物件一覧", "開業資料"))
            )
            if needs_fix and clean_label:
                return f"予約するのはこの部屋：{clean_label}</p>"
            return f"予約するのはこの部屋：{strip_unbalanced_parens(clean_memo_text(cur))}</p>"

        html = re.sub(r"予約するのはこの部屋：([^<]+)</p>", _rc_repl, html)

    # 3. spec-visual の途切れ括弧・出典混入を修復
    if 'class="spec-visual"' in html and rows:
        chips = []
        for key, kanji in (("サウナ", "熱"), ("水風呂", "水"), ("外気浴", "休")):
            for k, v in rows.items():
                if key in k:
                    summary = summarize_spec_chip(v)
                    if summary:
                        chips.append(f"<span><b>{kanji}</b>{summary}</span>")
                    break
        if chips:
            new_strip = '<div class="spec-visual" data-spec-visual>' + "".join(chips) + "</div>"
            html = re.sub(r'<div class="spec-visual"[^>]*>.*?</div>', lambda _: new_strip, html, flags=re.S)

    return html


def patch_index_and_budget_builder(data: dict, changed: set[Path]):
    facs = data["facilities"]
    confirmed = data["price_confirmed"]
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    elig_n = len(elig)
    excl_n = confirmed - elig_n
    bands = {
        "u30": sum(1 for f in elig if f["price_band"] in ("under15000", "15000-30000", "under30000")),
        "mid": sum(1 for f in elig if f["price_band"] == "30000-50000"),
        "o50": sum(1 for f in elig if f["price_band"] == "over50000"),
    }
    assert sum(bands.values()) == elig_n, f"Band sum {sum(bands.values())} != elig {elig_n}"

    area_counts = Counter(f.get("area") for f in facs)
    pref_counts = Counter(f.get("prefecture") for f in facs)

    idx_path = ROOT / "index.html"
    orig = idx_path.read_text(encoding="utf-8")
    t = orig

    # 5-1a. クイックフィルターの料金注記（83軒と60軒の関係を明記）
    t = re.sub(
        r'<span class="filter-note-inline">[^<]*比べられる[^<]*\d+軒[^<]*</span>',
        f'<span class="filter-note-inline">料金を公式確認できた{confirmed}軒のうち、同じ条件で金額を比べられる{elig_n}軒が予算の対象です</span>',
        t,
    )

    # 5-1b. 数字欄直下の stats-note（「ほかに補欠掲載1軒」を除去し、料金確認83軒と予算対象60軒の内訳を明示）
    t = re.sub(
        r'<p class="stats-note">.*?</p>',
        f'<p class="stats-note">全施設のページに、公式情報を確認した日付を記載しています（料金確認済み{confirmed}軒のうち、同条件で金額を比べられる予算帯対象は{elig_n}軒）。</p>',
        t,
        count=1,
    )

    # 5-1c. 予算セクション（83軒 vs 60軒の不整合を解消）
    budget_lead = (
        f"一泊の目安から、行き先を絞る。料金を公式確認できた{confirmed}軒のうち、"
        f"同じ条件で比べられる{elig_n}軒を3つの価格帯に並べました"
        f"（単位や人数条件が異なる残り{excl_n}軒は各施設ページ・検索ページに公式表記を掲載）。"
    )
    budget_section = (
        "<!-- budget-section:start -->\n"
        f'<section class="budget-v8" aria-label="予算から探す"><h2>予算から探す</h2><p class="section-lead">{budget_lead}</p>'
        f'<div class="grid"><div class="card rv"><span class="badge">{bands["u30"]}軒</span><h3><a href="articles/budget-under-30000.html">1泊 〜30,000円</a></h3><p>都市型の客室サウナから素泊まりの小さな宿まで。初めての客室サウナにも選びやすい帯です。</p></div>'
        f'<div class="card rv"><span class="badge">{bands["mid"]}軒</span><h3><a href="articles/budget-30000-50000.html">1泊 30,000円〜50,000円</a></h3><p>一棟貸しのヴィラや客室サウナ付きスイートが入り始める、週末のご褒美の帯です。</p></div>'
        f'<div class="card rv"><span class="badge">{bands["o50"]}軒</span><h3><a href="articles/budget-over-50000.html">1泊 50,000円〜</a></h3><p>最上ランクの客室サウナが集まる帯。記念日や、サウナそのものが目的の旅に。</p></div></div>'
        '<p class="rhythm-note">※金額は公式確認済みの対象客室1泊最安の目安です（2026-12-07時点）。料金未確認の施設は順次確認中です。実際の総額は公式サイトと予約画面でご確認ください。</p></section>\n'
        "<!-- budget-section:end -->"
    )
    t = re.sub(
        r"<!-- budget-section:start -->.*?<!-- budget-section:end -->",
        lambda _: budget_section,
        t,
        flags=re.S,
    )

    # 5-2. トップ記事カード群の古い軒数を実数に同期
    # 海が見えるサウナ（18軒 -> 19軒）
    t = t.replace("海が見えるサウナ付きの宿 — 波の音と一緒に冷ます18軒", "海が見えるサウナ付きの宿 — 波の音と一緒に冷ます19軒")
    t = t.replace("外気浴で流氷や明石海峡大橋を望む宿まで、掲載18軒を", "外気浴で流氷や明石海峡大橋を望む宿まで、掲載19軒を")

    # 四国カード（13軒 -> 15軒、香川5 -> 香川7）
    t = re.sub(
        r"(四国地方で客室・貸切サウナ付きの宿を選ぶ — )\d+軒",
        rf"\g<1>{area_counts['shikoku']}軒",
        t,
    )
    t = re.sub(
        r"徳島\d+・香川\d+・愛媛\d+・高知\d+",
        f"徳島{pref_counts['徳島県']}・香川{pref_counts['香川県']}・愛媛{pref_counts['愛媛県']}・高知{pref_counts['高知県']}",
        t,
    )

    # 中国・四国カード（四国地方13軒 -> 15軒）
    t = re.sub(
        r"中国地方\d+軒・四国地方\d+軒",
        f"中国地方{area_counts['chugoku']}軒・四国地方{area_counts['shikoku']}軒",
        t,
    )

    # 富士五湖カード（河口湖3軒/計5軒 -> 河口湖4軒/計6軒）
    t = t.replace(
        "富士五湖で客室サウナ付きの宿を選ぶ — 河口湖3軒・忍野・山中湖の5軒",
        "富士五湖で客室サウナ付きの宿を選ぶ — 河口湖4軒・忍野・山中湖の6軒",
    )
    t = t.replace(
        "河口湖の全棟型3軒と忍野の薪サウナ、山中湖の全室型",
        "河口湖の4軒と忍野の薪サウナ、山中湖の全室型",
    )

    # 熱海カード（3軒 -> 4軒）
    t = t.replace(
        "熱海で客室サウナ付きの宿を選ぶ — 高層階型、2室限定、ヴィラ型</a>",
        "熱海で客室サウナ付きの宿を選ぶ — 高層階型、2室限定、ヴィラ型、一棟貸しの4軒</a>",
    )
    t = t.replace("熱海市内の掲載3軒だけを、", "熱海市内の掲載4軒を、")

    # 関西カードの空白県メモ除去
    t = t.replace("和歌山の掲載で空白県は解消です。", "2府4県すべてに宿が揃っています。")

    # 北海道・東北カード（17軒・14軒 -> 20軒・17軒）
    t = re.sub(
        r"北海道地方\d+軒・東北地方\d+軒",
        f"北海道地方{area_counts['hokkaido']}軒・東北地方{area_counts['tohoku']}軒",
        t,
    )

    # 6-3. エリアから探すの都道府県リンク: 中黒「・」区切りを外して独立タップ要素化
    def _clean_region_prefs(m):
        inner = m.group(1).replace("</a>・<a ", "</a><a ")
        return f'<p class="region-prefs">{inner}</p>'

    t = re.sub(r'<p class="region-prefs">(.*?)</p>', _clean_region_prefs, t, flags=re.S)

    if t != orig:
        idx_path.write_text(t, encoding="utf-8")
        changed.add(idx_path)

    # build-budget.py のテンプレートも同期して再生成時の逆戻りを防ぐ
    bb_path = ROOT / "build-budget.py"
    if bb_path.exists():
        bb_orig = bb_path.read_text(encoding="utf-8")
        bb_new = bb_orig.replace(
            "料金を公式確認できた{confirmed}軒だけを、対象客室の最安つきで並べました。",
            "料金を公式確認できた{confirmed}軒のうち、同じ条件で比べられる{eligible_n}軒を3つの価格帯に並べました（単位や人数条件が異なる残り{excluded_n}軒は各施設ページ・検索ページに公式表記を掲載）。",
        )
        if bb_new != bb_orig:
            bb_path.write_text(bb_new, encoding="utf-8")
            changed.add(bb_path)


def patch_stale_counts_in_pages(data: dict, changed: set[Path]):
    facs = data["facilities"]
    pages_n = data["individual_pages"]
    prefs_total = data["prefectures"]
    area_counts = Counter(f.get("area") for f in facs)
    pref_counts = Counter(f.get("prefecture") for f in facs)

    # 1. en/index.html (46 prefectures -> 47 prefectures)
    en_idx = ROOT / "en" / "index.html"
    if en_idx.exists():
        orig = en_idx.read_text(encoding="utf-8")
        t = re.sub(
            r"\d+ stays across \d+ prefectures\.",
            f"{pages_n} stays across {prefs_total} prefectures.",
            orig,
        )
        if t != orig:
            en_idx.write_text(t, encoding="utf-8")
            changed.add(en_idx)

    # 2. area/*.html (全9地方トップの古い軒数＋補欠掲載メモ＋廃止済み比較表メモ是正)
    for slug in ("hokkaido", "tohoku", "kanto", "chubu", "kansai", "chugoku", "shikoku", "kyushu", "okinawa"):
        ap = ROOT / "area" / f"{slug}.html"
        if not ap.exists():
            continue
        orig = ap.read_text(encoding="utf-8")
        t = orig

        if slug == "hokkaido":
            t = re.sub(
                r"客室サウナ付きの宿\d+軒を収録しています。",
                f"客室サウナ付きの宿{area_counts['hokkaido']}軒を収録しています。",
                t,
            )
        elif slug == "chugoku":
            t = re.sub(
                r"鳥取・島根・岡山・広島・山口の\d+軒。鳥取が加わり、島根\d+軒・岡山\d+軒・広島\d+軒と各県に複数軒が揃いました。",
                f"鳥取{pref_counts['鳥取県']}軒・島根{pref_counts['島根県']}軒・岡山{pref_counts['岡山県']}軒・広島{pref_counts['広島県']}軒・山口{pref_counts['山口県']}軒の計{area_counts['chugoku']}軒を収録しています。",
                t,
            )
        elif slug == "chubu":
            t = t.replace("富士五湖5軒の比べ方", "富士五湖6軒の比べ方")
        elif slug == "kansai":
            t = re.sub(
                r"大阪・京都・兵庫・奈良・滋賀・和歌山の\d+軒と、補欠掲載\d+軒を収録しています。",
                f"大阪・京都・兵庫・奈良・滋賀・和歌山の{area_counts['kansai']}軒を収録しています。",
                t,
            )
            t = re.sub(
                r'<div class="note">補欠掲載:.*?</div>\s*',
                "",
                t,
                flags=re.S,
            )
            t = re.sub(
                r"関西地方は(?:<strong>)?\d+軒(?:</strong>)?まで増え、和歌山の掲載で当サイトの空白県は解消しました。",
                f"関西地方の掲載は<strong>{area_counts['kansai']}軒</strong>で、2府4県すべてに宿が揃っています。",
                t,
            )
        elif slug == "shikoku":
            t = re.sub(
                r"四国地方で確認できた掲載は<strong>\d+軒</strong>（徳島\d+・香川\d+・愛媛\d+・高知\d+）。",
                f"四国地方で確認できた掲載は<strong>{area_counts['shikoku']}軒</strong>（徳島{pref_counts['徳島県']}・香川{pref_counts['香川県']}・愛媛{pref_counts['愛媛県']}・高知{pref_counts['高知県']}）。",
                t,
            )
            t = re.sub(
                r"<h2>香川: \d+軒とも一棟・一棟寄り、形で選ぶ県</h2>",
                f"<h2>香川: {pref_counts['香川県']}軒とも一棟・一棟寄り、形で選ぶ県</h2>",
                t,
            )
            t = re.sub(
                r"<p>香川は\d+軒すべてが貸切寄りです。",
                f"<p>香川は{pref_counts['香川県']}軒すべてが貸切寄りです。",
                t,
            )

        # 旧比較表への残存作業メモ文言の是正
        t = t.replace(
            "agodaリンク設置済みの宿と準備中の宿が混在しています（各行の「予約・総額」欄で分かります）。",
            "",
        )
        t = t.replace(
            '<div class="pr-slot">このページにはアフィリエイト広告（PR）を含む場合があります。</div>',
            '<div class="pr-slot">このページにはアフィリエイト広告（PR）を含む場合があります。</div>',
        )
        t = t.replace(
            "このエリアの宿は、どれも客室か館内貸切のサウナ付きです。表の右端「予約・総額」から進めます。agodaリンクがある宿はそのまま総額確認へ、準備中の宿は施設ページで対象客室を確かめてください。",
            "このエリアの宿は、どれも客室か棟専用、または館内貸切のサウナ付きです。都道府県ごとの一覧や各施設ページで、対象客室・ロウリュ可否・水風呂の形を確かめて予約先へ進めます。",
        )
        t = re.sub(
            r'<p class="filter-note">価格帯バッジは、公式サイトで価格の確認が取れた施設にのみ付けています（未確認の施設は「確認中」）。区分の考え方は<a href="[^"]+">トップページの比較表</a>をご覧ください。</p>\s*',
            "",
            t,
        )
        t = t.replace(
            "この表を作るときに目立ったのは、形のばらつきです。",
            "このエリアで目立つのは、サウナと水風呂の形のばらつきです。",
        )
        t = re.sub(
            r'と、<a href="[^"]+">全国の比較表</a>もどうぞ。',
            'や、<a href="../search/">条件検索</a>もどうぞ。',
            t,
        )

        if t != orig:
            ap.write_text(t, encoding="utf-8")
            changed.add(ap)

    # 3. 特集・地域記事の古い軒数同期
    art_patches = {
        "articles/shikoku-sauna-rooms.html": [
            (
                r"四国地方で確認できた掲載は<strong>\d+軒</strong>（徳島\d+・香川\d+・愛媛\d+・高知\d+）。",
                f"四国地方で確認できた掲載は<strong>{area_counts['shikoku']}軒</strong>（徳島{pref_counts['徳島県']}・香川{pref_counts['香川県']}・愛媛{pref_counts['愛媛県']}・高知{pref_counts['高知県']}）。",
            ),
            (
                r"<h2>香川: \d+軒とも一棟・一棟寄り、形で選ぶ県</h2>",
                f"<h2>香川: {pref_counts['香川県']}軒とも一棟・一棟寄り、形で選ぶ県</h2>",
            ),
            (
                r"<p>香川は\d+軒すべてが貸切寄りです。",
                f"<p>香川は{pref_counts['香川県']}軒すべてが貸切寄りです。",
            ),
        ],
        "articles/kansai-sauna-rooms.html": [
            (
                r"関西地方は(?:<strong>)?\d+軒(?:</strong>)?まで増え、和歌山の掲載で当サイトの空白県は解消しました。",
                f"関西地方の掲載は<strong>{area_counts['kansai']}軒</strong>で、2府4県すべてに宿が揃っています。",
            ),
        ],
        "articles/chugoku-shikoku-sauna-rooms.html": [
            (
                r"中国地方\d+軒・四国地方\d+軒",
                f"中国地方{area_counts['chugoku']}軒・四国地方{area_counts['shikoku']}軒",
            ),
            (
                r"中国地方は<strong>\d+軒</strong>、四国地方は<strong>\d+軒</strong>",
                f"中国地方は<strong>{area_counts['chugoku']}軒</strong>、四国地方は<strong>{area_counts['shikoku']}軒</strong>",
            ),
        ],
        "articles/atami-sauna-rooms.html": [
            (
                r'property="og:title" content="熱海で客室サウナ付きの宿を選ぶ｜[^"]*"',
                'property="og:title" content="熱海で客室サウナ付きの宿を選ぶ｜高層階のホテル型、2室限定、ヴィラ型、メーカー直営の一棟貸しの4軒｜サウなお宿"',
            ),
            (
                r'property="og:description" content="熱海市内で客室サウナを確認できた掲載は3軒。[^"]*"',
                'property="og:description" content="熱海市内で客室サウナを確認できた掲載は4軒。ISHINOYA 熱海の高層階型、熱海風雅の2室限定バレルサウナ、The Moon and Sun 熱海のヴィラ型、サウナメーカー直営の一棟貸しYUTORIBASTAY ATAMIを、公式確認できた事実だけで比べます。"',
            ),
            (
                r'"headline":\s*"熱海で客室サウナ付きの宿を選ぶ — 高層階型、2室限定、ヴィラ型"',
                '"headline": "熱海で客室サウナ付きの宿を選ぶ — 高層階のホテル型、2室限定、ヴィラ型、メーカー直営の一棟貸しの4軒"',
            ),
        ],
        "articles/fujigoko-sauna-rooms.html": [
            (
                r'"headline":\s*"富士五湖で客室サウナ付きの宿を選ぶ — 河口湖3軒・忍野・山中湖の5軒"',
                '"headline": "富士五湖で客室サウナ付きの宿を選ぶ — 河口湖4軒・忍野・山中湖の6軒"',
            ),
            (
                r"紬 河口湖、忍野のグランドーム富士忍野",
                "紬 河口湖・Fuji Private Villa 郷-GO-、忍野のグランドーム富士忍野",
            ),
            (
                r"富士五湖エリアで客室サウナを確認できた掲載は<strong>5軒</strong>です。河口湖に3軒（全16棟のAWAUMI、全室ドライサウナのRakuten STAY VILLA、全5棟の紬）",
                "富士五湖エリアで客室サウナを確認できた掲載は<strong>6軒</strong>です。河口湖に4軒（全16棟のAWAUMI、全室ドライサウナのRakuten STAY VILLA、全5棟の紬、大石の1日1組Fuji Private Villa 郷-GO-）",
            ),
        ],
        "articles/weekend-sauna-trip-guide.html": [
            (
                r"9エリア・51件の宿を",
                f"9エリア・{pages_n}軒の宿を",
            ),
        ],
    }

    for rel, rules in art_patches.items():
        p = ROOT / rel
        if not p.exists():
            continue
        orig = p.read_text(encoding="utf-8")
        t = orig
        for pat, rep in rules:
            t = re.sub(pat, rep, t)
        if t != orig:
            p.write_text(t, encoding="utf-8")
            changed.add(p)


def patch_all_html_memos(changed: set[Path]):
    """全 HTML ファイルを機械スキャンし、内部調査メモ文言を除去・自然化する。"""
    for p in iter_html_files():
        orig = p.read_text(encoding="utf-8")
        before_aff = extract_affiliate_urls(orig)
        before_a8 = orig.count(A8MAT)
        had_kp = KEYPHRASE in orig

        t = orig

        # 1. JSON-LD ブロックを JSON 構文安全にクレンジング
        t = clean_json_ld_blocks(t)

        # 2. script タグ以外の HTML 部分をクレンジング（URL 属性は保護）
        parts = re.split(r"(<script\b[^>]*>.*?</script>)", t, flags=re.S)
        new_parts = []
        for seg in parts:
            if seg.startswith("<script"):
                new_parts.append(seg)
                continue
            # 公式確認日の <td> は出典表記の正規箇所なので保護しつつシステム名のみ自然化
            def _protect_checked_td(m):
                inner = clean_memo_text(m.group(2), allow_official_source_tag=True)
                return f"{m.group(1)}{inner}{m.group(3)}"

            placeholders = {}

            def _stash_checked(m):
                key = f"__CHECKED_TD_{len(placeholders)}__"
                placeholders[key] = _protect_checked_td(m)
                return key

            seg_tmp = re.sub(
                r"(<tr><th>公式確認日</th><td>)(.*?)(</td></tr>)",
                _stash_checked,
                seg,
                flags=re.S,
            )
            seg_tmp = clean_memo_text(seg_tmp, allow_official_source_tag=False)
            for k, v in placeholders.items():
                seg_tmp = seg_tmp.replace(k, v)
            new_parts.append(seg_tmp)

        t = "".join(new_parts)

        # 3. 施設ページの room-confirm / spec-visual / CTA 客室名の括弧切れ・メモ混入修復
        if p.parent == ROOT / "hotel":
            t = fix_hotel_page(t)

        # 保全アサート: アフィリエイトURL・a8mat・キーフレーズが一切変化していないこと
        after_aff = extract_affiliate_urls(t)
        after_a8 = t.count(A8MAT)
        assert before_aff == after_aff, f"Affiliate URL mutated in {p}!"
        assert before_a8 == after_a8, f"a8mat count changed in {p}!"
        if had_kp:
            assert KEYPHRASE in t, f"Keyphrase lost in {p}!"

        if t != orig:
            p.write_text(t, encoding="utf-8")
            changed.add(p)


CSS_BLOCK = """/* agy-pass-b1:start */
/* ============================================================
   agy Pass B1 (2026-12-08): スマホ最小文字サイズ・WCAG AAコントラスト・44pxタップ領域
   - ライトテーマ (#f7f1e5) の世界観を維持したままアクセント色・ミュート色の濃度を調整:
     --accent #9e4709 (対 #f7f1e5 5.56:1 / 対 #fffdf8 6.15:1 / 対 #ffffff 白文字ボタン 6.25:1)
     --accent-deep #7a3906 (対 #f7f1e5 7.73:1 / 対 #ffffff 8.69:1)
     --muted #68584b (対 #f7f1e5 6.05:1 / 対 #efe5cf 5.44:1 / 対 #fffdf8 6.69:1)
   - 11〜12.5px および極小相対指定を 13px 以上へ是正
   - 都道府県リンク等の主要リンクに 44px 以上のタップ領域を確保
   ============================================================ */
:root{
  --accent:#9e4709;
  --accent-deep:#7a3906;
  --muted:#68584b;
}
header.site .wordmark em,
.editor-memo .em-label,
.area-agoda-name,
.card-label,
.editor-note .en-num,
.stat-num,
.rhythm-step .step-kanji.heat,
.hero h1 .accent{
  color:var(--accent);
}
.card-label{border-color:var(--accent)}
.rhythm-step .step-kanji.rest{color:#7d5f16}
.area-agoda-loc,
.area-agoda-note,
.pr-label,
.badge-price-unknown,
.price-unknown-note,
.stats-note,
.en-note{
  color:var(--muted);
}
.pr-label,
.badge-price-unknown{
  border-color:var(--muted);
}
.fac-thumb.ft-other{background:var(--muted)}
.btn,
.btn.gold,
.chip.is-active,
.lang-switch a[aria-current="true"]{
  background:var(--accent);
  color:#fff;
}
.btn:hover,
.btn.gold:hover,
.chip.is-active:hover{
  background:var(--accent-deep);
  color:#fff;
}
.btn.ghost{
  background:transparent;
  color:var(--accent-deep);
  border-color:var(--accent);
}
.btn.ghost:hover{
  background:var(--accent-soft);
  color:var(--accent-deep);
}
/* 暗色写真オーバーレイのヒーロー内ゴーストボタンは白文字で高コントラストを確保 */
.hero-v8 .btn.ghost{
  background:rgba(255,253,248,.14);
  color:#fffdf8;
  border-color:rgba(255,253,248,.8);
}
.hero-v8 .btn.ghost:hover{
  background:rgba(255,253,248,.26);
  color:#fff;
  border-color:#fff;
}

/* 最小文字サイズの引き上げ（11〜12.5px -> 13px以上） */
header.site .tagline,
.hero .kicker,
.filter-note,
.filter-note-inline,
.spec-chip,
.badge,
.price-badge,
.price-na,
figure.article-hero figcaption,
footer.site .foot-bottom,
.rhythm-step .step-name,
.rhythm-note,
.stat-label,
.pr-note,
.fac-item .fac-badge,
.couple-confirm .fac-badge,
.pr-label,
.badge-price-unknown,
.card-label,
.reserve-list .rs-rec,
.chip--sub,
.price-min-tag,
.cta-price-note,
.dual-range__lab,
.img-note{
  font-size:13px;
}
header.site .tagline{letter-spacing:.08em}
.lang-switch a{font-size:13px!important}
.chip-n{font-size:.9em;opacity:.82}
.area-agoda-loc,
.area-agoda-note,
.price-unknown-note,
.stats-note{
  font-size:13.5px;
}
@media (max-width:640px){
  body{font-size:16px}
}

/* 都道府県リンク・主要リンクのタップ領域確保（目安44px以上） */
.region-prefs{
  display:flex;
  flex-wrap:wrap;
  gap:8px;
  line-height:1.4;
}
.region-prefs a{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:8px 14px;
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:4px;
  color:var(--ink);
  font-size:14px;
  font-weight:500;
  text-decoration:none;
}
.region-prefs a:hover{
  background:var(--accent-soft);
  border-color:var(--accent);
  color:var(--accent-deep);
}
.pref-jump a{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:8px 14px;
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:4px;
  font-size:14px;
  font-weight:500;
}
.pref-jump a:hover{
  background:var(--accent-soft);
  border-color:var(--accent);
  color:var(--accent-deep);
}
.nav-areas-panel a{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:8px 12px;
}
.area-fac a,
.area-next a,
.fac-item .fac-name,
.card .card-more{
  display:inline-flex;
  align-items:center;
  min-height:44px;
}
.hub-links{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:6px 10px;
}
.hub-links a{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:6px 4px;
}
.card p a[rel*="sponsored"]{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:6px 12px;
  border:1px solid var(--accent);
  border-radius:4px;
  font-weight:700;
  text-decoration:none;
}
.card p a[rel*="sponsored"]:hover{
  background:var(--accent-soft);
}
footer.site ul li{margin:0}
footer.site ul a,
footer.site .foot-bottom a{
  display:inline-flex;
  align-items:center;
  min-height:44px;
  padding:4px 2px;
}
/* agy-pass-b1:end */"""


def patch_style_css(changed: set[Path]):
    css_path = ROOT / "style.css"
    orig = css_path.read_text(encoding="utf-8")
    pat = re.compile(r"/\* agy-pass-b1:start \*/.*?/\* agy-pass-b1:end \*/", re.S)
    if pat.search(orig):
        t = pat.sub(lambda _: CSS_BLOCK, orig)
    else:
        t = orig.rstrip() + "\n\n" + CSS_BLOCK + "\n"
    if t != orig:
        css_path.write_text(t, encoding="utf-8")
        changed.add(css_path)


def main() -> int:
    data = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    changed: set[Path] = set()

    patch_index_and_budget_builder(data, changed)
    patch_stale_counts_in_pages(data, changed)
    patch_all_html_memos(changed)
    patch_style_css(changed)

    rels = sorted(str(p.relative_to(ROOT)) for p in changed)
    print(f"apply-agy-pass-b1.py: updated {len(rels)} files")
    for r in rels[:40]:
        print(" -", r)
    if len(rels) > 40:
        print(f" ... and {len(rels) - 40} more files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
