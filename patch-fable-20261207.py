#!/usr/bin/env python3
"""Fableレビュー修正便 2026-12-07: F-P1-2/F-P1-4/F-P2-3/F-P2-5/F-P2-8 の恒常・一括パッチ。
冪等。価格の正本は price-data.json、カップル根拠の正本は generate_site_data.py。"""
import json, re, glob, io, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
log = []

# ---------- F-P1-2 + F-P2-3: price-data.json ----------
pd = json.load(open("price-data.json", encoding="utf-8"))
fac = pd["facilities"]
# 監査用語の読者語彙化 (F-P2-3)
note_fixes = {
    "lemon-farm-glamping": ("施設詳細表の5名条件を正とした", "施設詳細の料金表（5名利用時）の金額で掲載しています"),
    "bayfront-villa-tamate": ("施設詳細ページの料金表を正とした", "施設詳細ページの料金表の金額で掲載しています"),
    "sepia-hiruzen": ("（2026-12-06に特別プランの存在を確認し是正）", "（公式料金表で確認）"),
}
for slug, (old, new) in note_fixes.items():
    v = fac.get(slug)
    if v and old in (v.get("price_note") or ""):
        v["price_note"] = v["price_note"].replace(old, new); log.append(f"note:{slug}")
    if v and old in (v.get("price_basis") or ""):
        v["price_basis"] = v["price_basis"].replace(old, new); log.append(f"basis:{slug}")
# 時限・発表時点価格を予算判定から外す (F-P1-2)。表示自体は発表時点である旨を note で明示。
STALE = ["fuji-seiran", "hakone-fuga", "hotel-nansui", "kitanokaze-saryo", "oarai-park-hotel", "onesuite-the-grand"]
STALE_NOTE = "この金額は発表時点のものです。現行の料金は公式サイト・予約先で確認してください（予算帯の判定には使っていません）"
for slug in STALE:
    v = fac.get(slug)
    if not v: continue
    if v.get("price_budget_eligible"):
        v["price_budget_eligible"] = False; log.append(f"stale-ineligible:{slug}")
    if STALE_NOTE not in (v.get("price_note") or ""):
        v["price_note"] = ((v.get("price_note") or "") + " " + STALE_NOTE).strip(); log.append(f"stale-note:{slug}")
json.dump(pd, open("price-data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------- F-P2-5: generate_site_data.py の御船山カップル根拠から水風呂の断定を外す ----------
p = "generate_site_data.py"
s = open(p, encoding="utf-8").read()
old = "本館サウナ付新客室205・206 定員2名・客室付きプライベートサウナと水風呂"
new = "本館サウナ付新客室205・206 定員2名・客室付きプライベートサウナ（水風呂は確認中）"
if old in s:
    s = s.replace(old, new); open(p, "w", encoding="utf-8").write(s); log.append("gsd:mifuneyama")

# ---------- F-P1-4: build-p1-fixes.py の room-confirm 生成を客室名のみへ ----------
p = "build-p1-fixes.py"
s = open(p, encoding="utf-8").read()
old = """                parts = [room]
                detail = "・".join(x for x in [size, stype] if x)
                label = f'予約するのはこの部屋：{esc(room)}' + (f'（{esc(detail)}）' if detail else "")"""
new = """                # F-P1-4 (Fable 2026-12-07): スペック（広さ・種別）を連結しない。
                # 客室名として読める範囲（最初の文まで）だけをラベルにする。
                room_short = re.split(r"[。]", room)[0].strip()
                label = f'予約するのはこの部屋：{esc(room_short)}'"""
if old in s:
    s = s.replace(old, new); open(p, "w", encoding="utf-8").write(s); log.append("p1fixes:label")

# ---------- 施設ページ一括パッチ ----------
SPEC_KW = ("㎡", "定員", "公式発表", "確認中", "公式サイト", "ヒルトン")
def shorten_room(room: str) -> str:
    r = re.split(r"[。]", room)[0].strip()
    # スペック語を含む括弧節を落とす（客室名そのものの列挙は残す）
    def repl(m):
        inner = m.group(1)
        return "" if any(k in inner for k in SPEC_KW) else m.group(0)
    r2 = re.sub(r"（([^（）]*)）", repl, r)
    return r2.strip("・／ ") or r

OVERRIDES = {
    "sanu-awajishima-1st": "RAY棟 Medium（定員4名）／Large（定員6名）",
    "hotel-hisoca-ikebukuro": "全32室（ドライサウナ付き客室タイプ／ミストサウナ付き客室タイプ）",
}
STATUS_FIX = [("公式記載なし（未確認）", "公式で明記を確認できなかったため確認中"),
              ("公式表記なし（未確認）", "公式で明記を確認できなかったため確認中")]
for f in glob.glob("hotel/*.html"):
    slug = os.path.basename(f)[:-5]
    t = open(f, encoding="utf-8").read(); orig = t
    for a, b in STATUS_FIX:
        t = t.replace(a, b)
    # room-confirm ラベルの短縮
    def rc(m):
        inner = m.group(1)
        if not inner.startswith("予約するのはこの部屋："): return m.group(0)
        room = inner[len("予約するのはこの部屋："):]
        short = OVERRIDES.get(slug) or shorten_room(room)
        return f"<p>予約するのはこの部屋：{short}</p>"
    t = re.sub(r"<p>(予約するのはこの部屋：.*?)</p>", rc, t, flags=re.S)
    if slug == "sanu-awajishima-1st":
        t = t.replace("宿泊はSANUの予約の仕組み（会員／Stayプラン）を通ります。一般のOTA予約とは手続きが違うため、公式サイトの案内に沿ってください。",
                      "申し込みの手続きやプラン条件は予約先ごとに異なります。公式サイトのStayプランの案内もあわせて確認してください。")
    if slug == "hotel-hisoca-ikebukuro":
        add = "客室タイプごとのドライ／ミストの対応は、公式サイトの客室ページでタイプ名とあわせて確認してください。"
        if add not in t:
            t = t.replace("必ずドライサウナ付きの客室タイプを選んでください。", "必ずドライサウナ付きの客室タイプを選んでください。" + add, 1)
    if slug == "mifuneyama-rakuen":
        t = t.replace("客室付きプライベートサウナと水風呂", "客室付きプライベートサウナ（水風呂は確認中）")
    if slug == "bayfront-villa-tamate":
        t = t.replace("詳細ページの料金表を正とした", "施設詳細ページの料金表の金額で掲載しています")
    if t != orig:
        open(f, "w", encoding="utf-8").write(t); log.append(f"hotel:{slug}")

print("\n".join(log) if log else "no changes")
