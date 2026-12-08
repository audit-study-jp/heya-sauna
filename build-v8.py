#!/usr/bin/env python3
"""v8: Juice構成への作り替え + 階層化(エリア→都道府県→施設) + 注記削除"""
import json, re
from pathlib import Path
ROOT = Path(__file__).parent
data = json.loads((ROOT/"facilities.json").read_text(encoding="utf-8"))
facs = data["facilities"]
AREAS = {"hokkaido":"北海道地方","tohoku":"東北地方","kanto":"関東地方","chubu":"中部地方","kansai":"関西地方","chugoku":"中国地方","shikoku":"四国地方","kyushu":"九州地方","okinawa":"沖縄"}
PREF_SLUG = {"北海道":"hokkaido","青森県":"aomori","岩手県":"iwate","宮城県":"miyagi","秋田県":"akita","山形県":"yamagata","福島県":"fukushima","茨城県":"ibaraki","栃木県":"tochigi","群馬県":"gunma","埼玉県":"saitama","千葉県":"chiba","東京都":"tokyo","神奈川県":"kanagawa","新潟県":"niigata","富山県":"toyama","石川県":"ishikawa","福井県":"fukui","山梨県":"yamanashi","長野県":"nagano","岐阜県":"gifu","静岡県":"shizuoka","愛知県":"aichi","三重県":"mie","滋賀県":"shiga","京都府":"kyoto","大阪府":"osaka","兵庫県":"hyogo","奈良県":"nara","和歌山県":"wakayama","鳥取県":"tottori","島根県":"shimane","岡山県":"okayama","広島県":"hiroshima","山口県":"yamaguchi","徳島県":"tokushima","香川県":"kagawa","愛媛県":"ehime","高知県":"kochi","福岡県":"fukuoka","佐賀県":"saga","長崎県":"nagasaki","熊本県":"kumamoto","大分県":"oita","宮崎県":"miyazaki","鹿児島県":"kagoshima","沖縄県":"okinawa"}

# ---------- 1. 注記文・約束セクションの削除 (indexは再構築で消えるため about のみここで) ----------
about = ROOT/"about.html"; t = about.read_text(encoding="utf-8")
t2 = t.replace("<li>体験していないことを体験談として書きません。</li>", "")
assert t2 != t; about.write_text(t2, encoding="utf-8")
print("about: removed experience note")

# ---------- 2. 施設ページのパンくずに都道府県を挿入 ----------
by_slug = {f["slug"]: f for f in facs}
n_crumb = 0
for f in facs:
    pref = f.get("prefecture") or ""
    if not pref or f["area"] not in AREAS: continue
    p = ROOT/"hotel"/f"{f['slug']}.html"
    h = p.read_text(encoding="utf-8")
    old = f'<a href="../area/{f["area"]}.html">{AREAS[f["area"]]}の宿一覧</a><span class="sep">›</span>'
    if old in h and f"/{PREF_SLUG[pref]}.html" not in h.split('class="crumb"')[1].split("</nav>")[0].split("</div>")[0] if 'class="crumb"' in h else True:
        new = old + f'<a href="../area/{f["area"]}/{PREF_SLUG[pref]}.html">{pref}の宿一覧</a><span class="sep">›</span>'
        p.write_text(h.replace(old, new, 1), encoding="utf-8"); n_crumb += 1
print("hotel breadcrumbs updated:", n_crumb)

# ---------- 3. index.html 再構築 (Juice骨格) ----------
idx = (ROOT/"index.html").read_text(encoding="utf-8")
head = idx[:idx.find("<main>")]
foot = idx[idx.find("<footer"):]
main_old = idx[idx.find("<main>"):idx.find("</main>")]
def grab(pat, s, flags=re.S):
    m = re.search(pat, s, flags); return m.group(0) if m else ""
feature = grab(r'<section class="feature-v7".*?</section>', main_old)
articles = grab(r'<h2>特集・読みもの</h2>.*?(?=<h2>このサイトの約束</h2>)', main_old)
closing = grab(r'<section class="closing.*?</section>', main_old) or grab(r'<div class="closing">.*?</div>\s*(?=</main>)', main_old)
area_desc = {"hokkaido":"札幌・函館・阿寒湖・帯広・知床。温泉地から都市型まで。","tohoku":"仙台・盛岡・かみのやま・郡山・深浦。ビジネスホテル型の客室サウナも。","kanto":"東京・横浜・箱根・草津・日光など。価格帯も幅広く。","chubu":"名古屋・熱海・金沢・軽井沢・河口湖・高山・伊勢志摩など、掲載最多のエリア。","kansai":"大阪・京都・神戸・有馬・奈良・琵琶湖・白浜、淡路島の貸切ヴィラまで。","chugoku":"皆生・松江・湯原・広島・長門湯本。貸切型から老舗旅館まで。","shikoku":"鳴門・松山・東道後・高知・小豆島・さぬき・南国。","kyushu":"福岡・長崎・武雄・別府・黒川・霧島・宮崎・鹿児島。","okinawa":"那覇・北谷・宮古島・古宇利島・本部町。"}
region_rows = ""
for slug, name in AREAS.items():
    prefs = sorted({f["prefecture"] for f in facs if f["area"] == slug and f.get("prefecture")})
    pref_links = "・".join(f'<a href="area/{slug}/{PREF_SLUG[p]}.html">{p}</a>' for p in prefs)
    region_rows += f'<div class="region-row"><div class="region-main"><span class="badge"><span data-gen-area="{slug}"></span>軒</span><h3><a href="area/{slug}.html">{name}</a></h3><p>{area_desc[slug]}</p></div><p class="region-prefs">{pref_links}</p></div>\n'
new_main = f"""<main>
<section class="hero-v8"><img class="hero-v8-bg" src="assets/hero-sauna.jpg" alt="客室に備えられた木のサウナブースと湯船のイラスト"><div class="hero-v8-inner"><p class="kicker">SAUNA OYADO — サウナ付き客室の図鑑</p><h1>自分だけのサウナで<br><span class="accent">泊まる</span>。</h1><p class="hero-v8-sub">部屋でととのう宿だけを、集めました。</p><div class="hero-cta"><a class="btn" href="#areas">エリアから探す</a><a class="btn ghost" href="#feature">まず見てほしい3軒</a></div></div></section>
<section class="intro-v8"><div class="intro-v8-media"><img src="assets/dusk-totonoi.jpg" alt="夕景のなかでくつろぐ時間のイラスト" loading="lazy"></div><div class="intro-v8-text"><h2>部屋に、サウナがある宿だけ。</h2><p>サウなお宿は、館内の大浴場ではなく<strong>泊まる客室そのものにサウナが付いている宿</strong>と、館内で貸切利用できるプライベートサウナのある宿だけを紹介する図鑑です。「サウナ付き」と書いてあっても、付いているのは一部の客室だけ——そんな取り違えをなくすため、対象客室・室数・ロウリュ可否・水風呂の形まで、公式情報で確認して掲載します。</p><p class="intro-v8-note">熱に包まれて、何も考えない時間。その静けさを、誰にも気兼ねせず、自分たちだけのものにする休日へ。</p></div></section>
<div id="feature">{feature}</div>
<section class="rhythm-v8"><h2>自分の部屋の中に、サウナがある。<span class="rhythm-sub">誰にも会わず、時間を気にせず。</span></h2><p class="section-lead">扉を閉めたら、あとは、ととのうだけ。ロウリュをかけるタイミングも、入る時刻も、休む長さも、すべて自分で決められる。並ぶことも、着替えて大浴場へ移動することも、人目を気にすることもない。チェックインからチェックアウトまで、サウナは自分のものになる。</p><div class="rhythm-v8-grid"><figure><img src="assets/rhythm-loyly.jpg" alt="サウナストーンに柄杓で水をかけるロウリュの実写写真" loading="lazy"><figcaption><strong>ロウリュも、自分の手で</strong>熱くしたくなったら、その場で柄杓を取る。誰の順番も待たない。夜中でも、明け方でも、思い立ったときに。</figcaption></figure><figure><img src="assets/rhythm-coldbath.jpg" alt="山の景色に面した木の水風呂の実写写真" loading="lazy"><figcaption><strong>水風呂は、扉の向こう</strong>熱のあとは、数歩で冷たさの中へ。浸かる長さも、繰り返す回数も、自分のペースで。</figcaption></figure><figure><img src="assets/rhythm-bed.jpg" alt="夕方の温かい灯りに包まれた客室の白いベッドの実写写真" loading="lazy"><figcaption><strong>ととのったら、そのままベッドへ</strong>外気浴で風にほどけたあとは、眠くなったらそのまま布団へ。誰にも急かされない夜が、もう少し続く。</figcaption></figure></div><p class="rhythm-note">※サウナ・水風呂・外気浴スペースの形は施設ごとに異なります。各施設ページで、公式確認済みの設備をご確認ください。</p></section>
<section class="band-v8"><div class="band-v8-inner"><p class="kicker">特集</p><h2>雪の季節にこそ、熱を。</h2><p>冬の温泉地で、雪を見ながら入る客室サウナ。寒さとの落差が大きい季節の宿を、特集でまとめました。</p><a class="btn" href="articles/winter-sauna-rooms.html">冬のサウナ付き客室 特集を読む</a></div></section>
<section class="stats-v7" aria-label="掲載数"><div class="stat-v7"><span class="stat-num" data-gen="total"></span><span class="stat-label">掲載軒数（軒）</span></div><div class="stat-v7"><span class="stat-num" data-gen="prefectures"></span><span class="stat-label">都道府県</span></div><div class="stat-v7"><span class="stat-num" data-gen="couple"></span><span class="stat-label">2人で入れることを確認した宿（軒）</span></div><div class="stat-v7"><span class="stat-num" data-gen="price"></span><span class="stat-label">料金を公式情報で確認した宿（軒）</span></div></section><p class="stats-note">全施設のページに、公式情報を確認した日付を記載しています。</p>
<h2 id="areas">エリアから探す</h2>
<p class="section-lead">海へ、山へ、あるいは近くの街へ。次の休みの方角を、ここから。エリアを選ぶと、都道府県ごとに宿を見られます。</p>
<div class="regions-v8">
{region_rows}</div>
{articles}
{closing}
<p class="pr-note">このサイトにはアフィリエイト広告（PR）を含むページがあります。詳しくは<a href="disclosure.html">広告・PR表記について</a>をご覧ください。</p>
</main>
"""
(ROOT/"index.html").write_text(head + new_main + foot, encoding="utf-8")
print("index rebuilt, feature:", bool(feature), "articles:", bool(articles), "closing:", bool(closing))
