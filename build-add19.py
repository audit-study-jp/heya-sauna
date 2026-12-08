#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第19便: 見送り再確認3軒解消＋新規1軒
TANIIKE SO(公式サイト本体) / Ocean Bridge Awaji(楽天施設提供情報) / MARINE BASE AWAJI(一休施設ページ) / ジェイアイランド(楽天施設提供情報)"""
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
  slug='taniike-so', name='Private Pool & Sauna Villa TANIIKE SO -谷池荘-（兵庫・南あわじ）',
  title='谷池荘 TANIIKE SO｜南あわじ・津井の一棟貸し、21㎡級の大型プールと本格サウナ、キッズルーム付き最大8名・2026年4月開業',
  desc='兵庫県南あわじ市津井のPrivate Pool & Sauna Villa TANIIKE SO -谷池荘-。公式サイトで、2026年4月に開業した一棟貸しヴィラ（最大8名・4ベッドルーム）に、大型プライベートプールと敷地内の本格サウナ、キッズルームがあることを確認。海水浴場まで車で約7分。公式サイトで確認。',
  addr='兵庫県南あわじ市津井1645-1',
  spec=[('対象','一棟貸し全1棟（最大8名）。敷地内に棟専用のサウナと大型プライベートプール、屋外シャワー'),('サウナ種別','敷地内の本格サウナ。公式サイトは「広々とした本格サウナ」と案内し、形式（バレル等）や熱源の詳細は公式で確認できず確認中'),('セルフロウリュ','公式サイトにロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は公式サイトで確認できず確認中。冷ます手段はプールと屋外シャワーが公式に案内されている'),('客室','4ベッドルーム・最大8名。ヴィラでは珍しいキッズルーム、アイランドキッチン（IHコンロ・冷蔵庫）。テラスのBBQは備え付けのガスグリルのみ使用可（火器類の持ち込み禁止、食材の提供なし）'),('開業','2026年4月開業（公式サイト）'),('所在地・アクセス','兵庫県南あわじ市津井1645-1。最寄りの海水浴場まで車で約7分、西淡三原ICから車で約15分。敷地は塀に囲われ、駐車場では21時まで花火可（公式サイト）'),('公式確認日',DATE+'（公式サイト awaji-pool-villa.com で確認）')],
  conclusion='谷池荘は、南あわじ・津井に2026年4月に開業した<strong>一棟貸しのヴィラ</strong>です。主役はテラスの大型プールで、その脇に「広々とした本格サウナ」が付きます。塀に囲われた敷地なので、プールもサウナも同行者だけ。水風呂の有無は公式に出ていないので、冷まし方はプールと屋外シャワーが前提の宿です。',
  reasons=[('プールとサウナが、どちらも「ついで」ではない。','公式サイトの魅力の並びは、プールとサウナが別々の項目で大きく扱われています。海水浴場まで車で7分の立地で、海・プール・サウナの3つを敷地と周辺で回せます。'),('キッズルームがある一棟貸しは、島の南では珍しい。','小さな子どもが天候を気にせず遊べる部屋が棟の中にあります。大人がサウナに入る交代の時間も、子どもの居場所に困りません。'),('BBQは「ガスグリルだけ」という割り切り。','火器の持ち込みは禁止で、使うのは備え付けのガスグリル。食材の提供もありません。炭の準備と片付けがない分、夕方の時間をプールとサウナに寄せられます。')],
  notes=['サウナの形式・熱源・ロウリュ・水風呂は公式サイトで確認できませんでした。サウナの作りで選ぶ人は、予約前に施設へ直接確認してください。','食材の提供はありません。BBQは持ち込み食材＋備え付けガスグリルが前提です。','価格は公式サイトで確認できなかったため、バッジ・価格表示は付けていません。予約画面で確認してください。'],
  related=[('yudo-awaji.html','みけつくに淡路島 湯導-yudo-（兵庫・南あわじ）'),('awana-awaji.html','淡凪 -Awana-（兵庫・南あわじ）'),('hotel-anaga-totonou.html','HOTEL ANAGA「TOTONOUスイート ～澄～」（兵庫・南あわじ）')],
  extra='南あわじの掲載は、湯導-yudo-の「サウナ主役・24時間型」と、ホテルアナガの「1室限定の客室型」が中心でした。谷池荘はプール主役でサウナも本格、という順番が逆の棟です。子ども連れのグループで、昼はプール、夕方にサウナ、という組み立てがしやすい立地（海水浴場まで車7分）まで含めて、南側の選択肢が1つ増えました。',
  official='https://www.awaji-pool-villa.com/（公式サイト）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='ocean-bridge-awaji', name='Ocean Bridge Awaji（兵庫・淡路市岩屋）',
  title='Ocean Bridge Awaji｜明石海峡大橋の前の1棟貸し、ヒノキのバレルサウナと水風呂、岩屋温泉の配湯・1日2組',
  desc='兵庫県淡路市岩屋のOcean Bridge Awaji。楽天トラベルの施設ページ（施設提供情報）で、1棟貸しヴィラ2棟（1日2組・最大8名）に、ジャグジー付きプールとバレルサウナ、水風呂、岩屋温泉の配湯があることを確認。明石海峡大橋を目の前に望む岩屋の高台。',
  addr='兵庫県淡路市岩屋3608-3',
  spec=[('対象','1棟貸しヴィラ2棟（A棟・B棟、1日2組・最大8名）。各棟に専用のプール・サウナ'),('サウナ種別','バレルサウナ。施設の掲載文では国産ヒノキ製で、明石海峡大橋を望む位置にある'),('セルフロウリュ','施設ページにロウリュ可否の明記なし（確認中）'),('水風呂','あり（楽天トラベルの施設ページに「ジャグジー付プール、バレルサウナ、水風呂、屋根付きBBQスペース、キッチン」と記載）'),('浴室','ラドンを含む岩屋温泉の配湯（施設ページ）'),('客室','寝室2室の1棟貸し。セルフチェックインで、玄関の電子錠番号は予約後に施設からメールで案内される。プールは加温なし、利用時は水着・サウナ着用（施設ページ）'),('所在地・アクセス','兵庫県淡路市岩屋3608-3。新神戸駅から車で約40分、梅田駅から車で約1時間10分（楽天トラベル）。チェックイン／チェックアウトは棟・プランにより異なるため予約画面で確認'),('公式確認日',DATE+'（楽天トラベルの施設ページ＝施設提供情報で確認。独立した公式サイトは確認できず、予約は楽天トラベル等の掲載チャネル経由）')],
  conclusion='Ocean Bridge Awajiは、淡路島の入口・岩屋で<strong>明石海峡大橋を正面に見る1棟貸し</strong>です。ジャグジー付きプール、ヒノキのバレルサウナ、水風呂まで棟に揃い、風呂には岩屋温泉が配湯されます。サウナ→水風呂→温泉という3段が、橋を見ながら回る宿です。',
  reasons=[('水風呂まで公式に揃っている。','バレルサウナだけでなく水風呂の記載が施設ページにあります。プールで代用するのではなく、冷ます場所が設備として用意されている点が、岩屋エリアの1棟貸しでは貴重です。'),('締めが温泉、という順番。','サウナと水風呂のあとに、ラドンを含む岩屋温泉の湯に入れます。熱→冷→湯の全部が棟の中で閉じる作りは、淡路島の掲載でも少数です。'),('橋の夜景が、滞在の背景になる。','全室オーシャンビューで、夜はライトアップされた明石海峡大橋が見えます（施設ページ）。サウナの外気浴の景色まで含めて、岩屋という場所の取り分です。')],
  notes=['独立した公式サイトは見つからなかったため、確認元は楽天トラベルの施設提供情報です。最新の設備・条件は予約前に同ページで再確認してください。','チェックイン／チェックアウト時刻は棟とプランで異なります（施設ページのプランごとに表示）。','プールは加温されていません。冬場のプール利用は前提にしないでください。','価格は公式確認の対象客室価格が取れなかったため、バッジ・価格表示は付けていません。'],
  related=[('j-island-awaji.html','プライベートヴィラAWAJI ジェイアイランド（兵庫・淡路市岩屋）'),('marine-base-awaji.html','MARINE BASE AWAJI（兵庫・淡路市）'),('sanu-awajishima-1st.html','SANU 2nd Home 淡路島1st（兵庫・淡路市）')],
  extra='岩屋は淡路島の玄関口で、橋を渡って最初のエリアです。同じ岩屋のジェイアイランドとは連絡先の電話番号が同じで、運営が近い関係にあるとみられます（楽天トラベルの施設ページ表記）。2棟とも「プール＋バレルサウナ」型ですが、こちらは水風呂と温泉の配湯まで揃う点が違います。',
  official='https://travel.rakuten.com/phl/en-us/hotel_info_item/cnt_japan/sub_hyogo_prefecture/cty_awaji_city/10123457305989/（楽天トラベルの施設ページ）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='marine-base-awaji', name='MARINE BASE AWAJI（兵庫・淡路市）',
  title='MARINE BASE AWAJI｜瀬戸内海の前の1棟貸し、中庭のバレルサウナとBBQ、2〜6名・チェックアウト10時30分',
  desc='兵庫県淡路市殿内のMARINE BASE AWAJI。一休.comの施設ページで、海岸の目の前の一棟貸し（2〜6名・全1棟）の中庭にバレルサウナがあり、BBQ設備とキッチンを備えることを確認。チェックイン15時〜18時、チェックアウト10時30分。',
  addr='兵庫県淡路市殿内410-8',
  spec=[('対象','一棟貸し全1棟（2〜6名）。中庭に棟専用のバレルサウナ'),('サウナ種別','中庭のバレルサウナ（一休.comの施設ページに「courtyard features a barrel sauna」と記載）'),('セルフロウリュ','施設ページにロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は施設ページで確認できず確認中'),('客室','カリフォルニア西海岸をイメージした一棟。広いバルコニーから瀬戸内海を一望し、屋外テーブルスペースでBBQ。キッチン・洗濯機付き、食事の提供なし（施設ページ）'),('所在地・アクセス','兵庫県淡路市殿内410-8。海岸が目の前で、ビーチへのアクセスが良い立地（施設ページ）。チェックイン15:00〜18:00／チェックアウト10:30。スタッフ常駐なし（到着時に鍵渡しと説明）'),('公式確認日',DATE+'（一休.comの施設ページ＝施設提供情報で確認。独立した公式サイトは確認できず、予約は一休.com等の掲載チャネル経由）')],
  conclusion='MARINE BASE AWAJIは、淡路市殿内の海岸の前に建つ<strong>1棟だけの貸しヴィラ</strong>です。中庭にバレルサウナがあり、海で遊んだ体をそのまま熱で締められます。水風呂の案内は公式に出ていないので、クールダウンは海と外気浴が中心。海の近さで選ぶ宿です。',
  reasons=[('海まで「目の前」という距離。','施設ページは「プライベートビーチのように感じられる眺め」と書きます。盛り場から近い海ではなく、棟の前に海岸が広がるタイプで、サウナは海遊びの続きに置かれます。'),('チェックアウトが10時30分。','淡路島の1棟貸しは10時アウトが標準的な中で、こちらは10時30分。朝の海と朝サウナのどちらにも、30分の余白が効きます。'),('食事なし・キッチンありの割り切り。','食事の提供はなく、キッチンとBBQ設備で自分たちで組み立てます。サウナの時間割を食事の時刻に縛られない滞在向きです。')],
  notes=['独立した公式サイトは見つからなかったため、確認元は一休.comの施設提供情報です。最新の条件は予約前に同ページで再確認してください。','水風呂・ロウリュは施設ページで確認できませんでした。必要な人は予約前に施設へ確認してください。','スタッフは常駐していません。到着時の連絡方法（施設ページ記載の電話番号）を予約時に控えてください。','価格は掲載チャネルのプラン価格のため、バッジ・価格表示は付けていません。'],
  related=[('ocean-bridge-awaji.html','Ocean Bridge Awaji（兵庫・淡路市岩屋）'),('j-island-awaji.html','プライベートヴィラAWAJI ジェイアイランド（兵庫・淡路市岩屋）'),('kamome-pool-house.html','KAMOME SLOW HOTEL POOL HOUSE（兵庫・淡路市）')],
  extra='淡路市の掲載は、岩屋の橋ビュー型（Ocean Bridge／ジェイアイランド）と、生穂の拠点型（SANU）、郡家のプールハウス型が並んでいました。殿内はその中間で、海岸の目の前という立地そのものが売りの棟です。北淡エリアで「海の近さ」を最優先にするなら、この棟が先に来ます。',
  official='https://www.ikyu.com/en-us/00051711/（一休.comの施設ページ）'),
 dict(area='kansai', area_name='関西地方', header=KH, footer=KF,
  slug='j-island-awaji', name='プライベートヴィラAWAJI ジェイアイランド（兵庫・淡路市岩屋）',
  title='プライベートヴィラAWAJI ジェイアイランド｜岩屋の300㎡級1棟貸し、国産ヒノキのバレルサウナと深さ1.1mの大型プール',
  desc='兵庫県淡路市岩屋のプライベートヴィラAWAJI ジェイアイランド。楽天トラベルの施設ページ（施設提供情報）で、1棟貸しヴィラに屋外大型プール（深さ1.1m）と国産ヒノキのバレルサウナ、ジャグジー、冷暖房付きグラスガーデンのBBQスペースがあることを確認。寝室2室・クイーンベッド2台。',
  addr='兵庫県淡路市岩屋1825-3',
  spec=[('対象','1棟貸しヴィラ（最大8名）。棟専用の屋外プールとバレルサウナ'),('サウナ種別','国産ヒノキのバレル型サウナ（楽天トラベルの施設ページ）'),('セルフロウリュ','施設ページにロウリュ可否の明記なし（確認中）'),('水風呂','専用水風呂の明記は施設ページで確認できず確認中。冷却は深さ1.1mの大型プール（夜間はカラーライティング）とジャグジーが案内されている'),('客室','寝室2室（クイーンベッド2台）、シャワールーム。BBQは冷暖房付きのグラスガーデンで、プロ仕様のガスグリルを使う。プールは加温なし、利用時は水着・サウナ着用（施設ページ）'),('所在地・アクセス','兵庫県淡路市岩屋1825-3。明石海峡大橋と瀬戸内海を望む岩屋の高台。連絡先の電話番号は同じ岩屋のOcean Bridge Awajiと同一（楽天トラベルの施設ページ表記）'),('公式確認日',DATE+'（楽天トラベルの施設ページ＝施設提供情報で確認。独立した公式サイトは確認できず、予約は楽天トラベル等の掲載チャネル経由）')],
  conclusion='ジェイアイランドは、岩屋の高台にある<strong>プールの大きい1棟貸し</strong>です。深さ1.1mの屋外プールに国産ヒノキのバレルサウナ、ジャグジーまで庭に揃います。水風呂の専用設備は公式に出ていないので、サウナのあとはプールへ、という流れの宿です。',
  reasons=[('プールが「入れる深さ」で作られている。','深さ1.1mと施設ページに数字が出ています。足だけ浸かる浅いプールではなく、サウナ後の冷却にも体ごと入れる深さです。夜はカラーライティングで色が変わります。'),('BBQが天候に左右されない。','BBQスペースは冷暖房付きのグラスガーデン（ガラス張りの空間）です。雨の日も、冬の夜も、食事の場所が庭の天候に引きずられません。'),('岩屋の2棟で役割が分かれる。','同じ岩屋のOcean Bridge Awajiは水風呂＋温泉配湯まで揃う「湯の棟」、こちらはプールの大きさと庭の設備で押す「水の棟」。人数と季節で選び分けられます。')],
  notes=['独立した公式サイトは見つからなかったため、確認元は楽天トラベルの施設提供情報です。最新の設備・条件は予約前に同ページで再確認してください。','水風呂・ロウリュは施設ページで確認できませんでした。','プールは加温されていません。','価格は公式確認の対象客室価格が取れなかったため、バッジ・価格表示は付けていません。'],
  related=[('ocean-bridge-awaji.html','Ocean Bridge Awaji（兵庫・淡路市岩屋）'),('marine-base-awaji.html','MARINE BASE AWAJI（兵庫・淡路市）'),('sanu-awajishima-1st.html','SANU 2nd Home 淡路島1st（兵庫・淡路市）')],
  extra='岩屋は橋を渡ってすぐのエリアで、大阪・神戸からの到着が島内でいちばん早い側です。その岩屋に「プール＋バレルサウナ」の1棟貸しが2棟並びました。どちらも大人数のグループ型で、少人数の静かな滞在なら生穂のSANUや西海岸のプールハウスが対極になります。',
  official='https://travel.rakuten.com/aus/en-us/hotel_info_item/cnt_japan/sub_hyogo_prefecture/cty_awaji_city/10123457303017/?l-id=search:search_results_dated_list_hotel_card（楽天トラベルの施設ページ）'),
]
AREA_ROWS={
 'taniike-so':'<tr><td><a href="../hotel/taniike-so.html">Private Pool & Sauna Villa TANIIKE SO -谷池荘-</a>（兵庫・南あわじ）</td><td>一棟貸しの敷地内サウナ</td><td>本格サウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/taniike-so.html">詳細と予約状況</a></td></tr>',
 'ocean-bridge-awaji':'<tr><td><a href="../hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a>（兵庫・淡路市岩屋）</td><td>1棟貸しのバレルサウナ</td><td>バレルサウナ</td><td>確認中</td><td>水風呂あり</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/ocean-bridge-awaji.html">詳細と予約状況</a></td></tr>',
 'marine-base-awaji':'<tr><td><a href="../hotel/marine-base-awaji.html">MARINE BASE AWAJI</a>（兵庫・淡路市）</td><td>一棟貸しの中庭バレルサウナ</td><td>バレルサウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/marine-base-awaji.html">詳細と予約状況</a></td></tr>',
 'j-island-awaji':'<tr><td><a href="../hotel/j-island-awaji.html">プライベートヴィラAWAJI ジェイアイランド</a>（兵庫・淡路市岩屋）</td><td>1棟貸しのバレルサウナ</td><td>バレルサウナ（国産ヒノキ）</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/j-island-awaji.html">詳細と予約状況</a></td></tr>',
}
INDEX_CARDS={
 'taniike-so':'<div class="card"><span class="badge">兵庫・南あわじ</span><h3><a href="hotel/taniike-so.html">Private Pool & Sauna Villa TANIIKE SO -谷池荘-</a></h3><p>2026年4月開業の一棟貸し。大型プールと本格サウナ、キッズルームまで敷地の中。</p><div class="spec-chips"><span class="spec-chip">最大8名</span><span class="spec-chip">海水浴場まで車7分</span></div></div>',
 'ocean-bridge-awaji':'<div class="card"><span class="badge">兵庫・淡路市岩屋</span><h3><a href="hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a></h3><p>明石海峡大橋の前の1棟貸し。ヒノキのバレルサウナと水風呂、岩屋温泉の配湯。</p><div class="spec-chips"><span class="spec-chip">1日2組</span><span class="spec-chip">水風呂あり</span></div></div>',
 'marine-base-awaji':'<div class="card"><span class="badge">兵庫・淡路市</span><h3><a href="hotel/marine-base-awaji.html">MARINE BASE AWAJI</a></h3><p>海岸の目の前の1棟貸し。中庭のバレルサウナとBBQ、チェックアウト10時30分。</p><div class="spec-chips"><span class="spec-chip">2〜6名</span><span class="spec-chip">海の前</span></div></div>',
 'j-island-awaji':'<div class="card"><span class="badge">兵庫・淡路市岩屋</span><h3><a href="hotel/j-island-awaji.html">プライベートヴィラAWAJI ジェイアイランド</a></h3><p>深さ1.1mの大型プールと国産ヒノキのバレルサウナ。BBQは冷暖房付きグラスガーデン。</p><div class="spec-chips"><span class="spec-chip">最大8名</span><span class="spec-chip">大型プール</span></div></div>',
}
INDEX_ROWS={
 'taniike-so':'<tr><td><a href="hotel/taniike-so.html">Private Pool & Sauna Villa TANIIKE SO -谷池荘-</a></td><td>兵庫・南あわじ</td><td>一棟貸しの敷地内サウナ</td><td>本格サウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/taniike-so.html">詳細と予約状況</a></td></tr>',
 'ocean-bridge-awaji':'<tr><td><a href="hotel/ocean-bridge-awaji.html">Ocean Bridge Awaji</a></td><td>兵庫・淡路市岩屋</td><td>1棟貸しのバレルサウナ</td><td>バレルサウナ</td><td>確認中</td><td>水風呂あり</td><td><span class="price-na">確認中</span></td><td><a href="hotel/ocean-bridge-awaji.html">詳細と予約状況</a></td></tr>',
 'marine-base-awaji':'<tr><td><a href="hotel/marine-base-awaji.html">MARINE BASE AWAJI</a></td><td>兵庫・淡路市</td><td>一棟貸しの中庭バレルサウナ</td><td>バレルサウナ</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/marine-base-awaji.html">詳細と予約状況</a></td></tr>',
 'j-island-awaji':'<tr><td><a href="hotel/j-island-awaji.html">プライベートヴィラAWAJI ジェイアイランド</a></td><td>兵庫・淡路市岩屋</td><td>1棟貸しのバレルサウナ</td><td>バレルサウナ（国産ヒノキ）</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="hotel/j-island-awaji.html">詳細と予約状況</a></td></tr>',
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
<h2>注目すべきポイント</h2>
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
assert '43軒' in s
s=s.replace('43軒','47軒',1)
open(p,'w',encoding='utf-8').write(s)
print('updated area/kansai.html')

# index: cards + compare rows + counts
idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']
    assert slug not in idx
    kamome=idx.index('<div class="card"><span class="badge">兵庫・淡路市</span>')
    idx=idx[:kamome]+INDEX_CARDS[slug]+'\n'+idx[kamome:]
    krow_end=idx.index('</tr>', idx.index('hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a></td>'))+len('</tr>')
    idx=idx[:krow_end]+'\n'+INDEX_ROWS[slug]+idx[krow_end:]
for old,new in [('全国230軒（個別ページ229軒＋補欠掲載1軒）','全国234軒（個別ページ233軒＋補欠掲載1軒）'),('全229軒（＋補欠掲載1軒）','全233軒（＋補欠掲載1軒）'),('229軒中43軒','233軒中43軒'),('関西地方43軒を','関西地方47軒を')]:
    assert old in idx, old
    idx=idx.replace(old,new,1)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('updated index.html')

# kansai article counts
p=BASE+'articles/kansai-sauna-rooms.html'
s=open(p,encoding='utf-8').read()
n=s.count('43軒')
s=s.replace('43軒','47軒')
open(p,'w',encoding='utf-8').write(s)
print('updated kansai article counts x',n)

# sitemap
sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{f["slug"]}.html</loc><lastmod>2026-12-06</lastmod></url>\n' for f in FACILITIES)
assert 'taniike-so' not in sm
sm=sm.replace('</urlset>', add+'</urlset>')
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('updated sitemap.xml')
print('done')
