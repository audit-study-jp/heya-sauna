#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第12便の反映: area(kyushu/okinawa)・index・sitemap。総施設数 213→217"""
import re, io, json
BASE='/home/hatch/workspace/sauna-site/'
KY=[
('kasan-kirishima','ただよう宿 霞燦 -kasan-','鹿児島・霧島','1階の2室','客室サウナ','確認中','あり（対象客室内）','霧島','霧島神宮駅徒歩1分。全5室のうち1階2室に天然温泉・サウナ・水風呂。2025年10月開業。',['駅徒歩1分','1階2室のみ']),
('tennojaku-amakusa','天ノ寂','熊本・上天草','スイート（5〜6階・4室）','客室サウナ','確認中','あり（内風呂）','天草・松島','最上階スイートの内風呂にサウナと水風呂、テラスに松島温泉の露天風呂。室内115㎡。',['最上階スイート','松島温泉']),
]
OK=[
('iluvio-motobu','ILUVIO Resort Motobu','沖縄・本部','ヴィラ全体（1組限定）','プライベートサウナ','可','あり','本部町','1組限定243㎡。ロウリュ可のプライベートサウナと水風呂、12mプール。',['1組限定','ロウリュ可']),
('crystal-villa-nanjo','クリスタルヴィラ南城','沖縄・南城','全7棟','棟専用サウナ（5棟はバレル）','確認中','確認中（プールあり）','南城','A〜Gの全7棟にサウナ。人数に合わせて棟を選べる貸切ヴィラ群。',['全7棟サウナ','バレルサウナ']),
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
    anchor='<div class="card"><span class="badge">南城</span><h3><a href="hotel/celevi-nanjo.html">'
    i=s.find(anchor)
    if i<0:
        # fallback: insert before closing of cards grid - use first card end
        anchor2='<div class="card">'
        i=s.find(anchor2); assert i>=0
        end=s.find('</div></div>\n', i)+len('</div></div>\n')
    else:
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
    area_update('kyushu.html',KY,'九州エリアの一覧です。福岡・長崎・佐賀・大分・熊本・宮崎・鹿児島の25軒。糸島の貸切ヴィラ群5軒と、別府・日田・由布院の大分3軒が加わりました。','九州エリアの一覧です。福岡・長崎・佐賀・大分・熊本・宮崎・鹿児島の27軒。霧島神宮駅前の霞燦と、天草・松島の天ノ寂が加わりました。')
    area_update('okinawa.html',OK,'沖縄エリアの一覧です。那覇・北谷・宮古島・古宇利島・本部町・恩納村・読谷・南城・久米島の13軒を収録しています。久米島が加わり、離島は宮古島と2島になりました。','沖縄エリアの一覧です。那覇・北谷・宮古島・古宇利島・本部町・恩納村・読谷・南城・久米島の15軒を収録しています。本部町の1組限定ヴィラと、南城の全棟サウナ付きヴィラ群が加わりました。')
    index_update(KY+OK,213,217)
if __name__=='__main__': main()
