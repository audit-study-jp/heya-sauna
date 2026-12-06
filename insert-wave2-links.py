#!/usr/bin/env python3
# Wave-2 A8リンクを施設ページへ差し込む（2026-12-05）
import pathlib, sys

BASE = pathlib.Path.home() / "workspace/sauna-site/hotel"
PREFIX = "https://px.a8.net/svt/ejp?a8mat=4BGK7W+GFT3SY+4X1W+BW8O2&a8ejpredirect="
PLACEHOLDER = ('<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div>'
               '<p>※この記事はアフィリエイト広告（PR）を含みます。予約リンクは発行準備中のため、'
               '現在はプレースホルダです。公開時にここへ agoda のリンクを設置します。</p></div>')

def cta(url):
    return ('<div class="cta-slot"><a class="btn gold" href="' + url + '" target="_blank" '
            'rel="sponsored noopener">agodaで空室と総額を確認する</a>'
            '<p>※この記事はアフィリエイト広告（PR）を含みます。</p></div>')

LINKS = {
    "cinqs-hotel.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fcinqs-hotel%2Fhotel%2Fosaka-jp.html",
    "giraffe-nakasu-haku.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fgiraffe-nakasu%2Fhotel%2Ffukuoka-jp.html",
    "androoms-sapporo.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-androoms-sapporo-susukino%2Fhotel%2Fsapporo-jp.html",
    "dansetsu-sapporo.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fdansetsu-sapporo%2Fhotel%2Fsapporo-jp.html",
    "new-akan-hotel.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fnew-akan-hotel%2Fhotel%2Fkushiro-jp.html",
    "richmond-sendai.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Frichmond-hotel-sendai%2Fhotel%2Fsendai-jp.html",
    "mark-grand-hotel.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-rafre-saitama%2Fhotel%2Fsaitama-jp.html",
    "base-layer-nagoya.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fbase-layer-hotel-nagoya%2Fhotel%2Fnagoya-jp.html",
    "edit-seven-gotemba.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Ffav-lux-fuji-gotemba%2Fhotel%2Fgotemba-jp.html",
    "ishinoya-atami.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fishinoya-atami%2Fhotel%2Fatami-jp.html",
    "androoms-naha.html": PREFIX + "https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-androoms-naha-port%2Fhotel%2Fokinawa-main-island-jp.html",
}

PLACEHOLDER_B = PLACEHOLDER[:-len('</div>')] + '<span class="cta-pending">リンク発行準備中</span></div>'

ok, fail = [], []
for name, url in LINKS.items():
    p = BASE / name
    html = p.read_text(encoding="utf-8")
    if url in html:
        ok.append(name + " (already)")
        continue
    n = html.count(PLACEHOLDER) + html.count(PLACEHOLDER_B)
    if n != 1:
        fail.append(f"{name}: placeholder count={n}")
        continue
    html = html.replace(PLACEHOLDER_B, cta(url)).replace(PLACEHOLDER, cta(url))
    p.write_text(html, encoding="utf-8")
    back = p.read_text(encoding="utf-8")
    if back.count(url) == 1 and "プレースホルダ" not in back:
        ok.append(name)
    else:
        fail.append(f"{name}: verify failed url={back.count(url)}")

# 草津ナウリゾートは agoda 未掲載 → 公式サイトCTAへ（HOQA方式）
p = BASE / "kusatsu-now.html"
html = p.read_text(encoding="utf-8")
official = ('<div class="cta-slot"><a class="btn gold" href="https://www.kusatsu-now.jp/room/" '
            'target="_blank" rel="noopener">公式サイトで確認する</a>'
            '<p>空室・料金は公式サイトでご確認ください。</p></div>')
if html.count(PLACEHOLDER) + html.count(PLACEHOLDER_B) == 1:
    html = html.replace(PLACEHOLDER_B, official).replace(PLACEHOLDER, official)
    p.write_text(html, encoding="utf-8")
    back = p.read_text(encoding="utf-8")
    if "kusatsu-now.jp/room" in back and "プレースホルダ" not in back:
        ok.append("kusatsu-now.html (official)")
    else:
        fail.append("kusatsu-now.html: verify failed")
else:
    fail.append(f"kusatsu-now.html: placeholder count={html.count(PLACEHOLDER) + html.count(PLACEHOLDER_B)}")

print("OK:", len(ok), ok)
print("FAIL:", fail)
sys.exit(1 if fail else 0)
