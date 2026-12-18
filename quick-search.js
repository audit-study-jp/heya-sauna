/* サウなお宿 quick-search.js — トップ「条件で探す」フォーム (2026-12-07 search-ux)
   人数・地域・都道府県はセレクト、予算は下限〜上限の双方向スライダー。
   条件を変えるたびに「この条件で ○軒」を即時表示し、選んだ条件を
   /search/ へクエリパラメータで引き継ぐ。件数計算のデータは生成器が
   facilities.json 由来で埋め込む (data-qf)。ハードコードした件数は持たない。
   予算の判定セマンティクスは filter.js と同一:
   - 金額を比べられる宿 (p != null) は価格帯で判定する
   - それ以外 (p == null) は、予算指定時に「料金未確認の宿も含める」が
     ON のときだけ数える */
(function () {
  var form = document.getElementById('quick-filter');
  if (!form) return;
  var data = { stops: [], facs: [] };
  try { data = JSON.parse(form.getAttribute('data-qf') || '{}'); } catch (e) {}
  var STOPS = data.stops || [];
  var facs = data.facs || [];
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
  function fmt(n) { return n.toLocaleString('ja-JP'); }
  function minVal() { var i = parseInt(minRange.value, 10); return i <= 0 ? null : STOPS[i - 1]; }
  function maxVal() { var i = parseInt(maxRange.value, 10); return i >= STOPS.length ? null : STOPS[i]; }
  function syncPrefs() {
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
      if (moved === 'min') { maxRange.value = STOPS.indexOf(mn) ; mx = maxVal(); if (mx === null || mx < mn) { maxRange.value = STOPS.length; mx = null; } }
      else { minRange.value = STOPS.indexOf(mx) + 1; mn = minVal(); }
    }
    var priceOn = mn !== null || mx !== null;
    minRange.style.setProperty('--fill', (STOPS.length ? (parseInt(minRange.value, 10) / STOPS.length) * 100 : 0) + '%');
    maxRange.style.setProperty('--fill', (STOPS.length ? (parseInt(maxRange.value, 10) / STOPS.length) * 100 : 100) + '%');
    minRange.setAttribute('aria-valuetext', mn === null ? '下限なし' : fmt(mn) + '円以上');
    maxRange.setAttribute('aria-valuetext', mx === null ? '上限なし' : fmt(mx) + '円まで');
    if (priceOut) priceOut.textContent = (mn === null ? '下限なし' : fmt(mn) + '円') + ' 〜 ' + (mx === null ? '上限なし' : fmt(mx) + '円');
    var people = peopleSel.value, area = areaSel.value, pref = prefSel.value;
    var n = 0;
    facs.forEach(function (f) {
      if (people !== 'all' && !(f.c >= parseInt(people, 10))) return;
      if (area !== 'all' && f.a !== area) return;
      if (pref !== 'all' && f.s !== pref) return;
      if (priceOn) {
        if (f.p === null || f.p <= 0) { if (!unknownBox.checked) return; }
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
    if (priceOn && unknownBox.checked) q.set('unknown', '1');
    if (goEl) goEl.setAttribute('href', 'search/' + (q.toString() ? '?' + q.toString() : ''));
  }
  [peopleSel, areaSel, prefSel, unknownBox].forEach(function (el) {
    el.addEventListener('change', function () { if (el === areaSel) syncPrefs(); update(); });
  });
  minRange.addEventListener('input', function () { update('min'); });
  maxRange.addEventListener('input', function () { update('max'); });
  syncPrefs();
  update();
})();
