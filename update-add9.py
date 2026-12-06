#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第9便の反映: area(kyushu/okinawa)・index・sitemap"""
import re, io, sys, json
BASE='/home/hatch/workspace/sauna-site/'
# slug, name, area-label, room, type, loyly, water, badge, card text, chips
KY=[
('hotel-mei-fukuoka','Hotel Mei','福岡・福岡市','客室タイプ「SAUNA」','客室サウナ','確認中','あり','福岡・福岡市','客室タイプ「SAUNA」にサウナ・水風呂・ととのい椅子。26.56㎡・2名。',['水風呂','ととのい椅子']),
('star-seven-itoshima','Star-Seven糸島','福岡・糸島','ヴィラ全体（1日1組）','バレルサウナ（ルーフトップ）','可','確認中','福岡・糸島','1日1組。2Fルーフトップのフィンランド式バレルサウナと外気浴。',['ルーフトップ','1日1組']),
('aiken-villa-itoshima','愛犬と貸切サウナヴィラ糸島','福岡・糸島','ヴィラ全体（1〜6名）','スクエア型サウナ（100℃超）','可','あり（アイスバス）','福岡・糸島','犬と泊まれる貸切。100℃超のサウナと特注アイスバス。66,000円〜／棟。',['愛犬OK','アイスバス']),
('coco-villa-itoshima','COCO VILLA 糸島','福岡・糸島','ヴィラ全体','サウナ（HARVIA製）','可','あり（チラー付き・1名用）','福岡・糸島','仕様表にHARVIA・チラー・ロウリュ・外気浴を明記。',['HARVIA','チラー付き']),
('code-rooms-itoshima','CODE ROOMS ITOSHIMA','福岡・糸島','施設全体','バレルサウナ（テラス）','可','あり','福岡・糸島','テラスのバレルサウナと水風呂、ウッドデッキで外気浴。',['テラス','ウッドデッキ']),
('ureshino88','嬉野八十八','佐賀・嬉野','別邸ラグジュアリースイート','プライベートサウナ','可（茶アロマ）','あり','佐賀・嬉野','茶アロマのセルフロウリュと水風呂、庭の外気浴。',['茶アロマ','嬉野温泉']),
('mifuneyama-rakuen','御船山楽園ホテル','佐賀・武雄','本館サウナルーム客室','客室サウナ','確認中','確認中','佐賀・武雄','公式FAQに「滞在中いつでも利用可」。らかんの湯とは別の部屋サウナ。',['公式FAQ確認','武雄温泉']),
('unzen-kyushu-hanare','雲仙九州ホテル「雲仙邸 離れ」','長崎・雲仙','離れA/B（各2室・約90㎡）','屋外型サウナ（メトス製）','可','あり','長崎・雲仙','離れに温泉・サウナ・水風呂。デッキのソファで外気浴。',['約90㎡の離れ','雲仙温泉']),
('rakuten-stay-villa-aso-kurokawa','Rakuten STAY VILLA 阿蘇黒川','熊本・南小国','全5棟','プライベートサウナ（電気式）','不可（公式明記）','確認中','熊本・黒川','全5棟にサウナと天然温泉、24時間利用可。ロウリュ不可を明記。',['天然温泉','24時間']),
('rakuten-stay-house-amakusa','Rakuten STAY HOUSE 天草','熊本・上天草','全5棟','バレルサウナ（客室専用）','確認中','あり','熊本・天草','全5棟オーシャンフロント。客室専用バレルサウナと水風呂。',['海の前','全5棟']),
('shuntou-an-beppu','ととのいの宿 春燈庵','大分・別府','全14室（離れ）','プライベートサウナ','確認中','あり（天然水）','大分・別府','全室離れにサウナ・天然水の水風呂・源泉かけ流し。中庭9室にととのい椅子。',['全室離れ','天然水']),
('yorozuya-hita','Ryokan & Sauna Yorozuya Hita','大分・日田','全8室（サウナスイート）','サウナ（Harvia製）','可（かぼすアロマ）','あり（チラー16.5℃）','大分・日田','全8室サウナスイート。水風呂16.5℃、かぼすアロマのロウリュ。',['16.5℃','かぼすアロマ']),
('gekkoju-yufuin','月洸樹 由布院','大分・由布','全5棟（オールスイート）','室内サウナ','確認中','確認中','大分・由布院','全5棟に室内サウナ。「琥珀」は半露天石風呂で外気浴可。',['全棟スイート','由布院']),
('coral-resort-aoshima','CORAL RESORT VILLA aoshima','宮崎・宮崎','ヴィラ全体（1日1組）','バレルサウナ（LOGS SAUNA）','確認中','確認中','宮崎・青島','青島の1日1組。テラスのバレルサウナ。18,000円〜／名（公式）。',['1日1組','公式¥18,000〜']),
('koshikano-onsen-glamping','美肌の湯 こしかの温泉 グランピング棟','鹿児島・霧島','グランピング棟のみ','棟専用サウナ','確認中','あり（棟専用）','鹿児島・霧島','グランピング棟専用のサウナ・水風呂・源泉かけ流し露天風呂。',['グランピング棟のみ','源泉かけ流し']),
]
OK=[
('miratio-onna','MIRATIO','沖縄・恩納村','全11棟','サウナ','可','あり（4号棟のみ・チラー付き）','沖縄・恩納村','全11棟にサウナ（24時間・セルフロウリュ）。水風呂は4号棟のみ。',['24時間','水風呂は4号棟のみ']),
('panipani-miyako','J&M RESORT PaniPani','沖縄・宮古島','ヴィラ全体（1日1組）','北欧式ドライサウナ＋スチーム','確認中','あり（露天風呂兼用）','沖縄・宮古島','屋上のドライサウナとバスルームのスチーム。熱が2種類。',['熱2種類','1日1組']),
('celevi-nanjo','CELEVI NANJO','沖縄・南城','ヴィラ全体','サウナ（屋上）','確認中','確認中（プールあり）','沖縄・南城','屋上にプライベートプールとサウナ。南城市知念安座真。',['屋上プール','本島南部']),
('celevi-yomitan','CELEVI YOMITAN','沖縄・読谷','ヴィラ全体','サウナ（屋上）','確認中','あり（cold plunge）','沖縄・読谷','屋上のサウナとcold plunge（冷水浴）。南城のCELEVIとは別施設。',['cold plunge','屋上']),
('privatepool-villa-motobu','プライベートプールヴィラもとぶ','沖縄・本部','2棟','バレルサウナ（プールサイド）','確認中','確認中（プールあり）','沖縄・本部','本部町山川の2棟限定。プールサイドにバレルサウナ。新里の既掲載施設とは別。',['2棟限定','住所で区別']),
('the-panali-miyako','THE PANALI','沖縄・宮古島','ヴィラ全体（1日1組）','バレルサウナ（薪）','可','あり（天然湧き水）','沖縄・宮古島','薪のバレルサウナと天然湧き水の水風呂。城辺保良の1日1組。',['薪サウナ','湧き水']),
('mizutokaze-kumejima','水と風','沖縄・久米島','施設全体','サウナ（詳細は確認中）','確認中','確認中','沖縄・久米島','久米島で公式確認できた1軒。公式予約ページにSaunaと明記。',['久米島','詳細は確認中']),
]
def area_update(fname, rows, old_intro, new_intro):
    p=BASE+'area/'+fname; s=io.open(p,encoding='utf-8').read()
    newrows=''.join(f'<tr><td><a href="../hotel/{r[0]}.html">{r[1]}</a>（{r[2]}）</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/{r[0]}.html">詳細と予約状況</a></td></tr>\n' for r in rows)
    assert '</table></div>' in s
    s=s.replace('</table></div>', newrows+'</table></div>',1)
    assert old_intro in s, fname+' intro'
    s=s.replace(old_intro,new_intro)
    m=re.search(r'("@type": "ItemList".*?"itemListElement": \[)(.*?)(\]\})</script>', s, re.S)
    if m:
        items=json.loads('['+m.group(2)+']'); base_n=len(items)
        for i,r in enumerate(rows):
            items.append({"@type":"ListItem","position":base_n+i+1,"name":f"{r[1]}（{r[2]}）","url":f"https://saunaoyado.com/hotel/{r[0]}.html"})
        s=s[:m.start(2)]+json.dumps(items,ensure_ascii=False)[1:-1]+s[m.end(2):]
    io.open(p,'w',encoding='utf-8').write(s); print('area updated',fname)
def index_update(rows,total_old,total_new):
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
def main():
    mode=sys.argv[1]
    if mode=='a':
        area_update('kyushu.html',KY,'九州エリアの一覧です。福岡・長崎・佐賀・大分・熊本・宮崎・鹿児島の10軒。都市型から温泉地のサウナ付き特別室まで収録しています。','九州エリアの一覧です。福岡・長崎・佐賀・大分・熊本・宮崎・鹿児島の25軒。糸島の貸切ヴィラ群5軒と、別府・日田・由布院の大分3軒が加わりました。')
        index_update(KY,186,201)
    else:
        area_update('okinawa.html',OK,'沖縄エリアの一覧です。那覇・北谷・宮古島・古宇利島・本部町の6軒を収録しています。','沖縄エリアの一覧です。那覇・北谷・宮古島・古宇利島・本部町・恩納村・読谷・南城・久米島の13軒を収録しています。久米島が加わり、離島は宮古島と2島になりました。')
        index_update(OK,201,208)
if __name__=='__main__': main()
