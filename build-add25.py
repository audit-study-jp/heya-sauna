#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第25便: 四国地方新規発掘3軒（鳴門・さぬき・南国）"""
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
 dict(area='shikoku', area_name='四国地方', slug='ocean-retreat-naruto', name='Ocean Retreat NARUTO（徳島・鳴門）',
  title='Ocean Retreat NARUTO｜鳴門の海を望む2階ワンフロア貸切、テントサウナは事前予約の有料オプション',
  desc='徳島県鳴門市鳴門町土佐泊浦のOcean Retreat NARUTO。公式サイトで、建物の2階ワンフロアを1日1組で貸し切り、大鳴門橋と鳴門の海を望むこと、海辺のテントサウナが事前予約制の有料オプション（宿泊者は15:00スタート、設営・火起こしはスタッフ対応、タオル・サンダル無料レンタル）であることを確認。',
  addr='徳島県鳴門市鳴門町土佐泊浦字大毛16-110',
  spec=[('対象','建物の2階ワンフロアを1日1組で貸切（公式サイト）'),('サウナ種別','海辺のテントサウナ。宿泊者向けは事前予約制の有料オプションで、宿泊とは別枠の予約が必要'),('セルフロウリュ','公式サイトにロウリュ可否の明記は確認中。アロマは「気分に合わせて選べる」と公式が案内'),('水風呂','公式サイトに水風呂の明記なし。温水シャワー・更衣室・コインロッカーを無料で利用可'),('立地','目の前に鳴門の海と大鳴門橋。鳴門北ICを降りてすぐ（公式サイト）'),('持ち物','水着・着替えのみ。タオル・サンダルは無料レンタル、設営・火起こし・片付けはスタッフ対応（公式サイト）'),('所在地・アクセス','徳島県鳴門市鳴門町土佐泊浦字大毛16-110。15時以降にスマートロックでセルフチェックイン、専用駐車場あり'),('公式確認日',DATE+'（公式サイト ocean-retreat-naruto.com で確認）')],
  conclusion='Ocean Retreat NARUTOは、鳴門の海を望む建物の<strong>2階ワンフロアを1日1組で貸し切る宿</strong>です。サウナは客室付きではなく、海辺のテントサウナを事前予約で足す形。その代わり設営も火起こしもスタッフが担い、持っていくのは水着と着替えだけです。',
  reasons=[('サウナの準備をしなくていい、という珍しさ。','テントの設営・火起こしから片付けまでスタッフ対応と公式が明記。貸切サウナに慣れていない同行者がいる組でも組み立てやすい形です。'),('海が水風呂の代わりをする立地。','水風呂の設備表記はありませんが、目の前が鳴門の海で、温水シャワーと更衣室が無料。海上がりの潮はその場で流せます。'),('宿とサウナを別々に決められる。','サウナは有料オプションなので、初日は海と部屋で過ごし、2日目だけサウナを入れる、といった組み立てもできます。')],
  notes=['サウナは宿泊料金に含まれない有料オプションで、事前予約が必要です。宿泊者のサウナは15:00スタートです。','テントサウナの利用は小学生（10歳）以上を目安に、保護者の監督のもと、と公式が案内しています。台風・強風・大雨で中止の場合はオプション料金が全額返金されます（公式サイト）。'],
  related=[('moana-coast.html','モアナコースト（徳島・鳴門）'),('bayfront-villa-tamate.html','ベイフロントヴィラ玉手（徳島）'),('lepo-chahal.html','HOTEL LEPO CHAHAL（愛媛・松山）')],
  extra='鳴門の既掲載モアナコーストはホテル型の滞在で、こちらは2階ワンフロアを丸ごと借りる滞在型。大鳴門橋を望む点は共通でも、キッチンで自炊できるかどうか、サウナが「付いている」のか「足す」のかで選び方が変わります。サウナ目的の日を1日だけ作りたい組には、オプション型のほうが無駄がありません。',
  official='https://ocean-retreat-naruto.com/（公式サイト）',
  area_row='<tr><td><a href="../hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a>（徳島・鳴門）</td><td>2階ワンフロア貸切（テントサウナは有料オプション）</td><td>テントサウナ</td><td>確認中</td><td>温水シャワー（水風呂の明記なし）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/ocean-retreat-naruto.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">徳島・鳴門</span><h3><a href="hotel/ocean-retreat-naruto.html">Ocean Retreat NARUTO</a></h3><p>鳴門の海を望む2階ワンフロアを1日1組で貸切。海辺のテントサウナは事前予約の有料オプションで、設営はスタッフ対応。</p><div class="spec-chips"><span class="spec-chip">1日1組</span><span class="spec-chip">テントサウナ</span></div></div>',
  card_anchor='hotel/lepo-chahal.html',
  row_anchor='hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a></td>'),
 dict(area='shikoku', area_name='四国地方', slug='sand-beige-sanuki', name='SAND BEIGE（香川・さぬき）',
  title='SAND BEIGE｜大串半島の一棟ヴィラ、舟形サウナから3秒で瀬戸内海',
  desc='香川県さぬき市小田のSAND BEIGE。一休.comの施設提供情報で、瀬戸内海国立公園・大串半島に立つ1棟（100㎡・定員1〜9名）の貸切ヴィラに舟形サウナがあり、ヴィラから海まで3秒と案内されていることを確認。チェックイン15:00〜17:00、チェックアウト10:00、ペット不可。',
  addr='香川県さぬき市小田2670',
  spec=[('対象','一棟貸しのヴィラ1棟（100㎡、定員1〜9名）。客室数は1室（一休.comの施設提供情報）'),('サウナ種別','舟形サウナ。フィンランド式に海で身体をととのえる体験として施設が案内'),('セルフロウリュ','施設提供情報にロウリュ可否の明記は確認中'),('水風呂','水風呂の明記は確認中。目の前の瀬戸内海が水の受け先として案内されている'),('立地','瀬戸内海国立公園の大串半島。火山岩の造形と砂浜の海岸、ヴィラから海まで3秒'),('食事','セルフクッキング型。BBQ付き・すき焼き付き等の食事付きプランが一休.comに掲載'),('所在地・アクセス','香川県さぬき市小田2670。高松空港から車で約50分。チェックイン15:00〜17:00／チェックアウト10:00、ペット不可'),('公式確認日',DATE+'（一休.comの施設提供情報で確認。公式サイト本体の詳細は予約前に確認）')],
  conclusion='SAND BEIGEは、大串半島の海岸に立つ<strong>1棟だけのヴィラに舟形サウナが付いた宿</strong>です。形が船のサウナに入り、そのまま目の前の海へ。100㎡・最大9名の一棟貸しで、食事はセルフクッキングが基本の組み立てです。',
  reasons=[('サウナの形が「舟」である理由が立地にある。','瀬戸内海国立公園の入り江に立つヴィラで、船のサウナから海まで3秒。形の面白さが、そのまま動線になっています。'),('1棟・1室だから、時間を分け合う相手がいない。','定員は1〜9名と幅広く、家族の集まりでもサウナの順番待ちは起きません。'),('食事は自分たちで作る前提の宿。','セルフクッキング型で、BBQやすき焼きの食材付きプランも選べます。外食先を探し回らない滞在になります。')],
  notes=['ロウリュの可否と水風呂の有無は施設提供情報で確認できなかったため、必要な人は予約前に施設へ確認してください。','6名以上の宿泊はメールでの問い合わせが必要と施設が案内しています。価格はプランで変動するため表示していません。'],
  related=[('tou-shodoshima.html','小豆島 tou（香川・小豆島）'),('gokan-kotohira.html','五感 琴平（香川・琴平）'),('tsumunagi-kitaken.html','紬 北建（香川）')],
  extra='香川の既掲載は小豆島のtouや琴平の五感など「島と門前町」側でしたが、SAND BEIGEは本州側ならぬ四国地方本土の海岸そのものが主役です。車を止めてトンネルを抜けた先にヴィラがあるという到着の仕方も含め、海に入ることが前提の設計で、温泉地のサウナ付き客室とは選び方が根本から違います。',
  official='一休.comの施設ページ（施設提供情報）',
  area_row='<tr><td><a href="../hotel/sand-beige-sanuki.html">SAND BEIGE</a>（香川・さぬき）</td><td>一棟貸しヴィラ（舟形サウナ）</td><td>舟形サウナ</td><td>確認中</td><td>確認中（目の前が海）</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/sand-beige-sanuki.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">香川・さぬき</span><h3><a href="hotel/sand-beige-sanuki.html">SAND BEIGE</a></h3><p>大串半島の海岸に立つ1棟ヴィラ。舟形サウナから海まで3秒、定員は最大9名。</p><div class="spec-chips"><span class="spec-chip">舟形サウナ</span><span class="spec-chip">一棟貸し</span></div></div>',
  card_anchor='hotel/lepo-chahal.html',
  row_anchor='hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a></td>'),
 dict(area='shikoku', area_name='四国地方', slug='rosh-nankoku', name='ROSH（高知・南国）',
  title='ROSH｜南国の古民家を1日1組、四国地方初のアースバッグサウナと水着で入る庭',
  desc='高知県南国市のROSH。宿の掲載情報（Airbnbのホスト提供情報）で、1日1組限定の古民家一棟貸し（最大6名、寝室2室）に、土で作られた四国地方初のアースバッグサウナがあり、高知龍馬空港から車で約5分であることを確認。サウナは水着着用、タオル・サンダル・ポンチョは用意あり。',
  addr='高知県南国市',
  spec=[('対象','古民家の一棟貸し、1日1組限定（最大6名。寝室はダブルベッド2台の部屋とシングルベッド2台の部屋）'),('サウナ種別','アースバッグサウナ（土で作られたサウナ）。四国地方初と宿が案内。音楽を聴く・瞑想の部屋としても使える'),('セルフロウリュ','掲載情報にロウリュ可否の明記は確認中'),('水風呂','掲載情報に水風呂の明記は確認中'),('風呂','浴槽はなくシャワーのみ（宿の掲載情報）。湯船が必要な人は先に把握しておく宿'),('立地','緑の多い静かな場所。高知龍馬空港から車で約5分、高知市中心部へ車で約22分'),('所在地・アクセス','高知県南国市（番地は掲載情報で確認できなかったため市までで表記）。布団セットの追加は1セット3,000円、BBQ機材レンタル3,000円'),('公式確認日',DATE+'（Airbnbのホスト提供情報で確認）')],
  conclusion='ROSHは、南国市の古民家を<strong>1日1組で貸し切る宿で、庭に土のサウナが立っています</strong>。アースバッグサウナは土嚢を積んで作る工法で、四国地方初と宿が案内するもの。空港から車で5分という近さのわりに、周りは緑で静か、という組み合わせがこの宿の要点です。',
  reasons=[('土のサウナは、熱の伝わり方が木と違う。','土嚢の蓄熱を生かした工法で、宿の案内では音楽を聴いたり瞑想したりする部屋としても使えるとされています。温まる以外の時間も庭で完結します。'),('空港から5分で「古民家の一棟貸し」に着く。','高知龍馬空港から車で約5分、高知市中心部へも約22分。飛行機で来て、初日の夕方からサウナに入れる距離です。'),('浴槽がないことを、先に言っておく宿。','風呂はシャワーのみ。湯船に浸かりたい人には向きませんが、その分サウナと庭に滞在の軸が寄っています。')],
  notes=['サウナ利用時は水着の着用が必要です（レンタルはないため持参）。タオル・サンダル・ポンチョは宿の用意があります。','ロウリュの可否・水風呂の有無は掲載情報で確認できなかったため、必要な人は予約前に宿へ確認してください。寝具（パジャマ）の用意はないため持参が必要です。'],
  related=[('kasumi-hanazumi.html','霞 花住（高知）'),('soratomori.html','そらともり（愛媛・東道後）'),('mitoyotsuru-toji.html','三豊鶴 TOJI（香川・三豊）')],
  extra='高知の既掲載は霞 花住など温泉地側でしたが、ROSHは空港のそばの平地の古民家です。温泉地へ入っていく旅ではなく、飛行機を降りてすぐ庭のサウナへ、という動線で選ぶ宿。オーナー夫妻が高知出身で、地元の店の案内も頼めるという掲載情報の記述は、初めての高知で効くはずです。',
  official='Airbnbの施設ページ（ホスト提供情報）',
  area_row='<tr><td><a href="../hotel/rosh-nankoku.html">ROSH</a>（高知・南国）</td><td>古民家一棟貸し（アースバッグサウナ）</td><td>アースバッグ（土）</td><td>確認中</td><td>確認中</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/rosh-nankoku.html">詳細と予約状況</a></td></tr>',
  card='<div class="card"><span class="badge">高知・南国</span><h3><a href="hotel/rosh-nankoku.html">ROSH</a></h3><p>古民家を1日1組で貸切。庭に立つ四国地方初のアースバッグサウナは、高知空港から車で5分。</p><div class="spec-chips"><span class="spec-chip">アースバッグサウナ</span><span class="spec-chip">最大6名</span></div></div>',
  card_anchor='hotel/lepo-chahal.html',
  row_anchor='hotel/lepo-chahal.html">HOTEL LEPO CHAHAL</a></td>'),
]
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
<h2>気になるところ</h2>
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
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=slug,ld1=ld1,ld2=ld2)+KH+main+KF
    with io.open(BASE+'hotel/'+slug+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',slug)
    p=BASE+f"area/{f['area']}.html"; s=open(p,encoding='utf-8').read(); assert slug not in s
    s=s.replace('</table>', f['area_row']+'</table>',1)
    m=re.search(r'"itemListElement": \[(.*?)\]\}', s, re.S)
    if m:
        items=m.group(1); pos=items.count('"ListItem"')+1
        new_item=f', {{"@type": "ListItem", "position": {pos}, "name": "{name}", "url": "https://saunaoyado.com/hotel/{slug}.html"}}'
        s=s[:m.start(1)]+items+new_item+s[m.end(1):]
    open(p,'w',encoding='utf-8').write(s); print('area updated',slug)
    sm=open(BASE+'sitemap.xml',encoding='utf-8').read(); assert slug not in sm
    sm=sm.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{slug}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
    open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
idx=open(BASE+'index.html',encoding='utf-8').read()
for f in FACILITIES:
    slug=f['slug']; assert slug not in idx, slug
    ca=idx.index(f['card_anchor']); cs=idx.rindex('<div class="card">',0,ca)
    idx=idx[:cs]+f['card']+'\n'+idx[cs:]
    try:
        re_end=idx.index('</tr>', idx.index(f['row_anchor']))+len('</tr>')
        row='<tr><td><a href="hotel/%s.html">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td><td><a href="hotel/%s.html">詳細と予約状況</a></td></tr>' % (slug, f['name'].split('（')[0], f['addr'], f['spec'][1][1][:40], f['spec'][0][1][:30], f['spec'][2][1][:20], f['spec'][3][1][:30], slug)
        idx=idx[:re_end]+'\n'+row+idx[re_end:]
    except ValueError:
        print('compare row anchor missing for',slug)
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index updated'); print('done')
