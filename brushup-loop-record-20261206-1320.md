# ブラッシュアップループ記録 2026-12-06 13:20（3単位連続実行）

サイト: https://saunaoyado.com/

## 単位7: カップル・夫婦向け未確認施設の公式確認（12軒確認・6軒追加）
未検証リスト先頭の12軒を公式サイト本体で確認し、(a)対象客室・棟専用サウナ (b)定員2名以上 の両方を公式記載で確認できた6軒を COUPLE_VERIFIED へ追加。カップル該当は **125軒 → 131軒**。

追加6軒（根拠）:
- acoa-takashima | 一棟貸切・ベッド計8名分・棟内サウナ | https://achangeofair.com/takashima/（Rooms/Capacity: Bedroom A 2台・B 2台・C 4台／設備に Sauna）
- coco-villa-itoshima | 一棟貸し最大14名・プライベートサウナ | https://coco-villa.jp/villa/itoshima/（最大利用人数14名／設備にプライベートサウナ）
- coco-villa-kujukuri | 一棟貸し最大10名・プライベートサウナ | https://coco-villa.jp/villa/kujukuri-ichinomiya/（最大利用人数10名／FAQ「プライベートサウナ（電気サウナ）」）
- celevi-nanjo | 一棟貸切・セミダブル6台・屋上プライベートサウナ | https://nanjo.celevi.jp/（1棟まるごと貸切・ベッドルーム3部屋セミダブル6台／屋上にプライベートプールとサウナ）
- celevi-yomitan | 一棟貸切・セミダブル6台・屋上サウナ | https://yomitan.celevi.jp/en/facility/（entire villa one group／Semi-double beds ×6／Rooftop に Sauna）
- awaji-mare | 一棟貸しヴィラ・プライベートサウナ（2棟合計最大10名） | https://en.rv-awajimare.com/spa-sauna/（whole-house rental／private sauna inside a single villa／up to ten guests together）

未確認のまま残す6軒（理由）:
- armeria-rozeo: 公式トップでは対象客室（ロゼオ）の定員・サウナが取れず
- biaclyn-hakodate: 全室プライベートサウナは公式確認できたが、定員の数値記載が公式客室ページに無し（キングベッド1台のみ）
- club-jozankei: 公式客室ページのテキスト抽出が乏しく、サウナ付き客室と定員が取れず
- code-rooms-itoshima: 公式サウナページで貸切バレルサウナは確認できたが、定員記載が無し
- bayfront-villa-tamate: 1日1組・棟専用バレルサウナは確認できたが、定員の数値記載が公式ページに無し
- classe-hotel-otaru: 公式トップの定員は全館一般値（1〜6名）で、対象客室の特定ができず

反映: generate_site_data.py（COUPLE_VERIFIED +6）→ 生成器 → build-filter.py → build-article-couples.py。facilities.json couple_fit=131、index のチップ「カップル・夫婦で（131軒）」・data-couple 131件を機械確認。残りの未確認は 136−12=124軒＋今回未確認継続6軒を含む計130軒が単位7の残件。
使ったスキル: affiliate-websites-a20-checklist（公式一次情報のみを根拠にする判定）／content-marketing-r7-checklist（特集ハブの母数を実数で更新）。変えた箇所: COUPLE_VERIFIED・絞り込みチップ・カップル特集ハブ・都道府県ページの絞り込みバー。
AIっぽさ点検: 実施（根拠ラベルは施設ごとの公式記載そのまま、定型文の流用なし）。体験想像の点検: 実施（施設ページ本文は変更なし、既存の場面描写を維持）。

## 単位3: 記事追加「長野で客室サウナ付きの宿を選ぶ」
- 新規: https://saunaoyado.com/articles/nagano-sauna-rooms.html（長野県内11軒: Earthboat県内6拠点／軽井沢3軒／SUI白馬／SAUNA VILLA 然）。title・description・canonical・OGP・JSON-LD（Article／BreadcrumbList）付き。トップの読みものカードと sitemap.xml へ追加。内部リンクは自サイトの施設・県・エリアページのみで、リンク切れ0件（favicon の絶対パスは実ファイル存在を確認済み）。
- 使ったスキル: website-copywriting-r7-checklist（場所で分ける構成・未確認事項は「確認中」と明記）／local-seo-r7-checklist（県ページ・中部エリアページへの内部リンク）。変えた箇所: 記事新規1本＋トップカード＋sitemap。
- AIっぽさ点検: 実施（各節は施設固有の事実＝樽の水風呂・2棟セット・源泉露天の二役等で書き分け、汎用句の連打なし）。体験想像の点検: 実施（熱源と水の正体で選ぶ軸を提示）。

## 単位5: UX監査（件数表示の実数是正）
- 全国まとめハブ articles/sauna-rooms-nationwide.html の総数 263→266軒、東北 16→17軒、四国 13→15軒に是正（couple拡大便で申し送りされていたズレを解消）。
- プライベートサウナまとめ articles/private-sauna-hotels.html の掲載総数 263→266軒に是正。
- 使ったスキル: frontend-design／ui-ux-pro-max（表示数字と実データの一致を監査観点に）。変えた箇所: ハブ2本の件数表記のみ。

## push・公開確認
- push: コミット `c99c42ba`（71ファイル: generate_site_data.py／facilities.json／index.html／en/index.html／articles 4本／build-article-nagano.py／build-article-couples.py／build-filter.py／sitemap.xml／area 56ページ／台帳・本記録・脳ノートstaging）。head 2042617e の上に積み直しなしで成功（競合なし・forceなし）。
- 公開確認: 長野記事は初回404（ライブブラウザでも13:25時点で404）→ 直後の再取得で表示確認済み（タイトル・11軒表記・全節を確認、Pages反映ラグの既知パターンで解消）。カップル特集ハブは取得サービスのキャッシュが push 前スナップショット（125軒表記）を返し続けたため、公開側の131軒表示の実取得確認は次回機会への申し送り（ローカル生成物とリポジトリ反映はコミットで確定済み）。トップ・全国まとめ等の data-gen 実数化は生成器で機械確認済み。
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし。有料申込なし。Search Console 操作なし。
