#!/usr/bin/env python3
import re, json
from pathlib import Path
ROOT=Path(__file__).parent
src=(ROOT/"hotel/sanu-awajishima-1st.html").read_text(encoding="utf-8")
header=src[src.index('<header'):src.index('<main>')]
footer=src[src.index('<footer'):]

def page(slug,title,desc,name,crumb_area,conclusion,spec,reasons,notes,related,extra,official):
    head=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#f7f1e5"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "LodgingBusiness", "name": "{name}", "url": "https://saunaoyado.com/hotel/{slug}.html", "description": "{desc}"}}</script></head><body>
'''
    specrows="".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in spec)
    rel="".join(f'<li><a href="{u}">{t}</a></li>' for u,t in related)
    body=f'''<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/hokkaido.html">北海道地方の宿一覧</a><span class="sep">›</span><a href="../area/hokkaido/hokkaido.html">北海道地方の宿一覧</a><span class="sep">›</span><span class="current">{name}</span></nav>
<h1>{name}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<p class="lead">{conclusion}</p><div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象の棟・客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>
<h2>スペック</h2>
<table class="spec">
{specrows}</table>
<h2>この宿の見どころ</h2>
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
<li><a href="../area/hokkaido.html">北海道地方の客室サウナ付きホテル一覧</a></li>
{rel}
<li>公式サイト: {official}</li>
</ul>
</main>
'''
    (ROOT/f"hotel/{slug}.html").write_text(head+header+body+footer,encoding="utf-8")
    print("wrote",slug)

CTA="2026年12月6日"
page("erusa-rusutsu",
"Erusa Rusutsu｜留寿都村、HARVIAのプライベートサウナ付き3LDK・120㎡の一棟ヴィラ｜サウなお宿",
"北海道虻田郡留寿都村のErusa Rusutsu。運営会社の公式発表と楽天トラベルの施設情報で、3LDK・120㎡・定員6名、フィンランドHARVIAストーブのプライベートサウナ、ルスツリゾートまで車で約2〜4分・無料送迎を確認。",
"Erusa Rusutsu（北海道・留寿都村）","",
"ここは<strong>ルスツで初めてのサウナ付き一棟ヴィラとして2025年5月に3棟同時に開いた宿</strong>です。3LDK・120㎡に6名まで泊まれ、洗面所の奥にフィンランドのHARVIAストーブを入れたプライベートサウナがあります。ゲレンデの宿ではなく、リゾートから車で数分の別荘側の滞在です。",
[("対象","一棟貸しヴィラ全棟のプライベートサウナ（運営会社の公式発表）"),
("サウナ種別","プライベートサウナ。ストーブはフィンランドHARVIA製（楽天トラベルの施設提供情報）"),
("セルフロウリュ","公式発表・施設情報で明記を確認できなかったため確認中"),
("水風呂","公式発表・施設情報で明記を確認できなかったため確認中"),
("外気浴・休憩","施設情報で明記を確認できなかったため確認中"),
("客室タイプ","3LDK・120㎡・定員6名（運営の公式物件一覧）。2025年5月に3棟同時オープン（公式発表）"),
("所在地・アクセス","北海道虻田郡留寿都村。ルスツリゾートまで車で約2〜4分、無料送迎あり（運営の公式物件一覧）"),
("公式確認日",CTA+"（運営会社の公式発表、運営の公式物件一覧、楽天トラベルの施設提供情報で確認）")],
["<strong>サウナ室が洗面・浴室の奥にある。</strong>楽天の施設案内は、大きな洗面台と浴室の先にプライベートサウナが続く動線を書いています。雪の日の移動が屋内で完結します。",
"<strong>120㎡を6名で使う一棟型。</strong>ホテルの1室ではなく3LDKの家なので、サウナの順番待ちをリビングで過ごせます。",
"<strong>ルスツリゾートの無料送迎がある。</strong>滑る日とサウナの日を分けずに組めます。"],
["水風呂とロウリュの有無は確認できていません。冷水シャワーで済ませる前提で検討してください。","料金は運営の公式物件一覧で1室94,500円〜と表示されていましたが、時期で変わるため予約画面で確認してください（当サイトでは価格帯バッジは付けていません）。"],
[("../articles/hokkaido-tohoku-sauna-rooms.html","北海道地方・東北地方で客室サウナ付きの宿を選ぶ")],
"ニセコ側の掲載がアンヌプリの1軒だったところに、ルスツ側の選択肢が入りました。同じ後志でも、ゲレンデ直結のホテルではなく、車で数分の家を借りる形です。",
"https://hana-pj.com/（HANA NISEKO RUSUTSU 公式サイト）")

page("sanu-niseko-1st",
"SANU 2nd Home ニセコ1st｜ニセコ町、全室プライベートサウナのCABIN MOSS、2025年11月30日開業｜サウなお宿",
"北海道虻田郡ニセコ町のSANU 2nd Home ニセコ1st。運営会社の公式発表で、2025年11月30日開業、SANU CABIN MOSS Large、全室プライベートサウナ、ゲレンデ至近を確認。一休.comの施設情報で4室・チェックイン15:00〜24:00／アウト11:00、住所はニセコ170-4を確認。",
"SANU 2nd Home ニセコ1st（北海道・ニセコ町）","",
"ここは<strong>SANUが北海道に初めて出した拠点で、2025年11月30日に開業しました</strong>。建物はSANU CABIN MOSS Large、全室にプライベートサウナが付き、黒い外観のキャビンがゲレンデ至近に並びます。淡路島1stと同じく会員制セカンドホームの拠点です。",
[("対象","全室のプライベートサウナ（運営会社の公式発表に明記）"),
("サウナ種別","プライベートサウナ（熱源・方式は公式発表で確認できなかったため確認中）"),
("セルフロウリュ","公式発表で明記を確認できなかったため確認中"),
("水風呂","公式発表で明記を確認できなかったため確認中。天窓付きの風呂は公式発表に記載"),
("外気浴・休憩","ベランダ（公式発表の外観説明。サウナの左にベランダ）"),
("客室タイプ","SANU CABIN MOSS Large、4室（一休.comの施設提供情報）"),
("利用の形","会員制セカンドホームサービス。ゲスト宿泊の可否・手続きは公式サイトの案内で確認"),
("所在地・アクセス","北海道虻田郡ニセコ町ニセコ170-4（一休.comの施設提供情報）。チェックイン15:00〜24:00／チェックアウト11:00"),
("開業","2025年11月30日開業（運営会社・株式会社SANUの公式発表）"),
("公式確認日",CTA+"（運営会社の公式発表と一休.comの施設提供情報で確認）")],
["<strong>全室サウナ付きが公式発表の売りになっている。</strong>「大開口のキャビンはゲレンデ至近で、全室にプライベートサウナを完備」と運営会社が書いています。",
"<strong>雪の季節の使い方がはっきりしている。</strong>冬はスキー拠点、春から秋はワーケーション拠点という位置づけが公式発表にあります。",
"<strong>淡路島1stと建物の考え方が違う。</strong>こちらはCABIN MOSSで、天窓付きの風呂と床暖房が公式発表の写真説明に出てきます。"],
["水風呂・ロウリュは公式発表で確認できていません。","会員制サービスのため、一般のホテル予約と同じ手順では泊まれない場合があります。公式サイトで最新の利用方法を確認してください。"],
[("../articles/hokkaido-tohoku-sauna-rooms.html","北海道地方・東北地方で客室サウナ付きの宿を選ぶ")],
"北海道地方のSANUはこのニセコが最初です。淡路島1stを載せたときと同じく、泊まり方そのものが通常のホテルと違う点を先に書いておきます。",
"https://2h.sa-nu.com/（SANU 2nd Home ブランドサイト）")

page("rusutsu-resort-wellness",
"ルスツリゾートホテル ウェルネスルーム｜留寿都村、客室バレルサウナと五右衛門風呂の水風呂｜サウなお宿",
"北海道虻田郡留寿都村泉川13のルスツリゾートホテル＆コンベンション。楽天トラベルの施設提供プラン情報と公式のウェルネス案内で、ウェルネスルーム・スイートのプライベートバレルサウナ（HARVIA、アロマロウリュ可）、五右衛門風呂スタイルの水風呂を確認。",
"ルスツリゾートホテル ウェルネスルーム（北海道・留寿都村）","",
"ここは<strong>大きなリゾートホテルの最上階側にある、客室にバレルサウナが入ったスイート</strong>です。HARVIAのストーブでアロマオイルのロウリュができ、水風呂は深さのある五右衛門風呂スタイル。一棟ヴィラのErusa Rusutsuとは、同じ留寿都でも泊まり方が正反対です。",
[("対象","ウェルネスルーム スイート（特別室サウナ付き／洋室ツイン）の客室バレルサウナ。対象はこの客室タイプのみ"),
("サウナ種別","プライベートバレルサウナ、HARVIA社製ストーブ（楽天トラベルの施設提供プラン情報）"),
("セルフロウリュ","可。アロマオイルを使ったロウリュが可能とプラン情報に明記"),
("水風呂","五右衛門風呂スタイルの水風呂（深さがありクールダウン用と明記）"),
("外気浴・休憩","屋外ソファとスイングベンチ（客室の案内）"),
("客室タイプ","ウェルネスルーム スイート／プレミアムスイートの2種。プレミアム側はプライベートサウナ・水風呂・温泉風呂に加え酸素カプセル等（公式のウェルネス案内）"),
("所在地・アクセス","北海道虻田郡留寿都村字泉川13（ルスツリゾートホテル＆コンベンション）"),
("利用条件","ウェルネスルームは16歳以上の大人を対象に設計、事前決済限定プランあり（プラン情報）"),
("公式確認日",CTA+"（公式のウェルネス案内と楽天トラベルの施設提供プラン情報で確認）")],
["<strong>水風呂の形まで決まっている。</strong>五右衛門風呂スタイルで深さがある、と施設側が書いています。バレルサウナのすぐあとの冷水が客室で完結します。",
"<strong>ロウリュにアロマオイルが使える。</strong>プラン情報に明記があります。香りを持ち込むのではなく、部屋の設備として用意されている側です。",
"<strong>リゾートの食事・温泉と組み合わせられる。</strong>一棟貸しと違い、館内のレストランとルスツ温泉「ことぶきの湯」が同じ滞在に入ります。"],
["対象はウェルネスルームの客室タイプだけです。通常客室には客室サウナはありません。","16歳以上を対象に設計された部屋です。小さい子ども連れの場合は施設へ確認してください。"],
[("../articles/hokkaido-tohoku-sauna-rooms.html","北海道地方・東北地方で客室サウナ付きの宿を選ぶ"),("erusa-rusutsu.html","Erusa Rusutsu（北海道・留寿都村）")],
"留寿都村に2軒目の掲載です。家を借りるErusaと、ホテルの最上階で済ませるこちら。同じ村で比べられるようになりました。",
"https://rusutsu.com/rusutsu-wellness/（公式・ルスツウェルネス）")
