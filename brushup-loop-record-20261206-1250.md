# ブラッシュアップループ記録 2026-12-06 12:50

サイト: https://saunaoyado.com/

## 単位6（料金確認の継続）— 部分実施（確認10軒試行・採用1軒）
- 対象に選んだ10軒（FAV LUX長崎／MAZARIUM／THE MARK GRAND／リッチモンド東京スコーレ／OND HOTEL／C&I郡山／オールドルーキー木更津／CINQS／BASE LAYER神戸／FAV LUX札幌、ほかEarthboat全拠点・COCO VILLA全拠点）を公式サイト・公式予約・公式発表で確認。
- **採用1軒: Earthboat Minakami Hodaigi（宝台樹）44,000円〜（2名利用時・運営会社みなかみ宝台樹リゾートの公式発表/PR TIMES）** → price-data.json 追記（帯 30000-50000）→ generate_site_data.py → build-budget.py 反映。料金確認済み 44→45軒、未確認 221→220軒、30,000〜50,000円帯 9→10軒。
- 採用しなかった理由（基準どおり）: 都市型ホテルは公式の静的料金表がなく、公式予約は日付依存の動的料金のみ（「1泊最安の明示」に当たらない）。OTA（一休・楽天・じゃらん）の料金は公式表示ではないため不採用。FAV公式ポータルの最安表示はホテル全体の最安で対象客室（サウナスイート）の価格ではないため不採用。Earthboat他拠点・COCO VILLA各拠点の公式発表には価格記載なし（宝台樹のみ価格明記）。
- 次回への申し送り: 料金確認は「公式発表に価格が載る型」（開業リリース・運営発表）と「公式サイトに料金表を持つ小規模ヴィラ」に候補を絞ると効率が上がる。都市型ホテルは公式予約の動的料金しかなく、現基準では採用不可が続く見込み。

## 単位3（記事追加）— 実施
- 新規記事「伊豆で客室サウナ付きの宿を選ぶ」を追加: https://saunaoyado.com/articles/izu-sauna-rooms.html
  - 熱海を除く静岡県内5軒（富士青藍／Il Azzurri／SKY-HILL伊豆高原／edit x seven御殿場／和楽 別邸）を場所で分けて比較。水風呂・ロウリュの公式明記の有無を正直に書き分け、熱海記事・静岡県一覧・予算ハブへ内部リンク。title/description/canonical/OGP/JSON-LD（Article＋BreadcrumbList）付き、sitemap追加、トップへカード追加。
  - 内部リンク切れ0件（機械チェック済み）。
- 使ったスキル: website-copywriting-r7-checklist（場所→宿の順の構成・未確認事項の明記）／content-marketing-r7-checklist（エリア深掘りローテーション＋内部リンク集約）。変えた箇所: 記事構成と相互リンク。
- AIっぽさ点検: 実施（5軒それぞれの固有事実＝全5室スイート／バレル2室ロウリュ可／2室限定／SAUNAGE®／5棟全棟で書き分け、定型の美辞麗句なし）。
- 体験想像の点検: 実施（Il Azzurriの節で夕景の外気浴、富士青藍で熱→部屋の露天風呂の流れを描写。施設ページではなく記事のため写真順序・CTA配置は対象外）。

## push・公開確認
- push: 23a00e005757aa5461c74b839a6a77b6d5901d7a（9ファイル。初回は並行便のhead進行で422→head確認 d55da3df の上に積み直して成功、forceなし）
- 公開確認: https://saunaoyado.com/articles/budget-30000-50000.html に44,000円表示を確認（HTTP 200）。伊豆記事はタイトルを実取得で確認。トップ HTTP 200。

## 変更・追加したページ（個別URL）
- https://saunaoyado.com/articles/izu-sauna-rooms.html （新規）
- https://saunaoyado.com/articles/budget-30000-50000.html （10軒化）
- https://saunaoyado.com/articles/budget-under-30000.html （再生成）
- https://saunaoyado.com/articles/budget-over-50000.html （再生成）
- https://saunaoyado.com/ （伊豆記事カード追加＋予算セクション件数更新）
