#!/usr/bin/env python3
# Wave-3 A8リンク挿入（2026-12-05/06）: 発行28件 + agoda未掲載5件は公式CTAへ
import pathlib, re, sys

BASE = pathlib.Path.home() / "workspace/sauna-site/hotel"
P = "https://px.a8.net/svt/ejp?a8mat=4BGK7W+GFT3SY+4X1W+BW8O2&a8ejpredirect="

LINKS = {
 "9hotel-tenjin.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fninehotel-tenjin%2Fhotel%2Ffukuoka-jp.html",
 "annex-umine.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fannex-umine%2Fhotel%2Fbeppu-jp.html",
 "arima-nebi.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Farima-hot-spring-ryokan-nebi%2Fhotel%2Fkobe-jp.html",
 "asunowa-fukui.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fasunowa-h86464797%2Fhotel%2Ffukui-jp.html",
 "awaumi-kawaguchiko.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fawaumi-fujikawaguchiko-resort-h42010286%2Fhotel%2Ffujikawaguchiko-jp.html",
 "canalis-baycourt.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fcanalis-baycourt-resort%2Fhotel%2Fosaka-jp.html",
 "ci-koriyama.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-c-i%2Fhotel%2Ffukushima-jp.html",
 "essence-karuizawa.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fessence-karuizawa%2Fhotel%2Fall%2Fkaruizawa-jp.html",
 "good-nature-kyoto.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fgood-nature-hotel-kyoto%2Fhotel%2Fkyoto-jp.html",
 "hakkei-yubara.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fyubara-onsen-hakkei%2Fhotel%2Fmaniwa-jp.html",
 "hotel-ao-kanazawa.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-ao-kanazawa%2Fhotel%2Fall%2Fkanazawa-jp.html",
 "hotel-mazarium.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-mazarium-h76153167%2Fhotel%2Fmorioka-jp.html",
 "kahou-tsukioka.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fshiratamano-yu-kahou%2Fhotel%2Fniigata-jp.html",
 "kanohotel-soga.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fkanohotel-and-cabin-chiba-soga%2Fhotel%2Fall%2Fchiba-jp.html",
 "kirinosato.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fkirishima-unkai-terrace-meisui-no-yado-kiri-no-sato%2Fhotel%2Fkirishima-jp.html",
 "koyo-kaminoyama.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-koyo%2Fhotel%2Fyamagata-jp.html",
 "lepo-chahal.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-lepo-chahal_3%2Fhotel%2Fall%2Fmatsuyama-jp.html",
 "maikovilla-kobe.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fseaside-hotel-maiko-villa-kobe%2Fhotel%2Fkobe-jp.html",
 "minamikan-matsue.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fminami-kan%2Fhotel%2Fizumo-jp.html",
 "minato-toranomon.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-minato-toranomon%2Fhotel%2Fall%2Ftokyo-jp.html",
 "moana-coast.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fresort-hotel-moana-coast%2Fhotel%2Fnaruto-jp.html",
 "otanisanso.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fryokan-otani-sanso%2Fhotel%2Fnagato-jp.html",
 "oyu-kaike.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fou-hotel_3%2Fhotel%2Fyonago-jp.html",
 "platanus-shinyokohama.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fhotel-platanus-shin-yokohama%2Fhotel%2Fyokohama-jp.html",
 "rakuten-stay-villa-nikko.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Frakuten-stay-villa-nikko%2Fhotel%2Fnikko-jp.html",
 "sengokuhara-cocon.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fh46244411%2Fhotel%2Fhakone-jp.html",
 "y-hotel-hiroshima.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fy-hotel%2Fhotel%2Fall%2Fhiroshima-jp.html",
 "yumotoso-kurokawa.html": P+"https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fryokan-yumotosou%2Fhotel%2Fminamioguni-jp.html",
}
OFFICIAL = {
 "biaclyn-hakodate.html": "https://www.biaclyn.com/wellness/",
 "higenos-gujo.html": "https://higenos.booking.chillnn.com/ja/",
 "soratomori.html": "https://soratomori.com/stay/",
 "the-hive-tateyama.html": "https://the-hive.jp/",
 "yuluumu-mito.html": "https://yuluumu.co.jp/stay/",
}
PAT = re.compile(r'<div class="cta-slot"><div class="cta-title">.*?</span></div>', re.S)

def cta(url):
    return ('<div class="cta-slot"><a class="btn gold" href="'+url+'" target="_blank" '
            'rel="sponsored noopener">agodaで空室と総額を確認する</a>'
            '<p>※この記事はアフィリエイト広告（PR）を含みます。</p></div>')
def official(url):
    return ('<div class="cta-slot"><a class="btn gold" href="'+url+'" target="_blank" rel="noopener">公式サイトで確認する</a>'
            '<p>空室・料金は公式サイトでご確認ください。</p></div>')

ok, fail = [], []
for name, url in LINKS.items():
    p = BASE/name; html = p.read_text(encoding="utf-8")
    if url in html: ok.append(name+" (already)"); continue
    html2, n = PAT.subn(cta(url), html)
    if n == 0: fail.append(f"{name}: placeholder not matched"); continue
    p.write_text(html2, encoding="utf-8")
    back = p.read_text(encoding="utf-8")
    if back.count(url) == n and "プレースホルダ" not in back and "4BGK7W+GFT3SY+4X1W+BW8O2" in back:
        ok.append(f"{name} x{n}")
    else: fail.append(f"{name}: verify url={back.count(url)} n={n}")
for name, url in OFFICIAL.items():
    p = BASE/name; html = p.read_text(encoding="utf-8")
    if url in html and "プレースホルダ" not in html: ok.append(name+" (official already)"); continue
    html2, n = PAT.subn(official(url), html)
    if n == 0: fail.append(f"{name}: placeholder not matched (official)"); continue
    p.write_text(html2, encoding="utf-8")
    back = p.read_text(encoding="utf-8")
    if back.count(url) == n and "プレースホルダ" not in back: ok.append(f"{name} official x{n}")
    else: fail.append(f"{name}: official verify failed")
print("OK:", len(ok), ok)
print("FAIL:", fail)
sys.exit(1 if fail else 0)
