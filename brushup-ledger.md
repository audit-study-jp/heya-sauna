# サウなお宿 ブラッシュアップ台帳（正本）

継続改善ループ `sauna-site-brushup-loop` の進捗正本。各ランはこのファイルを読んで次の単位を実行し、完了を記録する。

## 完了済み
- 2026-12-05 改名「サウなお宿」・ドメイン切替・HTTPS化・SEO総仕上げ・Search Console 登録

## ⭐ 最上位方針（2026-12-05 23:56 まお指示）
**「サウナ付き客室を求めてる人は必ずうちのサイトで予約するようにしたい」** — このサイトを客室サウナ探しの予約の受け皿にする。3条件を全ループで常に意識する: ①網羅性（総ざらいで掲載を限界まで増やす）②全施設に agoda 予約リンク完備（プレースホルダを残さない）③来た人が迷わず総額確認→予約へ進める導線（監査ファイル booking-funnel-audit-20261206.md が現況の正本）
- 2026-12-05 SEO総仕上げ（sitemap/robots/JSON-LD/canonical）＋ Search Console 登録・サイトマップ送信
- 2026-12-05 ブラッシュアップ第1弾: 記事2本（選び方／週末サウナ旅）、施設10ページ本文補強、トップ「特集・読みもの」導線
- 2026-12-05 ブラッシュアップ第2弾: 施設20ページ本文補強（累計30/50）、特集記事1本（目的別・予算別）、style.css 可読性改善
- 2026-12-05 23:20 ブラッシュアップ第3弾: 施設10ページ本文補強（累計40/50。対象 9hotel-tenjin／canalis-baycourt／ci-koriyama／higenos-gujo／hotel-mazarium／kanohotel-soga／koyo-kaminoyama／maikovilla-kobe／mark-grand-hotel／minamikan-matsue）。残り10ページ（minato-toranomon／otanisanso／platanus-shinyokohama／rakuten-stay-villa-nikko／richmond-sendai／sengokuhara-cocon／soratomori／the-hive-tateyama／yuluumu-mito／yumotoso-kurokawa）。push 2コミット 0272006c…／f01438c0…。記録 brushup-loop-record-20261205-2320.md
- 2026-12-05 23:56 ブラッシュアップ最終便（第4弾）: 施設ページ本文補強の残り10ページ全件を補強し、累計50/50で単位1は完了（対象 minato-toranomon／otanisanso／platanus-shinyokohama／rakuten-stay-villa-nikko／richmond-sendai／sengokuhara-cocon／soratomori／the-hive-tateyama／yuluumu-mito／yumotoso-kurokawa）。push 2コミット 49427ab3…／bdfae21b…。公開確認は全10ページ HTTP 200＋新セクション表示、内部リンク切れ0件。記録 brushup-final-record-20261205.md

## 残りの単位（上から順に実行）
0. **掲載施設の総ざらい（2026-12-05 まお指示「限界まで掲載数増やそう」）**: 地域別リサーチ（facilities-sweep-*.md／facilities-candidates*.md）で公式確認できた客室サウナ宿を、ページ化して順次追加し続ける。候補が尽きたら地域別リサーチを再び回す。総施設数は都度トップページ・比較表・sitemap へ実数反映する
1. ~~施設ページ本文補強の残り~~ **完了（2026-12-05 23:56、累計50/50）**。新規施設を追加した場合は、その施設ページにも同形式の補強を最初から含める
2. A8リンク第3波の残件フォロー（sauna-a8-wave3-20261205 の結果を確認し、未発行・未挿入が残っていれば可能な範囲で前進。A8ログイン不可なら記録のみ）
3. 記事追加: テーマローテーション（エリア深掘り／サウナの入り方・ととのい方／水風呂ガイド／サウナ飯・周辺グルメは公式確認できる範囲／季節特集）。1ラン1本、内部リンク必須
4. 新規施設の発掘・追加（公式サイトで客室サウナを確認できた施設のみ。エリアの偏りを埋める。1ラン最大3施設、ページ作成＋エリアページ＋sitemap 反映まで）
5. デザイン／UX の継続監査（frontend-design／ui-ux-pro-max 観点で1ラン1テーマ: 写真の見せ方／比較表の読みやすさ／モバイルのCTA到達性 等。DESIGN.md v4 の範囲内）

## ルール
- 1ラン = 1単位（大きくても施設補強10ページまで）。終わったら台帳に日時・内容・push のコミットを記録する
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更しない。価格・施設情報は公式確認済みのみ、捏造しない
- index.html は再生成しない（追記・差し替えのみ）。DESIGN.md v4 を壊さない
- 単位が尽きたら「新規施設の発掘」と「記事追加」を交互に続ける（枯渇しない設計）
- 2026-12-06 施設追加第1便: 候補10件を公式再確認し9件掲載（FAV LUX 長崎／OND HOTEL／FAV LUX 宮崎／FAV LUX 鹿児島天文館／hotel nansui／小豆島 tou／レクー沖縄北谷／ZUMI TERRACE 宮古島／FAV LUX 飛騨高山）、総施設数 51→60軒。Auberge RUKAWA は公式一次確認が取れず見送り。push 3コミット d57655d…／e21a9ae…／e42cd59…、公開ページ全件 HTTP 200 確認。記録 facilities-add-record-20261206.md
- 2026-12-06 00:33 ブラッシュアップループ（3単位連続実行）: ①施設追加第2便＝候補第2弾から3件掲載（桜楽 Moana 青森／HOTEL MAI SAKURA MIYABI. 奈良／COVA KAKUDA 三重）、総施設数 60→63軒、空白県は秋田・和歌山のみに。push 26c811d…／21ed8b4…②A8第3波フォローは別便 T-028 が running のため記録のみ（実リンク挿入済み15件／プレースホルダ47件）③記事「客室サウナの水風呂ガイド」を追加（push 2e64ddb…）。全URL公開確認 HTTP 200。記録 brushup-loop-record-20261206-0033.md。次は候補第2弾の残り（One Suite THE GRAND／Villa MOTOBU／TOVILLA 新潟ほか）
- 2026-12-06 施設追加第2便: 新規15件掲載（One Suite THE GRAND／Villa MOTOBU／CLASS THE FIRST／FAV LUX札幌すすきの／TOVILLA新潟本町／HOTEL NUQU／Il Azzurri／玉響／HOTEL SOBOKU／里山十帖SEN／Rakuten河口湖の森／紬河口湖／グランドーム富士忍野／SAUNA VILLA然／SUI HAKUBA）、総施設数 63→78軒。push da2f4152…、公開ページ全件 HTTP 200。記録 facilities-add2-record-20261206.md
  - **施設追加の残件**: ①候補第2弾の見送り2件（730HOTELS石垣・casa mare江津）は公式サイト本文の一次確認が取れれば追加 ②中部総ざらい残り約14件（富士青藍／SKY-HILL伊豆高原／和楽別邸／Moon and Sun熱海／アルメリア ロゼオ／大田家／Others伊勢志摩／サウナイン妙高高原／Grappa／OLL富山／つる幸／芳泉 瑠璃／KANOA山中湖／GLAMDAY山ノ麓・川ノ音）③関東総ざらい32件 ④北海道東北総ざらい20件。次便は1便最大15件で継続
- 2026-12-06 00:50 ブラッシュアップループ（2単位連続実行）: ①施設追加第3便＝中部総ざらいの残り15軒を全件掲載（富士青藍／SKY-HILL伊豆高原／和楽別邸／Moon and Sun熱海／アルメリア ロゼオ／大田家／Others伊勢志摩／サウナイン妙高高原／Grappa／OLL富山／つる幸／芳泉 瑠璃／KANOA山中湖／GLAMDAY山ノ麓／GLAMDAY川ノ音）、総施設数 78→93軒（中部 24→39軒）、中部総ざらいの残件は解消。push 81d5ed1e…／9ed0a02b… ②記事「客室サウナのロウリュガイド」を追加（同 push 第2コミット）。全URL公開確認 HTTP 200、内部リンク切れ0件。記録 brushup-loop-record-20261206-0050.md。次の残件は関東総ざらい32件・北海道東北総ざらい20件
- 2026-12-06 予約導線第1便（booking-funnel）: 全92施設を機械監査。agoda実リンク15件／プレースホルダ75件／公式CTAのみ2件（完備率16.3%）。**A8発行便が拾うべき未完備リスト = プレースホルダ75件（対象は booking-funnel-audit-20261206.md の一覧が正本）＋公式のみ2件（hotel-hoqa／kusatsu-now、agoda掲載なしのため発行対象外の可能性あり・要確認）**。サイト側改善として、プレースホルダ内部メモ文の除去と導線文言化、比較表への「予約・総額」列追加、エリア案内ブロック追加を実施。記録 booking-funnel-record-20261206.md
