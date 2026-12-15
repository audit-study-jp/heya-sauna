/* ============================================================
   部屋サウナ図鑑 motion.js（v3／v6でしきい値修正: 巨大な .rv は交差率12%に届かず永久に透明になるため threshold:0 に変更）
   - バニラJSのみ・軽量。役割は「プログレッシブ・エンハンスメント」だけ:
     1) スクロールで .rv 要素をふわりと出す（IntersectionObserver）
     2) ヒーロー画像の緩やかなパララックス（トップのみ・PC幅のみ）
     3) スクロール時のヘッダー影
   - JS が無くても全コンテンツは表示される（初期非表示は html.js の下でのみ有効）。
   - prefers-reduced-motion の場合はモーション系をすべて無効化する。
   ============================================================ */
(function () {
  var root = document.documentElement;
  root.classList.add('js');

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- ヘッダーの影 --- */
  var header = document.querySelector('header.site');
  if (header) {
    var onScrollHeader = function () {
      header.classList.toggle('scrolled', window.scrollY > 8);
    };
    window.addEventListener('scroll', onScrollHeader, { passive: true });
    onScrollHeader();
  }

  var rvEls = document.querySelectorAll('.rv');

  if (reduce) {
    /* 動きを減らす設定では、リビール対象を即時表示して終わる */
    for (var i = 0; i < rvEls.length; i++) rvEls[i].classList.add('in');
    return;
  }

  /* --- スクロールリビール --- */
  if ('IntersectionObserver' in window && rvEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0, rootMargin: '0px 0px 12% 0px' });
    rvEls.forEach(function (el) { io.observe(el); });
  } else {
    rvEls.forEach(function (el) { el.classList.add('in'); });
  }

  /* --- ヒーローのパララックス（トップの .hero-media のみ） ---
     transform ではなく translate プロパティを使うので、
     CSS 側の呼吸ズーム（transform: scale）と競合しない。 */
  var heroImg = document.querySelector('.hero-media img');
  if (heroImg && window.innerWidth > 860) {
    var ticking = false;
    var onScrollHero = function () {
      if (!ticking) {
        window.requestAnimationFrame(function () {
          var y = window.scrollY;
          if (y < 720) heroImg.style.translate = '0 ' + Math.min(y * 0.06, 36) + 'px';
          ticking = false;
        });
        ticking = true;
      }
    };
    window.addEventListener('scroll', onScrollHero, { passive: true });
  }
})();

/* ============================================================
   P3-3 計測イベント (Astra 2026-12-07 設計 / followup 2026-12-08 実装)
   - 予算一覧→詳細: 帯・施設ID・掲載順位つきクリック
   - 詳細→予約枠: 予約枠の表示 (位置つき・一度だけ)
   - 予約枠→外部: 予約先クリックを、公式サイトクリックと分けて送る
   送信は遷移を止めない: クリックは捕捉のみ (preventDefault しない)、
   送信は navigator.sendBeacon (endpoint 設定時) + dataLayer push +
   CustomEvent の3経路。endpoint 未設定でも dataLayer には積む。
   個人情報は送らない (施設ID・順位・帯・予約先種別のみ)。
   ============================================================ */
(function () {
  var EP = window.__saunaEventsEndpoint || null;
  function send(name, props) {
    var payload = { event: name, page: location.pathname, ts: Date.now() };
    for (var k in props) payload[k] = props[k];
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(payload);
      document.dispatchEvent(new CustomEvent('sauna:event', { detail: payload }));
      if (EP && navigator.sendBeacon) {
        navigator.sendBeacon(EP, new Blob([JSON.stringify(payload)], { type: 'application/json' }));
      }
    } catch (e) { /* 計測失敗で本体を止めない */ }
  }
  function facilityId(href) {
    var m = /hotel\/([a-z0-9-]+)\.html/.exec(href || '');
    return m ? m[1] : null;
  }
  function band() {
    var m = /budget-(under-30000|30000-50000|over-50000)/.exec(location.pathname);
    return m ? m[1] : null;
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var fid = facilityId(href);
    if (fid) {
      var links = Array.prototype.slice.call(document.querySelectorAll('a[href*="hotel/"]'));
      var rank = links.filter(function (x) { return facilityId(x.getAttribute('href')); })
                       .findIndex(function (x) { return facilityId(x.getAttribute('href')) === fid; }) + 1;
      send('facility_click', { facility: fid, rank: rank || null, band: band() });
      return;
    }
    if (/^https?:\/\//.test(href)) {
      var kind = /a8mat|agoda|rakuten|booking\.com|jalan|ikyu/.test(href) ? 'affiliate' : 'official';
      var frame = a.closest('.reserve-list,[data-room-confirm],.cta-slot') ? 'in_reserve_frame' : (a.closest('[data-sbar]') ? 'sticky_bar' : 'other');
      send('external_click', { kind: kind, frame: frame, host: href.split('/')[2] || '' });
    }
  }, { passive: true });
  var frames = document.querySelectorAll('.reserve-list,[data-room-confirm]');
  if (frames.length && 'IntersectionObserver' in window) {
    var seen = new WeakSet();
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && !seen.has(e.target)) {
          seen.add(e.target);
          var idx = Array.prototype.indexOf.call(frames, e.target);
          send('reserve_frame_view', { position: idx === 0 ? 'upper' : 'lower', index: idx });
        }
      });
    }, { threshold: 0.2 });
    frames.forEach(function (el) { io2.observe(el); });
  }
})();

/* 予約固定バーの閉じるボタン。閉じた状態は同じタブの間だけ覚える。 */
(function () {
  var bar = document.querySelector('[data-sbar]');
  if (!bar) return;
  function hide() { bar.hidden = true; document.body.classList.remove('has-sbar'); }
  try { if (window.sessionStorage.getItem('saunaSbarClosed')) hide(); } catch (e) { /* 保存できなくても表示は続ける */ }
  bar.querySelector('.sbar-close').addEventListener('click', function () {
    hide();
    try { window.sessionStorage.setItem('saunaSbarClosed', '1'); } catch (e) { /* 同上 */ }
  });
})();
