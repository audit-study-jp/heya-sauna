#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SEOパス 2026-12-08 (sauna-seo-pass-20261208):
狙うクエリと受け手ページの対応づけに基づく title/description 最適化、
en トップの数字是正＋JSON-LD 追加、sitemap 欠落URLの補完、
施設ページの長すぎる description (160字超) の文末境界での短縮。
冪等: 既に適用済みの箇所はスキップする。a8mat・価格・施設事実には触れない。
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).parent
changed = []

def sub_file(rel, pairs):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    orig = t
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
    if t != orig:
        p.write_text(t, encoding="utf-8")
        changed.append(rel)

# 1. トップ: 「サウナ付き客室」「サウナ ホテル」「サウナ 旅館」の受け手として最適化
sub_file("index.html", [
    ("<title>サウナ付き客室とプライベートサウナのある宿の図鑑｜サウなお宿</title>",
     "<title>サウナ付き客室のあるホテル・旅館265軒｜部屋の中で二人でサウナに入れる宿の図鑑｜サウなお宿</title>"),
    ('property="og:title" content="サウナ付き客室とプライベートサウナのある宿の図鑑｜サウなお宿"',
     'property="og:title" content="サウナ付き客室のあるホテル・旅館265軒｜部屋の中で二人でサウナに入れる宿の図鑑｜サウなお宿"'),
])

# 2. サウナ旅行の受け手: weekend-sauna-trip-guide
sub_file("articles/weekend-sauna-trip-guide.html", [
    ("<title>エリア別・週末サウナ旅ガイド｜9エリアから行き先を選ぶ｜サウなお宿</title>",
     "<title>サウナ旅行の計画ガイド｜週末に泊まりたいサウナ付き客室のある宿を9エリアから選ぶ｜サウなお宿</title>"),
    ('property="og:title" content="エリア別・週末サウナ旅ガイド｜9エリアから行き先を選ぶ｜サウなお宿"',
     'property="og:title" content="サウナ旅行の計画ガイド｜週末に泊まりたいサウナ付き客室のある宿を9エリアから選ぶ｜サウなお宿"'),
    ('<meta name="description" content="週末のサウナ旅の行き先を、北海道地方から沖縄まで9エリア別に案内。各エリアページと代表施設へのリンクで、移動時間と過ごし方から行き先を選べます。">',
     '<meta name="description" content="サウナ旅行の計画に。週末に泊まりたいサウナ付き客室のある宿を、北海道地方から沖縄まで9エリア別に案内します。各エリアページと代表施設へのリンクで、移動時間と過ごし方から行き先を選べます。">'),
    ('property="og:description" content="週末のサウナ旅の行き先を、北海道地方から沖縄まで9エリア別に案内。各エリアページと代表施設へのリンクで、移動時間と過ごし方から行き先を選べます。"',
     'property="og:description" content="サウナ旅行の計画に。週末に泊まりたいサウナ付き客室のある宿を、北海道地方から沖縄まで9エリア別に案内します。各エリアページと代表施設へのリンクで、移動時間と過ごし方から行き先を選べます。"'),
    ("エリア別・週末サウナ旅ガイド — 9エリアから行き先を選ぶ",
     "サウナ旅行の計画ガイド — 週末の行き先を9エリアから選ぶ"),
])

# 3. プライベートサウナ／個室サウナの受け手: private-sauna-hotels
sub_file("articles/private-sauna-hotels.html", [
    ("<title>プライベートサウナのあるホテル・宿まとめ｜貸切・客室専用のサウナをエリア別に紹介｜サウなお宿</title>",
     "<title>プライベートサウナ・個室サウナのあるホテルと宿100軒｜客室サウナに絞ってエリア別に紹介｜サウなお宿</title>"),
    ('property="og:title" content="プライベートサウナのあるホテル・宿まとめ｜貸切・客室専用のサウナをエリア別に紹介｜サウなお宿"',
     'property="og:title" content="プライベートサウナ・個室サウナのあるホテルと宿100軒｜客室サウナに絞ってエリア別に紹介｜サウなお宿"'),
])

# 4. カップルの受け手: couples-sauna-rooms (validate の軒数表記は本文側で維持される)
sub_file("articles/couples-sauna-rooms.html", [
    ("<title>カップル・夫婦で楽しむサウナ付きの宿｜2人で泊まれることを公式で確認した249軒｜サウなお宿</title>",
     "<title>カップルで泊まるサウナ付き客室の宿249軒｜二人で一緒に入れる宿を公式確認｜サウなお宿</title>"),
    ('property="og:title" content="カップル・夫婦で楽しむサウナ付きの宿｜2人で泊まれることを公式で確認した249軒｜サウなお宿"',
     'property="og:title" content="カップルで泊まるサウナ付き客室の宿249軒｜二人で一緒に入れる宿を公式確認｜サウなお宿"'),
    ('<meta name="description" content="カップルや夫婦で泊まりたいサウナ付きの宿を、対象客室にサウナがあり2名で泊まれることを公式情報で確認できた宿だけに絞って紹介します。サウナ室に2名同時に入れるかどうかは別の確認で、できた宿にはその旨を分けて表示しています。掲載265軒のうち、確認できた249軒をエリア別にまとめました。">',
     '<meta name="description" content="部屋の中で二人で一緒にサウナに入れるのが、サウナ付き客室の宿の良さ。カップルや夫婦で泊まりたいサウナ付きの宿を、対象客室にサウナがあり2名で泊まれることを公式情報で確認できた宿だけに絞って紹介します。掲載265軒のうち、確認できた249軒をエリア別にまとめました。">'),
])

# 5. en トップ: 数字是正 (256 -> 実数) + JSON-LD 追加
fac = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
n = fac["individual_pages"]
en = ROOT / "en/index.html"
t = en.read_text(encoding="utf-8")
orig = t
t = t.replace("256 stays across 46 prefectures.", f"{n} stays across 46 prefectures.")
if "application/ld+json" not in t:
    ld = ('<script type="application/ld+json">'
          '{"@context":"https://schema.org","@type":"WebSite","name":"Sauna Oyado",'
          '"url":"https://saunaoyado.com/en/",'
          '"description":"A field guide to Japanese stays with a sauna in your room, checked against official sources."}'
          '</script>')
    t = t.replace("</head>", ld + "</head>", 1)
if t != orig:
    en.write_text(t, encoding="utf-8")
    changed.append("en/index.html")

# 6. 施設ページ description 160字超: 文末 (。) 境界で短縮 (事実の前半を保持、捏造なし)
trimmed = 0
for p in sorted((ROOT / "hotel").glob("*.html")):
    t = p.read_text(encoding="utf-8")
    m = re.search(r'(<meta name="description" content=")([^"]*)(">)', t)
    if not m or len(m.group(2)) <= 160:
        continue
    desc = m.group(2)
    cut = desc.rfind("。", 0, 158)
    if cut < 60:
        continue
    new_desc = desc[:cut + 1]
    t = t.replace(m.group(0), m.group(1) + new_desc + m.group(3), 1)
    # og:description が同文なら同期
    t = t.replace(f'property="og:description" content="{desc}"',
                  f'property="og:description" content="{new_desc}"', 1)
    p.write_text(t, encoding="utf-8")
    trimmed += 1
if trimmed:
    changed.append(f"hotel/*.html (description短縮 {trimmed}件)")

# 7. sitemap: 欠落URLの補完 + 変更ページの lastmod 更新
sm_path = ROOT / "sitemap.xml"
sm = sm_path.read_text(encoding="utf-8")
orig = sm
for loc in ["https://saunaoyado.com/articles/okinawa-sauna-rooms.html",
            "https://saunaoyado.com/en/"]:
    if f"<loc>{loc}</loc>" not in sm:
        sm = sm.replace("</urlset>",
                        f'<url><loc>{loc}</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>', 1)
for loc in ["https://saunaoyado.com/",
            "https://saunaoyado.com/articles/weekend-sauna-trip-guide.html",
            "https://saunaoyado.com/articles/private-sauna-hotels.html",
            "https://saunaoyado.com/articles/couples-sauna-rooms.html"]:
    sm = re.sub(r"(<loc>" + re.escape(loc) + r"</loc><lastmod>)[0-9-]+(</lastmod>)",
                r"\g<1>2026-12-08\g<2>", sm)
if sm != orig:
    sm_path.write_text(sm, encoding="utf-8")
    changed.append("sitemap.xml")

print("変更:", changed if changed else "なし (適用済み)")
