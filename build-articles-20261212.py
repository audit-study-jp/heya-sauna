#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build-articles-20261212.py — 冬向け比較特集2本生成＋ボトムアップ相互リンク＋index/sitemap（画像拡張）完全同期（冪等）

生成記事:
  1. articles/hokuriku-koshinetsu-loyly-coldbath-sauna-rooms.html
     北陸・甲信越で客室ロウリュサウナと水風呂が揃う宿8選
  2. articles/official-photo-sauna-rooms-guide.html
     公式写真で見比べる客室サウナ・水風呂・外気浴の宿10選（許諾実写ギャラリー案内）
"""
from __future__ import annotations

import html as _html
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TODAY = "2026-12-12"

ARTICLES = [
    {
        "slug": "hokuriku-koshinetsu-loyly-coldbath-sauna-rooms",
        "title": "北陸・甲信越で客室ロウリュサウナと水風呂が揃う宿8選｜冬の温泉・雪見サウナ旅の比較",
        "h1": "北陸・甲信越で客室ロウリュサウナと水風呂が揃う宿8選 — 冬の温泉・雪見サウナ旅の選び方",
        "desc": "石川・福井・新潟・長野・山梨の北陸・甲信越エリアで、客室・棟専用のセルフロウリュサウナと専用水風呂の両方が公式確認できた8軒を比較。温泉旅館・古民家・薪サウナ小屋まで冬の滞在先選びを整理しました。",
        "crumb": "北陸・甲信越のロウリュ＆水風呂付き客室サウナ8選",
        "index_summary": "冬旅の比較特集。石川・福井・新潟・長野・山梨でセルフロウリュ可と専用水風呂の両方を公式確認できた8軒を、温泉併設・薪ストーブ・料金帯の違いでまとめました。",
        "target_slugs": [
            "tawaraya-yamanaka",
            "housen-ruri",
            "hotel-soboku",
            "satoyama-jujo-sen",
            "earthboat-ueda-onsen",
            "sauna-villa-zen",
            "awaumi-kawaguchiko",
            "grandome-oshino",
        ],
        "body": """<p class="meta">当サイトに掲載中の北陸・甲信越エリア（石川・福井・富山・新潟・長野・山梨）から、客室または棟専用の「セルフロウリュ可」と「水風呂あり」の両方を公式情報で確認できた8軒を比較しています（2026年12月12日時点）。</p>
<p class="lead">外の空気がきりっと冷える冬から年末年始にかけて、熱い石に水を落として蒸気を立ち上げ、そのまま隣の水風呂へ身を沈める時間は格別です。北陸の温泉地から妙高・十日町の豪雪エリア、信州の山の湯、富士山麓の薪サウナ小屋まで、部屋を出ずに「熱・水・休憩」を完結できる8軒を並べました。温泉で温め直せる旅館型か、自然の冷気を受ける一棟貸しか、旅の過ごし方に合わせて選べます。</p>

<h2>比較早見表：北陸・甲信越のロウリュ＆水風呂付き8軒</h2>
<div class="table-wrap">
<table class="compare">
<thead>
<tr><th>施設名（県）</th><th>対象客室・定員</th><th>サウナの仕様</th><th>水風呂・冷まし方</th><th>外気浴・料金目安</th></tr>
</thead>
<tbody>
<tr><td><a href="../hotel/tawaraya-yamanaka.html">北陸・山中温泉 白鷺湯たわらや</a>（石川）</td><td>特別室（6名）／洋室ツイン（2名）</td><td>フィンランド式（特別室はMETOS社iki）・ロウリュ可</td><td>客室内に専用水風呂・源泉露天風呂</td><td>鶴仙渓テラス／料金確認中</td></tr>
<tr><td><a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>（福井）</td><td>瑠璃 2室（2名宿泊可）</td><td>客室内ロウリュサウナ（公式写真4枚掲載）</td><td>客室内に専用水風呂・半露天風呂</td><td>外気浴確認中／83,600円〜（2名1室目安）</td></tr>
<tr><td><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟）</td><td>全9棟（定員1〜5名）</td><td>全棟プライベートサウナ・よもぎパックロウリュ可</td><td>氷入り水風呂</td><td>テラス外気浴／料金確認中</td></tr>
<tr><td><a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>（新潟）</td><td>1日1組・古民家一棟（定員7名）</td><td>建物内＋屋外の計2か所・ロウリュ可</td><td>地下水かけ流し（夏期約16〜17℃）</td><td>外気浴確認中／4名利用時 1名17,069円〜</td></tr>
<tr><td><a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>（長野）</td><td>独立客室 全室サウナ付き（定員3名）</td><td>薪ストーブ・アロマオイル付きセルフロウリュ</td><td>「十福の湯」源泉の温泉露天風呂を水風呂利用可</td><td>外気浴確認中／料金確認中</td></tr>
<tr><td><a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>（長野）</td><td>スイート／ジュニアスイート（最大6名）</td><td>HARVIA製客室サウナ・ロウリュ可</td><td>専用水風呂あり</td><td>外気浴デッキ／料金確認中</td></tr>
<tr><td><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>（山梨）</td><td>全16棟（定員2〜5名）</td><td>天然ヒノキの独立フィンランド式ロウリュサウナ</td><td>テラスに水風呂用バスタブ</td><td>テラス外気浴／42,000円〜（2名1棟目安）</td></tr>
<tr><td><a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>（山梨）</td><td>ヴィラフォレスタ（最大6名）</td><td>専用小屋の薪サウナ（2026年10月導入）・ロウリュ可</td><td>専用コールドプランジあり</td><td>屋外クーリングエリア／107,250円〜（2名1棟目安）</td></tr>
</tbody>
</table>
</div>

<h2>♨️ 北陸の温泉旅館で、客室サウナと源泉を往復する — 石川・福井</h2>
<p><a href="../hotel/tawaraya-yamanaka.html">北陸・山中温泉 白鷺湯たわらや</a>（石川県加賀市）は、鶴仙渓のせせらぎを見下ろす2タイプに客室サウナを備えています。定員6名の「サウナ＆源泉露天風呂付特別室」にはMETOS社のikiストーブが据えられ、2025年10月開業の「源泉露天風呂＆サウナ付き洋室ツイン」（定員2名）にも温度調整できるフィンランド式ロウリュサウナが整う充実ぶり。専用水風呂と渓谷向きのテラスに加えて山中温泉の源泉露天風呂が同じ動線に並ぶため、冬の外気浴で肌が冷えすぎる前に湯船へ戻れる安心感が魅力です。</p>
<p><a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>（福井県あわら市）は、あわら温泉の老舗旅館の最上階にわずか2室だけ設けられた特別客室です。2間続きの和洋室の奥に木製2段の専用ロウリュサウナと専用水風呂、田園風景を望む半露天風呂がまとまっており、施設許諾の公式写真4枚で室内の動線や光の入り方まで事前に確認できます。料金目安も2名1室83,600円〜と公式確認できており、北陸の冬旅で食事と温泉とサウナをまとめて味わいたい記念日にも頼もしい一軒です。</p>

<h2>❄️ 新潟・長野の雪国と山の空気で、水と薪の熱を味わう</h2>
<p><a href="../hotel/hotel-soboku.html">HOTEL SOBOKU</a>（新潟県妙高市）は全9棟すべてにプライベートサウナとテラスを備え、よもぎパックを使ったセルフロウリュと氷入りの水風呂を公式に掲げています。妙高の澄んだ外気とよもぎの香りが重なり、冬の朝夕に何度でも入りたくなる仕掛けが嬉しいところ。一方、十日町の<a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>は1日1組・定員7名の古民家一棟貸しで、建物内と屋外に計2か所のプライベートサウナと地下水かけ流しの水風呂を持ちます。夏期で約16〜17℃と案内される地下水は冬にいっそう引き締まり、里山の静けさのなかでじっくり蒸される贅沢が味わえます。</p>
<p>長野県では趣向の異なる2軒が揃います。<a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>（上田市）は定員3名の独立客室すべてに薪ストーブのフィンランド式サウナとアロマオイル・柄杓を用意し、名湯「十福の湯」と同じ源泉を引いた温泉露天風呂を水風呂として使えるユニークな設計。長野市の<a href="../hotel/sauna-villa-zen.html">SAUNA VILLA 然</a>は最大6名のスイート／ジュニアスイートにHARVIA製の客室サウナ、専用水風呂、外気浴デッキまで3点が揃うため、冬の市街地観光と本格的な客室ととのいを両立したい旅に向きます。</p>

<h2>🏔️ 富士山麓で独立サウナや薪小屋を貸し切る — 山梨</h2>
<p>首都圏から車や高速バスで動きやすい山梨県では、河口湖と忍野の2施設がロウリュ・水風呂・外気浴のすべてを公式確認できています。<a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>は全16棟サウナ付きで、天然ヒノキの独立ロウリュサウナとテラスの水風呂用バスタブを備えつつ、2名1棟42,000円〜という明快な料金目安がポイント。もう一方の<a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>は、2026年10月にヴィラ敷地内へ専用の薪サウナ小屋を導入し、専用コールドプランジと屋外クーリングエリアまで一式を整えました。薪のはぜる音を聞きながら富士の冷気に包まれる体験は、冬ならではの非日常です。</p>

<h2>冬の北陸・甲信越サウナ旅、失敗しない選び方</h2>
<ul class="check">
<li><strong>温泉の温め直しを重視するなら</strong>、源泉露天風呂と専用水風呂が並ぶ<a href="../hotel/tawaraya-yamanaka.html">白鷺湯たわらや</a>、または公式写真で客室動線を確認できる<a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>が第一候補になります。</li>
<li><strong>薪ストーブの柔らかい熱を求めるなら</strong>、長野の<a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>か山梨の<a href="../hotel/grandome-oshino.html">グランドーム富士忍野 ヴィラフォレスタ</a>を比べてみてください。</li>
<li><strong>予算を3〜5万円台に抑えつつ3点揃えたいなら</strong>、2名1棟42,000円〜の<a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>、4名以上なら<a href="../hotel/satoyama-jujo-sen.html">里山十帖 THE HOUSE SEN</a>が検討しやすい価格帯です。</li>
<li>雪の季節の全国候補も広く見たいときは<a href="snow-season-sauna-rooms.html">雪見・冬シーズンのサウナ付き客室特集</a>や<a href="onsen-roten-sauna-rooms.html">温泉露天風呂付きサウナ宿まとめ</a>、施設許諾の実写で雰囲気を確かめるなら<a href="official-photo-sauna-rooms-guide.html">公式写真で見比べる客室サウナ10選</a>もあわせてどうぞ。</li>
</ul>""",
    },
    {
        "slug": "official-photo-sauna-rooms-guide",
        "title": "公式写真で見比べる客室サウナ・水風呂・外気浴の宿10選｜施設許諾の実写ギャラリー特集",
        "h1": "公式写真で見比べる客室サウナ・水風呂・外気浴の宿10選 — 施設許諾の実写ギャラリー特集",
        "desc": "各施設から正式な写真使用許諾をいただき、客室サウナ・水風呂・外気浴の実写ギャラリー（全30枚）を公開している10軒を横断比較。温泉旅館・貸別荘・FAV LUX・BASE LAYERまで写真付きページへ直通案内します。",
        "crumb": "公式写真で見比べる客室サウナ10選",
        "index_summary": "実写ギャラリー特集。施設から正式許諾を得て客室サウナ・水風呂・外気浴の公式写真（計30枚）を掲載している10軒を、旅館・貸別荘・ホテルのタイプ別に比較案内します。",
        "target_slugs": [
            "grandome-shimonoseki",
            "housen-ruri",
            "moon-and-sun-atami",
            "fav-lux-sapporo-susukino",
            "fav-lux-miyazaki",
            "fav-lux-kagoshima",
            "fav-lux-hida-takayama",
            "fav-lux-nagasaki",
            "base-layer-kobe",
            "base-layer-nagoya",
        ],
        "body": """<p class="meta">各施設・運営会社様より正式な写真使用許諾をいただき、個別施設ページ内で公式写真ギャラリー（計30枚）を公開している10軒をまとめています（2026年12月12日時点）。なお写真の使用許諾は各施設ページ限定のため、実写ギャラリーはそれぞれの個別ページでご覧ください。</p>
<p class="lead">スペック表に「客室サウナ・水風呂あり」と書かれていても、実際にどんな木の明るさで、水風呂まで何歩の距離なのかは実写を見て初めて腑に落ちます。当サイトでは施設・運営会社様へ一軒ずつ使用許諾をいただき、加工を最小限にとどめた公式写真の掲載を進めています。海を望むバレルサウナから老舗温泉旅館の最上階、都市型ホテルのプライベートサウナまで、いま実写で設備と空気感を見比べられる10軒をタイプ別に整理しました。</p>

<h2>公式写真公開中の10軒一覧（計30枚）</h2>
<div class="table-wrap">
<table class="compare">
<thead>
<tr><th>施設名（所在地）</th><th>掲載枚数・見られるシーン</th><th>タイプ・対象客室</th><th>サウナ・水風呂の注目点</th></tr>
</thead>
<tbody>
<tr><td><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（山口・下関）</td><td>公式写真5枚（デッキ・サウナ・ロウリュ・水風呂・外気浴）</td><td>グランピング・サウナ付き3棟</td><td>関門海峡と関門橋を望むバレルサウナ＆専用水風呂</td></tr>
<tr><td><a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>（福井・あわら温泉）</td><td>公式写真4枚（エントランス・和洋室・サウナ・水風呂）</td><td>温泉旅館・最上階「瑠璃」2室</td><td>木製2段ロウリュサウナ＋信楽焼水風呂＋半露天風呂</td></tr>
<tr><td><a href="../hotel/moon-and-sun-atami.html">The Moon and Sun 熱海</a>（静岡・熱海）</td><td>公式写真4枚（外観・リビング・サウナ・テラス）</td><td>貸別荘・全4ヴィラ（最大10名）</td><td>吹き抜けリビングとフィンランド式サウナ・冷水バス（一部棟）</td></tr>
<tr><td><a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（北海道・札幌）</td><td>公式写真3枚（客室バス・水風呂・バルコニー）</td><td>ホテルスイート（68〜70㎡）</td><td>Harvia製ボタン式ロウリュと深さ90cm水風呂</td></tr>
<tr><td><a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>（宮崎・宮崎市）</td><td>公式写真3枚（サウナ・水風呂バス・バルコニー）</td><td>ホテル客室（40㎡2名〜83㎡6名）</td><td>客室SAUNAGE＋大淀川ビューのバルコニー</td></tr>
<tr><td><a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（鹿児島）</td><td>公式写真3枚（サウナ・バス＆水風呂・窓辺休憩）</td><td>ホテル客室・最上階スイート</td><td>SAUNAGE＋チラー付きオーバーヘッドシャワー</td></tr>
<tr><td><a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（岐阜・高山）</td><td>公式写真2枚（パウダー・水風呂＆ベンチ）</td><td>1日1組スイート（83㎡・最大8名）</td><td>ハイブリッドサウナ＋深めバイブラ水風呂</td></tr>
<tr><td><a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>（長崎・長崎市）</td><td>公式写真2枚（サウナ・水風呂＆バス）</td><td>最上階サウナスイート（83㎡・6名）</td><td>石壁サウナ＋深め水風呂＋ルーフトップラウンジ</td></tr>
<tr><td><a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>（兵庫・神戸）</td><td>公式写真2枚（サウナ・水風呂＆ベンチ）</td><td>都市型ホテル（SAUNA QUEEN ROOM）</td><td>ボタン式ロウリュサウナ＋客室専用水風呂</td></tr>
<tr><td><a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>（愛知・名古屋）</td><td>公式写真2枚（サウナ・水風呂バス）</td><td>都市型ホテル（サウナ付き客室ほか）</td><td>90℃客室サウナ＋隣接バススペース</td></tr>
</tbody>
</table>
</div>

<h2>🌊 4〜5枚の連続カットで「到着から外気浴まで」が見える3軒</h2>
<p><a href="../hotel/grandome-shimonoseki.html">グランドーム下関</a>（山口県下関市）は、関門海峡と関門橋を正面に見渡すバレルサウナの公式写真5枚を公開しています。丸い窓越しに海と橋が抜けるサウナ室、サウナストーンへ水を注ぐ瞬間、すぐ横に並ぶ金属製の水風呂、さらに船の往来を眺めるプールサイドの外気浴まで、滞在の1セットをそのまま追体験できる構成が圧巻です。温泉旅館の静けさを求めるなら<a href="../hotel/housen-ruri.html">グランディア芳泉 瑠璃</a>（福井県あわら市）の4枚が見どころ。藍色のエントランスから2間続きの和洋室、木製2段のロウリュサウナ、田園風景が抜ける半露天と専用水風呂まで、老舗旅館ならではの落ち着いた光の質感を確認できます。</p>
<p>グループや2世帯で一棟を丸ごと借りるイメージを掴むなら、<a href="../hotel/moon-and-sun-atami.html">The Moon and Sun 熱海</a>（静岡県熱海市）の公式写真4枚が参考になります。外観・吹き抜けリビング・フィンランド式サウナ・開放的なテラスの4カットが並び、大人数で過ごしても窮屈にならない空間の余白がはっきり伝わります。海・温泉・別荘という異なる3つのロケーションを実写で見比べられるのが、この3軒の面白いポイントです。</p>

<h2>🏨 ホテル客室の洗練された動線を実写で確かめる — FAV LUX 5拠点</h2>
<p>霞ヶ関キャピタル様（fav hospitality group）のご協力により、全国5拠点のFAV LUXすべてで客室サウナ周りの公式写真を公開しました。間接照明が落ち着いた<a href="../hotel/fav-lux-miyazaki.html">FAV LUX 宮崎</a>（3枚）は大淀川を一望するバルコニーの開放感が伝わり、<a href="../hotel/fav-lux-sapporo-susukino.html">FAV LUX 札幌すすきの</a>（3枚）では頭上から冷水が落ちるクールダウン空間と夜景バルコニーのコントラストが印象的です。さらに<a href="../hotel/fav-lux-kagoshima.html">FAV LUX 鹿児島天文館</a>（3枚）は大きな窓辺にととのいチェアを並べた休憩スペースまで確認でき、街を見渡しながら余韻に浸る時間が浮かびます。</p>
<p>重厚な石壁のサウナと深めの水風呂が隣り合う<a href="../hotel/fav-lux-nagasaki.html">FAV LUX 長崎</a>（2枚）や、83㎡の広い水回りと休憩ベンチのゆとりが伝わる<a href="../hotel/fav-lux-hida-takayama.html">FAV LUX 飛騨高山</a>（2枚）も、文字情報だけでは想像しにくい浴室の広さを一目で把握できます。5拠点のスペック差をまとめて整理した<a href="fav-lux-sauna-rooms-guide.html">FAV LUX 全5拠点比較ガイド</a>と行き来しながら見ると、自分に合う拠点がすっと絞れます。</p>

<h2>🏙️ 駅近の都市型ホテルで客室サウナに泊まる — BASE LAYER 2拠点</h2>
<p>出張や週末の街旅でも客室サウナを諦めたくない人に向けて、神戸・名古屋のBASE LAYER HOTEL 2拠点も公式写真2枚ずつを掲載しています。<a href="../hotel/base-layer-kobe.html">BASE LAYER HOTEL KOBE SANNOMIYA</a>はSAUNA QUEEN ROOMの温かみのある木製サウナと、すぐ横に設えた専用水風呂・休憩ベンチの無駄のない配置が魅力。<a href="../hotel/base-layer-nagoya.html">BASE LAYER HOTEL NAGOYA NISHIKI</a>もダークトーンで引き締めた客室サウナと隣り合うバス空間の雰囲気を事前に確認できるため、初めての都市型サウナホテルでも安心して予約に進めます。</p>

<h2>実写ギャラリーの見方と、次の探し方</h2>
<ul class="check">
<li><strong>各施設ページのギャラリーは「体験の流れ順」</strong>（到着・外観 → 客室 → サウナ → 水風呂 → 外気浴）で並べており、部屋に入ってからととのうまでの動線を頭の中で追いやすくしています。</li>
<li><strong>都道府県一覧の「公式写真N枚」バッジ</strong>が付いている宿は、個別ページ内に施設許諾済みの実写ギャラリーがあります。エリアから探す際も目印にしてみてください。</li>
<li>冬〜年末年始の温泉と雪見を重視するなら<a href="hokuriku-koshinetsu-loyly-coldbath-sauna-rooms.html">北陸・甲信越のロウリュ＆水風呂8選</a>、条件で全266軒を絞り込みたい場合は<a href="../search/">条件検索ページ</a>もご活用ください。</li>
</ul>""",
    },
]


def build_article(art: dict, header: str, footer: str, fac_map: dict) -> None:
    slug = art["slug"]
    title = art["title"]
    h1 = art["h1"]
    desc = art["desc"]
    crumb = art["crumb"]
    url = f"https://saunaoyado.com/articles/{slug}.html"

    ld_art = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": h1,
        "description": desc,
        "url": url,
        "author": {"@type": "Organization", "name": "サウなお宿 編集部"},
        "publisher": {
            "@type": "Organization",
            "name": "サウなお宿",
            "url": "https://saunaoyado.com/",
            "logo": {"@type": "ImageObject", "url": "https://saunaoyado.com/assets/logo.svg"},
        },
        "datePublished": TODAY,
        "dateModified": TODAY,
    }
    ld_bc = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
            {"@type": "ListItem", "position": 2, "name": "特集・読みもの一覧", "item": "https://saunaoyado.com/articles/"},
            {"@type": "ListItem", "position": 3, "name": crumb, "item": url},
        ],
    }
    ld_il = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": crumb,
        "numberOfItems": len(art["target_slugs"]),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": fac_map[s]["name"],
                "item": f"https://saunaoyado.com/hotel/{s}.html",
            }
            for i, s in enumerate(art["target_slugs"])
        ],
    }

    html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://saunaoyado.com/assets/ogp.jpg"><script type="application/ld+json">{json.dumps(ld_art, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_bc, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_il, ensure_ascii=False)}</script></head><body>
{header}
<main class="wrap">
<nav class="crumb" aria-label="パンくず"><a href="../index.html">トップ</a><span class="sep">›</span><a href="index.html">特集・読みもの</a><span class="sep">›</span><span class="current">{crumb}</span></nav>
<h1>{h1}</h1>
{art["body"]}
</main>
{footer}"""

    out_path = ROOT / "articles" / f"{slug}.html"
    out_path.write_text(html, encoding="utf-8")
    print("wrote article:", out_path.relative_to(ROOT))

    # 1. ボトムアップ相互内部リンク（対象施設ページの「関連リンク」先頭に追加・冪等）
    link_li = f'<li><a href="../articles/{slug}.html">{title}</a></li>\n'
    linked = 0
    for s in art["target_slugs"]:
        hp = ROOT / "hotel" / f"{s}.html"
        ht = hp.read_text(encoding="utf-8")
        if f"{slug}.html" not in ht:
            if "<h2>関連リンク</h2>\n<ul>\n" in ht:
                ht = ht.replace("<h2>関連リンク</h2>\n<ul>\n", "<h2>関連リンク</h2>\n<ul>\n" + link_li, 1)
            elif "<h2>関連リンク</h2><ul>" in ht:
                ht = ht.replace("<h2>関連リンク</h2><ul>", "<h2>関連リンク</h2><ul>" + link_li.strip(), 1)
            hp.write_text(ht, encoding="utf-8")
            linked += 1
    print(f"linked from {linked} hotel pages for {slug}")

    # 2. index.html #read の特集セクション先頭にカードを追加し件数同期（冪等）
    ip = ROOT / "index.html"
    it = ip.read_text(encoding="utf-8")
    if f"articles/{slug}.html" not in it:
        card = (
            f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3>'
            f'<p>{art["index_summary"]}</p></div>\n'
        )
        sec_i = it.find('<h3 class="read-cat">特集（')
        assert sec_i >= 0
        c_i = it.find('<div class="card', sec_i)
        assert c_i >= 0
        it = it[:c_i] + card + it[c_i:]
        rs = it.find('<h2 id="read">')
        re_ = it.find('<section class="closing', rs + 10)
        seg = it[rs:re_]
        chunks = re.split(r'(<h3 class="read-cat">[^<]*</h3>)', seg)
        for ci in range(1, len(chunks), 2):
            body_c = chunks[ci + 1] if ci + 1 < len(chunks) else ""
            nc = len(re.findall(r'<div class="card\b', body_c))
            chunks[ci] = re.sub(r"（\d+本）", f"（{nc}本）", chunks[ci])
        it = it[:rs] + "".join(chunks) + it[re_:]
        ip.write_text(it, encoding="utf-8")
        print("updated index.html #read for", slug)


def sync_sitemap_images(fac_map: dict) -> None:
    """sitemap.xml に画像拡張(xmlns:image)と許諾写真10施設の <image:image>・<lastmod> を冪等に同期する。"""
    smp = ROOT / "sitemap.xml"
    sm = smp.read_text(encoding="utf-8")
    if 'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"' not in sm:
        sm = sm.replace(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
            1,
        )

    img_synced = 0
    for slug, fac in fac_map.items():
        photos = [p for p in (fac.get("photos") or []) if p.get("source_type") != "illustration"]
        if not photos:
            continue
        loc = f"https://saunaoyado.com/hotel/{slug}.html"
        img_tags = "".join(
            f"<image:image><image:loc>https://saunaoyado.com/{p['src'].lstrip('/')}</image:loc>"
            f"<image:title>{_html.escape(p['alt'], quote=False)}</image:title></image:image>"
            for p in photos
        )
        new_entry = f"<url><loc>{loc}</loc><lastmod>{TODAY}</lastmod>{img_tags}</url>"
        pat = re.compile(rf"<url><loc>{re.escape(loc)}</loc>.*?</url>", re.S)
        if pat.search(sm):
            sm = pat.sub(lambda _: new_entry, sm, count=1)
        else:
            sm = sm.replace("</urlset>", new_entry + "\n</urlset>", 1)
        img_synced += 1

    # トップ・検索・記事一覧の lastmod も最新化
    for core_loc in (
        "https://saunaoyado.com/",
        "https://saunaoyado.com/search/",
        "https://saunaoyado.com/articles/",
    ):
        sm = re.sub(
            rf"(<url><loc>{re.escape(core_loc)}</loc><lastmod>)[^<]*(</lastmod></url>)",
            rf"\g<1>{TODAY}\2",
            sm,
            count=1,
        )

    smp.write_text(sm, encoding="utf-8")
    print(f"synced sitemap.xml image entries for {img_synced} facilities")


def main() -> int:
    src = (ROOT / "articles" / "self-loyly-sauna-rooms.html").read_text(encoding="utf-8")
    header = re.search(r'<header class="site">.*?</header>', src, re.S).group(0)
    footer = src[src.index('<footer class="site">'):]

    fdata = json.loads((ROOT / "facilities.json").read_text(encoding="utf-8"))
    fac_map = {f["slug"]: f for f in fdata["facilities"]}

    for art in ARTICLES:
        build_article(art, header, footer, fac_map)

    subprocess.run([sys.executable, str(ROOT / "sync-articles-index.py")], check=True)
    sync_sitemap_images(fac_map)
    return 0


if __name__ == "__main__":
    sys.exit(main())
