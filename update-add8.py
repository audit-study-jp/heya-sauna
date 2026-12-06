#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第8便の反映: area(chugoku/shikoku)・index・sitemap へ行追加と件数更新"""
import re, io, sys, json
BASE='/home/hatch/workspace/sauna-site/'
# slug, 表示名, エリア表記, 対象客室, 種別, ロウリュ, 水風呂, カードbadge, カード本文, chips[]
CHU=[
('indigo-geo-house','INDIGO GEO HOUSE #DS1','鳥取・岩美','一棟全体（#DS1）','プライベートサウナ','確認中','確認中','鳥取・岩美','浦富海岸前の一棟貸し。オーシャンビューのプライベートサウナ。',['オーシャンビュー','一棟貸し']),
('rakuten-stay-izumo','Rakuten STAY 出雲','島根・出雲','全室','低温サウナ（最高65℃）','不可（公式明記）','確認中','島根・出雲','全室に最高65℃の低温サウナと外気浴デッキ。30,000円〜／室（運営発表）。',['最高65℃','外気浴デッキ']),
('fumai-sauna-inn','FUMAI SAUNA&INN','島根・松江','全室','中低温・遠赤外線サウナ','確認中','あり（一部客室・浴槽兼用）','島根・松江','全室に遠赤外線サウナ。「雪羽」「蘭室」は浴槽を水風呂にも利用可。',['遠赤外線','松江市街']),
('wakatsuki-tsuwano','若槻 津和野「壱乃庵」','島根・津和野','貸切棟「離・壱乃庵」','プライベートサウナ','確認中','確認中','島根・津和野','貸切棟の建物内にプライベートサウナと専有庭。43,000円〜／室（運営発表）。',['貸切棟','専有庭']),
('namiji-notta','古宿 なみ路／サウナ Notta','島根・松江 大根島','一棟貸し＋貸切サウナ（別予約）','薪焚きサウナ','可','確認中','島根・大根島','宿泊とサウナは別予約（公式明記）。フィンランド式薪サウナ「Notta」。',['薪サウナ','別予約を明記']),
('sepia-hiruzen','SEPIA','岡山・蒜山','コテージ全体（一棟貸し）','バレルサウナ','確認中','確認中（ジャグジーあり）','岡山・蒜山','蒜山の一棟貸し。棟専用バレルサウナと屋外ジャグジー・外気浴。',['バレルサウナ','蒜山高原']),
('jp-house-obusa','JP HOUSE obusa','岡山・美作','古民家全体（一棟貸し）','卵型サウナ（ヒノキ製）','確認中','確認中','岡山・美作','築150年古民家の一棟貸し。ヒノキ製「卵型サウナ」。',['卵型サウナ','築150年']),
('dd-sauna-okayama','THE DD SAUNA','岡山・岡山市','全5室（個室サウナ室）','個室サウナ（客室一体型）','可（漢方薬草水）','あり','岡山・岡山市','泊まれる完全個室サウナ。全室に水風呂・外気浴スペース。',['泊まれる個室サウナ','漢方薬草水ロウリュ']),
('totonoi-base-hiroshima','TOTONOI BASE HIROSHIMA','広島・広島市','全10室','プライベートサウナ','確認中','確認中','広島・広島市','広島駅徒歩圏のアパートメントホテル。客室備え付けのプライベートサウナ。',['広島駅徒歩圏','全10室']),
('hitaru-ishibashitei','hitaru 石橋邸','広島・北広島町','一棟全体（1日1組）＋蔵サウナ','蔵サウナ（HARVIA）','可','あり（蔵内）','広島・北広島町','築100年超の蔵サウナ。サウナはオプション55,000円／日。',['蔵サウナ','1日1組']),
('villa-matilda','ヴィラマチルダ','広島・廿日市','各棟（一棟貸し）','プライベートサウナ','確認中','確認中','広島・廿日市','各棟にサウナと露天風呂（公式ブログで確認）。吉和の山側ヴィラ。',['一棟貸し','露天風呂']),
('lemon-farm-glamping','LEMON FARM GLAMPINGしまなみ','広島・尾道 生口島','サウナ付き2棟','テントサウナ（棟専用）','確認中','確認中','広島・生口島','生口島のグランピング。全8棟中2棟に専用テントサウナ。',['テントサウナ','しまなみ']),
('infinity-setouchi','INFINITY SETOUCHI','広島・三原 佐木島','一棟全体（1日1組）','バレルサウナ','確認中','確認中','広島・佐木島','佐木島の1日1組一棟貸し。「バレルサウナ付きゲストハウス」。',['1日1組','島の一棟貸し']),
('grandome-shimonoseki','グランドーム下関','山口・下関','サウナ付き3棟（全10棟中）','プライベートバレルサウナ','確認中','あり','山口・下関','3棟限定でバレルサウナ、水風呂とととのいチェア。',['ととのいチェア','3棟限定']),
('hagiumi','渚の一棟貸しホテル はぎうみ','山口・萩','一棟全体（最大6名）','ヒノキ製サウナ','確認中','確認中','山口・萩','離れの浴室と萩産ヒノキ製サウナの一棟貸し。',['萩産ヒノキ','最大6名']),
]
SHI=[
('bayfront-villa-tamate','BAYFRONT VILLA TAMATE','徳島・阿南','一棟全体（1日1組）','バレルサウナ（国産ヒノキ）','確認中','あり','徳島・阿南','国産ヒノキのバレルサウナと水風呂、海辺のととのいチェア。',['海辺の外気浴','1日1組']),
('tsumunagi-kitaken','積凪 KITAKEN棟','香川・三豊','KITAKEN棟（一棟貸し）','フィンランド式洞窟サウナ','確認中','あり（プール）','香川・三豊','洞窟サウナとプールの水風呂。75,000円〜／2名（公式）。',['洞窟サウナ','公式¥75,000〜']),
('mitoyotsuru-toji','酒蔵サウナ＆宿 三豊鶴TOJI','香川・三豊','一棟全体（旧酒蔵）','フィンランド式サウナ','可','あり（仕込み水の寝湯水風呂）','香川・三豊','旧酒蔵の一棟貸し。仕込み水100％の寝湯水風呂。29,700円〜／2名。',['酒蔵','仕込み水']),
('gokan-kotohira','GOKAN KOTOHIRA — WOOD棟','香川・琴平','WOOD棟','プライベートサウナ（ヒノキ製・1名用）','可','確認中','香川・琴平','棟専用の国産ヒノキ製サウナ（1名用・セルフロウリュ可）。',['1名用サウナ','こんぴら']),
('kasumi-hanazumi','近藤家別邸 Glamping KASUMI 花澄','愛媛・東温','全棟（貸切グランピング）','サウナ小屋（薪）','確認中','あり（ドラム缶）','愛媛・東温','ドーム直結の薪サウナ小屋とドラム缶水風呂、デッキの外気浴。',['薪サウナ','ドラム缶水風呂']),
]
def area_update(fname, rows, old_intro, new_intro):
    p=BASE+'area/'+fname; s=io.open(p,encoding='utf-8').read()
    newrows=''.join(f'<tr><td><a href="../hotel/{r[0]}.html">{r[1]}</a>（{r[2]}）</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/{r[0]}.html">詳細と予約状況</a></td></tr>\n' for r in rows)
    assert '</table></div>' in s
    s=s.replace('</table></div>', newrows+'</table></div>',1)
    assert old_intro in s, fname+' intro'
    s=s.replace(old_intro,new_intro)
    m=re.search(r'("@type": "ItemList".*?"itemListElement": \[)(.*?)(\]\})</script>', s, re.S)
    assert m, 'itemlist '+fname
    items=json.loads('['+m.group(2)+']'); base_n=len(items)
    for i,r in enumerate(rows):
        items.append({"@type":"ListItem","position":base_n+i+1,"name":f"{r[1]}（{r[2]}）","url":f"https://saunaoyado.com/hotel/{r[0]}.html"})
    s=s[:m.start(2)]+json.dumps(items,ensure_ascii=False)[1:-1]+s[m.end(2):]
    io.open(p,'w',encoding='utf-8').write(s); print('area updated',fname)
def main():
    mode=sys.argv[1]
    if mode=='a':
        rows=CHU; total_old,total_new=166,181
        area_update('chugoku.html',rows,'中国エリアの一覧です。鳥取・島根・岡山・広島・山口の5軒。貸切型から老舗旅館のスイートまで収録しています。','中国エリアの一覧です。鳥取・島根・岡山・広島・山口の20軒。鳥取が加わり、島根4軒・岡山3軒・広島5軒と各県に複数軒が揃いました。')
    else:
        rows=SHI; total_old,total_new=181,186
        area_update('shikoku.html',rows,'四国エリアの一覧です。徳島・香川・愛媛・高知の5軒。全室・全棟にサウナが付く宿が揃っています。','四国エリアの一覧です。徳島・香川・愛媛・高知の10軒。阿南の海辺ヴィラと三豊の個性派貸切が加わりました。')
    p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
    assert f'全国{total_old}軒（個別ページ{total_old-1}軒＋補欠掲載1軒）' in s
    s=s.replace(f'全国{total_old}軒（個別ページ{total_old-1}軒＋補欠掲載1軒）', f'全国{total_new}軒（個別ページ{total_new-1}軒＋補欠掲載1軒）')
    cards=''.join(f'<div class="card"><span class="badge">{r[7]}</span><h3><a href="hotel/{r[0]}.html">{r[1]}</a></h3><p>{r[8]}</p><div class="spec-chips">'+''.join(f'<span class="spec-chip">{c}</span>' for c in r[9])+'</div></div>\n' for r in rows)
    anchor='<div class="card"><span class="badge">奈良</span><h3><a href="hotel/hotel-mai-sakura-miyabi.html">'
    i=s.find(anchor); assert i>=0
    end=s.find('</div></div>\n', i)+len('</div></div>\n')
    s=s[:end]+cards+s[end:]
    crows=''.join(f'<tr><td><a href="hotel/{r[0]}.html">{r[1]}</a></td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><span class="price-na">確認中</span></td><td><a href="hotel/{r[0]}.html">詳細と予約状況</a></td></tr>\n' for r in rows)
    j=s.find('<table class="compare">'); k=s.find('</table>', j); assert j>0 and k>0
    s=s[:k]+crows+s[k:]
    io.open(p,'w',encoding='utf-8').write(s); print('index updated',total_old,'->',total_new)
    p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
    adds=''.join(f'<url><loc>https://saunaoyado.com/hotel/{r[0]}.html</loc><lastmod>2026-12-06</lastmod></url>\n' for r in rows)
    s=s.replace('</urlset>', adds+'</urlset>')
    io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
if __name__=='__main__': main()
