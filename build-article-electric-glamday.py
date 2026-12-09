#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, io, re
BASE='/home/hatch/workspace/sauna-site/'
src=open(BASE+'articles/cold-water-bath-guide.html',encoding='utf-8').read()
HEADER=src[src.index('<header'):src.index('<main>')]
FOOTER=src[src.index('</main>')+len('</main>'):]

def make(slug,title,h1,desc,crumb,main_body):
    ld1=json.dumps({"@context":"https://schema.org","@type":"Article","headline":h1,"url":f"https://saunaoyado.com/articles/{slug}.html","author":{"@type":"Organization","name":"サウなお宿 編集部"},"datePublished":"2026-12-09"},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":"読みもの","item":"https://saunaoyado.com/#read"},{"@type":"ListItem","position":3,"name":crumb,"item":f"https://saunaoyado.com/articles/{slug}.html"}]},ensure_ascii=False)
    head=f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet">
<link rel="canonical" href="https://saunaoyado.com/articles/{slug}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://saunaoyado.com/articles/{slug}.html">
<script type="application/ld+json">{ld1}</script>
<script type="application/ld+json">{ld2}</script>
</head><body>
"""
    main=f"""<main class="wrap">
<p class="crumb"><a href="../index.html">トップ</a> ＞ 読みもの ＞ {crumb}</p>
<h1>{h1}</h1>
{main_body}
</main>
"""
    html=head+HEADER+main+FOOTER
    with io.open(BASE+'articles/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote article',slug)

# ---------- 1. 電気式サウナ特集 ----------
SLUG1='electric-sauna-rooms'
TITLE1='電気式サウナのあるサウナ付きの宿7軒｜ボタンひとつで熱が立つ、ロウリュできる電気式と、ロウリュ不可が公式に明記された宿まで'
H1_1='電気式サウナのあるサウナ付きの宿7軒 — 火を使わない熱の立ち方で選ぶ'
DESC1='掲載265軒のうち、サウナの熱源が電気式と公式に明記された7軒だけを紹介。Helo「Hanko」やHARVIAの電気ストーブでセルフロウリュができる4軒、ロウリュ確認中の2軒、電気式のためロウリュ不可と公式に書かれた黒川の1軒を、条件を分けて並べた。薪と電気が客室スタイルで分かれるEarthboat北軽井沢は分離掲載。'
BODY1="""<p class="meta">掲載265軒のうち、対象客室・棟のサウナが「電気式」と公式情報で明記された宿だけを集めました（2026年12月9日時点）。本編は7軒です。薪のように火を育てる時間はなく、熱の立ち上がりが読みやすいのが電気式の性格。ただしロウリュができるかどうかは熱源とは別の話で、できる宿・確認中の宿・公式に不可と書かれた宿が混ざります。そこを分けて並べました。</p>
<p class="lead">チェックインして荷物を置き、スイッチを入れて熱が立つまでの間に着替える。水をかければ蒸気が返ってくる棟もあれば、乾いた熱だけで静かに汗をかく棟もある。同じ電気式でも、その一巡の中身は宿ごとに違います。</p>
<h2>セルフロウリュができる電気式 — 水をかける楽しみまで付く4軒</h2>
<p><a href="../hotel/coco-villa-kujukuri.html">COCO VILLA 九十九里一宮</a>（千葉県長生郡一宮町）は、一棟貸しのサウナがHelo製「Hanko」の電気式で4名用と、メーカーと機種名まで公式に出ている。水風呂は2名用、外気浴のスペースも棟の中に揃う。海の町の棟で、熱と水の往復が敷地から出ずに完結する組み立てだ。</p>
<p><a href="../hotel/coco-villa-minakami.html">COCO VILLA みなかみ</a>（群馬県利根郡みなかみ町）は、室内のHARVIA製電気式サウナでセルフロウリュができる。デッキには水風呂と露天風呂が並ぶけれど、水風呂は冬季は利用できないと公式に書かれている。雪の季節に行くなら、冷ます手段は露天風呂側へ切り替わる前提で読んでほしい。</p>
<p><a href="../hotel/coco-villa-okinawa-nakijin.html">COCO VILLA 沖縄今帰仁</a>は、熱源が電気式・ストーブはHARVIAと公式のスペック表にあり、収容は3〜4名。セルフロウリュができ、水風呂にはチラー（saunature）が付いて収容1名という細部まで出ている。利用後はチェックアウトまでに水を抜くルールがあり、1日1組の棟らしい運用だ。サウナからプールへ続く動線も公式の売りになっている。</p>
<p><a href="../hotel/cova-kakuda.html">COVA KAKUDA</a>（三重県志摩市）は、HAMAAGE（106㎡）とMIHARASHI（85㎡）の2棟とも電気式ストーブのプライベートサウナで、両棟ともロウリュ可能と明記されている。水はチラー付きのコールドバスで、MIHARASHIは16℃と数字まで公式ニュースレターに出た。HAMAAGEは海に面したウッドデッキ、MIHARASHIは17㎡のテラスで外気浴の場所も棟で違う。</p>
<h2>ロウリュは確認中・不可 — 熱の形が先に決まっている3軒</h2>
<p><a href="../hotel/earthboat-saitama-kawajima.html">Earthboat Saitama Kawajima</a>（埼玉県比企郡川島町）は、全室プライベートサウナ付きの電気式で、水風呂は温水利用もできる。設備一覧に柄杓の記載はあるものの、ロウリュ可否の明記は確認中としている。ペットは種類・大きさ・頭数の制限なしという条件が、この宿のもう一つの看板だ。</p>
<p><a href="../hotel/hotel-anaga-totonou.html">HOTEL ANAGA</a>（兵庫県・淡路島）のTOTONOUスイート ～澄～は、125号室だけに付く電気式のプライベートサウナで、滞在中いつでも利用できる。外気浴は鳴門海峡を望むバルコニー。ロウリュと水風呂は公式の明記が取れていないため確認中とし、熱と景色だけが先に確定している部屋として読んでほしい。</p>
<p><a href="../hotel/rakuten-stay-villa-aso-kurokawa.html">Rakuten STAY VILLA 阿蘇黒川</a>（熊本県阿蘇郡南小国町）は、全5棟のプライベートサウナが電気式で24時間利用できる一方、ロウリュは「電気式のため不可」と公式に理由まで書かれている。不可が先に分かるのは、蒸気を期待して行く行き違いを防ぐ意味でむしろ親切な表示だ。水風呂と外気浴は確認中としている。</p>
<h2>客室スタイルで熱源が分かれる宿 — Earthboat北軽井沢は分離掲載</h2>
<p><a href="../hotel/earthboat-kitakaruizawa.html">Earthboat Kitakaruizawa</a>（群馬県吾妻郡嬬恋村）は、Hutが薪サウナ、Nomad／Nomad Deckが電気サウナと、同じ敷地で熱源が選べる。棟全体が電気式ではないため本編には数えず、ここに分けて置く。水風呂とインフィニティチェアがあり、露天風呂は一部客室が温泉だ。火を育てたい夜と、スイッチで済ませたい夜を、同じ池のほとりで選び分けられる。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>電気式でもロウリュの可否は宿ごとです。本編7軒のうち、できると公式確認できたのは4軒、確認中が2軒、公式に不可が1軒です。</li>
<li>COCO VILLA みなかみの水風呂は冬季利用不可です。冬に行く場合は冷ます手段を先に確かめてください。</li>
<li>HOTEL ANAGAのサウナは125号室のTOTONOUスイートだけです。他の客室には付きません。</li>
<li>薪の熱と比べたい人は<a href="wood-fired-sauna-rooms.html">薪サウナのある宿</a>の特集もどうぞ。熱源の違いは、滞在の時間の使い方の違いでもあります。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'電気式サウナのある宿',BODY1)

# ---------- 2. 軽井沢 GLAMDAY 2軒 ----------
SLUG2='glamday-karuizawa-sauna-rooms'
TITLE2='軽井沢町のGLAMDAY 2軒｜スイートの山ノ麓と、バスルームにサウナがある川ノ音、水風呂・ロウリュは両軒とも確認中と明記'
H1_2='軽井沢町のGLAMDAY 2軒 — 山ノ麓のスイートと、バスルームにサウナがある川ノ音'
DESC2='長野県北佐久郡軽井沢町で、既存の軽井沢特集に入っていないGLAMDAYの2軒だけを紹介。山ノ麓はホテルスイート客室のプライベートサウナ（CEDAR 定員2〜7名）、川ノ音は全室のバスルーム内サウナ（定員最大6名）。水風呂とロウリュは両軒とも公式の明記が確認できていないため確認中と明記し、山ノ麓の価格は運営発表の目安として扱う。'
BODY2="""<p class="meta">長野県北佐久郡軽井沢町の掲載はこれまで3軒ありましたが、同じ町にもう2軒、GLAMDAYの宿が入っています（2026年12月9日時点）。この2軒は<a href="karuizawa-sauna-rooms.html">軽井沢・北軽井沢のサウナ付きの宿</a>の特集には入っていないため、ブランドを揃えて別にまとめました。どちらも水風呂とロウリュの公式の明記が確認できておらず、その点は隠さず書きます。</p>
<p class="lead">夕方に着いて、部屋の熱に入る。山ノ麓ではスイートの中で汗をかき、外気浴のスペースへ出る。川ノ音ではバスルームのサウナから隣のテラスへ、そのまま風を受けに行く。軽井沢の夜の冷えた空気が、2軒とも外気浴の相方です。</p>
<h2>GLAMDAY STYLE HOTEL 山ノ麓 — スイート客室のプライベートサウナ</h2>
<p><a href="../hotel/glamday-yamanofumoto.html">GLAMDAY STYLE HOTEL 山ノ麓</a>は、ホテルスイート客室にプライベートサウナが付く形で、外気浴のスペースも公式に案内されている。カップル確認の材料になったのは「山ノ麓 CEDAR 定員2〜7名・プライベートサウナ＋外気浴スペース」という客室側の情報で、部屋の単位で熱が完結する。水風呂とセルフロウリュは公式の明記を確認できていないため確認中。価格は運営発表で190,000円〜と出ているが、発表時点の目安として扱い、現行の金額は予約画面で確かめてほしい。</p>
<h2>GLAMDAY STYLE HOTEL 川ノ音 — 全室のバスルームにサウナ</h2>
<p><a href="../hotel/glamday-kawanone.html">GLAMDAY STYLE HOTEL 川ノ音</a>は、SARASARA／SOUSOUの客室タイプで定員最大6名、全室のバスルームにサウナが備わる形だ。外気浴は隣接するテラスで取れると運営発表にある。バスルーム内という置き場所のため、水風呂の独立した槽があるかどうかは公式の明記がなく確認中とし、ロウリュも同じく確認中としている。公式の静的料金は取れていないため、金額は書かない。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水風呂とロウリュは両軒とも確認中です。水で冷ます一巡や蒸気が必須なら、予約前に宿へ直接確認してください。</li>
<li>山ノ麓の190,000円〜は運営発表の目安です。現行価格の正本は予約画面の表示です。</li>
<li>川ノ音のサウナはバスルーム内です。独立したサウナ室の形を期待すると置き場所が違うため、客室タイプ（SARASARA／SOUSOU）まで見て選んでください。</li>
<li>軽井沢・北軽井沢の他の3軒は<a href="karuizawa-sauna-rooms.html">軽井沢・北軽井沢のサウナ付きの宿3軒</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'軽井沢町のGLAMDAY 2軒',BODY2)

def bump(s, pat, delta):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
added_t=added_a=0
for slug,h1,blurb,sec,pat in [
  (SLUG1,H1_1,'特集。熱源が電気式と公式に明記された7軒だけを集めました。ロウリュができる4軒、確認中の2軒、公式に不可の1軒を条件で分けて並べています。','特集（',r'特集（(\d+)本）'),
  (SLUG2,H1_2,'エリア深掘り。軽井沢町のGLAMDAY 2軒だけを集めました。スイートの山ノ麓と、バスルームにサウナがある川ノ音です。水風呂・ロウリュは両軒とも確認中と明記しています。','エリア深掘り（',r'エリア深掘り（(\d+)本）')]:
    if slug not in s:
        card=f'<div class="card rv"><h3><a href="articles/{slug}.html">{h1}</a></h3><p>{blurb}</p></div>\n'
        sec_i=s.find(sec); i=s.find('<div class="card rv">', sec_i); assert i>=0, slug
        s=s[:i]+card+s[i:]
        if sec.startswith('特集'): added_t+=1
        else: added_a+=1
if added_t: s=bump(s, r'特集（(\d+)本）', added_t)
if added_a: s=bump(s, r'エリア深掘り（(\d+)本）', added_a)
io.open(p,'w',encoding='utf-8').write(s)
print('top updated', added_t, added_a)
