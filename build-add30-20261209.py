#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build-add30-20261209.py — 薄い3県（石川・福井・高知）への新規3施設追加とサイト全体実数同期（冪等）

追加施設（すべて公式サイト一次確認済み）:
  1. tawaraya-yamanaka      北陸・山中温泉 白鷺湯たわらや（石川・加賀市山中温泉）
  2. umitoma-echizen        UMITOMA OCEANVIEW RESORT ECHIZEN（福井・越前海岸）
  3. sauna-core-niyodogawa  SAUNA CORE GLAMPING（高知・仁淀川町） ※公式料金表も確認・price-data収録
"""
from __future__ import annotations

import html as html_lib
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
A8MAT = "4BGK7W+GFT3SY+4X1W+BW8O2"

# apply-agy-pass-b2.py をモジュールとしてロード
spec_b2 = importlib.util.spec_from_file_location("pass_b2", ROOT / "apply-agy-pass-b2.py")
assert spec_b2 and spec_b2.loader
b2 = importlib.util.module_from_spec(spec_b2)
spec_b2.loader.exec_module(b2)

# 標準ヘッダー・フッターを既存の公式CTA施設ページ (arkwood-terrace-zao.html) から取得
sample_hotel = (ROOT / "hotel" / "arkwood-terrace-zao.html").read_text(encoding="utf-8")
STD_HEADER = re.search(r'<header class="site">.*?</header>', sample_hotel, re.S).group(0)
STD_FOOTER_TAIL = sample_hotel[sample_hotel.index('<footer class="site">'):]

NEW_HOTELS = [
    {
        "slug": "tawaraya-yamanaka",
        "name": "北陸・山中温泉 白鷺湯たわらや（山中温泉）",
        "short_name": "北陸・山中温泉 白鷺湯たわらや",
        "title": "北陸・山中温泉 白鷺湯たわらや（石川・加賀）｜客室サウナ｜サウなお宿",
        "desc": "石川県加賀市・山中温泉の老舗旅館「白鷺湯たわらや」。鶴仙渓を望む客室2タイプ（METOS社ikiストーブ付きの特別室・定員6名、2025年10月開業の洋室ツイン・定員2名）に専用ロウリュサウナ・水風呂・源泉露天風呂を完備することを公式サイトで確認。",
        "area": "chubu",
        "area_name": "中部地方",
        "pref": "石川県",
        "pref_slug": "ishikawa",
        "addr": "石川県加賀市山中温泉東町2丁目ヘ-1",
        "location_spec": "〒922-0114 石川県加賀市山中温泉東町2丁目ヘ-1／JR加賀温泉駅から無料送迎バスで約20分（事前予約制）、北陸自動車道・加賀ICから車で約20分。無料駐車場80台",
        "sauna_type": "room",
        "couple_basis": ["サウナ＆源泉露天風呂付特別室 定員6名／源泉露天風呂＆サウナ付き洋室ツイン 定員2名・客室専用フィンランド式サウナと水風呂"],
        "official_url": "https://www.tawaraya.co.jp/room/",
        "price_range_ld": None,
        "amenities_ld": ["客室専用サウナ", "セルフロウリュ", "水風呂", "源泉露天風呂", "外気浴テラス"],
        "room_confirm": "サウナ＆源泉露天風呂付特別室［渓流眺望］／源泉露天風呂＆サウナ付き洋室ツイン［渓流眺望］",
        "lead": (
            "鶴仙渓のせせらぎが足もとから聞こえる部屋に入り、荷物を置いたら木の香るサウナ室の扉を閉める。"
            "熱い石に水を落として蒸気を回したあとは、すぐ隣の水風呂で肌を締め、渓谷の木立に向いたテラスの椅子で山の風を受ける。"
            "冷えきる前に、山中温泉の源泉露天風呂へそのまま肩まで沈む。"
            "創業八百年の温泉旅館のなかで、熱と水と湯の往復を誰にも会わずに完結できる2タイプだけの客室です。"
        ),
        "points_heading": "ここがいい",
        "points": [
            "<strong>人数で選べる2つの渓流サウナ客室。</strong>2023年4月開業の「サウナ＆源泉露天風呂付特別室」（和室10畳＋洋室10畳＋浴室＋テラス、定員6名）にはMETOS社の「iki」ストーブが据えられ、2025年10月開業の「源泉露天風呂＆サウナ付き洋室ツイン」（洋室8.5畳＋浴室＋テラス、シモンズ製セミダブル2台、定員2名）は温度調整可能なフィンランド式ロウリュサウナを備えます。",
            "<strong>サウナ横の水風呂と源泉露天風呂が同じ動線に並ぶ。</strong>どちらのタイプも客室内に専用水風呂・源泉露天風呂・テラスがそろい、渓谷の緑を見ながら外気浴と温泉の温め直しを繰り返せます。",
            "<strong>対象客室だけの専用ラウンジと駅送迎。</strong>2023年・2025年開業の露天風呂付客室3タイプの宿泊者限定で、フリードリンク・ライブラリー・リクライニングチェアのある専用ラウンジを使えます。JR加賀温泉駅からの無料送迎バス（事前予約制）があるのも車なし旅には頼もしい点です。",
        ],
        "editorial": (
            "石川県の掲載はこれまで金沢市内の2軒（HOTEL AO KANAZAWA・旅館 つる幸）だけでしたが、加賀温泉郷で客室内にロウリュサウナ・水風呂・源泉露天風呂の3点がすべて公式確認できた最初の1軒です。"
            "ふたり旅なら2025年秋にできたばかりの洋室ツイン、家族やグループなら定員6名の特別室と、人数に合わせて部屋を分けられます。"
        ),
        "specs": [
            ("対象客室", "サウナ＆源泉露天風呂付特別室［渓流眺望］／源泉露天風呂＆サウナ付き洋室ツイン［渓流眺望］"),
            ("広さ・定員", "特別室：和室10畳＋洋室10畳＋浴室＋テラス・定員6名（3名以上は和室に布団）／洋室ツイン：洋室8.5畳＋浴室＋テラス・定員2名"),
            ("サウナ種別", "フィンランド式個室サウナ（特別室はMETOS社「iki」ストーブ、洋室ツインは温度調整可能なフィンランド式サウナ）"),
            ("セルフロウリュ", "可（両タイプともフィンランド式のロウリュ浴が可能と公式明記）"),
            ("水風呂", "あり（両タイプとも客室内に専用水風呂を完備）"),
            ("外気浴・休憩", "鶴仙渓を望む専用テラス・森林外気浴チェアあり。対象客室宿泊者専用のラウンジ（リクライニングチェア・フリードリンク）も利用可"),
            ("その他の設備", "客室専用の源泉露天風呂、大浴場「鶴仙」「河鹿」（男女入替制）、ロビー24時間フリードリンク。チェックイン15:00／チェックアウト11:00（18:00を過ぎる場合は要連絡）、全館禁煙"),
            ("所在地・アクセス", "〒922-0114 石川県加賀市山中温泉東町2丁目ヘ-1／JR加賀温泉駅から無料送迎バスで約20分（事前予約制）、北陸自動車道・加賀ICから車で約20分。無料駐車場80台"),
            ("価格", "公式の静的最低料金は未確認（公式予約サイトで日程・人数ごとのプラン料金を確認）"),
            ("公式確認日", "2026年12月9日（公式サイトの客室ページ・2025年10月新客室オープン案内・館内情報で確認）<br><a href=\"../standards.html\">掲載基準と確認方法</a>"),
        ],
        "notes": [
            "サウナが付くのは全43室のうち「サウナ＆源泉露天風呂付特別室」と「源泉露天風呂＆サウナ付き洋室ツイン」の2タイプのみです。他の露天風呂付客室（「部屋食＆源泉露天風呂付特別室」「源泉半露天風呂付特別室」）にはサウナが付かないため、予約画面で客室名を必ず確認してください。",
            "どちらの対象客室も、お部屋までに4段の階段があります。洋室ツインに和室はありません。",
            "フロントでのチェックイン後、スタッフによる部屋案内・荷物運び・お茶出しは行わない運営方針が公式に明記されています。",
            "JR加賀温泉駅からの無料送迎バスは事前予約制で、予約がない便は運行されません。",
        ],
        "area_agoda": [
            ("hotel-ao-kanazawa", "HOTEL AO KANAZAWA（金沢）", "石川県金沢市"),
            ("tsuruko-kanazawa", "旅館 つる幸（金沢）", "石川県金沢市"),
            ("housen-ruri", "グランディア芳泉 瑠璃（あわら温泉）", "福井県あわら市（あわら温泉）"),
        ],
        "same_pref": [
            ("hotel-ao-kanazawa", "HOTEL AO KANAZAWA（金沢）"),
            ("tsuruko-kanazawa", "旅館 つる幸（金沢）"),
        ],
        "related": [
            ("../articles/self-loyly-sauna-rooms.html", "セルフロウリュができるサウナ付き客室・宿102軒"),
            ("../articles/cold-bath-sauna-rooms.html", "水風呂付きのサウナ付き客室・宿138軒"),
            ("../articles/outdoor-air-bath-sauna-rooms.html", "外気浴ができるサウナ付き客室・宿90軒"),
            ("../articles/onsen-roten-sauna-rooms.html", "客室・棟に温泉の露天風呂があるサウナ付きの宿"),
            ("../area/chubu/ishikawa.html", "石川県のサウナ付きの宿一覧（6軸比較）"),
            ("../area/chubu.html", "中部地方のサウナ付きの宿一覧"),
        ],
    },
    {
        "slug": "umitoma-echizen",
        "name": "UMITOMA OCEANVIEW RESORT ECHIZEN（福井・越前海岸）",
        "short_name": "UMITOMA OCEANVIEW RESORT ECHIZEN",
        "title": "UMITOMA（福井・越前海岸）｜棟・ヴィラ専用サウナ｜サウなお宿",
        "desc": "福井県福井市・越前海岸の一棟貸切型プライベートヴィラ「UMITOMA OCEANVIEW RESORT ECHIZEN」。対象棟「SUITE VILLA CYAN 思案」（146.73㎡・定員8名）のプライベートデッキに日本海を望むバレルサウナとジャグジーを備えることを公式サイトで確認。",
        "area": "chubu",
        "area_name": "中部地方",
        "pref": "福井県",
        "pref_slug": "fukui",
        "addr": "福井県福井市蒲生町19-6-1",
        "location_spec": "〒910-3553 福井県福井市蒲生町19-6-1／北陸自動車道・福井ICから車で約1時間、JR福井駅から車で約1時間（路線バス約70分「蒲生第3」下車徒歩10分）",
        "sauna_type": "villa",
        "couple_basis": ["SUITE VILLA CYAN（思案・146.73㎡）定員8名・海を望むプライベートデッキに専用バレルサウナ"],
        "official_url": "https://umitoma.com/stay/",
        "price_range_ld": None,
        "amenities_ld": ["棟・敷地内専用サウナ", "バレルサウナ", "外気浴デッキ"],
        "room_confirm": "PRIVATE VILLA「CYAN 思案（sauna suite）」",
        "lead": (
            "山を背にした越前海岸の岸壁に着き、146㎡の一棟ヴィラの扉を開けると目の前いっぱいに日本海が広がる。"
            "外からの視線を遮ったプライベートデッキへ出て、丸い木の天井に包まれるバレルサウナでじっくり汗をかく。"
            "サウナの窓越しに水平線が赤く染まる夕暮れを眺め、火照った体でそのままデッキへ出て潮風を浴びる。"
            "夜は壁面にプロジェクターを映し、波の音だけをBGMに過ごせる一棟貸切の海辺ヴィラです。"
        ),
        "points_heading": "この宿の見どころ",
        "points": [
            "<strong>日本海のパノラマを正面にする専用バレルサウナ。</strong>一棟貸切型ヴィラ「CYAN 思案」のプライベートデッキにバレルサウナが据えられており、サウナ室内から越前海岸の海景色を望めます。",
            "<strong>146.73㎡・2ベッドルームで最大8名まで泊まれるゆとり。</strong>ダブルベッド2台とシングル布団4組を備え、2人での滞在から家族・グループまで1棟まるごと気兼ねなく使えます。海を望むジャグジーバスも併設されています。",
            "<strong>越前の器と自炊・BBQがそろう滞在装備。</strong>IHキッチン、チャーブロイル製BBQグリル（ガスグリルは3月〜11月）、プロジェクターに加え、SUITE VILLAには越前漆器の食器と越前焼の酒器が用意されています。",
        ],
        "editorial": (
            "福井県では福井市街の「足羽川リトアート asunowa」、あわら温泉の「グランディア芳泉 瑠璃」に続く3軒目で、日本海に面した一棟貸しヴィラとしては県内初めての収録です。"
            "水風呂の有無とロウリュ可否は公式サイトに明記がないため確認中としていますが、夕陽百選の越前海岸をデッキから独占したい旅には強い選択肢になります。"
        ),
        "specs": [
            ("対象客室", "PRIVATE VILLA「CYAN 思案（sauna suite）」（一棟貸切型・全施設のうちサウナ付帯はこの1棟のみ）"),
            ("広さ・定員", "146.73㎡（テラス含む）・定員8名（ダブルベッド×2／シングル布団×4、2ベッドルーム）"),
            ("サウナ種別", "プライベートバレルサウナ（日本海パノラマビューのデッキに設置）"),
            ("セルフロウリュ", "公式サイトに明記がないため確認中"),
            ("水風呂", "専用水風呂の公式明記がないため確認中（海を望むジャグジーバスあり）"),
            ("外気浴・休憩", "越前海岸を望むプライベートデッキあり"),
            ("その他の設備", "海を望むジャグジーバス、IHキッチン・調理器具・越前漆器の食器・越前焼の酒器、BBQグリル（ガスグリルは3〜11月）、プロジェクター（Netflix・YouTube対応）。チェックイン15:00以降／チェックアウト10:00まで",),
            ("所在地・アクセス", "〒910-3553 福井県福井市蒲生町19-6-1／北陸自動車道・福井ICから車で約1時間、JR福井駅から車で約1時間（路線バス約70分「蒲生第3」下車徒歩10分）"),
            ("価格", "公式の静的最低料金は未確認（公式予約ページで日程・人数ごとの料金を確認、予約時の事前決済のみ）"),
            ("公式確認日", "2026年12月9日（公式サイトのSTAYページ・ACTIVITYページ・ACCESSページで確認）<br><a href=\"../standards.html\">掲載基準と確認方法</a>"),
        ],
        "notes": [
            "プライベートサウナが付帯するのは「SUITE VILLA CYAN（思案）」のみであることが公式サイトのACTIVITYページに明記されています。もう1棟の「UKAN（海寛）」および「CAMP HOTEL（緩暇・余白・織波）」はジャグジー付きですがサウナは付かないため、必ずCYANを選んでください。",
            "専用水風呂の有無およびロウリュの可否は公式サイト上で確認できていません。冷まし方やストーブの使い方は予約前に施設へ確認してください。",
            "支払いは予約時の事前決済のみで、キャンセル受付は宿泊日の2日前23:59までです。チェックアウトの10:00を過ぎると再入室できなくなります。",
        ],
        "area_agoda": [
            ("asunowa-fukui", "足羽川リトアート asunowa（福井）", "福井県福井市"),
            ("housen-ruri", "グランディア芳泉 瑠璃（あわら温泉）", "福井県あわら市（あわら温泉）"),
            ("hotel-ao-kanazawa", "HOTEL AO KANAZAWA（金沢）", "石川県金沢市"),
        ],
        "same_pref": [
            ("asunowa-fukui", "足羽川リトアート asunowa（福井）"),
            ("housen-ruri", "グランディア芳泉 瑠璃（あわら温泉）"),
        ],
        "related": [
            ("../articles/villa-cottage-sauna-rooms.html", "一棟貸し・ヴィラのサウナ付きの宿79軒"),
            ("../articles/outdoor-air-bath-sauna-rooms.html", "外気浴ができるサウナ付き客室・宿90軒"),
            ("../articles/barrel-sauna-rooms.html", "バレルサウナのある宿33軒"),
            ("../area/chubu/fukui.html", "福井県のサウナ付きの宿一覧（6軸比較）"),
            ("../area/chubu.html", "中部地方のサウナ付きの宿一覧"),
        ],
    },
    {
        "slug": "sauna-core-niyodogawa",
        "name": "SAUNA CORE GLAMPING（高知・仁淀川町）",
        "short_name": "SAUNA CORE GLAMPING",
        "title": "SAUNA CORE GLAMPING（高知・仁淀川）｜棟・ヴィラ専用サウナ｜サウなお宿",
        "desc": "高知県仁淀川町の1日2組限定・一棟貸切宿「SAUNA CORE GLAMPING」。全2棟（YURAGI・SHIZUKU、各16畳・最大6名）にセルフロウリュ可能な専用サウナ、3〜25℃調整可能なチラー付き水風呂、露天風呂を完備。素泊まり20,000円〜／名を公式確認。",
        "area": "shikoku",
        "area_name": "四国地方",
        "pref": "高知県",
        "pref_slug": "kochi",
        "addr": "高知県吾川郡仁淀川町田村281-1",
        "location_spec": "〒781-1522 高知県吾川郡仁淀川町田村281-1／高知市内から車で約1時間〜1時間15分（無料駐車場完備）、JR佐川駅から黒岩観光バス乗換「仁淀川町役場前」下車タクシー約2〜3分",
        "sauna_type": "villa",
        "couple_basis": ["1日2組限定の一棟貸切ヴィラ全2棟（YURAGI・SHIZUKU）定員最大6名・専用ロウリュサウナとチラー付き水風呂"],
        "official_url": "https://saunacore0501.com/shukuhakupuran/",
        "price_range_ld": "素泊まり 20,000円〜／名（税込）",
        "amenities_ld": ["棟・敷地内専用サウナ", "セルフロウリュ", "チラー付き水風呂", "露天風呂", "外気浴スペース"],
        "room_confirm": "一棟貸切プライベートヴィラ「YURAGI（揺）」／「SHIZUKU（雫）」",
        "lead": (
            "高知市内から車を走らせて仁淀川の上流へ入ると、澄んだ青色の川面と山の静けさに包まれる。"
            "1日2組だけの一棟貸切ヴィラに入り、自分たちだけのサウナ室で石に水をかけてセルフロウリュの蒸気を浴びる。"
            "汗が噴き出したら、3℃から25℃まで好みの水温に絞れるチラー付きプライベート水風呂へ一気に沈み、外気浴チェアに身を預けて川のせせらぎと風を聞く。"
            "仕上げに専用露天風呂で湯けむりの向こうの仁淀ブルーを眺める、熱・冷・湯が1棟の中で完結するリトリートです。"
        ),
        "points_heading": "注目したいポイント",
        "points": [
            "<strong>3℃〜25℃で水温を指定できるチラー付き専用水風呂。</strong>季節で水温がぬるくなりがちなアウトドア系ヴィラにあって、YURAGI・SHIZUKUの両棟ともチラー付きのプライベート水風呂を備え、真夏でも鋭い冷たさを作れます。",
            "<strong>雰囲気で選べる全2棟ともサウナ・水風呂・露天風呂を完備。</strong>落ち着いた灯りの和モダン空間「YURAGI（揺）」と、自然光が入る明るい「SHIZUKU（雫）」の2棟構成で、どちらを選んでも宿泊者専用のロウリュサウナ・チラー水風呂・露天風呂・16畳客室（ベッド4台・最大6名）が付きます。",
            "<strong>素泊まり20,000円〜／名から会席・BBQまで公式料金が明快。</strong>専用キッチンで自由に持ち込める素泊まり（20,000円〜／名・税込）のほか、冬季のカンパチしゃぶ会席（28,000円〜／名）、通年のステーキ会席（29,000円〜／名）、夏季BBQ（26,000円〜／名）まで公式に料金が開示されています。",
        ],
        "editorial": (
            "高知県では高知市街の「hotel nansui」、南国市の「ROSH」に続く3軒目です。"
            "これまでの県内2軒はいずれも水風呂の有無が未確認でしたが、仁淀川町のこの宿が加わったことで、高知県内で初めて「セルフロウリュ＋チラー付き水風呂＋外気浴＋露天風呂」がすべて公式確認済みの宿を選べるようになりました。"
        ),
        "specs": [
            ("対象客室", "一棟貸切プライベートヴィラ「YURAGI（揺）」・「SHIZUKU（雫）」（1日2組限定・全2棟とも専用サウナ付き）"),
            ("広さ・定員", "客室16畳（ベッド4台）・1棟につき宿泊定員最大6名"),
            ("サウナ種別", "宿泊者専用の完全貸切プライベートサウナ"),
            ("セルフロウリュ", "可（両棟ともセルフロウリュ可能と公式明記）"),
            ("水風呂", "あり（3℃〜25℃の範囲で水温調整可能なチラー付きプライベート水風呂）"),
            ("外気浴・休憩", "仁淀ブルーを望む専用外気浴スペース・外気浴チェアあり"),
            ("その他の設備", "宿泊者専用プライベート露天風呂、専用キッチン、BBQスペース、シャワー付き個室・更衣室、65インチテレビ（YouTube・Netflix対応）。水着・バスタオル・サウナポンチョ（各500円）等のレンタルあり。宿泊チェックイン15:00〜、ペット同伴不可"),
            ("所在地・アクセス", "〒781-1522 高知県吾川郡仁淀川町田村281-1／高知市内から車で約1時間〜1時間15分（無料駐車場完備）、JR佐川駅から黒岩観光バス乗換「仁淀川町役場前」下車タクシー約2〜3分"),
            ("価格", "素泊まり20,000円〜／名（税込）。1泊2食付きは夏季BBQ 26,000円〜／名、冬季カンパチしゃぶ会席28,000円〜／名、通年ステーキ会席29,000円〜／名（すべて税込・食事付きは土日祝10％加算、公式サイト確認）"),
            ("公式確認日", "2026年12月9日（公式サイトの客室案内YURAGI・SHIZUKU、宿泊プラン、よくある質問、会社概要で確認）<br><a href=\"../standards.html\">掲載基準と確認方法</a>"),
        ],
        "notes": [
            "公式料金は「1名あたり（税込）」の表示です。1棟あたりの宿泊最小人数条件が公式サイトに明記されていないため、当サイトの予算帯比較（1室・1棟総額基準）では参考表示としています。宿泊人数に応じた総額は公式オンライン予約画面で確認してください。",
            "YURAGI・SHIZUKUは10:00〜14:00の時間帯に日帰り貸切枠（2部制）があり、清掃・準備ののち15:00から宿泊者のチェックインが始まります。",
            "チラー水風呂は3℃まで下げられますが、極端な低温は身体への負担が大きいため、体調に合わせて無理のない水温で使うよう公式に案内されています。",
            "道中に一部道幅の狭い箇所があるため、車での来訪時は対向車に注意してください。ペット同伴での宿泊はできません。",
        ],
        "area_agoda": [
            ("hotel-nansui", "hotel nansui（高知）", "高知県高知市上町1丁目7-12"),
            ("lepo-chahal", "HOTEL LEPO CHAHAL（松山）", "愛媛県松山市（松山三越内）"),
            ("soratomori", "東道後のそらともり（東道後温泉郷）", "愛媛県松山市・東道後温泉郷"),
        ],
        "same_pref": [
            ("hotel-nansui", "hotel nansui（高知）"),
            ("rosh-nankoku", "ROSH"),
        ],
        "related": [
            ("../articles/self-loyly-sauna-rooms.html", "セルフロウリュができるサウナ付き客室・宿102軒"),
            ("../articles/cold-bath-sauna-rooms.html", "水風呂付きのサウナ付き客室・宿138軒"),
            ("../articles/villa-cottage-sauna-rooms.html", "一棟貸し・ヴィラのサウナ付きの宿79軒"),
            ("../articles/outdoor-air-bath-sauna-rooms.html", "外気浴ができるサウナ付き客室・宿90軒"),
            ("../articles/chiller-cold-bath-rooms.html", "チラー付き水風呂のある宿"),
            ("../area/shikoku/kochi.html", "高知県のサウナ付きの宿一覧（6軸比較）"),
            ("../area/shikoku.html", "四国地方のサウナ付きの宿一覧"),
        ],
    },
]


def esc(s: str) -> str:
    return html_lib.escape(html_lib.unescape(str(s)), quote=True)


def write_new_hotel_pages() -> None:
    for h in NEW_HOTELS:
        slug = h["slug"]
        url = f"https://saunaoyado.com/hotel/{slug}.html"
        ld_obj = {
            "@context": "https://schema.org",
            "@type": "LodgingBusiness",
            "name": h["short_name"],
            "url": url,
            "description": h["desc"],
            "image": "https://saunaoyado.com/assets/ogp.jpg",
            "address": {
                "@type": "PostalAddress",
                "addressCountry": "JP",
                "addressRegion": h["pref"],
                "streetAddress": h["addr"],
            },
            "amenityFeature": [
                {"@type": "LocationFeatureSpecification", "name": am, "value": True}
                for am in h["amenities_ld"]
            ],
            "sameAs": [h["official_url"]],
        }
        if h["price_range_ld"]:
            ld_obj["priceRange"] = h["price_range_ld"]

        ld_bc = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "トップ", "item": "https://saunaoyado.com/"},
                {"@type": "ListItem", "position": 2, "name": f"{h['area_name']}の宿一覧", "item": f"https://saunaoyado.com/area/{h['area']}.html"},
                {"@type": "ListItem", "position": 3, "name": f"{h['pref']}の宿一覧", "item": f"https://saunaoyado.com/area/{h['area']}/{h['pref_slug']}.html"},
                {"@type": "ListItem", "position": 4, "name": h["short_name"], "item": url},
            ],
        }

        points_li = "\n".join(f"<li>{pt}</li>" for pt in h["points"])
        spec_rows = "".join(f"<tr><th>{esc(k)}</th><td>{v}</td></tr>" for k, v in h["specs"])
        notes_li = "".join(f"<li>{esc(n)}</li>" for n in h["notes"])
        agoda_li = "".join(
            f'<li><a href="{s}.html"><span class="area-agoda-name">{esc(nm)}</span><span class="area-agoda-loc">{esc(lc)}</span></a></li>'
            for s, nm, lc in h["area_agoda"]
        )
        same_pref_li = "".join(f'<li><a href="{s}.html">{esc(nm)}</a></li>' for s, nm in h["same_pref"])
        rel_li = "\n".join(f'<li><a href="{u}">{esc(lbl)}</a></li>' for u, lbl in h["related"])

        couple_text = "／".join(h["couple_basis"])
        html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(h['title'])}</title><meta name="description" content="{esc(h['desc'])}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{esc(h['title'])}"><meta property="og:description" content="{esc(h['desc'])}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{json.dumps(ld_obj, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_bc, ensure_ascii=False)}</script></head><body>
{STD_HEADER}
<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{h['area']}.html">{esc(h['area_name'])}の宿一覧</a><span class="sep">›</span><a href="../area/{h['area']}/{h['pref_slug']}.html">{esc(h['pref'])}の宿一覧</a><span class="sep">›</span><span class="current">{esc(h['short_name'])}</span></nav>
<h1>{esc(h['name'])}</h1>
<section class="hotel-scene-b2" data-scene-flow><p class="lead">{h['lead']}</p>
<h2>{esc(h['points_heading'])}</h2>
<ol class="scene-flow-b2">
{points_li}
</ol>
<p class="scene-stay-b2">{esc(h['editorial'])}</p></section>
<h2>スペック</h2>
<table class="spec">
{spec_rows}</table>
<p class="couple-confirm" data-couple-confirm><span class="fac-badge couple">2名宿泊可</span> カップル・夫婦での利用について、公式情報で確認できたこと：{esc(couple_text)}。<a href="../articles/couples-sauna-rooms.html">カップル・夫婦で楽しむサウナ付き客室の特集へ戻る</a></p>
<h2>注意点</h2>
<ul class="check">{notes_li}</ul>
<section class="hotel-cta-b2" id="reserve" aria-label="予約と対象客室の確認">
<div class="room-confirm" data-room-confirm><p>予約するのはこの部屋：{esc(h['room_confirm'])}</p><p>予約画面で、この客室名を選んでください。</p></div>
<div class="cta-slot"><a class="btn gold" href="{h['official_url']}" target="_blank" rel="noopener">公式サイトで空室・料金を確認</a><p>空室・料金は公式サイトでご確認ください。</p></div>
</section>
<section class="card area-agoda" aria-labelledby="area-agoda-h"><h2 id="area-agoda-h" class="area-agoda-title">同じエリアでagoda予約できる宿<span class="pr-label">PR</span></h2><p class="area-agoda-lead">{esc(h['area_name'])}で、agodaの予約リンクを設置済みの宿です。同じ{esc(h['pref'])}の宿があれば先に並べています。リンク先は当サイトの施設ページです。</p><ul class="area-agoda-list">{agoda_li}</ul><p class="area-agoda-note">※予約リンクの設置状況で選んでおり、おすすめ順ではありません。サウなお宿はアフィリエイト広告（PR）を利用しており、リンク先の施設ページにはagodaの広告リンクがあります。</p></section>
<!-- agy-r5-same-pref:start --><section class="same-pref-hotels" data-same-pref><h2>同じ都道府県の他のサウナ付きの宿</h2><ul>{same_pref_li}</ul></section><!-- agy-r5-same-pref:end -->
<h2>関連リンク</h2>
<ul>
{rel_li}
<li>公式サイト: <a href="{h['official_url']}" target="_blank" rel="noopener">{h['official_url']} ↗</a>（公式サイト）</li>
</ul>
</main>
{STD_FOOTER_TAIL}"""
        (ROOT / "hotel" / f"{slug}.html").write_text(html, encoding="utf-8")
        print("wrote hotel page:", slug)


def update_master_json_and_generators() -> dict:
    # 1. data/sauna-type.json
    st_path = ROOT / "data" / "sauna-type.json"
    st_map = json.loads(st_path.read_text(encoding="utf-8"))
    for h in NEW_HOTELS:
        st_map[h["slug"]] = h["sauna_type"]
    st_path.write_text(json.dumps(dict(sorted(st_map.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 2. generate_site_data.py の COUPLE_VERIFIED にも正本として追記（冪等）
    gsd_path = ROOT / "generate_site_data.py"
    gsd_txt = gsd_path.read_text(encoding="utf-8")
    for h in NEW_HOTELS:
        if f'"{h["slug"]}":' not in gsd_txt:
            entry = f'    "{h["slug"]}": {json.dumps(h["couple_basis"], ensure_ascii=False)},\n'
            gsd_txt = gsd_txt.replace('"sou-rifu":', entry + '    "sou-rifu":', 1)
    gsd_path.write_text(gsd_txt, encoding="utf-8")

    # 3. price-data.json に sauna-core-niyodogawa を追加（冪等）
    pd_path = ROOT / "price-data.json"
    pd_full = json.loads(pd_path.read_text(encoding="utf-8"))
    pd_facs = pd_full["facilities"]
    pd_facs["sauna-core-niyodogawa"] = {
        "price_band": "15000-30000",
        "price_basis": "20,000円〜／名（税込・素泊まり／公式宿泊プランページ）",
        "price_budget_eligible": False,
        "price_min": 20000,
        "price_note": "1名あたり表示（1泊2食付きプランは26,000円〜29,000円〜／名・税込、土日祝10％加算）。1棟あたりの宿泊最小人数条件が公式未明記のため参考表示とし予算帯検索の対象外",
        "price_unit": "1名あたり",
        "price_checked": "2026-12-09",
        "price_recheck_by": "2027-06-09",
        "price_evidence": {
            "rate": {
                "basis": "素泊まりプラン 20,000円〜（お一人様／素泊まり・税込）",
                "source_url": "https://saunacore0501.com/shukuhakupuran/",
                "checked": "2026-12-09",
                "note": "公式宿泊プラン紹介ページおよびFAQページで同一金額を確認",
            },
            "room": {
                "basis": "一棟貸切プライベートヴィラ YURAGI（揺）・SHIZUKU（雫）全2棟対象",
                "source_url": "https://saunacore0501.com/situmon/",
                "checked": "2026-12-09",
                "note": "両棟とも専用プライベートサウナ・チラー付き水風呂・露天風呂完備",
            },
            "conditions": {
                "basis": "1名あたり税込・素泊まり（食事付きは土日祝10％加算）。宿泊最小人数条件の明記なし",
                "source_url": "https://saunacore0501.com/shukuhakupuran/",
                "checked": "2026-12-09",
                "note": "人数条件換算を行わず price_budget_eligible=false（参考表示）として収録",
            },
        },
    }
    pd_full["facilities"] = dict(sorted(pd_facs.items()))
    pd_path.write_text(json.dumps(pd_full, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 4. facilities.json に新規3軒のエントリを組み込み、集計値を再計算してから b2.enrich_facilities_json() を実行
    fac_path = ROOT / "facilities.json"
    fdata = json.loads(fac_path.read_text(encoding="utf-8"))
    existing_map = {f["slug"]: f for f in fdata["facilities"]}
    for h in NEW_HOTELS:
        slug = h["slug"]
        base_entry = existing_map.get(slug, {})
        base_entry.update({
            "slug": slug,
            "name": h["name"],
            "area": h["area"],
            "area_name": h["area_name"],
            "prefecture": h["pref"],
            "location": h["location_spec"],
            "has_agoda_a8": False,
            "couple_fit": True,
            "couple_basis": h["couple_basis"],
            "sauna_pair_ok": False,
            "url": f"hotel/{slug}.html",
            "photos": [],
            "official_url": h["official_url"],
        })
        if slug in pd_facs:
            pv = pd_facs[slug]
            base_entry["price_band"] = pv["price_band"]
            base_entry["price_min"] = pv["price_min"]
            base_entry["price_basis"] = pv["price_basis"]
            base_entry["price_note"] = pv["price_note"]
            base_entry["price_unit"] = pv["price_unit"]
            base_entry["price_budget_eligible"] = pv["price_budget_eligible"]
            base_entry["price_checked"] = pv["price_checked"]
            base_entry["price_recheck_by"] = pv["price_recheck_by"]
            base_entry["price_evidence"] = pv["price_evidence"]
        else:
            base_entry["price_band"] = "unknown"
            base_entry["price_min"] = None
            base_entry["price_basis"] = ""
        existing_map[slug] = base_entry

    fac_list = [existing_map[k] for k in sorted(existing_map.keys())]
    by_band = {
        b: sum(1 for f in fac_list if f.get("price_band", "unknown") == b)
        for b in ["under15000", "15000-30000", "30000-50000", "over50000", "unknown"]
    }
    areas_order = ["hokkaido", "tohoku", "kanto", "chubu", "kansai", "chugoku", "shikoku", "kyushu", "okinawa"]
    by_area = {k: sum(1 for f in fac_list if f["area"] == k) for k in areas_order}
    prefs = sorted({f["prefecture"] for f in fac_list if f.get("prefecture")})

    fdata["individual_pages"] = len(fac_list)
    fdata["total"] = len(fac_list) + fdata.get("supplementary", 1)
    fdata["prefectures"] = len(prefs)
    fdata["prefecture_list"] = prefs
    fdata["agoda_linked"] = sum(1 for f in fac_list if f.get("has_agoda_a8"))
    fdata["by_area"] = by_area
    fdata["price_confirmed"] = len(fac_list) - by_band["unknown"]
    fdata["by_price_band"] = by_band
    fdata["facilities"] = fac_list
    fac_path.write_text(json.dumps(fdata, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # b2.enrich_facilities_json() で6軸ラベル・スコア等を完全付与
    enriched = b2.enrich_facilities_json()
    fac_map = {f["slug"]: f for f in enriched["facilities"]}

    # 新規3軒の施設ページに b2.restructure_hotel_page を適用して 6軸スペック視覚パネル (agy-b2-spec6) を付与
    for h in NEW_HOTELS:
        hp = ROOT / "hotel" / f"{h['slug']}.html"
        b2.restructure_hotel_page(hp, fac_map[h["slug"]])

    return enriched


def update_neighbor_same_pref() -> None:
    """同じ県の既存6施設の .same-pref-hotels に新規施設リンクを追加し、「同じエリア〜」と重複しないよう保つ。"""
    for h in NEW_HOTELS:
        new_fn = f"{h['slug']}.html"
        new_li = f'<li><a href="{new_fn}">{esc(h["name"])}</a></li>'
        for peer_slug, _ in h["same_pref"]:
            hp = ROOT / "hotel" / f"{peer_slug}.html"
            t = hp.read_text(encoding="utf-8")
            if new_fn in t:
                continue
            t = re.sub(
                r'(<section class="same-pref-hotels"[^>]*><h2>同じ都道府県の他のサウナ付きの宿</h2><ul>)(.*?)(</ul></section>)',
                lambda m: m.group(1) + m.group(2) + new_li + m.group(3),
                t,
                count=1,
                flags=re.S,
            )
            hp.write_text(t, encoding="utf-8")
            print("updated same-pref in:", peer_slug)


def update_three_pref_pages(data: dict) -> None:
    """石川・福井・高知の3県ページを現行構造（6軸比較＋ItemList.item＋editorial）のまま更新。"""
    facs = data["facilities"]

    def sort_pref_facs(lst: list[dict]) -> list[dict]:
        return sorted(
            lst,
            key=lambda f: (
                0 if f.get("has_agoda_a8") and f.get("price_min") is not None else
                1 if f.get("has_agoda_a8") else
                2 if f.get("price_min") is not None else 3,
                f["name"],
            ),
        )

    editorial_patches = {
        "ishikawa": {
            "old_lead": '<p class="lead">石川県内の掲載は<strong>2軒</strong>、どちらも金沢市内です。全15室のホテルのフィンランド式スイートと、老舗旅館の「露天風呂の中のサウナ」と「客内のスチームサウナ」。同じ金沢でも、熱の形がまったく違う2軒です。</p>',
            "new_lead": '<p class="lead">石川県内の掲載は<strong>3軒</strong>。金沢市内のホテルスイートと老舗旅館の2軒に、加賀・山中温泉で鶴仙渓を望む老舗旅館の客室サウナが加わりました。街歩きの金沢か、渓谷と源泉露天風呂の山中温泉かで滞在の組み立てがはっきり分かれます。</p>',
            "insert_before": "<h2>選び方:",
            "addition": (
                '<h2>山中温泉で: 白鷺湯たわらやは鶴仙渓を望む2タイプにロウリュサウナと水風呂</h2>\n'
                '<p><a href="../../hotel/tawaraya-yamanaka.html">北陸・山中温泉 白鷺湯たわらや</a>は、鶴仙渓沿いに建つ老舗旅館です。サウナが付くのはMETOS社「iki」ストーブを備えた「サウナ＆源泉露天風呂付特別室」（定員6名）と、2025年10月に新設された「源泉露天風呂＆サウナ付き洋室ツイン」（定員2名）の2タイプ。どちらも客室内にセルフロウリュ可能なフィンランド式サウナ、専用水風呂、源泉露天風呂、渓谷向きのテラスがそろいます。石川県内でロウリュ・水風呂・外気浴の3点すべてが公式に確認できているのはこの宿です。</p>\n'
            ),
        },
        "fukui": {
            "old_lead": None,
            "new_lead": None,
            "insert_before": "<h2>選び方",
            "addition": (
                '<h2>越前海岸で: UMITOMAはCYAN棟のデッキに日本海を望むバレルサウナ</h2>\n'
                '<p><a href="../../hotel/umitoma-echizen.html">UMITOMA OCEANVIEW RESORT ECHIZEN</a>は、福井市西部の越前海岸に立つ一棟貸切型のプライベートヴィラです。対象は「SUITE VILLA CYAN（思案）」（146.73㎡・定員8名）の1棟のみで、海に向いたプライベートデッキに専用バレルサウナとジャグジーを備えます。水風呂とロウリュ可否は公式未確認のため確認中としていますが、福井市街の川沿いスイート（asunowa）・あわら温泉の旅館特別室（芳泉）とはまったく違う、日本海の夕陽を正面にする一棟貸しです。</p>\n'
            ),
        },
        "kochi": {
            "old_lead": None,
            "new_lead": None,
            "insert_before": "<h2>選び方:",
            "addition": (
                '<h2>仁淀川町で: SAUNA CORE GLAMPINGは全2棟にロウリュサウナと3〜25℃チラー水風呂</h2>\n'
                '<p><a href="../../hotel/sauna-core-niyodogawa.html">SAUNA CORE GLAMPING</a>（仁淀川町）は、仁淀ブルーの清流近くに立つ1日2組限定の一棟貸切ヴィラです。和モダンの「YURAGI（揺）」と開放的な「SHIZUKU（雫）」の全2棟（各16畳・最大6名）とも、宿泊者専用のセルフロウリュサウナ、3℃〜25℃で水温調整できるチラー付き水風呂、専用露天風呂、外気浴スペースを完備しています。素泊まり20,000円〜／名（税込）から会席・BBQプランまで公式料金が明記されており、高知県内で水風呂とロウリュまで公式確認できた一軒です。</p>\n'
            ),
        },
    }

    for area_slug, pref_name, pref_slug in [
        ("chubu", "石川県", "ishikawa"),
        ("chubu", "福井県", "fukui"),
        ("shikoku", "高知県", "kochi"),
    ]:
        p = ROOT / "area" / area_slug / f"{pref_slug}.html"
        t = p.read_text(encoding="utf-8")
        lst = sort_pref_facs([f for f in facs if f["area"] == area_slug and f["prefecture"] == pref_name])
        n = len(lst)

        # title / meta / og / intro count
        t = re.sub(rf"{pref_name}のサウナ付き客室・プライベートサウナ宿\d+軒", f"{pref_name}のサウナ付き客室・プライベートサウナ宿{n}軒", t)
        t = re.sub(rf"プライベートサウナのある宿\d+軒を、公式情報の確認ベースで", f"プライベートサウナのある宿{n}軒を、公式情報の確認ベースで", t)
        t = re.sub(rf"プライベートサウナのある宿、計\d+軒を掲載しています", f"プライベートサウナのある宿、計{n}軒を掲載しています", t)

        # ItemList JSON-LD ("item" キー厳守)
        il_obj = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{pref_name}のサウナ付き客室とプライベートサウナのある宿",
            "numberOfItems": n,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": f["name"],
                    "item": f"https://saunaoyado.com/hotel/{f['slug']}.html",
                }
                for i, f in enumerate(lst)
            ],
        }
        t = re.sub(
            r'<script type="application/ld\+json">\{"@context":\s*"https://schema\.org",\s*"@type":\s*"ItemList".*?\}</script>',
            f'<script type="application/ld+json">{json.dumps(il_obj, ensure_ascii=False)}</script>',
            t,
            count=1,
            flags=re.S,
        )

        # 6軸比較ブロックを b2.build_pref_comparison_block で再生成
        comp_block = b2.build_pref_comparison_block(lst, "../../")
        t = re.sub(
            r"<!-- agy-b2-pref-compare:start -->.*?<!-- agy-b2-pref-compare:end -->",
            comp_block,
            t,
            count=1,
            flags=re.S,
        )

        # 編集部解説セクションの軒数と新規施設紹介追記（冪等）
        ep = editorial_patches[pref_slug]
        if ep["old_lead"] and ep["old_lead"] in t:
            t = t.replace(ep["old_lead"], ep["new_lead"], 1)
        else:
            t = re.sub(
                rf'(<section class="area-editorial"[^>]*>\s*<p class="lead">[^<]*?<strong>)\d+軒(</strong>)',
                rf"\g<1>{n}軒\2",
                t,
                count=1,
            )
        new_slug_for_pref = [h["slug"] for h in NEW_HOTELS if h["pref_slug"] == pref_slug][0]
        if f"{new_slug_for_pref}.html" not in t[t.find("<!-- agy-editorial-merge:start -->"):]:
            ins_idx = t.find(ep["insert_before"], t.find("<!-- agy-editorial-merge:start -->"))
            if ins_idx != -1:
                t = t[:ins_idx] + ep["addition"] + t[ins_idx:]

        p.write_text(t, encoding="utf-8")
        print("updated pref page:", p.relative_to(ROOT), "count=", n)


def update_two_region_pages(data: dict) -> None:
    """area/chubu.html (50->52) と area/shikoku.html (15->16) を更新し ItemList と可視リンクを完全一致させる。"""
    facs = data["facilities"]

    for area_slug, jp_short, jp_full in [
        ("chubu", "中部", "中部地方"),
        ("shikoku", "四国", "四国地方"),
    ]:
        p = ROOT / "area" / f"{area_slug}.html"
        t = p.read_text(encoding="utf-8")
        area_facs = [f for f in facs if f["area"] == area_slug]
        n_area = len(area_facs)

        # title / description / og / h2
        t = re.sub(rf"{jp_short}のサウナ付き客室・プライベートサウナ宿\d+軒", f"{jp_short}のサウナ付き客室・プライベートサウナ宿{n_area}軒", t)
        t = re.sub(rf"プライベートサウナのある宿\d+軒の一覧", f"プライベートサウナのある宿{n_area}軒の一覧", t)
        t = re.sub(rf"{jp_full}の掲載施設（全\d+軒）", f"{jp_full}の掲載施設（全{n_area}軒）", t)

        if area_slug == "chubu":
            t = re.sub(r"三重の\d+軒で、掲載エリアの中で", f"三重の{n_area}軒で、掲載エリアの中で", t)
            t = re.sub(r'(<!-- agy-editorial-merge:start -->.*?<strong>)\d+軒(</strong>)', rf"\g<1>{n_area}軒\2", t, count=1, flags=re.S)
        elif area_slug == "shikoku":
            t = re.sub(r"徳島・香川・愛媛・高知の\d+軒。", f"徳島・香川・愛媛・高知の{n_area}軒。", t)
            t = t.replace("<strong>15軒</strong>（徳島3・香川7・愛媛3・高知2）", f"<strong>{n_area}軒</strong>（徳島3・香川7・愛媛3・高知3）")
            if "sauna-core-niyodogawa.html" not in t[t.find("<!-- agy-editorial-merge:start -->"):]:
                t = t.replace(
                    "湯船が要る旅なら nansui 側、庭と土のサウナが目的の日は ROSH、と条件がはっきり分かれます。</p>",
                    "さらに仁淀川町の<a href=\"../hotel/sauna-core-niyodogawa.html\">SAUNA CORE GLAMPING</a>は全2棟の一棟貸切で、セルフロウリュサウナと3〜25℃のチラー付き水風呂・専用露天風呂がそろいます。街なかスイートの nansui、空港近くの古民家アースバッグの ROSH、清流そばでチラー水風呂まで備える SAUNA CORE と、3軒の役割がきれいに対比できます。</p>",
                    1,
                )

        # 都道府県カード (.pref-list) とジャンプナビと phase2-p1-5 県別施設リストを更新
        target_prefs = [("石川県", "ishikawa"), ("福井県", "fukui")] if area_slug == "chubu" else [("高知県", "kochi")]
        for pref_name, pref_slug in target_prefs:
            pfacs = sorted([f for f in area_facs if f["prefecture"] == pref_name], key=lambda x: x["name"])
            pn = len(pfacs)
            names_preview = "、".join(esc(f["name"].split("（")[0]) for f in pfacs[:3]) + (" ほか" if pn > 3 else "")
            t = re.sub(
                rf'<div class="card"><span class="badge">\d+軒</span><h3><a href="{area_slug}/{pref_slug}\.html">{pref_name}</a></h3><p>[^<]*</p></div>',
                f'<div class="card"><span class="badge">{pn}軒</span><h3><a href="{area_slug}/{pref_slug}.html">{pref_name}</a></h3><p>{names_preview}</p></div>',
                t,
                count=1,
            )
            t = re.sub(rf'<a href="#pref-{pref_slug}">{pref_name}（\d+）</a>', f'<a href="#pref-{pref_slug}">{pref_name}（{pn}）</a>', t)
            li_items = "".join(
                f'<li class="area-fac"><a href="../hotel/{f["slug"]}.html">{esc(f["name"])}</a><span class="area-fac-loc">{esc(f["location"])}</span></li>'
                for f in pfacs
            )
            t = re.sub(
                rf'<h3 id="pref-{pref_slug}">{pref_name}の宿（\d+軒）</h3><ul class="area-fac-list">.*?</ul>',
                f'<h3 id="pref-{pref_slug}">{pref_name}の宿（{pn}軒）</h3><ul class="area-fac-list">{li_items}</ul>',
                t,
                count=1,
                flags=re.S,
            )

        # 可視リンク順に合わせた ItemList JSON-LD 再構築（validate_site.py 検査6 の ID集合完全一致保証）
        vis_slugs = []
        for hm in re.findall(r'href="\.\./hotel/([\w-]+)\.html"', t):
            if hm not in vis_slugs:
                vis_slugs.append(hm)
        fac_by_slug = {f["slug"]: f for f in area_facs}
        il_obj = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{jp_full}の客室サウナ付きホテル",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": fac_by_slug[s]["name"],
                    "item": f"https://saunaoyado.com/hotel/{s}.html",
                }
                for i, s in enumerate(vis_slugs)
                if s in fac_by_slug
            ],
            "numberOfItems": len(vis_slugs),
        }
        t = re.sub(
            r'<script type="application/ld\+json">\{"@context":\s*"https://schema\.org",\s*"@type":\s*"ItemList".*?\}</script>',
            f'<script type="application/ld+json">{json.dumps(il_obj, ensure_ascii=False)}</script>',
            t,
            count=1,
            flags=re.S,
        )

        p.write_text(t, encoding="utf-8")
        print("updated region page:", p.relative_to(ROOT), "count=", n_area, "vis=", len(vis_slugs))


def update_search_and_top_and_hubs(data: dict) -> None:
    facs = data["facilities"]
    total = data["individual_pages"]
    confirmed = data["price_confirmed"]
    elig = [f for f in facs if f.get("price_min") is not None and f.get("price_budget_eligible", True)]
    n_elig = len(elig)
    n_excl = confirmed - n_elig
    n_couple = sum(1 for f in facs if f.get("couple_fit"))
    n_p3 = sum(1 for f in facs if (f.get("capacity_max") or 0) >= 3)
    n_p4 = sum(1 for f in facs if (f.get("capacity_max") or 0) >= 4)
    by_area = data["by_area"]

    pref_counts = {}
    for f in facs:
        ps = b2.PREF_SLUG.get(f.get("prefecture", ""))
        if ps:
            pref_counts[ps] = pref_counts.get(ps, 0) + 1

    # --- 1. search/index.html に新規3軒の <li class="fac-item"> を追加 ---
    sp = ROOT / "search" / "index.html"
    st = sp.read_text(encoding="utf-8")
    for h in NEW_HOTELS:
        slug = h["slug"]
        if f"../hotel/{slug}.html" in st:
            continue
        f = next(x for x in facs if x["slug"] == slug)
        ps = h["pref_slug"]
        thumb_cls = "ft-room" if h["sauna_type"] == "room" else "ft-villa"
        thumb_chr = "客" if h["sauna_type"] == "room" else "棟"
        place_lbl = "場所：客室内" if h["sauna_type"] == "room" else "場所：棟・敷地内専用"
        price_badge = ""
        if f.get("price_min") is not None:
            price_badge = f'<span class="fac-badge price">公式表記：{esc(f["price_basis"])}</span>'
        li_html = (
            f'<li class="fac-item" data-fac-item data-price-group="none" data-area="{h["area"]}"'
            f' data-pref="{ps}" data-capacity="{f["capacity_max"]}" data-sauna-type="{h["sauna_type"]}"'
            f' data-couple="1">'
            f'<span class="fac-thumb {thumb_cls}" aria-hidden="true">{thumb_chr}</span>'
            f'<a class="fac-name" href="../hotel/{slug}.html">{esc(f["name"])}</a>'
            f'<span class="fac-meta">{esc(h["pref"])}</span>'
            f'<span class="fac-badge stype">{place_lbl}</span>'
            f'<span class="fac-badge couple">2名宿泊可｜{esc("／".join(h["couple_basis"]))}</span>'
            f'{price_badge}</li>\n'
        )
        st = st.replace("</ul>", li_html + "</ul>", 1)
    sp.write_text(st, encoding="utf-8")

    # b2.update_search_page で新規 li の6軸属性と設備チップ件数を一括更新
    b2.update_search_page(data)

    # search/index.html の残りの件数表記（meta/見出し/種別チップ/セレクト/料金文）を更新
    st = sp.read_text(encoding="utf-8")
    n_room = sum(1 for f in facs if "room" in f["sauna_type"].split())
    n_villa = sum(1 for f in facs if "villa" in f["sauna_type"].split())
    n_priv = sum(1 for f in facs if "private" in f["sauna_type"].split())
    st = re.sub(r"プライベートサウナのある宿\d+軒を、人数・予算", f"プライベートサウナのある宿{total}軒を、人数・予算", st)
    st = re.sub(r"<p>\d+軒を、人数・予算・地域・サウナの種類で絞れます。</p>", f"<p>{total}軒を、人数・予算・地域・サウナの種類で絞れます。</p>", st)
    st = re.sub(r"場所：客室内（\d+）", f"場所：客室内（{n_room}）", st)
    st = re.sub(r"場所：棟・敷地内専用（\d+）", f"場所：棟・敷地内専用（{n_villa}）", st)
    st = re.sub(r"利用条件：貸切・プライベート（\d+）", f"利用条件：貸切・プライベート（{n_priv}）", st)
    st = re.sub(r"すべての地域（全\d+軒）", f"すべての地域（全{total}軒）", st)
    st = re.sub(r"指定なし（全\d+軒）", f"指定なし（全{total}軒）", st)
    st = re.sub(r'(<option value="2">)2人で（\d+軒）(</option>)', rf"\g<1>2人で（{n_couple}軒）\2", st)
    st = re.sub(r'(<option value="3">)3人で（\d+軒）(</option>)', rf"\g<1>3人で（{n_p3}軒）\2", st)
    st = re.sub(r'(<option value="4">)4人以上（\d+軒）(</option>)', rf"\g<1>4人以上（{n_p4}軒）\2", st)
    for a_slug, a_cnt in by_area.items():
        st = re.sub(rf'(<option value="{a_slug}">[^<（]+（)\d+軒(）</option>)', rf"\g<1>{a_cnt}軒\2", st)
    for p_slug, p_cnt in pref_counts.items():
        st = re.sub(rf'(<option value="{p_slug}"[^>]*>[^<（]+（)\d+軒(）</option>)', rf"\g<1>{p_cnt}軒\2", st)
    st = re.sub(r"料金を確認できたのは\d+軒。", f"料金を確認できたのは{confirmed}軒。", st)
    st = re.sub(r"公式確認できた\d+軒のうち", f"公式確認できた{confirmed}軒のうち", st)
    st = re.sub(r"比べられる\d+軒だけが", f"比べられる{n_elig}軒だけが", st)
    sp.write_text(st, encoding="utf-8")
    print("updated search/index.html")

    # --- 2. index.html（再生成せず該当箇所のみ差し替え） & en/index.html ---
    ip = ROOT / "index.html"
    it = ip.read_text(encoding="utf-8")
    repl_gen = {
        "total": str(total),
        "pages": str(total),
        "agoda": str(data["agoda_linked"]),
        "couple": str(n_couple),
        "price": str(confirmed),
    }
    for k, v in repl_gen.items():
        it = re.sub(rf'(<[^>]*data-gen="{k}"[^>]*>)[^<]*', rf"\g<1>{v}", it)
    for a_slug, a_cnt in by_area.items():
        it = re.sub(rf'(<[^>]*data-gen-area="{a_slug}"[^>]*>)[^<]*', rf"\g<1>{a_cnt}", it)
        it = re.sub(rf'(<option value="{a_slug}">[^<（]+（)\d+軒(）</option>)', rf"\g<1>{a_cnt}軒\2", it)
    for p_slug, p_cnt in pref_counts.items():
        it = re.sub(rf'(<option value="{p_slug}"[^>]*>[^<（]+（)\d+軒(）</option>)', rf"\g<1>{p_cnt}軒\2", it)

    it = re.sub(r"サウナ付き客室のあるホテル・旅館\d+軒｜", f"サウナ付き客室のあるホテル・旅館{total}軒｜", it)
    it = re.sub(r"プライベートサウナのある宿\d+軒を、対象客室", f"プライベートサウナのある宿{total}軒を、対象客室", it)
    it = re.sub(r"すべての地域（全\d+軒）", f"すべての地域（全{total}軒）", it)
    it = re.sub(r"指定なし（全\d+軒）", f"指定なし（全{total}軒）", it)
    it = re.sub(r'(<option value="2">)2人で（\d+軒）(</option>)', rf"\g<1>2人で（{n_couple}軒）\2", it)
    it = re.sub(r'(<option value="3">)3人で（\d+軒）(</option>)', rf"\g<1>3人で（{n_p3}軒）\2", it)
    it = re.sub(r'(<option value="4">)4人以上（\d+軒）(</option>)', rf"\g<1>4人以上（{n_p4}軒）\2", it)
    it = re.sub(r"料金を公式確認できた\d+軒のうち、同じ条件で金額を比べられる\d+軒", f"料金を公式確認できた{confirmed}軒のうち、同じ条件で金額を比べられる{n_elig}軒", it)
    it = re.sub(r"料金確認済み\d+軒のうち、同条件で金額を比べられる予算帯対象は\d+軒", f"料金確認済み{confirmed}軒のうち、同条件で金額を比べられる予算帯対象は{n_elig}軒", it)
    it = re.sub(
        r"料金を公式確認できた\d+軒のうち、同じ条件で比べられる\d+軒を3つの価格帯に並べました（単位や人数条件が異なる残り\d+軒",
        f"料金を公式確認できた{confirmed}軒のうち、同じ条件で比べられる{n_elig}軒を3つの価格帯に並べました（単位や人数条件が異なる残り{n_excl}軒",
        it,
    )
    ip.write_text(it, encoding="utf-8")
    print("updated index.html counts in-place")

    ep = ROOT / "en" / "index.html"
    if ep.exists():
        et = ep.read_text(encoding="utf-8")
        for k, v in repl_gen.items():
            et = re.sub(rf'(<[^>]*data-gen="{k}"[^>]*>)[^<]*', rf"\g<1>{v}", et)
        for a_slug, a_cnt in by_area.items():
            et = re.sub(rf'(<[^>]*data-gen-area="{a_slug}"[^>]*>)[^<]*', rf"\g<1>{a_cnt}", et)
        et = re.sub(r"\b265 stays across 47 prefectures", f"{total} stays across 47 prefectures", et)
        ep.write_text(et, encoding="utf-8")
        print("updated en/index.html")

    # --- 3. articles/couples-sauna-rooms.html ---
    cp_path = ROOT / "articles" / "couples-sauna-rooms.html"
    ct = cp_path.read_text(encoding="utf-8")
    st_map = json.loads((ROOT / "data" / "sauna-type.json").read_text(encoding="utf-8"))
    couples = [f for f in facs if f.get("couple_fit")]

    def _stage(f):
        tps = st_map.get(f["slug"], "").split()
        bs = " ".join(f.get("couple_basis") or [])
        if "room" in tps:
            return 1
        if "villa" in tps or re.search(r"一棟貸|棟貸し|1日1組|一日一組|完全貸切|一軒家", bs):
            return 2
        return 3

    s1 = sum(1 for f in couples if _stage(f) == 1)
    s2 = sum(1 for f in couples if _stage(f) == 2)
    s3 = sum(1 for f in couples if _stage(f) == 3)
    ct = re.sub(r"カップルで泊まるサウナ付き客室の宿\d+軒", f"カップルで泊まるサウナ付き客室の宿{n_couple}軒", ct)
    ct = re.sub(r"公式で確認した\d+軒", f"公式で確認した{n_couple}軒", ct)
    ct = re.sub(r"掲載\d+軒のうち、確認できた\d+軒", f"掲載{total}軒のうち、確認できた{n_couple}軒", ct)
    ct = re.sub(r"掲載\d+軒のうち、条件を確認できた\d+軒です。", f"掲載{total}軒のうち、条件を確認できた{n_couple}軒です。", ct)
    ct = re.sub(
        r"部屋にサウナがあり2名以上で泊まれる宿が\d+軒、棟・ヴィラごと貸切が\d+軒、館内の貸切サウナを2人で使える宿が\d+軒です",
        f"部屋にサウナがあり2名以上で泊まれる宿が{s1}軒、棟・ヴィラごと貸切が{s2}軒、館内の貸切サウナを2人で使える宿が{s3}軒です",
        ct,
    )
    for a_slug, a_jp in [("chubu", "中部地方"), ("shikoku", "四国地方")]:
        ac_n = sum(1 for f in couples if f["area"] == a_slug)
        ct = re.sub(rf"{a_jp}の2人で泊まれる宿（\d+軒から代表3軒）", f"{a_jp}の2人で泊まれる宿（{ac_n}軒から代表3軒）", ct)
        ct = re.sub(rf"{a_jp}の2名で泊まれる宿 全\d+軒を条件検索で見る", f"{a_jp}の2名で泊まれる宿 全{ac_n}軒を条件検索で見る", ct)
    cp_path.write_text(ct, encoding="utf-8")
    print("updated couples-sauna-rooms.html:", n_couple, (s1, s2, s3))

    # --- 4. articles/budget-*.html 3本 ---
    for bf in ["budget-under-30000.html", "budget-30000-50000.html", "budget-over-50000.html"]:
        bp = ROOT / "articles" / bf
        bt = bp.read_text(encoding="utf-8")
        bt = re.sub(
            r"料金確認済み\d+軒のうち、同じ条件で比べられる\d+軒から",
            f"料金確認済み{confirmed}軒のうち、同じ条件で比べられる{n_elig}軒から",
            bt,
        )
        bt = re.sub(
            r"掲載全\d+軒のうち、料金を公式確認できたのは\d+軒。そのうち、([^。]*?)比べられる\d+軒だけを予算帯に掲載しています。残りの\d+軒",
            rf"掲載全{total}軒のうち、料金を公式確認できたのは{confirmed}軒。そのうち、\1比べられる{n_elig}軒だけを予算帯に掲載しています。残りの{n_excl}軒",
            bt,
        )
        bp.write_text(bt, encoding="utf-8")
    print("updated budget hub pages:", confirmed, n_elig, n_excl)

    # --- 5. articles/sauna-rooms-nationwide.html ---
    np = ROOT / "articles" / "sauna-rooms-nationwide.html"
    nt = np.read_text(encoding="utf-8")
    nt = re.sub(r"全国\d+軒をエリア・都道府県別に", f"全国{total}軒をエリア・都道府県別に", nt)
    nt = re.sub(r"<h2>中部地方のサウナ付き客室（\d+軒）</h2>", f"<h2>中部地方のサウナ付き客室（{by_area['chubu']}軒）</h2>", nt)
    nt = re.sub(r"<h2>四国地方のサウナ付き客室（\d+軒）</h2>", f"<h2>四国地方のサウナ付き客室（{by_area['shikoku']}軒）</h2>", nt)
    for p_slug, p_jp in [("ishikawa", "石川県"), ("fukui", "福井県"), ("kagawa", "香川県"), ("kochi", "高知県")]:
        nt = re.sub(rf'(/{p_slug}\.html">){p_jp}（\d+軒）(</a>)', rf"\g<1>{p_jp}（{pref_counts[p_slug]}軒）\2", nt)
    np.write_text(nt, encoding="utf-8")
    print("updated sauna-rooms-nationwide.html")

    # --- 6. articles/index.html のカード説明文にある全国265軒/カップル249軒等も同期 ---
    aip = ROOT / "articles" / "index.html"
    ait = aip.read_text(encoding="utf-8")
    ait = re.sub(r"カップルで泊まるサウナ付き客室の宿\d+軒", f"カップルで泊まるサウナ付き客室の宿{n_couple}軒", ait)
    ait = re.sub(r"掲載\d+軒のうち、確認できた\d+軒をエリア別に", f"掲載{total}軒のうち、確認できた{n_couple}軒をエリア別に", ait)
    ait = re.sub(r"全国\d+軒をエリア・都道府県別に", f"全国{total}軒をエリア・都道府県別に", ait)
    aip.write_text(ait, encoding="utf-8")

    # --- 7. sitemap.xml に新規3施設の URL を追加 ---
    smp = ROOT / "sitemap.xml"
    smt = smp.read_text(encoding="utf-8")
    for h in NEW_HOTELS:
        loc = f"https://saunaoyado.com/hotel/{h['slug']}.html"
        if loc not in smt:
            smt = smt.replace("</urlset>", f"<url><loc>{loc}</loc><lastmod>2026-12-09</lastmod></url>\n</urlset>")
    smp.write_text(smt, encoding="utf-8")
    print("updated sitemap.xml with 3 new hotels")


def main() -> int:
    write_new_hotel_pages()
    data = update_master_json_and_generators()
    update_neighbor_same_pref()
    update_three_pref_pages(data)
    update_two_region_pages(data)
    update_search_and_top_and_hubs(data)
    print("ALL DONE: individual_pages =", data["individual_pages"], "price_confirmed =", data["price_confirmed"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
