既存の属性名と area スラッグ体系は手元で確認できないため、仮名で書いています（`data-couple` など。実名に読み替えてください）。

## 1) 設計判断（状態モデルとURL仕様）

**状態は1オブジェクトに集約する**

```
state = { people:null|1|2|3|4, min:null|円, max:null|円, unknown:bool, area:null|slug, pref:null|slug, type:既存 }
```

**人数軸**
- 有効定員は `eff = max(data-capacity, couple_fit ? 2 : 0)`、判定は `eff >= people` の1式です。
- これで couple_fit のみの宿は 1人・2人に出て、3人・4人以上には出ません。
- 定員未確認（eff=0）は人数指定時に除外します。
- 「1人で」は定員上の判定で、1名予約可の保証ではありません。軸ラベル脇に「公式で定員を確認できた宿から」と添えます。

**予算軸**
- スライダーは線形にしません。実測が 11,200〜190,000円と裾が長く、線形だとつまみの大半が空振りになるためです。
- ビルド定数の停止点を使います: `STOPS = [15000,20000,25000,30000,40000,50000,60000,80000,100000,150000]`。右端の index 10 が「上限なし」です。
- 「未操作」はフラグでなく「右端にある」ことで表します。URL から復元でき、戻せば全件になります。
- 内部に `min` も持ちます。旧 `price=mid` と `o50` は上限だけでは表現できないためです。
- `min` に専用 UI は作らず、金額表示の横に「30,000円以上 ×」の解除タグを出します。
- `unknown` はユーザーの選択値で、既定は false です。実効値は `!priceOn || unknown` とします。
- チェックボックスは、価格条件なしなら checked+disabled、ありなら enabled で既定は外れた状態です。

**地域軸**
- `pref` は `area` の下位です。pref だけの URL は、ビルド埋め込みの `PREF_AREA` で親の地方を補完します。
- 両方あって矛盾する場合は pref を優先します。
- 地方を切り替えたら pref はクリアします。
- 下段の先頭は「関東すべて」（pref のみ解除）、上段の「すべて」は両方解除です。
- 都道府県が1つしかない地方（北海道など）は下段を出しません。
- 県チップの件数は、他の軸を適用した後の数に動的更新します。0件は消さずに薄く表示します。

**URL仕様**

| 軸 | 新クエリ | 旧クエリの読み替え |
|---|---|---|
| 人数 | `people=1〜4`（4は4人以上） | `who=couple` → people=2 |
| 予算 | `maxprice=<円>`、`minprice=<円>`、`unknown=1` | `u30` → max 30000／`mid` → min 30000, max 50000／`o50` → min 50000 |
| 地域 | `area=<slug>`、`pref=<slug>` | `area` はそのまま |
| タイプ | `type=` | 変更なし |

- 同じ軸に新旧が両方あれば新を優先します。
- 初回ロードでは URL を書き換えません。操作後に `replaceState` で新クエリだけ書き、`who` と `price` は削除します。
- `maxprice` が停止点以外の値（例: 35000）でも、その値で絞ります。つまみは「その値以上で最小の停止点」に置きます。
- 不正値は無視します。

**後方互換の注意2点**
- `who=couple` は 196軒から「196軒 ∪ 定員2以上」に広がります。意図した変更として、ビルドログに差分件数を出して確認してください。
- 旧 u30/mid/o50 の境界（未満か以下か）を現行 filter.js で確認してください。ちょうど 30,000円・50,000円の宿があれば、件数が変わらないよう読み替え値を 29999 などに調整します。

**トップのクイックフィルタ（リンク集のまま）**
- 人数: `1人で／2人で／3人で／4人以上` → `/search/?people=N`
- 予算: `〜2万円／〜3万円／〜5万円` → `?maxprice=20000|30000|50000`。行頭に「料金確認済み53軒から」と小さく添えます。
- 「5万円〜」はトップから外します。上限軸と意味が逆になるためで、予算記事の `price=o50` 導線は残ります。
- 地域: 地方リンクのまま（`?area=`）にします。遷移先で県チップが開いた状態になるので、県選びは検索側に任せます。
- 件数・停止点・スラッグは共通モジュール（例: `filter_spec.py`）に置き、両ビルドスクリプトから import します。

## 2) filter.js 改修要点

```js
const root  = document.querySelector('[data-filter-root]');
const STOPS = JSON.parse(root.dataset.priceStops);
const PREF_AREA = JSON.parse(root.dataset.prefArea);   // {gunma:"kanto",...}
const AREAS = new Set(Object.values(PREF_AREA));
const LEGACY_WHO   = { couple: 2 };                    // 旧値が他にあればここに足す
const LEGACY_PRICE = { u30:{max:30000}, mid:{min:30000,max:50000}, o50:{min:50000} };
const int = v => { const n = parseInt(v, 10); return n > 0 ? n : null; };

function readURL() {
  const q = new URLSearchParams(location.search), s = {};
  const p = int(q.get('people'));
  s.people = p && p <= 4 ? p : (LEGACY_WHO[q.get('who')] ?? null);
  const lp = (q.has('maxprice') || q.has('minprice')) ? null : LEGACY_PRICE[q.get('price')];
  s.max = lp ? (lp.max ?? null) : int(q.get('maxprice'));
  s.min = lp ? (lp.min ?? null) : int(q.get('minprice'));
  s.unknown = q.get('unknown') === '1';
  s.pref = PREF_AREA[q.get('pref')] ? q.get('pref') : null;
  s.area = s.pref ? PREF_AREA[s.pref] : (AREAS.has(q.get('area')) ? q.get('area') : null);
  s.type = q.get('type');                              // 既存処理のまま
  return s;
}

function match(card, s, skip) {
  const d = card.dataset;
  if (s.type && !typeMatch(d, s.type)) return false;   // 既存ロジック
  if (s.area && d.area !== s.area) return false;
  if (s.pref && skip !== 'pref' && d.pref !== s.pref) return false;
  if (s.people) {
    const eff = Math.max(+d.capacity || 0, d.couple === '1' ? 2 : 0);
    if (eff < s.people) return false;                  // 未確認(eff=0)もここで落ちる
  }
  if (s.min != null || s.max != null) {
    const pr = +d.priceMin || 0;
    if (!pr) return s.unknown;
    if (s.max != null && pr > s.max) return false;
    if (s.min != null && pr < s.min) return false;
  }
  return true;
}

function writeURL(s) {
  const q = new URLSearchParams(location.search);
  ['who','price','people','maxprice','minprice','unknown','area','pref'].forEach(k => q.delete(k));
  if (s.people) q.set('people', s.people);
  if (s.max != null) q.set('maxprice', s.max);
  if (s.min != null) q.set('minprice', s.min);
  if ((s.max != null || s.min != null) && s.unknown) q.set('unknown', '1');
  if (s.area) q.set('area', s.area);
  if (s.pref) q.set('pref', s.pref);
  history.replaceState(null, '', q.toString() ? '?' + q : location.pathname);
}
```

- **描画は一方向にする**: `apply(write)` は「state → カードの hidden → コントロール同期 → 件数 → （write時のみ）URL」の順で動かします。コントロールの値から state を読み戻しません。
- **スライダー**: `input` で `state.max` を更新して `apply(false)`、`change` で `apply(true)` を呼びます。`max < min` になったら `min` を捨てます。
- **スライダー表示の同期**: `value`、`aria-valuetext`（「3万円まで」「上限なし」）、塗り用の `--fill`、output の文言（`〜30,000円`＋「確認済み53軒中18軒」）を更新します。
- **チェックボックス**: `checked = !priceOn || state.unknown`、`disabled = !priceOn` です。
- **地域**: `[data-sub-for]` の `hidden` を `state.area` で切り替えます。県件数は `match(card, state, 'pref')` で集計し、`.chip-n` を更新します。0件は `aria-disabled="true"` にします。
- **並び順**: 未確認を含めた表示では、確認済みの該当宿を先に並べます（未確認カードに `order:1`）。
- **bfcache**: `pageshow` で `apply(false)` を再実行します。ブラウザが range の値を勝手に復元するためです。
- **リセット**: 既存のリセットボタンで `min/max/unknown/pref` も初期化します。

## 3) 生成HTML改修要点（build-phase2.py）

- **カード属性**: `data-area`（既存）に `data-pref="gunma"`、`data-capacity="6"`、`data-couple="1"`、`data-price-min="28600"` を追加します。値がなければ属性ごと出しません。
- **都道府県の導出**: `prefecture` の表記ゆれを正規化（「県」の有無など）し、47件のテーブル（JISコード順、名前→ローマ字スラッグ）に当てます。未知の値はビルドを失敗させます。
- **地方との対応**: 固定の地方表は使わず、各施設の既存 area から集計します。既存スラッグとずれないようにするためです。1県が複数地方にまたがったら警告を出し、`PREF_AREA` は件数の多い側にします。
- **ルート要素**: `data-price-stops` と `data-pref-area` を JSON で埋め込みます。

```html
<div class="filter-group" data-axis="people">
  <p class="filter-label">人数 <small>公式で定員を確認できた宿から</small></p>
  <button class="chip" data-people="" aria-pressed="true">すべて</button>
  <button class="chip" data-people="1">1人で</button> … <button class="chip" data-people="4">4人以上</button>
</div>

<div class="filter-group filter-price" data-axis="price">
  <label class="filter-label" for="f-price">予算の上限</label>
  <output id="f-price-out" for="f-price">上限なし</output>
  <button class="price-min-tag" hidden>30,000円以上 ×</button>
  <input type="range" id="f-price" min="0" max="10" step="1" value="10" aria-valuetext="上限なし">
  <label class="check"><input type="checkbox" id="f-unknown" checked disabled>料金未確認の宿も含める</label>
  <p class="filter-note">料金を確認できているのは53軒（11,200〜190,000円）。上限を決めるとこの中から探します。</p>
</div>

<div class="filter-group" data-axis="area">
  <div class="chip-row"><button class="chip" data-area="">すべて</button><button class="chip" data-area="kanto">関東</button>…</div>
  <div class="chip-sub" data-sub-for="kanto" hidden>
    <button class="chip chip--sub" data-pref="">関東すべて</button>
    <button class="chip chip--sub" data-pref="gunma">群馬<span class="chip-n">7</span></button>…
  </div>
</div>
```

- 県チップは宿が1軒以上ある県だけを、JISコード順（北から南）で並べます。
- 53軒・金額レンジ・`max="10"` はハードコードせず、ビルド値から出します。
- 料金の単位（1名か1室か）は、既存カードの表記にラベルを合わせます。
- ビルドログに次を出します: 定員解析数、couple数、people=1〜4 の各件数、旧couple との差分、料金確認数と min/max、地方×県の件数。
- `STOPS[0] >= 最安値` を assert します。左端で0件にならないようにするためです。

## 4) CSS追加要点

色は v9 の既存トークンに置き換えてください（下は仮名）。

```css
.chip-sub{margin:.5rem 0 0 .25rem;padding-left:.75rem;border-left:2px solid var(--line);
  display:flex;flex-wrap:wrap;gap:.375rem}
.chip--sub{font-size:.8125rem;padding:.25rem .625rem}
.chip-n{margin-left:.25em;font-size:.75em;opacity:.6;font-variant-numeric:tabular-nums}
.chip[aria-disabled="true"]{opacity:.35;pointer-events:none}

.filter-price output{font-size:1.125rem;font-weight:600;font-variant-numeric:tabular-nums}
.filter-price input[type=range]{appearance:none;width:100%;height:44px;background:transparent;margin:0}
.filter-price input[type=range]::-webkit-slider-runnable-track{height:2px;
  background:linear-gradient(to right,var(--accent) var(--fill,100%),var(--line) var(--fill,100%))}
.filter-price input[type=range]::-webkit-slider-thumb{appearance:none;width:22px;height:22px;margin-top:-10px;
  border-radius:50%;background:var(--bg);border:1.5px solid var(--accent)}
/* ::-moz-range-track / ::-moz-range-thumb / ::-moz-range-progress も同値で */
.filter-price input[type=range]:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.check{display:inline-flex;gap:.375rem;align-items:center;font-size:.8125rem}
.check input{accent-color:var(--accent)}
.check:has(:disabled){opacity:.55}
.price-min-tag,.filter-note{font-size:.75rem;color:var(--muted)}
```

- 下段は箱で囲まず、左の罫線1本とインデントだけで従属関係を示します。
- 影・グラデーション装飾・絵文字・角丸カードは足しません。トラックの gradient は塗り分け用で、装飾ではありません。
- 選択中の表現は、既存 `.chip` の active スタイルをそのまま使います。

## 5) 検証チェックリスト

**件数の突合（ビルドログとブラウザ表示）**
- [ ] people=1 が「定員確認済み ∪ couple_fit」の件数と一致する
- [ ] people=3、people=4 に、定員未解析で couple_fit のみの宿が出ない
- [ ] 定員未確認の宿は、人数「すべて」のときだけ出る
- [ ] maxprice=30000 と旧 `price=u30` が同数になる
- [ ] 旧 `mid`、`o50` が改修前と同数になる（改修前に件数を控えておく）
- [ ] 県チップの件数合計が、その地方の件数と一致する（他の軸が未指定のとき）

**URL**
- [ ] `?who=couple`、`?price=u30|mid|o50`、`?area=x`、`?type=x` とその組み合わせが動き、該当コントロールが選択状態になる
- [ ] `?price=mid` で「30,000円以上 ×」タグが出て、× で解除できる
- [ ] `?who=couple&people=3` は people=3 が勝つ
- [ ] `?pref=gunma` だけで関東が選択され、下段が開く
- [ ] area と pref が矛盾する URL は pref 側に補正される
- [ ] 不正値（`people=9`、`pref=xxx`、`maxprice=abc`）は無視され、全件表示になる
- [ ] 操作後の URL に `who` と `price` が残らず、リロードで同じ結果になる

**操作**
- [ ] スライダー右端で全件に戻り、チェックが checked+disabled になる
- [ ] スライダーを動かすとチェックが外れて有効になり、入れると未確認の宿が後ろに追加される
- [ ] 地方を切り替えると pref が解除される
- [ ] 北海道では下段が出ない
- [ ] 0件のときに空状態メッセージが出る
- [ ] リセットですべて初期化される
- [ ] 矢印キーでスライダーを操作でき、読み上げが「3万円まで」「上限なし」になる
- [ ] iOS Safari でつまみを掴める
- [ ] ブラウザの「戻る」で表示と状態がずれない

**表示・導線**
- [ ] 390px 幅で下段が折り返し、横スクロールが出ない
- [ ] JS 無効で全カードが表示される
- [ ] トップの各リンクの件数表示が、遷移先の結果件数と一致する
- [ ] 予算記事からの既存リンクを全パターン踏んで、結果を確認する