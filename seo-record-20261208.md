# サウなお宿 SEOパス実施記録（2026-12-08、sauna-seo-pass-20261208）

## 現状監査（実測・2026-12-08 13:50時点）

- 対象: HTML 454件（施設265軒／記事123本／エリア・都道府県ほか）。掲載265軒・都道府県47（facilities.json 実数）。
- title: 欠落1件（GSC所有権確認ファイルのみ＝対象外）、重複0件、平均44.6字、60字超5件、15字未満2件。
- meta description: 欠落1件（同上）、平均107.2字、160字超47件（全て施設ページ）、50字未満12件。
- canonical: 欠落2件（TEMPLATE-hotel.html と GSC確認ファイル＝いずれも公開ページではない）。
- OGP: 欠落2件（同上）。
- JSON-LD: 欠落3件（上記2件＋ en/index.html）。種別内訳 = BreadcrumbList 439／LodgingBusiness 265／Article 123／ItemList 63／FAQPage 3／WebSite・Organization 各1。構文エラー0（validate_site.py が全件照合）。
- 見出し: h1 欠落1件（GSC確認ファイルのみ）、h1複数0件。
- 画像 alt: 空alt 411/433件の内訳は、ほぼ全て装飾ロゴ（mark.svg、alt="" が正しい扱い）。ロゴを除く実質の欠落は背景装飾画像2件（トップと en の closing-real.jpg）のみで、装飾のため空altで問題なし。
- sitemap.xml: 450 URL。実ページとの差分 = articles/okinawa-sauna-rooms.html と en/ の2件が未収録（今回補完）。robots.txt は Sitemap 宣言あり・正常。
- 内部リンク: リンク切れ0件（validate）。到達不能ページは search/index.html のみ（ヘッダー検索導線＝JS経由で到達可能、実質孤立ではない）。
- 重い要素: assets 最大は dusk-totonoi.jpg 827KB（旧イラスト・現行ページ未使用）、ogp.jpg 529KB、hero-real.jpg 317KB。使用中画像は概ね許容範囲。
- Google Search Console: 登録済み（2026-12-05、URLプレフィックス https://saunaoyado.com/ を maoyamamoto0726@gmail.com で登録、HTMLファイル方式で所有権確認成功、sitemap送信済み）。まお本人パートなし。確認ファイル googlee60f24ba5b99b853.html は所有権維持のため残置。

## 狙うクエリ × 受け手ページ

正本は seo-target-queries.md。本命11ワードは全て受け手あり。新規ページは作らず、既存ページの最適化で対応した（受け手が無いクエリは無かった）。

## 実施した修正（apply-seo-pass-20261208.py で冪等適用）

1. トップ index.html: title を「サウナ付き客室のあるホテル・旅館265軒｜部屋の中で二人でサウナに入れる宿の図鑑｜サウなお宿」へ（og:title 同期）。「サウナ付き客室」「サウナ ホテル」「サウナ 旅館」の受け手として、客室サウナに絞った比較という差別化と「部屋の中で二人で入れる」核訴求を冒頭に集約。
2. articles/weekend-sauna-trip-guide.html（サウナ旅行の受け手）: title/h1/description/og を「サウナ旅行の計画ガイド｜週末に泊まりたいサウナ付き客室のある宿を9エリアから選ぶ」へ。
3. articles/private-sauna-hotels.html（プライベートサウナ 宿／個室サウナ 宿）: title/og:title を「プライベートサウナ・個室サウナのあるホテルと宿100軒｜客室サウナに絞ってエリア別に紹介」へ。
4. articles/couples-sauna-rooms.html（カップル サウナ 宿）: title を「カップルで泊まるサウナ付き客室の宿249軒｜二人で一緒に入れる宿を公式確認」へ。description は「部屋の中で二人で一緒にサウナに入れる」から始まる132字へ（validate の軒数表記「掲載265軒のうち、確認できた249軒」は維持）。キーフレーズ「日々の喧騒を忘れて、大切な人と最高のととのいを。」は変更なし。
5. en/index.html: description の stale な「256 stays」を実数265へ是正。JSON-LD（WebSite）を追加。
6. 施設ページ28件: 160字超の description を文末境界で短縮（事実の前半を保持、捏造なし、og:description 同期）。
7. sitemap.xml: articles/okinawa-sauna-rooms.html と en/ を追加（全452 URL）、変更4ページの lastmod を 2026-12-08 へ更新。

## 検証と push

- validate_site.py: 不一致0件／内部リンク切れ0件／単調さ警告0件。
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は無変更（validate の a8mat 保全チェック通過）。
- push（head d52c66d7 を確認、forceなし、分割push）: dbf89671（基幹8ファイル）／ae4ff5bc・efceceb2・7e019536・5f825b9c（施設28件）。
- 公開確認: ライブブラウザで実施（結果は本記録末尾に追記）。

## 残件（次回以降）

- description 160字超が残る19件（記事ページ中心: 東京174字・群馬193字など。記事は詳細な固有情報を含むため一律短縮せず、個別判断で対応）。
- 順位の初回計測: GSC 検索パフォーマンスで本命クエリの順位を取得し seo-target-queries.md の順位記録欄へ記入する（ブラッシュアップループの継続項目「SEO順位チェック」として台帳へ接続済み）。
- 未使用の重い旧素材（dusk-totonoi.jpg 827KB 等）の整理は任意（表示速度への実害なし）。

## 振り返り

- うまくいった点: 監査を機械計測で先に固定したことで、「alt欠落411件」のような見かけの異常が装飾ロゴの正しい空altだと切り分けられ、無駄な全件修正を避けられた。本命クエリは全て受け手が存在し、新規ページを作らず title/description の最適化だけで済んだ。
- 詰まった点: browser.open のキャッシュが push 前の版（18分前のクロール）を返し、新タイトルを確認できなかった。公開確認はライブブラウザ経由に切り替えた。
- 次回変えること: 公開確認は最初からライブブラウザで行う。description の長さは生成器側（施設ページ生成時）に160字上限の機械チェックを入れるのが本筋（validate への警告追加を次回検討）。
- 使った吸収知識: タイトルは「具体的な場面＋数字」型（トップ=265軒、カップル=249軒、プライベート=100軒と実数を入れた）、感情の言語化（カップル description の冒頭に「部屋の中で二人で一緒にサウナに入れる」体験の一文を置いた）。AIっぽさ点検: 実施（定型の詰め込みでなく受け手ごとに固有の文へ書き分けた）。
