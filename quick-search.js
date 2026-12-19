/* サウなお宿 quick-search.js — トップ「条件で探す」フォーム (Phase 2)
   window.SAUNA_HOTELS_META または data-qf から全440宿データを読み込み、
   人数・地域・都道府県・予算スライダーで該当件数を即時計算して /search/ へ引き継ぐ。 */
(function () {
  var form = document.getElementById('quick-filter');
  if (!form) return;
  var STOPS = [15000, 20000, 25000, 30000, 40000, 50000, 60000, 80000, 100000, 150000];
  var facs = [];
  if (Array.isArray(window.SAUNA_HOTELS_META) && window.SAUNA_HOTELS_META.length) {
    facs = window.SAUNA_HOTELS_META.map(function (h) {
      return { c: h.cap || 0, a: h.a || '', s: h.pf || '', p: h.pm || null };
    });
  } else {
    try {
      var data = JSON.parse(form.getAttribute('data-qf') || '{}');
      if (Array.isArray(data.stops) && data.stops.length) STOPS = data.stops;
      if (Array.isArray(data.facs)) facs = data.facs;
    } catch (e) {}
  }
  var peopleSel = document.getElementById('qf-people');
  var areaSel = document.getElementById('qf-area');
  var prefSel = document.getElementById('qf-pref');
  var minRange = document.getElementById('qf-price-min');
  var maxRange = document.getElementById('qf-price-max');
  var priceOut = document.getElementById('qf-price-out');
  var unknownBox = document.getElementById('qf-unknown');
  var countEl = document.getElementById('qf-count');
  var zeroEl = document.getElementById('qf-zero');
  var goEl = document.getElementById('qf-go');
  if (!peopleSel || !areaSel || !minRange || !maxRange) return;
  function fmt(n) { return n.toLocaleString('ja-JP'); }
  function minVal() { var i = parseInt(minRange.value, 10); return i <= 0 ? null : STOPS[i - 1]; }
  function maxVal() { var i = parseInt(maxRange.value, 10); return i >= STOPS.length ? null : STOPS[i]; }
  function syncPrefs() {
    if (!prefSel) return;
    var area = areaSel.value;
    Array.prototype.forEach.call(prefSel.options, function (o) {
      var oa = o.getAttribute('data-area');
      var hide = area !== 'all' && oa && oa !== area;
      o.hidden = hide; o.disabled = hide;
    });
    var cur = prefSel.options[prefSel.selectedIndex];
    if (cur && cur.disabled) prefSel.value = 'all';
  }
  function update(moved) {
    var mn = minVal(), mx = maxVal();
    if (mn !== null && mx !== null && mn > mx) {
      if (moved === 'min') { maxRange.value = STOPS.indexOf(mn); mx = maxVal(); if (mx === null || mx < mn) { maxRange.value = STOPS.length; mx = null; } }
      else { minRange.value = STOPS.indexOf(mx) + 1; mn = minVal(); }
    }
    var priceOn = mn !== null || mx !== null;
    minRange.style.setProperty('--fill', (STOPS.length ? (parseInt(minRange.value, 10) / STOPS.length) * 100 : 0) + '%');
    maxRange.style.setProperty('--fill', (STOPS.length ? (parseInt(maxRange.value, 10) / STOPS.length) * 100 : 100) + '%');
    minRange.setAttribute('aria-valuetext', mn === null ? '下限なし' : fmt(mn) + '円以上');
    maxRange.setAttribute('aria-valuetext', mx === null ? '上限なし' : fmt(mx) + '円まで');
    if (priceOut) priceOut.textContent = (mn === null ? '下限なし' : fmt(mn) + '円') + ' 〜 ' + (mx === null ? '上限なし' : fmt(mx) + '円');
    var people = peopleSel.value, area = areaSel.value, pref = prefSel ? prefSel.value : 'all';
    var n = 0;
    facs.forEach(function (f) {
      if (people !== 'all' && !(f.c >= parseInt(people, 10))) return;
      if (area !== 'all' && f.a !== area) return;
      if (pref !== 'all' && f.s !== pref) return;
      if (priceOn) {
        if (f.p === null || f.p <= 0) { if (!unknownBox || !unknownBox.checked) return; }
        else if ((mn !== null && f.p < mn) || (mx !== null && f.p > mx)) return;
      }
      n++;
    });
    if (countEl) countEl.textContent = n;
    if (zeroEl) zeroEl.hidden = n !== 0;
    var q = new URLSearchParams();
    if (people !== 'all') q.set('people', people);
    if (area !== 'all') q.set('area', area);
    if (pref !== 'all') q.set('pref', pref);
    if (mn !== null) q.set('minprice', mn);
    if (mx !== null) q.set('maxprice', mx);
    if (priceOn && unknownBox && unknownBox.checked) q.set('unknown', '1');
    if (goEl) goEl.setAttribute('href', 'search/' + (q.toString() ? '?' + q.toString() : ''));
  }
  [peopleSel, areaSel, prefSel, unknownBox].forEach(function (el) {
    if (!el) return;
    el.addEventListener('change', function () { if (el === areaSel) syncPrefs(); update(); });
  });
  minRange.addEventListener('input', function () { update('min'); });
  maxRange.addEventListener('input', function () { update('max'); });
  syncPrefs();
  update();
})();
