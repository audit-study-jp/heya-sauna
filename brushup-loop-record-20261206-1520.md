# ブラッシュアップループ記録 2026-12-06 15:20（3単位連続実行）

サイト: https://saunaoyado.com/

## 単位7: カップル・夫婦向け未確認施設の公式確認（12軒確認・10軒追加）
未確認リストの次の12軒を公式サイト本体／公式予約エンジン／運営会社公式ページでのみ確認し、(a)対象客室・棟専用サウナ (b)定員2名以上 の両方を確認できた10軒を COUPLE_VERIFIED へ追加。カップル該当は **157軒 → 167軒**。単位7残件は **94軒**（今回未確認継続2軒を含む）。

追加10軒（根拠ラベル）:
- hotel-mei-fukuoka | サウナ付き客室「SAUNA」定員2名・水風呂付き（公式客室ページ: 定員2人／設備にサウナ・水風呂）
- hotel-minato-azabujuban | 全室プライベートサウナ付き・スタンダードクイーン定員1〜2名（公式客室ページ）
- hotel-minato-nishiazabu | 全室プライベートサウナ付き・定員1〜2名（公式客室ページ）
- hotel-nuqu | バレルサウナ付きサウナスイート Room101 定員2名（公式客室ページ: 収容人数2）
- il-azzurri | アズーリスイート最大6名・客室プライベートサウナ＋水風呂（公式お知らせ・FAQ）
- indigo-geo-house | 一棟貸し最大5名・海見えプライベートサウナ（運営公式予約ページ AirHost）
- infinity-setouchi | 1日1組の一棟貸し最大6名・バレルサウナ付き（公式トップ）
- iza-omimaiko | 貸切ヴィラ2棟とも専用サウナ付き（凪 最大10名／波 最大9名。運営会社LDKプロジェクト公式）
- jp-house-obusa | 一棟貸し最大8名・ヒノキ卵型サウナ付き（公式サイト・宿泊案内）
- kanatanosato-wakayama | プライベートサウナ付き一棟貸しヴィラ定員1〜6名（公式客室ページ）

未確認のまま残す2軒（理由）:
- hotel-soboku: 全棟プライベートサウナは公式確認できたが、棟ごとの定員が公式トップ・公式FAQに無く、公式予約エンジンの客室詳細にも到達できず (b) 未確認
- housen-ruri: 公式サイト内に「瑠璃」の客室ページ自体が無く、確認できたのは運営者のプレスリリースのみ（今回の根拠範囲外）。運営発表では「1室2名利用」の料金条件と客室内ロウリュサウナの記載があるため、公式サイトへ客室ページが載れば ADD 相当になり得る申し送り

反映: generate_site_data.py（COUPLE_VERIFIED +10）→ 生成器 → build-filter.py → build-article-couples.py。facilities.json・index.html のチップ「カップル・夫婦で（167軒）」と couple_fit 167件を機械確認。
使ったスキル: affiliate-websites-a20-checklist（公式一次情報のみを根拠にする判定を継続。運営発表は根拠範囲外として housen-ruri を見送り、運営会社の公式施設ページは根拠として採用＝iza-omimaiko）／content-marketing-r7-checklist（特集ハブの母数を実数で更新）。変えた箇所: COUPLE_VERIFIED・絞り込みチップ・カップル特集ハブ・都道府県ページの絞り込みバー。
AIっぽさ点検: 実施（根拠ラベルは施設ごとの公式記載そのまま）。体験想像の点検: 実施（施設ページ本文は変更なし）。

## 単位6: 料金確認の継続（12軒確認・新規採用0軒）
単位7と同一の12軒について、公式サイトの静的な料金明示（料金表・料金ページ）を併せて確認。新規採用は **0軒**。料金確認済みは price-data.json 49件・予算ハブ表示49軒（〜30,000円帯9／30,000〜50,000円帯11／50,000円〜帯29）のまま、未確認は216軒。

- hotel-nuqu: 公式料金表で平日15,990円〜を確認したが、前ラン（13:50便）で採用済みのため重複追加なし
- みなと麻布十番／みなと西麻布: 静的な料金表はあるが Day-Use／Night-Use／Day-Stay の内訳のみで、1泊（宿泊）料金の明示ではないため不採用。Day-Stay 料金（麻布十番クイーン35,000円／西麻布ラグジュアリー40,000円）を宿泊料金と誤読しないこと
- housen-ruri: 運営発表に41,800円（1泊2食付・1室2名利用1名あたり）の記載はあるが、公式サイトの料金ページではなく現行性も取れないため不採用（price-data の定義どおり）
- 残り8軒（mei／soboku／il-azzurri／indigo／infinity-setouchi／iza／jp-house／kanatanosato）は公式に静的明示なし（動的検索のみ）

反映: 変更なし（build-budget.py を再実行し、予算ハブ3本と price-data 49件の一致を確認）。
使ったスキル: affiliate-websites-a20-checklist（公式明示のみ採用・Day-Stay等「宿泊でない料金」を混ぜない判定）。変えた箇所: なし（検証のみ）。
AIっぽさ点検: 実施。体験想像の点検: 実施（本文変更なし）。

## 単位3: 記事追加「新潟で客室サウナ付きの宿を選ぶ」
- 新規: https://saunaoyado.com/articles/niigata-sauna-rooms.html（新潟県内5軒: 月岡温泉の白玉の湯 華鳳／妙高のHOTEL SOBOKUとサウナイン新潟妙高高原／十日町の里山十帖 THE HOUSE SEN／新潟市内のTOVILLA STAY 新潟本町）。「町で分ける」構成にし、華鳳はチラー約16℃常時維持・対象客室の限定、SOBOKUは氷入り水風呂とよもぎパック、サウナインは対象2室のみと水風呂未確認、SENはサウナ2か所と地下水かけ流し、TOVILLAは定員10名と水風呂未確認を、それぞれ条件を隠さず書いた。title・description・canonical・OGP・JSON-LD（Article／BreadcrumbList）付き。トップの読みものカードと sitemap.xml へ追加。内部リンク切れ0件（TEMPLATEとfavicon絶対パスは従来どおり対象外として実在確認済み）。
- 使ったスキル: website-copywriting-r7-checklist（町と形で分ける構成・対象客室と未確認項目の明記）／local-seo-r7-checklist（県ページ・中部エリアページへの内部リンク）。変えた箇所: 記事新規1本＋トップカード＋sitemap＋build-article-niigata.py。
- AIっぽさ点検: 実施（各節は施設固有の事実＝63㎡・約16℃・全9棟・よもぎパック・地下水かけ流し夏期約16〜17℃・定員10名等で書き分け、締め文を揃えていない）。体験想像の点検: 実施（月岡で夕食後に部屋着のまま熱へ入る場面、妙高のテラスで雪国の空気に当たる場面など、確認済み事実の範囲で描写）。

## push・公開確認
- push: コミット `3742d705`（70ファイル: generate_site_data.py／facilities.json／index.html／en/index.html／sitemap.xml／articles 5本／area 56ページ／build-article-niigata.py／本記録／台帳／脳ノートstaging）。head 6be65b11 の上に競合なし・forceなし。
- 公開確認: 全URL HTTP 200（新潟記事はデプロイ遅延で初回404→再確認200・タイトル表示確認）。トップのチップ「カップル・夫婦で（167軒）」とカップル特集ハブの167軒表記を実取得で確認。内部リンク切れ0件。
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし。有料申込なし。Search Console 操作なし。
