# v9 配色反転（ライトテーマ化）記録 — 2026-12-06

まお決定（2026-12-06 12:39、「全体配色を明るくできる？黒いんだけど」→ 選択肢A「明るいクリーム基調に反転して」採用）。最終判断の主体は Muse（社長）。

## 新パレット（確定値・style.css の v9 セクションが正本）

| 役割 | 旧（v7 ダーク） | 新（v9 ライト） |
|---|---|---|
| 背景 --bg | #171310 | **#f7f1e5**（温かいクリーム） |
| 背景サブ --bg-soft | #201913 | #efe5cf |
| サーフェス --surface | #221a14 | **#fffdf8**（温白） |
| 文字 --ink | #f5efe6 | **#2b211a**（濃い茶） |
| ミュート --muted | #c9b8a3 | #7a6a5c（中間の茶グレー） |
| 線 --line / --line-soft | #3a2d22 / #33281e | #e0d2ba / #eadfc9 |
| アクセント（装飾）--wood | #d97b29 | #d97b29（維持） |
| アクセント（文字・リンク・ボタン）--green | #e0a458 | **#b3540e**（一段濃いオレンジ） |
| アクセント hover --green-deep | #120d0a | #8a4308 |
| ソフト面 --green-soft | #2c2117 | #f7e8d2 |
| --gold / --gold-soft | #d97b29 / #3a2a16 | #b07d1e / #f7ecc9 |
| --blue / --blue-soft | #c9b8a3 / #2c2117 | #33677f / #e4ecf0 |
| --pr | #2c2416 | #fff6d8 |
| theme-color | #0f3524 / #171310 | **#f7f1e5**（全ページ統一） |

コントラスト（機械計算で事前検証）: 本文 #2b211a × 背景 #f7f1e5 = 13.98:1／ミュート #7a6a5c × 背景 = 4.62:1／リンク #b3540e × 背景 = 4.45:1・× サーフェス = 約4.9:1／白文字 × ボタン #b3540e = 5.01:1／大きな数字 #c05f14 × サーフェス = 4.23:1。

## 反転対象外（意図的に維持）

- 写真の上に文字が乗る箇所: 全幅ヒーロー `.hero-v8`（写真＋暗オーバーレイ＋白文字）、締めバンド `.closing`（写真背景。地の色だけ #2b211a に合わせ、オーバーレイを暖色系 rgba(43,33,26) に変更）。
- ファビコン: ダークな角丸スクエアのまま変更なし（小サイズのアイコンとして成立するため）。

## 変更範囲

- `style.css`: v7 ダークテーマブロックを v9 ライトテーマブロックへ置換（:root 変数＋全コンポーネント上書き）。あわせて CTA スロット／リズム帯／フッターもライトに統一。書体・レイアウト・罫の編集デザイン（v5/v6）・v8 骨格は不変。
- 全 HTML 359 ファイル: `meta theme-color` を #f7f1e5 に統一（色指定は元々 style.css に完全集約されており、インラインスタイル・埋め込み CSS は全ページ無し）。
- `TEMPLATE-hotel.html`／`generate_site_data.py`: theme-color を #f7f1e5 に更新（再生成でも維持）。`build-v8.py` は色を持たないため変更なし。
- `DESIGN.md`: v7 の配色 bullet に旧仕様化を明記し、末尾に「v9 配色反転（ライトテーマ化）」セクションを追加。

## push コミット（audit-study-jp/heya-sauna・GitHub Push トークン経路・force なし）

- コア（style.css／DESIGN.md／TEMPLATE-hotel.html／generate_site_data.py／index／en／about）: `aba062ee`
- 施設ページ theme-color（265件・6バッチ）: `7fe19d7e`／`6dea2067`／`fbb84052`／`0672f6f9`／`4ea8e277`／`f316eea0`
- エリア・都道府県（56件）: `026e7e2e`
- 記事（31件）: `8674fbcf`
- 固定ページ（3件）: `d55da3df`
- ※並行タスクの push と競合して 422（not fast-forward）が複数回発生。いずれも head を再確認して新しい head の上に積み直して解消した。

## 公開確認（2026-12-06 12:54〜12:55 JST 実取得）

- https://saunaoyado.com/style.css に v9 ブロック（`--bg:#f7f1e5` 等）が配信されていることを確認。
- トップ https://saunaoyado.com/ （新鮮なクロールで全文取得・表示正常）。
- 都道府県ページ https://saunaoyado.com/area/kanto/tokyo.html （新鮮なクロールで表示正常）。
- 施設ページ https://saunaoyado.com/hotel/richmond-sendai.html （取得・表示正常。クロールスナップショットは push 直前の時刻だが、配色は全ページ共通の style.css 配信で切り替わる）。
- 全ページが単一の style.css のみを参照すること（359ページ・3種の相対パス）を事前に機械確認済み。
