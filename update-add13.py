#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第13便の反映＋件数表示の実数修正（単位2）。総施設数 217→218"""
import re, io, json, glob
BASE='/home/hatch/workspace/sauna-site/'
R=('hotel-sails-osaka','HOTEL SAILS','大阪・港区','屋上施設（宿泊者限定・貸切）','テントサウナ（屋上）','確認中','なし（ヘッドシャワーでクールダウン）','大阪・港区','大阪港駅徒歩1分。屋上の貸切テントサウナと最大4名の屋外ジャグジー。水風呂はなくクールダウンはヘッドシャワー。',['屋上貸切','駅徒歩1分'])
# --- area/kansai.html ---
p=BASE+'area/kansai.html'; s=io.open(p,encoding='utf-8').read()
if 'hotel-sails-osaka' not in s:
    old='関西地方の一覧です。大阪・京都・兵庫・奈良・滋賀・和歌山の33軒と、補欠掲載1軒を収録しています。奈良市の一棟貸しと、琵琶湖湖西の客室サウナ付きヴィラが加わりました。'
    new='関西地方の一覧です。大阪・京都・兵庫・奈良・滋賀・和歌山の34軒と、補欠掲載1軒を収録しています。大阪港駅前の屋上貸切テントサウナが加わりました。'
    assert old in s; s=s.replace(old,new)
    row=f'<tr><td><a href="../hotel/{R[0]}.html">{R[1]}</a>（{R[2]}）</td><td>{R[3]}</td><td>{R[4]}</td><td>{R[5]}</td><td>{R[6]}</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/{R[0]}.html">詳細と予約状況</a></td></tr>\n'
    assert '</table></div>' in s; s=s.replace('</table></div>', row+'</table></div>',1)
    m=re.search(r'("@type": "ItemList".*?"itemListElement": \[)(.*?)(\]\})</script>', s, re.S)
    if m:
        items=json.loads('['+m.group(2)+']')
        items.append({"@type":"ListItem","position":len(items)+1,"name":f"{R[1]}（{R[2]}）","url":f"https://saunaoyado.com/hotel/{R[0]}.html"})
        s=s[:m.start(2)]+json.dumps(items,ensure_ascii=False)[1:-1]+s[m.end(2):]
    io.open(p,'w',encoding='utf-8').write(s)
print('kansai area updated')
# --- index.html: card + compare row + total ---
p=BASE+'index.html'; s=io.open(p,encoding='utf-8').read()
assert '全国217軒（個別ページ216軒＋補欠掲載1軒）' in s
s=s.replace('全国217軒（個別ページ216軒＋補欠掲載1軒）','全国218軒（個別ページ217軒＋補欠掲載1軒）')
card=f'<div class="card"><span class="badge">{R[7]}</span><h3><a href="hotel/{R[0]}.html">{R[1]}</a></h3><p>{R[8]}</p><div class="spec-chips">'+''.join(f'<span class="spec-chip">{c}</span>' for c in R[9])+'</div></div>\n'
anchor='<div class="card"><span class="badge">沖縄・南城</span><h3><a href="hotel/celevi-nanjo.html">'
i=s.find(anchor); assert i>=0
end=s.find('</div></div>\n', i)+len('</div></div>\n')
s=s[:end]+card+s[end:]
crow=f'<tr><td><a href="hotel/{R[0]}.html">{R[1]}</a></td><td>{R[2]}</td><td>{R[3]}</td><td>{R[4]}</td><td>{R[5]}</td><td>{R[6]}</td><td><span class="price-na">確認中</span></td><td><a href="hotel/{R[0]}.html">詳細と予約状況</a></td></tr>\n'
j=s.find('<table class="compare">'); k=s.find('</table>', j); assert j>0 and k>0
s=s[:k]+crow+s[k:]
# --- unit2: stale counts, computed from files ---
total=len(glob.glob(BASE+'hotel/*.html'))
real=sum(1 for f in glob.glob(BASE+'hotel/*.html') if 'a8mat=4BGK7W' in io.open(f,encoding='utf-8').read() and 'agoda.com' in io.open(f,encoding='utf-8').read())
s2=re.sub(r'agodaリンクは\d+軒中\d+軒に設置済み', f'agodaリンクは{total}軒中{real}軒に設置済み', s); assert s2!=s; s=s2
s2=s.replace('全141軒（＋補欠掲載1軒）', f'全{total}軒（＋補欠掲載1軒）'); assert s2!=s; s=s2
s=s.replace('関西地方30軒を、','関西地方34軒を、')
s=s.replace('九州地方25軒・沖縄13軒','九州地方27軒・沖縄15軒')
io.open(p,'w',encoding='utf-8').write(s); print('index updated total',total,'real',real)
# --- article count fixes ---
p=BASE+'articles/kansai-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('関西地方の客室サウナ付きの宿は30軒まで増えました','関西地方の客室サウナ付きの宿は34軒まで増えました')
s=s.replace('関西地方は<strong>30軒</strong>まで増え','関西地方は<strong>34軒</strong>まで増え')
io.open(p,'w',encoding='utf-8').write(s); print('kansai article fixed')
p=BASE+'articles/kyushu-okinawa-sauna-rooms.html'; s=io.open(p,encoding='utf-8').read()
s=s.replace('九州地方25軒・沖縄13軒','九州地方27軒・沖縄15軒')
s=s.replace('九州地方は<strong>25軒','九州地方は<strong>27軒').replace('沖縄は<strong>13軒','沖縄は<strong>15軒')
io.open(p,'w',encoding='utf-8').write(s); print('kyushu article fixed')
# --- sitemap ---
p=BASE+'sitemap.xml'; s=io.open(p,encoding='utf-8').read()
add=f'<url><loc>https://saunaoyado.com/hotel/{R[0]}.html</loc><lastmod>2026-12-06</lastmod></url>\n'
s=s.replace('</urlset>', add+'</urlset>')
io.open(p,'w',encoding='utf-8').write(s); print('sitemap updated')
