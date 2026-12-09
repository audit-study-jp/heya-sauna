# ブラッシュアップループ実施記録（2026-12-09 21:40 / SAUNA-BRUSHUP-CONT-20261209）

- 実行担当: Orca `02_アフィリエイト・検索集客部 [seo-aff]`（Muse委譲 `SAUNA-BRUSHUP-CONT-20261209`）
- AIっぽさ点検: 実施（定型ラベル付き要約ボックス・数字カウント定型見出し・最上級誇張語ゼロ、施設固有の公式確認事実と編集部の視点・未確認項目の正直な開示を確認）
- 体験想像の点検: 実施（新規3施設すべてで到着→サウナ→水風呂・冷まし→外気浴→ととのうの現在形場面描写を冒頭に配置し、五感に届く具体とスペック後の余韻CTAを確認）

## 実施単位と成果

1. **単位0・単位4（新規施設の発掘・追加：薄い3県へ計3軒追加、掲載265軒 → 268軒）**
   - `hotel/tawaraya-yamanaka.html` — **北陸・山中温泉 白鷺湯たわらや**（石川県加賀市山中温泉／石川県 2→3軒、中部地方 50→52軒）
     - 公式確認（`https://www.tawaraya.co.jp/room/`、`news/room_open202510/`、`facilities/`、`access/`）: 鶴仙渓眺望の2タイプ（「サウナ＆源泉露天風呂付特別室」METOS社ikiストーブ・定員6名／2025年10月開業「源泉露天風呂＆サウナ付き洋室ツイン」・定員2名）にセルフロウリュ可能なフィンランド式サウナ・専用水風呂・源泉露天風呂・テラス完備。JR加賀温泉駅から無料送迎バス（事前予約制）、CI 15:00／CO 11:00。
   - `hotel/umitoma-echizen.html` — **UMITOMA OCEANVIEW RESORT ECHIZEN**（福井県福井市越前海岸／福井県 2→3軒、中部地方 50→52軒）
     - 公式確認（`https://umitoma.com/stay/`、`activity/`、`access/`）: 一棟貸切型「SUITE VILLA CYAN 思案」（146.73㎡・定員8名）のプライベートデッキに日本海パノラマビューのバレルサウナとジャグジーを完備（他棟UKAN・CAMP HOTELはサウナ対象外と明記、水風呂・ロウリュは公式明記なしのため確認中と開示）。CI 15:00／CO 10:00。
   - `hotel/sauna-core-niyodogawa.html` — **SAUNA CORE GLAMPING**（高知県吾川郡仁淀川町／高知県 2→3軒、四国地方 15→16軒）
     - 公式確認（`https://saunacore0501.com/kyakusitu/`、`kyakusitushizuku/`、`shukuhakupuran/`、`situmon/`、`kaisha/`）: 1日2組限定の一棟貸切ヴィラ全2棟（YURAGI・SHIZUKU、各16畳・最大6名）に宿泊者専用のセルフロウリュサウナ、3℃〜25℃水温調整可能なチラー付き水風呂、専用露天風呂、外気浴スペースを完備。
   - 同期済み: `facilities.json`、`data/sauna-type.json`、`generate_site_data.py`（`COUPLE_VERIFIED`）、`area/chubu.html`（52軒）、`area/shikoku.html`（16軒）、`area/chubu/ishikawa.html`（3軒）、`area/chubu/fukui.html`（3軒）、`area/shikoku/kochi.html`（3軒）、同県既存6施設の `.same-pref-hotels`、`search/index.html`、`index.html`（再生成せず追記・差し替えのみ）、`en/index.html`、`articles/sauna-rooms-nationwide.html`、`articles/couples-sauna-rooms.html`（252軒）、`articles/budget-*.html`、`sitemap.xml`。

2. **単位6（料金確認の継続・再確認サイクル：料金確認済み83軒 → 84軒）**
   - 既存83軒の期限管理検算: 期限切れ0件、予算判定可能60軒（8／15／37軒）維持、最先の期限は `hotel-ao-kanazawa` の `2027-02-28`。
   - 新規 `sauna-core-niyodogawa` で公式宿泊プラン表の素泊まり `20,000円〜／名（税込）`（食事付き26,000〜29,000円〜／名・税込）を一次確認し `price-data.json` へ収録（1棟最小人数条件が未明記のため `price_budget_eligible: false` の参考表示とし、再確認期限 `2027-06-09` を設定）。

3. **単位7・単位8（カップル・定員確認：カップル249軒 → 252軒、定員解析済み250軒 → 253軒）**
   - 新規3軒すべてで公式サイトから対象客室の定員（6名・8名・6名）を確認し `COUPLE_VERIFIED` へ数値解析可能な形式で追加。
   - 既存の定員未解析15軒・単位7未確認残件は独立公式サイトでの数値発信がない型として推測埋めせず維持。

4. **単位3（記事追加ローテーション：記事一覧184本 → 185本）**
   - `articles/fav-lux-sauna-rooms-guide.html`（「FAV LUX 全5拠点のサウナ付き客室を比べる｜札幌・飛騨高山・長崎・宮崎・鹿児島の選び方」）を新設。既存記事とのslug・対象集合重複ゼロを確認。
   - 5施設（`fav-lux-*`）の関連リンクからのボトムアップリンク、`index.html` `#read`、`articles/index.html`（185本）、`sitemap.xml` を同期。`sync-articles-index.py` の `BASE` ハードコードも相対解決へ恒常修正。

5. **単位5（デザイン／UXの継続監査：施設ページ下部の都道府県比較一覧への戻り導線整備と重複リンク解消）**
   - 45都府県の既存228施設ページの `<h2>関連リンク</h2>` に当該都道府県ページ（`../area/<地方>/<県>.html`、6軸比較一覧）へのリンクを追加し、新規3軒とあわせ全都府県施設で下部から同県比較一覧へ1タップで戻れる導線に統一。
   - `.same-pref-hotels` と `関連リンク` で同一宿リンクが重複していた7施設（7件）および同一地方リンクが2行連続していた香川2施設（2件）の重複を解消。既存アフィリエイトリンク（`a8mat` 含む）は全ページ無変更を機械確認。

6. **単位2・単位0a・個別残件の確認**
   - 単位2（A8リンクフォロー）: Agoda導線あり204軒（`a8mat` 完全保全）／なし64軒（既存61＋新規3）。新規A8リンク発行はA8管理画面ログインが必要なため未設置として記録。
   - 単位0a（SEO順位）: 本委譲の「Search Console の追加操作はしない」ルールに従い、GSC追加操作は未実施。
   - 個別残件: ROCK & STEAM 別府は 2026-12-18 開業予定のため開業後確認待ち。計測（P3-3）外部接続は Muse 判断待ちのため未実施。
