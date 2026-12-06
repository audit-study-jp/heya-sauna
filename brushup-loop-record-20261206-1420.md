# ブラッシュアップループ記録 2026-12-06 14:20（3単位連続実行）

サイト: https://saunaoyado.com/

## 単位7: カップル・夫婦向け未確認施設の公式確認（12軒確認・7軒追加）
未確認リストの次の12軒（前回未確認継続6軒＋新規6軒）を公式サイト本体／運営会社の公式発表／公式予約エンジンでのみ確認し、(a)対象客室・棟専用サウナ (b)定員2名以上 の両方を確認できた7軒を COUPLE_VERIFIED へ追加。カップル該当は **140軒 → 147軒**。単位7残件は 121−12＋未確認継続5軒＝**114軒**。

追加7軒（根拠）:
- armeria-rozeo | サウナ付き客室定員2〜4名 | https://armeria.co.jp/room/rozeo/ （ROOM INFORMATION「定員 2～4名」、見出し「サウナ付きスイートルーム『ロゼオ』／プライベートサウナも完備」）
- bayfront-villa-tamate | 専用バレルサウナ付きヴィラ定員6名 | https://www.tokushima-private-villa.com/room/ （定員6名・国産バレルサウナはヴィラ横の専有スペース・1日1組1棟貸切）
- classe-hotel-otaru | 低温サウナ付き客室定員2名（最大5名） | https://classe-hotel.com/kr/guestroom/ （公式多言語ページ。「低温サウナ＆室内温泉付きプレミアム和洋室［fooga］」定員2名（最大5名）・68㎡）
- club-jozankei | 個室サウナ付スイート定員4名まで／スパリビング定員2名まで | 公式予約エンジン（第一寶亭留グループ）＋ https://www.club-jyozankei.com/guestroom/
- code-rooms-itoshima | 一棟貸し最大8名・テラスのバレルサウナ | https://code-rooms.com/ （最大8名・テラスに海が見えるバレルサウナと水風呂）
- echo-yonezawa | 一棟貸し定員6名／3名・HARVIAサウナと水風呂 | https://echo-toge.jp/stay （N棟定員6名・S棟定員3名、両棟の設備欄にサウナ（HARVIA／ロウリュ可）・水風呂）
- fumai-sauna-inn | 全室遠赤外線サウナ付き・客室定員1〜2名／1〜6名 | https://fumaisauna.my.canva.site/ （公式Canvaサイト。「全室遠赤外線サウナ完備」、各室1〜2名／蘭室1〜6名）

未確認のまま残す5軒（理由）:
- biaclyn-hakodate: サウナは公式確定（HUUM製プライベートサウナ＋水風呂）だが、定員の数値記載が公式客室ページ・公式予約エンジンとも取れず
- cymbals-iwaizumi: サウナは公式確認できたが定員の明記なし（公式予約はJS描画で取得不可）
- dotonbori-crystal2-bekkan／dotonbori-crystal3: 公式LPにサウナ付き客室とベッド数はあるが、対象客室の定員明記なし
- fuji-seiran: 客室サウナは公式確定だが定員明記なし（公式発表の「2名様～」料金表記は定員記載とみなさず）

反映: generate_site_data.py（COUPLE_VERIFIED +7）→ 生成器 → build-filter.py → build-article-couples.py。facilities.json・index.html のチップ「カップル・夫婦で（147軒）」と data-couple=1 の147件を機械確認。
使ったスキル: affiliate-websites-a20-checklist（公式一次情報のみを根拠にする判定。公式予約エンジン・公式多言語ページは公式本体と同格として扱い、その旨を明記）／content-marketing-r7-checklist（特集ハブの母数を実数で更新）。変えた箇所: COUPLE_VERIFIED・絞り込みチップ・カップル特集ハブ・都道府県ページの絞り込みバー。
AIっぽさ点検: 実施（根拠ラベルは施設ごとの公式記載そのまま）。体験想像の点検: 実施（施設ページ本文は変更なし）。

## 単位6: 料金確認の継続（10軒確認・新規採用2軒）
公式サイト・公式料金表・公式予約表示のみで10軒を確認し、新規採用は2軒。料金確認済みは price-data.json 47件・予算ハブ表示47軒（〜30,000円帯10／30,000〜50,000円帯10／50,000円〜帯27）で一致。未確認は218軒。今回の採用2軒はいずれも50,000円〜帯で、〜30,000円帯の母数は増えていない（この帯は公式の静的料金を持つ小規模施設が枯れつつある）。

- 採用: kasan-kirishima 74,800円〜／室（公式客室ページの合計表示。サウナ・水風呂付き客室が対象。サウナのない2階客室61,600円〜は対象外として区別）→ 帯 over50000
- 採用: sepia-hiruzen 54,000円〜／棟（公式料金表・OFFシーズン平日・税込・食事なし）→ 帯 over50000。なお同表の「2名様特別プラン39,400円〜」は人数・季節限定の特別プランのため最安としては採用せず
- 不採用8軒: glamday-kawanone／glamday-yamanofumoto（運営会社の開業時発表に190,000円〜の記載はあるが現行サイトは動的料金のみで、現行性が取れないため見送り＝現行性が確認できれば採用候補として残件）、nasu-bettei-kai（運営発表の1名料金125,220円〜×2名換算は可能だが販売開始時の発表で現行性が取れず見送り）、soratomori（新客室単体の発表価格のみで最安と断定できず）、the-hive-tateyama（公式に金額明示なし・予約は電話のみ）、sou-rifu（日帰り利用料のみ）、kuriya-suizan（動的料金のみ）、waraku-bettei（1泊限定コラボプランのみ）

反映: price-data.json +2 → generate_site_data.py → build-budget.py（予算ハブ3本＋トップの予算セクション再生成）。
使ったスキル: affiliate-websites-a20-checklist（公式明示のみ採用・現行性の取れない発表は不採用）。変えた箇所: price-data.json・予算ハブ3本・トップ予算セクション。
AIっぽさ点検: 実施。体験想像の点検: 実施（本文変更なし）。

## 単位3: 記事追加「福岡で客室サウナ付きの宿を選ぶ」
- 新規: https://saunaoyado.com/articles/fukuoka-sauna-rooms.html（福岡県内8軒: 天神9HOTEL TENJIN／中央区Hotel Mei／博多GREAT MORNING／中洲Giraffe 白の市内4軒＋糸島の貸切ヴィラ4軒）。市内は「街で完結する都市型」、糸島は「熱の置き場所が4軒とも違う（ルーフトップ／テラス／仕様表で読める棟／犬連れ＋アイスバス）」という実態の対比で構成。Giraffe は客室サウナではなく館内貸切であることを記事内でも明記。title・description・canonical・OGP・JSON-LD（Article／BreadcrumbList）付き。トップの読みものカードと sitemap.xml へ追加。内部リンク切れ0件（サイト全体の機械チェックで確認。faviconの絶対パスとTEMPLATEは実在確認済みのため対象外）。
- 使ったスキル: website-copywriting-r7-checklist（場所と形で分ける構成・対象客室の限定を明記）／local-seo-r7-checklist（県ページ・九州エリアページ・九州沖縄記事への内部リンク）。変えた箇所: 記事新規1本＋トップカード＋sitemap＋build-article-fukuoka.py。
- AIっぽさ点検: 実施（各節は施設固有の事実＝24㎡・温度調整可／客室タイプ名「SAUNA」26.56㎡／個室岩盤サウナ／天然地下水／チラー付き1名用水風呂／100℃超＋アイスバス＋66,000円〜等で書き分け）。体験想像の点検: 実施（天神で食事して戻ってからもうひと汗、糸島でテラスの動線が外で完結する場面など、確認済み事実の範囲で描写）。

## push・公開確認
- push: コミット `6c7e2167`（71ファイル: generate_site_data.py／price-data.json／facilities.json／index.html／en/index.html／sitemap.xml／build-article-fukuoka.py／articles 5本（福岡新規・カップル・予算3本）／area 56ページ／本記録・台帳・脳ノートstaging）。head d7c5d29e の上に競合なし・forceなし。
- 公開確認: 全URL HTTP 200（福岡記事は初回404→再確認200・タイトル表示確認）。トップのチップ「カップル・夫婦で（147軒）」、カップル特集147軒表示、予算ハブ50,000円〜帯に霞燦・SEPIA掲載を実取得で確認。
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし。有料申込なし。Search Console 操作なし。
