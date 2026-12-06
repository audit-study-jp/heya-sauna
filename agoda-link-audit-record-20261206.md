# Agoda（A8経由）リンク着地監査 記録（2026-12-06）

まお指示「Agodaのリンクはちゃんとそのサウナ付き客室になってるかを確認して」「普通の客室に飛んだら意味ないから」を受けた全件監査。最終判断の主体は Muse（社長）。

## 結論サマリー（メイン報告用集計）

- **監査対象: 実リンク設置済み 43施設／ユニークリンク 43件（サイト内出現 130か所＝施設ページ86＋エリア・都道府県・トップの比較表44）**
- **着地判定: 正常 43件／異常 0件**
  - 発行先スラッグと最終着地が完全一致: 41件
  - Agoda 側の正規スラッグへ自動転送され同一施設に着地: 2件（hotel hisoca ikebukuro、森のスパリゾート 北海道ホテル。いずれも着地ページの内容で施設名・所在地を実確認済み）
  - 宿の取り違え: 0件／検索結果・Agodaトップへの着地: 0件／リンク切れ: 0件（全件 HTTP 200、リダイレクト2〜3回、着地URLに cid=1900500 が付与されアフィリエイト計測も正常）
- **客室レベルの着地: 全件「宿の物件ページ止まり」= 仕様上の限界**（下記）。緩和策として CTA に客室選択の案内文を43施設・86か所へ追加し push・公開確認済み（commit 08f524f954e2a7f68c68693432c21959753a055c）。
- **再発行が必要な異常リンク: 0件**（A8 管理画面での作業は今回発生せず）。

## 監査方法

1. サイト内全 HTML から px.a8.net の href を機械抽出（130件）。全件が a8mat `4BGK7W+GFT3SY+4X1W+BW8O2` ＋ `a8ejpredirect`（リンク先URL指定）形式で、リダイレクト指定のない素のリンクは 0件。
2. 発行記録（a8-links-20261205.md／a8-links-wave2-20261205.md／a8-links-wave3-20261205.md）と突き合わせ: 発行総数 43件（第1波4＋第2波11＋第3波28）とサイト内のユニーク着地先 43件が一致。施設ページごとに着地先は1種類のみで、エリアページ等も同一施設には同じ着地先を再利用（不一致 0件）。
3. ユニークリンク43件すべてを curl でリダイレクト追跡（px.a8.net → ow.a8.net → agoda.com）し、最終着地URLと HTTP ステータスを取得。スラッグが変わった2件は着地ページ本文で施設の同一性を実確認した。

## 仕様上の限界（客室レベル着地について）

- A8 の商品リンク作成（リンク先URL指定）では agoda.com 内の任意URLを指定できるが、Agoda の物件ページは客室選択をページ内（「お部屋の選択」セクション）で行う設計で、**客室単位の安定した着地URL形式は確認できなかった**（発行3波とも物件ページURLで発行されている）。
- したがって「サウナ付き客室そのものへの着地」は現行仕様では実現できず、**宿の物件ページ着地が仕様上の限界**。読者の取り違え防止はサイト側の案内文で担保する（下記緩和策）。

## 緩和策の実施（2026-12-06、本監査で実施）

実リンク設置済みの43施設ページの CTA（各ページ上下2か所・計86か所）に、PR表記の直後へ案内文を統一形式で追加。a8mat 文字列・href は無変更（a8mat 出現数 130件のまま維持を機械確認）。

- 客室名明示型（29件）: 例「※リンク先は宿全体のページです。ご予約の際は、サウナ付きの対象客室「サウナツイン」を選んでください。」（客室名は各ページのスペック表「対象客室」欄の記載から転記）
- 全客室型（11件）: 「※リンク先は宿全体のページです。この宿は全客室がサウナ付きの対象です。」
- 貸切施設型（2件: 湯原温泉 八景／おーゆホテル）: 「※リンク先は宿全体のページです。この宿のサウナは客室ではなく館内の貸切施設です。詳細はこのページのスペック表「対象客室」欄をご覧ください。」
- スペック表誘導型（1件: hotel Giraffe Nakasu 白。スペック表に対象客室名の記載がないため）: 「※リンク先は宿全体のページです。ご予約の際は、サウナ付きの対象客室（このページのスペック表「対象客室」欄に記載）を選んでください。」

push: GitHub Push トークン経路、commit `08f524f954e2a7f68c68693432c21959753a055c`（43ファイル）。公開確認: richmond-sendai／hotel-hisoca-ikebukuro／hakkei-yubara の3ページで案内文の表示を実取得確認（初回取得時は Pages 反映ラグあり、再取得で確認）。

## 対応表（全43件）

| 施設（ページ表記） | 施設ページ | 発行先（agodaパス） | 最終着地（agodaパス） | HTTP | 判定 |
|---|---|---|---|---|---|
| 別館うみね（別府鉄輪温泉） | hotel/annex-umine.html | /ja-jp/annex-umine/hotel/beppu-jp.html | /ja-jp/annex-umine/hotel/beppu-jp.html | 200 | 正常（スラッグ完全一致） |
| 有馬温泉 nebi（有馬温泉） | hotel/arima-nebi.html | /ja-jp/arima-hot-spring-ryokan-nebi/hotel/kobe-jp.html | /ja-jp/arima-hot-spring-ryokan-nebi/hotel/kobe-jp.html | 200 | 正常（スラッグ完全一致） |
| 足羽川リトアート asunowa（福井） | hotel/asunowa-fukui.html | /ja-jp/asunowa-h86464797/hotel/fukui-jp.html | /ja-jp/asunowa-h86464797/hotel/fukui-jp.html | 200 | 正常（スラッグ完全一致） |
| AWAUMI富士河口湖リゾート（河口湖） | hotel/awaumi-kawaguchiko.html | /ja-jp/awaumi-fujikawaguchiko-resort-h42010286/hotel/fujikawaguchiko-jp.html | /ja-jp/awaumi-fujikawaguchiko-resort-h42010286/hotel/fujikawaguchiko-jp.html | 200 | 正常（スラッグ完全一致） |
| BASE LAYER HOTEL NAGOYA NISHIKI（名古屋・錦） | hotel/base-layer-nagoya.html | /ja-jp/base-layer-hotel-nagoya/hotel/nagoya-jp.html | /ja-jp/base-layer-hotel-nagoya/hotel/nagoya-jp.html | 200 | 正常（スラッグ完全一致） |
| CANALIS Baycourt Resort &amp; Spa Residence（大阪・南港） | hotel/canalis-baycourt.html | /ja-jp/canalis-baycourt-resort/hotel/osaka-jp.html | /ja-jp/canalis-baycourt-resort/hotel/osaka-jp.html | 200 | 正常（スラッグ完全一致） |
| CINQS HOTEL（大阪・なんば） | hotel/cinqs-hotel.html | /ja-jp/cinqs-hotel/hotel/osaka-jp.html | /ja-jp/cinqs-hotel/hotel/osaka-jp.html | 200 | 正常（スラッグ完全一致） |
| 暖雪 札幌（札幌） | hotel/dansetsu-sapporo.html | /ja-jp/dansetsu-sapporo/hotel/sapporo-jp.html | /ja-jp/dansetsu-sapporo/hotel/sapporo-jp.html | 200 | 正常（スラッグ完全一致） |
| ESSENCE KARUIZAWA（軽井沢） | hotel/essence-karuizawa.html | /ja-jp/essence-karuizawa/hotel/all/karuizawa-jp.html | /ja-jp/essence-karuizawa/hotel/all/karuizawa-jp.html | 200 | 正常（スラッグ完全一致） |
| edit x seven Fuji Gotemba（御殿場） | hotel/edit-seven-gotemba.html | /ja-jp/fav-lux-fuji-gotemba/hotel/gotemba-jp.html | /ja-jp/fav-lux-fuji-gotemba/hotel/gotemba-jp.html | 200 | 正常（スラッグ完全一致） |
| hotel Giraffe Nakasu 白（福岡・中洲） | hotel/giraffe-nakasu-haku.html | /ja-jp/giraffe-nakasu/hotel/fukuoka-jp.html | /ja-jp/giraffe-nakasu/hotel/fukuoka-jp.html | 200 | 正常（スラッグ完全一致） |
| GOOD NATURE HOTEL KYOTO（京都・四条河原町） | hotel/good-nature-kyoto.html | /ja-jp/good-nature-hotel-kyoto/hotel/kyoto-jp.html | /ja-jp/good-nature-hotel-kyoto/hotel/kyoto-jp.html | 200 | 正常（スラッグ完全一致） |
| 仙石原古今（箱根仙石原） | hotel/sengokuhara-cocon.html | /ja-jp/h46244411/hotel/hakone-jp.html | /ja-jp/h46244411/hotel/hakone-jp.html | 200 | 正常（スラッグ完全一致） |
| ホテル・アンドルームス那覇ポート（那覇） | hotel/androoms-naha.html | /ja-jp/hotel-androoms-naha-port/hotel/okinawa-main-island-jp.html | /ja-jp/hotel-androoms-naha-port/hotel/okinawa-main-island-jp.html | 200 | 正常（スラッグ完全一致） |
| ホテル・アンドルームス札幌すすきの（札幌・すすきの） | hotel/androoms-sapporo.html | /ja-jp/hotel-androoms-sapporo-susukino/hotel/sapporo-jp.html | /ja-jp/hotel-androoms-sapporo-susukino/hotel/sapporo-jp.html | 200 | 正常（スラッグ完全一致） |
| HOTEL AO KANAZAWA（金沢） | hotel/hotel-ao-kanazawa.html | /ja-jp/hotel-ao-kanazawa/hotel/all/kanazawa-jp.html | /ja-jp/hotel-ao-kanazawa/hotel/all/kanazawa-jp.html | 200 | 正常（スラッグ完全一致） |
| HOTEL C&amp;I KORIYAMA（郡山） | hotel/ci-koriyama.html | /ja-jp/hotel-c-i/hotel/fukushima-jp.html | /ja-jp/hotel-c-i/hotel/fukushima-jp.html | 200 | 正常（スラッグ完全一致） |
| HOTEL GREAT MORNING（福岡・博多） | hotel/hotel-great-morning.html | /ja-jp/hotel-great-morning_2/hotel/fukuoka-jp.html | /ja-jp/hotel-great-morning_2/hotel/fukuoka-jp.html | 200 | 正常（スラッグ完全一致） |
| hotel hisoca ikebukuro（東京・池袋） | hotel/hotel-hisoca-ikebukuro.html | /ja-jp/hotel-hisoca-ikebukuro/hotel/tokyo-jp.html | /ja-jp/hisoca/hotel/tokyo-jp.html | 200 | 正常（Agoda正規スラッグへ転送・同一施設を実確認） |
| 日本の宿 古窯（かみのやま温泉） | hotel/koyo-kaminoyama.html | /ja-jp/hotel-koyo/hotel/yamagata-jp.html | /ja-jp/hotel-koyo/hotel/yamagata-jp.html | 200 | 正常（スラッグ完全一致） |
| HOTEL LEPO CHAHAL（松山） | hotel/lepo-chahal.html | /ja-jp/hotel-lepo-chahal_3/hotel/all/matsuyama-jp.html | /ja-jp/hotel-lepo-chahal_3/hotel/all/matsuyama-jp.html | 200 | 正常（スラッグ完全一致） |
| HOTEL MAZARIUM（盛岡） | hotel/hotel-mazarium.html | /ja-jp/hotel-mazarium-h76153167/hotel/morioka-jp.html | /ja-jp/hotel-mazarium-h76153167/hotel/morioka-jp.html | 200 | 正常（スラッグ完全一致） |
| HOTEL みなと 虎ノ門（東京・新橋／虎ノ門） | hotel/minato-toranomon.html | /ja-jp/hotel-minato-toranomon/hotel/all/tokyo-jp.html | /ja-jp/hotel-minato-toranomon/hotel/all/tokyo-jp.html | 200 | 正常（スラッグ完全一致） |
| ホテルプラタナス新横浜（新横浜） | hotel/platanus-shinyokohama.html | /ja-jp/hotel-platanus-shin-yokohama/hotel/yokohama-jp.html | /ja-jp/hotel-platanus-shin-yokohama/hotel/yokohama-jp.html | 200 | 正常（スラッグ完全一致） |
| THE MARK GRAND HOTEL（さいたま新都心） | hotel/mark-grand-hotel.html | /ja-jp/hotel-rafre-saitama/hotel/saitama-jp.html | /ja-jp/hotel-rafre-saitama/hotel/saitama-jp.html | 200 | 正常（スラッグ完全一致） |
| ISHINOYA 熱海（熱海） | hotel/ishinoya-atami.html | /ja-jp/ishinoya-atami/hotel/atami-jp.html | /ja-jp/ishinoya-atami/hotel/atami-jp.html | 200 | 正常（スラッグ完全一致） |
| かのほてる＆CABIN 千葉蘇我（千葉・蘇我） | hotel/kanohotel-soga.html | /ja-jp/kanohotel-and-cabin-chiba-soga/hotel/all/chiba-jp.html | /ja-jp/kanohotel-and-cabin-chiba-soga/hotel/all/chiba-jp.html | 200 | 正常（スラッグ完全一致） |
| 霧島雲海の森 銘水の宿 霧の里（霧島温泉郷） | hotel/kirinosato.html | /ja-jp/kirishima-unkai-terrace-meisui-no-yado-kiri-no-sato/hotel/kirishima-jp.html | /ja-jp/kirishima-unkai-terrace-meisui-no-yado-kiri-no-sato/hotel/kirishima-jp.html | 200 | 正常（スラッグ完全一致） |
| 北こぶし知床 ホテル＆リゾート（北海道・知床） | hotel/kitakobushi-shiretoko.html | /ja-jp/kitakobushi-shiretoko-hotel-resort/hotel/shari-jp.html | /ja-jp/kitakobushi-shiretoko-hotel-resort/hotel/shari-jp.html | 200 | 正常（スラッグ完全一致） |
| 皆美館（松江しんじ湖温泉） | hotel/minamikan-matsue.html | /ja-jp/minami-kan/hotel/izumo-jp.html | /ja-jp/minami-kan/hotel/izumo-jp.html | 200 | 正常（スラッグ完全一致） |
| ニュー阿寒ホテル（阿寒湖温泉） | hotel/new-akan-hotel.html | /ja-jp/new-akan-hotel/hotel/kushiro-jp.html | /ja-jp/new-akan-hotel/hotel/kushiro-jp.html | 200 | 正常（スラッグ完全一致） |
| 9HOTEL TENJIN（福岡・天神） | hotel/9hotel-tenjin.html | /ja-jp/ninehotel-tenjin/hotel/fukuoka-jp.html | /ja-jp/ninehotel-tenjin/hotel/fukuoka-jp.html | 200 | 正常（スラッグ完全一致） |
| おーゆホテル（皆生温泉） | hotel/oyu-kaike.html | /ja-jp/ou-hotel_3/hotel/yonago-jp.html | /ja-jp/ou-hotel_3/hotel/yonago-jp.html | 200 | 正常（スラッグ完全一致） |
| Rakuten STAY VILLA 日光（日光） | hotel/rakuten-stay-villa-nikko.html | /ja-jp/rakuten-stay-villa-nikko/hotel/nikko-jp.html | /ja-jp/rakuten-stay-villa-nikko/hotel/nikko-jp.html | 200 | 正常（スラッグ完全一致） |
| リゾートホテル モアナコースト（鳴門） | hotel/moana-coast.html | /ja-jp/resort-hotel-moana-coast/hotel/naruto-jp.html | /ja-jp/resort-hotel-moana-coast/hotel/naruto-jp.html | 200 | 正常（スラッグ完全一致） |
| リッチモンドホテル仙台（仙台） | hotel/richmond-sendai.html | /ja-jp/richmond-hotel-sendai/hotel/sendai-jp.html | /ja-jp/richmond-hotel-sendai/hotel/sendai-jp.html | 200 | 正常（スラッグ完全一致） |
| 大谷山荘（長門湯本温泉） | hotel/otanisanso.html | /ja-jp/ryokan-otani-sanso/hotel/nagato-jp.html | /ja-jp/ryokan-otani-sanso/hotel/nagato-jp.html | 200 | 正常（スラッグ完全一致） |
| 黒川温泉 旅館 湯本荘（黒川温泉） | hotel/yumotoso-kurokawa.html | /ja-jp/ryokan-yumotosou/hotel/minamioguni-jp.html | /ja-jp/ryokan-yumotosou/hotel/minamioguni-jp.html | 200 | 正常（スラッグ完全一致） |
| シーサイドホテル舞子ビラ神戸（神戸・舞子） | hotel/maikovilla-kobe.html | /ja-jp/seaside-hotel-maiko-villa-kobe/hotel/kobe-jp.html | /ja-jp/seaside-hotel-maiko-villa-kobe/hotel/kobe-jp.html | 200 | 正常（スラッグ完全一致） |
| 新潟月岡温泉 白玉の湯 華鳳（月岡温泉） | hotel/kahou-tsukioka.html | /ja-jp/shiratamano-yu-kahou/hotel/niigata-jp.html | /ja-jp/shiratamano-yu-kahou/hotel/niigata-jp.html | 200 | 正常（スラッグ完全一致） |
| 森のスパリゾート 北海道ホテル（北海道・帯広） | hotel/hokkaido-hotel.html | /ja-jp/spa-resort-in-the-forest-hokkaido-hotel/hotel/tokachi-jp.html | /ja-jp/hokkaido-hotel/hotel/tokachi-jp.html | 200 | 正常（Agoda正規スラッグへ転送・同一施設を実確認） |
| Y-HOTEL（広島市） | hotel/y-hotel-hiroshima.html | /ja-jp/y-hotel/hotel/all/hiroshima-jp.html | /ja-jp/y-hotel/hotel/all/hiroshima-jp.html | 200 | 正常（スラッグ完全一致） |
| 湯原温泉 八景（湯原温泉） | hotel/hakkei-yubara.html | /ja-jp/yubara-onsen-hakkei/hotel/maniwa-jp.html | /ja-jp/yubara-onsen-hakkei/hotel/maniwa-jp.html | 200 | 正常（スラッグ完全一致） |

## 是正・残作業

- **是正が必要なリンク: なし**（宿の取り違え・リンク切れ・誤着地は 0件のため、再発行・差し替えは実施していない）。
- **任意の改善（要ブラウザ作業として切り分け）**: 発行先が旧スラッグのままの2件（hotel hisoca ikebukuro／森のスパリゾート 北海道ホテル）は、Agoda 側転送で同一施設に正しく着地しており実害はない。次回 A8 管理画面に入る機会があれば、正規スラッグ（hisoca／hokkaido-hotel）で再発行するとリダイレクトが1回短くなる。優先度は低い。
- **今後の発行運用**: 第4波以降の新規発行では、リンク挿入と同時に本記録と同形式の CTA 案内文を入れること（発行用テンプレート／挿入スクリプトへの組み込みは未実施。次回発行便で対応）。
- **監査対象外**: 施設ページ全265件のうち agoda リンク未設置は222件（プレースホルダ／公式サイトCTA）。リンク完備率は施設ページ基準で 43/265。これらの発行は A8 リンク第4波の担当範囲で、本監査では扱っていない。
- **振り返り**: うまくいった点 = 発行記録3波とサイト内実リンクが 43件で完全一致し、着地も全件実追跡できた。詰まった点 = Agoda は curl へ JS シェルを返すため、スラッグ変更2件の同一性確認に取得テキストの読み取りが別途必要だった。次回変えること = 発行時に着地先スラッグを記録へ残す運用にすると、次回監査は転送有無まで自動判定できる。
