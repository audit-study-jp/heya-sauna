#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第10便の反映: area(kanto/kansai)・index・sitemap。総施設数 208→211"""
import re, io, json
BASE='/home/hatch/workspace/sauna-site/'
KT=[
('hotel-h365','HOTEL h365','茨城・結城','Deluxeルーム','バレルサウナ（国産桧）','可','ジャグジーを水浴に','茨城・結城','1日2組限定。山梨県産桧100%の手作りバレルサウナと屋外ジャグジー。',['国産桧100%','1日2組']),
('kitanokaze-saryo','きたの風茶寮「しおん」','神奈川・箱根','客室「しおん」（1室限定）','客室サウナ（テラス）','可','あり（専用）','神奈川・箱根','スカイテラスにサウナ・専用水風呂・大涌谷の白濁湯。24時間使える1室だけの部屋。',['1室限定','24時間']),
]
KS=[
('setre-himeji','セトレハイランドヴィラ姫路「TOTONOI」','兵庫・姫路','客室「TOTONOI」（最大7名）','バレルサウナ（宮崎杉）','確認中','確認中','兵庫・姫路','部屋直結テラスの宮崎杉バレルサウナ。標高300mから姫路城を望む最大7名の部屋。',['最大7名','宮崎杉']),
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
    area_update('kanto.html',KT,'関東エリアの一覧です。東京・神奈川・千葉・埼玉・群馬・栃木・茨城の39軒。ビジネスホテル型から全室サウナ付きの宿、箱根・湯河原・那須・草津の温泉宿まで幅広く収録しています。','関東エリアの一覧です。東京・神奈川・千葉・埼玉・群馬・栃木・茨城の41軒。茨城・結城の桧のバレルサウナと、箱根・仙石原の1室限定サウナテラスが加わりました。')
    area_update('kansai.html',KS,'関西エリアの一覧です。大阪・京都・兵庫・奈良・滋賀・和歌山の30軒と、補欠掲載1軒を収録しています。和歌山の掲載で、空白県は解消しました。','関西エリアの一覧です。大阪・京都・兵庫・奈良・滋賀・和歌山の31軒と、補欠掲載1軒を収録しています。姫路の山の上の、宮崎杉バレルサウナ付き客室が加わりました。')
    index_update(KT+KS,208,211)
if __name__=='__main__': main()
