#!/usr/bin/env python3
"""サウなお宿 掲載データ正本の生成スクリプト (v7, 2026-12-06)

役割:
  1. hotel/*.html と area/*.html から施設一覧を機械抽出し facilities.json を再生成する
  2. facilities.json の実数で index.html / en/index.html の数字表示
     (data-gen 属性を持つ要素) を書き換える。数字を HTML に手書き固定しないための仕組み。

施設追加手順 (DESIGN.md v7 にも明記):
  施設ページ追加 + エリアページ反映 -> python3 generate_site_data.py -> 件数一致を確認 -> push
"""
import html as _html_lib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
PREFS = ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]
AREAS = {"hokkaido":"北海道","tohoku":"東北地方","kanto":"関東地方","chubu":"中部地方","kansai":"関西地方","chugoku":"中国地方","shikoku":"四国地方","kyushu":"九州地方","okinawa":"沖縄"}
SUPPLEMENTARY = 1  # 補欠掲載1軒 (個別ページなし。index/関西地方カード表記が正本)

# カップル・夫婦向け判定 (2026-12-06 追加)。正本は「公式確認した採用リスト」。
# 基準: 公式確認済み記載から、次のいずれかを確認できること。
#   A ととのいチェア類が2台ある (2人で並んで休める)
#   B 水風呂と湯船など風呂が2槽ある (2人で行き来できる)
#   C 対象客室の定員が2名 (2名利用が仕様の客室)
#   D 対象客室にサウナがあり、その客室の定員が2名以上 (2026-12-06 拡大便で追加。
#      本質条件は「客室にサウナがあり、2名で泊まれること」。公式ページで (a)(b) 両方を
#      確認したものだけを採用し、根拠URL・記載は couple-expand-record-20261206.md に記録)
# 機械パターンは新規候補の検出専用で、VERIFIED に無いヒットは警告のみ (自動採用しない)。
COUPLE_VERIFIED = {
    "dotonbori-crystal3": ["サウナ付きスイートルーム（75㎡）定員1〜8名・客室バルコニーのプライベートサウナでセルフロウリュ（公式客室ページのスイートルーム定員表示。公式予約Triplaの当該客室情報と広さ・寝具構成が一致）"],
    "dotonbori-crystal2-bekkan": ["サウナ付き客室（Annex Sauna）定員最大4名・セルフロウリュ（公式予約Triplaウィジェットの客室情報）"],
    "rakuten-stay-house-amakusa": ["定員6名・客室専用バレルサウナと水風呂（Rakuten STAY公式の客室詳細）"],
    "villa-luar-awaji": ["一棟貸し定員最大6名（公式料金表に2名〜6名の人数別料金設定）・プールとサウナ"],
    "mizutokaze-kumejima": ["一棟貸し定員1〜6名・サウナ（公式FACILITYページ）"],
    "kasan-kirishima": ["1階101・102 定員2名・サウナと水風呂（運営会社公式発表の客室情報表）"],
    "cymbals-iwaizumi": ["客室andtime定員1〜6名・室内サウナ／グランピング定員1〜4名・バレルサウナ（公式予約エンジン）"],
    "rakuten-stay-villa-furano": ["サウナ付き客室A〜Eタイプ 定員8〜10名・客室付きサウナ（水風呂はAタイプのみ）"],
    "yudo-awaji": ["定員2〜3名・全3棟にバレルサウナと専用水風呂"],
    "kasumi-hanazumi": ["両テントあわせて最大4名・全施設1組貸切でサウナ小屋もその組だけ"],
    "mifuneyama-rakuen": ["本館サウナ付新客室205・206 定員2名・客室付きプライベートサウナ（水風呂は確認中）"],
    "musiro-yokote": ["一棟貸し定員4名・一日一組限定のプライベートサウナ付き"],
    "hakuunsou-yugawara": ["客室定員2〜4名・露天風呂と専用サウナ付き客室（漱石／藤村）"],
    "root2-hotel-kyoto": ["一棟貸し定員最大14名・客室内専用フィンランド式サウナと井戸水の水風呂"],
    "yumoto-noboribetsu": ["特別室（70㎡）2名1室・客室内の天然温泉とセルフロウリュサウナ"],
    "tou-shodoshima": ["tou 定員3名・醤油樽を改装したサウナと4つの温冷浴槽のあるテラス"],
    "tovilla-niigata-honcho": ["Room E・F 定員10名・プライベートサウナと外気浴までつながるスイート"],
    "tsumunagi-kitaken": ["KITAKEN棟 定員14名・土壁の洞窟フィンランドサウナとプール"],
    "ureshino88": ["ラグジュアリースイート 定員4名・茶アロマのセルフロウリュプライベートサウナと水風呂"],
    "wakatsuki-tsuwano": ["壱乃庵 定員3名・専有庭と建物内のプライベートサウナ"],
    "okura-tokyo-heritage": ["ヘリテージルーム定員1〜3名・全室スチームサウナ"],
    "nasu-bettei-kai": ["戸建て客室「其の十」定員2〜6名・プライベートサウナ「サ房」"],
    "rmogami-tozawa": ["客室タイプA定員最大6名・大きめの専用サウナ"],
    "nasu-utopia": ["プライベートサウナルーム定員最大4名・専用バレルサウナと水風呂"],
    "sanrriott-south-villa": ["一棟貸切SOUTH Villa定員12名・棟専用サウナ"],
    "suizan-tei-jozankei": ["サウナ＆展望風呂付洋室75㎡・定員4名"],
    "suigan-honkan": ["露天風呂＆サウナ付客室（101・102）定員1〜4名"],
    "toya-manseikaku": ["特別室（温泉展望風呂付）定員4名・専用展望サウナ「saunoa room」コネクティング"],
    "unzen-kyushu-hanare": ["離れA／B（各約90㎡）定員4名・露天温泉とサウナ付き"],
    "villa-matilda": ["一棟貸し各棟定員6〜10名・棟専用サウナと露天風呂"],
    "waraku-bettei": ["別邸5棟すべてプライベートサウナ・定員2〜6名"],
    "yorozuya-hita": ["全8室サウナスイート・基本2名／最大4名（政・宗は最大5名）"],
    "biaclyn-hakodate": ["ウェルネス棟スイート定員1〜2名・HUUM製プライベートサウナと水風呂"],
    "hotel-soboku": ["全9棟プライベートサウナ・基本定員1〜5名"],
    "housen-ruri": ["サウナ・水風呂付き客室「瑠璃」11階2室・1室2名利用（公式客室ページ／運営発表）"],
    "kitanokaze-saryo": ["客室「しおん」2名1室・ロウリュ可能な客室サウナと専用水風呂"],
    "the-panali-miyako": ["一棟貸し定員最大10名・完全貸切バレルサウナ"],
    "tsumugi-kawaguchiko": ["全棟プライベートサウナ・定員最大6名"],
    "tsuruko-kanazawa": ["サウナ付き客室定員4名（幸聚・慈白）"],
    "fuji-seiran": ["全室サウナ付き・2名様から利用可（運営発表）"],
    "star-seven-itoshima": ["一棟貸し定員最大8名・棟専用バレルサウナ"],
    "richmond-sendai": ["インフィニティチェア2台（晩翠・花京院）", "水風呂と湯船の2槽", "サウナ付き客室は定員1〜2名／ロイヤルSaunaツイン花京院は定員1〜4名"],
    "milione-jozankei": ["テラスにリクライニングチェア2台", "サウナ付き特別室は定員2〜4名"],
    "hakone-fuga": ["テラスにととのいチェア2脚", "バレルサウナ＋露天風呂付客室 定員3名（洋室）／4名（和洋室）"],
    "hokkaido-hotel": ["テラスにととのい椅子2脚", "サウナツイン「ととのえ」は定員1〜3名"],
    "androoms-sapporo": ["プレミアツイン定員2名", "貸切個室サウナも定員2名"],
    "base-layer-kobe": ["SAUNA QUEEN ROOM 定員2名・クイーンベッド"],
    "ci-koriyama": ["特別室は52.6㎡・各定員2名"],
    "dansetsu-sapporo": ["サウナ付きプレミアツイン（39㎡）が定員2名"],
    "fav-lux-miyazaki": ["40㎡キング・定員2名のサウナ付き客室"],
    "good-nature-kyoto": ["ガーデンビューテラスルーム定員2名・1日1室限定"],
    "hotel-mazarium": ["サウナツイン定員2名"],
    "hotel-nansui": ["Premium Sauna Suite 86㎡・定員2名（全33室中1室）"],
    "ishinoya-atami": ["サウナ定員2名"],
    "lien-tono": ["1泊2名まで・1日1組の古民家"],
    "tennojaku-amakusa": ["スイート定員2名"],
    "zumi-terrace-miyako": ["バレルサウナは定員2名推奨"],
    "androoms-naha": ["サウナ付きプレミアツイン定員3名"],
    "cinqs-hotel": ["サウナ付きスイート／ファミリールーム定員最大4名"],
    "mark-grand-hotel": ["プライベートサウナ付き客室定員4名"],
    "coco-villa-okinawa-nakijin": ["一棟貸し定員最大12名・プライベートサウナ"],
    "acoa-takashima": ["一棟貸切・ベッド計8名分・棟内サウナ"],
    "coco-villa-itoshima": ["一棟貸し最大14名・プライベートサウナ"],
    "coco-villa-kujukuri": ["一棟貸し最大10名・プライベートサウナ"],
    "celevi-nanjo": ["一棟貸切・セミダブル6台・屋上プライベートサウナ"],
    "celevi-yomitan": ["一棟貸切・セミダブル6台・屋上サウナ"],
    "awaji-mare": ["一棟貸しヴィラ・プライベートサウナ（2棟合計最大10名）"],
    "coral-resort-atsuhama": ["SANGO宿泊定員5名・屋外プライベートサウナ完備"],
    "cova-kakuda": ["HAMAAGE定員4名・客室プライベートサウナ付き"],
    "crystal-villa-nanjo": ["D棟定員4名・バレルサウナ付き一棟貸切"],
    "crystal-villa-shirahama-parkside": ["各棟定員12名・全棟サウナ完備の一棟貸し"],
    "crystal-villa-shirahama": ["a棟定員10名・サウナ付き"],
    "crystal-villa-shirarahama": ["A〜C棟定員14名・全棟1棟貸し切りサウナ付き"],
    "dandan-yokoze": ["一棟貸し利用定員最大5名・専用フィンランド式サウナ"],
    "dd-sauna-okayama": ["全室完全個室・最大5名・宿泊可能な個室サウナ"],
    "armeria-rozeo": ["サウナ付き客室定員2〜4名"],
    "bayfront-villa-tamate": ["専用バレルサウナ付きヴィラ定員6名"],
    "classe-hotel-otaru": ["低温サウナ付き客室定員2名（最大5名）"],
    "club-jozankei": ["個室サウナ付スイート定員4名まで／スパリビング定員2名まで"],
    "code-rooms-itoshima": ["一棟貸し最大8名・テラスのバレルサウナ"],
    "echo-yonezawa": ["一棟貸し定員6名／3名・HARVIAサウナと水風呂"],
    "fumai-sauna-inn": ["全室遠赤外線サウナ付き・客室定員1〜2名／1〜6名"],
    "fushio-kaku-yuzen": ["一棟貸切・定員2〜15名／専用バレルサウナ"],
    "gekkoju-yufuin": ["定員2名ヴィラ「二藍」「琥珀」・室内サウナ"],
    "glamday-kawanone": ["川ノ音（SARASARA／SOUSOU）定員最大6名（公式サイトのご宿泊人数2〜6名・公式予約エンジンでも最大6名）・バスルームにサウナ完備"],
    "glamday-yamanofumoto": ["山ノ麓 CEDAR 定員2〜7名・プライベートサウナ＋外気浴スペース"],
    "gokan-kotohira": ["WOOD棟 定員最大4名・客室専用ヒノキ製プライベートサウナ"],
    "grandome-oshino": ["ヴィラフォレスタ 最大6名・ヴィラ専用薪サウナ（セルフロウリュ可）"],
    "grandome-shimonoseki": ["サウナ付き3棟 定員5〜10名・客室専用プライベートバレルサウナ"],
    "grappa-namerikawa": ["全棟 定員4名／デラックス6名・各棟専用バレルサウナ＆水風呂（24時間）"],
    "hotel-anaga-totonou": ["TOTONOUスイート ～澄～ 定員1〜3名・客室内プライベートサウナ"],
    "hotel-hoqa": ["301号室「よめいり」定員最大2名（大人2名・添い寝6歳以下1名）・個室セルフロウリュサウナ"],
    "earthboat-nasu": ["定員3名・全室プライベートサウナ備え付け"],
    "earthboat-togakushi": ["定員3名・専用薪サウナ"],
    "lequ-okinawa-chatan": ["バレルサウナ付きスイート定員最大8名"],
    "villa-motobu": ["一棟貸し定員1〜8名・棟専用バレルサウナ"],
    "awana-awaji": ["一棟貸し定員1〜10名・プライベートサウナ"],
    "earthboat-kitakaruizawa": ["定員2〜4名・全室プライベートサウナ"],
    "enishi-nara-sanjo": ["一棟貸し定員最大14名・客室内プライベートサウナ"],
    "gajoen-tokyo-lxr": ["全室客室内プライベートサウナ・定員3〜4名"],
    "konjakuso-tsutenkaku": ["一棟貸し定員最大12名・貸切サウナ"],
    "manga-art-room-jimbocho": ["定員最大5名・2人用個室サウナ"],
    "ocean-bridge-awaji": ["各棟定員2〜8名・棟専用バレルサウナ"],
    "sand-beige-sanuki": ["一棟貸し定員最大10名・専用舟形サウナ"],
    "saunaland-asakusa": ["サウナ付き客室定員4名／6名"],
    "taniike-so": ["一棟貸し定員8名・プライベートサウナ"],
    "villa-makino": ["一棟貸し定員最大8名・プライベートサウナ"],
    "edit-seven-gotemba": ["サウナ付きキング定員2名"],
    "otanisanso": ["プライベートサウナ付きスイート定員2〜4名"],
    "earthboat-hakuba": ["定員3名・専用薪サウナ"],
    "earthboat-ueda-onsen": ["定員3名・プライベート薪サウナ"],
    "merivas-motobu": ["一棟貸しサウナ付きヴィラ定員6名"],
    "yutoriba-atami": ["一棟貸し定員最大8名・専用サウナ"],
    "boxy-awaji": ["一棟貸し定員8名・バレルサウナ"],
    "earthboat-minakami-fujiwara": ["定員3名・専用薪サウナ"],
    "fav-lux-hida-takayama": ["サウナスイート定員8名・客室内サウナ"],
    "glammare-awaji": ["モルトドーム定員4〜10名・専用プライベートサウナ"],
    "hous-agal-awaji": ["一棟貸し定員最大8名・専用サウナ"],
    "kumo-lodge-hanamaki": ["一棟貸し定員2〜6名・プライベートサウナ"],
    "marine-base-awaji": ["一棟貸し最大6名・バレルサウナ"],
    "ohm-nirasaki": ["一棟貸し定員最大8名（大人6名まで・添い寝の6歳以下を含む）・貸切サウナ"],
    "sanu-awajishima-1st": ["サウナ付きキャビン定員4名／6名"],
    "scene88-awaji": ["1日1組一棟貸し定員2〜6名・専用バレルサウナ"],
    "villa-mon-temps-awaji": ["1日1組一棟貸し定員2〜8名・プライベートサウナ"],
    "kitakobushi-shiretoko": ["サウナ付きスイート定員4名・専用サウナ"],
    "hotel-hisoca-ikebukuro": ["全室サウナ付き・定員2名〜"],
    "rakuten-stay-villa-nikko": ["一棟ヴィラ定員8名・各棟専用プライベートサウナ"],
    "earthboat-kurohime": ["定員3名・プライベート薪サウナ"],
    "erusa-rusutsu": ["一棟貸し定員最大6名・専用サウナ"],
    "onesuite-the-grand": ["プールヴィラスイート定員3名・洞窟サウナ"],
    "a-frame-villa-yatsugatake": ["一棟貸し定員最大8名・プライベートサウナ"],
    "coco-villa-kitakaruizawa": ["一棟貸し定員最大10名・プライベートサウナ"],
    "earthboat-minakami-hodaigi": ["定員3名・プライベート薪サウナ"],
    "fav-lux-kagoshima": ["客室内プライベートサウナ付き・定員2名／4名"],
    "hagiumi": ["一棟貸し定員最大6名・離れに専用サウナ"],
    "j-island-awaji": ["一棟貸切定員2〜8名・バレルサウナ"],
    "lake-villa-chitose": ["一棟貸し定員最大14名・プライベートサウナ"],
    "mikiya-kinosaki": ["特別室定員5名・客室内スチームサウナ"],
    "sasasauna-awaji": ["一棟貸切定員8名・プライベートサウナ小屋"],
    "setre-himeji": ["プライベートサウナ付き客室TOTONOI定員7名"],
    "yuluumu-mito": ["サウナ付きコテージ定員4名"],
    "new-akan-hotel": ["プライベートサウナ付き貴賓室 定員2〜6名"],
    "kahou-tsukioka": ["客室内サウナ・水風呂付き客室 定員6名"],
    "atami-fuga": ["客室内バレルサウナ付きツイン 定員3名"],
    "earthboat-nojiriko": ["定員3名・専用薪サウナ"],
    "fav-lux-sapporo-susukino": ["専用サウナ付きスイート定員6名"],
    "rakuten-villa-hakone-gora": ["サウナ付きヴィラ定員8名"],
    "aiken-villa-itoshima": ["一棟貸し定員1〜6名・完全プライベートサウナ"],
    "coco-villa-minakami": ["一棟貸し最大10名・プライベートサウナ"],
    "earthboat-saitama-kawajima": ["全室専用サウナ付き・定員4名"],
    "fav-lux-nagasaki": ["サウナスイート定員6名"],
    "hibiki-no-yado": ["完全貸切サウナグランピング・バレルサウナ付き"],
    "kamome-pool-house": ["一棟貸し定員6名・サウナ付き"],
    "lakehide-konan": ["一棟貸切最大12名・プライベートサウナ"],
    "rosh-nankoku": ["一棟貸し最大6名・専用アースバッグサウナ"],
    "sauna9-kitasando": ["専用サウナ付き貸切スイート 定員最大4名"],
    "sss-katsuura": ["貸切サウナ宿 定員8名"],
    "villa-fontaine-shinjuku": ["客室プライベートサウナ付き 定員3名"],
    "asunowa-fukui": ["プライベートサウナ付きスイート定員10名"],
    "koyo-kaminoyama": ["サウナ付きプレミアムスイート定員2〜6名"],
    "class-the-first": ["全棟プライベートサウナ付きヴィラ定員1〜6名"],
    "earthboat-shirakabako": ["定員3名・棟専用薪サウナ"],
    "iluvio-motobu": ["一棟貸し定員3〜6名・専用サウナ"],
    "sui-hakuba": ["一棟貸し定員4名・棟専用プライベートサウナ"],
    "arkwood-terrace-zao": ["一棟貸し定員9名・棟専用サウナ"],
    "coral-resort-aoshima": ["一棟貸し最大6名・専用バレルサウナ"],
    "eni-suite-tennoji": ["貸切一軒家最大16名・プライベートサウナ"],
    "fuji-villa-go": ["一棟貸し最大7名・貸切バレルサウナ"],
    "higenos-gujo": ["一棟貸し最大4名・専用バレルサウナ"],
    "konjakuso-nara": ["一棟貸切最大16名・完全プライベートサウナ"],
    "lentement-awaji": ["一日一組ヴィラ最大6名・専用プライベートサウナ"],
    "nest-biwako": ["一棟貸切定員2〜5名・プライベートサウナ"],
    "sakura-moana": ["1日1組貸切最大8名・専用蔵サウナ"],
    "sauna9-okutama": ["完全貸切・宿泊定員最大6名・専用薪サウナ"],
    "9hotel-tenjin": ["サウナ付きツイン／クイーン定員1〜2名"],
    "annex-umine": ["全棟客室内低温サウナ・定員最大6名"],
    "arima-nebi": ["全室サウナ付きスイート定員1〜4名"],
    "awaumi-kawaguchiko": ["各棟専用サウナ・スイートヴィラ定員2〜5名"],
    "base-layer-nagoya": ["サウナキング定員2名／サウナツイン定員4名"],
    "canalis-baycourt": ["客室専用サウナ付きキングスタジオ定員2名"],
    "essence-karuizawa": ["全室プライベートサウナ・定員最大3名（essence suite 84㎡は3名スイート／comfort suite 66㎡は2名スイート・運営発表）"],
    "hotel-ao-kanazawa": ["プライベートサウナ付きスイート定員1〜3名"],
    "hotel-great-morning": ["個室サウナ付きスイート定員2名・最大3名"],
    "kanohotel-soga": ["プライベートサウナ付き客室定員1〜4名"],
    "kirinosato": ["特別室客室内サウナ定員2〜3名"],
    "lepo-chahal": ["全室客室内フィンランドサウナ・定員1〜4名"],
    "maikovilla-kobe": ["サウナ付き客室定員1〜3名"],
    "minamikan-matsue": ["プライベートサウナ付きスイート定員2〜6名"],
    "minato-toranomon": ["全室プライベートサウナ付き定員1〜2名"],
    "moana-coast": ["プライベートサウナ付き客室定員2〜5名"],
    "platanus-shinyokohama": ["サウナ付きツイン定員1〜3名・客室内サウナ"],
    "sengokuhara-cocon": ["全室プライベートサウナ付きスイート定員3名"],
    "yumotoso-kurokawa": ["客室サウナ特別室定員2〜6名"],
    "hotel-h365": ["一棟貸し専用バレルサウナ定員2〜4名"],
    "hotel-mai-sakura-miyabi": ["ロウリュサウナ付きスイート定員8名"],
    "richmond-premier-tokyo-schole": ["専用サウナ付きSpaツイン定員4名"],
    "rusutsu-resort-wellness": ["客室内サウナ付きウェルネスルーム最大定員2名"],
    "villa-virgin-valley-awaji": ["一棟貸し専用サウナ定員8名"],
    "hotel-mei-fukuoka": ["サウナ付き客室「SAUNA」定員2名・水風呂付き"],
    "hotel-minato-azabujuban": ["全室プライベートサウナ付き・スタンダードクイーン定員1〜2名"],
    "hotel-minato-nishiazabu": ["全室プライベートサウナ付き・定員1〜2名"],
    "hotel-nuqu": ["バレルサウナ付きサウナスイート Room101 定員2名"],
    "il-azzurri": ["アズーリスイート最大6名・客室プライベートサウナ＋水風呂"],
    "indigo-geo-house": ["一棟貸し最大5名・海見えプライベートサウナ"],
    "infinity-setouchi": ["1日1組の一棟貸し最大6名・バレルサウナ付き"],
    "iza-omimaiko": ["貸切ヴィラ2棟とも専用サウナ付き（凪 最大10名／波 最大9名）"],
    "jp-house-obusa": ["一棟貸し最大8名・ヒノキ卵型サウナ付き"],
    "kanatanosato-wakayama": ["プライベートサウナ付き一棟貸しヴィラ定員1〜6名"],
    "kanoa-yamanakako": ["全室客室サウナ付き・定員1〜6名"],
    "kanon-soma": ["全8室サウナ付き（ロウリュ可）・定員6名／10名"],
    "lemon-farm-glamping": ["サウナ付き2棟（サウナスイートヴィラ／サウナパノラマドーム）定員5名"],
    "marinetopia-suite": ["デラックススイートにプライベートサウナ・定員6名"],
    "miratio-onna": ["全11棟サウナ付き（セルフロウリュ・24時間）定員12名"],
    "koshikano-onsen-glamping": ["サウナ付きグランピング2タイプ・定員2名〜（温泉旅館グランピング）"],
    "kuriya-suizan": ["檜内風呂＆サウナ付特別客室122㎡・定員最大6名"],
    "kusatsu-now": ["バレルサウナ＆露天風呂付ツイン定員2名"],
    "mitoyotsuru-toji": ["完全一棟貸し定員最大11名・酒蔵サウナ"],
    "moon-and-sun-atami": ["全4棟に棟専用フィンランド式サウナ・定員5〜10名"],
    "niseko-northern-annupuri": ["定員2名・客室プライベートサウナ付きデラックススイート60㎡"],
    "oarai-park-hotel": ["サウナ付きヴィラ定員最大6名・棟専用サウナ"],
    "okuyugawara-yui": ["本館サウナ付き客室 定員2〜4名"],
    "old-rookie-kisarazu": ["全室サウナ付き客室 定員最大8名"],
    "oll-toyama": ["1棟貸しサウナ付きヴィラ 定員最大6名"],
    "ond-hotel": ["室内サウナ付き客室 定員2〜4名"],
    "osakaya-en": ["一棟貸切サウナと宿泊一体 定員最大8名"],
    "others-iseshima": ["1棟貸しヴィラ棟専用サウナ 定員10名"],
    "panipani-miyako": ["一棟貸しヴィラ専用屋上サウナ 定員7名"],
    "rakuten-stay-izumo": ["全室プライベート低温サウナ付き・定員最大6名"],
    "rakuten-stay-villa-aso-kurokawa": ["全棟プライベートサウナ付き 定員6名"],
    "privatepool-villa-motobu": ["一棟貸し定員最大9名・プールサイドのバレルサウナ"],
    "rakuten-stay-villa-kawaguchiko-mori": ["全室サウナ付き・定員最大10名のメゾネット"],
    "rakuten-terrace-hakone-kowakudani": ["サウナ付き客室は定員4〜10名（Gタイプ207を除く）"],
    "rakuten-villa-hakone-togendai": ["全室プライベートサウナ付き・定員8〜10名"],
    "rakuten-villa-kamogawa": ["全16棟サウナ付き・定員10〜12名の一棟貸し"],
    "rakuten-villa-kinugawa": ["サウナ付き客室は定員6〜10名（Eタイプは岩盤浴のみ）"],
    "rakuten-villa-kusatsu": ["サウナ付きA〜Dタイプは定員6〜12名"],
    "ransui-kamogawa": ["全6棟に異なるプライベートサウナ・定員最大6名"],
    "sanu-niseko-1st": ["全室プライベートサウナ完備・CABIN MOSS Large 定員最大6名"],
    "satoyama-jujo-sen": ["棟専用サウナ2か所（屋外＋建物内）・定員7名の一棟貸し"],
    "sauna-cottage-akiu": ["一棟貸切コテージ専用バレルサウナ・最大5名"],
    "sauna-in-myoko": ["サウナ付きは永久・永遠の2室のみ・定員最大12名／6名"],
    "sauna-villa-tamayura": ["完全貸切のサウナヴィラ・定員2〜5名"],
    "sauna-villa-zen": ["スイート／ジュニアスイートに部屋付きサウナ・定員最大6名／2名"],
    "seaside-terrace-kamogawa": ["ヴィラ棟に完全プライベートサウナ・定員2〜8名"],
    "sepia-hiruzen": ["一棟貸しコテージ棟内にバレルサウナ・最大6名"],
    "shuntou-an-beppu": ["全室プライベートサウナ付き離れ・定員最大4名"],
    "sky-hill-izukogen": ["サウナ付きスイート2室・最大定員5名"],
    "soratomori": ["サウナスイート定員最大4名／2名（水風呂・露天風呂付き）"],
        "tawaraya-yamanaka": ["サウナ＆源泉露天風呂付特別室 定員6名／源泉露天風呂＆サウナ付き洋室ツイン 定員2名・客室専用フィンランド式サウナと水風呂"],
        "umitoma-echizen": ["SUITE VILLA CYAN（思案・146.73㎡）定員8名・海を望むプライベートデッキに専用バレルサウナ"],
        "sauna-core-niyodogawa": ["1日2組限定の一棟貸切ヴィラ全2棟（YURAGI・SHIZUKU）定員最大6名・専用ロウリュサウナとチラー付き水風呂"],
    "sou-rifu": ["1日1組のサウナ付き貸切ホテル・最大6名"],
}

# P1-1 (Astra 2026-12-07): 「サウナ2名同時利用可」は、対象サウナ自体の定員・
# 同時利用人数が公式記載で確認できた場合だけ立てる。「2名で泊まれる」
# (couple_fit) とは別フィールドとして保持し、混ぜない。椅子2台・風呂2槽は
# 人数の根拠にしない。
# 新規施設の公式確認では「サウナ室の定員・同時利用人数」を必須確認項目とする
# (Astra followup 2026-12-08 で恒常ルール化。取れた場合だけ couple_basis に定員が
# 読める形で記録し、下の SAUNA_PAIR_PATTERNS で sauna_pair_ok が立つ)。
SAUNA_PAIR_PATTERNS = [
    r"サウナ定員\s*2名", r"サウナ室.{0,12}定員\s*2名", r"バレルサウナは定員\s*2名",
    r"2人用.{0,6}サウナ", r"個室サウナも定員\s*2名", r"貸切個室サウナも定員\s*2名",
    r"サウナ.{0,10}2名同時", r"2名.{0,6}同時.{0,6}サウナ",
]

def sauna_pair(basis):
    """couple_basis の公式記載から、サウナ2名同時利用の明記があるか判定する。"""
    s = " ".join(basis or [])
    return any(re.search(p, s) for p in SAUNA_PAIR_PATTERNS)

def couple_candidates(text):
    """機械検出 (候補のみ)。施設ページHTMLから couple らしい記載を探す。"""
    t = re.sub(r"<script.*?</script>", " ", text, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    found = []
    for m in re.finditer(r"[^。]{0,40}(チェア|イス|椅子)[^。]{0,40}", t):
        if re.search(r"(2台|２台|2脚|２脚|2つ|２つ|二人分|2人分)", m.group(0)):
            found.append("chair2"); break
    if re.search(r"(水風呂と湯船|湯船も別に|2槽構成|水風呂・湯船)", t):
        found.append("tub2")
    m = re.search(r"<th>広さ・定員</th><td>([^<]+)</td>", text)
    if m and re.search(r"(定員|サウナ定員)\s*(2名|２名)|〜\s*(2名|２名)", m.group(1)):
        found.append("cap2")
    return found

def main():
    # slug -> area
    slug_area = {}
    for slug in AREAS:
        texts = [(ROOT/"area"/f"{slug}.html").read_text(encoding="utf-8")]
        sub = ROOT/"area"/slug
        if sub.exists(): texts += [q.read_text(encoding="utf-8") for q in sub.glob("*.html")]
        for text in texts:
            for s in set(re.findall(r'href="(?:\.\./)+hotel/([\w-]+)\.html"', text)):
                slug_area[s] = slug
    # v8: 施設ページ自身のパンくずのエリアリンクも正本に使う (都道府県不明施設の救済)
    for path in sorted((ROOT/"hotel").glob("*.html")):
        t0 = path.read_text(encoding="utf-8")
        cm = re.search(r'class="crumb".*?href="\.\./area/([a-z]+)\.html"', t0, re.S)
        m0 = cm
        if m0 and m0.group(1) in AREAS: slug_area.setdefault(path.stem, m0.group(1))
    facilities = []
    for path in sorted((ROOT/"hotel").glob("*.html")):
        slug = path.stem
        text = path.read_text(encoding="utf-8")
        m = re.search(r"<title>([^<]+)</title>", text)
        name = _html_lib.unescape((m.group(1).split("｜")[0] if m else slug).strip())
        loc = ""
        lm = re.search(r"<th>所在地・アクセス</th><td>([^<]+)</td>", text)
        if lm: loc = _html_lib.unescape(lm.group(1).strip())
        # 郵便番号等で始まる所在地でも拾えるよう、先頭24字以内で最も早く現れる都道府県名を採用
        cand = [(loc.find(p), p) for p in PREFS if 0 <= loc.find(p) <= 24]
        pref = min(cand)[1] if cand else ""
        if not pref:
            # 都道府県名が省略され政令市名で始まる所在地のフォールバック（市→都道府県は一意）
            CITY_PREF = {"札幌市":"北海道","仙台市":"宮城県","さいたま市":"埼玉県","千葉市":"千葉県","横浜市":"神奈川県","川崎市":"神奈川県","相模原市":"神奈川県","新潟市":"新潟県","静岡市":"静岡県","浜松市":"静岡県","名古屋市":"愛知県","京都市":"京都府","大阪市":"大阪府","堺市":"大阪府","神戸市":"兵庫県","岡山市":"岡山県","広島市":"広島県","北九州地方市":"福岡県","福岡市":"福岡県","熊本市":"熊本県"}
            for city, cp in CITY_PREF.items():
                if loc.startswith(city): pref = cp; break
            if not pref and (loc.startswith("福岡・") or loc.startswith("福岡（")): pref = "福岡県"
        basis = COUPLE_VERIFIED.get(slug, [])
        cand = couple_candidates(text)
        if cand and not basis:
            print(f"COUPLE-CANDIDATE (要文脈確認・自動採用しない): {slug} {cand}", file=sys.stderr)
        facilities.append({
            "slug": slug, "name": name,
            "area": slug_area.get(slug, ""), "area_name": AREAS.get(slug_area.get(slug, ""), ""),
            "prefecture": pref, "location": loc,
            "has_agoda_a8": "a8mat" in text,
            "couple_fit": bool(basis),
            "couple_basis": basis,
            "sauna_pair_ok": sauna_pair(basis),
            "url": f"hotel/{slug}.html",
        })
    # 料金データ (price-data.json が正本。手作業でキュレーションした公式確認済み料金のみ)
    # および写真データ (facilities.json の photos 配列) を facilities へマージする。
    # 再生成しても消えないよう、ここで毎回合成する。
    prev_extra = {}
    prev_photos = {}
    fac_json_path = ROOT/"facilities.json"
    if fac_json_path.exists():
        try:
            for pf in json.loads(fac_json_path.read_text(encoding="utf-8")).get("facilities", []):
                if isinstance(pf.get("photos"), list):
                    prev_photos[pf["slug"]] = pf["photos"]
                prev_extra[pf["slug"]] = {k: v for k, v in pf.items() if k not in ("slug","name","area","area_name","prefecture","location","has_agoda_a8","couple_fit","couple_basis","sauna_pair_ok","url","photos","price_band","price_min","price_basis","price_note","price_unit","price_budget_eligible","price_valid_until","price_evidence","price_checked","price_recheck_by")}
        except Exception:
            pass
    price_path = ROOT/"price-data.json"
    price_map = {}
    if price_path.exists():
        price_map = json.loads(price_path.read_text(encoding="utf-8")).get("facilities", {})
    for f in facilities:
        f.update(prev_extra.get(f["slug"], {}))
        f["photos"] = prev_photos.get(f["slug"], [])
        pd = price_map.get(f["slug"])
        if pd:
            f["price_band"] = pd["price_band"]
            f["price_min"] = pd["price_min"]
            f["price_basis"] = pd["price_basis"]
            if pd.get("price_note"): f["price_note"] = pd["price_note"]
            f["price_unit"] = pd.get("price_unit", "")
            f["price_budget_eligible"] = pd.get("price_budget_eligible", True)
            # F-P1-2: 宿泊対象期間を過ぎた時限価格は生成時に自動で予算対象外へ落とす
            _vu = pd.get("price_valid_until")
            if _vu:
                import datetime as _dt
                f["price_valid_until"] = _vu
                if _vu < _dt.date.today().isoformat():
                    f["price_budget_eligible"] = False
            # P2-5 (Astra followup 2026-12-08): 再確認期限を過ぎた価格も自動で予算対象外へ。
            # 根拠 (項目別) と確認日は facilities.json へそのまま運ぶ。
            if pd.get("price_evidence"): f["price_evidence"] = pd["price_evidence"]
            if pd.get("price_checked"): f["price_checked"] = pd["price_checked"]
            _rb = pd.get("price_recheck_by")
            if _rb:
                import datetime as _dt
                f["price_recheck_by"] = _rb
                if _rb < _dt.date.today().isoformat():
                    f["price_budget_eligible"] = False
        else:
            f["price_band"] = "unknown"
            f["price_min"] = None
            f["price_basis"] = ""
    by_band = {}
    for b in ["under15000", "15000-30000", "30000-50000", "over50000", "unknown"]:
        by_band[b] = sum(1 for f in facilities if f["price_band"] == b)
    by_area = {k: sum(1 for f in facilities if f["area"] == k) for k in AREAS}
    prefs = sorted({f["prefecture"] for f in facilities if f["prefecture"]})
    data = {
        "generated_from": "hotel/*.html + area/*.html (mechanical extraction)",
        "individual_pages": len(facilities),
        "supplementary": SUPPLEMENTARY,
        "total": len(facilities) + SUPPLEMENTARY,
        "areas": len(AREAS),
        "prefectures": len(prefs),
        "prefecture_list": prefs,
        "agoda_linked": sum(1 for f in facilities if f["has_agoda_a8"]),
        "by_area": by_area,
        "price_confirmed": len(facilities) - by_band["unknown"],
        "by_price_band": by_band,
        "facilities": facilities,
    }
    (ROOT/"facilities.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    # data-gen 属性の数字を実数へ差し替える
    # P1-3 (Astra 2026-12-07): 公開面の「掲載数」は個別ページのある軒数
    # (individual_pages) を正とする。補欠掲載1軒を含む総数は data["total"]
    # として台帳側にだけ保持し、掲載数としては表示しない (266/265 不整合の解消)。
    repl = {
        "total": str(data["individual_pages"]), "pages": str(data["individual_pages"]),
        "supplementary": str(SUPPLEMENTARY), "areas": str(data["areas"]),
        "prefectures": str(data["prefectures"]), "agoda": str(data["agoda_linked"]),
        "couple": str(sum(1 for f in facilities if f.get("couple_fit"))), "price": str(data["price_confirmed"]),
    }
    for rel in ["index.html", "en/index.html"]:
        p = ROOT/rel
        if not p.exists(): continue
        t = p.read_text(encoding="utf-8")
        for key, val in repl.items():
            t = re.sub(rf'(<[^>]*data-gen="{key}"[^>]*>)[^<]*', rf'\g<1>{val}', t)
        for slug, cnt in by_area.items():
            t = re.sub(rf'(<[^>]*data-gen-area="{slug}"[^>]*>)[^<]*', rf'\g<1>{cnt}', t)
        # agy-round5/round6b: read-cat 見出し件数（代表最大6枚・area/重複除外後）を実カード数に自動同期
        if rel == "index.html" and 'class="read-cat"' in t:
            _rs = t.find('<h2 id="read">')
            _re = t.find('<section class="closing', _rs + 10) if _rs != -1 else -1
            if _rs != -1 and _re != -1:
                _seg = t[_rs:_re]
                _chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', _seg)
                for _ci in range(1, len(_chunks), 2):
                    _body_c = _chunks[_ci + 1] if _ci + 1 < len(_chunks) else ''
                    _nc = len(re.findall(r'<div class="card\b', _body_c))
                    _chunks[_ci] = re.sub(r'（\d+本）', f'（{_nc}本）', _chunks[_ci])
                t = t[:_rs] + ''.join(_chunks) + t[_re:]
        p.write_text(t, encoding="utf-8")

    # 単位20: 件数ハードコードの生成化 (2026-12-07)
    # 本文・メタ中の「総数/カップル数」を指す定型の数字は、再生成のたびに実数へ寄せる。
    # 対象は総数を指すことが文型で確定できる箇所だけに限定する (記事固有の部分集合の数字は触らない)。
    total_s = str(data["individual_pages"]); pages_s = str(data["individual_pages"])
    _elig = [f for f in facilities if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    _bc = {"u30": sum(1 for f in _elig if f["price_band"] in ("under15000","15000-30000","under30000")),
           "mid": sum(1 for f in _elig if f["price_band"] == "30000-50000"),
           "o50": sum(1 for f in _elig if f["price_band"] == "over50000")}
    couple_s = str(sum(1 for f in facilities if f.get("couple_fit")))
    count_patterns = [
        (r'2人で並んでととのえる\d+軒', f'2人で並んでととのえる{couple_s}軒'),
        (r'掲載\d+軒超を公式確認', f'掲載{total_s}軒を公式確認'),
        (r'当サイトの掲載\d+軒のうち', f'当サイトの掲載{total_s}軒のうち'),
        (r'全国\d+軒をエリア・都道府県別に', f'全国{total_s}軒をエリア・都道府県別に'),
        (r'全国\d+軒をエリア・都道府県別にまとめました', f'全国{total_s}軒をエリア・都道府県別にまとめました'),
        (r'掲載\d+軒のうち、確認できた\d+軒', f'掲載{total_s}軒のうち、確認できた{couple_s}軒'),
        (r'確認できた\d+軒をエリア別に', f'確認できた{couple_s}軒をエリア別に'),
        (r'公式で確認した\d+軒', f'公式で確認した{couple_s}軒'),
        (r'のある宿\d+軒を、人数・予算', f'のある宿{pages_s}軒を、人数・予算'),
        (r'のある宿\d+軒を条件で絞り込めます', f'のある宿{pages_s}軒を条件で絞り込めます'),
        (r'<p>\d+軒を、人数・予算・地域・サウナの種類で絞れます。</p>', f'<p>{pages_s}軒を、人数・予算・地域・サウナの種類で絞れます。</p>'),
        (r'掲載\d+軒から', f'掲載{total_s}軒から'),
        (r'掲載\d+軒のうち', f'掲載{total_s}軒のうち'),
        (r'1泊30,000円未満（\d+軒）', f'1泊30,000円未満（{_bc["u30"]}軒）'),
        (r'1泊30,000円以上50,000円未満（\d+軒）', f'1泊30,000円以上50,000円未満（{_bc["mid"]}軒）'),
        (r'1泊50,000円以上（\d+軒）', f'1泊50,000円以上（{_bc["o50"]}軒）'),
    ]
    for hp in ROOT.rglob("*.html"):
        if "en" in hp.relative_to(ROOT).parts: continue
        t = hp.read_text(encoding="utf-8")
        orig = t
        for pat, rep in count_patterns:
            t = re.sub(pat, rep, t)
        if t != orig:
            hp.write_text(t, encoding="utf-8")
    gen_pref_pages(data)
    print(json.dumps({k: data[k] for k in ["individual_pages","supplementary","total","areas","prefectures","agoda_linked","by_area"]}, ensure_ascii=False))
    return 0


PREF_SLUG = {"北海道":"hokkaido","青森県":"aomori","岩手県":"iwate","宮城県":"miyagi","秋田県":"akita","山形県":"yamagata","福島県":"fukushima","茨城県":"ibaraki","栃木県":"tochigi","群馬県":"gunma","埼玉県":"saitama","千葉県":"chiba","東京都":"tokyo","神奈川県":"kanagawa","新潟県":"niigata","富山県":"toyama","石川県":"ishikawa","福井県":"fukui","山梨県":"yamanashi","長野県":"nagano","岐阜県":"gifu","静岡県":"shizuoka","愛知県":"aichi","三重県":"mie","滋賀県":"shiga","京都府":"kyoto","大阪府":"osaka","兵庫県":"hyogo","奈良県":"nara","和歌山県":"wakayama","鳥取県":"tottori","島根県":"shimane","岡山県":"okayama","広島県":"hiroshima","山口県":"yamaguchi","徳島県":"tokushima","香川県":"kagawa","愛媛県":"ehime","高知県":"kochi","福岡県":"fukuoka","佐賀県":"saga","長崎県":"nagasaki","熊本県":"kumamoto","大分県":"oita","宮崎県":"miyazaki","鹿児島県":"kagoshima","沖縄県":"okinawa"}

def esc(x): return _html_lib.unescape(str(x)).replace("&","&amp;").replace("<","&lt;")

def gen_pref_pages(data):
    """v8: 都道府県ページ生成 + エリアページを都道府県一覧へ階層化 + sitemap更新"""
    facs = data["facilities"]
    made = []
    for area_slug, area_name in AREAS.items():
        prefs = sorted({f["prefecture"] for f in facs if f["area"]==area_slug and f["prefecture"]})
        # 都道府県ページ
        for pref in prefs:
            lst = [f for f in facs if f["area"]==area_slug and f["prefecture"]==pref]
            def a8link(f):
                hp = ROOT/"hotel"/f'{f["slug"]}.html'
                if not hp.exists(): return ""
                m = re.search(r'href="(https://px\.a8\.net/[^"]+)"', hp.read_text(encoding="utf-8"))
                return f'<p><a href="{m.group(1)}" target="_blank" rel="sponsored noopener">agodaで総額を確認</a></p>' if m else ""
            PRICE_GROUP = {"under15000": "u30", "15000-30000": "u30", "30000-50000": "mid", "over50000": "o50"}
            def fac_attrs(f):
                a = f' data-fac-item data-price-group="{PRICE_GROUP.get(f.get("price_band"), "none")}"'
                if f.get("couple_fit"): a += ' data-couple="1"'
                return a
            lst = sorted(lst, key=lambda f: (0 if f.get("has_agoda_a8") and f.get("price_min") is not None else 1 if f.get("has_agoda_a8") else 2 if f.get("price_min") is not None else 3, f["name"]))
            def badges_for(f):
                b = ""
                if f.get("has_agoda_a8"): b += '<span class="fac-badge agoda">Agodaで空室・総額を確認</span>'
                if f.get("couple_fit"): b += '<span class="fac-badge couple">2名宿泊可</span>'
                if f.get("sauna_pair_ok"): b += '<span class="fac-badge couple">サウナ2名同時利用可</span>'
                return f"<p>{b}</p>" if b else ""
            rows = "".join(f'<div class="card"{fac_attrs(f)}><h3><a href="../../hotel/{f["slug"]}.html">{esc(f["name"])}</a></h3><p>{esc(f["location"])}</p>{badges_for(f)}{a8link(f)}</div>\n' for f in lst)
            n_couple = sum(1 for f in lst if f.get("couple_fit"))
            if n_couple:
                filter_open = ('<div data-filter-root>\n'
                    '<div class="filter-bar"><span class="filter-label">絞り込み</span>'
                    f'<button type="button" class="chip is-active" data-filter-scene="all" aria-pressed="true">すべて（{len(lst)}軒）</button>'
                    f'<button type="button" class="chip" data-filter-scene="couple" aria-pressed="false">カップル・夫婦で（{n_couple}軒）</button></div>\n'
                    '<p class="filter-status" data-filter-status aria-live="polite"></p>\n')
                filter_close = '</div>\n'
            else:
                filter_open = ""; filter_close = ""
            page_url = f"https://saunaoyado.com/area/{area_slug}/{PREF_SLUG[pref]}.html"
            page_title = f"{pref}のサウナ付き客室・プライベートサウナ宿{len(lst)}軒｜ホテル・旅館を比較｜サウなお宿"
            page_desc = f"{pref}でサウナ付き客室のあるホテル・旅館と、館内で貸切利用できるプライベートサウナのある宿{len(lst)}軒を、公式情報の確認ベースで紹介します。対象客室・ロウリュ可否・水風呂の形まで確認できます。"
            ld_bc = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
                {"@type": "ListItem", "position": 2, "name": f"{area_name}の宿一覧", "item": f"https://saunaoyado.com/area/{area_slug}.html"},
                {"@type": "ListItem", "position": 3, "name": f"{pref}の宿一覧", "item": page_url}]}, ensure_ascii=False)
            ld_il = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": f"{pref}のサウナ付き客室とプライベートサウナのある宿", "numberOfItems": len(lst), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": f["name"], "url": f"https://saunaoyado.com/hotel/{f['slug']}.html"} for i, f in enumerate(lst)]}, ensure_ascii=False)
            _AREAS_P2G = [('hokkaido','北海道'),('tohoku','東北地方'),('kanto','関東地方'),('chubu','中部地方'),('kansai','関西地方'),('chugoku','中国地方'),('shikoku','四国地方'),('kyushu','九州地方'),('okinawa','沖縄')]
            _areas_p2g = ''.join(f'<a href="../../area/{s}.html"{" aria-current=\"true\"" if s==area_slug else ""}>{n}</a>' for s,n in _AREAS_P2G)
            _elig2 = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
            _u30 = sum(1 for f in _elig2 if f["price_band"] in ("under15000","15000-30000","under30000")); _mid = sum(1 for f in _elig2 if f["price_band"]=="30000-50000"); _o50 = sum(1 for f in _elig2 if f["price_band"]=="over50000")
            _bands_p2g = f'<a href="../../articles/choose-by-purpose-and-budget.html">目的と予算で選ぶ</a><a href="../../articles/budget-under-30000.html">1泊30,000円未満（{_u30}軒）</a><a href="../../articles/budget-30000-50000.html">1泊30,000円以上50,000円未満（{_mid}軒）</a><a href="../../articles/budget-over-50000.html">1泊50,000円以上（{_o50}軒）</a>'
            nav_html = ('<nav aria-label="メインメニュー"><a href="../../search/">探す</a>'
                '<details class="nav-areas is-current"><summary>エリア</summary><div class="nav-areas-panel">' + _areas_p2g + '<a class="all" href="../../index.html#areas">すべてのエリア</a></div></details>'
                '<a href="../../articles/couples-sauna-rooms.html">ふたりで</a>'
                '<details class="nav-budget"><summary>予算で</summary><div class="nav-areas-panel">' + _bands_p2g + '</div></details>'
                '<a href="../../articles/">読みもの</a><a href="../../about.html">運営者情報</a>'
                '<a class="lang" href="../../en/" lang="en" hreflang="en">English</a></nav>')
            html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title}</title><meta name="description" content="{page_desc}">
<link rel="stylesheet" href="../../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../../favicon.ico\" sizes=\"any\"><link rel="apple-touch-icon" href="../../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="website"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{page_title}"><meta property="og:description" content="{page_desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="{page_url}"><meta property="og:url" content="{page_url}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld_bc}</script><script type="application/ld+json">{ld_il}</script></head><body>
<header class="site"><div class="bar"><a class="logo" href="../../index.html"><svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0f3524"/><g fill="none" stroke="#f3e9d2" stroke-width="3.4" stroke-linecap="round"><path d="M32 39c-3.5-5.5 3.5-8.5 1-14-1.8-4-5-5.5-4.5-10"/><path d="M20.5 39.5c-2.8-4.5 2.8-7 1-11.5"/><path d="M43.5 39.5c-2.8-4.5 2.8-7 1-11.5"/></g><g fill="#f3e9d2"><rect x="15" y="45" width="34" height="3.6" rx="1.8"/><rect x="15" y="50.5" width="34" height="3.6" rx="1.8"/></g></svg><span class="wordmark">サウな<em>お宿</em></span><span class="tagline">サウナ付き客室の図鑑</span></a>{nav_html}</div></header>
<main>
<nav class="crumb" aria-label="パンくず"><a href="../../index.html">トップ</a><span class="sep">›</span><a href="../{area_slug}.html">{area_name}の宿一覧</a><span class="sep">›</span><span class="current">{pref}の宿一覧</span></nav>
<h1>{pref}のサウナ付き客室とプライベートサウナのある宿</h1>
<p>{pref}で泊まれる、客室そのものにサウナが付いた「サウナ付き客室」の宿と、館内で貸切利用できるプライベートサウナのある宿、計{len(lst)}軒を掲載しています（{area_name}エリア）。各施設ページで対象客室・ロウリュ可否・水風呂の形と公式確認日を確認できます。</p>
<p class="hub-links">全国から探す: <a href="../../articles/sauna-rooms-nationwide.html">サウナ付き客室のある宿 全国まとめ</a>｜<a href="../../articles/private-sauna-hotels.html">プライベートサウナのあるホテル・宿まとめ</a></p>
<div class="pr-slot">このページにはアフィリエイト広告（PR）を含む場合があります。</div>
{filter_open}<div class="grid">
{rows}</div>
{filter_close}<nav class="area-next"><a href="../{area_slug}.html">← {area_name}の都道府県一覧へ戻る</a></nav>
</main>
<footer class="site"><div class="foot-inner"><div class="foot-grid"><div><a class="foot-logo" href="../../index.html"><img src="../../assets/mark.svg" alt="" width="34" height="34" loading="lazy">サウな<em>お宿</em></a><p class="foot-desc">サウナ付き客室の図鑑として、泊まる客室そのものにサウナが付いている宿と、館内で貸切利用できるプライベートサウナのある宿だけを、公式情報の確認ベースで紹介します。</p></div><div><h2>エリアから探す</h2><ul><li><a href="../../area/hokkaido.html">北海道</a></li><li><a href="../../area/tohoku.html">東北地方</a></li><li><a href="../../area/kanto.html">関東地方</a></li><li><a href="../../area/chubu.html">中部地方</a></li><li><a href="../../area/kansai.html">関西地方</a></li><li><a href="../../area/chugoku.html">中国地方</a></li><li><a href="../../area/shikoku.html">四国地方</a></li><li><a href="../../area/kyushu.html">九州地方</a></li><li><a href="../../area/okinawa.html">沖縄</a></li></ul></div><div><h2>このサイトについて</h2><ul><li><a href="../../about.html">運営者情報</a></li><li><a href="../../privacy.html">プライバシーポリシー</a></li><li><a href="../../disclosure.html">広告・PR表記について</a></li><li><a href="../../contact.html">お問い合わせ</a></li></ul></div></div><div class="foot-bottom"><span>サウなお宿 編集部</span><span>掲載情報は各ページ記載の公式確認日時点のものです</span></div></div></footer>
<script src="../../motion.js" defer></script><script src="../../filter.js" defer></script></body></html>
"""
            out = ROOT/"area"/area_slug/f"{PREF_SLUG[pref]}.html"
            out.parent.mkdir(exist_ok=True); out.write_text(html, encoding="utf-8"); made.append(f"area/{area_slug}/{PREF_SLUG[pref]}.html")
        # エリアページ: 施設表/既存pref-list を都道府県一覧へ差し替え
        ap = ROOT/"area"/f"{area_slug}.html"
        if ap.exists() and prefs:
            t = ap.read_text(encoding="utf-8")
            items = ""
            for pref in prefs:
                lst = [f for f in facs if f["area"]==area_slug and f["prefecture"]==pref]
                names = "、".join(esc(f["name"].split("（")[0]) for f in lst[:3])
                items += f'<div class="card"><span class="badge">{len(lst)}軒</span><h3><a href="{area_slug}/{PREF_SLUG[pref]}.html">{pref}</a></h3><p>{names}{" ほか" if len(lst)>3 else ""}</p></div>\n'
            block = f'<h2>都道府県から探す</h2><div class="grid pref-list">\n{items}</div>'
            if '<div class="grid pref-list">' in t:
                t = re.sub(r'<h2>都道府県から探す</h2><div class="grid pref-list">.*?</div>\s*(?=<p class="filter-note">|<aside|<nav class="area-next")', block+"\n", t, flags=re.S)
            elif '<div class="table-wrap">' in t:
                t = re.sub(r'<div class="table-wrap">.*?</table></div>', block, t, flags=re.S, count=1)
            t = t.replace("../index.html#compare", f"{area_slug}.html")
            ap.write_text(t, encoding="utf-8")
    # sitemap に都道府県ページを追加
    sm = ROOT/"sitemap.xml"
    if sm.exists():
        t = sm.read_text(encoding="utf-8")
        for rel in made:
            loc = f"https://saunaoyado.com/{rel}"
            if loc not in t:
                t = t.replace("</urlset>", f'<url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>0.7</priority></url>' + chr(10) + '</urlset>')
        sm.write_text(t, encoding="utf-8")
    print("pref pages generated:", len(made))
    return made

if __name__ == "__main__":
    sys.exit(main())
