#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re, io, json, glob
BASE='/home/hatch/workspace/sauna-site/'
KROWS=[
 ('base-layer-kobe','BASE LAYER HOTEL KOBE SANNOMIYA','兵庫・神戸','SAUNA QUEEN ROOMの客室内サウナ','ボタン式ロウリュ','可（ボタン式）','客室内水風呂','兵庫・神戸','三宮・トアロード沿い、2026年11月開業。全11タイプでサウナ付きはSAUNA QUEEN ROOM（37㎡）だけ。',['1タイプ限定','水風呂付き']),
 ('kamome-pool-house','KAMOME SLOW HOTEL POOL HOUSE','兵庫・淡路市','棟専用のヒノキサウナ室','ヒノキサウナ（HARVIA）','可','確認中（プールでクールダウン）','兵庫・淡路市','淡路島西海岸の1日1組ヴィラ。563坪の敷地にプールとヒノキのサウナ室、全プラン朝食付き。',['1日1組','ヒノキサウナ']),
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
add_rows('kansai', KROWS)
p=BASE+'area/kansai.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('大阪・京都・兵庫・奈良・滋賀・和歌山の40軒と、補欠掲載1軒を収録しています。城崎温泉・三木屋の特別室22号室（スチームサウナ）と、淡路島・グランマーレ淡路のモルトドーム（薪サウナ）が加わりました。','大阪・京都・兵庫・奈良・滋賀・和歌山の42軒と、補欠掲載1軒を収録しています。神戸三宮のBASE LAYER HOTEL（SAUNA QUEEN ROOM）と、淡路島西海岸のKAMOME SLOW HOTEL POOL HOUSE（ヒノキサウナ）が加わりました。')
io.open(p,'w',encoding='utf-8').write(s)
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('全国225軒（個別ページ224軒＋補欠掲載1軒）','全国227軒（個別ページ226軒＋補欠掲載1軒）')
for R in KROWS:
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
s=s.replace('関西地方40軒を、','関西地方42軒を、').replace('関西地方40軒','関西地方42軒')
io.open(p,'w',encoding='utf-8').write(s); print('index total',total,'real agoda',real)
p=BASE+'articles/kansai-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('40軒まで増えました','42軒まで増えました').replace('<strong>40軒</strong>','<strong>42軒</strong>').replace('関西地方40軒','関西地方42軒')
io.open(p,'w',encoding='utf-8').write(s); print('kansai article updated')
p=BASE+'articles/awaji-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
if 'kamome-pool-house' not in s:
    add='<h2>西海岸・郡家: KAMOME SLOW HOTEL POOL HOUSEのヒノキサウナ</h2>\n<p>淡路市郡家の<a href="../hotel/kamome-pool-house.html">KAMOME SLOW HOTEL POOL HOUSE</a>は、2026年4月に開いた1日1組・最大6名の1棟貸しです。563坪の敷地にプールとヒノキ製のサウナ室（HARVIA・ロウリュ可）があり、全プランに朝食が付きます。東海岸の宿が「棟・部屋タイプ限定」のサウナが多いのに対して、西海岸のこちらは棟ごと借りる形。専用の水風呂の案内は公式に出ていないので、クールダウンはプールと外気浴が中心です。</p>\n'
    anchor='<h2>東海岸・釜口: グランマーレ淡路の薪サウナは1棟だけ</h2>'
    i=s.find(anchor); assert i>=0, 'awaji anchor missing'; s=s[:i]+add+s[i:]
    io.open(p,'w',encoding='utf-8').write(s); print('awaji article updated')
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
for R in KROWS:
    if R[0] not in s:
        s=s.replace('</urlset>', f'<url><loc>https://saunaoyado.com/hotel/{R[0]}.html</loc><lastmod>2026-12-06</lastmod></url>\n</urlset>')
io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
