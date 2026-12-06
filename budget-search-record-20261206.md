# 予算から探す v1 実装記録（2026-12-06）

まお要望（2026-12-06 12:33「予算から探せるようにもしたい」）への v1 実装。

## 1. データ監査結果

- 掲載施設: 265軒（個別ページ）＋補欠1軒 = 266軒
- 施設ページのスペック表に「価格」「料金」行がある施設: 57軒
- スペック表以外（本文）に金額表記がある追加候補: 7軒
- **採用（公式確認済みの対象客室1泊最安として帯判定可能）: 44軒 = 全体の16.6%**
- 除外: 20軒（下記）。金額情報なし: 201軒

### 帯の内訳（採用44軒）

| 帯 | 件数 |
|---|---|
| 〜15,000円（under15000） | 1 |
| 15,000〜30,000円 | 8 |
| 30,000〜50,000円 | 9 |
| 50,000円〜 | 26 |
| 料金未確認（unknown） | 221 |

### 判定基準

- 定義: 「客室サウナ付き対象客室の1泊最安目安（公式に明示があるもの）」。出典は各施設ページに記録済みの公式サイト・運営発表・公式予約表示の表記。
- 1名あたり表示で最少利用人数が併記されている場合は、その人数で合計した1室あたり金額を目安として採用し、換算であることを明記した（coral-resort-aoshima 18,000円/名×2名=36,000円／housen-ruri 41,800円/名×2名=83,600円／satoyama-jujo-sen 17,069円/名×4名=68,276円）。
- 客室タイプで価格が分かれる場合は、サウナ付き対象客室の最安を採用（rakuten-villa-kusatsu C・D 50,000円〜／sengokuhara-cocon 72,000円〜／rakuten-villa-kamogawa スタンダード 35,000円〜）。

### 除外した20軒と理由

スペック表に金額があるが採用しなかったもの:
- 貸切サウナ等の利用料のみで宿泊料が公式未確認: 9hotel-tenjin／androoms-sapporo／edit-seven-gotemba／hakkei-yubara／oyu-kaike（貸切風呂料）／richmond-sendai／namiji-notta（宿泊は確認中）
- 宿泊料ではない金額: hitaru-ishibashitei（サウナ利用オプション料）／kasumi-hanazumi（薪代）／ume-yamazoe（宿泊料の金額表示なし）
- 曖昧で対象客室の最安と特定できない: dd-sauna-okayama（3,000〜40,000円の内訳不明）／mifuneyama-rakuen（施設全体の目安レンジ）／rmogami-tozawa（タイプ別サウナ有無が要個別確認で対象客室の最安を特定できない）
- 現行性が確認できない: setre-himeji（2022年の運営発表。ページ自身が現行料金の公式確認を求めている）／yumoto-noboribetsu（2023年3月の運営発表）

本文に金額があるが採用しなかったもの:
- fav-lux-kagoshima（貸切サウナ別料金のみ）／minato-toranomon（宿泊料は公式未確認、延長料金のみ）／sou-rifu（朝サウナオプション料のみ）
- lentement-awaji（掲載チャネル一休.com のプラン価格で公式表示ではない。ページ自身が価格表示見送りを明記）
- villa-mon-temps-awaji（特定プランの一例で対象客室の最安と断定できない。ページ自身が価格表示見送りを明記）

本文から採用した2軒: erusa-rusutsu（運営の公式物件一覧 1室94,500円〜）／glammare-awaji（モルトドーム限定プラン 1棟99,000円〜・運営発表）

## 2. データモデル

- 正本ファイル `price-data.json` を新設（slug → price_min / price_band / price_basis / price_note）。帯は4帯＋unknown: under15000（15,000円未満）／15000-30000／30000-50000／over50000（50,000円以上）。
- `generate_site_data.py` を改修: 再生成時に price-data.json を facilities.json へ毎回マージし、`price_confirmed` と `by_price_band` の集計も出力する。再生成の冪等性を確認済み（2回連続実行で facilities.json のハッシュ不変）。
- 料金の更新手順: price-data.json を編集 → `python3 generate_site_data.py` → `python3 build-budget.py`。

## 3. UI 実装（v1）

- トップページ（index.html）の掲載数セクション直後・「エリアから探す」の前に「予算から探す」セクションを新設（build-budget.py がマーカー間で再生成する）。
- ハブページ3本を articles/ に新設。データモデルは4帯だが、under15000 の確認済みが1軒のみで単独ページが成立しないため、v1 の UI では下2帯を「〜30,000円」に統合した（無理に薄いページを作らない判断）:
  - https://saunaoyado.com/articles/budget-under-30000.html （9軒）
  - https://saunaoyado.com/articles/budget-30000-50000.html （9軒）
  - https://saunaoyado.com/articles/budget-over-50000.html （26軒）
- 各ハブは最安目安の安い順にカードを並べ、公式表記（price_basis）と換算注記を併記。「料金の見方」で基準と未確認施設の扱いを明示し、他の予算帯・全国まとめ・目的別記事へ相互リンク。Article／BreadcrumbList／ItemList の JSON-LD 付き。
- sitemap.xml にハブ3URLを追加。
- 既存の価格帯バッジ（DESIGN.md の3区分）は施設ページ側の表示として従来どおり。予算検索の4帯とは目的が異なるため統合していない（バッジは客室の格付け、予算帯は検索導線）。

## 4. 残作業（ブラッシュアップ台帳 単位6 に登録）

- 料金未確認221軒の公式料金確認を段階実施（1ラン10軒目安）。price-data.json 追記 → 生成器 → build-budget.py で反映。
- 特に 〜30,000円帯の母数拡大を優先（現9軒）。under15000 が複数軒になれば UI を4帯に戻す。
- 英語版トップへの予算導線は v1 では未対応（日本語版のみ）。

## 5. push・公開確認

- push: コミット `00d59342baf0175a382be57f706906b824224fdd`（11ファイル: price-data.json／generate_site_data.py／facilities.json／build-budget.py／index.html／articles/budget-*.html×3／sitemap.xml／brushup-ledger.md／本記録）。
- 公開確認（2026-12-06）: ハブ2本を実取得で確認済み。
  - https://saunaoyado.com/articles/budget-under-30000.html （9軒・最安順・公式表記と換算注記を表示）
  - https://saunaoyado.com/articles/budget-30000-50000.html （9軒・同上）
  - budget-over-50000.html は push 直後の取得で 404（Pages 反映ラグ）→ 他2本の反映後に再確認する申し送り。トップページの取得キャッシュも push 前のスナップショットのまま更新されず、セクション表示の実取得確認は次回ブラウザ機会へ申し送る（リポジトリ反映はコミットで確認済み）。
