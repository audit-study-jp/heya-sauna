# ブラッシュアップループ記録 2026-12-06 19:20（3単位連続実行）

サイト: https://saunaoyado.com/

## 単位7: カップル・夫婦向け未確認施設の公式確認（12軒確認・4軒追加・1軒不成立・7軒未確認継続）
未確認45軒（うち4軒は前便で不成立確定）から12軒（biaclyn-hakodate／cymbals-iwaizumi／dotonbori-crystal2-bekkan／dotonbori-crystal3／hakuunsou-yugawara／hitaru-ishibashitei／hotel-soboku／housen-ruri／kasan-kirishima／kasumi-hanazumi／kitanokaze-saryo／kurashi-ine-ohara）を公式サイト・公式予約エンジン・運営会社公式発表でのみ確認（検証3便並列）。4軒で (a)対象客室・棟専用サウナ (b)定員2名以上（数値または2名利用の公式仕様）を確認し COUPLE_VERIFIED へ追加。カップル該当は機械集計で **220軒 → 224軒**、単位7残件は **41軒**（うち不成立確定5軒を含む）。

追加4軒（ラベル＝定員材料を含む。単位8の材料を兼ねる）:
- biaclyn-hakodate | ウェルネス棟スイート定員1〜2名・HUUM製プライベートサウナと水風呂（公式予約エンジンで全スイート1〜2名）
- hotel-soboku | 全9棟プライベートサウナ・基本定員1〜5名（公式客室ページで従来の未到達が解消）
- housen-ruri | サウナ・水風呂付き客室「瑠璃」11階2室・1室2名利用（公式客室ページが開業後に公開され一次確認へ格上げ／運営発表）
- kitanokaze-saryo | 客室「しおん」2名1室・ロウリュ可能な客室サウナと専用水風呂（運営会社公式発表・ダブルベッド2台）

不成立1軒: hitaru-ishibashitei（蔵サウナは敷地内の別棟・宿泊オプション55,000円／日で日帰り利用にも対応＝客室専用ではないため確定除外）
未確認継続7軒: cymbals-iwaizumi（グランピングMinimalにカップル利用の公式文言はあるが定員数値なし）／dotonbori-crystal2-bekkan（ベッド×2のみで定員数値なし）／dotonbori-crystal3（サウナ＆人間洗濯機ルームは90分・最大4名の体験プランとしての公式販売が濃厚で宿泊定員が確認できない）／hakuunsou-yugawara（定員は施設全体2〜4名のみ）／kasan-kirishima（定員はOTAのみ）／kasumi-hanazumi（公式に定員数値なし）／kurashi-ine-ohara（公式に定員数値なし）

反映: generate_site_data.py（COUPLE_VERIFIED +4）→ 生成器 → build-filter.py → build-article-couples.py → build-filter-upgrade.py → build-filter.py（トップ形式復元・1850便の正順序）→ build-budget.py。couple_fit 224件・人数フィルタ材料（定員解析211軒／3人182軒／4人以上162軒）を機械確認。
使ったスキル: affiliate-websites-a20-checklist（公式一次情報のみを根拠にする判定。OTA・まとめは不採用）／content-marketing-r7-checklist（特集ハブの母数を実数で更新）。変えた箇所: COUPLE_VERIFIED・絞り込みチップ・カップル特集ハブ・検索ページ・都道府県ページ。
AIっぽさ点検: 実施（ラベルは施設ごとの公式記載そのまま）。体験想像の点検: 実施（施設ページ本文は変更なし）。

## 単位6: 料金確認の継続（同一12軒を確認・新規採用0軒）
- 新規採用0軒。料金確認済み **55軒のまま**／未確認210軒。
- 既収録の再確認2軒: housen-ruri（41,800円／名・2名合計83,600円・運営発表）と kitanokaze-saryo（125,000円〜・2名1室）は price-data.json 収録済みで重複なし。
- 候補として残す1軒: biaclyn-hakodate の公式予約エンジン日付未定表示 295,680円〜（2名・朝食付き）は、取得時点の表示最安で静的料金表ではないため今回は不採用。公式の静的明示が取れれば採用候補。
- その他は公式の静的明示なし（動的料金のみ・利用料のみ）。
使ったスキル: affiliate-websites-a20-checklist（公式明示のみ採用・表示最安と静的料金を分ける判定）。変えた箇所: なし（price-data.json 無変更のため予算ハブは再生成のみで件数不変: 〜30,000円10軒／30,000〜50,000円14軒／50,000円〜31軒）。
AIっぽさ点検: 実施。体験想像の点検: 実施（本文変更なし）。

## 単位8（定員確認）
今回 ADD の4軒すべてで定員材料を COUPLE_VERIFIED のラベルへ数値が読める形で記録（1〜2名／1〜5名／2名利用／2名1室）。build-filter-upgrade.py の再解析で定員解析は 209→211軒。

## 単位3: 記事追加「大分で客室サウナ付きの宿を選ぶ」
- 新規: https://saunaoyado.com/articles/oita-sauna-rooms.html（県内4軒）。構成は「別府・鉄輪の全23棟（低温サウナ最高70℃前後・中学生以上という条件を先に明記）／別府・扇山の全14室（天然水の水風呂、ととのい椅子は中庭付き9室だけ）／由布院の全5棟スイート（水風呂・ロウリュは未確認のまま）／日田の16.5℃・かぼすアロマ・Harvia製」で、各施設固有の数字と条件で書き分けた。title・description・canonical・OGP・JSON-LD（Article／BreadcrumbList）付き。トップの読みものカードと sitemap.xml へ追加（build-article-oita.py）。
- 使ったスキル: website-copywriting-r7-checklist（温泉地を先に分け、条件を先に押さえる構成）／local-seo-r7-checklist（大分県ページ・九州ページ・九州沖縄記事への内部リンク）。変えた箇所: 記事新規1本＋トップカード＋sitemap＋build-article-oita.py。
- AIっぽさ点検: 実施（低温・中庭付き9室だけ・16.5℃など施設固有の事実で書き分け、汎用美辞なし）。体験想像の点検: 実施（鉄輪で棟の外に出ず熱と水と湯を行き来する場面、日田で着いた夜に部屋のサウナへ入る流れを置いた）。

## push・公開確認
- push: コミット `abc14cc6`（68ファイル。開始時 head 08f0f9c4 の上に積んだ。forceなし。並行便の assets/sns-profile-1024.png は対象外として除外）。
- 公開確認: 全URL HTTP 200（トップ／大分記事／カップル特集／検索／予算ハブ）。初回はデプロイ遅延で大分記事404・旧件数表示 → 再確認で大分記事200、カップル特集・検索の「2人OK」224件、トップの224軒表示と大分記事カードを確認。
- 内部リンク切れ0件（変更ファイルで機械チェック。favicon の絶対パスはルート実ファイルへの参照で正常）。a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし（130件を機械確認）。有料申込なし。Search Console 操作なし。

## 次の残件
ROCK & STEAM 別府の開業後（2026-12-18）確認、単位7残り41軒（うち不成立確定5軒を除く実質36軒＋ゆもと登別）、単位6料金確認の継続（biaclyn は静的明示が取れれば候補）、単位8の継続。
