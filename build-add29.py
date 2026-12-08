#!/usr/bin/env python3
import re, json
from pathlib import Path
ROOT=Path(__file__).parent
src=(ROOT/"hotel/sauna-cottage-akiu.html").read_text(encoding="utf-8")
header=src[src.index('<header'):src.index('<main>')]
footer=src[src.index('<footer'):src.index('</body>')]
D="2026年12月6日"

def page(slug,title,desc,name,area,area_name,pref,pref_slug,addr,conclusion,spec,reasons,notes,related,extra,official):
    ld=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":name.split("（")[0],"url":f"https://saunaoyado.com/hotel/{slug}.html","description":desc,"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":addr}},ensure_ascii=False)
    head=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld}</script></head><body>
'''
    specrows="".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in spec)
    rel="".join(f'<li><a href="{u}">{t}</a></li>' for u,t in related)
    body=f'''<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{area}.html">{area_name}の宿一覧</a><span class="sep">›</span><a href="../area/{area}/{pref_slug}.html">{pref}の宿一覧</a><span class="sep">›</span><span class="current">{name.split("（")[0]}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{conclusion}</p><div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の棟・客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>
<h2>スペック</h2>
<table class="spec">
{specrows}</table>
<h2>滞在の楽しみ</h2>
<ol>
{''.join(f"<li>{r}</li>" for r in reasons)}
</ol>
<h2>注意点</h2>
<ul class="check">{''.join(f"<li>{n}</li>" for n in notes)}</ul>
<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。</p><span class="cta-pending">agodaリンク準備中</span></div>
<h2>スペックから読み解く滞在のポイント</h2>
<p>{extra}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{area}.html">{area_name}の客室サウナ付きホテル一覧</a></li>
{rel}
<li>公式サイト: {official}</li>
</ul>
</main>
'''
    (ROOT/f"hotel/{slug}.html").write_text(head+header+body+footer+"</body></html>\n",encoding="utf-8")
    print("wrote",slug)

# 1 Arkwood Terrace
page("arkwood-terrace-zao",
"旅の邸宅 アークウッドテラス｜蔵王・遠刈田温泉、温泉とサウナ小屋のある155㎡の一棟コテージ｜サウなお宿",
"宮城県刈田郡蔵王町遠刈田温泉字八山4-462の旅の邸宅 アークウッドテラス。公式サイトで、約155㎡・最大9名の一棟貸し、天然温泉の内風呂（ヒノキ浴槽）と露天風呂、サウナ小屋（専用プラン予約が必要・利用8:00〜20:00・水着着用）、チェックイン15:00／アウト10:00を確認。",
"旅の邸宅 アークウッドテラス（宮城・蔵王町）","tohoku","東北地方","宮城県","miyagi","宮城県刈田郡蔵王町遠刈田温泉字八山4-462",
"チェックインは蔵王山水苑の入口にあるカフェで済ませ、車で5〜10分走ってコテージの鍵を開けます。リビングの窓の先は蔵王連峰で、夕方は山に日が落ちる側です。ヒノキの内風呂には天然温泉が引かれ、庭には露天風呂とサウナ小屋。熱くなったらウッドデッキに出て、山の空気で冷まします。<strong>ただしサウナは「付いている」だけでは使えません。専用プランで予約した人だけが入れる仕組み</strong>で、ここを読み違えると現地で入れないまま帰ることになります。",
[("対象","一棟貸しコテージ全体（約155㎡）のサウナ小屋。利用はサウナ専用プランの予約者に限る"),
("サウナ種別","サウナ小屋（棟の外に設置）。熱源・ロウリュ可否は公式サイトに明記なし（未確認）"),
("水風呂","専用の水風呂の明記なし。露天風呂（温泉ではない）と天然温泉の内風呂があり、冷まし方はデッキの外気浴が中心と読むのが正確です"),
("外気浴・休憩","大型ウッドデッキあり。デッキ・テラスの利用は7:00〜20:00（近隣への配慮で静かに使う場合は除く）"),
("客室タイプ","4BR。和室8畳・和室6畳・洋室2室（セミダブル各2台）。最大9名（未就学児の添い寝2名まで）。駐車場は普通車4台無料"),
("その他の設備","内風呂は天然温泉（ヒノキ浴槽）、露天風呂あり。キッチン（IH）・洗濯乾燥機・全室エアコン。ナイトウェアの用意なし"),
("所在地・アクセス","宮城県刈田郡蔵王町遠刈田温泉字八山4-462（蔵王山水苑内）。東北自動車道・白石IC／村田ICから車で約15分、白石蔵王駅から車で約30分、仙台駅から高速バス約50分（小妻坂バス停下車）。チェックイン場所は棟とは別（15:00〜20:00はサカイコーヒー蔵王山水苑前店、20:00以降は山水苑管理事務所）で、棟までは車で5〜10分"),
("公式確認日",D+"（公式サイト「旅の邸宅」本体の施設ページで確認）")],
["<strong>温泉とサウナが、どちらも「ついで」ではない。</strong>内風呂は源泉の天然温泉、サウナは庭の小屋。熱→水ではなく熱→外気→温泉という、蔵王ならではの順番が組めます。",
"<strong>155㎡に9名まで。蔵王山水苑という管理された別荘地の中</strong>なので、初めての一棟貸しでもチェックインと管理事務所の受け皿があります。",
"<strong>リビングから蔵王連峰の夕日が見える</strong>と公式が明記しています。サウナの後のデッキが、ちょうどその方角を向きます。"],
["サウナは専用プラン以外では使えません。通常プランで予約するとサウナ小屋には入れません。すでに予約済みの場合は公式の申込フォームから追加申請できます。","サウナの利用は8:00〜20:00、水着着用が必須です。夜遅くの回は組めません。","敷地内でのBBQ・焚き火・花火は禁止です（別荘地のルール）。夕食は自炊か外食の前提で計画してください。","チェックイン場所と棟は離れています。アメニティの受け取りは7:30〜20:00で、タオルは連泊でも1人1セットが基本です。"],
[("../articles/hokkaido-tohoku-sauna-rooms.html","北海道地方・東北地方で客室サウナ付きの宿を選ぶ"),("../articles/winter-sauna-rooms.html","冬の客室サウナの楽しみ方"),("sauna-cottage-akiu.html","秋保のサウナコテージ（宮城・仙台）")],
"宮城の掲載は仙台・秋保側に寄っていましたが、蔵王側に温泉付きの一棟が入りました。同じ「旅の邸宅」には蔵王の棟が複数ありますが、サウナ小屋があると公式に確認できたのはこのアークウッドテラスだけです。他の棟と名前で混同しないよう、予約時は棟名まで確認してください。",
"https://www.tabinoteitaku.jp/miyagi/zao/arc-wood-terrace-villa/（公式サイト）")

# 2 Sunset SPA Resort AJI
page("sunset-spa-aji",
"Sunset SPA Resort AJI by SETO CLAS｜高松・庵治、砂浜まで徒歩30秒、サウナとL字プールの一棟ヴィラ｜サウなお宿",
"香川県高松市庵治町のSunset SPA Resort AJI by SETO CLAS。ホスト提供情報で、2026年2月開業、1日1組の一棟貸し、屋外のプライベートサウナ（適温80〜100℃・水着着用）、L字型プール（水深約1m・通年利用可・温水ではない）、定員6名・3寝室、チェックイン16:00／アウト11:00を確認。",
"Sunset SPA Resort AJI by SETO CLAS（香川・高松市）","shikoku","四国地方","香川県","kagawa","香川県高松市庵治町",
"庵治の砂浜まで歩いて30秒。夕方、リビングの窓いっぱいに瀬戸内海の夕日が入ってくる時間に到着して、荷物を置いたら屋外のサウナへ。ホストの案内ではサウナ室の適温は80〜100℃、出たら隣のL字プールに腰まで浸かって、波の音を聞きながら冷まします。水風呂ではなくプールで冷ます設計なので、冬は水の冷たさがそのまま来ます。<strong>温水プールではない</strong>ことは、ホスト自身がはっきり書いています。",
[("対象","一棟貸しヴィラ全体（1日1組）の屋外プライベートサウナ"),
("サウナ種別","屋外サウナ。適温は80〜100℃とホストが案内。水着着用。熱源・ロウリュ可否は明記なし（未確認）"),
("水風呂","専用の水風呂の明記なし。冷まし先は屋外プール（L字型、メイン約4m×3m＋通路部約5.3m×1.4m、水深約1m）。通年利用可だが温水ではない"),
("外気浴・休憩","テラスあり。砂浜まで徒歩30秒（ホスト案内。じゃらんでは徒歩1分表記）"),
("客室タイプ","3寝室（キング1＋布団1組／セミダブル2台／セミダブル2台）。定員6名（乳幼児も定員に含む）。駐車場は敷地内と仮設駐車場で合計5台まで"),
("その他の設備","瀬戸内海を望むジャグジー付き浴室、薪ストーブと床暖房、BBQセットと焚き火（手ぶら可の案内）、キッチン・ドラム式洗濯乾燥機。ペット不可、全館・敷地内禁煙"),
("所在地・アクセス","香川県高松市庵治町。砂浜まで徒歩30秒〜1分、最寄りは八栗駅で車での来訪をホストが推奨。スーパー・マルナカ八栗店まで車で約6分、ファミリーマート高松庵治店まで徒歩約10分。チェックイン16:00／チェックアウト11:00、無人運営のため荷物の事前受取・預かりは不可"),
("開業","2026年2月開業（ホスト提供情報）"),
("公式確認日",D+"（Airbnbのホスト提供情報で確認。開業・設備はじゃらんの施設紹介でも裏取り）")],
["<strong>プールの形が「冷ますため」に読める。</strong>L字の通路部（約5.3m×1.4m）は泳ぐより浸かるための幅で、サウナの隣に置かれています。水深約1mは大人の腰から腹あたりです。",
"<strong>夕日に向いた一棟であること。</strong>リビングからの夕景をホストが第一に挙げていて、サウナの回を夕方に寄せると一日の組み立てが決まります。",
"<strong>冬の備えが具体的。</strong>薪ストーブと床暖房があり、寒い季節でも室内側が冷えません。プールの水は冷たいままなので、冬は「短く浸かる」前提です。"],
["プールは温水ではありません。冬に水風呂代わりに使う場合は、水温と体調に注意するようホストが明記しています。","サウナもプールも水着着用です。水着の持参を忘れると両方使えません。","無人運営です。荷物の事前送付・到着前の預かりはできません。","敷地内は全面禁煙で、花火も禁止です。ペットは不可です。"],
[("../articles/shikoku-sauna-rooms.html","四国地方で客室・貸切サウナ付きの宿を選ぶ"),("../articles/pool-after-sauna.html","サウナのあと、そのままプールへ入れる宿"),("../articles/aji-sauna-villas.html","庵治で海を見ながら入るサウナ付きヴィラの選び方"),("nagisato-villa-clover.html","NAGISATO VILLA CLOVER（香川・高松市）")],
"庵治には同じ2025〜26年に開いたサウナ付きヴィラがもう1軒（NAGISATO VILLA CLOVER）あります。違いは水で、こちらはプール、CLOVERは海とテラス。どちらも「水風呂」の明記はないので、水風呂の冷たさを主役にしたい人は、さぬきのSAND BEIGEのような舟形サウナ＋海という組み立てと比べて選んでください。",
"https://www.airbnb.com/rooms/1599258822945931130（ホスト提供情報）")

# 3 NAGISATO VILLA CLOVER
page("nagisato-villa-clover",
"NAGISATO VILLA CLOVER｜高松・庵治、2025年10月新築、全室オーシャンビューと海を見るサウナ、犬と泊まれる一棟｜サウなお宿",
"香川県高松市庵治町のNAGISATO VILLA CLOVER。ホスト提供情報で、2025年10月新築開業、1棟貸し、全室オーシャンビュー、海を見るプライベートサウナ（2階）、定員8名・2寝室（クイーン4台＋布団2組）、ドッグラン付き・小型／中型犬2頭まで可、砂浜まで徒歩1分を確認。",
"NAGISATO VILLA CLOVER（香川・高松市）","shikoku","四国地方","香川県","kagawa","香川県高松市庵治町",
"砂浜の目の前に立つ、2025年10月に建ったばかりの一棟です。2階に上がると寝室と並んでサウナがあり、窓の先は瀬戸内海。熱くなったらテラスに出て海風で冷まし、波の音を聞きながら腰を下ろします。全室が海側を向いているので、朝はリビングも寝室も同じ海から始まります。<strong>犬と泊まれるサウナ付きヴィラ</strong>は当サイトの掲載でも数が少なく、ドッグランまで付いています。",
[("対象","一棟貸しヴィラ全体のプライベートサウナ（2階）"),
("サウナ種別","海を見るプライベートサウナ。熱源・温度・ロウリュ可否はホスト情報に明記なし（未確認）"),
("水風呂","専用の水風呂の明記なし。冷まし方はテラスの海風と、目の前の海が前提の組み立てです"),
("外気浴・休憩","テラスあり。サウナの後にテラスで海風に当たる過ごし方をホストが案内"),
("客室タイプ","2寝室（クイーン4台＋布団2組）。定員8名（乳幼児も定員に含む）。1階はリビング・ダイニング・キッチンと屋外BBQスペース、2階に寝室・浴室・サウナ。駐車場は最大4台"),
("その他の設備","ドッグラン付き、ペット可（小型／中型犬2頭まで、宿泊前日までにワクチン証明書の提出が必要）。BBQセット2セット、キッチン一式、ドラム式洗濯乾燥機。全館・敷地内禁煙"),
("所在地・アクセス","香川県高松市庵治町。砂浜まで徒歩1分。スーパー・マルナカ八栗店まで車で約6分、ファミリーマート高松庵治町店まで徒歩約10分、イサム・ノグチ庭園美術館まで車で約6分。駅からは離れているため車での来訪をじゃらんが案内"),
("開業","2025年10月に新築開業（ホスト提供情報）"),
("公式確認日",D+"（Airbnbのホスト提供情報で確認。宿泊プランはじゃらんでも販売）")],
["<strong>サウナが2階の、海側にある。</strong>1階の共用部ではなく寝室フロアに置かれているので、夜と朝の「寝る前・起きてすぐ」の回が組みやすい配置です。",
"<strong>犬連れでサウナ付きを探す人には、ほぼ唯一の形。</strong>ドッグラン付きで2頭まで可。条件はワクチン証明書の事前提出です。",
"<strong>全室オーシャンビューをホストが明記。</strong>海まで徒歩1分で、BBQスペースも屋外にあります。"],
["水風呂の明記はありません。水風呂の温度で選びたい人は、スペック表のこの行を見落とさないでください。","チェックイン／アウトの時刻はホスト情報に明記がありませんでした。予約画面で確認してください。","無人運営です。荷物の事前受取・預かりはできません。","敷地内は全面禁煙で、花火も禁止です。商用撮影・ドローン撮影も禁止と案内されています。"],
[("../articles/shikoku-sauna-rooms.html","四国地方で客室・貸切サウナ付きの宿を選ぶ"),("../articles/aji-sauna-villas.html","庵治で海を見ながら入るサウナ付きヴィラの選び方"),("../articles/pet-friendly-sauna-rooms.html","犬と泊まれる客室サウナ付きの宿"),("sunset-spa-aji.html","Sunset SPA Resort AJI by SETO CLAS（香川・高松市）")],
"同じ庵治のSunset SPA Resort AJIと比べると、水の持ち方が正反対です。あちらはL字プールで浸かって冷ます、こちらはテラスと海風。犬連れかどうかでも答えが分かれます。庵治は高松市内から車で通える距離に、性格の違うサウナ付きヴィラが2軒並んだエリアになりました。",
"https://www.airbnb.com/rooms/1541748304851895912（ホスト提供情報）")

# sitemap
sm=ROOT/"sitemap.xml"; t=sm.read_text(encoding="utf-8")
for slug in ["arkwood-terrace-zao","sunset-spa-aji","nagisato-villa-clover"]:
    loc=f"https://saunaoyado.com/hotel/{slug}.html"
    if loc not in t:
        t=t.replace("</urlset>", f'<url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>0.8</priority></url>\n</urlset>')
sm.write_text(t,encoding="utf-8"); print("sitemap updated")
