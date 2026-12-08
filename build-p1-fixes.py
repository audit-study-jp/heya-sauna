#!/usr/bin/env python3
"""P1 fixes (units 9-15, 2026-12-06 critical review). Idempotent.
Data sources only: facilities.json / price-data.json / data/sauna-type.json /
hotel/*.html spec tables (already official-confirmed). No new facts.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).parent
A8 = "4BGK7W+GFT3SY+4X1W+BW8O2"
TYPE_LABEL = {"room": "客室サウナ", "villa": "棟・ヴィラ専用サウナ", "private": "貸切・プライベートサウナ",
              "other": "その他の形式", "unknown": "種別確認中"}
import html as _html_lib
def esc(x): return _html_lib.unescape(str(x)).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def type_label(slug, tm):
    parts = tm.get(slug, "").split()
    if not parts: return ""
    return "＋".join(TYPE_LABEL.get(p, p) for p in parts)

# ---------- unit 13 (data): price_unit derivation ----------
def derive_unit(basis):
    b = basis
    if re.search(r"／名|／1名|／人|1名料金|名利用時.*1名|／2名|名様", b) and ("／名" in b or "／1名" in b or "／人" in b or "1名料金" in b):
        return "1名あたり", True
    if "／棟" in b or "1棟" in b or "棟貸切" in b:
        return "1棟あたり", True
    if "／室" in b or re.search(r"1室|2名1室|ルームチャージ", b):
        return "1室あたり", True
    if "／泊" in b or "／2名" in b or "2名利用" in b or "2名まで" in b or "1泊2名" in b or "4名まで同一料金" in b or "平日総額" in b:
        return "1泊あたり（公式表記の条件どおり）", True
    if "税・サービス料込" in b or "税込" in b:
        return "1泊あたり（税込・公式表記）", True
    return "単位未確認（公式表記に単位の明記なし）", False

def unit13_data():
    p = ROOT/"price-data.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    n_elig = 0
    for slug, v in d["facilities"].items():
        unit, ok = derive_unit(v.get("price_basis",""))
        v["price_unit"] = unit
        v["price_budget_eligible"] = ok
        n_elig += ok
    d["price_unit_note"] = ("price_unit は price_basis（公式表記）の単位表記から機械的に切り出したもの。"
        "単位の明記がない施設は price_budget_eligible=false とし、予算フィルタ・予算ハブの対象外にする（単位13, 2026-12-06）。")
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"unit13 data: {len(d['facilities'])} facilities, budget_eligible={n_elig}")
    return d

# ---------- units 11/12/15: hotel pages ----------
SPEC_ROOM_KEYS = ["対象客室", "対象", "客室タイプ", "客室"]
def spec_rows(text):
    rows = {}
    for th, td in re.findall(r"<th>([^<]+)</th><td>(.*?)</td>", text, re.S):
        rows.setdefault(th.strip(), re.sub(r"<[^>]+>", "", td).strip())
    return rows

def hotel_pages(price_map, tm, facs):
    fac_by_slug = {f["slug"]: f for f in facs}
    stats = {"cross_removed_agoda":0, "cross_rebuilt":0, "cross_removed_empty":0,
             "couple_blocks":0, "room_blocks":0, "room_skipped":0, "notes_fixed":0,
             "titles_fixed":0, "cta_price_notes":0}
    for path in sorted((ROOT/"hotel").glob("*.html")):
        slug = path.stem
        t = path.read_text(encoding="utf-8")
        orig = t
        has_agoda = "a8mat" in t
        # --- unit 11: crosspromo ---
        if "area-agoda" in t:
            block_pat = re.compile(r'<section class="card area-agoda".*?</section>\n?', re.S)
            if has_agoda:
                t = block_pat.sub("", t)
                t = t.replace("<p>同じエリアでagoda予約できる宿は、この下にまとめています。</p>", "")
                stats["cross_removed_agoda"] += 1
            else:
                # rebuild with dedupe vs slugs linked elsewhere on the page
                fac = fac_by_slug.get(slug)
                m = block_pat.search(t)
                rest = block_pat.sub("", t)
                elsewhere = set(re.findall(r'href="([\w-]+)\.html"', rest)) | set(re.findall(r'href="\.\./hotel/([\w-]+)\.html"', rest))
                if fac:
                    agoda = [f for f in facs if f.get("has_agoda_a8") and f["slug"] != slug and f["slug"] not in elsewhere]
                    same_pref = [c for c in agoda if c["prefecture"] == fac["prefecture"]]
                    same_area = [c for c in agoda if c["area"] == fac["area"] and c["prefecture"] != fac["prefecture"]]
                    cands = (same_pref + same_area)[:3]
                    if cands and m:
                        lis = "".join(
                            f'<li><a href="{c["url"].split("/")[-1]}"><span class="area-agoda-name">{esc(c["name"])}</span>'
                            f'<span class="area-agoda-loc">{esc(c["location"])}</span></a></li>' for c in cands)
                        block = ('<section class="card area-agoda" aria-labelledby="area-agoda-h">'
                            '<h2 id="area-agoda-h" class="area-agoda-title">同じエリアでagoda予約できる宿<span class="pr-label">PR</span></h2>'
                            f'<p class="area-agoda-lead">{esc(fac["area_name"])}エリアで、agodaの予約リンクを設置済みの宿です。'
                            f'同じ{esc(fac["prefecture"])}の宿があれば先に並べています。リンク先は当サイトの施設ページです。</p>'
                            f'<ul class="area-agoda-list">{lis}</ul>'
                            '<p class="area-agoda-note">※予約リンクの設置状況で選んでおり、おすすめ順ではありません。サウなお宿はアフィリエイト広告（PR）を利用しており、リンク先の施設ページにはagodaの広告リンクがあります。</p></section>')
                        t = rest[:m.start()] + block + "\n" + rest[m.start():]
                        stats["cross_rebuilt"] += 1
                    elif m:
                        t = rest
                        stats["cross_removed_empty"] += 1
        # --- unit 12: couple display ---
        fac = fac_by_slug.get(slug)
        if fac and fac.get("couple_fit") and fac.get("couple_basis") and "data-couple-confirm" not in t:
            basis = "／".join(fac["couple_basis"])
            pair_badge = '<span class="fac-badge couple">サウナ2名同時利用可</span> ' if fac.get("sauna_pair_ok") else ''
            block = (f'<p class="couple-confirm" data-couple-confirm><span class="fac-badge couple">2名宿泊可</span> ' + pair_badge +
                     f'カップル・夫婦での利用について、公式情報で確認できたこと：{esc(basis)}。'
                     f'<a href="../articles/couples-sauna-rooms.html">カップル・夫婦で楽しむサウナ付き客室の特集へ戻る</a></p>\n')
            m = re.search(r"</table>", t)
            if m:
                t = t[:m.end()] + "\n" + block + t[m.end():]
                stats["couple_blocks"] += 1
            # related links: add couples link if a 関連リンク list exists and not present as list item
            if "../articles/couples-sauna-rooms.html" in t and "カップル・夫婦で楽しむサウナ付き客室の特集へ戻る" in t:
                pass
        # Astra followup 2026-12-08: 既存 couple-confirm にも sauna_pair_ok バッジを出す
        fac2 = fac_by_slug.get(slug)
        if fac2 and fac2.get("sauna_pair_ok") and "data-couple-confirm" in t and "サウナ2名同時利用可" not in t:
            t = t.replace('<span class="fac-badge couple">2名宿泊可</span> ',
                          '<span class="fac-badge couple">2名宿泊可</span> <span class="fac-badge couple">サウナ2名同時利用可</span> ', 1)
            stats["couple_pair_badges"] = stats.get("couple_pair_badges", 0) + 1
        # --- unit 15 + 13(cta note): room-confirm block before each cta-slot ---
        rows = spec_rows(t)
        room = next((rows[k] for k in SPEC_ROOM_KEYS if rows.get(k)), "")
        size = rows.get("広さ・定員", "")
        stype = rows.get("サウナ種別", "") or type_label(slug, tm)
        if "data-room-confirm" not in t:
            if room:
                # F-P1-4 (Fable 2026-12-07): スペック（広さ・種別）を連結しない。
                # 客室名として読める範囲（最初の文まで）だけをラベルにする。
                room_short = re.split(r"[。]", room)[0].strip()
                room_short = shorten_label(room_short)
                label = f'予約するのはこの部屋：{esc(room_short)}'
                block = (f'<div class="room-confirm" data-room-confirm><p>{label}</p>'
                         f'<p>予約画面で、この客室名を選んでください。</p></div>\n')
                t = re.sub(r'<div class="cta-slot">', block + '<div class="cta-slot">', t)
                stats["room_blocks"] += 1
            else:
                stats["room_skipped"] += 1
        # fix generic CTA notes containing など/または/spec-reference
        def fix_note(m):
            note = m.group(0)
            if ("など" in note or "または" in note or "スペック表「対象客室」欄に記載" in note) and room:
                stats["notes_fixed"] += 1
                # P1-4 (Astra 2026-12-07): 対象が複数タイプある宿で先頭だけに
                # 短縮しない。全タイプを「／」区切りのまま列挙する。
                short = shorten_label(re.split(r"[。]", room)[0], max_len=150)
                return f'※リンク先は宿全体のページです。ご予約の際は、サウナ付きの対象客室「{esc(short)}」のいずれかを選んでください。'
            return note
        t = re.sub(r"※リンク先は宿全体のページです[^<]*", fix_note, t)
        # unit 13: price-difference line near first CTA (agoda pages only, once)
        if has_agoda and "data-cta-price-note" not in t:
            line = '<p class="cta-price-note" data-cta-price-note>表示は公式サイトの料金です。Agodaの総額は日程・人数・税の扱いで異なります。</p>\n'
            m = re.search(r'(<div class="cta-slot">.*?</div>)', t, re.S)
            if m:
                t = t[:m.end()] + "\n" + line + t[m.end():]
                stats["cta_price_notes"] += 1
        # unit 15: title differentiation for non-room types
        tl = type_label(slug, tm)
        if tl and "room" not in tm.get(slug, "").split():
            for area_name in ["北海道","東北地方","関東地方","中部地方","関西地方","中国地方","四国地方","九州地方","沖縄"]:
                old = f"｜{area_name}のサウナ付き客室｜サウなお宿"
                if old in t:
                    new = f"｜{area_name}の{tl}のある宿｜サウなお宿"
                    t = t.replace(old, new)
                    stats["titles_fixed"] += 1
                    break
        if t != orig:
            assert A8 in t if "a8mat" in orig else True
            path.write_text(t, encoding="utf-8")
    print("hotel pages:", json.dumps(stats, ensure_ascii=False))
    return stats

def css():
    p = ROOT/"style.css"
    t = p.read_text(encoding="utf-8")
    if ".fac-badge.agoda" not in t:
        t += """
/* P1 fixes 2026-12-06 (units 10/12/13/15) */
.fac-item .fac-badge.agoda{background:#e7f0e4;color:#1d5c40}
.fac-item .fac-badge.stype{background:#f3ead9;color:#5d4f42}
.room-confirm{border:1px solid var(--line,#e0d2ba);background:#fffdf8;padding:12px 16px;margin:20px 0 0;border-radius:4px}
.room-confirm p{margin:4px 0;font-weight:600}
.couple-confirm{margin:12px 0;line-height:1.8}
.couple-confirm .fac-badge{font-size:12px;font-weight:600;border-radius:999px;padding:1px 9px;background:var(--wood-soft,#e8dcc3);color:var(--green-deep,#0f3524)}
.cta-price-note{font-size:12.5px;color:#5d4f42;margin:6px 0 0}
"""
        p.write_text(t, encoding="utf-8")
        print("css appended")

def shorten_label(s, max_len=60):
    bad_kws = ("確認中", "未確認", "運営発表", "公式")
    def _balance(txt):
        out, stack = [], []
        for ch in txt:
            if ch == "（":
                stack.append(len(out)); out.append(ch)
            elif ch == "）":
                if stack: stack.pop(); out.append(ch)
            else:
                out.append(ch)
        if stack:
            out = out[:stack[0]]
        return "".join(out)
    def _strip_bad(txt):
        out, i, n = [], 0, len(txt)
        while i < n:
            if txt[i] == "（":
                depth, j = 1, i + 1
                while j < n and depth > 0:
                    if txt[j] == "（": depth += 1
                    elif txt[j] == "）": depth -= 1
                    j += 1
                if depth == 0:
                    grp = txt[i:j]
                    if any(k in grp for k in bad_kws):
                        i = j; continue
                    inner = _strip_bad(txt[i+1:j-1]).strip(" 　・／、")
                    if inner:
                        out.append(f"（{inner}）")
                    i = j
                else:
                    break
            elif txt[i] == "）":
                i += 1
            else:
                out.append(txt[i]); i += 1
        return "".join(out)
    s = re.sub(r"（\s*）", "", _strip_bad((s or "").strip()))
    s = _balance(s).strip(" 　・／、")
    if len(s) <= max_len:
        return s
    if "／" in s:
        s_nospec = _balance(re.sub(r"（[^（）]*㎡[^（）]*）", "", s)).strip(" 　・／、")
        if 0 < len(s_nospec) <= max_len:
            return s_nospec
    limit = max(10, max_len - 3)
    cut = s[:limit]
    if cut.count("（") != cut.count("）"):
        return _balance(cut).rstrip("（／・、 　")
    for sep in ["／", "・", "、"]:
        i = cut.rfind(sep)
        if i >= 15 and cut[:i].count("（") == cut[:i].count("）"):
            return cut[:i].rstrip("（／・、 　") + " ほか"
    res = _balance(cut).rstrip("（／・、 　")
    if res and res != s and len(res) + 3 <= max_len:
        res += " ほか"
    return res

def main():
    price = unit13_data()
    # regenerate facilities.json so price_unit/eligible are merged (generate_site_data patched separately)
    tm = json.loads((ROOT/"data"/"sauna-type.json").read_text(encoding="utf-8"))
    facs = json.loads((ROOT/"facilities.json").read_text(encoding="utf-8"))["facilities"]
    hotel_pages(price["facilities"], tm, facs)
    css()
    return 0

if __name__ == "__main__":
    sys.exit(main())
