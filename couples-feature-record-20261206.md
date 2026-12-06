# カップル・夫婦特集（シーン軸 第1弾）実施記録 — 2026-12-06

まお要望（2026-12-06 12:35「カップル向けとか」「カップル・夫婦で楽しむみたいな」）に基づく実装。

## 選定基準（事実ベースのみ）
施設ページの公式確認済み記載から、次のいずれかを確認できる施設だけを対象とした（推測での追加はなし）。
- A: ととのいチェア類が2台ある（2人で並んで休める）
- B: 水風呂と湯船など風呂が2槽ある（2人で行き来できる）
- C: 対象客室の定員が2名（2名利用が仕様の客室）

判定方法: 全265ページを機械抽出（チェア2台／湯船2つ／定員2名のパターン）→ ヒット全件を文脈確認し、誤検出を除外した。
- 除外した誤検出例: sanrriott-south-villa（湯船2つの文脈なし）、satoyama-jujo-sen（「プライベートサウナ2か所」を誤検出）、arkwood-terrace-zao（最大9名のグループ向け）、coco-villa-okinawa-nakijin（最大12名）。

## 該当施設: 16軒
| slug | 基準 | 根拠（施設ページの公式確認済み記載） |
|---|---|---|
| richmond-sendai | A+B | インフィニティチェア2台（晩翠・花京院）／水風呂と湯船の2槽 |
| milione-jozankei | A | テラスにリクライニングチェア2台 |
| hakone-fuga | A | テラスにととのいチェア2脚 |
| hokkaido-hotel | A | テラスにととのい椅子2脚 |
| androoms-sapporo | C | プレミアツイン定員2名／貸切個室サウナも定員2名 |
| base-layer-kobe | C | SAUNA QUEEN ROOM 定員2名・クイーンベッド |
| ci-koriyama | C | 特別室は52.6㎡・各定員2名 |
| dansetsu-sapporo | C | サウナ付きプレミアツイン（39㎡）が定員2名 |
| fav-lux-miyazaki | C | 40㎡キング・定員2名のサウナ付き客室 |
| good-nature-kyoto | C | ガーデンビューテラスルーム定員2名・1日1室限定 |
| hotel-mazarium | C | サウナツイン定員2名 |
| hotel-nansui | C | Premium Sauna Suite 86㎡・定員2名（全33室中1室） |
| ishinoya-atami | C | サウナ定員2名 |
| lien-tono | C | 1泊2名まで・1日1組の古民家 |
| tennojaku-amakusa | C | スイート定員2名 |
| zumi-terrace-miyako | C | バレルサウナは定員2名推奨 |

エリア別: 北海道4／東北4／関東1／中部1／関西2／四国1／九州2／沖縄1（中国は0軒）。

## 実装内容
1. **タグ付け**: `generate_site_data.py` に `COUPLE_VERIFIED`（上記16軒＋根拠ラベル）を正本として組み込み、生成時に facilities.json へ `couple_fit` / `couple_basis` を出力。機械パターン検出は新規候補の警告専用（自動採用しない）ため、再生成で消えず、将来の追加候補も検出できる。
   - 備考: 生成器実行前後で facilities.json のハッシュが不変だった（並行タスクが先行実行した可能性）。内容は couple 16軒入りで正しく、他ファイルの巻き戻しもなし。
2. **特集ハブページ**: https://saunaoyado.com/articles/couples-sauna-rooms.html
   - ビルドスクリプト `build-article-couples.py`（facilities.json の couple_fit から自動生成）。
   - 冒頭はペルソナ原則（DESIGN.md）に基づき「客室にサウナがあると2人の滞在がどう変わるか」の情景から入り、選定基準3条件を明示。
   - 「まず見たい2軒」: リッチモンドホテル仙台（TV視聴・冷温2槽・イス2台）と定山渓万世閣ホテルミリオーネ（地上45mの展望・チェア2台・Bluetooth・香り）を公式確認済みの差分で詳述。
   - エリア別カード16軒（各カードに「2人の根拠」を明記）、FAQ 3問、JSON-LD（Article／BreadcrumbList／ItemList／FAQPage）は既存ハブと同水準。
3. **トップ導線**: index.html の「特集・読みもの」直前に「シーンから探す」セクションを新設し、カップル特集カードを配置（編集はこの1ブロックのみ。予算タスクのセクション・SEOのキーワード配置は不変）。
4. **sitemap**: 新記事URLを追加（priority 0.9）。

## push・公開確認
- push: commit `d930f989beb07a90d023736f60afb0bd34e0f2be`（6ファイル: generate_site_data.py / facilities.json / build-article-couples.py / articles/couples-sauna-rooms.html / index.html / sitemap.xml）。push 前 head は `0b9de909`、競合なし（force なし）。
- 公開確認: 記事 https://saunaoyado.com/articles/couples-sauna-rooms.html = HTTP 200（タイトル・根拠カード・「まず見たい2軒」を実取得で確認）、トップに「シーンから探す」＋特集リンク表示、sitemap に新URL あり。初回取得時は Pages 反映前で 404、約1分後に 200 を確認。

## 遵守事項の確認
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし。
- 施設の事実はすべて施設ページの公式確認済み記載の範囲。体験談形式の記述なし。有料申込なし。

## 将来のシーン軸への拡張余地
「シーンから探す」セクションは置き場として作ったため、第2弾以降はカード追加だけで拡張できる。候補: 記念日・贅沢（1日1組限定／最上位客室）／一人で静かに（1名利用・一棟貸し）／眺望重視（展望サウナ・オーシャンビュー）／犬と泊まれる（既存の pet-friendly 特集と接続）。各シーンとも今回同様「公式確認できた根拠がある施設だけ」の基準で選定する。
