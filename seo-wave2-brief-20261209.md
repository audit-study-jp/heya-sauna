# サウなお宿 SEO第2波 ブリーフ（2026-12-09、agy委任用）

対象: https://saunaoyado.com / リポジトリ audit-study-jp/heya-sauna / 作業dir ~/workspace/sauna-site/
正本: seo-impl-ledger-20261208.md（P0完了）, seo-strategy-agy-20261208.md, seo-target-queries.md, DESIGN.md
禁止: a8mat文字列 `4BGK7W+GFT3SY+4X1W+BW8O2` の変更、価格・施設情報の捏造（公式確認済み facilities.json / price-data.json のみ）、最上級表現、定型AI見出し。

## 実測済み現状（2026-12-09 muse確認）
- hotel/*.html 265件中、4大ハブ（self-loyly / cold-bath / villa-cottage / outdoor-air-bath）へのリンクは全て0件 → P1-3未実施。
- priceRange は83軒に既存（facilities.json ELIG=83と一致、price-data eligible 71軒は全て含まれる）。残り12軒は facilities側で price_min あり。期限切れは validate の F-P1-2/P2-5 チェックで担保済み。
- 該当件数: loyly_status==yes 102軒 / water_status in (yes,chiller) 138軒 / sauna_type に villa を含む 79軒 / outdoor_status==yes 90軒。
- 新規ハブ2本（anniversary-luxury / family-group）は未存在。

## agy担当（本ブリーフ）
P1-1: 以下2本を facilities.json 公式確認データのみで制作。既存ハブ（例 articles/self-loyly-sauna-rooms.html、articles/budget-over-50000.html、articles/large-group-sauna-rooms.html 等）のHTML構造・CSSクラス・JSON-LD（Article+BreadcrumbList+ItemList+FAQPage）・パンくず・フッター形式に厳密に合わせる。
1. articles/anniversary-luxury-sauna-rooms.html — 記念日・誕生日向け。price_band==over50000（49軒）を軸に、100㎡以上・露天温泉等の公式確認事実で絞った代表施設を場面描写付きで紹介。件数は実データで数えて title/description/H1 に反映。
2. articles/family-group-sauna-rooms.html — 家族・4名以上。capacity_max>=4（190軒）を軸に、一棟貸し・キッチン等の公式確認事実で整理。既存 large-group 特集と重複しない切り口（家族・子連れ文脈）にする。
各記事: 熱→水→外気の体験描写、感情の言語化、条件検索 /search/ と関連ハブへの導線、施設ページへのリンクを含むこと。完成したらファイルパスと各記事の掲載軒数・根拠条件を報告する（pushはしない、museが validate後にpushする）。

## muse担当（並行実施）
- P1-3: facilities.json 条件に応じて hotel/*.html の関連リンク節へ該当ハブリンクを追加するスクリプトを作成・実行し、50件ずつ分割push。
- P1-4: priceRange 83軒の網羅と price-data eligible との差分を検証し、validateで期限切れ自動除去が効くことを確認。不足があれば生成側で補う。
- GSC: 直接アクセス手段がないため site: 検索等で代替計測し、未達を明記。
