# サウなお宿 SEO 狙うクエリ × 受け手ページ対応表

正本: 本ファイル（2026-12-08 SEOパスで新設）。順位計測は Google Search Console（登録済み・2026-12-05、対象プロパティ https://saunaoyado.com/）の検索パフォーマンスで月次確認し、本表の「順位」欄を更新する。ブラッシュアップループ台帳（brushup-ledger.md）の継続項目「SEO順位チェック」から参照される。

## 本命クエリ（まお指定）

| クエリ | 受け手ページ | 受け手の状態（2026-12-08） |
|---|---|---|
| サウナ付き客室 | / （トップ）＋ /articles/sauna-rooms-nationwide.html | トップ title を「サウナ付き客室のあるホテル・旅館265軒｜部屋の中で二人でサウナに入れる宿の図鑑」へ最適化済み |
| 客室 サウナ / サウナ 客室 | /articles/sauna-rooms-nationwide.html | title・冒頭文とも検索意図に一致（全国265軒・エリア別） |
| サウナ ホテル / サウナ 旅館 | / （トップ） | 大手旅行サイトが強い競合ワード。差別化は「ホテル・旅館の中で客室サウナに絞った比較」— トップ title にホテル・旅館＋265軒を明示済み |
| サウナ旅行 | /articles/weekend-sauna-trip-guide.html | title/h1/description を「サウナ旅行の計画ガイド」へ最適化済み（2026-12-08）。特集・都道府県ページへの導線で受ける |
| サウナ付き 部屋 / サウナ付き 宿 | /articles/sauna-rooms-nationwide.html | 冒頭で「泊まる客室そのものにサウナ室が付いている」と定義済み |
| 個室サウナ 宿 / プライベートサウナ 宿 | /articles/private-sauna-hotels.html | title に「プライベートサウナ・個室サウナのあるホテルと宿100軒」を明示済み（2026-12-08） |
| カップル サウナ 宿 | /articles/couples-sauna-rooms.html | title/description を「部屋の中で二人で一緒にサウナに入れる」訴求へ最適化済み（2026-12-08）。キーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は不変 |

## 地名系クエリ

| クエリ型 | 受け手ページ | 状態 |
|---|---|---|
| <都道府県> サウナ 宿 / サウナ付き客室 / サウナ ホテル | /area/<地方>/<都道府県>.html（北海道は /area/hokkaido.html、沖縄は /area/okinawa.html） | /area/ 側へ完全一本化済み（旧 /articles/<都道府県>-sauna-rooms.html は解説本文を /area/ 側へマージし、canonical 設定・sitemap 除外・内部リンク付替済み） |
| 東京 サウナ付き 宿 | /area/kanto/tokyo.html（12軒） | /area/ 側へ一本化・解説本文マージ済み |
| 大阪 サウナ付き 宿 | /area/kansai/osaka.html（11軒） | /area/ 側へ一本化・解説本文マージ済み |
| 京都 サウナ付き 宿 | /area/kansai/kyoto.html（4軒） | /area/ 側へ一本化・解説本文マージ済み |
| 箱根 サウナ付き 宿 | /articles/hakone-yugawara-sauna-rooms.html（7軒） | 固有 title 済み |
| 熱海 サウナ付き 宿 | /articles/atami-sauna-rooms.html（4軒） | 固有 title 済み |
| 別府 サウナ付き 宿 | /area/kyushu/oita.html（別府・由布院・日田 4軒） | 大分県ページ（/area/kyushu/oita.html、解説本文マージ済み）が受ける。別府単独ページは軒数不足のため作らない |

## テーマ系クエリ

| クエリ | 受け手ページ |
|---|---|
| インフィニティチェア サウナ 宿 | /articles/infinity-chair-sauna-rooms.html |
| 半露天風呂 サウナ 宿 | /articles/hanroten-sauna-rooms.html |
| （特集テーマ語全般） | /articles/ 配下の特集ページ群（123本・Article JSON-LD 付き） |

### 設備・形態4大総合ハブ（2026-12-08 agy P0新設）

戦略正本は `seo-strategy-agy-20261208.md`（全12クラスタ・388クエリ網羅）、実装台帳は `seo-impl-ledger-20261208.md`。

| クエリ | 受け手ページ | 受け手の状態（2026-12-08 agyパス） |
|---|---|---|
| セルフロウリュ ホテル / セルフロウリュ 宿 / ロウリュ 客室サウナ | /articles/self-loyly-sauna-rooms.html | 公式確認済み102軒の総合ハブとして新設（Article + BreadcrumbList + ItemList + FAQPage JSON-LD 完備） |
| サウナ付き客室 水風呂あり / 水風呂付き 客室サウナ / 客室サウナ 水風呂 ホテル | /articles/cold-bath-sauna-rooms.html | 専用水風呂・チラー確認済み138軒の総合ハブとして新設（代替冷水浴16軒との違いも明記） |
| 一棟貸し サウナ / サウナ付き ヴィラ / サウナ付き 貸別荘 / コテージ サウナ | /articles/villa-cottage-sauna-rooms.html | 棟・敷地内専用79軒の総合ハブとして新設（地域別・人数/付帯設備ハブ接続） |
| 外気浴 客室サウナ / 外気浴付き サウナ ホテル / 客室サウナ ととのいスペース | /articles/outdoor-air-bath-sauna-rooms.html | 専用外気浴スペース確認済み90軒の総合ハブとして新設（室内休憩14軒と区分明記） |
| <47都道府県> サウナ付き客室 / サウナ ホテル / 客室サウナ 旅館 | /area/<地方>/<都道府県>.html（北海道・沖縄は /area/ 直下） | 全47受け皿の title・og:title に実掲載軒数と「ホテル・旅館を比較」を反映、県内深掘り記事導線を追加 |

## 順位記録（GSCで月次更新・初回は週次インデックス計測と併用）

| 計測日 | クエリ | 順位 | 備考 |
|---|---|---|---|
| 2026-12-09 | 本命11クエリ一括 | 未計測（GSC直接取得不可） | 本便では GSC 検索パフォーマンスへの直接アクセス手段（API認証情報・コネクタ）が当環境になく、表示回数・クリック・平均順位は取得できなかった。次回は GSC ログイン済みブラウザ経路で取得する |
| 2026-12-09 | （代替計測）インデックス状況 | — | 公開 sitemap.xml は 462 URL を収録し全件送信状態。検索エンジン側で `articles/opened-2026-sauna-rooms.html` のインデックス・クロール（最終クロール約2時間前）を確認し、インデックス開始を確認。トップ・主要ページは HTTP 200 で公開中。本命11クエリの順位はドメイン公開4日目（2026-12-05公開）のため GSC 側の集計が始まるまで未確定 |
