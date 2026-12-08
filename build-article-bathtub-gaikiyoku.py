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

SLUG1='bathtub-cold-bath-sauna-rooms'
TITLE1='浴槽を水風呂にするサウナ付きの宿9軒｜チラー付きバスタブ、陶器風呂、温泉の湯船の転用まで'
H1_1='浴槽を水風呂にするサウナ付きの宿9軒 — 冷まし方は、湯船の数だけある'
DESC1='掲載265軒のうち、水風呂の形が「浴槽に冷水を張る方式」と公式に確認できた9軒だけを紹介。那覇のチラー付きバスタブ（16.5℃）、池袋の大型バスと氷、河口湖のテラスのバスタブ、有馬の内湯、相馬の陶器風呂、上田と宮古島の温泉・露天の湯船の転用まで、冷やし方の違いをそのまま書いています。'
BODY1="""<p class="meta">掲載は、水風呂専用の槽ではなく浴槽・湯船に冷水を張る方式が公式情報で確認できた9軒だけです（2026年12月9日時点）。専用の水風呂がある宿は数に入れていません。浴槽型は「水風呂がない宿」ではなく、冷まし方の設計が違う宿として読んでください。</p>
<p class="lead">熱いサウナ室を出て、歩いてすぐの湯船に冷水が張ってある。そのまま肩まで沈めば、湯船の縁に頭を預けて天井を見上げる休み方になる。那覇ではチラーが16.5℃を保ち、池袋では氷が用意され、河口湖ではテラスのバスタブが湖の風を受ける。同じ「浴槽の冷水」でも、冷やし方は宿ごとにまるで違う。</p>
<h2>専用に冷やす3軒 — チラー、氷、テラスのバスタブ</h2>
<p><a href="../hotel/androoms-naha.html">ホテル・アンドルームス那覇ポート</a>のサウナ付プレミアツイン（最上階・1室だけ、50㎡・定員3名）は、専用バスタブにチラー設備の冷水口があり、水温は16.5℃と数字まで公式に出ている。独立した水風呂槽ではない代わりに、温度の読みやすさは浴槽型の中でいちばんだ。HARVIA製ストーブは約80℃で調整が利き、セルフロウリュもできる。</p>
<p><a href="../hotel/hotel-hisoca-ikebukuro.html">hotel hisoca ikebukuro</a>（東京・池袋）は全32室にサウナがあり、大型バスでの冷水浴に、冷水浴用の氷の提供が付く。熱の形は客室タイプで分かれていて、檜造りのドライサウナブースかミストサウナブースのどちらかになる。サウナハットとサウナポンチョの貸し出しがあるのも、この宿の細かいところだ。湯船に氷が浮いて光る光景は、池袋の街の真ん中にいることをしばし忘れさせてくれる。</p>
<p><a href="../hotel/awaumi-kawaguchiko.html">AWAUMI富士河口湖リゾート</a>は全16棟に天然温泉風呂とフィンランド式ロウリュウサウナがあり、水風呂はテラスに置かれた水風呂用のバスタブが担う。湯船が屋外にある分、冷水に沈んだまま外の空気に触れられる造りだ。冷水から上がれば、テラスのまま湖の方から来る風を受けて休める。料金は42,000円〜／棟（プライベートキャビン、2名様1棟利用時の換算・運営予約ポータルの料金表）。</p>
<h2>湯船に冷水を張る4軒 — 内湯、バスタブ、陶器風呂</h2>
<p><a href="../hotel/arima-nebi.html">有馬温泉 nebi</a>（兵庫・有馬温泉）は、73〜94㎡の客室に金泉の露天風呂とプライベートサウナを持ち、水風呂は内湯に冷水を張って使う形が公式FAQに明記されている。温い湯と冷たい湯が同じ部屋に並ぶので、冷ましと温め直しを行き来できる。サウナの利用時間は14:00〜24:00と7:00〜11:00で、夜と朝の両方に熱の時間が開いている。</p>
<p><a href="../hotel/hokkaido-hotel.html">森のスパリゾート 北海道ホテル</a>（北海道・帯広）のサウナツイン「ととのえ」（31㎡・定員1〜3名）は、バスタブを水風呂として使う客室で、休む場所はテラスのととのい椅子2脚。料金は57,000円（税・サービス料込、公式客室ページの正規料金）。館内にはモール温泉の大浴場もあり、部屋の熱と大浴場の湯を同じ滞在で行き来できる点が他と違う。</p>
<p><a href="../hotel/niseko-northern-annupuri.html">ニセコノーザンリゾート・アンヌプリ</a>のデラックススイートルーム サウナ付き（60㎡）は、2025年12月のリニューアルで新設された客室だ。水風呂として十分な大きさのバスタブを備えたバスルーム、という説明は運営発表ベースで、セルフロウリュと外気浴の場所は公式で明記を確認できていない。ゲレンデを抱える宿の新しい一室として、条件の確認先まで含めて紹介する。</p>
<p><a href="../hotel/kanon-soma.html">碧ノ音</a>（福島・相馬 松川浦）は2025年10月に開いた全8室の宿で、陶器風呂を水風呂として使えると公式のお部屋ページが案内している。ロウリュウ可のサウナと露天風呂と専用テラスが同じ部屋にそろい、冷ます湯船の素材が陶器という点に、この宿らしい手触りがある。</p>
<h2>温泉・露天の湯船を転用する2軒</h2>
<p><a href="../hotel/earthboat-ueda-onsen.html">Earthboat Ueda Onsen</a>（長野・上田）は、薪ストーブのフィンランド式サウナの隣にある温泉露天風呂を、水風呂としても使えると公式サイトの設備表記に明記している。源泉は名湯「十福の湯」と同じで、標高約1,000mのからまつ林の中に立つ。温める湯船と冷ます湯船が一つの露天で兼ねる造りは、この9軒でもここだけだ。</p>
<p><a href="../hotel/panipani-miyako.html">J&amp;M RESORT PaniPani</a>（沖縄・宮古島）は1日1組のヴィラで、屋上の北欧式ドライサウナに加えてバスルームにスチームサウナもあり、熱の種類が2つある。水の側は露天風呂を水風呂として利用する形で、セルフロウリュの可否は公式で明記を確認できていない。熱が2種類ある分、冷まし方まで含めて一棟の中で完結する。</p>
<h2>予約前に確認したいこと</h2>
<ul class="check">
<li>水温が数字で公式に出ているのは那覇の16.5℃だけです。他の8軒は水温の明記がないため、冷たさにこだわる場合は予約前に宿へ確認してください。</li>
<li>浴槽型は専用槽と違い、冷水を張る準備が要る宿もあります。チェックイン後すぐ入れるかどうかは宿ごとに聞くのが確実です。</li>
<li>ニセコノーザンのバスタブの説明は運営発表ベースです。現行の客室案内で再確認してから予約してください。</li>
<li>専用の水風呂で選びたい場合は<a href="chiller-cold-bath-rooms.html">チラー付き特集（17軒）</a>と<a href="water-temperature-sauna-rooms.html">水温が数字で分かる特集（13軒）</a>、水風呂そのものがない宿は<a href="no-cold-bath-sauna-rooms.html">専用の水風呂がない特集（16軒）</a>からどうぞ。</li>
</ul>"""
make(SLUG1,TITLE1,H1_1,DESC1,'浴槽を水風呂にするサウナ付きの宿',BODY1)

SLUG2='outdoor-air-bath-guide'
TITLE2='外気浴の見方｜テラス・デッキ・バルコニー・庭、場所の言葉で変わる休み方'
H1_2='外気浴の見方 — 「あり」の一語の奥に、場所の違いがある'
DESC2='掲載265軒のうち外気浴の場所が公式に確認できたのは90軒で、内訳はテラス37軒、デッキ20軒、バルコニー・ベランダ6軒、庭5軒など。室内の休憩スペースが確認できた14軒と、公式で明記を確認できていない161軒の読み方まで、サウナのあとの休み場所の選び方をまとめました。'
BODY2="""<p class="meta">このガイドの数字は、掲載265軒の公式確認データの集計です（2026年12月9日時点）。外気浴の場所まで確認できたのは90軒、室内の休憩スペースとして確認できたのが14軒、残り161軒は公式で明記を確認できていません。「確認できていない」は「無い」とは別で、その読み方も最後に書いています。</p>
<p class="lead">サウナを出て、水で冷まして、外の空気の中で椅子に沈む。この数分のために客室サウナを選ぶ、という人は少なくないはずだ。ところが公式の案内では「外気浴あり」とだけ書かれることが多く、その場所がテラスなのか、デッキなのか、庭なのかで、休み方の景色はまったく変わってくる。</p>
<h2>場所の言葉を読み分ける — テラス37軒、デッキ20軒、庭5軒</h2>
<p>いちばん多いのはテラスで37軒。部屋に続く屋外の床で、部屋着のまま出られて、雨の日は軒の深さが効いてくる場所だ。次がデッキとウッドデッキの20軒で、こちらは一棟貸しやヴィラ型に多く、サウナ小屋のすぐ外に板の床が続く形が目立つ。バルコニーとベランダは合わせて6軒で、ホテルの客室型に付く。庭は5軒、海辺は1軒、そして場所を特定しない「外気浴スペースあり」が21軒ある。</p>
<p>言葉の違いは、そのまま動線の違いでもある。テラスとバルコニーは部屋の続きだから、冷えたらすぐ部屋に戻れる。デッキと庭は棟の外の空間で、夜は星や風の通り方が変わる。場所の言葉が公式に出ている宿は、その一語で休み時間の景色まで想像できる宿、という見方ができる。</p>
<h2>椅子まで見る — 寝転べるかどうかは別の確認</h2>
<p>場所が分かっても、そこに何が置いてあるかは別の話になる。インフィニティチェアの設置が公式に確認できた宿は12軒で、寝転ぶ姿勢で休めることが先に分かる。一方で椅子の明記がない宿では、座るだけなのか、寝転べるのかは公式の文面からは読み取れない。ととのい椅子2脚のように脚数まで出ている宿もあるので、椅子の行は場所の行と同じくらい丁寧に読む価値がある。</p>
<h2>外に出ない休み方もある — 室内の休憩スペース14軒</h2>
<p>外気浴の場所は確認できていないけれど、室内のととのいスペースが公式に確認できた宿が14軒ある。冬の寒い夜や雨の日は、外に出る形より室内で休める形のほうが合う場面もあるはずだ。客室にサウナがある宿の強みは、天候に左右されずに熱と水と休みを繰り返せることにもある。外か中かは優劣ではなく、季節と好みで選ぶ軸として持っておきたい。</p>
<h2>「確認中」161軒の読み方</h2>
<p>掲載265軒のうち161軒は、公式の文面で外気浴の明記を確認できていない。これは宿に休む場所がないという意味ではない。公式サイトが設備の列挙を最小限にしている宿では、椅子やデッキがあっても文章に出てこないことがある。当サイトでは確認できていないことを「確認中」と正直に書く方針のため、数字だけ見ると少なく見える。気になる宿があれば、予約前に「サウナのあとに座れる場所は、部屋の外にありますか」と具体的に聞いてみるのがいちばん確実だ。</p>
<h2>場所で選ぶなら</h2>
<ul class="check">
<li>テラスで休みたい場合は<a href="terrace-gaiki-sauna-rooms.html">テラスで外気浴できる特集（29軒）</a>、バルコニー派は<a href="balcony-gaiki-sauna-rooms.html">バルコニー特集（8軒）</a>からどうぞ。</li>
<li>室内で休む形は<a href="indoor-rest-sauna-rooms.html">外に出ずにととのう特集（12軒）</a>、椅子で選ぶなら<a href="infinity-chair-sauna-rooms.html">インフィニティチェア特集（12軒）</a>が入口になります。</li>
<li>熱と水と休みの3つがそろった宿は<a href="full-trio-sauna-rooms.html">熱・水・休が全部そろう特集（17軒）</a>にまとめています。</li>
</ul>"""
make(SLUG2,TITLE2,H1_2,DESC2,'外気浴の見方',BODY2)

def bump(s, pat, delta=1):
    m=re.search(pat, s); assert m, pat
    return s[:m.start(1)]+str(int(m.group(1))+delta)+s[m.end(1):]

# --- top index.html ---
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
# feature card
if SLUG1 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG1}.html">{H1_1}</a></h3><p>テーマ特集。水風呂の形が浴槽に冷水を張る方式と公式に確認できた9軒だけを集めました。那覇のチラー付きバスタブ（16.5℃）、池袋の大型バスと氷、河口湖のテラスのバスタブ、相馬の陶器風呂、上田と宮古島の湯船の転用まで、冷やし方の違いを開示しています。</p></div>\n'
    sec=s.find('特集（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'特集（(\d+)本）', 1)
    print('top feature card added')
# guide card
if SLUG2 not in s:
    card=f'<div class="card rv"><h3><a href="articles/{SLUG2}.html">{H1_2}</a></h3><p>ガイド。外気浴の場所が公式に確認できた90軒の内訳（テラス37／デッキ20／バルコニー・ベランダ6／庭5ほか）と、室内の休憩スペース14軒、「確認中」161軒の読み方をまとめました。場所の言葉で休み方が変わる点を開示しています。</p></div>\n'
    sec=s.find('選び方・入り方ガイド（'); assert sec>=0
    i=s.find('<div class="card rv">', sec); assert i>=0
    s=s[:i]+card+s[i:]
    s=bump(s, r'選び方・入り方ガイド（(\d+)本）', 1)
    print('top guide card added')
io.open(p,'w',encoding='utf-8').write(s)

# --- articles/index.html: pre-add to correct sections (sync script recounts) ---
p=BASE+'articles/index.html'; s=io.open(p,encoding='utf-8').read()
added=0
for slug,title,desc,cat in [(SLUG1,TITLE1,DESC1,'特集'),(SLUG2,TITLE2,DESC2,'選び方・入り方ガイド')]:
    if slug+'.html' in s: continue
    card=f'<div class="card"><h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p></div>'
    sec=re.search(r'(<section[^>]*>\s*<h2 class="read-cat">'+re.escape(cat)+r'（\d+本）</h2>.*?)(</section>)', s, re.S)
    assert sec, 'section '+cat
    s=s[:sec.start(2)]+'\n'+card+s[sec.start(2):]; added+=1
if added: io.open(p,'w',encoding='utf-8').write(s)
print('articles/index cards added:', added)
