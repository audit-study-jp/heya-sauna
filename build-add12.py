#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""施設追加第12便: 九州・沖縄の未確認リード再確認4軒（霞燦／天ノ寂／ILUVIO／クリスタルヴィラ南城）"""
import json, io, sys
BASE='/home/hatch/workspace/sauna-site/'
DATE='2026年12月6日'
HEAD="""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜サウなお宿</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="../style.css"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@600;700;900&display=swap" rel="stylesheet"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel=\"icon\" href=\"../favicon.ico\" sizes=\"any\"><link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="../assets/icon-180.png"><meta name="theme-color" content="#0f3524"><meta property="og:type" content="article"><meta property="og:site_name" content="サウなお宿"><meta property="og:title" content="{title}｜サウなお宿"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://saunaoyado.com/assets/ogp.jpg"><link rel="canonical" href="https://saunaoyado.com/hotel/{slug}.html"><meta property="og:url" content="https://saunaoyado.com/hotel/{slug}.html"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld1}</script><script type="application/ld+json">{ld2}</script></head><body>
"""
_src=open(BASE+'hotel/fav-lux-nagasaki.html',encoding='utf-8').read()
HEADER=_src[_src.index('<header'):_src.index('<main>')]
FOOTER=_src[_src.index('</main>')+len('</main>'):]
CTA='<div class="cta-slot"><div class="cta-title">agodaで空室と総額を確認する</div><p>※この記事はアフィリエイト広告（PR）を含みます。この宿の agoda リンクは現在つないでいる最中です。日程が決まっている場合は、先に公式サイトで対象客室（上のスペック表）の空室を見ておくと、リンク設置後にそのまま総額確認へ進めます。</p><span class="cta-pending">agodaリンク準備中</span></div>'
UC='公式で明記を確認できなかったため確認中'
def page(f):
    an=f['area_name']
    ld1=json.dumps({"@context":"https://schema.org","@type":"LodgingBusiness","name":f['name'],"url":f"https://saunaoyado.com/hotel/{f['slug']}.html","description":f['desc'],"address":{"@type":"PostalAddress","addressCountry":"JP","streetAddress":f['addr_short']}},ensure_ascii=False)
    ld2=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":"https://saunaoyado.com/"},{"@type":"ListItem","position":2,"name":an+"の宿一覧","item":f"https://saunaoyado.com/area/{f['area']}.html"},{"@type":"ListItem","position":3,"name":f['name'],"item":f"https://saunaoyado.com/hotel/{f['slug']}.html"}]},ensure_ascii=False)
    spec=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in f['spec'])
    reasons=''.join(f'<li><strong>{h}</strong>{b}</li>' for h,b in f['reasons'])
    notes=''.join(f'<li>{n}</li>' for n in f['notes'])
    related=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in f['related'])
    main=f"""<main>
<nav class="crumb"><a href="../index.html">トップ</a><span class="sep">›</span><a href="../area/{f['area']}.html">{an}の宿一覧</a><span class="sep">›</span><span class="current">{f['name']}</span></nav>
<h1>{f['name']}</h1>
<p class="meta">※この記事はアフィリエイト広告を含みます。</p>
<div class="conclusion">{f['conclusion']}</div>{CTA}
<h2>スペック</h2>
<table class="spec">
{spec}</table>
<h2>選ぶ理由は3つ</h2>
<ol>
{reasons}
</ol>
<h2>注意点</h2>
<ul class="check">{notes}</ul>
{CTA}
<h2>同じエリアのサウナ付き客室</h2><ul>{related}</ul><h2>スペックから読み解く滞在のポイント</h2>
<p>{f['point']}</p>
<h2>関連リンク</h2>
<ul>
<li><a href="../area/{f['area']}.html">{an}の客室サウナ付きホテル一覧</a></li>
<li>公式サイト: {f['official']}</li>
</ul>
</main>
"""
    html=HEAD.format(title=f['title'],desc=f['desc'],slug=f['slug'],ld1=ld1,ld2=ld2)+HEADER+main+FOOTER
    with io.open(BASE+'hotel/'+f['slug']+'.html','w',encoding='utf-8') as fh: fh.write(html)
    print('wrote',f['slug'])
def K(**kw): return kw
RK=[('koshikano-onsen-glamping.html','美肌の湯 こしかの温泉 グランピング棟（鹿児島・霧島）'),('kirinosato.html','霧島雲海の森 銘水の宿 霧の里（霧島温泉郷）')]
RA=[('rakuten-stay-house-amakusa.html','Rakuten STAY HOUSE 天草（熊本・上天草）'),('rakuten-stay-villa-aso-kurokawa.html','Rakuten STAY VILLA 阿蘇黒川（熊本・南小国）')]
RO=[('villa-motobu.html','The Pool & Sauna Villa MOTOBU（沖縄・本部）'),('privatepool-villa-motobu.html','プライベートプールヴィラもとぶ（沖縄・本部）')]
RN2=[('celevi-nanjo.html','CELEVI NANJO（沖縄・南城）'),('celevi-yomitan.html','CELEVI YOMITAN（沖縄・読谷）')]
FAC=[
K(area='kyushu',area_name='九州',slug='kasan-kirishima',name='ただよう宿 霞燦 -kasan-（鹿児島・霧島）',title='ただよう宿 霞燦 -kasan-｜霧島神宮駅徒歩1分、全5室のうち1階2室に天然温泉・サウナ・水風呂（2025年10月開業）',desc='鹿児島県霧島市のただよう宿 霞燦 -kasan-。2025年10月開業、全5室の小さな宿で、1階の2室には霧島の天然温泉とサウナ、水風呂を完備。JR霧島神宮駅から徒歩1分。運営会社の公式発表と鹿児島県観光サイトで確認。',addr_short='鹿児島県霧島市霧島大窪471-1',conclusion='ここは<strong>霧島神宮駅から徒歩1分の、全5室だけの小さな宿</strong>です。運営会社IFOOの公式発表と鹿児島県の観光サイトによると、1階の2室には霧島の天然温泉に加えてサウナと水風呂が部屋に備わっています。対象はこの2室で、2階の客室は敷地内の別棟浴室を使う形と案内されています。予約のときは「1階のサウナ付き客室」を選ぶのが要点です。',spec=[('対象客室','1階の2室（全5室のうち）'),('サウナ種別','客室サウナ'),('セルフロウリュ','公式発表で明記を確認できなかったため確認中'),('水風呂','あり（対象客室内）'),('外気浴・休憩','公式発表で明記を確認できなかったため確認中'),('その他','対象客室に霧島の天然温泉の浴槽あり／2階客室は別棟浴室（温泉・サウナ・水風呂）の利用案内あり'),('所在地・アクセス','鹿児島県霧島市霧島大窪471-1（JR霧島神宮駅から徒歩1分）'),('開業','2025年10月6日（運営会社の公式発表）'),('公式確認日',DATE+'（運営会社の公式発表・鹿児島県観光サイトで確認）')],reasons=[('駅から徒歩1分で、部屋にサウナがある。','霧島神宮の最寄り駅の目の前という立地で、移動の疲れを残したまま熱に入れます。参拝の前後と組みやすい宿です。'),('全5室のうち2室だけ、という線引きがはっきりしている。','サウナ付きは1階の2室と範囲が明確なので、予約時に部屋を選ぶ判断がしやすい構成です。'),('湯は霧島の天然温泉。','熱のあとに温泉の内湯へ戻れるのが、サウナだけの宿との違いです。')],notes=['ロウリュの可否と外気浴スペースは公式発表で確認できなかったため確認中としています。','2階の客室には客室サウナはありません（別棟浴室の利用案内あり）。サウナ目的の場合は1階の対象客室を選んでください。','料金は対象客室の公式表示を確認できなかったため記載していません。予約時にご確認ください。'],point='霧島エリアの掲載はこれまで温泉郷側が中心でした。神宮の駅前に、電車で来て部屋でととのえる選択肢が加わったのが今回の追加の意味です。',related=RK,official='https://www.kagoshima-kankou.com/downloads/media/68550.pdf（運営会社IFOOの公式発表）／ https://www.kagoshima-kankou.com/vi/highlights/kasan（鹿児島県観光サイト）'),
K(area='kyushu',area_name='九州',slug='tennojaku-amakusa',name='天ノ寂（熊本・上天草）',title='天ノ寂｜最上階スイート（5〜6階・4室）の内風呂にサウナと水風呂、天草松島温泉の露天風呂付き',desc='熊本県上天草市松島町の天ノ寂。全11室のスイート宿で、最上階スイート（5〜6階・4室、室内115㎡＋テラス59.2㎡）の内風呂にサウナと水風呂を完備。湯は天草松島温泉（ナトリウム塩化物泉）。公式サイトで確認。',addr_short='熊本県上天草市松島町合津6136-13',conclusion='ここは<strong>天草・松島の海に面した、全11室のスイート宿</strong>です。公式サイトの客室ページによると、対象は5〜6階の最上階スイート4室で、広いテラスに天然温泉の露天風呂、内風呂の側にサウナと水風呂を備えます。室内115㎡にテラス59.2㎡という大きさで、サウナは下の階の客室には付いていません。',spec=[('対象客室','スイート（5〜6階・4室／室内115㎡＋テラス59.2㎡・定員2名）'),('サウナ種別','客室サウナ（内風呂に併設）'),('セルフロウリュ','公式サイトで明記を確認できなかったため確認中'),('水風呂','あり（内風呂に併設）'),('外気浴・休憩','テラスにソファーあり（公式サイト）'),('その他','テラスに天草松島温泉の露天風呂（ナトリウム塩化物泉）／客室は全11室'),('所在地・アクセス','熊本県上天草市松島町合津6136-13'),('公式確認日',DATE+'（公式サイトの客室ページで確認）')],reasons=[('内風呂にサウナと水風呂、テラスに温泉の露天風呂。','熱・冷・湯の3つが1室の中でそろい、移動が部屋の中だけで済みます。公式サイトの「お風呂」欄の表記どおりの構成です。'),('テラス59.2㎡という外の広さ。','ソファーのあるテラスが休憩の場所になります。松島の海に面した向きもこの階ならではです。'),('対象が最上階の4室だけと明確。','ジュニア・スイート（3〜4階）にはサウナの記載がないため、予約はスイート指定が前提になります。')],notes=['ロウリュの可否は公式サイトで確認できなかったため確認中としています。','料金は公式サイトの客室ページに明記がなかったため記載していません。','13歳未満は宿泊できない案内が予約サイト側にあります。条件は予約時にご確認ください。'],point='上天草の掲載はこれまでRakuten STAY HOUSE天草の1軒でした。松島の海に面した高階層のスイートという、性格の違う受け皿が増えました。記念日の天草旅でサウナを外したくない場合の候補です。',related=RA,official='https://amanojyaku.jp/rooms/（公式サイト）'),
K(area='okinawa',area_name='沖縄',slug='iluvio-motobu',name='ILUVIO Resort Motobu（沖縄・本部）',title='ILUVIO Resort Motobu｜1組限定・243㎡のヴィラにロウリュ可のプライベートサウナと水風呂、12mインフィニティプール',desc='沖縄県国頭郡本部町具志堅のILUVIO Resort Motobu。1組限定のプライベートヴィラ（2LDK・243㎡）で、自分のペースでロウリュが楽しめるプライベートサウナと水風呂、長さ12mのインフィニティプール。公式サイトと公式予約ページで確認。',addr_short='沖縄県国頭郡本部町具志堅1993',conclusion='ここは<strong>本部町の高台に建つ、1組限定のプライベートヴィラ</strong>です。公式予約ページに「自分のペースでロウリュが愉しめるプライベートサウナ」「水風呂付サウナ」とあり、建物は2LDK・243㎡の1タイプだけです。他の組と時間を分け合うことがないので、熱と水の往復を自分たちの間合いで組めます。',spec=[('対象客室','ヴィラ全体（1組限定・2LDK・243㎡）'),('サウナ種別','プライベートサウナ'),('セルフロウリュ','可（公式予約ページ）'),('水風呂','あり（公式予約ページに「水風呂付サウナ」）'),('外気浴・休憩','星空テラスあり（公式サイト）。サウナの設置場所がテラスかどうかは公式で明記を確認できなかったため確認中'),('その他','長さ12mのインフィニティプール／サウナプールの表記も公式サイトにあり'),('所在地・アクセス','沖縄県国頭郡本部町具志堅1993'),('公式確認日',DATE+'（公式サイト・公式予約ページで確認）')],reasons=[('ロウリュ可が公式予約ページに明記されている。','沖縄のヴィラ型では珍しく、熱の強さを自分で調整できる形がはっきり書かれています。'),('水風呂がサウナとセットで用意されている。','プールで代用ではなく、水風呂付サウナとしての案内です。'),('243㎡を1組で使う規模。','プール・テラス・サウナを他の宿泊者と共有しない滞在になります。')],notes=['サウナの温度や水風呂の深さは公式に数値の記載がなかったため書いていません。','定員は公式予約ページの客室表示で1〜8名、プランによっては3〜6名の表示があります。予約時にご確認ください。'],point='本部町の掲載はプール付きヴィラが並ぶエリアです。その中で、ロウリュ可と水風呂付が公式にそろって明記された1軒として位置づけます。美ら海水族館方面の観光拠点にもなります。',related=RO,official='https://iluvio.jp/iluvio-resort-motobu/（公式サイト）／ https://reserve.489ban.net/client/iluvio-resort-motobu/0/plan/room/42371/stay（公式予約ページ）'),
K(area='okinawa',area_name='沖縄',slug='crystal-villa-nanjo',name='クリスタルヴィラ南城（沖縄・南城）',title='クリスタルヴィラ南城｜A〜Gの全7棟にサウナ（5棟はバレルサウナ）、B〜G棟にプライベートプール',desc='沖縄県南城市知念のクリスタルヴィラ南城。公式サイトの客室ページで、A棟〜G棟の全7棟の設備欄にサウナを確認（A・B・C・D・F棟はバレルサウナ表記）。水風呂は公式で確認中。海まで徒歩圏の貸切ヴィラ群。',addr_short='沖縄県南城市知念',conclusion='ここは<strong>南城市知念の海の近くに並ぶ、A棟からG棟までの貸切ヴィラ群</strong>です。公式サイトの客室ページでは全7棟の設備欄にサウナがあり、うちA・B・C・D・F棟はバレルサウナと書かれています。水風呂の記載は公式サイトになかったため確認中とし、代わりにB〜G棟にはプライベートプールがあることを明記しておきます。',spec=[('対象客室','全7棟（A棟190㎡・12名／B棟150㎡・10名／C棟150㎡・10名／D棟68㎡・4名／E棟155㎡・12名／F棟161.67㎡・6名／G棟172㎡・8名）'),('サウナ種別','棟専用サウナ（A・B・C・D・F棟はバレルサウナ。E・G棟は形式の明記なし）'),('セルフロウリュ','公式サイトで明記を確認できなかったため確認中'),('水風呂','公式サイトで明記を確認できなかったため確認中（B〜G棟にプライベートプールあり）'),('外気浴・休憩','各棟にテラスあり（公式サイトの客室ページ）'),('その他','ジャグジーはB・C・E・G棟／A棟のみプールなし'),('所在地・アクセス','沖縄県南城市知念（あざまサンサンビーチまで徒歩圏）'),('公式確認日',DATE+'（公式サイトの客室ページで確認）')],reasons=[('全7棟にサウナがあるので、人数で棟を選べる。','4名のD棟から12名のA・E棟まで、グループの規模に合わせてサウナ付きの条件を外さずに選べます。'),('バレルサウナの棟が5棟ある。','屋外のバレル型で入りたい場合は、棟名で指定できるのが公式ページの情報から分かります。'),('海まで歩ける南城の立地。','斎場御嶽や久高島への船が出る港が近いエリアで、観光とヴィラ滞在を組みやすい場所です。')],notes=['水風呂は公式サイトで確認できなかったため確認中としています。プールは水風呂専用ではありません。','公式サイトのトップ本文には「5棟」とありますが、客室ページはA〜Gの7棟掲載で、F・G棟は2026年の新棟としてNEWSにあります。このページでは客室ページの7棟を正としています。','ロウリュの可否は公式サイトで確認できなかったため確認中としています。'],point='南城の掲載はCELEVI NANJOに続く2軒目です。あちらは屋上サウナの1軒型、こちらは棟ごとに選べるヴィラ群で、人数の幅が広いのが違いです。',related=RN2,official='https://crystalvilla.jp/okinawa/rooms/（公式サイト）'),
]
if __name__=='__main__':
    for f in FAC: page(f)
