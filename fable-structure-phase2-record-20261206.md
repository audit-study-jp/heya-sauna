# サウなお宿 構造改善 第2弾「適用」記録（2026-12-06）

対象サイト: https://saunaoyado.com/
引き継ぎ生成物: ~/workspace/fable-design-work/phase2-design-output.md（11,025B）

## 重要: 生成物の欠落（差し戻し相当の事実）
- 生成物ファイルは P1-5 の実装仕様の途中で途切れており、**P2群・G（ナビゲーション再構成）と PHOTO（写真スロット）の詳細仕様が含まれていなかった**。再生成はしない指示のため、欠落部分は本便では「仕様なし」として扱い、下記のとおり本便タスク本文に直接書かれた要件（写真スロットの表示条件・ダミー禁止・受け口仕様の記録）の範囲でのみ実装した。P2群は未実施（理由: Fable仕様が生成物に存在しないため、憶測で骨格変更しない）。

## 判定と実施結果

### P1-5 エリアページへの施設直接掲載: 実施・公開確認済み
- 全9エリアページに「掲載施設（全N軒）」セクションを追加。県別見出し（#pref-<slug> アンカー）＋県ジャンプnav＋1軒1行の簡易カード（施設名リンク＋所在地のみ、紹介文なし）。絞り込みバーはエリアページには置かない（仕様どおり）。
- 件数: 北海道20／東北17／関東46／中部50／関西53／中国20／四国15／九州27／沖縄17（合計265軒、facilities.json の個別ページ分と一致）。
- push: e31f136f12e74b2c2acc3f918ddace0c1bd874ef
- 公開確認: https://saunaoyado.com/area/kansai.html で簡易カード53件、https://saunaoyado.com/area/hokkaido.html で20件を実測確認。

### P1-2 サウナ種別軸の追加: 条件付き実施 → 条件を満たし実施
- スペック表「サウナ種別」セルの原文のみから機械分類（推定規則なし）。分類CSV: build/sauna-type-review.csv（slug／原文／判定／一致語）。
- 結果（261軒分類、延べ件数）: room 48／villa 14／private 96／other 102／unknown 10。other のみの宿は102軒＝全体の39%で、公開停止条件（other が半分超）には該当しないため公開した。
- 保留（HOLD）4軒: 原文に「なし／不可／除く」等を含むため自動分類せず、data-sauna-type を付けていない（人が公式再確認して決める残件として明記）。
- 手動上書き口: data/sauna-type-overrides.json（現在は空 {}。公式確認できたものだけ書く）。
- 表示: /search/ のバーに4軸目「サウナ」を追加（トップのバーには出さない）。種別選択中は「確認中の宿が10軒あります／確認中も表示」トグル付き注記を表示。施設ページのスペック表原文は変更していない。
- 分類データ正本: data/sauna-type.json。再生成: python3 build-phase2.py

### P1-1 /search/ への絞り込み分離: 実施（公開確認は下記）
- 新規ページ https://saunaoyado.com/search/ を作成。title「サウナ付きの宿を条件で探す｜サウなお宿」／h1「条件で探す」／canonical・OGP・JSON-LD（WebPage）を既存水準で設置。sitemap.xml に /search/ を1件追加。
- 全265軒の静的リストを移設（data-fac-item と既存属性を維持、JSなしでも全件読める）。絞り込みバーは h1 直下に sticky 配置。0件時メッセージと「条件をすべて外す」リンクあり。
- filter.js に URLクエリ保持を追加: who=couple／price=u30|mid|o50／area=<9スラッグ>／type=room|villa|private|other／unknown=1。許可リスト外の値は無視。チップ操作で history.replaceState によりクエリを書き戻す。都道府県ページ等の既存 filter.js 利用ページにも同じ保持が効く。
- トップ: 全施設リスト（data-fac-item 265件）を撤去し、ヒーロー直下の browse セクションをリンクチップ型の quick-filter（誰と／予算／地域＋「全265軒から探す」）に置換。まお作キーフレーズ見出しはそのまま維持。ヘッダーnavに「探す」を追加（トップ／エリア9ページ／検索ページ）。

### P1-4 記事統合: 未実施（条件未達のため）
- 理由: Fable仕様の実施条件は「P1-5公開後に、Search Console で5本の流入クエリを確認し主要語を統合先へ引き継ぐこと」。本便の厳守事項で「Search Console の追加操作はしない」と明示されているため、この条件を本便では満たせない。推測で統合・転送すると流入を失う恐れがあるため実施しなかった。残件として必要な作業は「Search Consoleで対象5本（関西／北海道・東北／中国・四国／四国／九州・沖縄まとめ）の流入クエリを確認 → 主要語をエリアページのtitle・h1・冒頭メモへ引き継ぎ → 旧URLにスタブ（canonical＋meta refresh）を設置 → sitemap・記事一覧から除外 → 内部リンクをgrepで全件張り替え」の一式。

### P2群・G ナビゲーション再構成: 未実施（仕様欠落）
- 理由: 上記のとおり生成物に仕様が含まれていない。憶測での再構成はしない。Fableへ P2群・G と PHOTO詳細の再出力（差し戻し）を依頼するのが次の一手。

### 写真受け入れ準備: 実装（表示は写真のある施設のみ）
- style.css に .fac-photos（メイン写真＋ギャラリーgrid）のレイアウトを追加。TEMPLATE-hotel.html に写真スロットの有効化手順をコメントで組み込み（写真が無い施設ではブロックごと置かない形）。公開ページにはダミー画像・空スロットを一切残していない（既存施設ページは無変更）。
- 写真データの受け口仕様:
  - 配置: assets/photos/<施設slug>/ 配下に置く。
  - 命名: main.jpg（メイン1枚）／sauna.jpg（サウナ）／coldbath.jpg（水風呂）／rest.jpg（外気浴・休憩）。追加は gallery-<連番>.jpg。
  - 形式: JPEG（WebP可）・長辺1600px目安・自前ホストのみ。公式写真の転載・直リンクは禁止（DESIGN.md 従来ルール）。正規ルート（楽天API等ライセンス確認済み、または自前撮影・生成で商用利用可が確認できたもの）のみ受け入れる。
  - 並び順: 体験の流れ（サウナ→水風呂→外気浴）に沿わせる。
  - alt: 施設名と対象（サウナ／水風呂／外気浴）を入れる。

## Juice の使用
- 本便では Juice を使用していない（生成物の欠落した PHOTO／P2 の試作材料がなく、既存の Juice 規約確認結果＝生成物の商用利用は事前の書面許可制（photos-real-record-20261206.md／DESIGN.md v9）があるため、試作止まりでも本便の適用には組み込まなかった）。規約確認結果: 従来確認どおり「商用利用は許可制」が現行の正本。

## DESIGN.md への追記
- 「サイトの骨格を変える変更でも、良い変革なら実施してよい（まお許可 2026-12-06）」「構造改善の実装主体は Fable、補助に Juice（まお指示 2026-12-06）」の2原則と、写真スロットの表示条件を追記した。

## 検証
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）: 変更なし（サイト内出現130件、文字列自体は無改変）。
- 内部リンク切れ: 実ページ（TEMPLATE・preview除く）で機械チェック 0件。
- filter.js: Node 構文チェック合格。
- 価格・施設情報: 新規の事実主張は追加していない（エリア掲載は facilities.json の既存確認済みデータの転記のみ、サウナ種別はスペック表原文からの機械分類のみ）。

## push コミット
- P1-5: e31f136f12e74b2c2acc3f918ddace0c1bd874ef（area 9ファイル）
- P1-1/P1-2: 2d14d1d1fe851f4c77a2781f1ed43074c6cce1e4（search/index.html・index.html・filter.js・style.css・sitemap.xml・data/sauna-type.json）
- 原則・テンプレート等: e82c9d94622cfba194f44e718184ff85291e2603（DESIGN.md・TEMPLATE-hotel.html・build-phase2.py・build/sauna-type-review.csv・data/sauna-type-overrides.json）

## 公開確認
- https://saunaoyado.com/ （トップ）
- https://saunaoyado.com/search/ （新規・要再確認欄参照）
- エリア9ページ: https://saunaoyado.com/area/hokkaido.html ／ /area/tohoku.html ／ /area/kanto.html ／ /area/chubu.html ／ /area/kansai.html ／ /area/chugoku.html ／ /area/shikoku.html ／ /area/kyushu.html ／ /area/okinawa.html
- P1-5 は公開ページで実測確認済み（関西53・北海道20）。/search/ とトップ分離は push 済みで、GitHub Pages の反映待ちのため本記録の末尾に再確認結果を追記する。

## AIっぽさ点検 / 体験想像の点検
- AIっぽさ点検: 実施（新規コピーは既存文の転記と定型の案内文のみ。架空の施設・価格・数字は使っていない）。
- 体験想像の点検: 本便は構造変更のみで施設ページ本文に触れていないため対象外。

## 追記: 公開確認の完了（2026-12-06 15:1x JST 再確認）
- https://saunaoyado.com/search/ : HTTP 200、data-fac-item 265件を実測確認。
- https://saunaoyado.com/ （トップ）: data-fac-item 0件（全施設リストの分離完了）、quick-filter 表示を確認。
- 初回確認時は GitHub Pages の反映遅延で旧版が返っていたが、再確認で全コミット分の反映を確認した。
