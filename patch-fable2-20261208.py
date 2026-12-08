#!/usr/bin/env python3
"""Fable残件修正 (2026-12-08, sauna-fable-fixes2) 冪等パッチ.
F-P3-1 CSS変数正名化 / F-P1-4 ラベル追加短縮 / F-P2-1 読みものカテゴリ化 /
F-P3-2 howto分類タクソノミー整合 / F-P1-3+F-P2-4 自前SVG視覚情報 (写真転載なし)
"""
import re, glob, os
ROOT = os.path.dirname(os.path.abspath(__file__))
def rp(p):
    with open(os.path.join(ROOT,p), encoding='utf-8') as f: return f.read()
def wp(p, t):
    with open(os.path.join(ROOT,p), 'w', encoding='utf-8') as f: f.write(t)

# ---------- F-P3-1: CSS ----------
css = rp('style.css')
css = css.replace('--green-soft', '--accent-soft').replace('--green-deep', '--accent-deep').replace('--green', '--accent')
css = css.replace('#c05f14', '#a34d0c')  # contrast 3.82 -> 5.15:1 on #f7f1e5 (small text OK)
if '.fac-thumb' not in css:
    css += """
/* fable2: search thumb (self-owned type visual, no photos) + read categories + spec visual */
.fac-item{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
.fac-thumb{flex:none;width:44px;height:44px;display:inline-flex;align-items:center;justify-content:center;font-family:var(--serif);font-weight:900;font-size:19px;color:#fffdf8;background:var(--accent);border-radius:3px}
.fac-thumb.ft-villa{background:#33677f}.fac-thumb.ft-private{background:#7a5a17}.fac-thumb.ft-other{background:#7a6a5c}
.read-cat{font-family:var(--serif);font-size:18px;margin:30px 0 10px;padding-left:10px;border-left:3px solid var(--accent)}
.spec-visual{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}
.spec-visual span{border:1px solid var(--line);background:var(--accent-soft);padding:6px 12px;font-size:13.5px;border-radius:3px}
.spec-visual b{font-family:var(--serif);margin-right:6px;color:var(--accent-deep)}
.taxonomy-note{border:1px solid var(--line);background:#fffdf8;padding:14px 18px;margin:24px 0;font-size:14.5px}
"""
wp('style.css', css)

# ---------- F-P1-4: label shortening ----------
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

gen = rp('build-p1-fixes.py')
if 'def shorten_label' not in gen:
    gen = gen.replace("                room_short = re.split(r\"[。]\", room)[0].strip()",
        "                room_short = re.split(r\"[。]\", room)[0].strip()\n                room_short = shorten_label(room_short)")
    gen = gen.replace("def main():", """def shorten_label(s):
    s = s.strip()
    if len(s) <= 60: return s
    m = re.match(r'^([^（]{2,30})（([^）]{2,40})）', s)
    if m:
        cand = f'{m.group(1)}（{m.group(2)}）'
        if len(cand) <= 60: return cand
    cut = s[:57]
    for sep in ['／', '・', '、', '（']:
        i = cut.rfind(sep)
        if i >= 20: cut = cut[:i]; break
    return cut.rstrip('（／・、 ') + ' ほか'

def main():""", 1)
    wp('build-p1-fixes.py', gen)

n_label = 0
for f in glob.glob(os.path.join(ROOT, 'hotel/*.html')):
    t = open(f, encoding='utf-8').read(); orig = t
    def repl(m):
        global n_label
        new = shorten_label(m.group(2))
        if new != m.group(2): n_label += 1
        return m.group(1) + new + m.group(3)
    t = re.sub(r'(予約するのはこの部屋：)([^<]{61,})(</p>)', repl, t)
    # ---------- F-P1-3: spec visual strip from confirmed spec rows ----------
    if 'data-spec-visual' not in t:
        rows = dict(re.findall(r'<tr><th>([^<]+)</th><td>([^<]+)</td></tr>', t))
        chips = []
        for key, kanji in [('サウナ', '熱'), ('水風呂', '水'), ('外気浴', '休')]:
            for k, v in rows.items():
                if key in k:
                    chips.append(f'<span><b>{kanji}</b>{v[:38]}</span>'); break
        if chips:
            strip = '<div class="spec-visual" data-spec-visual>' + ''.join(chips) + '</div>'
            t = re.sub(r'(</table>)', r'\1\n' + strip, t, count=1)
    if t != orig: open(f, 'w', encoding='utf-8').write(t)
print('labels shortened:', n_label)

# ---------- F-P2-4: search thumbs ----------
THUMB = {'room': ('客', ''), 'villa': ('棟', ' ft-villa'), 'private': ('貸', ' ft-private')}
for path in ['search/index.html']:
    t = rp(path)
    def trepl(m):
        typ = m.group(2); kanji, cls = THUMB.get(typ, ('泉', ' ft-other'))
        return f'{m.group(1)}<span class="fac-thumb{cls}" aria-hidden="true">{kanji}</span>'
    t2 = re.sub(r'(<li class="fac-item"[^>]*data-sauna-type=")([a-z]+)(")', lambda m: m.group(0), t)  # noop guard
    t = re.sub(r'(<li class="fac-item"[^>]*?data-sauna-type="([a-z]+)"[^>]*>)', lambda m: (m.group(1) + (f'<span class="fac-thumb{THUMB.get(m.group(2),("泉"," ft-other"))[1]}" aria-hidden="true">{THUMB.get(m.group(2),("泉",""))[0]}</span>')) if 'fac-thumb' not in m.group(1) else m.group(1), t)
    wp(path, t)
# generator: build-filter-upgrade.py card template gets thumb via post-step note
g = rp('build-filter-upgrade.py')
if 'fac-thumb' not in g:
    g += "\n# fable2 (2026-12-08): search thumbs are added by patch-fable2-20261208.py (data-sauna-type -> kanji thumb). Re-run it after regenerating search/index.html.\n"
    wp('build-filter-upgrade.py', g)

# ---------- F-P2-1: categorize top reading section (round6b: area/除外・代表6枚・/articles/導線) ----------
t = rp('index.html')
if '<h2 id="read">' in t:
    start = t.find('<h2 id="read">'); end = t.find('<section class="closing', start + 10)
    seg = t[start:end]
    # split cards by balancing divs
    cards, i = [], seg.find('<div class="card')
    _fc = seg.find('<h3 class="read-cat">')
    head = seg[:min(i, _fc) if _fc != -1 else i].rstrip()
    if '<h3 class="read-cat">' in seg:
        _chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', seg[_fc:])
        order = ['特集', 'エリア深掘り', '選び方・入り方ガイド']
        groups = {c: [] for c in order}
        for _ci in range(1, len(_chunks), 2):
            _cm = re.search(r'<h3 class="read-cat">\s*([^<（]+)', _chunks[_ci])
            _cname = _cm.group(1).strip() if _cm else '特集'
            _b = _chunks[_ci + 1] if _ci + 1 < len(_chunks) else ''
            _bi = _b.find('<div class="card')
            while _bi != -1:
                _d, _bj = 0, _bi
                while _bj < len(_b):
                    if _b.startswith('<div', _bj): _d += 1
                    elif _b.startswith('</div>', _bj):
                        _d -= 1
                        if _d == 0: _bj += 6; break
                    _bj += 1
                groups.setdefault(_cname, []).append(_b[_bi:_bj]); _bi = _b.find('<div class="card', _bj)
    else:
        while i != -1:
            depth, j = 0, i
            while j < len(seg):
                if seg.startswith('<div', j): depth += 1
                elif seg.startswith('</div>', j):
                    depth -= 1
                    if depth == 0: j += 6; break
                j += 1
            cards.append(seg[i:j]); i = seg.find('<div class="card', j)
        def cat(card):
            title = re.search(r'<h3><a[^>]*>([^<]+)', card)
            title = title.group(1) if title else ''
            if any(k in title for k in ['ガイド', '選び方', '入り方・ととのい方', '確認したい']):
                return '選び方・入り方ガイド'
            p = re.search(r'<p>([^<]{0,12})', card)
            lead = p.group(1) if p else ''
            if 'エリア深掘り' in lead: return 'エリア深掘り'
            return '特集'
        order = ['特集', 'エリア深掘り', '選び方・入り方ガイド']
        groups = {c: [x for x in cards if cat(x) == c] for c in order}
    def _is_area(card_html):
        _m = re.search(r'href=["\']([^"\']+)["\']', card_html)
        _h = (_m.group(1).lstrip('./').lstrip('/') if _m else '')
        return _h.startswith('area/')
    out = [head]
    kept_counts = {}
    for c in order:
        kept = [x for x in groups.get(c, []) if not _is_area(x)][:6]
        kept_counts[c] = len(kept)
        if kept:
            out.append(f'<h3 class="read-cat">{c}（{len(kept)}本）</h3>')
            out.extend(kept)
            out.append('<p class="read-cat-more"><a href="articles/">すべての記事を見る →</a></p>')
    t = t[:start] + '\n'.join(out) + '\n' + t[end:]
    wp('index.html', t)
    print('read cards categorized (max 6, no area/):', kept_counts)

# ---------- F-P3-2: howto taxonomy ----------
NOTE = ('<aside class="taxonomy-note" data-taxonomy-note><h3>この記事でのサウナの分類</h3>'
        '<p>当サイトの分類は、aboutページと同じ2軸で統一しています。場所の軸（客室内／棟・敷地内専用／館内貸切）と、利用条件の軸（貸切・プライベートかどうか）です。'
        'この記事で「客室サウナ」と書く場合は場所が客室内のものを指し、棟・敷地内専用や館内貸切はその都度書き分けます。</p></aside>')
for f in ['articles/how-to-choose-sauna-room.html', 'articles/how-to-totonou.html',
          'articles/cold-water-bath-guide.html', 'articles/loyly-guide.html',
          'articles/booking-checklist-sauna-room.html']:
    t = rp(f)
    if 'data-taxonomy-note' not in t:
        t = t.replace('</main>', NOTE + '\n</main>', 1); wp(f, t)
print('done')
