#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第20便: 淡路TOMARIBI組の公式再確認5軒
CORAL RESORT atsuhama(公式サイト本体) / ヴィラバージンバレー淡路(運営公式) /
Lentement suite-villa AWAJI(TOMARIBI+一休施設情報) / SCENE88(公式サイト+運営発表) / Villa LUAR(TOMARIBI+楽天提供情報)"""
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
HEAD="""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
def load_parts(srcfile):
    src=open(BASE+srcfile,encoding='utf-8').read()
    return src[src.index('<header'):src.index('<main>')], src[src.index('</main>')+len('</main>'):]
KH, KF = load_parts('hotel/fav-lux-nagasaki.html')
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
FACILITIES=[
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='coral-resort-atsuhama', name='CORAL RESORT atsuhama（兵庫・洲本市厚浜）',
  title='CORAL RESORT atsuhama｜厚浜の24時間滞在型リゾート、ヴィラ全4ルームに専用サウナとプール・ジャグジー、共用BAR&POOLは翌11時まで',
  desc='兵庫県洲本市中川原町厚浜のCORAL RESORT atsuhama。公式サイトで、ヴィラスタイル2棟4ルームの全てに専用サウナ・プライベートプール・ジャグジー付きバスルームがあり、共用施設CORAL BAR & POOLが当日11時から翌日11時まで使える24時間滞在型であることを確認。',
  addr='兵庫県洲本市中川原町厚浜751',
  spec=[('対象','ヴィラスタイル2棟4ルーム（SANGO 1F／HOSHI 2F／NAMI 1F／SORA 2F）がサウナ付きの対象。ほかにコンドミニアムスタイルのスイートがあり、全6室'),('サウナ種別','ヴィラ各ルームに専用サウナ。SANGOは「本格サウナ」、SORAは屋外サウナと公式の客室ページが案内する。形式・熱源の詳細は確認中'),('セルフロウリュ','公式サイトにロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は公式サイトで確認できず確認中。共用施設CORAL POOL（宿泊者専用プール）が公式に案内されている'),('滞在の形','共用施設CORAL BAR & POOLは宿泊当日11時から翌日11時まで利用可（公式サイト）。チェックイン15:00〜19:00／チェックアウト11:00（一休.comの施設情報）'),('食事','夕食は淡路牛のBBQ食材ケータリング／淡路牛のすき焼きセットから選択、朝食はモーニングセットを提供（公式サイト）'),('所在地・アクセス','兵庫県洲本市中川原町厚浜751。神戸から約60分・大阪から約90分（公式サイト）。津名一宮ICから約15分、淡路島中央ICから約11分（一休.com）'),('公式確認日',DATE+'（公式サイト coral-resort.jp で確認）')],
  conclusion='CORAL RESORT atsuhamaは、洲本市・厚浜の海沿いにある<strong>24時間滞在型のリゾート</strong>です。サウナ付きなのはヴィラスタイルの4ルームで、各ルームに専用サウナとプライベートプール、ジャグジー付きのバスルームが付きます。共用のBARとプールは到着日の11時から翌11時まで開いているので、チェックイン前から滞在が始まる作りです。',
  reasons=[('チェックインの前から、もう滞在が始まっている。','共用施設は当日11時から使えます。部屋に入れる15時を待たずに、プールとBARで島時間に入れるのがこの宿の組み立てです。'),('ヴィラは「フロア貸し」で4タイプ。','1FのSANGO・NAMI、2FのHOSHI・SORAと、階と向きで4ルームに分かれます。SORAだけサウナが屋外設置で、同じ施設でも熱の入り方の景色が違います。'),('夕食の選択肢が「肉の調理法」で分かれる。','淡路牛のBBQケータリングか、すき焼きセットか。海沿いのヴィラでBBQは定番ですが、冬の夜にすき焼きへ寄せられるのは厚浜のこの規模ならではです。')],
  notes=['サウナ付きはヴィラスタイルの4ルームです。コンドミニアムスタイルのスイート側のサウナは共用施設側の扱いになるため、部屋で入りたい人はヴィラのルーム名で予約してください。','ロウリュ・水風呂・サウナの形式は公式サイトで確認できませんでした。必要な人は予約前に施設へ確認してください。','価格は公式サイトで対象ルームの価格を確認できなかったため、バッジ・価格表示は付けていません。'],
  related=[('lentement-awaji.html','Lentement suite-villa AWAJI（兵庫・洲本市由良）'),('hous-agal-awaji.html','HOUS_AGAL Beach Club & Villa 淡路（兵庫・洲本市由良）'),('scene88-awaji.html','淡路プライベートヴィラ SCENE88 -シーン88-（兵庫・淡路市佐野）')],
  extra='厚浜は洲本の市街から海沿いに少し入った集落で、島の東海岸のヴィラ群（由良・釜口）とは客層の組み立てが違います。こちらは「施設全体を24時間使う」リゾート型で、棟を借り切る一棟貸し型ではありません。大人数のグループで、共用施設の賑わいも含めて楽しむ日に向きます。',
  official='https://coral-resort.jp/atsuhama/（公式サイト）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='villa-virgin-valley-awaji', name='美食とオリーブの宿 ヴィラバージンバレー淡路（兵庫・淡路市楠本）',
  title='ヴィラバージンバレー淡路｜3,500本のオリーブ園の中の4棟、全棟にプライベートプールとロウリュ専用サウナ、うち2棟は愛犬可・2026年7月開業',
  desc='兵庫県淡路市楠本の美食とオリーブの宿 ヴィラバージンバレー淡路。運営会社の公式ページで、関西地方最大級の自社オリーブ園（3,500本）の中の全4棟にプライベートプールとロウリュを楽しめる専用サウナがあり、ロウリュアロマにオリーブを使うことを確認。2026年7月開業。',
  addr='兵庫県淡路市楠本2905番15',
  spec=[('対象','独立したヴィラ全4棟が対象。各棟に専用サウナとプライベートプール、プライベートガーデン'),('サウナ種別','各棟の専用サウナ。形式（バレル等）の明記は運営ページで確認できず確認中'),('セルフロウリュ','可。ロウリュ用のアロマはオリーブ（各棟の体験として「ロウリュアロマオリーブ」を用意、運営会社の公式ページ）'),('水風呂','専用水風呂の明記は運営ページで確認できず確認中。冷却はプライベートプールが案内されている'),('客室','全4棟のうち2棟は愛犬と泊まれるドッグフレンドリーヴィラ（庭と室内はリードフリー、愛犬用アメニティあり）。食事はミシュラン12年連続星獲得シェフ監修のコース（運営ページ）'),('開業','2026年7月開業（運営会社の発表）'),('所在地・アクセス','兵庫県淡路市楠本2905番15。チェックインは園内のレストラン「ビストロカラト Virgin Valley 淡路島」で受付。大磯港／淡路ICのバス停への送迎は13時〜14時の迎えのみ（運営ページ）'),('公式確認日',DATE+'（運営会社ブッキングリゾートの公式施設ページ villa.awaji-domeglamping.com で確認）')],
  conclusion='ヴィラバージンバレー淡路は、淡路市楠本の<strong>オリーブ園の中に立つ4棟のヴィラ</strong>です。全棟にプライベートプールと専用サウナがあり、ロウリュのアロマは園のオリーブ。サウナの香りまで土地の産物で閉じる宿は、淡路島の掲載でもここだけです。',
  reasons=[('ロウリュの香りが「オリーブ」という固有性。','アロマ水の選択肢は宿ごとに違いますが、ここは自社園のオリーブがそのまま体験になっています。ウェルカムオリーブ茶とオイルの試飲まで、棟の体験が全部オリーブでつながります。'),('食事がサウナと並ぶ主役。','監修はミシュラン12年連続で星を獲得した唐渡シェフで、淡路島産の食材と自家農園の野菜を使うコースです。サウナ目的だけで来ると、夕食のほうが記憶に残る可能性があります。'),('犬と入れる棟が2棟ある。','ドッグフレンドリー棟は庭も室内もリードフリー。犬連れでプールとサウナまで付く一棟は、島内でも数が限られます。')],
  notes=['水風呂とサウナの形式は運営ページで確認できませんでした。プールで冷ます前提で考えてください。','定員とチェックイン／アウト時刻は運営ページのトップで確認できなかったため、予約画面で確認してください。','価格は対象棟の公式価格を確認できなかったため、バッジ・価格表示は付けていません。'],
  related=[('scene88-awaji.html','淡路プライベートヴィラ SCENE88 -シーン88-（兵庫・淡路市佐野）'),('kamome-pool-house.html','KAMOME SLOW HOTEL POOL HOUSE（兵庫・淡路市郡家）'),('sanu-awajishima-1st.html','SANU 2nd Home 淡路島1st（兵庫・淡路市生穂）')],
  extra='楠本は淡路市の内陸寄りで、海沿いの棟が並ぶ淡路島のヴィラ群の中では珍しく「畑と園」が景色の中心です。同じ楠本にはVilla Mon Temps AWAJI（未掲載・客室内サウナは一部ルーム）もあり、北部の内陸エリアに高価格帯の一棟貸しが集まり始めています。海ではなく緑で選ぶ日の候補です。',
  official='https://villa.awaji-domeglamping.com/（運営会社の公式施設ページ）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='lentement-awaji', name='Lentement suite-villa AWAJI（兵庫・洲本市由良）',
  title='Lentement suite-villa AWAJI｜由良の1日1組、独立型サウナルームに最新HARVIAと岩盤浴、船で着けるプライベート桟橋付き',
  desc='兵庫県洲本市由良町由良のLentement suite-villa AWAJI。TOMARIBIと一休.comの施設情報で、1日1組限定の一棟貸し（最大6名）に、最新HARVIAサウナを備えた独立型サウナルームと岩盤浴、室内ジャグジーがあり、船が横付けできるプライベート桟橋を持つことを確認。2023年12月開業。',
  addr='兵庫県洲本市由良町由良2451-1',
  spec=[('対象','一棟貸し全1棟（1日1組・最大6名）。敷地989㎡・建物195㎡の2LDK'),('サウナ種別','独立型のサウナルームに最新HARVIAのサウナ（施設情報）。母屋と別棟のサウナ専用空間'),('セルフロウリュ','可（一休.comの施設情報に「最新のHARVIAサウナでセルフロウリュ」と記載）'),('水風呂','専用水風呂の明記は施設情報で確認できず確認中。室内ジャグジーが案内されている'),('客室','岩盤浴（リラクゼーションロック）、室内ジャグジー、アウトドアリビング、キッチン、ランドリールーム。プライベート桟橋があり、クルーズチェックインに対応（施設情報）'),('所在地・アクセス','兵庫県洲本市由良町由良2451-1。洲本ICから車で約30分（NAVITIME掲載の施設情報）。チェックイン15:00〜19:00／チェックアウト11:00、延長は1時間5,000円（一休.com）'),('開業','2023年12月開業（TOMARIBIの施設情報）'),('公式確認日',DATE+'（TOMARIBIと一休.comの施設情報で確認。独立した公式サイトは確認できず、予約は掲載チャネル経由）')],
  conclusion='Lentement suite-villa AWAJIは、洲本市・由良の海岸に立つ<strong>1日1組だけの一棟貸し</strong>です。サウナは母屋の中ではなく独立したサウナルームで、中身は最新のHARVIA。敷地には船を着けられる桟橋まであり、到着の仕方から普通のヴィラと違います。',
  reasons=[('サウナが「専用の建物」になっている。','客室の片隅や庭のバレルではなく、独立型のサウナルームです。HARVIAの最新設備でセルフロウリュまでできて、岩盤浴も同じ敷地にあります。温浴だけを目的に組める一棟です。'),('クルーズチェックインという到着方法。','プライベート桟橋に船を横付けできます。車の到着が前提の淡路島の宿の中で、海から入る選択肢があるのはこの棟だけです（要事前相談）。'),('連泊の作りが最初から入っている。','キッチンとランドリールームまで揃い、施設情報も連泊向きと案内します。1泊で帰るには設備が過剰で、2泊目にサウナの時間割がゆっくりになるタイプです。')],
  notes=['独立した公式サイトは見つからなかったため、確認元はTOMARIBIと一休.comの施設情報です。最新の設備・条件は予約前に掲載チャネルで再確認してください。','水風呂は施設情報で確認できませんでした。必要な人は予約前に施設へ確認してください。','価格は掲載チャネルのプラン価格のため、バッジ・価格表示は付けていません（一休.comでは2名196,000円〜のプラン表示あり）。'],
  related=[('coral-resort-atsuhama.html','CORAL RESORT atsuhama（兵庫・洲本市厚浜）'),('hous-agal-awaji.html','HOUS_AGAL Beach Club & Villa 淡路（兵庫・洲本市由良）'),('yudo-awaji.html','みけつくに淡路島 湯導-yudo-（兵庫・南あわじ）')],
  extra='由良は洲本の南の港町で、同じ由良のHOUS_AGALが「海まで数歩の2棟型」なのに対して、こちらは1組だけを受け入れる大きな1棟です。敷地989㎡という数字は淡路島の一棟貸しでも最大級の部類で、人数よりも「空間の余り」で選ぶ宿です。',
  official='https://www.ikyu.com/00051756/（一休.comの施設ページ）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='scene88-awaji', name='淡路プライベートヴィラ SCENE88 -シーン88-（兵庫・淡路市佐野）',
  title='SCENE88 -シーン88-｜淡路市佐野の1日1組、プールサイドのバレルサウナは24時間セルフロウリュ可、プールが水風呂代わり・2026年GW開業',
  desc='兵庫県淡路市佐野の淡路プライベートヴィラ SCENE88 -シーン88-。公式サイトと運営会社の発表で、1日1組限定の一棟貸し（最大6名）に、24時間使える専用バレルサウナ（セルフロウリュ可）と中庭のプライベートプール、屋外温水ジャグジーがあることを確認。2026年ゴールデンウィーク開業。',
  addr='兵庫県淡路市佐野688-11',
  spec=[('対象','一棟貸し全1棟（1日1組・最大6名、寝室2室）。建物に囲まれた中庭を独占する形'),('サウナ種別','プールサイドの専用バレルサウナ（公式サイト・発表）'),('セルフロウリュ','可。24時間いつでも利用できる（公式発表）'),('水風呂','専用水風呂ではなく、プライベートプールを水風呂代わりに利用できると公式発表が案内する'),('客室','中庭にプライベートプールと屋外温水ジャグジー（夜は水中照明）。食材の持ち込み自由で、キッチン設備と雨の日も使える屋外ウッドデッキのBBQスペースがある'),('開業','2026年ゴールデンウィークにグランドオープン（運営会社の発表）'),('所在地・アクセス','兵庫県淡路市佐野688-11。東浦ICから車で約15分、三ノ宮駅から車で約48分。チェックイン15:00／チェックアウト10:00（公式発表の連泊プラン内訳から）'),('公式確認日',DATE+'（公式サイト villa-awaji-resort.com と運営会社の発表で確認）')],
  conclusion='SCENE88は、淡路市佐野の海辺に2026年のゴールデンウィークに開業した<strong>1日1組のヴィラ</strong>です。プールサイドのバレルサウナは24時間・セルフロウリュ可で、温まったあとはプールへ入るのが公式の想定ルート。冷やす場所がプールであることを最初から設計に入れた宿です。',
  reasons=[('「プール＝水風呂」が公式の答えになっている。','専用水風呂がない宿では冷却が曖昧になりがちですが、ここは運営が「サウナ後の水風呂としても利用可能」と明言します。温水ジャグジーもあるので、冷・温の両方へ行けます。'),('サウナに利用時間の枠がない。','24時間いつでも、が公式の売りです。夜に着いてから1回、朝起きて1回という組み立てが、チェックイン15時・チェックアウト10時の中でも成立します。'),('食事は持ち込み前提の割り切り。','素泊まりで食材と飲み物は自由に持ち込み、備え付けコンロでBBQ。食事の時刻にサウナの予定を合わせなくて済みます。')],
  notes=['水風呂は専用設備ではなくプールです。水温は季節に左右されるため、真冬の冷却は外気浴とジャグジーとの組み合わせになります。','2026年開業の新しい施設で、運営会社のセール情報（2泊目70％OFF等）は期間限定です。料金は予約画面で確認してください。バッジ・価格表示は付けていません。'],
  related=[('villa-virgin-valley-awaji.html','美食とオリーブの宿 ヴィラバージンバレー淡路（兵庫・淡路市楠本）'),('ocean-bridge-awaji.html','Ocean Bridge Awaji（兵庫・淡路市岩屋）'),('marine-base-awaji.html','MARINE BASE AWAJI（兵庫・淡路市殿内）')],
  extra='佐野は淡路市の北部、東浦側の海沿いです。岩屋の2棟（Ocean Bridge／ジェイアイランド）が橋の眺めで押すのに対して、こちらは建物に囲まれた中庭の内向きの作り。島の北側で「外の景色より中の設備」で選ぶなら、この棟が先に来ます。',
  official='https://www.villa-awaji-resort.com/（公式サイト）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='villa-luar-awaji', name='Villa LUAR -ルアール-（兵庫・南あわじ市福良）',
  title='Villa LUAR｜福良湾を見下ろす高台の1日1組、プライベートプールとサウナにカラオケまで、民宿瀬登の食事が付く一棟貸し・2024年開業',
  desc='兵庫県南あわじ市福良のVilla LUAR -ルアール-。TOMARIBIと楽天トラベルの施設提供情報で、福良湾を見下ろす高台の1日1組限定の一棟貸し（最大6名）に、プライベートプールとサウナ、カラオケ、BBQ設備があることを確認。2024年開業、民宿瀬登を併設。',
  addr='兵庫県南あわじ市福良丙772-24',
  spec=[('対象','一棟貸し全1棟（1日1組・最大6名）'),('サウナ種別','棟専用のサウナ。形式は施設提供情報で確認できず確認中'),('セルフロウリュ','施設提供情報にロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は確認できず確認中。プライベートプールがある'),('客室','カラオケルーム、BBQ設備、テラス。民宿「瀬登」を併設し、夏は鱧・冬はふぐなど淡路島の食材の食事が案内されている（施設提供情報）'),('開業','2024年開業（TOMARIBIの施設情報）'),('所在地・アクセス','兵庫県南あわじ市福良丙772-24。福良湾を見下ろす高台。うずしおクルーズの発着する福良港のエリア'),('公式確認日',DATE+'（TOMARIBIと楽天トラベルの施設提供情報で確認。独立した公式サイトは確認できず、予約は掲載チャネル経由）')],
  conclusion='Villa LUARは、南あわじ市・福良の高台にある<strong>1日1組の一棟貸し</strong>です。プライベートプールとサウナに加えてカラオケまで棟の中にあり、食事は併設の民宿・瀬登が受け持ちます。「静かにととのう」より「大人数で賑やかに使う」側のヴィラです。',
  reasons=[('食事の心配を民宿が引き受ける。','一棟貸しは自炊か持ち込みが前提のことが多い中で、ここは民宿瀬登が併設され、鱧やふぐといった福良の食材が食事に出ます。サウナのあとの夕食を自分たちで作らなくて済むのは、グループ旅行では効きます。'),('カラオケがある一棟は島の南では少数。','プールとサウナにカラオケまで揃うと、夜の時間の使い道が棟の中で完結します。福良の街から上がった高台で、周りを気にせず声を出せる立地です。'),('福良湾の眺めが滞在の背景。','うずしおクルーズの港町・福良を眼下に見る高台です。鳴門の渦潮観光と組み合わせる拠点にもなります。')],
  notes=['独立した公式サイトは見つからなかったため、確認元はTOMARIBIと楽天トラベルの施設提供情報です。最新の設備・条件は予約前に掲載チャネルで再確認してください。','サウナの形式・ロウリュ・水風呂は確認できませんでした。サウナの作りで選ぶ人は、予約前に施設へ直接確認してください。','価格は掲載チャネルのプラン価格のため、バッジ・価格表示は付けていません。'],
  related=[('yudo-awaji.html','みけつくに淡路島 湯導-yudo-（兵庫・南あわじ）'),('taniike-so.html','Private Pool & Sauna Villa TANIIKE SO -谷池荘-（兵庫・南あわじ）'),('awana-awaji.html','淡凪 -Awana-（兵庫・南あわじ）')],
  extra='福良は島の南西の港町で、南あわじの掲載はこれまで松帆の湯導や津井の谷池荘など「静かな一棟」が中心でした。LUARはカラオケと民宿の食事が付く、賑やかさ側の1棟です。同じ南あわじでも、誰と行くかで選ぶ棟がはっきり分かれます。',
  official='https://tomaribi.jp/（TOMARIBIの施設ページ）'),
]
AREA_ROWS={
 'coral-resort-atsuhama':'<tr><td><a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>（兵庫・洲本市厚浜）</td><td>ヴィラ各ルームの専用サウナ</td><td>本格サウナ／屋外サウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/coral-resort-atsuhama.html">詳細と予約状況</a></td></tr>',
 'villa-virgin-valley-awaji':'<tr><td><a href="../hotel/villa-virgin-valley-awaji.html">美食とオリーブの宿 ヴィラバージンバレー淡路</a>（兵庫・淡路市楠本）</td><td>各棟の専用サウナ</td><td>専用サウナ</td><td>ロウリュ可（オリーブアロマ）</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/villa-virgin-valley-awaji.html">詳細と予約状況</a></td></tr>',
 'lentement-awaji':'<tr><td><a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>（兵庫・洲本市由良）</td><td>独立型サウナルーム</td><td>HARVIAサウナ</td><td>セルフロウリュ可</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/lentement-awaji.html">詳細と予約状況</a></td></tr>',
 'scene88-awaji':'<tr><td><a href="../hotel/scene88-awaji.html">淡路プライベートヴィラ SCENE88 -シーン88-</a>（兵庫・淡路市佐野）</td><td>一棟貸しのバレルサウナ</td><td>バレルサウナ（24時間）</td><td>セルフロウリュ可</td><td>プールで代用</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/scene88-awaji.html">詳細と予約状況</a></td></tr>',
 'villa-luar-awaji':'<tr><td><a href="../hotel/villa-luar-awaji.html">Villa LUAR -ルアール-</a>（兵庫・南あわじ市福良）</td><td>一棟貸しの専用サウナ</td><td>専用サウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/villa-luar-awaji.html">詳細と予約状況</a></td></tr>',
}
INDEX_CARDS={
 'coral-resort-atsuhama':'<div class="card"><span class="badge">兵庫・洲本市厚浜</span><h3><a href="hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a></h3><p>24時間滞在型リゾート。ヴィラ全4ルームに専用サウナとプール、共用BAR&POOLは翌11時まで。</p><div class="spec-chips"><span class="spec-chip">ヴィラ全室サウナ付き</span><span class="spec-chip">24時間滞在型</span></div></div>',
 'villa-virgin-valley-awaji':'<div class="card"><span class="badge">兵庫・淡路市楠本</span><h3><a href="hotel/villa-virgin-valley-awaji.html">美食とオリーブの宿 ヴィラバージンバレー淡路</a></h3><p>3,500本のオリーブ園の中の4棟。全棟プールとロウリュ専用サウナ、香りは園のオリーブ。</p><div class="spec-chips"><span class="spec-chip">全4棟</span><span class="spec-chip">2棟は愛犬可</span></div></div>',
 'lentement-awaji':'<div class="card"><span class="badge">兵庫・洲本市由良</span><h3><a href="hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a></h3><p>1日1組・敷地989㎡。独立型サウナルームに最新HARVIA、船で着ける桟橋付き。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">最大6名</span></div></div>',
 'scene88-awaji':'<div class="card"><span class="badge">兵庫・淡路市佐野</span><h3><a href="hotel/scene88-awaji.html">淡路プライベートヴィラ SCENE88 -シーン88-</a></h3><p>1日1組の中庭ヴィラ。バレルサウナは24時間セルフロウリュ可、プールが水風呂代わり。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">最大6名</span></div></div>',
 'villa-luar-awaji':'<div class="card"><span class="badge">兵庫・南あわじ市福良</span><h3><a href="hotel/villa-luar-awaji.html">Villa LUAR -ルアール-</a></h3><p>福良湾を見下ろす高台の1日1組。プールとサウナにカラオケ、食事は併設の民宿瀬登。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">最大6名</span></div></div>',
}
INDEX_ROWS={
 'coral-resort-atsuhama':'<tr><td><a href="hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a></td><td>兵庫・洲本市厚浜</td><td>ヴィラ各ルームの専用サウナ</td><td>本格サウナ／屋外サウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/coral-resort-atsuhama.html">詳細と予約状況</a></td></tr>',
 'villa-virgin-valley-awaji':'<tr><td><a href="hotel/villa-virgin-valley-awaji.html">美食とオリーブの宿 ヴィラバージンバレー淡路</a></td><td>兵庫・淡路市楠本</td><td>各棟の専用サウナ</td><td>専用サウナ</td><td>ロウリュ可</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/villa-virgin-valley-awaji.html">詳細と予約状況</a></td></tr>',
 'lentement-awaji':'<tr><td><a href="hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a></td><td>兵庫・洲本市由良</td><td>独立型サウナルーム</td><td>HARVIAサウナ</td><td>セルフロウリュ可</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/lentement-awaji.html">詳細と予約状況</a></td></tr>',
 'scene88-awaji':'<tr><td><a href="hotel/scene88-awaji.html">淡路プライベートヴィラ SCENE88 -シーン88-</a></td><td>兵庫・淡路市佐野</td><td>一棟貸しのバレルサウナ</td><td>バレルサウナ（24時間）</td><td>セルフロウリュ可</td><td>プールで代用</td><td><span class="price-na">確認中</span></td><td><a href="hotel/scene88-awaji.html">詳細と予約状況</a></td></tr>',
 'villa-luar-awaji':'<tr><td><a href="hotel/villa-luar-awaji.html">Villa LUAR -ルアール-</a></td><td>兵庫・南あわじ市福良</td><td>一棟貸しの専用サウナ</td><td>専用サウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/villa-luar-awaji.html">詳細と予約状況</a></td></tr>',
}
for f in FACILITIES:
    slug=f['slug']; name=f['name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name,"url":f"https://saunaoyado.com/hotel/{slug}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":f"{f['area_name']}の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":name,"item":f"https://saunaoyado.com/hotel/{slug}.html"}]},ensure_ascii=False)
    spec_html=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons_html=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes_html=''.join(f'<li>{n}</li>' for n in f['notes'])
    related_html=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{f['area']}.html">{f['area_name']}の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{f['conclusion']}</p>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec_html}</table>
<h2>サウナまわりの魅力</h2>
<ol>
{reasons_html}
</ol>
<h2>注意点</h2>
<ul class="check">{notes_html}</ul>
{CTA}
<h2>同じエリアのサウナ付き客室</h2><ul>{related_html}</ul><h2>スペックから読み解く滞在のポイント</h2>
<p>{f['extra']}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{f['area']}.html">{f['area_name']}の客室サウナ付きホテル一覧</a></li>
<li><a href="../articles/awaji-sauna-rooms.html">淡路島でサウナ付きの宿を選ぶ</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+f['header']+main+f['footer']
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)

# area/kansai: rows + ItemList + count (once)
p=BASE+'area/kansai.html'
s=open(p,encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']
    assert slug not in s
    s=s.replace('</table>', AREA_ROWS[slug]+'</table>',1)
    m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
    items=m.group(1)
    pos=items.count('"ListItem"')+1
    new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "{f["name"].split("（")[0]}", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
    s=s[:m.start(1)]+items+new_item+s[m.end(1):]
assert '47軒' in s
s=s.replace('47軒','52軒',1)
open(p,'w',encoding='utf-8').write(s)
print('updated area/kansai.html')

# index: cards + compare rows + counts
idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']
    assert slug not in idx
    ca=idx.index('<h3><a href="hotel/kamome-pool-house.html">')
    cs=idx.rindex('<div class="card">',0,ca)
    idx=idx[:cs]+INDEX_CARDS[slug]+'\n'+idx[cs:]
    krow_end=idx.index('</tr>', idx.index('hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a></td>'))+len('</tr>')
    idx=idx[:krow_end]+'\n'+INDEX_ROWS[slug]+idx[krow_end:]
for old,new in [('全国234軒（個別ページ233軒＋補欠掲載1軒）','全国239軒（個別ページ238軒＋補欠掲載1軒）'),('全233軒（＋補欠掲載1軒）','全238軒（＋補欠掲載1軒）'),('233軒中43軒','238軒中43軒'),('関西地方47軒を','関西地方52軒を')]:
    assert old in idx, old
    idx=idx.replace(old,new,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('updated index.html')

# kansai article counts
p=BASE+'articles/kansai-sauna-rooms.html'
s=open(p,encoding='utf-8').read()
n=s.count('47軒')
s=s.replace('47軒','52軒')
open(p,'w',encoding='utf-8').write(s)
print('updated kansai article counts x',n)

# awaji article: 2 sections before 選び方
p=BASE+'articles/awaji-sauna-rooms.html'
s=open(p,encoding='utf-8').read()
anchor='<h2>選び方: 島の「どこ」と「誰と」で決める</h2>'
assert anchor in s
new_sections="""<h2>洲本・厚浜と由良: 24時間型リゾートと、桟橋のある1組貸し</h2>
<p>洲本の厚浜にある<a href="../hotel/coral-resort-atsuhama.html">CORAL RESORT atsuhama</a>は、ヴィラスタイルの全4ルームに専用サウナとプライベートプールが付くリゾート型です。共用のBARとプールが到着日の11時から翌11時まで開く「24時間滞在型」で、チェックイン前から滞在が始まります。同じ洲本でも由良の<a href="../hotel/lentement-awaji.html">Lentement suite-villa AWAJI</a>は正反対で、1日1組・敷地989㎡の一棟に、独立型のサウナルーム（最新HARVIA）と船を着けられる桟橋を持つ静かな型。洲本では「施設全体を使う日」と「棟を独占する日」で選ぶ宿が分かれます。</p>
<h2>楠本・佐野・福良: 2024〜2026年に開業した3棟</h2>
<p>島の北の内陸・楠本には、2026年7月に開業した<a href="../hotel/villa-virgin-valley-awaji.html">ヴィラバージンバレー淡路</a>があります。3,500本のオリーブ園の中の4棟で、全棟にプールとロウリュ専用サウナ、ロウリュのアロマは園のオリーブです。北部の海側・佐野の<a href="../hotel/scene88-awaji.html">SCENE88</a>は2026年GW開業の1日1組で、バレルサウナは24時間セルフロウリュ可、プールを水風呂代わりに使う設計。島の南西・福良の<a href="../hotel/villa-luar-awaji.html">Villa LUAR</a>は2024年開業で、プールとサウナにカラオケまで入り、食事は併設の民宿瀬登が受け持ちます。新しさで並べると、島の掲載はこの3年で開いた棟が厚くなりました。</p>
"""
s=s.replace(anchor, new_sections+anchor,1)
open(p,'w',encoding='utf-8').write(s)
print('updated awaji article')

# sitemap
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{f["slug"]}.html</loc><lastmod>2026-12-06</lastmod></url>\n' for f in FACILITIES)
assert 'coral-resort-atsuhama' not in sm
sm=sm.replace('</urlset>', add+'</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('updated sitemap.xml')
print('done')
