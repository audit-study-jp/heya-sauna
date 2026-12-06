#!/usr/bin/env python3
"""Fable構造レビュー実施フェーズ E (2026-12-06)
「掲載基準と確認方法」固定ページ standards.html を about.html の殻から作る。
本文は Fable 設計の全文 (design-output-2 項目E)。about.html の編集方針へリンクを追加し、sitemap へ登録する。
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent

MAIN = """<main class="narrow">
<h1>掲載基準と確認方法</h1>
<p>サウなお宿は、サウナ付き客室の図鑑です。このページでは、どんな宿を載せ、何をどう確認しているかを説明します。</p>
<h2>掲載する宿</h2>
<p>掲載するのは、次の2種類の宿だけです。</p>
<ul class="check">
<li>客室そのものにサウナが付いている宿</li>
<li>館内で貸切利用できるプライベートサウナのある宿</li>
</ul>
<p>どちらにも当てはまらない宿は掲載しません。</p>
<h2>確認する項目</h2>
<p>次の項目を、公式サイトなどの公式情報で確認してから掲載します。</p>
<ul class="check">
<li>対象客室</li>
<li>室数</li>
<li>ロウリュの可否</li>
<li>水風呂の形</li>
</ul>
<h2>価格の表示</h2>
<p>価格は、公式情報で確認できた場合だけ表示します。表示するときは、出典と確認日を併記します。確認できていない施設には価格を付けません。</p>
<h2>体験談の扱い</h2>
<p>体験していないことを、体験談として書きません。</p>
<h2>確認日</h2>
<p>各施設ページに、公式情報を確認した日を明記しています。掲載情報は確認日時点のものです。予約の前に、各宿の公式情報もあわせてご確認ください。</p>
<h2>広告リンクとPR表記</h2>
<p>Agodaなどの広告リンクを置くページには、PR表記を付けます。</p>
<h2>運営</h2>
<p>サウなお宿 編集部</p>
</main>"""


def main():
    about = (ROOT / "about.html").read_text(encoding="utf-8")
    t = about
    t = t.replace("<title>運営者情報｜サウなお宿</title>", "<title>掲載基準と確認方法｜サウなお宿</title>")
    t = t.replace('content="サウなお宿の運営者情報と、編集方針・PR表記についてです。"',
                  'content="サウなお宿の掲載基準と、施設情報の確認方法について説明します。"')
    t = t.replace('<meta property="og:title" content="運営者情報｜サウなお宿">',
                  '<meta property="og:title" content="掲載基準と確認方法｜サウなお宿">')
    t = t.replace('href="https://saunaoyado.com/about.html"', 'href="https://saunaoyado.com/standards.html"')
    t = t.replace('"name": "運営者情報", "item": "https://saunaoyado.com/about.html"',
                  '"name": "掲載基準と確認方法", "item": "https://saunaoyado.com/standards.html"')
    t = re.sub(r"<main.*?</main>", MAIN, t, flags=re.S)
    if "掲載基準と確認方法" not in t or "<h1>掲載基準と確認方法</h1>" not in t:
        raise SystemExit("FAIL: standards.html generation did not produce expected content")
    (ROOT / "standards.html").write_text(t, encoding="utf-8")
    print("OK standards.html created")

    # about.html の編集方針へリンク追加 (編集方針セクション末尾 = PR表記について の直前)
    a = (ROOT / "about.html").read_text(encoding="utf-8")
    if "standards.html" not in a:
        anchor = "<h2>PR表記について</h2>"
        if anchor not in a:
            raise SystemExit("FAIL: about.html anchor not found")
        a = a.replace(anchor, '<p>掲載基準と確認方法の詳細は「<a href="standards.html">掲載基準と確認方法</a>」をご覧ください。</p>\n' + anchor, 1)
        (ROOT / "about.html").write_text(a, encoding="utf-8")
        print("OK about.html link added")

    # sitemap へ追加
    s = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    if "standards.html" not in s:
        entry = "<url><loc>https://saunaoyado.com/about.html</loc><lastmod>2026-12-05</lastmod><priority>0.5</priority></url>"
        new_entry = entry + "\n<url><loc>https://saunaoyado.com/standards.html</loc><lastmod>2026-12-06</lastmod><priority>0.5</priority></url>"
        if entry not in s:
            raise SystemExit("FAIL: sitemap anchor not found")
        s = s.replace(entry, new_entry, 1)
        (ROOT / "sitemap.xml").write_text(s, encoding="utf-8")
        print("OK sitemap updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
