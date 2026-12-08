#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re, io, json, glob
BASE='/home/hatch/workspace/sauna-site/'
KROWS=[
 ('mikiya-kinosaki','城崎温泉 三木屋','兵庫・豊岡','特別室22号室の客室内スチームサウナ','スチームサウナ','対象外（スチーム式）','確認中','兵庫・豊岡','特別室22号室（106㎡）だけのスチームサウナとヒバ風呂。部屋のお湯は温泉ではなく沸かし湯。',['1室限定','登録有形文化財']),
 ('glammare-awaji','グランマーレ淡路（GLAMP MARE）','兵庫・淡路市','モルトドーム専用デッキの薪サウナ','薪サウナ','確認中','確認中','兵庫・淡路市','全5棟中モルトドーム1棟だけの薪サウナ「Aurora」。時間制限なし、全棟に客室温泉風呂。',['モルトドーム限定','薪サウナ']),
]
CROWS=[
 ('atami-fuga','熱海風雅','静岡・熱海','客室内バレルサウナ（2室限定）','バレルサウナ','可','ジャグジー（クールダウン可）','静岡・熱海','2026年8月オープンの2室限定ツイン。ロウリュ可、ジャグジー半露天風呂は温泉ではない。',['2室限定','ロウリュ可']),
]
def add_rows(area, rows):
    p=BASE+f'area/{area}.html'; s=io.open(p,encoding='utf-8').read()
    for R in rows:
        if R[0] not in s:
            row=f'<tr><td><a href="../hotel/{R[0]}.html">{R[1]}</a>（{R[2]}）</td><td>{R[3]}</td><td>{R[4]}</td><td>{R[5]}</td><td>{R[6]}</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/{R[0]}.html">詳細と予約状況</a></td></tr>\n'
            s=s.replace('</table></div>', row+'</table></div>',1)
            m=re.search(r'("@type": "ItemList".*?"itemListElement": \[)(.*?)(\]\})</script>', s, re.S)
            if m:
                items=json.loads('['+m.group(2)+']')
                items.append({"@type":"ListItem","position":len(items)+1,"name":f"{R[1]}（{R[2]}）","url":f"https://saunaoyado.com/hotel/{R[0]}.html"})
                s=s[:m.start(2)]+json.dumps(items,ensure_ascii=False)[1:-1]+s[m.end(2):]
    io.open(p,'w',encoding='utf-8').write(s); print(area,'updated')
add_rows('kansai', KROWS); add_rows('chubu', CROWS)
# area intro texts
p=BASE+'area/kansai.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('大阪・京都・兵庫・奈良・滋賀・和歌山の38軒と、補欠掲載1軒を収録しています。淡路島に、由良の一棟貸し2棟と、生穂の全室サウナ付きRAY棟が加わりました。','大阪・京都・兵庫・奈良・滋賀・和歌山の40軒と、補欠掲載1軒を収録しています。城崎温泉・三木屋の特別室22号室（スチームサウナ）と、淡路島・グランマーレ淡路のモルトドーム（薪サウナ）が加わりました。')
io.open(p,'w',encoding='utf-8').write(s)
p=BASE+'area/chubu.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('静岡・石川・山梨・長野・新潟・富山・福井・岐阜・三重の39軒で、掲載エリアの中で最多です。','静岡・石川・山梨・長野・新潟・富山・福井・岐阜・三重の40軒で、掲載エリアの中で最多です。熱海風雅の2室限定バレルサウナが加わりました。')
io.open(p,'w',encoding='utf-8').write(s)
# index
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('全国222軒（個別ページ221軒＋補欠掲載1軒）','全国225軒（個別ページ224軒＋補欠掲載1軒）')
for R in KROWS+CROWS:
    if R[0] not in s:
        card=f'<div class="card"><span class="badge">{R[7]}</span><h3><a href="hotel/{R[0]}.html">{R[1]}</a></h3><p>{R[8]}</p><div class="spec-chips">'+''.join(f'<span class="spec-chip">{c}</span>' for c in R[9])+'</div></div>\n'
        anchor='<div class="card"><span class="badge">沖縄・南城</span><h3><a href="hotel/celevi-nanjo.html">'
        i=s.find(anchor); assert i>=0; end=s.find('</div></div>\n', i)+len('</div></div>\n'); s=s[:end]+card+s[end:]
        crow=f'<tr><td><a href="hotel/{R[0]}.html">{R[1]}</a></td><td>{R[2]}</td><td>{R[3]}</td><td>{R[4]}</td><td>{R[5]}</td><td>{R[6]}</td><td><span class="price-na">確認中</span></td><td><a href="hotel/{R[0]}.html">詳細と予約状況</a></td></tr>\n'
        j=s.find('<table class="compare">'); k=s.find('</table>', j); s=s[:k]+crow+s[k:]
total=len(glob.glob(BASE+'hotel/*.html'))
real=0
for fn in glob.glob(BASE+'hotel/*.html'):
    t=io.open(fn,encoding='utf-8').read()
    if 'a8mat=4BGK7W' in t and 'agoda.com' in t: real+=1
s=re.sub(r'agodaリンクは\d+軒中\d+軒に設置済み', f'agodaリンクは{total}軒中{real}軒に設置済み', s)
s=re.sub(r'全\d+軒（＋補欠掲載1軒）', f'全{total}軒（＋補欠掲載1軒）', s)
s=s.replace('関西地方38軒を、','関西地方40軒を、').replace('関西地方38軒','関西地方40軒')
io.open(p,'w',encoding='utf-8').write(s); print('index total',total,'real agoda',real)
# kansai article counts
p=BASE+'articles/kansai-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('38軒まで増えました','40軒まで増えました').replace('<strong>38軒</strong>','<strong>40軒</strong>').replace('関西地方38軒','関西地方40軒')
io.open(p,'w',encoding='utf-8').write(s); print('kansai article updated')
# awaji article: add glammare
p=BASE+'articles/awaji-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
if 'glammare-awaji' not in s:
    add='<h2>東海岸・釜口: グランマーレ淡路の薪サウナは1棟だけ</h2>\n<p>淡路市釜口の<a href="../hotel/glammare-awaji.html">グランマーレ淡路</a>は全5棟のグランピングで、サウナがあるのは最も大きいモルトドーム（76㎡・4〜10名）だけです。2026年夏に入った薪サウナ「Aurora」は利用時間の制限なし。同じ東海岸でも、北東の高台のSANUが「全室付き」なのに対して、こちらは「1棟限定」。大人数の棟を取るかどうかで、サウナの有無まで決まります。</p>\n'
    anchor='<h2>洲本の東海岸: 海まで数歩の一棟貸し</h2>'
    i=s.find(anchor); assert i>=0; s=s[:i]+add+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('awaji article updated')
# sitemap hotels
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
for R in KROWS+CROWS:
    if R[0] not in s:
        s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{R[0]}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
