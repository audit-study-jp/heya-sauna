# サウなお宿 画像実写化 記録（2026-12-06）

- 対象サイト: https://saunaoyado.com/ （ソース ~/workspace/sauna-site/）
- まお指示: 2026-12-06 11:11「絵じゃなくて実写にして」／11:12「Juiceに作らせてもいいよ」／11:13「ちゃんと指示はしてあげてね」（ブリーフ確定文をそのまま使用）
- 最終判断の主体: Muse（社長）

## 1. 第一選択: Juice（tryjuice.ai、Juice-1）— 生成は実施、採用は見送り

- サインイン: 成功。アカウントは **maoyamamoto0726@gmail.com**（ユーザー名 maoyamamoto0726）。方式はメールサインインリンク（Gmail から取得）。shanbenmoyu@gmail.com は不使用。11:30送信のリンクは貼り付け経路で消費され失効、11:34送信のリンクをページ遷移で直接開いて 11:37 にサインイン完了。
- 残高: 生成前 Credits **$4.00** → 生成後 **$1.14**（1回・デザイン3件で $2.86 消費）。追加チャージなし。生成は1回のみ。
- ブリーフ: タスク指定の確定文を原文のまま入力（値で確認済み）。
- 生成物（デザイン3件）:
  - https://tryjuice.ai/design/12723284441311232
  - https://tryjuice.ai/design/12723284600758273
  - https://tryjuice.ai/design/12723284600823808
- ダウンロード可否: 写真1枚ごとのダウンロードボタンは無し。Export は Publish link／Open in／Download HTML／Copy code のみ。写真は `https://tryjuice.ai/api/photos/<id>/0.jpg`〜`15.jpg` 形式で参照されていた（デザイン1: 0=ヒーロー、1〜3=ロウリュ・水風呂・外気浴）。Download HTML は実行しデザイン1のHTMLを取得（ブラウザダウンロード保管）。
- **利用規約の確認（採用見送りの根拠）**: https://tryjuice.ai/terms（Terms of Service — Juice、Last updated December 04, 2026、NewCompute, Inc.）第2条は、Content と Marks を「personal, non-commercial use or internal business purpose」に限定し、商用目的の複製・公開・配布等には事前の書面許可が必要と明記。生成物の商用利用を明示的に許可する条項は無かった。当サイトはアフィリエイト収益のある商用サイトのため、**Juice生成写真は主要配置に採用しない**と判断した（タスク本文の「規約で不可・不明な場合は第二選択を優先」に基づく）。Juice写真ファイルは自サイトへダウンロード・ホストしていない。

## 2. 第二選択: Pexels 実写ストック — 採用

- ライセンス: Pexels License（無料・商用利用可、帰属表示不要）。各写真ページで「Free」ライセンス表示を確認（2026-12-06）。
- すべてダウンロードして自前ホスト（外部直リンクなし）。表示サイズに合わせてクロップ・圧縮済み（JPEG quality 80〜82、progressive）。

| 配置 | 新ファイル | 写真ページ（出典） | 撮影者 | 備考 |
|---|---|---|---|---|
| ヒーロー（日英トップ）＋記事ヘッダー7本 | assets/hero-real.jpg（1920×1080） | https://www.pexels.com/photo/modern-outdoor-sauna-with-electric-heater-39237330/ | HUUM \| sauna heaters | 木のベンチとサウナストーンのヒーター。昼光の写真のため、既存ヒーローの暗色オーバーレイ（opacity .55）前提で採用 |
| 導入セクション（日英トップ） | assets/intro-real.jpg（1260×826） | https://www.pexels.com/photo/room-with-table-and-windows-96418/ | Francesco Ungaro | 畳・障子の和室。夕景ではなく障子越しの柔光 |
| 3連①サウナ（ロウリュ） | assets/rhythm-loyly.jpg（1260×945） | https://www.pexels.com/photo/pouring-liquid-on-stones-near-windows-18285439/ | HUUM \| sauna heaters | 柄杓でストーンへ注水、湯気。記事 loyly-guide のヘッダーにも使用 |
| 3連②水風呂 | assets/rhythm-coldbath.jpg（1100×825） | https://www.pexels.com/photo/relaxing-outdoor-wooden-hot-tub-with-mountain-view-30302449/ | Nadiia Biloshytka | 木の浴槽に水。右端の車両を避けて左寄りクロップ。記事 cold-water-bath-guide のヘッダーにも使用 |
| 3連③外気浴 | assets/rhythm-rest.jpg（1260×945） | https://www.pexels.com/photo/lounge-chairs-and-umbrellas-in-an-outdoor-restaurant-14606409/ | Tetyana Kovyrina | 夕方のテラスのラウンジチェア。タオル・木デッキではない点はブリーフと差異あり |
| 特集バンド背景（日英トップ・新規追加） | assets/winter-real.jpg（1600×1067） | https://www.pexels.com/photo/scandinavian-winter-hut-in-swedish-lapland-34910827/ | Nadja Me | 雪原の木造小屋（Pexelsタグに Sauna 含む）。記事 winter-sauna-rooms のヘッダーにも使用 |
| 締めバンド背景（日英トップ） | assets/closing-real.jpg（1260×700） | 同上（14606409） | Tetyana Kovyrina | 外気浴写真のワイドクロップ |

## 3. 差し替え箇所

- `index.html` / `en/index.html`: ヒーロー、導入、3連（サウナ／水風呂／外気浴）、特集バンド（背景画像を新規追加、CSS `.band-v8-bg` を style.css v9 セクションに追加）、締めバンド。alt テキストを実写の内容に更新（日英）。
- 記事ヘッダー10本（article-hero）: loyly-guide／cold-water-bath-guide／winter-sauna-rooms は題材対応の実写へ、その他7本は hero-real へ。キャプション「イラストはイメージです（当サイト制作）」→「写真はイメージです」に更新。
- エリアページ: ヘッダー等での同素材使用は無し（確認済み）。
- 対象外として変更なし: 施設ページの個別写真・og:image（ogp.jpg は文字主体かつ施設ページ共用のため据え置き）、ロゴ・アイコン、a8mat リンク・掲載データ・内部リンク。
- DESIGN.md に v9 方針を追記: 「サイト共通のイメージ写真は実写（Juice生成またはライセンス確認済みストック）を自前ホストする。施設固有の写真は楽天API等の正規ルートのみ」。

## 4. ブリーフとの差異（正直な記録）

- ヒーローは夜の暖色ではなく昼光。導入は夕方光ではなく障子の柔光。外気浴はタオル・木デッキなし。水風呂は Pexels 上の説明が hot tub の木浴槽（水入り）。いずれも「実写・人物なし・看板文字なし・深い茶黒基調のサイト側オーバーレイで編集トーンに寄せる」範囲で採用した。より夜寄りの写真が見つかれば差し替え候補。
- Juice 生成デザイン自体は基調色が指定（#171310系）と異なり（緑系）、本文に実在の宿名・料金が含まれていたため、デザイン移植はしていない（写真の題材指定としてのみ参照）。

## 5. 公開

- push: GitHub Push トークン経路（audit-study-jp/heya-sauna）で実施。結果: 成功、commit `5adf37e0219b9675437b68be508e027e762ddf68`、22ファイル。
- 公開確認: https://saunaoyado.com/ および /en/ のHTMLが新画像参照に切替済みであること、新規画像7点すべてが HTTP 200 で配信されることを確認（初回確認時はデプロイ反映前で404、約1分後の再確認で200）。トップのHTML内に「イラスト」の文言は残っていない（alt・キャプション含む）。記事 loyly-guide のヘッダーも rhythm-loyly.jpg に切替済み。
