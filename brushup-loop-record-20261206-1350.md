# ブラッシュアップループ記録 2026-12-06 13:50（3単位連続実行）

サイト: https://saunaoyado.com/

## 単位7: カップル・夫婦向け未確認施設の公式確認（12軒確認・9軒追加）
未検証リストの次の12軒を公式サイト本体／運営会社の公式発表で確認し、(a)対象客室・棟専用サウナ (b)定員2名以上 の両方を確認できた9軒を COUPLE_VERIFIED へ追加。カップル該当は **131軒 → 140軒**。単位7残件は 130−12=118軒＋今回未確認継続3軒を含む計121軒。

追加9軒（根拠）:
- coral-resort-atsuhama | SANGO定員5名・屋外プライベートサウナ | https://coral-resort.jp/atsuhama/facility/a101/
- cova-kakuda | HAMAAGE定員4名・客室プライベートサウナ（公式英語サイト） | https://en.cova-iseshima.jp/rooms/hamaage/
- crystal-villa-nanjo | D棟定員4名・バレルサウナ付き一棟貸切 | https://crystalvilla.jp/okinawa/rooms/
- crystal-villa-shirahama-parkside | 各棟定員12名・全棟サウナ完備（運営会社公式発表） | 運営会社リゾートライフの公式発表
- crystal-villa-shirahama | a棟定員10名・サウナ付き | https://crystalvilla.jp/shirahama/rooms/?s=sauna
- crystal-villa-shirarahama | A〜C棟定員14名・全棟1棟貸し切りサウナ付き（運営会社公式発表） | 運営会社のPR TIMES公式発表
- dandan-yokoze | 一棟貸し最大5名・専用フィンランド式サウナ | https://dndn.space/
- dd-sauna-okayama | 全室完全個室・最大5名・宿泊可能な個室サウナ（運営会社公式発表） | 運営会社ヴィクトワールのPR TIMES公式発表
- earthboat-nasu | 定員3名・全室プライベートサウナ | https://earthboat.jp/nasu

未確認のまま残す3軒（理由）:
- cymbals-iwaizumi: 室内サウナ／バレルサウナは公式確認できたが、公式に定員の明記なし
- dotonbori-crystal2-bekkan／dotonbori-crystal3: 公式LPにサウナ・水風呂の明記はあるが対象客室の定員明記なし（ベッド数のみ）

反映: generate_site_data.py（COUPLE_VERIFIED +9）→ 生成器 → build-filter.py → build-article-couples.py。facilities.json couple_fit=140、チップ「カップル・夫婦で（140軒）」を機械確認。
使ったスキル: affiliate-websites-a20-checklist（公式一次情報のみを根拠にする判定。運営会社の公式発表は従来の掲載基準と同種として採用し、その旨を明記）／content-marketing-r7-checklist（特集ハブの母数を実数で更新）。変えた箇所: COUPLE_VERIFIED・絞り込みチップ・カップル特集ハブ・都道府県ページの絞り込みバー。
AIっぽさ点検: 実施（根拠ラベルは施設ごとの公式記載そのまま）。体験想像の点検: 実施（施設ページ本文は変更なし）。

## 単位6: 料金確認の継続（10軒確認・新規採用1軒）
公式サイト・公式料金表・公式予約表示のみで10軒を確認し、新規採用は1軒。料金確認済み **45軒 → 46軒**／未確認 219軒。〜30,000円帯（under15000＋15000-30000）は 9軒→10軒（予算ハブ budget-under-30000 は10軒表示）。

- 採用: hotel-nuqu 15,990円〜（サウナスイート平日・公式料金表 https://www.nuqu.jp/price/ ・税込、入湯税150円別）→ 帯 15000-30000
- 既存収録の再確認: sauna-in-myoko 50,000円〜／grappa-namerikawa 24,800円〜／1名（いずれも公式で再確認。grappa はサウナ利用が別途8,000円/組の公式明記あり——従来の収録基準＝1名額の扱いは変更せず、要注意として本記録に残す）
- 不採用7軒: hotel-soboku／sauna-cottage-akiu／sky-hill-izukogen（動的料金のみ）、il-azzurri（期間限定発表で現行性なし）、fumai-sauna-inn（日帰り料金のみ）、oll-toyama（公式で確定できず。Airbnb掲載文の実ブラウザ確認が取れれば22,000円フラットの有力候補として残件）、moon-and-sun-atami（最大定員時の1名額のみで1棟最安を特定できず）

反映: price-data.json +1 → generate_site_data.py → build-budget.py（予算ハブ3本＋トップの予算セクション再生成）。
使ったスキル: affiliate-websites-a20-checklist（公式明示のみ採用・OTA価格は不採用）。変えた箇所: price-data.json・予算ハブ・トップ予算セクション。
AIっぽさ点検: 実施。体験想像の点検: 実施（本文変更なし）。

## 単位3: 記事追加「千葉で客室サウナ付きの宿を選ぶ」
- 新規: https://saunaoyado.com/articles/chiba-sauna-rooms.html（千葉県内7軒: 鴨川3軒／九十九里／勝浦／木更津／蘇我）。title・description・canonical・OGP・JSON-LD（Article／BreadcrumbList）付き。トップの読みものカードと sitemap.xml へ追加。内部リンク切れ0件（サイト全体の機械チェックでも実質0件。faviconの絶対パスは実ファイル存在を確認済み）。
- 使ったスキル: website-copywriting-r7-checklist（場所で分ける構成・対象棟の限定を明記）／local-seo-r7-checklist（県ページ・関東エリアページへの内部リンク）。変えた箇所: 記事新規1本＋トップカード＋sitemap＋build-article-chiba.py。
- AIっぽさ点検: 実施（各節は施設固有の事実＝110℃・チラー10℃以下・薪＋地下天然水・棟ごとに違うサウナ等で書き分け）。体験想像の点検: 実施（海から戻って棟の中で熱と水を往復する場面など、確認済み事実の範囲で描写）。

## push・公開確認
- push: コミット `90e064ee`（73ファイル: generate_site_data.py／price-data.json／facilities.json／index.html／en/index.html／articles 5本（千葉新規・カップル・予算3本）／build-article-chiba.py／sitemap.xml／area 56ページ／本記録・脳ノートstaging）。head 038e5ee4 の上に競合なし・forceなし。
- 公開確認: 千葉記事は初回404（Pages反映ラグ）→再確認で200・タイトル表示確認。カップル特集は140軒表示、予算ハブ〜30,000円にNUQU掲載、トップのチップ「カップル・夫婦で（140軒）」を実取得で確認。全URL HTTP 200。
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし。有料申込なし。Search Console 操作なし。
