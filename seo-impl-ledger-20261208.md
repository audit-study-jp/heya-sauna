# サウなお宿 SEO実装進捗台帳（2026-12-08 / agy）

- 戦略正本: `seo-strategy-agy-20261208.md`（全12クラスタ・388クエリ網羅）
- クエリ対応表: `seo-target-queries.md`
- 検証状態: `python3 validate_site.py` 不一致 0 件／内部リンク切れ 0 件／単調さ警告 0 件／正規URL数 = `sitemap.xml` 収録数 = 425 件（19:50並行便追加の2記事を含む全自己canonicalページ完全一致）／`a8mat` 文字列（`4BGK7W+GFT3SY+4X1W+BW8O2`）無変更確認済み。
- AIっぽさ点検: 実施（定型ラベルボックス・数字カウント見出し・最上級表現ゼロ、施設固有の公式確認事実と場面描写・未確認項目の正直な開示を確認）。
- 体験想像の点検: 実施（新規4大ハブ記事とも熱→水→外気の場面描写と感覚の具体を含め、条件検索・個別施設ページへの導線を配置）。

---

## 1. 実装済み施策ログ（P0 全件完了）

| 施策ID | 施策名 | 対象ページ | 実施内容 | pushコミット |
|---|---|---|---|---|
| **Phase 1** | SEO戦略・クエリ網羅・実装設計書の作成 | `seo-strategy-agy-20261208.md` | 旅行×サウナ 12クラスタ・388クエリ網羅と勝ち筋判定、受け手対応表（新規4大ハブ＋P1候補6本）、P0〜P2優先順位、内部リンク＆JSON-LD設計、正攻法インデックス促進策、GSC週次計測・判定ラインを策定 | `865e701ca0a93abe65141f6d88994db4bcd1a34d` |
| **P0-1** | 都道府県47受け皿ページの title／OGP 実軒数＆比較訴求化＋県内深掘り導線 | `/area/<地方>/<都道府県>.html`（45件）、`area/hokkaido.html`、`area/okinawa.html`、`generate_site_data.py` | 全47都道府県の `<title>`・`og:title` を `{都道府県}のサウナ付き客室・プライベートサウナ宿{N}軒｜ホテル・旅館を比較｜サウなお宿` へ最適化。観光地深掘り記事がある15道県ページに深掘り記事への内部リンクを追加。生成器の title テンプレートも同期 | `865e701ca0a93abe65141f6d88994db4bcd1a34d` |
| **P0-4 (施設・固定ページ)** | 施設28件・E-E-A-T固定ページ・条件検索・トップのメタデータ＆JSON-LD強化 | `hotel/*.html` 対象28件、`about.html`、`standards.html`、`search/index.html`、`index.html` | 施設ページの60字超 title 5件を簡潔化、短小（60字未満）22件・超長（160字超）1件の description を各施設の公式確認事実のみで85〜145字へ最適化（`LodgingBusiness` JSON-LD 同期）。`about.html` / `standards.html` の title・description 拡充、`standards.html` の `og:url` 不一致修正、`AboutPage`/`WebPage` JSON-LD 追加。`search/` の title・`BreadcrumbList` JSON-LD 追加、トップ `WebSite` JSON-LD 強化 | `33e82be7d6f96edf23942683a17f937f3666e587` |
| **P0-3a/b & P0-4c (記事群)** | 全自己canonical記事のパンくず正規化・非正規URLリンク撤廃・長文description適正化 | 自己canonical `articles/*.html` 93件（既存91件＋並行便新着2件） | `BreadcrumbList` JSON-LD 第2階層 `#read` を正規一覧 `https://saunaoyado.com/articles/` へ統一し、可視 `.crumb` も3階層へ統一。旧都道府県記事（canonical統合済み）へ向いていた非正規リンクを `/area/` 正規URLへ一括付替（残存0件）。160字超の description 15件を固有事実を保ったまま120〜155字へ調整 | `d793f069ca514cfbb87a6cd54a66c4fcbb0a6401` / `97009536946c6d4ec81305f4f8558c1505c0bd3e` / `a4bbb2d7a5e6d91744462421861cfa9354a6c3d0` |
| **P0-2** | 4大ミッシングクラスタの新規総合ハブ記事作成 | `/articles/self-loyly-sauna-rooms.html`（102軒）、`/articles/cold-bath-sauna-rooms.html`（138軒）、`/articles/villa-cottage-sauna-rooms.html`（79軒）、`/articles/outdoor-air-bath-sauna-rooms.html`（90軒） | `facilities.json` の公式確認データに基づき4本の総合ハブを新設。方式・地域別キュレーション、9エリア別件数＋ `/search/` 条件付きディープリンク、よくある質問、`Article` + `BreadcrumbList` + `ItemList` + `FAQPage` JSON-LD を実装 | `0d1aee3416c36bb25fd00d71a706f7713c93e170` |
| **P0-3c** | 新設4大ハブの内部リンク網接続・一覧同期・`sitemap.xml` ＆対応表更新 | `index.html`、`articles/index.html`、`articles/sauna-rooms-nationwide.html`、`articles/private-sauna-hotels.html`、関連ガイド・子特集10本、`sitemap.xml`、`seo-target-queries.md` | トップ `#read` 特集先頭および `ItemList` JSON-LD へ新設4ハブを追記（再生成なし）、`articles/index.html`（全97本）同期、全国まとめ・プライベートまとめ・関連ガイド10本から親ハブへの内部リンク追加、`sitemap.xml`（全425正規URL）更新、`seo-target-queries.md` 追記 | `a4bbb2d7a5e6d91744462421861cfa9354a6c3d0` / `b5a36897c726b8955dae461d58b051ba24c29251` |

---

## 2. 未実施分（P1／P2 バックログ：理由と次にやること）

P0（インデックス阻害要因の除去・都道府県47ページ強化・最大空白4クラスタの新規ハブ創設・内部リンクと構造化データの正規化）を本ランで完遂した。以下の P1／P2 施策は「1ランで薄いページを量産せず、初回インデックス波及と公式データ確認の進捗に合わせて段階投入する」方針により次回以降のランへ引き継ぐ。

| 優先度 | 施策ID・施策名 | 未実施の理由 | 次にやること（再開手順） |
|---|---|---|---|
| **P1** | **P1-1: 同行者・シーン別ハブ新設**（記念日・誕生日のラグジュアリー客室／家族・グループ4名以上総合） | P0で設備・形態の4大総合ハブを新設したため、まずはこの4ハブと既存カップル249軒・予算5万円以上37軒ハブのGSCクエリ初動を見てカニバリゼーションを避けて設計するのが最善であるため | `facilities.json` の `price_band=="over50000"` × `over-100sqm` × `onsen-roten` の重なりを抽出し、`/articles/anniversary-luxury-sauna-rooms.html` と `/articles/family-group-sauna-rooms.html` を1本ずつ制作して `articles/index.html`・`sitemap.xml` へ反映する |
| **P1** | **P1-2: 観光地・都市サブエリア深掘りの残り**（福岡市内4軒・琵琶湖高島5軒・ニセコ留寿都4軒 ※本部町4軒・霧島3軒は同日19:50ブラッシュアップ便で完了） | 継続ブラッシュアップループの記事ローテーション（1ラン1〜2本）と歩調を合わせ、重複制作を防ぐため | `brushup-ledger.md` の最新記事一覧を確認のうえ、未作成の `fukuoka-city-sauna-hotels.html`（9HOTEL TENJIN／GREAT MORNING／Mei／GIRAFFE）と `biwako-takashima-sauna-villas.html` を順次作成し、福岡県・滋賀県ページから `data-seo-subarea` リンクを追加する |
| **P1** | **P1-3: 施設265ページから新設4大ハブへのボトムアップ関連リンク付与** | 全265施設HTMLの一括変更（265 blobs push）は並行ループとの競合ウィンドウを広げるため、まずトップ・全国まとめ・記事一覧・ガイド10本からのトップダウンリンク（P0-3c）を先行反映した | 並行ループのアイドル時間帯（毎時00〜15分または30〜45分）に、`facilities.json` の `loyly_status=="yes"` / `water_status in ("yes","chiller")` / `"villa" in sauna_type` / `outdoor_status=="yes"` に応じて各 `hotel/*.html` の「関連リンク」節へ該当ハブへのリンクを追加し、50件ずつ分割 push する |
| **P1** | **P1-4: 料金確認済み施設の `LodgingBusiness.priceRange` 構造化データ拡張** | 現在 `brushup-ledger.md` 単位6で料金確認（現在83/265軒）が継続中であり、`price-data.json` の期限管理と連動する生成器改修として入れるのが保守性が高いため | `price-data.json` の `price_budget_eligible` 施設に対し、施設ページ更新スクリプト側で `LodgingBusiness` JSON-LD に公式確認額ベースの `priceRange` を出力し、`validate_site.py` で期限切れ時の自動除去を担保する |
| **P2** | **P2-1: ブランド横断比較記事の拡充**（Rakuten STAY VILLA／COCO VILLA／FAV LUX／SANU） | Earthboat全11拠点記事のGSC検索パフォーマンス（ブランド指名比較クエリのCTR・CV貢献）をT+14〜30日で確認してから横展開するため | GSCで `Earthboat` 関連クエリの表示・クリックを確認後、掲載拠点数の多い `Rakuten STAY VILLA`（8拠点）→ `COCO VILLA`（5拠点）の順に比較記事を追加する |
| **P2** | **P2-2: 英語版 `/en/` の主要エリア展開と `hreflang` 双方向拡張** | 日本語正規425ページの初回Googleインデックス定着（T+14〜30日）が最優先であり、翻訳ページの同時大量追加による初回クロールバジェット分散を避けるため | 日本語インデックス登録数が250ページ（60%）を超えた段階で、インバウンド需要の高い Tokyo / Kyoto / Osaka / Hokkaido / Okinawa / Hakone / Fujigoko の英語ページを新設し `hreflang` を双方向設定する |
