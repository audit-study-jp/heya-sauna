/* ============================================================
   サウなお宿 motion.js（Phase 1 統合版）
   - スクロールリビール (.rv)
   - ヒーローパララックス (.hero-media img)
   - ヘッダースクロール影・<details>排他/外クリック/Esc閉じ (#6)
   - モバイルナビドロワー開閉 (#21)
   - 宿詳細写真ギャラリー <dialog> ライトボックス (#41)
   - P3-3 計測イベント・予約固定バー閉じる
   ============================================================ */
(function () {
  var root = document.documentElement;
  root.classList.add('js');

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- ヘッダーの影・ナビ制御 (#6, #21) --- */
  var header = document.querySelector('header.site');
  if (header) {
    var onScrollHeader = function () {
      header.classList.toggle('scrolled', window.scrollY > 8);
    };
    window.addEventListener('scroll', onScrollHeader, { passive: true });
    onScrollHeader();

    var openNavDetails = function () {
      return header.querySelectorAll('nav details[open]');
    };
    var navDetails = header.querySelectorAll('nav details');
    navDetails.forEach(function (d) {
      d.addEventListener('toggle', function () {
        if (d.open) {
          navDetails.forEach(function (other) {
            if (other !== d && other.open) other.removeAttribute('open');
          });
        }
      });
    });

    var toggleBtn = header.querySelector('[data-nav-toggle]');
    var navEl = header.querySelector('nav');
    var setDrawer = function (open) {
      header.classList.toggle('is-nav-open', open);
      document.documentElement.classList.toggle('nav-drawer-open', open);
      if (toggleBtn) {
        toggleBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        toggleBtn.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
      }
    };
    if (toggleBtn && navEl) {
      toggleBtn.addEventListener('click', function (e) {
        e.stopPropagation();
        setDrawer(!header.classList.contains('is-nav-open'));
      });
      navEl.addEventListener('click', function (e) {
        if (e.target && e.target.closest && e.target.closest('a[href]')) {
          setDrawer(false);
        }
      });
      window.addEventListener('resize', function () {
        if (window.innerWidth >= 768 && header.classList.contains('is-nav-open')) {
          setDrawer(false);
        }
      });
    }

    document.addEventListener('click', function (e) {
      openNavDetails().forEach(function (d) {
        if (!d.contains(e.target)) d.removeAttribute('open');
      });
      if (header.classList.contains('is-nav-open') && !header.contains(e.target)) {
        setDrawer(false);
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        openNavDetails().forEach(function (d) { d.removeAttribute('open'); });
        if (header.classList.contains('is-nav-open')) {
          setDrawer(false);
          if (toggleBtn) toggleBtn.focus();
        }
      }
    });
  }

  /* --- 宿詳細ギャラリー ライトボックス (#41) --- */
  var galleries = document.querySelectorAll('[data-photo-gallery]');
  if (galleries.length) {
    galleries.forEach(function (gal) {
      var figs = Array.prototype.slice.call(gal.querySelectorAll('.photo-gallery__item'));
      if (!figs.length) return;
      var dlg = document.createElement('dialog');
      dlg.className = 'photo-lightbox';
      dlg.setAttribute('aria-label', '施設写真の拡大表示');
      dlg.innerHTML =
        '<div class="photo-lightbox__frame">' +
          '<button type="button" class="photo-lightbox__close" aria-label="閉じる">×</button>' +
          '<button type="button" class="photo-lightbox__nav photo-lightbox__prev" aria-label="前の写真">‹</button>' +
          '<figure class="photo-lightbox__figure">' +
            '<img class="photo-lightbox__img" src="" alt="">' +
            '<figcaption class="photo-lightbox__cap"><span class="photo-lightbox__counter"></span><span class="photo-lightbox__scene"></span><span class="photo-lightbox__alt"></span><span class="photo-lightbox__credit"></span></figcaption>' +
          '</figure>' +
          '<button type="button" class="photo-lightbox__nav photo-lightbox__next" aria-label="次の写真">›</button>' +
        '</div>';
      document.body.appendChild(dlg);

      var lbImg = dlg.querySelector('.photo-lightbox__img');
      var lbCounter = dlg.querySelector('.photo-lightbox__counter');
      var lbScene = dlg.querySelector('.photo-lightbox__scene');
      var lbAlt = dlg.querySelector('.photo-lightbox__alt');
      var lbCredit = dlg.querySelector('.photo-lightbox__credit');
      var lbPrev = dlg.querySelector('.photo-lightbox__prev');
      var lbNext = dlg.querySelector('.photo-lightbox__next');
      var lbClose = dlg.querySelector('.photo-lightbox__close');
      var currentIdx = 0;

      var render = function (idx) {
        currentIdx = (idx + figs.length) % figs.length;
        var fig = figs[currentIdx];
        var img = fig.querySelector('img');
        var scene = fig.querySelector('.photo-gallery__scene');
        var credit = fig.querySelector('.photo-gallery__credit');
        if (img) {
          lbImg.src = img.getAttribute('src') || '';
          lbImg.alt = img.getAttribute('alt') || '';
          lbAlt.textContent = img.getAttribute('alt') || '';
        }
        lbCounter.textContent = (currentIdx + 1) + ' / ' + figs.length;
        lbScene.textContent = scene ? scene.textContent.trim() : '';
        lbScene.hidden = !lbScene.textContent;
        lbCredit.textContent = credit ? credit.textContent.trim() : '';
        lbPrev.hidden = figs.length <= 1;
        lbNext.hidden = figs.length <= 1;
      };

      var openAt = function (idx) {
        render(idx);
        if (typeof dlg.showModal === 'function') {
          if (!dlg.open) dlg.showModal();
        } else {
          dlg.setAttribute('open', '');
        }
      };

      figs.forEach(function (fig, idx) {
        var media = fig.querySelector('.photo-gallery__media') || fig;
        media.setAttribute('tabindex', '0');
        media.setAttribute('role', 'button');
        media.setAttribute('aria-label', '写真 ' + (idx + 1) + ' を拡大表示');
        media.addEventListener('click', function () { openAt(idx); });
        media.addEventListener('keydown', function (e) {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            openAt(idx);
          }
        });
      });

      lbPrev.addEventListener('click', function () { render(currentIdx - 1); });
      lbNext.addEventListener('click', function () { render(currentIdx + 1); });
      lbClose.addEventListener('click', function () {
        if (typeof dlg.close === 'function') dlg.close();
        else dlg.removeAttribute('open');
      });
      dlg.addEventListener('click', function (e) {
        if (e.target === dlg) {
          if (typeof dlg.close === 'function') dlg.close();
          else dlg.removeAttribute('open');
        }
      });
      dlg.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowLeft') { e.preventDefault(); render(currentIdx - 1); }
        else if (e.key === 'ArrowRight') { e.preventDefault(); render(currentIdx + 1); }
      });
    });
  }

  var rvEls = document.querySelectorAll('.rv');

  if (reduce) {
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

  /* --- ヒーローのパララックス（トップの .hero-media のみ） --- */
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
   P3-3 計測イベント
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

/* 予約固定バーの閉じるボタン */
(function () {
  var bar = document.querySelector('[data-sbar]');
  if (!bar) return;
  function hide() { bar.hidden = true; document.body.classList.remove('has-sbar'); }
  try { if (window.sessionStorage.getItem('saunaSbarClosed')) hide(); } catch (e) {}
  var btn = bar.querySelector('.sbar-close');
  if (btn) {
    btn.addEventListener('click', function () {
      hide();
      try { window.sessionStorage.setItem('saunaSbarClosed', '1'); } catch (e) {}
    });
  }
})();
