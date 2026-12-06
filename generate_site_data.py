#!/usr/bin/env python3
"""サウなお宿 掲載データ正本の生成スクリプト (v7, 2026-12-06)

役割:
  1. hotel/*.html と area/*.html から施設一覧を機械抽出し facilities.json を再生成する
  2. facilities.json の実数で index.html / en/index.html の数字表示
     (data-gen 属性を持つ要素) を書き換える。数字を HTML に手書き固定しないための仕組み。

施設追加手順 (DESIGN.md v7 にも明記):
  施設ページ追加 + エリアページ反映 -> python3 generate_site_data.py -> 件数一致を確認 -> push
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]
AREAS = {"hokkaido":"北海道","tohoku":"東北","kanto":"関東","chubu":"中部","kansai":"関西","chugoku":"中国","shikoku":"四国","kyushu":"九州","okinawa":"沖縄"}
SUPPLEMENTARY = 1  # 補欠掲載1軒 (個別ページなし。index/関西カード表記が正本)

def main():
    # slug -> area
    slug_area = {}
    for slug in AREAS:
        text = (ROOT/"area"/f"{slug}.html").read_text(encoding="utf-8")
        for s in set(re.findall(r'href="\.\./hotel/([\w-]+)\.html"', text)):
            slug_area[s] = slug
    facilities = []
    for path in sorted((ROOT/"hotel").glob("*.html")):
        slug = path.stem
        text = path.read_text(encoding="utf-8")
        m = re.search(r"<title>([^<]+)</title>", text)
        name = (m.group(1).split("｜")[0] if m else slug).strip()
        loc = ""
        lm = re.search(r"<th>所在地・アクセス</th><td>([^<]+)</td>", text)
        if lm: loc = lm.group(1).strip()
        pref = next((p for p in PREFS if loc.startswith(p) or p in loc[:12]), "")
        facilities.append({
            "slug": slug, "name": name,
            "area": slug_area.get(slug, ""), "area_name": AREAS.get(slug_area.get(slug, ""), ""),
            "prefecture": pref, "location": loc,
            "has_agoda_a8": "a8mat" in text,
            "url": f"hotel/{slug}.html",
        })
    by_area = {k: sum(1 for f in facilities if f["area"] == k) for k in AREAS}
    prefs = sorted({f["prefecture"] for f in facilities if f["prefecture"]})
    data = {
        "generated_from": "hotel/*.html + area/*.html (mechanical extraction)",
        "individual_pages": len(facilities),
        "supplementary": SUPPLEMENTARY,
        "total": len(facilities) + SUPPLEMENTARY,
        "areas": len(AREAS),
        "prefectures": len(prefs),
        "prefecture_list": prefs,
        "agoda_linked": sum(1 for f in facilities if f["has_agoda_a8"]),
        "by_area": by_area,
        "facilities": facilities,
    }
    (ROOT/"facilities.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    # data-gen 属性の数字を実数へ差し替える
    repl = {
        "total": str(data["total"]), "pages": str(data["individual_pages"]),
        "supplementary": str(SUPPLEMENTARY), "areas": str(data["areas"]),
        "prefectures": str(data["prefectures"]), "agoda": str(data["agoda_linked"]),
    }
    for rel in ["index.html", "en/index.html"]:
        p = ROOT/rel
        if not p.exists(): continue
        t = p.read_text(encoding="utf-8")
        for key, val in repl.items():
            t = re.sub(rf'(<[^>]*data-gen="{key}"[^>]*>)[^<]*', rf'\g<1>{val}', t)
        for slug, cnt in by_area.items():
            t = re.sub(rf'(<[^>]*data-gen-area="{slug}"[^>]*>)[^<]*', rf'\g<1>{cnt}', t)
        p.write_text(t, encoding="utf-8")
    print(json.dumps({k: data[k] for k in ["individual_pages","supplementary","total","areas","prefectures","agoda_linked","by_area"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
