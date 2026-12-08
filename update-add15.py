#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re, io, json, glob
BASE='/home/hatch/workspace/sauna-site/'
ROWS=[
 ('hous-agal-awaji','HOUS_AGAL Beach Club & Villa 淡路','兵庫・洲本','一棟貸し2棟の専用サウナ','棟専用サウナ','確認中','確認中','兵庫・洲本','海まで数歩の一棟貸し2棟（Pool Villa／Dog Villa）。各棟1日1組・最大8名、サウナと露天風呂付き。水風呂は公式で確認中。',['1日1組','海まで数歩']),
 ('sanu-awajishima-1st','SANU 2nd Home 淡路島1st','兵庫・淡路市','全室プライベートサウナ','プライベートサウナ（全室）','確認中','確認中','兵庫・淡路市','2026年10月開業。全室サウナ付きのRAY棟（定員4名／6名）、会員登録なしで1泊から泊まれるStayプランあり。',['全室サウナ','1泊から可']),
]
p=BASE+'area/kansai.html'; s=io.open(p,encoding='utf-8').read()
for R in ROWS:
    if R[0] not in s:
        row=f'<tr><td><a href="../hotel/{R[0]}.html">{R[1]}</a>（{R[2]}）</td><td>{R[3]}</td><td>{R[4]}</td><td>{R[5]}</td><td>{R[6]}</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/{R[0]}.html">詳細と予約状況</a></td></tr>\n'
        s=s.replace('</table></div>', row+'</table></div>',1)
        m=re.search(r'("@type": "ItemList".*?"itemListElement": \[)(.*?)(\]\})</script>', s, re.S)
        if m:
            items=json.loads('['+m.group(2)+']')
            items.append({"@type":"ListItem","position":len(items)+1,"name":f"{R[1]}（{R[2]}）","url":f"https://saunaoyado.com/hotel/{R[0]}.html"})
            s=s[:m.start(2)]+json.dumps(items,ensure_ascii=False)[1:-1]+s[m.end(2):]
s=s.replace('大阪・京都・兵庫・奈良・滋賀・和歌山の36軒と、補欠掲載1軒を収録しています。桜ノ宮の館内貸切と、山添村の薪の屋外サウナ（時間枠貸切）が加わりました。','大阪・京都・兵庫・奈良・滋賀・和歌山の38軒と、補欠掲載1軒を収録しています。淡路島に、由良の一棟貸し2棟と、生穂の全室サウナ付きRAY棟が加わりました。')
io.open(p,'w',encoding='utf-8').write(s); print('kansai updated')
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('全国220軒（個別ページ219軒＋補欠掲載1軒）','全国222軒（個別ページ221軒＋補欠掲載1軒）')
for R in ROWS:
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
s=s.replace('関西地方36軒を、','関西地方38軒を、')
io.open(p,'w',encoding='utf-8').write(s); print('index total',total,'real agoda',real)
p=BASE+'articles/kansai-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('関西地方の客室サウナ付きの宿は36軒まで増えました','関西地方の客室サウナ付きの宿は38軒まで増えました').replace('関西地方は<strong>36軒</strong>まで増え','関西地方は<strong>38軒</strong>まで増え').replace('関西地方36軒','関西地方38軒')
io.open(p,'w',encoding='utf-8').write(s); print('kansai article updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
for R in ROWS:
    if R[0] not in s:
        s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{R[0]}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
