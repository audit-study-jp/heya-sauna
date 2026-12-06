# アクセス計測の現状と整備記録（2026-12-06）

まお質問「サイトの訪問数とかってどっかで見れるの？」への対応。

## メイン報告用・要約（今どこで何が見られるか）

- **今見られるのは Google Search Console の「検索での表示回数・クリック数・検索クエリ」だけ**（登録済み・アカウント maoyamamoto0726@gmail.com）。
- **サイトの訪問数（ページビュー）そのものは、まだどこでも見られない**（計測タグが未設置）。Cloudflare Web Analytics のトークン発行（ダッシュボード操作）さえ済めば即日入れられる状態まで準備済み。

## 1. 計測タグの有無（機械確認済み）

- 全361ページ（*.html 再帰）＋生成器・テンプレート（*.py／TEMPLATE-hotel.html）を対象に、GA4（gtag／G-測定ID）・GTM・Cloudflare ビーコン（static.cloudflareinsights.com）・Plausible／Umami／Matomo を検索 → **いずれも 0 件**。
- 外部スクリプト自体がサイト内に存在しない（ページ内の script は motion.js／filter.js の自前ファイルのみ）。
- 結論: **アクセス解析は未導入**。公開以降の訪問数は遡って測れないため、導入は早いほどよい。

## 2. Search Console（登録済み・見られる状態）

- 2026-12-05 に URL プレフィックス プロパティ `https://saunaoyado.com/` を登録（アカウント maoyamamoto0726@gmail.com、HTML ファイル方式で所有権確認成功）。
- 所有権確認ファイル `googlee60f24ba5b99b853.html` は現行サイトにも残置されている（削除すると所有権が外れるため恒常残置）。
- sitemap.xml 送信済み（登録時65URL → 現行 sitemap は355URL。GSC は sitemap を自動で再取得する）。
- 見られるもの: Google 検索での表示回数・クリック数・平均掲載順位・検索クエリ別実績・インデックス状況。**サイト訪問数（PV）ではない**点に注意。
- 出典: brain-note-staging-20261205-seo-publish-gsc.md。

## 3. Cloudflare の判定（公開情報から確認）

- NS は Cloudflare（sage／priscilla.ns.cloudflare.com）＝ DNS ホスティングとレジストラは Cloudflare。
- しかし A レコードは GitHub Pages の IP（185.199.108-111.153）へ直接向いており、応答ヘッダも `Server: GitHub.com`（cf-ray なし）＝ **プロキシ（オレンジクラウド）を通っていない DNS のみ運用**。
- よって、プロキシ前提の Cloudflare ゾーン分析（ダッシュボードの Traffic 集計）にはデータが入らない。
- 代わりに **ビーコン型の Cloudflare Web Analytics**（JS ビーコン＋サイトトークン、Cookie 不使用・無料・DNS のみでも可）がこの構成に適合する。

## 4. 実施したこと（準備まで完了）

- `analytics-config.json`（トークンの受け皿）と `insert-analytics.py`（全ページへビーコンを冪等挿入するスクリプト）を新規作成し、リポジトリへ push 済み。
- スクリプトの動作検証済み: トークン空なら no-op／ダミートークンでの挿入・再実行時の二重挿入防止を確認。
- 再生成への耐性: 生成器でページを作り直した場合は、push 前に `insert-analytics.py --apply` を再実行する運用（冪等なので安全）。TEMPLATE-hotel.html は *.html 走査の対象に含まれる。

## 5. 残作業 ― トークン発行は「要ブラウザ作業」（メインが次に取る手順）

1. ブラウザで Cloudflare ダッシュボードにログイン（アカウント: Maoyamamoto0726@gmail.com's Account）→ 左メニュー **Web Analytics** → **Add a site** → ホスト名 `saunaoyado.com` を追加 → 表示される JS スニペット内の `token` の値を控える。
   - 代替経路: Cloudflare コネクタ（/opt/hatch/bin/cloudflare）が未接続のため、接続フロー（connect_url を開いて承認）を済ませれば API 経由で RUM サイト作成＋トークン取得も可能。
2. `~/workspace/sauna-site/analytics-config.json` の `cloudflare_web_analytics_token` に控えたトークンを記入。
3. `python3 insert-analytics.py --apply` を実行し、対象 HTML（約361ファイル＋TEMPLATE-hotel.html）を GitHub Push トークン経路で push する。
4. 公開ページのソースに beacon.min.js が入っていることと、Cloudflare Web Analytics の画面にデータが入り始めたことを確認する（反映まで数分〜）。
5. 任意の小作業: privacy.html に「アクセス解析に Cloudflare Web Analytics（Cookie を使用しない計測）を利用しています」の一文を追加すると丁寧。

※ トークンは公開ページのソースに露出する公開値であり、秘密情報ではない（config にもその旨を明記済み）。
