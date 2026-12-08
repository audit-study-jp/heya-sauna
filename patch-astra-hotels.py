#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Astra批判的レビュー (2026-12-07) 施設ページ側パッチ。冪等。
対象: P1-1 (2人OK表記の分離) / P1-4 (予約直前注記の本文矛盾) /
P2-4 (title・description の優先順位) / S4-4 (料金未確認ページの価格注記) /
S4-6 (予約先の「おすすめ」根拠なし表現の除去)。
a8mat 文字列には触れない。価格・施設情報は既存の公式確認済み事実のみを使う。
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).parent
A8 = "4BGK7W+GFT3SY+4X1W+BW8O2"
stats = {}

def bump(k, n=1):
    stats[k] = stats.get(k, 0) + n

price_slugs = set(json.loads((ROOT / "price-data.json").read_text(encoding="utf-8"))["facilities"].keys())

for path in sorted((ROOT / "hotel").glob("*.html")):
    slug = path.stem
    t = path.read_text(encoding="utf-8")
    orig = t

    # P1-4: 「宿の全室が対象」という汎用注記は、対象が一部客室の宿にも付いて
    # 本文と矛盾していた (42ページ)。全施設で正しい中立文に置換する。
    n = t.count("この宿は全客室がサウナ付きの対象です。")
    if n:
        t = t.replace("この宿は全客室がサウナ付きの対象です。",
                      "ご予約の際は、上の「予約するのはこの部屋」に記載の対象客室を選んでください。")
        bump("allroom_note_fixed", n)

    # P1-1: 施設ページのバッジも「2名宿泊可」に統一 (同時利用の意味を含めない)
    n = t.count("2人OK")
    if n:
        t = t.replace("2人OK", "2名宿泊可")
        bump("couple_badge_renamed", n)

    # S4-6: 根拠のない「おすすめ」を外し、予約先の作業名を揃える
    n = t.count('<span class="rs-rec">おすすめ</span>')
    if n:
        t = t.replace('<span class="rs-rec">おすすめ</span>', "")
        bump("rs_rec_removed", n)
    n = t.count('<span class="rs-act">価格を見る →</span>')
    if n:
        t = t.replace('<span class="rs-act">価格を見る →</span>',
                      '<span class="rs-act">空室と総額を見る →</span>')
        bump("rs_act_unified", n)
    n = t.count("予約先を比べる")
    if n:
        t = t.replace("予約先を比べる", "予約先を選ぶ")
        bump("rs_heading_renamed", n)

    # S4-4: 宿泊料が公式未確認のページでは「表示は公式サイトの料金です」と
    # 書かない (表示している料金が無いのに、あるように読めるため)。
    if slug not in price_slugs:
        old = "表示は公式サイトの料金です。Agodaの総額は日程・人数・税の扱いで異なります。"
        n = t.count(old)
        if n:
            t = t.replace(old, "サウナ付き客室の宿泊料は公式確認できていません。日程・人数を指定し、対象客室の総額を予約先で確認してください。")
            bump("price_note_unknown_fixed", n)

    if t != orig:
        assert (A8 in t) == (A8 in orig), f"a8mat changed in {slug}"
        path.write_text(t, encoding="utf-8")

# ---- P1-4 個別: 9HOTEL TENJIN ----
p = ROOT / "hotel" / "9hotel-tenjin.html"
t = p.read_text(encoding="utf-8"); orig = t
t = t.replace("サウナ付きの対象客室「デラックスツイン」を選んでください。",
              "サウナ付きの対象客室「デラックスツイン」「デラックスクイーン」のいずれかを選んでください。")
t = t.replace("デラックスツイン／デラックスクイーン。別途1階に予約制プライベートサウナ（各24㎡・客室サウナ（温度調整可能））",
              "デラックスツイン／デラックスクイーン（各24㎡・客室サウナ（温度調整可能））")
t = t.replace("（各24㎡・客室サウナ（温度調整可能））</p><p>予約画面で、この客室名を選んでください。</p>",
              "（各24㎡・客室サウナ（温度調整可能））</p><p>別途、1階に予約制のプライベートサウナがあります（客室の設備とは別の施設です）。</p><p>予約画面で、この客室名を選んでください。</p>")
# スペック表の対象客室行も、客室と別設備を分ける
t = t.replace("<tr><th>対象客室</th><td>デラックスツイン／デラックスクイーン。別途1階に予約制プライベートサウナ</td></tr>",
              "<tr><th>対象客室</th><td>デラックスツイン／デラックスクイーン（客室サウナ付き）</td></tr><tr><th>別設備</th><td>1階に予約制プライベートサウナ（宿泊者向け・1時間3,000円）</td></tr>")
if t != orig:
    assert A8 in t; p.write_text(t, encoding="utf-8"); bump("9hotel_fixed")

# ---- P1-4 個別: 糸島 (ページ内の人数表記を公式価格表記の 1〜6名 に統一) ----
p = ROOT / "hotel" / "aiken-villa-itoshima.html"
t = p.read_text(encoding="utf-8"); orig = t
n = t.count("定員2〜6名")
if n:
    t = t.replace("定員2〜6名", "定員1〜6名"); bump("itoshima_capacity_fixed", n)
if t != orig:
    assert A8 in t; p.write_text(t, encoding="utf-8")

# ---- P2-4 個別: title / description ----
def patch_page(slug, pairs):
    p = ROOT / "hotel" / f"{slug}.html"
    t = p.read_text(encoding="utf-8"); orig = t
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new); bump(f"meta_{slug}")
    if t != orig:
        assert (A8 in t) == (A8 in orig); p.write_text(t, encoding="utf-8")

patch_page("okura-tokyo-heritage", [
    ("<title>The Okura Tokyo ヘリテージウイング｜全客室にプライベートスチームサウナ、虎ノ門の老舗ホテル｜サウなお宿</title>",
     "<title>The Okura Tokyo｜ヘリテージウイング全室にスチームサウナ｜サウなお宿</title>"),
])
patch_page("fuji-seiran", [
    ("<title>富士青藍（沼津・戸田）｜全5室スイートに露天風呂とサウナ、西伊豆の小さな宿｜サウなお宿</title>",
     "<title>富士青藍（沼津・戸田）｜全5室に露天風呂とサウナ｜サウなお宿</title>"),
])
patch_page("richmond-sendai", [
    ("<title>リッチモンドホテル仙台（仙台）｜東北地方のサウナ付き客室｜サウなお宿</title>",
     "<title>リッチモンドホテル仙台｜サウナ付き客室は3タイプ計9室、水風呂は常時12℃｜サウなお宿</title>"),
])
patch_page("lemon-farm-glamping", [
    ('<meta name="description" content="広島県尾道市・生口島のLEMON FARM GLAMPINGしまなみ。全8棟のうち専用テントサウナ付きの2棟（サウナスイートヴィラ＋サウナパノラマドーム）が対象であることを運営予約サイトで確認。生口島の全8棟中2棟に専用テントサウナ（サウナスイートヴィラ／サウナパノラマドーム）。">',
     '<meta name="description" content="生口島の全8棟のうち、専用テントサウナがあるのはサウナスイートヴィラとサウナパノラマドームの2棟。対象棟を運営予約サイトで確認しています。">'),
])

# ---- S2-4: リッチモンド仙台に客室タイプ比較を初回CTA前に置く ----
p = ROOT / "hotel" / "richmond-sendai.html"
t = p.read_text(encoding="utf-8")
if "客室タイプの違い" not in t:
    block = ('<h2>客室タイプの違い</h2><p>3タイプとも客室に、チラーで常時12℃に保たれた水風呂があります。違いは広さと、湯船・椅子・ロウリュです。</p>'
             '<ul><li><strong>Saunaダブル〜青葉〜</strong>：38㎡・定員1〜2名。インフィニティチェア1台＋アウトドアチェア1台。</li>'
             '<li><strong>Saunaツイン〜晩翠〜</strong>：51㎡・定員1〜2名。水風呂と湯船が別。インフィニティチェア2台。温度ダイヤルで80／90／100℃に調整可。</li>'
             '<li><strong>ロイヤルSaunaツイン〜花京院〜</strong>：68㎡・定員1〜4名。水風呂と湯船が別。インフィニティチェア2台＋アウトドアチェア1台。セルフロウリュ可。</li></ul>'
             '<p>館内の個室サウナ7室は、宿泊者限定の別設備です（客室の設備とは分けて数えています）。</p>\n')
    i = t.find("<h2>スペック</h2>")
    if i >= 0:
        t = t[:i] + block + t[i:]
        assert A8 in t; p.write_text(t, encoding="utf-8"); bump("richmond_compare_added")

# ---- S2-3: 富士青藍の料金 (運営発表) を初回CTAの前に出す ----
p = ROOT / "hotel" / "fuji-seiran.html"
t = p.read_text(encoding="utf-8")
if "料金の目安：1室360,000円〜" not in t:
    anchor = '<div class="cta-slot">'
    i = t.find(anchor)
    if i >= 0:
        line = '<p class="cta-price-note">料金の目安：1室360,000円〜（税込・夕朝食付／運営会社の2025年5月発表。希望日の総額は予約先で確認してください）</p>\n'
        t = t[:i] + line + t[i:]
        assert A8 in t; p.write_text(t, encoding="utf-8"); bump("fuji_price_moved_up")

# ---- トップ (index.html) の直接編集分 ----
p = ROOT / "index.html"
t = p.read_text(encoding="utf-8"); orig = t
# P2-1: H1 と主CTAを「部屋を出ずに入れる」軸へ
t = t.replace('<h1>自分だけのサウナで<br><span class="accent">泊まる</span>。</h1>',
              '<h1>部屋を出ずに、<br><span class="accent">サウナに入る</span>。</h1>')
t = t.replace('<div class="hero-cta"><a class="btn" href="#areas">エリアから探す</a><a class="btn ghost" href="#feature">まず見てほしい3軒</a></div>',
              '<div class="hero-cta"><a class="btn" href="search/?type=room">客室内にサウナがある宿を探す</a><a class="btn ghost" href="search/">棟専用・館内貸切も含めて探す</a></div>')
# P1-1: 統計ラベルを宿泊可否の意味に限定
t = t.replace('<span class="stat-label">2人で入れることを確認した宿（軒）</span>',
              '<span class="stat-label">2名で泊まれることを確認した宿（軒）</span>')
t = t.replace('<p class="stats-note">全施設のページに、公式情報を確認した日付を記載しています。</p>',
              '<p class="stats-note">掲載数は個別ページのある軒数です（ほかに補欠掲載1軒）。全施設のページに、公式情報を確認した日付を記載しています。</p>')
# P1-3: 中部地方50軒「掲載最多」は関西地方53軒と矛盾するため順位表現を外す (2ページ)
t = t.replace('名古屋・熱海・金沢・軽井沢・河口湖・高山・伊勢志摩など、掲載最多のエリア。',
              '名古屋・熱海・金沢・軽井沢・河口湖・高山・伊勢志摩など、温泉地と都市の両方から選べるエリア。')
# チラー特集カードの軒数・看板を新タイトルに合わせる
t = t.replace('水風呂が冷たい宿 — チラー付きの客室サウナ17軒', '水風呂が冷たい宿 — チラー付き水風呂のある宿16軒＋シャワーで冷やす1軒')
t = t.replace('対象客室にチラー付きの水風呂があると公式に確認できた17軒だけを集めました。10℃以下設定可の木更津、常時12℃の仙台、約16℃を保つ月岡と伊勢志摩。温度が数字で読める宿です。',
              '対象客室にチラー付きの水風呂があると公式に確認できた16軒と、チラー付きシャワーで冷やす1軒。10℃以下設定可の木更津、常時12℃の仙台、約16℃を保つ月岡と伊勢志摩。冬季休止の2軒は冒頭に明記しています。')
if t != orig:
    p.write_text(t, encoding="utf-8"); bump("index_fixed")

p = ROOT / "articles" / "sauna-rooms-nationwide.html"
t = p.read_text(encoding="utf-8"); orig = t
t = t.replace('名古屋・熱海・金沢・軽井沢・河口湖・高山・伊勢志摩など、掲載最多のエリア。',
              '名古屋・熱海・金沢・軽井沢・河口湖・高山・伊勢志摩など、温泉地と都市の両方から選べるエリア。')
if t != orig:
    p.write_text(t, encoding="utf-8"); bump("nationwide_fixed")

print(json.dumps(stats, ensure_ascii=False))
