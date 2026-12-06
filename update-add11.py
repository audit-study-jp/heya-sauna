#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第11便の反映: area(kansai)・index・sitemap。総施設数 211→213"""
import re, io, json
BASE='/home/hatch/workspace/sauna-site/'
KT=[
('enishi-nara-sanjo','えにし 奈良三条','奈良・奈良市','一棟貸し全体（最大14名）','プライベートサウナ','確認中','あり（壺型）','奈良・奈良市','一棟貸し。サウナの先に壺型水風呂と檜風呂。JR奈良駅徒歩7分。',['最大14名','壺型水風呂']),
('villa-makino','VILLA MAKINO','滋賀・高島','ヴィラ全体（1日1組）','客室サウナ（フィンランド式）','可','確認中（プールあり）','滋賀・高島','琵琶湖を望む客室サウナと自家源泉の客室温泉。愛犬OKの1日1組。',['琵琶湖ビュー','愛犬OK']),
]
KS=[]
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
    area_update('kansai.html',KT,'関西エリアの一覧です。大阪・京都・兵庫・奈良・滋賀・和歌山の31軒と、補欠掲載1軒を収録しています。姫路の山の上の、宮崎杉バレルサウナ付き客室が加わりました。','関西エリアの一覧です。大阪・京都・兵庫・奈良・滋賀・和歌山の33軒と、補欠掲載1軒を収録しています。奈良市の一棟貸しと、琵琶湖湖西の客室サウナ付きヴィラが加わりました。')
    index_update(KT,211,213)
if __name__=='__main__': main()
