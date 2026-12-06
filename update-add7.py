#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第7便の反映: area/kansai.html・index.html・sitemap.xml へ行追加と件数更新"""
import re, io, sys, json
BASE='/home/hatch/workspace/sauna-site/'
# slug, 表示名, エリア表記, 対象客室, 種別, ロウリュ, 水風呂, カードbadge, カード本文, chips[]
ROWS=[
('dotonbori-crystal2-bekkan','道頓堀クリスタルホテルⅡ 別館','大阪・道頓堀','サウナ付き客室プラン','客室サウナ','可','あり（15℃）','大阪・道頓堀','公式LP対象プランにサウナ／水風呂（15℃）／ロウリュウを明記。水風呂の温度で選べる都市型。',['水風呂15℃','ロウリュあり']),
('dotonbori-crystal3','道頓堀クリスタルホテルⅢ','大阪・道頓堀','サウナ＆人間洗濯機ルーム','バレルサウナ','可','確認中','大阪・道頓堀','バレルサウナ＋ミライ人間洗濯機の客室。体験型の変わり種。',['バレルサウナ','人間洗濯機ルーム']),
('konjakuso-tsutenkaku','今昔荘 大阪 通天閣 －蒸風呂邸－','大阪・通天閣','一棟全体（137㎡・最大12名）','貸切サウナ','確認中','あり','大阪・通天閣','137㎡・3階建て一棟貸し。宿泊者だけの貸切サウナと水風呂。',['一棟貸し','最大12名']),
('eni-suite-tennoji','eni.suite tennoji','大阪・天王寺','一軒家全体（最大16名・4LDK）','プライベートサウナ','確認中','あり（氷入れ可）','大阪・天王寺','貸切一軒家。氷を入れられる水風呂と浴室直結テラス。公式40,000円／泊〜。',['最大16名','公式¥40,000〜']),
('sanrriott-south-villa','Universal front villa Sanrriott（SOUTH Villa）','大阪・桜島','SOUTH Villa（一棟貸切）','棟専用サウナ','確認中','確認中','大阪・桜島','USJ周辺の一棟貸切。SOUTH Villaにサウナとエアブローバス（NORTHは岩盤浴）。',['USJ周辺','一棟貸切']),
('fushio-kaku-yuzen','伏尾温泉 不死王閣 別邸 悠然','大阪・池田','別邸全体（一棟貸切）','専用バレルサウナ','可','確認中','大阪・池田','伏尾温泉の別邸。専用バレルサウナと温泉露天風呂・ジャグジー。',['バレルサウナ','温泉露天風呂']),
('osakaya-en','Hotel＆Sauna 大坂屋 －縁－','大阪・貝塚','一棟全体（最大8名）','プライベートサウナ（Harvia）','可','あり（チラー付き／夏14℃・冬約8〜10℃）','大阪・貝塚','チラー付き水風呂の温度が季節別に公式明記。庭園の外気浴。',['チラー付き水風呂','Harvia']),
('root2-hotel-kyoto','THE ROOT2 HOTEL','京都・東寺近く','一棟全体（1日1組）','フィンランド式サウナ','確認中','あり（井戸水）','京都','東寺近くの1日1組一棟貸し。客室専用サウナと井戸水の水風呂。',['1日1組','井戸水の水風呂']),
('marinetopia-suite','マリントピア・ザ・スイート','京都・天橋立','サウナ付き客室／デラックス','客室サウナ','確認中','あり（銀温泉）','京都・天橋立','客室温泉と銀温泉の水風呂がセットのサウナ付き客室。',['銀温泉の水風呂','客室温泉']),
('kurashi-ine-ohara','くらし伊根大原','京都・伊根','古民家全体（1日1組）','バレルサウナ','確認中','確認中','京都・伊根','築100年超の古民家一棟貸し。舟屋の町のバレルサウナ。',['築100年超','1日1組']),
('hotel-anaga-totonou','HOTEL ANAGA「TOTONOUスイート ～澄～」','兵庫・淡路島','TOTONOUスイート ～澄～（125号室）','プライベートサウナ（電気式）','確認中','確認中','兵庫・淡路島','125号室だけのサウナ付きスイート。海を望むバルコニーで外気浴。',['1室のみ','バルコニー外気浴']),
('awaji-mare','Residence Villa Awaji Mare','兵庫・洲本','ヴィラ「Mare」（一棟貸し）','プライベートサウナ','確認中','あり（cold plunge）','兵庫・洲本','天然温泉に隣接するサウナと cold plunge。2024年完成。',['天然温泉隣接','cold plunge']),
('sasasauna-awaji','サササウナ','兵庫・淡路島','古民家全体（1日1組）','サウナ小屋（薪・最大6名）','可','なし（公式明記・地下水シャワーのみ）','兵庫・淡路島','庭の薪サウナ小屋。水風呂は「ありません」と公式明記の正直な宿。',['薪サウナ','水風呂なし明記']),
('awana-awaji','淡凪 -Awana-','兵庫・南あわじ','ヴィラ全体（1日1組・最大10名）','室内サウナ','確認中','あり','兵庫・南あわじ','熱→水風呂→テラスの動線を運営発表で明示。1棟160,000円〜（運営発表）。',['最大10名','テラス']),
('boxy-awaji','THE BOXY AWAJI','兵庫・淡路島','ヴィラ全体（1日1組・最大8名）','バレルサウナ（テラス）','確認中','確認中（プールあり）','兵庫・淡路島','テラスのバレルサウナとプール。1棟90,000円〜（運営発表）。',['バレルサウナ','プール']),
('konjakuso-nara','今昔荘 奈良 ならまち -蒸風呂邸-','奈良・ならまち','一棟全体（最大16名・4寝室）','個室サウナ（完全貸切）','確認中','あり','奈良・ならまち','完全貸切の個室サウナと水風呂、日本庭園を望む休憩。',['日本庭園','最大16名']),
('nest-biwako','NEST琵琶湖','滋賀・高島','ヴィラ全体（定員2〜5名）','プライベートサウナ（プール直結）','確認中','確認中（屋内30℃温水プール）','滋賀・高島','プール直結のプライベートサウナ。プールは温水のため水風呂扱いせず明記。',['プール直結','一棟貸切']),
('acoa-takashima','ACOA Takashima','滋賀・高島','別荘全体（約200〜222㎡）','プライベートサウナ','確認中','専用槽なし（琵琶湖を水風呂として案内）','滋賀・高島','琵琶湖を水風呂として泳ぐ案内の一棟貸切別荘。',['琵琶湖が水風呂','約200㎡超']),
('iza-omimaiko','IZA近江舞子','滋賀・大津','ヴィラ2棟（凪／波）','バレルサウナ（凪）／カーサウナ（波）','確認中','確認中','滋賀・大津','棟でサウナの形が違う貸切ヴィラ。専用テラスにジャグジー。',['カーサウナ','棟別サウナ']),
('lake-villa-chitose','LAKE villa CHITOSE','滋賀・彦根','ヴィラ全体（182㎡・最大12〜14名）','プライベートサウナ','確認中','プールを水風呂として利用可','滋賀・彦根','プールを cold bath として使えると公式明記の一棟貸切。',['プール＝水風呂明記','最大12〜14名']),
('crystal-villa-shirahama','クリスタルヴィラ白浜','和歌山・白浜','サウナ付き7棟（a・b・c・h・i・k・m棟）','棟専用サウナ','確認中','確認中','和歌山・白浜','全12棟中7棟がサウナ付き。和歌山県の空白解消の掲載。',['サウナ付き7棟','プール併設']),
('crystal-villa-shirahama-parkside','クリスタルヴィラ白浜パークサイド','和歌山・白浜','全5棟（A〜E棟）','棟専用サウナ','可','確認中','和歌山・白浜','全棟にプール・天然温泉・サウナ完備（運営発表）。ロウリュウ体験あり。',['全棟サウナ完備','天然温泉']),
('crystal-villa-shirarahama','クリスタルヴィラ白良浜ビーチ','和歌山・白浜','全5棟（A〜E棟）','棟専用サウナ','確認中','確認中','和歌山・白浜','白良浜側の全棟貸し切り。プール・露天温泉・サウナ・ジャグジー（運営発表）。',['白良浜','露天温泉']),
('kanatanosato-wakayama','かなたのさと','和歌山・和歌山市','サウナ付きヴィラ10棟（全20棟中）','個室サウナ（棟専用）','確認中','確認中','和歌山・和歌山市','四季の郷公園内の里山ステイ。サウナ付きヴィラが10棟。',['サウナ付き10棟','里山']),
]
def main():
    mode=sys.argv[1]  # a=first15 b=rest
    rows=ROWS[:15] if mode=='a' else ROWS[15:]
    total_old,total_new=(142,157) if mode=='a' else (157,166)
    # --- area page ---
    p=BASE+'area/kansai.html'; s=io.open(p,encoding='utf-8').read()
    newrows=''.join(f'<tr><td><a href="../hotel/{r[0]}.html">{r[1]}</a>（{r[2]}）</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/{r[0]}.html">詳細と予約状況</a></td></tr>\n' for r in rows)
    assert '</table></div>' in s
    s=s.replace('</table></div>', newrows+'</table></div>',1)
    if mode=='a':
        s=s.replace('大阪・京都・兵庫・奈良の6軒と、補欠掲載1軒を収録しています。','大阪・京都・兵庫・奈良・滋賀の21軒と、補欠掲載1軒を収録しています。淡路島と琵琶湖の貸切型が一気に厚くなりました。')
    else:
        s=s.replace('大阪・京都・兵庫・奈良・滋賀の21軒と、補欠掲載1軒を収録しています。淡路島と琵琶湖の貸切型が一気に厚くなりました。','大阪・京都・兵庫・奈良・滋賀・和歌山の30軒と、補欠掲載1軒を収録しています。和歌山の掲載で、空白県は解消しました。')
    # ItemList JSON-LD append
    m=re.search(r'("@type": "ItemList".*?"itemListElement": \[)(.*?)(\]\})</script>', s, re.S)
    assert m, 'itemlist not found'
    items=json.loads('['+m.group(2)+']')
    base_n=len(items)
    for i,r in enumerate(rows):
        items.append({"@type":"ListItem","position":base_n+i+1,"name":f"{r[1]}（{r[2]}）","url":f"https://saunaoyado.com/hotel/{r[0]}.html"})
    s=s[:m.start(2)]+json.dumps(items,ensure_ascii=False)[1:-1]+s[m.end(2):]
    io.open(p,'w',encoding='utf-8').write(s); print('area updated', mode)
    # --- index ---
    p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
    s=s.replace(f'全国{total_old}軒（個別ページ{total_old-1}軒＋補欠掲載1軒）', f'全国{total_new}軒（個別ページ{total_new-1}軒＋補欠掲載1軒）')
    cards=''.join(f'<div class="card"><span class="badge">{r[7]}</span><h3><a href="hotel/{r[0]}.html">{r[1]}</a></h3><p>{r[8]}</p><div class="spec-chips">'+''.join(f'<span class="spec-chip">{c}</span>' for c in r[9])+'</div></div>\n' for r in rows)
    anchor='<div class="card"><span class="badge">奈良</span><h3><a href="hotel/hotel-mai-sakura-miyabi.html">'
    i=s.find(anchor); assert i>=0
    end=s.find('</div></div>\n', i)+len('</div></div>\n')
    s=s[:end]+cards+s[end:]
    crows=''.join(f'<tr><td><a href="hotel/{r[0]}.html">{r[1]}</a></td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><span class="price-na">確認中</span></td><td><a href="hotel/{r[0]}.html">詳細と予約状況</a></td></tr>\n' for r in rows)
    j=s.find('<table class="compare">'); k=s.find('</table>', j); assert j>0 and k>0
    s=s[:k]+crows+s[k:]
    if mode=='b':
        s=s.replace('大阪・京都・神戸・有馬・奈良。全室サウナ付きのレジデンス型も（＋補欠掲載1軒）。','大阪・京都・神戸・有馬・奈良・琵琶湖・白浜。全室サウナ付きのレジデンス型から淡路島・琵琶湖の貸切ヴィラまで（＋補欠掲載1軒）。')
    io.open(p,'w',encoding='utf-8').write(s); print('index updated', mode, total_old,'->',total_new)
    # --- sitemap ---
    p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
    adds=''.join(f'<url><loc>https://saunaoyado.com/hotel/{r[0]}.html</loc><lastmod>2026-12-06</lastmod></url>\n' for r in rows)
    s=s.replace('</urlset>', adds+'</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated', mode)
if __name__=='__main__': main()
