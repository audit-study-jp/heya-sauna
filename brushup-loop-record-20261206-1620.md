# ブラッシュアップループ記録 2026-12-06 16:20（3単位連続実行）

サイト: https://saunaoyado.com/

## 単位7: カップル・夫婦向け未確認施設の公式確認（12軒確認・4軒追加）
未確認リストの次の12軒（mitoyotsuru-toji／mizutokaze-kumejima／moon-and-sun-atami／musiro-yokote／nagisato-villa-clover／namiji-notta／nasu-bettei-kai／nasu-utopia／niseko-northern-annupuri／oarai-park-hotel／ocean-retreat-naruto／ohtaya-toba）を公式サイト本体／公式予約エンジン／運営会社公式ページでのみ確認し、(a)対象客室・棟専用サウナ (b)定員2名以上 の両方を確認できた4軒を COUPLE_VERIFIED へ追加。カップル該当は **175軒 → 179軒**。単位7残件は **82軒**（今回未確認継続8軒を含む）。

追加4軒（根拠ラベル）:
- mitoyotsuru-toji | 完全一棟貸し定員最大11名・酒蔵サウナ（公式: 最大11名宿泊可能／一棟貸し棟内の本格フィンランド式サウナ・セルフロウリュ可）
- moon-and-sun-atami | 全4棟に棟専用フィンランド式サウナ・定員5〜10名（公式: 各棟にフィンランド式サウナ完備／定員は棟別5〜10名）
- niseko-northern-annupuri | 定員2名・客室プライベートサウナ付きデラックススイート60㎡（公式客室ページ: 宿泊人数2名様／Auroom Cala Glass＋TYLOヒーター）
- oarai-park-hotel | サウナ付きヴィラ定員最大6名・棟専用サウナ（公式ヴィラページ: KOLMIO定員6名・HARVIAサウナ＋大洗温泉露天風呂）

未確認のまま残す8軒（理由）:
- mizutokaze-kumejima: 公式本体・公式予約とも定員記載なし、サウナの所在も「Sauna」の1語のみで専用性が特定できない
- musiro-yokote: (a)は公式予約で確認（1日1組・完全プライベート）だが定員の公式明記なし
- nagisato-villa-clover: 公式サイト自体が存在せず、根拠はAirbnbホスト情報のみ（前便と同じ結論）
- namiji-notta: サウナは宿泊と別予約の独立した貸切施設で (a) 不成立。宿泊定員も公式明記なし
- nasu-bettei-kai: 定員は公式予約で確認（2〜6名）だが、サウナ「サ房」の明記は運営者発表（PR転載）でのみ確認でき、公式本体・公式予約の客室設備欄に記載なし
- nasu-utopia: (a)は公式で確認（ヴィラ付きプライベートサウナ）だが定員の公式数値記載なし
- ocean-retreat-naruto: サウナは事前予約の有料オプション（テントサウナ・日帰り枠あり）で客室専用ではなく (a) 不成立
- ohtaya-toba: (a)は公式で確認（プライベートサウナ付き客室7室）だが対象客室の定員の公式記載なし

反映: generate_site_data.py（COUPLE_VERIFIED +4）→ 生成器 → build-filter.py → build-article-couples.py。facilities.json・index.html のチップ「カップル・夫婦で（179軒）」と couple_fit 179件を機械確認。
使ったスキル: affiliate-websites-a20-checklist（公式一次情報のみを根拠にする判定を継続。PR転載・予約サイト・Airbnbは根拠にしない）／content-marketing-r7-checklist（特集ハブの母数を実数で更新）。変えた箇所: COUPLE_VERIFIED・絞り込みチップ・カップル特集ハブ・都道府県ページの絞り込みバー。
AIっぽさ点検: 実施（根拠ラベルは施設ごとの公式記載そのまま。「2人OK｜」表記は読者向け表記ルールを維持）。体験想像の点検: 実施（施設ページ本文は変更なし）。

## 単位6: 料金確認の継続（同一12軒を確認・新規採用1軒）
- moon-and-sun-atami: 公式棟別ページ（DREAM VILLA）の「From ¥18,100 per person for 5 adults（素泊まり）」→ 1名あたり表示で利用人数（5名）が併記されているため既存定義どおり合計し、90,500円〜・50,000円〜帯で新規採用。サウナ付き最安棟（定員5名）であることも確認
- mitoyotsuru-toji（29,700円／2名〜）・nasu-bettei-kai・oarai-park-hotel・ohtaya-toba は採用済み（重複なし）
- ocean-retreat-naruto: 公式に「2名様 30,000円（平日）／1組1泊」の静的表はあるが、サウナは別料金のオプションのため対象客室の料金とは言えず不採用
- 残り6軒は公式に静的明示なし（niseko-northern は動的料金のみ、nasu-utopia は公式静的表記なし、ほか定員・所在の確認段階で不採用）

料金確認済みは price-data.json 51件 → **52件**・予算ハブ表示52軒（〜30,000円帯9／30,000〜50,000円帯12／50,000円〜帯31）、未確認は213軒。
反映: price-data.json +1 → generate_site_data.py → build-budget.py（予算ハブ3本と price-data 52件の一致を確認）。
使ったスキル: affiliate-websites-a20-checklist（公式明示のみ採用・単位が特定できない金額やサウナ別料金の宿泊料を混ぜない判定）。変えた箇所: price-data.json・予算ハブ3本・トップの予算セクション件数。
AIっぽさ点検: 実施。体験想像の点検: 実施（本文変更なし）。

## 単位3: 記事追加「東京で客室サウナ付きの宿を選ぶ」
- 新規: https://saunaoyado.com/articles/tokyo-sauna-rooms.html（都内12軒）。構成は「港区のみなと3軒（全室型）／池袋・新宿・押上の駅近／浅草・神保町の街型／目黒・虎ノ門のラグジュアリー（対象は一部の客室）／北参道と奥多摩（sauna9の両極）」で、温泉地型の記事と差別化した「全室型か一部客室型か」の軸を結論に置いた。各節は施設固有の事実（西麻布110℃、北参道の水風呂約15℃、奥多摩の湧水・水深80cm、hisoca全32室、雅叙園は60室中11室、オークラはスチーム等）で書き分け、水風呂・ロウリュの未確認は未確認のまま明記。title・description・canonical・OGP・JSON-LD（Article／BreadcrumbList）付き。トップの読みものカードと sitemap.xml へ追加。内部リンク切れ0件。
- 使ったスキル: website-copywriting-r7-checklist（結論先行・全室型／一部型の取り違え防止を冒頭に配置）／local-seo-r7-checklist（東京都ページ・関東エリアページ・プライベートサウナまとめへの内部リンク）。変えた箇所: 記事新規1本＋トップカード＋sitemap＋build-article-tokyo.py。
- AIっぽさ点検: 実施（締め文を揃えず、未確認項目を正直に残した）。体験想像の点検: 実施（北参道のデッキ、奥多摩の湧水など確認済み事実の範囲で場面を置いた）。

## push・公開確認
- push: コミット `fe840710`（本体15ファイル）＋ `90912d95`（エリア・都道府県56ページ）。初回の一括push（71ファイル）は RemoteDisconnected で未達を確認（head不変）→ 分割pushで解消、forceなし。head 34a488d6 の上に積んだ。
- 公開確認: 全URL HTTP 200（トップ／東京記事／カップル特集／予算ハブ）。トップのチップ「カップル・夫婦で（179軒）」を実取得で確認。内部リンク切れ0件。
- a8mat 文字列（4BGK7W+GFT3SY+4X1W+BW8O2）は変更なし。有料申込なし。Search Console 操作なし。
