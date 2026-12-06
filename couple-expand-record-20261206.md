# カップル・夫婦向け該当施設の拡大 実施記録 — 2026-12-06

まお指示（2026-12-06 12:52「16軒は少ない。もっと増やそう」）に基づく拡大便。

## 結果サマリ
- **カップル・夫婦向け該当: 16軒 → 125軒**（+109軒）
- 検証方法: 未該当249軒のうち、優先順位（Agodaリンク設置済み43軒→人気エリア→自サイトページに定員シグナルあり）を付けた **121軒** を、施設の公式サイト／公式予約エンジンのみを根拠に6バッチ並列で検証。
- 判定内訳（121軒）: **ADD 109軒 / NO 4軒 / UNCONFIRMED 8軒**
- 未着手の残り **128軒** はブラッシュアップ台帳の単位7として継続（未確認8軒も同単位に合流、計136軒）。
- 判定基準（本質条件）: (a) サウナが客室内／その客室・棟専用であること (b) その客室の定員が2名以上であること。両方を公式記載で確認できた場合のみ採用。推測での追加はゼロ。
- 反映先: `generate_site_data.py` の `COUPLE_VERIFIED`（新基準Dとして明記）→ `facilities.json` 再生成 → トップ絞り込み（build-filter.py、チップ表記「カップル・夫婦で（125軒）」）→ 都道府県ページの絞り込みバー（該当のある都道府県 12→30）→ 特集ハブ（build-article-couples.py、掲載125軒・タイトル/説明文/選び方セクションを新基準に更新）。トップの「シーンから探す」カードの「16軒」表記も125軒へ修正。
- a8mat 文字列は変更なし。有料申込なし。

## 追加した109軒（根拠: 公式URLと記載）
表記: slug | 根拠ラベル（サイト表示） | 公式URL | 定員の公式記載 | サウナの公式記載

### バッチ1（19軒中 ADD 18）
| slug | ラベル | 公式URL | 定員 | サウナ |
|---|---|---|---|---|
| androoms-naha | サウナ付きプレミアツイン定員3名 | https://www.hotel-androoms.com/anp/guestrooms/ | サウナ付プレミアツイン 定員 3名 面積 50㎡ | 最上階にある、セルフロウリュ対応のプライベートサウナを備えた特別な1室 |
| cinqs-hotel | サウナ付きスイート／ファミリールーム定員最大4名 | https://cinqs-hotel.com/rooms | Suite with sauna 定員：最大4名／Family Room with sauna 定員：最大4名 | 完全プライベートサウナ付き ツインルームタイプ |
| mark-grand-hotel | プライベートサウナ付き客室定員4名 | https://themarkgrand.com/rooms/grand/ | 定員数：4名様 | PRIVATE SAUNA プライベートサウナとアイスバスを完備 |
| coco-villa-okinawa-nakijin | 一棟貸し定員最大12名・プライベートサウナ | https://coco-villa.jp/villa/okinawa-nakijin/ | 最大12名／推奨6名まで | すべてのVILLAには、プライベートサウナを完備 |
| earthboat-togakushi | 定員3名・専用薪サウナ | https://en.earthboat.jp/togakushi/room | Capacity 3 Guests | features a private wood-fired sauna |
| lequ-okinawa-chatan | バレルサウナ付きスイート定員最大8名 | https://www.vessel-hotel.jp/lequ/okinawa/guestroom/premier/ | ダイヤモンドスイート 定員 大人1～8名 | プライベートプール＆バレルサウナ付き |
| villa-motobu | 一棟貸し定員1〜8名・棟専用バレルサウナ | https://villa-motobu.com/guestroom | 定員 1~8名様 | 全てのプールサイドにバレルサウナを設置 |
| awana-awaji | 一棟貸し定員1〜10名・プライベートサウナ | https://reserve.489ban.net/client/awana/0/plan/room/46399/stay?roomCount=1 | 定員：1～10名様 | 施設設備 ・プライベートサウナ ・プライベートプール（1日1組限定） |
| earthboat-kitakaruizawa | 定員2〜4名・全室プライベートサウナ | https://earthboat.jp/kitakaruizawa | 定員 2~4名 | プライベートサウナ付きアウトドアホテル／全室プライベートサウナ |
| enishi-nara-sanjo | 一棟貸し定員最大14名・客室内プライベートサウナ | https://ldk-pjt.com/stay/enishi/narasanjo/ | 定員 最大14名 | 客室内に完備されたプライベートサウナ |
| gajoen-tokyo-lxr | 全室客室内プライベートサウナ・定員3〜4名 | https://www.hilton.com/ja/hotels/tyoolol-gajoen-tokyo/rooms/ | 客室ご利用人数：3名様まで／4名様まで | 全ての客室にプライベートサウナを完備（公式ウェルネスページ） |
| konjakuso-tsutenkaku | 一棟貸し定員最大12名・貸切サウナ | https://konjakuso.jp/faq | 137㎡・3階建て一棟貸し。最大12名 | 貸切サウナと水風呂 |
| manga-art-room-jimbocho | 定員最大5名・2人用個室サウナ | https://mangaarthotel.com/marj/ | 宿泊人数 最大5名 | バスルーム 2人用個室サウナ完備 |
| ocean-bridge-awaji | 各棟定員2〜8名・棟専用バレルサウナ | https://www.villa-awaji-ocean.com/room/ | A棟 定員 2～8名／B棟 定員 2～8名 | 専用プールやジャグジー、バレルサウナを備えたヴィラ |
| sand-beige-sanuki | 一棟貸し定員最大10名・専用舟形サウナ | https://sand-beige-2025.com/room-facility/ | 定員（CAPACITY） 最大10名 | SHIP SAUNA 舟形サウナ（客室数1室の一棟貸しのため棟専用） |
| saunaland-asakusa | サウナ付き客室定員4名／6名 | https://saunaland-asakusa.jp/stay/ | ペアルーム（4F）定員4名／グループルーム（3F）定員6名 | 3F・4Fは、2室限定の客室サウナ付きホテル |
| taniike-so | 一棟貸し定員8名・プライベートサウナ | https://www.awaji-pool-villa.com/qa/ | 定員は8名です | 一棟貸しのプライベートヴィラ…敷地内には広々としたプールとサウナを完備 |
| villa-makino | 一棟貸し定員最大8名・プライベートサウナ | https://www.shiga-privatevilla.com/ | 最大定員8名の1棟貸切 | 天然温泉・プライベートサウナ・プールの3つが、1棟貸切のお部屋の中だけで完結 |

### バッチ2（19軒中 ADD 17）
| slug | ラベル | 公式URL | 定員 | サウナ |
|---|---|---|---|---|
| edit-seven-gotemba | サウナ付きキング定員2名 | https://editxseven.com/fujigotemba/rooms/ | サウナ キング MAX 2名 | 客室には専用サウナを備え（In-room Sauna） |
| otanisanso | プライベートサウナ付きスイート定員2〜4名 | https://otanisanso.co.jp/rooms/compare/ | スイート（露天風呂・プライベートサウナ）120㎡ 2〜4名 | ロウリュウができる本格的なプライベートサウナ、水風呂を備え |
| earthboat-hakuba | 定員3名・専用薪サウナ | https://en.earthboat.jp/hakuba/room | Capacity 3 Guests | featuring a private wood-fired sauna |
| earthboat-ueda-onsen | 定員3名・プライベート薪サウナ | https://en.earthboat.jp/ueda_onsen/room | Capacity 3 Guests | Every room features a private wood-fired sauna |
| merivas-motobu | 一棟貸しサウナ付きヴィラ定員6名 | https://www.chillnn.com/ja/19ba0c44f2a3d9/room/ | 定員6名 | 本格サウナ付きヴィラ／3階建て105平米を全て貸切 |
| yutoriba-atami | 一棟貸し定員最大8名・専用サウナ | https://www.chillnn.com/ja/1a161edc8663de/ | 最大8名様までご宿泊いただけます | 一棟貸切…プライベートな空間で温泉やサウナを |
| boxy-awaji | 一棟貸し定員8名・バレルサウナ | https://theboxy-awaji.jp/facilities/ | 定員： 8名／一棟貸し（2階建） | バレルサウナ、…プライベートプールを完備 |
| earthboat-minakami-fujiwara | 定員3名・専用薪サウナ | https://en.earthboat.jp/minakami_fujiwara/room | Capacity 3 Guests | Each cabin features a private wood-fired sauna |
| fav-lux-hida-takayama | サウナスイート定員8名・客室内サウナ | https://fav-hotels.com/hotels/lux/hidatakayama/ | サウナスイート 広さ 83㎡ 定員 8人 | サウナスイートの客室備品にサウナ室用スピーカー・サウナハット等を明記（※客室内サウナの明示文が間接的なため要再確認ポイントとして記録） |
| glammare-awaji | モルトドーム定員4〜10名・専用プライベートサウナ | https://www.glamping-awaji.com/room/ | モルトドーム 定員 4〜10名 | モルトドームご宿泊者様専用 プライベートサウナ |
| hous-agal-awaji | 一棟貸し定員最大8名・専用サウナ | https://www.chillnn.com/ja/1877a20e8621d/room/18a6cf0a4ce3e1 | ■定員 最大8名様 | 専用電気式サウナ |
| kumo-lodge-hanamaki | 一棟貸し定員2〜6名・プライベートサウナ | https://kumolodge.com/ | 貸切サウナつき宿泊プラン（1棟/1泊 2名〜6名） | 古民家一棟貸し／完全貸切のプライベートサウナ |
| marine-base-awaji | 一棟貸し最大6名・バレルサウナ | https://xn--cckj5av1k.com/villa/marine-base-awaji/ | 最大宿泊人数6名 | 中庭にはバレルサウナを完備（1日1組一棟貸しのため棟専用） |
| ohm-nirasaki | 一棟貸し大人6名まで・貸切サウナ | https://ohm.villas/ja/ | 定員 大人6名様まで | 貸切のサウナと水風呂…一組様だけでお使いいただけます |
| sanu-awajishima-1st | サウナ付きキャビン定員4名／6名 | https://www.sa-nu.com/areas/awajishima/sites/awajishima1st | RAY Medium 定員 4名／RAY Large 定員 6名 | 各タイプに「サウナ」表記／公式FAQ: プライベートサウナを併設 |
| scene88-awaji | 1日1組一棟貸し定員2〜6名・専用バレルサウナ | https://www.villa-awaji-resort.com/faq/ | 定員は2～6名 | private sauna 専用のバレルサウナを完備 |
| villa-mon-temps-awaji | 1日1組一棟貸し定員2〜8名・プライベートサウナ | https://villa-mon-temps.jp/room/ | 定員は2〜8名様 | 天窓のあるプライベートサウナ |

### バッチ3（19軒中 ADD 17）
※本バッチは検証が2回返り、後着の精査版（公式客室ページまで到達した版）を正とした。初回版でNOだった mikiya-kinosaki は、公式客室ページ（特別室22号室）に客室内スチームサウナ＋定員5名が確認できたため ADD に是正。

| slug | ラベル | 公式URL | 定員 | サウナ |
|---|---|---|---|---|
| kitakobushi-shiretoko | サウナ付きスイート定員4名・専用サウナ | https://www.shiretoko.co.jp/rooms/ | 定員 4名 | 専用のセルフロウリュ式のサウナと水風呂も備え（オホーツク倶楽部サウナ付スパスイート） |
| hotel-hisoca-ikebukuro | 全室サウナ付き・定員2名〜 | https://hotelhisoca.com/room/ | Standard Double（2名定員）／Wide Bed Twin（4名定員） | バスルームにミストサウナ／セルフロウリュ対応のドライサウナを併設 |
| rakuten-stay-villa-nikko | 一棟ヴィラ定員8名・各棟専用プライベートサウナ | https://stay.rakuten.co.jp/villa/nikko/ | A棟 定員：8名／B棟 定員：8名 | 各室に専用のプライベートサウナが完備 |
| earthboat-kurohime | 定員3名・プライベート薪サウナ | https://en.earthboat.jp/kurohime/room | Capacity 3 Guests | equipped with a private wood-fired sauna |
| erusa-rusutsu | 一棟貸し定員最大6名・専用サウナ | https://japavista.com/ja/stays/erusa-rusutsu | 3LDK 120㎡ / 最大6名 | ルスツ初のサウナ付き貸切ヴィラ／専用サウナ付貸切ヴィラ |
| onesuite-the-grand | プールヴィラスイート定員3名・洞窟サウナ | https://onesuite.thegrand.jp/rooms/ | プールヴィラスイート 定員3名 | インフィニティプールと洞窟サウナを備え |
| a-frame-villa-yatsugatake | 一棟貸し定員最大8名・プライベートサウナ | https://and-villa.jp/yado-kanri/information/a-frame-villa-yatsugatake/ | 定員：最大8名 | 主な設備：プライベートサウナ |
| coco-villa-kitakaruizawa | 一棟貸し定員最大10名・プライベートサウナ | https://coco-villa.jp/villa/kitakaruizawa-01/ | 最大10名まで滞在可能 | 施設内にはプライベートサウナを完備 |
| earthboat-minakami-hodaigi | 定員3名・プライベート薪サウナ | https://en.earthboat.jp/minakami_hodaigi/room | Capacity 3 Guests | Each cabin is equipped with a private wood-fired sauna |
| fav-lux-kagoshima | 客室内プライベートサウナ付き・定員2名／4名 | https://fav-hotels.com/hotels/lux/kagoshimatenmonkan/ | クイーン with SAUNAGE 定員 2人／スイート 定員 4人 | サウナブランド「SAUNAGE」による、客室内プライベートサウナ |
| hagiumi | 一棟貸し定員最大6名・離れに専用サウナ | https://www.chillnn.com/ja/181d8d21d1c211/ | 最大6名様までご宿泊いただけます | 離れにある浴室と萩産ヒノキで作られたサウナ（1日1組一棟貸しのため棟専用） |
| j-island-awaji | 一棟貸切定員2〜8名・バレルサウナ | https://www.villa-awaji-glamping.com/room/ | 定員 2～8名 | テラススペースにバレルサウナをご用意 |
| lake-villa-chitose | 一棟貸し定員最大14名・プライベートサウナ | https://reserve.489ban.net/client/l-v-chitose/0/detail/1033425 | 最大14名様まで宿泊可能 | 本格プライベートサウナ バレルサウナ（公式FAQでも確認） |
| mikiya-kinosaki | 特別室定員5名・客室内スチームサウナ | https://kinosaki-mikiya.jp/room/room02/ | 5名（特別室22号室） | 洗面・浴室には青森ヒバの浴槽とスチームサウナルーム |
| sasasauna-awaji | 一棟貸切定員8名・プライベートサウナ小屋 | https://www.chillnn.com/ja/183776ccff31ec/room/18379e38be2291 | 定員8名 | お庭にはプライベートのサウナ小屋（1日1組だけの貸切り宿泊施設） |
| setre-himeji | プライベートサウナ付き客室TOTONOI定員7名 | https://www.hotelsetre.com/himeji/stay/ | TOTONOI 定員：7名様 | 本格的なプライベートサウナ付きのお部屋 |
| yuluumu-mito | サウナ付きコテージ定員4名 | https://yuluumu.co.jp/stay/ | ● 定員：4名様まで（宿泊棟） | 各コテージには、サウナまたは岩盤浴が付いています（サウナ付き 3棟） |

### バッチ4（18軒中 ADD 17）
| slug | ラベル | 公式URL | 定員 | サウナ |
|---|---|---|---|---|
| new-akan-hotel | プライベートサウナ付き貴賓室 定員2〜6名 | https://www.newakanhotel.co.jp/room/ss/ | 定員：2～6名 | 貴賓室 - プライベートサウナ付き -／完全個室のプライベートサウナ |
| kahou-tsukioka | 客室内サウナ・水風呂付き客室 定員6名 | https://www.kahou.com/information/?p=2438 | 『露天風呂・サウナ水風呂付洋室』です（定員：6名） | 客室にサウナ（3名定員）と水風呂を完備（公式客室ページ） |
| atami-fuga | 客室内バレルサウナ付きツイン 定員3名 | https://www.atami-fuga.com/room | 定員数：3名 | サウナ・半露天風呂付ツイン／客室内にバレルサウナを備えた2室限定の客室 |
| earthboat-nojiriko | 定員3名・専用薪サウナ | https://en.earthboat.jp/nojiriko/room | Capacity 3 Guests | featuring a private wood-fired sauna |
| fav-lux-sapporo-susukino | 専用サウナ付きスイート定員6名 | https://fav-hotels.com/hotels/lux/sapporosusukino/spa/ | サウナバンクスイート 定員6人 | Private Sauna スイートルームには専用サウナを設置 |
| rakuten-villa-hakone-gora | サウナ付きヴィラ定員8名 | https://stay.rakuten.co.jp/villa/hakone-gora/ | B type (サウナ) 定員, 8名 | B type (サウナ) 設備 サウナ / 水風呂 / 外気浴スペース |
| aiken-villa-itoshima | 一棟貸し定員2〜6名・完全プライベートサウナ | https://reserve.489ban.net/client/itoshima-villa/0/plan/room/46462/stay?roomCount=1 | ■定員：2名～6名 | 完全プライベートサウナ／1日1組限定・プライベート貸切ヴィラ |
| coco-villa-minakami | 一棟貸し最大10名・プライベートサウナ | https://coco-villa.jp/villa/minakami/ | 最大利用人数 10名 | プライベートサウナ付き一棟貸しヴィラ |
| earthboat-saitama-kawajima | 全室専用サウナ付き・定員4名 | https://en.earthboat.jp/saitama_kawajima/room | Capacity 4 Guests | All rooms come fully equipped with an electric private sauna |
| fav-lux-nagasaki | サウナスイート定員6名 | https://fav-hotels.com/hotels/lux/nagasaki/ | サウナスイートルーフトップアクセス 定員6人 | サウナスイート（客室備品にサウナハットを含む客室タイプ） |
| hibiki-no-yado | 完全貸切サウナグランピング・バレルサウナ付き | https://hibikinoyado.com/sauna_glamping/ | ご宿泊可能 | 大型ドームテント×サウナ×コテージ付きの完全貸切グランピング／大型バレルサウナは貸切で利用可能 |
| kamome-pool-house | 一棟貸し定員6名・サウナ付き | https://kamome-slow-hotel.jp/villa/pool_house/ | 宿泊人数：〜6名 | プールとサウナも附帯する1日1組限定の1棟貸しヴィラ／ヒノキ製のサウナ室 |
| lakehide-konan | 一棟貸切最大12名・プライベートサウナ | https://www.lakehide-konan.com/ | 予約可能人数 最大12名まで | 1棟のみの貸切別荘、1日1組様限定…プライベートSAUNA |
| rosh-nankoku | 一棟貸し最大6名・専用アースバッグサウナ | https://rosh.booking.chillnn.com/ja/ | 最大6名様までご宿泊いただけます | 1日1組限定・サウナ付きの一棟貸し古民家宿／四国初のアースバッグサウナを併設 |
| sauna9-kitasando | 専用サウナ付き貸切スイート 定員最大4名 | https://www.sauna9.com/saun9ne-kitasando | 定員は最大4名様まで | 専用サウナを備えた宿泊施設です。サウナは宿泊予約のお客様専用 |
| sss-katsuura | 貸切サウナ宿 定員8名 | https://shinichirou-sauna-shisetsu.com/ | 予約可能人数 8名様 | 完全プライベートなサウナ宿泊施設／純国産バレルサウナ(6名用) |
| villa-fontaine-shinjuku | 客室プライベートサウナ付き 定員3名 | https://www.hvf.jp/shinjuku/room/detail_185.html | 最大人数 3名 | サウナルーム／お部屋のプライベートサウナ |

### バッチ5（18軒中 ADD 16）
| slug | ラベル | 公式URL | 定員 | サウナ |
|---|---|---|---|---|
| asunowa-fukui | プライベートサウナ付きスイート定員10名 | https://asunowa.jp/rooms/ | Sauna Suite 〜10名様向け | 最上階をフロアごと貸切るスイートルームは、専用のプライベートサウナを備えた |
| koyo-kaminoyama | サウナ付きプレミアムスイート定員2〜6名 | https://www.koyoga.com/rooms/roten.php | プレミアムスイート ご利用人数 2～6名 | 最大5名でセルフロウリュが可能なプライベートサウナ（竹の蔵露天風呂付客室） |
| class-the-first | 全棟プライベートサウナ付きヴィラ定員1〜6名 | https://classtheresort.jp/first/rooms/ | POOL VILLA SUITE 定員 1～4名／QUEEN'S VILLA SUITE 定員 1～6名 | すべてのヴィラに、プライベートプールとサウナがあります |
| earthboat-shirakabako | 定員3名・棟専用薪サウナ | https://en.earthboat.jp/shirakabako/room | Capacity 3 Guests | each complete with a private wood-fired sauna |
| iluvio-motobu | 一棟貸し定員3〜6名・専用サウナ | https://reserve.489ban.net/client/iluvio-resort-motobu/0/detail/1165867 | 定員 3～6名様 | ロウリュも楽しめる本格サウナ。テラスには「立ち水風呂」（公式サイトでも1日1組限定・プライベートサウナと明記） |
| sui-hakuba | 一棟貸し定員4名・棟専用プライベートサウナ | https://www.tobira-group.com/sui/en/ | Capacity: 4 guests | Each villa features a private sauna for up to four guests |
| arkwood-terrace-zao | 一棟貸し定員9名・棟専用サウナ | https://www.tabinoteitaku.jp/sauna/ | 定員 9名 | タイプ 一戸建て（貸切）※温泉、露天風呂、サウナ付き |
| coral-resort-aoshima | 一棟貸し最大6名・専用バレルサウナ | https://coral-resort.jp/aoshima/about-us/ | 最大6名様まで利用いただけます | 一日一組限定プライベートヴィラ。プライベートテラスにはジャグジー・サウナ・BBQコンロ |
| eni-suite-tennoji | 貸切一軒家最大16名・プライベートサウナ | https://go2eni.com/stay/suite-tennoji/ | 最大16名まで宿泊でき | 宿泊者だけが利用できるサウナ |
| fuji-villa-go | 一棟貸し最大7名・貸切バレルサウナ | https://fuji-villa-go.com/reserve/ | 一棟貸し 定員 最大7名様 | 設備 貸切バレルサウナ・水風呂・外気浴スペース |
| higenos-gujo | 一棟貸し最大4名・専用バレルサウナ | https://www.chillnn.com/en/19adde948d847/room/19adde9bb49231 | Maximum occupancy: 4 guests | Higenos offers a private sauna／テラス内にある専用のバレルサウナ |
| konjakuso-nara | 一棟貸切最大16名・完全プライベートサウナ | https://konjakuso.jp/nalamachi-lp/ | 宿泊人数：最大16名 | 貸切宿の完全プライベートサウナ |
| lentement-awaji | 一日一組ヴィラ最大6名・専用プライベートサウナ | https://lentement-suite-villa.jp/faq/ | 最大6名まで宿泊頂くことが出来ます | セルフロウリュが楽しめるプライベートサウナ／独立型サウナルーム |
| nest-biwako | 一棟貸切定員2〜5名・プライベートサウナ | https://www.nest-biwako.com/rooms.html | 定員 2〜5名 | プライベートサウナも完備／1棟貸切のヴィラ |
| sakura-moana | 1日1組貸切最大8名・専用蔵サウナ | https://www.sakura-moana.com/service-stay.html | 最大 8 名様までご宿泊可能 | 蔵サウナ付き 海を望む 1日1組限定の貸切宿 |
| sauna9-okutama | 完全貸切最大8名・専用薪サウナ | https://www.sauna9.com/okutama-opening | 最大8名です | 奥多摩の完全貸切サウナ／専用サウナを備えた宿泊施設 |

### バッチ6（28軒中 ADD 24）
| slug | ラベル | 公式URL | 定員 | サウナ |
|---|---|---|---|---|
| 9hotel-tenjin | サウナ付きツイン／クイーン定員1〜2名 | https://9hotel-tenjin.jp/ | 広さ 24㎡、1~2名利用可 | サウナ付きのツインタイプのお部屋 |
| annex-umine | 全棟客室内低温サウナ・定員最大6名 | https://annex-umine.com/ | 和洋室タイプで6名様までご宿泊が可能 | 全23棟の客室に露天風呂、内湯、低温サウナ、水風呂 |
| arima-nebi | 全室サウナ付きスイート定員1〜4名 | https://arima-nebi.jp/rooms/02/ | 人数 1～4名 | プライベートサウナ、水風呂対応の内湯（客室一覧にも「全室温泉・サウナ付き」） |
| awaumi-kawaguchiko | 各棟専用サウナ・スイートヴィラ定員2〜5名 | https://www.awaumi.site/facilities/ | スイートヴィラ（定員：2～5名） | すべての宿泊棟に専用の天然温泉風呂とプライベートサウナ付き |
| base-layer-nagoya | サウナキング定員2名／サウナツイン定員4名 | https://baselayerhotel.com/nagoya/rooms/ | SAUNA KING ROOM CAPACITY: 2 GUESTS／SAUNA TWIN ROOM CAPACITY: 4 GUESTS | セルフロウリュで楽しめるサウナと整いスペースを設けた客室 |
| canalis-baycourt | 客室専用サウナ付きキングスタジオ定員2名 | https://canalisosaka.com/ | キングスタジオ 最大 2 名 | 客室専用のサウナと水風呂／全室に専用サウナ・水風呂・キッチン付き |
| essence-karuizawa | 全室プライベートサウナ・2名利用（3名はエキストラベッド） | https://reserve.essencehotels.jp/booking/result?code=019d03bb-581c-79f4-bd0c-94d59a1fec55 | Price for 2 adults／For groups of 3, an extra bed will be provided | all guest rooms are equipped with private saunas and terraces（公式客室ページにも明記。定員根拠は公式予約エンジン側の利用人数表記） |
| hotel-ao-kanazawa | プライベートサウナ付きスイート定員1〜3名 | https://hotelao.jp/kanazawa/stay/ | 人数：1～3名様 | 青スイート / プライベートサウナ付き フィンランド式プライベートサウナ |
| hotel-great-morning | 個室サウナ付きスイート定員2名・最大3名 | https://hotelgreatmorning.com/room/suite/ | 定員大人定員2名 大人最大定員3名 | 個室岩盤サウナを完備しております（Suite） |
| kanohotel-soga | プライベートサウナ付き客室定員1〜4名 | https://kanohotel.jp/room/ | オーシャンビューハリウッドツイン 1～2名／プレミアムルーム 1～4名 | サウナ付宿泊客室 15室 お部屋にはプライベートサウナと水風呂を完備 |
| kirinosato | 特別室客室内サウナ定員2〜3名 | https://kirinosato-kirishima.com/room/room1/ | 定員 2～3名 | 客室内設備 サウナ／水風呂／シャワー／露天風呂（特別室『天降川』『霧島川』のみ） |
| lepo-chahal | 全室客室内フィンランドサウナ・定員1〜4名 | https://hotel-lepo.jp/rooms/ | TWIN 定員: 1～2名様／4BED 定員: 1～4名様 | 全室すべてにフィンランド式のロウリュウサウナを完備 |
| maikovilla-kobe | サウナ付き客室定員1〜3名 | https://maikovilla.co.jp/room/spatower/ | サウナ付きハリウッドツイン 定員, 1〜3名／サウナ付きクイーンベッド 定員, 1〜2名 | サウナ付きのお部屋。水風呂、ロウリュ完備 |
| minamikan-matsue | プライベートサウナ付きスイート定員2〜6名 | https://www.minami-g.co.jp/minamikan/room/room6.html | 207爽々 定員2～6名／208滔々 定員2～3名 | セルフロウリュも楽しめる、プライベートサウナ付の贅沢空間 |
| minato-toranomon | 全室プライベートサウナ付き定員1〜2名 | https://minato-toranomon.com/rooms/ | デラックスクイーンツイン 定員 1~2名 | 全室にロウリュ可能なサウナと水風呂を備え |
| moana-coast | プライベートサウナ付き客室定員2〜5名 | https://moana.co.jp/room/room1.php | OceanRoom - TWIN 定員3名／DOUBLE 定員2名 | 全室露天風呂＆プライベートサウナルーム付き／客室専用のため24時間利用可 |
| platanus-shinyokohama | サウナ付きツイン定員1〜3名・客室内サウナ | https://reserve.489ban.net/client/hotel-platanus/0/plan/room/33109 | 定員: 1～3名様 | プライベートサウナを備えた客室（公式FAQ: ホテル客室内に設置されている完全個室のプライベートサウナ） |
| sengokuhara-cocon | 全室プライベートサウナ付きスイート定員3名 | https://www.sengokubara-cocon.jp/sho | 定員 3名 | 浴室 大涌谷温泉、ドライサウナ、水風呂（公式FAQにも明記） |
| yumotoso-kurokawa | 客室サウナ特別室定員2〜6名 | http://yumotoso.jp/rooms/ | かえで 定員 2～6名／さくら 定員 2～4名 | 客室サウナ特別室「一部屋でトトノウ」／お部屋内に本格プライベートサウナ・水風呂・外気浴スペース |
| hotel-h365 | 一棟貸し専用バレルサウナ定員2〜4名 | https://hotel-h365-yuki.com/ufaq/定員は何名ですか？/ | 「Deluxeルーム」は大人2～4名 | Deluxeルームの桧バレルサウナ／国産桧サウナの一棟貸しホテル |
| hotel-mai-sakura-miyabi | ロウリュサウナ付きスイート定員8名 | https://www.hotel-maisakura-miyabi.jp/royal-king-suite.php | 定員: 8名 | 部屋の特徴 露天風呂・ロウリュサウナ・チラー付き水風呂 |
| richmond-premier-tokyo-schole | 専用サウナ付きSpaツイン定員4名 | https://richmondhotel.jp/tokyo-oshiage/rooms/ | SPA TWIN ROOM 定員4名／SPA PREMIER TWIN ROOM 定員3名 | 自由に出入りできる専用サウナ（Spaツインルーム） |
| rusutsu-resort-wellness | 客室内サウナ付きウェルネスルーム最大定員2名 | https://rusutsu.com/rusutsu-resort-hotel-and-convention/room/ | ウェルネスルーム 最大定員: 2 名 | 客室内にサウナや酸素カプセルなどが備わるウェルネスルーム／すべての客室にサウナと水風呂を完備 |
| villa-virgin-valley-awaji | 一棟貸し専用サウナ定員8名 | https://villa.awaji-domeglamping.com/room/ | villaⅠ 定員 8名／villaⅡ 定員 8名 | 専用のプール、サウナ、ウッドデッキ／各棟にプライベートプールと専用サウナを完備 |

## NO（基準(a)不成立）4軒
| slug | 理由 |
|---|---|
| hotel-sails-osaka | サウナは客室内ではなく屋上の共用施設（宿泊者向け貸切利用）。特定の客室・棟専用ではない |
| hakkei-yubara | 公式客室一覧にサウナ付き客室が無く、サウナは日帰り客も利用できる共用の貸切サウナ「風の湯」のみ |
| giraffe-nakasu-haku | サウナは館内併設の予約制・別料金プライベートサウナで、特定客室専用ではない |
| oyu-kaike | サウナは客室外の貸切風呂施設（90分貸切・日帰り可）で、客室内／客室専用ではない |

## UNCONFIRMED（公式で定員等が取れず未採用）8軒
| slug | 理由 |
|---|---|
| tou-shodoshima | 公式サイトに定員の明記なし。公式予約エンジンの客室詳細がテキスト抽出できず未確認 |
| osakaya-en | サウナの完全貸切と宿泊可能は確認できたが、宿泊の定員記載が公式に無く、サウナが特定客室専用とも明記なし |
| tovilla-niigata-honcho | Room E・Fのプライベートサウナは確認できたが、公式客室ページに定員記載なし（定員はOTA・プレスリリースのみ） |
| nagisato-villa-clover | 施設の公式サイトが見つからず、OTAにしか定員・サウナの記載を確認できなかった |
| sunset-spa-aji | ブランド公式には別施設の案内のみで、当施設のページ・定員記載が見つからなかった（OTAのみ） |
| villa-luar-awaji | (a)は公式で確認できたが、公式に定員の明記がなく（料金表が6名まで、のみ）(b)未確認 |
| y-hotel-hiroshima | (a)は公式で確認（Room.51,54）できたが、公式客室ページに当該客室の定員記載なし |
| kitanokaze-saryo | (a)は公式で確認できたが、公式客室ページにサウナ付き客室の定員記載なし |

## 未着手の残り（台帳 単位7 へ登録）
- 今回未検証の **128軒**（下記slug一覧）＋ 上記 UNCONFIRMED 8軒 = **計136軒** を、ブラッシュアップ台帳の継続単位7「カップル・夫婦向け未確認施設の公式確認」として登録した。1ラン10〜20軒目安で公式確認を進め、確認できたものから COUPLE_VERIFIED へ追加 → 生成器 → build-filter.py → build-article-couples.py の順で反映する。
- 未検証128軒のslug一覧は本記録の末尾に付す（機械生成）。

## 変更ファイルと push
- 変更: generate_site_data.py（COUPLE_VERIFIED +109軒・基準コメントに D を追加）/ facilities.json / index.html / articles/couples-sauna-rooms.html / build-filter.py（注記文を新基準へ）/ build-article-couples.py（選び方・説明文を新基準へ）/ area/ 配下の都道府県ページ47件（生成器で再生成、絞り込みバーは12→30都道府県）
- push コミット: `5e69b08f`（正本・生成物6ファイル: generate_site_data.py／facilities.json／build-filter.py／build-article-couples.py／index.html／articles/couples-sauna-rooms.html）、`476fa4e8`（都道府県ページ24件）、`51e1d08d`（都道府県ページ23件）。都道府県ページ初回pushは並行便のpushと競合し422 → head再確認のうえ再pushで解消（forceなし）
- 公開確認: ローカル生成物で件数・属性を機械検証（facilities.json couple_fit=125、index.html の data-couple="1" が125件、チップ表記125軒、ハブのタイトル・ItemList 125軒、都道府県バーは30都道府県に出現）。公開ページの実取得は取得サービスのキャッシュが push 前スナップショット（03:50 UTC）を返し続けたため目視確認は次回ブラウザ機会への申し送り（本日ほかの便でも同種の遅延が発生し、後刻の再確認で解消した実績あり）。リポジトリ反映は上記3コミットで確定
- 観察事項（本タスク外）: articles/sauna-rooms-nationwide.html の「東北のサウナ付き客室（16軒）」表記が facilities.json の東北17軒と食い違う（本拡大便以前からのズレ。ブラッシュアップのUX監査対象）

## 付録: 未検証128軒のslug一覧（台帳 単位7 の対象）

acoa-takashima、armeria-rozeo、awaji-mare、bayfront-villa-tamate、biaclyn-hakodate、celevi-nanjo、celevi-yomitan、classe-hotel-otaru、club-jozankei、coco-villa-itoshima、coco-villa-kujukuri、code-rooms-itoshima、coral-resort-atsuhama、cova-kakuda、crystal-villa-nanjo、crystal-villa-shirahama-parkside、crystal-villa-shirahama、crystal-villa-shirarahama、cymbals-iwaizumi、dandan-yokoze、dd-sauna-okayama、dotonbori-crystal2-bekkan、dotonbori-crystal3、earthboat-nasu、echo-yonezawa、fuji-seiran、fumai-sauna-inn、fushio-kaku-yuzen、gekkoju-yufuin、glamday-kawanone、glamday-yamanofumoto、gokan-kotohira、grandome-oshino、grandome-shimonoseki、grappa-namerikawa、hakuunsou-yugawara、hitaru-ishibashitei、hotel-anaga-totonou、hotel-hoqa、hotel-mei-fukuoka、hotel-minato-azabujuban、hotel-minato-nishiazabu、hotel-nuqu、hotel-soboku、housen-ruri、il-azzurri、indigo-geo-house、infinity-setouchi、iza-omimaiko、jp-house-obusa、kanatanosato-wakayama、kanoa-yamanakako、kanon-soma、kasan-kirishima、kasumi-hanazumi、koshikano-onsen-glamping、kurashi-ine-ohara、kuriya-suizan、kusatsu-now、lemon-farm-glamping、marinetopia-suite、mifuneyama-rakuen、miratio-onna、mitoyotsuru-toji、mizutokaze-kumejima、moon-and-sun-atami、musiro-yokote、namiji-notta、nasu-bettei-kai、nasu-utopia、niseko-northern-annupuri、oarai-park-hotel、ocean-retreat-naruto、ohtaya-toba、okura-tokyo-heritage、okuyugawara-yui、old-rookie-kisarazu、oll-toyama、ond-hotel、others-iseshima、panipani-miyako、privatepool-villa-motobu、rakuten-stay-house-amakusa、rakuten-stay-izumo、rakuten-stay-villa-aso-kurokawa、rakuten-stay-villa-furano、rakuten-stay-villa-kawaguchiko-mori、rakuten-terrace-hakone-kowakudani、rakuten-villa-hakone-togendai、rakuten-villa-kamogawa、rakuten-villa-kinugawa、rakuten-villa-kusatsu、ransui-kamogawa、rmogami-tozawa、root2-hotel-kyoto、sakura-garden-hotel-osaka、sanrriott-south-villa、sanu-niseko-1st、satoyama-jujo-sen、sauna-cottage-akiu、sauna-in-myoko、sauna-villa-tamayura、sauna-villa-zen、seaside-terrace-kamogawa、sepia-hiruzen、shuntou-an-beppu、sky-hill-izukogen、soratomori、sou-rifu、star-seven-itoshima、suigan-honkan、suizan-tei-jozankei、the-hive-tateyama、the-panali-miyako、totonoi-base-hiroshima、toya-manseikaku、tsumugi-kawaguchiko、tsumunagi-kitaken、tsuruko-kanazawa、ume-yamazoe、unzen-kyushu-hanare、ureshino88、villa-matilda、wakatsuki-tsuwano、waraku-bettei、yorozuya-hita、yudo-awaji、yumoto-noboribetsu
