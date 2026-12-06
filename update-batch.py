#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""汎用: トップ/エリア/sitemap へ施設バッチを反映する
使い方: update-batch.py <batch.json>
batch.json: {area_slug, area_label, old_total, new_total, old_area_count, new_area_count,
             area_intro_old, area_intro_new, cards:[{badge,slug,title,text,chips[]}],
             rows:[{slug,area_cell,room,stype,loyly,water}]}  # index比較表用
             area_rows 省略時は rows から生成（施設名+所在地表記は titles で補完）
"""
import sys, json, re, io
BASE='/home/hatch/workspace/sauna-site/'
cfg=json.load(open(sys.argv[1],encoding='utf-8'))
cards=cfg['cards']; rows=cfg['rows']
names={c['slug']:c['title'] for c in cards}

idx=open(BASE+'index.html',encoding='utf-8').read()
ot,nt=cfg['old_total'],cfg['new_total']
idx=idx.replace(f'全国{nt- (nt-ot)}軒（個別ページ{nt-1-(nt-ot)}軒＋補欠掲載1軒）', f'全国{nt}軒（個別ページ{nt-1}軒＋補欠掲載1軒）')
idx=idx.replace(f'全{nt-1-(nt-ot)}軒（＋補欠掲載1軒）', f'全{nt-1}軒（＋補欠掲載1軒）')
# area badge
idx=re.sub(r'(<span class="badge">)\d+軒(</span><h3><a href="area/%s\.html">)'%cfg['area_slug'], rf'\g<1>{cfg["new_area_count"]}軒\g<2>', idx, count=1)
card_html=''.join('<div class="card"><span class="badge">%s</span><h3><a href="hotel/%s.html">%s</a></h3><p>%s</p><div class="spec-chips">%s</div></div>\n'%(c['badge'],c['slug'],c['title'],c['text'],''.join('<span class="spec-chip">%s</span>'%x for x in c['chips'])) for c in cards)
end_marker='</div>\n<h2 id="compare">'
assert end_marker in idx
idx=idx.replace(end_marker, card_html+'</div>\n<h2 id="compare">',1)
row_html=''.join('<tr><td><a href="hotel/%s.html">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td><td><a href="hotel/%s.html">詳細と予約状況</a></td></tr>\n'%(r['slug'],names[r['slug']],r['area_cell'],r['room'],r['stype'],r['loyly'],r['water'],r['slug']) for r in rows)
ti=idx.index('</table>')
idx=idx[:ti]+row_html+idx[ti:]
open(BASE+'index.html','w',encoding='utf-8').write(idx)
print('index updated', ot,'->',nt)

p=BASE+'area/'+cfg['area_slug']+'.html'
t=open(p,encoding='utf-8').read()
if cfg.get('area_intro_old'):
    assert cfg['area_intro_old'] in t, 'area intro not found'
    t=t.replace(cfg['area_intro_old'], cfg['area_intro_new'])
arows=cfg.get('area_rows') or rows
def arow(r):
    loc=r.get('area_loc') or r['area_cell']
    return '<tr><td><a href="../hotel/%s.html">%s</a>（%s）</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="price-na">確認中</span></td><td><a href="../hotel/%s.html">詳細と予約状況</a></td></tr>\n'%(r['slug'],names[r['slug']],loc,r['room'],r['stype'],r['loyly'],r['water'],r['slug'])
rows_html=''.join(arow(r) for r in arows)
ti=t.index('</table>')
t=t[:ti]+rows_html+t[ti:]
def add_items(mm):
    body=mm.group(0)
    poss=[int(x) for x in re.findall(r'"position": (\d+)', body)]
    nxt=max(poss)+1 if poss else 1
    items=', '.join(json.dumps({"@type":"ListItem","position":nxt+i,"name":names[s],"url":f"https://saunaoyado.com/hotel/{s}.html"},ensure_ascii=False,separators=(', ',': ')) for i,s in enumerate(names))
    return body[:-2]+', '+items+body[-2:]
t2=re.sub(r'\{"@context": "https://schema\.org", "@type": "ItemList".*?\]\}', add_items, t, count=1, flags=re.S)
if t2==t: print('WARN: ItemList not updated in area page')
t=t2
open(p,'w',encoding='utf-8').write(t)
print('area updated')

sm=open(BASE+'sitemap.xml',encoding='utf-8').read()
add=''.join(f'<url><loc>https://saunaoyado.com/hotel/{s}.html</loc><lastmod>2026-12-06</lastmod><priority>0.7</priority></url>\n' for s in names)
sm=sm.replace('</urlset>', add+'</urlset>')
sm=re.sub(r'(<loc>https://saunaoyado\.com/area/%s\.html</loc><lastmod>)[^<]+'%cfg['area_slug'], r'\g<1>2026-12-06', sm)
sm=re.sub(r'(<loc>https://saunaoyado\.com/</loc><lastmod>)[^<]+', r'\g<1>2026-12-06', sm)
open(BASE+'sitemap.xml','w',encoding='utf-8').write(sm)
print('sitemap updated')
