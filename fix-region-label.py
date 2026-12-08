#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""地方ラベル統一 (2026-12-08, まお指示「全て揃えよう」): 先行便 (中国地方, commit fb69d94d) の後続。
残りの地方名を全て「○○地方」形式へ統一する。
- 対象: 公開HTML全件 / JS / 生成・記事ビルド等の .py ソース / facilities.json の area_name
- 対象地方: 北海道・東北・関東・中部・関西・四国・九州 (+ 中国の残存も同時に畳む)
- 壊さない (保護): 既存の「○○地方」、URLパス、価格・施設情報、a8mat文字列、
  施設名 (北海道ホテル / 雲仙九州ホテル)、東北自動車道、関西空港、
  北海道の都道府県・住所文脈 (北海道+市郡町村 / 住所JSON-LDの addressRegion /
  都道府県リスト・辞書キー / （北海道・都市名）表記 / 北海道有数・北海道に初)、
  沖縄本島の小区分としての「中部」 (本島中部 / 北部・中部・南部 / ○○の中部、那覇)
- 「○○エリア」は「○○地方エリア」とせず「○○地方」に畳む (先行便と同ルール)
- 沖縄は地方名リストに含まれないため対象外 (現行の「沖縄」を維持)
使い方: python3 fix-region-label.py [--dry-run]
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent
DRY = "--dry-run" in sys.argv
SKIP_DIRS = {"preview", "build", "critical-review-20261206",
             "critical-review-20261207-astra", "critical-review-20261207-fable",
             "__pycache__"}
SELF = Path(__file__).name
REGIONS = ["北海道", "東北", "関東", "中部", "関西", "中国", "四国", "九州"]

_protected = []  # (token, original)

def protect(text, pattern, is_regex=False):
    """pattern に一致する箇所をプレースホルダへ退避し、変換後に復元する。"""
    if is_regex:
        def _sub(m):
            token = f"\x00P{len(_protected)}\x00"
            _protected.append((token, m.group(0)))
            return token
        return re.sub(pattern, _sub, text)
    token = f"\x00P{len(_protected)}\x00"
    if pattern in text:
        _protected.append((token, pattern))
        return text.replace(pattern, token)
    return text

def fix(text: str) -> str:
    global _protected
    _protected = []
    # 1) 固有名詞・都道府県/住所文脈・沖縄小区分を保護
    text = protect(text, "北海道ホテル")
    text = protect(text, "九州ホテル")          # 雲仙九州ホテル等の施設名
    text = protect(text, "東北自動車道")
    text = protect(text, "関西国際空港")
    text = protect(text, "関西空港")
    text = protect(text, "本島中部")              # 沖縄本島の小区分
    text = protect(text, "・中部・")              # 北部・中部・南部 (沖縄本島の小区分)
    text = protect(text, "の中部、那覇")          # 沖縄本島中部の言及
    text = protect(text, "北海道有数")            # 都道府県としての北海道
    text = protect(text, "北海道に初")            # 同上 (北海道に初めて)
    # 住所 JSON-LD / 都道府県フィールドの北海道
    text = protect(text, r'"addressRegion":\s*"北海道"', is_regex=True)
    text = protect(text, r'"prefecture":\s*"北海道"', is_regex=True)
    # 都道府県リスト・辞書の北海道 (PREFS / PREF_SLUG キー / CITY_PREF 値)
    text = protect(text, r'北海道(?="\s*:\s*"hokkaido")', is_regex=True)
    text = protect(text, r'北海道(?="\s*,\s*"[^"]*県")', is_regex=True)
    text = protect(text, r'北海道(?="\s*,\s*"[^"]*市"\s*:\s*"[^"]*県")', is_regex=True)
    # 住所としての北海道+市郡町村
    text = protect(text, r'北海道(?=[^の・</エ（「『"、。，：: 　]{0,6}?(?:市|郡|町|村))', is_regex=True)
    # （北海道・都市名）: ・の直後が地方名でない場合の北海道
    text = protect(text, r'北海道(?=・(?!東北|関東|中部|関西|中国|四国|九州))', is_regex=True)
    # 2) 既存の「○○地方」を保護 (二重化防止)
    for r in REGIONS:
        text = protect(text, r + "地方")
    # 3) ○○エリア → ○○地方 (トークン内に地方名を含めない: 含めると手順4の置換で壊れる)
    done_tokens = {}
    for i, r in enumerate(REGIONS):
        token = f"\x00DONE{i}\x00"
        done_tokens[token] = r + "地方"
        text = text.replace(r + "エリア", token)
    # 4) 残る単独の地方名 → ○○地方
    for r in REGIONS:
        text = re.sub(re.escape(r) + r"(?!地方)", r + "地方", text)
    for token, orig in done_tokens.items():
        text = text.replace(token, orig)
    # 5) 保護を復元
    for token, orig in reversed(_protected):
        text = text.replace(token, orig)
    return text

targets = []
for pat in ("*.html", "*.js", "*.py"):
    for p in ROOT.rglob(pat):
        rel = p.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if p.name == SELF:
            continue
        targets.append(p)

changed = {}
total = 0
for p in sorted(targets):
    t = p.read_text(encoding="utf-8", errors="ignore")
    new = fix(t)
    if new != t:
        # 増えた「地方」の数を概算の置換件数とする
        n = sum(new.count(r + "地方") - t.count(r + "地方") for r in REGIONS)
        changed[str(p.relative_to(ROOT))] = n
        total += n
        if not DRY:
            p.write_text(new, encoding="utf-8")

# facilities.json: area_name フィールドだけを対象に置換 (prefecture 等は触らない)
fj = ROOT / "facilities.json"
t = fj.read_text(encoding="utf-8")
new = t
fj_n = 0
for r in REGIONS:
    if r == "中国":
        continue  # 中国地方は設定済み
    pat = f'"area_name": "{r}"'
    fj_n += new.count(pat)
    new = new.replace(pat, f'"area_name": "{r}地方"')
if new != t:
    changed["facilities.json (area_name)"] = fj_n
    total += fj_n
    if not DRY:
        fj.write_text(new, encoding="utf-8")

print(f"{'DRY-RUN ' if DRY else ''}変更ファイル {len(changed)} 件 / 置換 {total} 件")
for k, v in sorted(changed.items()):
    print(f"  {k}: {v}")
