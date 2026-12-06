#!/usr/bin/env python3
"""Fable構造レビュー実施フェーズ: トップ/英語版/生成系/固定ページの編集 (2026-12-06)
C: 数字セクション差し替え (index/en/build-v8/generate_site_data)
D: トップ「シーンから探す」を「特集・読みもの」へ統合
E: standards.html 新設 + about からのリンク + sitemap 追加
F: 英語トップへ注記
TEMPLATE: pending スロット文案を新文案へ
各置換は出現回数を検証し、想定外なら例外で止める。
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent


def replace(path, old, new, count=1):
    p = ROOT / path
    t = p.read_text(encoding="utf-8")
    n = t.count(old)
    if n != count:
        raise SystemExit(f"FAIL {path}: expected {count} occurrence(s), found {n} :: {old[:60]}")
    p.write_text(t.replace(old, new), encoding="utf-8")
    print(f"OK {path}: {old[:40]}... -> replaced")


# ---------- C: index stats ----------
replace(
    "index.html",
    '<div class="stat-v7"><span class="stat-num" data-gen="areas">9</span><span class="stat-label">エリア</span></div>'
    '<div class="stat-v7"><span class="stat-num" data-gen="agoda">43</span><span class="stat-label">agoda予約リンク設置済み（軒）</span></div></section>',
    '<div class="stat-v7"><span class="stat-num" data-gen="couple">125</span><span class="stat-label">ふたりで入れる根拠を確認した宿（軒）</span></div>'
    '<div class="stat-v7"><span class="stat-num" data-gen="price">45</span><span class="stat-label">料金を公式情報で確認した宿（軒）</span></div></section>'
    '<p class="stats-note">全施設のページに、公式情報を確認した日付を記載しています。</p>',
)

# ---------- C: en stats ----------
replace(
    "en/index.html",
    '<div class="stat-v7"><span class="stat-num" data-gen="areas">9</span><span class="stat-label">regions</span></div>'
    '<div class="stat-v7"><span class="stat-num" data-gen="agoda">43</span><span class="stat-label">stays with Agoda booking links</span></div></section>',
    '<div class="stat-v7"><span class="stat-num" data-gen="couple">125</span><span class="stat-label">Stays verified for two-person sauna use</span></div>'
    '<div class="stat-v7"><span class="stat-num" data-gen="price">45</span><span class="stat-label">Stays with rates checked against official sources</span></div></section>'
    '<p class="stats-note">Every stay page shows the date we last checked the official information.</p>',
)

# ---------- F: en hero note ----------
replace(
    "en/index.html",
    '<a class="btn ghost" href="#feature">Three stays to start with</a></div></div></section>',
    '<a class="btn ghost" href="#feature">Three stays to start with</a></div></div></section>'
    '<p class="en-note">Property detail pages are available in Japanese only. Links to individual properties on this page open Japanese-language pages.</p>',
)

# ---------- D: scene merge (index) ----------
COUPLES_CARD_OLD = (
    '<div class="card rv"><h3><a href="articles/couples-sauna-rooms.html">カップル・夫婦で楽しむサウナ付き客室 — 2人で並んでととのえる125軒</a></h3>'
    '<p>シーン特集 第1弾。客室にサウナがあり定員2名以上、イスが2台、湯船が2槽——「2人のため」の根拠を公式情報で確認できた宿だけを集めました。</p></div>'
)
SCENE_BLOCK = (
    '<h2>シーンから探す</h2>\n'
    '<p class="section-lead">誰と、どう楽しむかで選ぶ。シーンごとの特集をここに集めていきます。</p>\n'
    + COUPLES_CARD_OLD + '\n'
)
replace("index.html", SCENE_BLOCK, "")
COUPLES_CARD_NEW = (
    '<div class="card rv"><span class="card-label">特集</span><h3><a href="articles/couples-sauna-rooms.html">カップル・夫婦で楽しむサウナ付き客室 — 2人で並んでととのえる125軒</a></h3>'
    '<p>シーン特集 第1弾。客室にサウナがあり定員2名以上、イスが2台、湯船が2槽——「2人のため」の根拠を公式情報で確認できた宿だけを集めました。</p></div>\n'
)
replace(
    "index.html",
    '<h2>特集・読みもの</h2>\n<p class="section-lead">出かける前の夜に読みたい、熱と静けさの話。</p>\n',
    '<h2>特集・読みもの</h2>\n<p class="section-lead">ふたり旅の特集と、宿選びの参考になる記事をまとめました。</p>\n' + COUPLES_CARD_NEW,
)

# ---------- C: build-v8.py stats ----------
replace(
    "build-v8.py",
    '<div class="stat-v7"><span class="stat-num" data-gen="areas"></span><span class="stat-label">エリア</span></div>'
    '<div class="stat-v7"><span class="stat-num" data-gen="agoda"></span><span class="stat-label">agoda予約リンク設置済み（軒）</span></div></section>',
    '<div class="stat-v7"><span class="stat-num" data-gen="couple"></span><span class="stat-label">ふたりで入れる根拠を確認した宿（軒）</span></div>'
    '<div class="stat-v7"><span class="stat-num" data-gen="price"></span><span class="stat-label">料金を公式情報で確認した宿（軒）</span></div></section>'
    '<p class="stats-note">全施設のページに、公式情報を確認した日付を記載しています。</p>',
)

# ---------- C: generate_site_data.py repl keys ----------
replace(
    "generate_site_data.py",
    '"prefectures": str(data["prefectures"]), "agoda": str(data["agoda_linked"]),',
    '"prefectures": str(data["prefectures"]), "agoda": str(data["agoda_linked"]),\n'
    '        "couple": str(sum(1 for f in facilities if f.get("couple_fit"))), "price": str(data["price_confirmed"]),',
)

# ---------- TEMPLATE: pending slot ----------
replace(
    "TEMPLATE-hotel.html",
    '<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div>'
    '<p>※この記事はアフィリエイト広告（PR）を含みます。予約リンクは発行準備中のため、現在はプレースホルダです。公開時にここへ agoda のリンクを設置します。</p>'
    '<span class="cta-pending">リンク発行準備中</span></div>',
    '<div class="cta-slot"><div class="cta-title">agodaの予約リンクは準備中です</div>'
    '<p>このページから予約には進めません。日程が決まっている場合は、公式サイト（施設名で検索）で、スペック表にある棟・客室の空室と総額を確認してください。</p>'
    '<p>※サウなお宿はアフィリエイト広告（PR）を利用しています。このページに予約リンク（広告）はまだありません。</p>'
    '<span class="cta-pending">準備中（リンクなし）</span></div>',
)

print("all replacements done")
