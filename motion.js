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
