/* ============================================================
   サウなお宿 filter.js — その場で絞り込み（ページ遷移なし）
   改修 (2026-12-06, Fable設計): 人数軸 / 予算スライダー / 地域→都道府県の二段
   - 人数: [data-filter-people="all"|1|2|3|4] … アイテムの data-capacity (公式確認済みの
     定員最大値。couple確認済みは最低2として格納済み) が指定人数以上で表示。
     data-capacity の無い宿 (定員未確認) は人数指定時に表示しない。
   - 予算: [data-filter-price-range] 停止点スライダー (data-price-stops, 右端=上限なし)。
     アイテムの data-price-min (公式確認済みの1泊最安目安) が上限以下で表示。
     料金未確認は「料金未確認の宿も含める」チェックで制御 (上限なしの間は常に含める)。
   - 地域: [data-filter-area] で地方、地方選択時に [data-sub-for] の都道府県行を展開し
     [data-filter-pref] (アイテムの data-pref) でさらに絞る。地方を変えると県は解除。
   - サウナ種別: [data-filter-type] (従来どおり)
   - 旧URL互換: who=couple→人数2 / price=u30→上限29,999円 / mid→30,000円以上+上限49,999円 /
     o50→50,000円以上 (下限はチップ状タグで解除可)。新URL: people/maxprice/minprice/pref/unknown。
   - 都道府県ページ等の旧 [data-filter-scene] (カップル) チップがあるページでも従来どおり動く。
   - 件数は [data-filter-status] に表示。0件時は [data-filter-empty] を出す。
   - JS が無くても全件表示のまま（プログレッシブ・エンハンスメント）。
   ============================================================ */
(function () {
  var AREA_LABEL = { hokkaido: '北海道地方', tohoku: '東北地方', kanto: '関東地方', chubu: '中部地方', kansai: '関西地方', chugoku: '中国地方', shikoku: '四国地方', kyushu: '九州地方', okinawa: '沖縄' };
  var PEOPLE_LABEL = { 1: '1人で', 2: '2人で', 3: '3人で', 4: '4人以上' };

  function setup(root) {
    var items = Array.prototype.slice.call(root.querySelectorAll('[data-fac-item]'));
    if (!items.length) return;
    var status = root.querySelector('[data-filter-status]');
    var empty = root.querySelector('[data-filter-empty]');
    var STOPS = [];
    try { STOPS = JSON.parse(root.getAttribute('data-price-stops') || '[]'); } catch (e) {}
    var PREF_AREA = {};
    try { PREF_AREA = JSON.parse(root.getAttribute('data-pref-area') || '{}'); } catch (e) {}
    var range = root.querySelector('[data-filter-price-range]');
    var minRange = root.querySelector('[data-filter-price-min-range]');
    var peopleSel = root.querySelector('[data-filter-people-select]');
    var areaSel = root.querySelector('[data-filter-area-select]');
    var prefSel = root.querySelector('[data-filter-pref-select]');
    var output = root.querySelector('[data-price-output]');
    var minTag = root.querySelector('[data-price-min-tag]');
    var unknownBox = root.querySelector('[data-filter-unknown-price]');
    var unknownCount = root.querySelector('[data-unknown-price-count]');

    var state = { people: 'all', scene: 'all', min: null, max: null, area: 'all', pref: 'all', type: 'all', unknown: false, showTypeUnknown: false, sort: 'default' };
    var sortSel = root.querySelector('[data-filter-sort]');
    var origOrder = items.slice();

    function intOrNull(v) { var n = parseInt(v, 10); return (isFinite(n) && n > 0) ? n : null; }
    (function readURL() {
      var q = new URLSearchParams(location.search);
      var p = intOrNull(q.get('people'));
      if (p && p <= 4) state.people = String(p);
      else if (q.get('who') === 'couple') state.people = '2';
      if (q.get('maxprice') !== null || q.get('minprice') !== null) {
        state.max = intOrNull(q.get('maxprice'));
        state.min = intOrNull(q.get('minprice'));
      } else {
        var lp = q.get('price');
        if (lp === 'u30') state.max = 29999;
        else if (lp === 'mid') { state.min = 30000; state.max = 49999; }
        else if (lp === 'o50') state.min = 50000;
      }
      if (q.get('unknown') === '1') state.unknown = true;
      var pref = q.get('pref');
      if (pref && PREF_AREA[pref]) { state.pref = pref; state.area = PREF_AREA[pref]; }
      else if (AREA_LABEL[q.get('area')]) state.area = q.get('area');
      var t = q.get('type');
      if (['room', 'villa', 'private', 'other'].indexOf(t) >= 0) state.type = t;
      if (q.get('who') === 'couple' && !range && root.querySelector('[data-filter-scene]')) state.scene = 'couple';
    })();

    function priceOn() { return state.min !== null || state.max !== null; }
    function writeQuery() {
      var q = new URLSearchParams();
      if (state.people !== 'all') q.set('people', state.people);
      if (state.scene !== 'all') q.set('who', 'couple');
      if (state.max !== null) q.set('maxprice', state.max);
      if (state.min !== null) q.set('minprice', state.min);
      if (priceOn() && state.unknown) q.set('unknown', '1');
      if (state.area !== 'all') q.set('area', state.area);
      if (state.pref !== 'all') q.set('pref', state.pref);
      if (state.type !== 'all') q.set('type', state.type);
      try { history.replaceState(null, '', q.toString() ? '?' + q.toString() : location.pathname); } catch (e) {}
    }

    items.forEach(function (it) {
      if (!it.getAttribute('data-price-min') && !it.querySelector('.badge-price-unknown')) {
        var b = document.createElement('span');
        b.className = 'badge-price-unknown';
        b.setAttribute('title', '公式情報で料金を確認できていません。選んだ予算に合うかは未確認です。');
        b.textContent = '料金未確認';
        it.appendChild(b);
      }
    });

    function stopIndexFor(max) {
      if (max === null) return STOPS.length;
      for (var i = 0; i < STOPS.length; i++) if (STOPS[i] >= max) return i;
      return STOPS.length;
    }
    function minIndexFor(min) {
      if (min === null) return 0;
      for (var i = 0; i < STOPS.length; i++) if (STOPS[i] >= min) return i + 1;
      return STOPS.length;
    }
    function fmt(n) { return n.toLocaleString('ja-JP'); }
    function syncPriceControls() {
      if (range) {
        var idx = stopIndexFor(state.max);
        range.value = idx;
        range.setAttribute('aria-valuetext', state.max === null ? '上限なし' : fmt(state.max) + '円まで');
        range.style.setProperty('--fill', (STOPS.length ? (idx / STOPS.length) * 100 : 100) + '%');
      }
      if (minRange) {
        var midx = minIndexFor(state.min);
        minRange.value = midx;
        minRange.setAttribute('aria-valuetext', state.min === null ? '下限なし' : fmt(state.min) + '円以上');
        minRange.style.setProperty('--fill', (STOPS.length ? (midx / STOPS.length) * 100 : 0) + '%');
      }
      if (output) output.textContent = (state.min === null ? '下限なし' : fmt(state.min) + '円') + ' 〜 ' + (state.max === null ? '上限なし' : fmt(state.max) + '円');
      if (minTag) {
        minTag.hidden = state.min === null;
        if (state.min !== null) minTag.textContent = fmt(state.min) + '円以上 ×';
      }
      if (unknownBox) {
        unknownBox.disabled = !priceOn();
        unknownBox.checked = !priceOn() || state.unknown;
      }
    }
    function syncSelects() {
      if (peopleSel && peopleSel.value !== String(state.people)) peopleSel.value = String(state.people);
      if (areaSel && areaSel.value !== String(state.area)) areaSel.value = String(state.area);
      if (prefSel) {
        Array.prototype.forEach.call(prefSel.options, function (o) {
          var oa = o.getAttribute('data-area');
          var hide = state.area !== 'all' && oa && oa !== state.area;
          o.hidden = hide; o.disabled = hide;
        });
        if (prefSel.value !== String(state.pref)) prefSel.value = String(state.pref);
      }
    }

    function apply() {
      var shown = 0, nPrice = 0, u = 0, uShown = 0;
      var on = priceOn();
      items.forEach(function (it) {
        var ok = true;
        if (state.scene !== 'all' && it.getAttribute('data-couple') !== '1') ok = false;
        if (ok && state.people !== 'all') {
          var cap = parseInt(it.getAttribute('data-capacity') || '0', 10);
          if (!(cap >= parseInt(state.people, 10))) ok = false;
        }
        if (ok && state.area !== 'all' && it.getAttribute('data-area') !== state.area) ok = false;
        if (ok && state.pref !== 'all' && it.getAttribute('data-pref') !== state.pref) ok = false;
        if (ok && state.type !== 'all') {
          var stAttr = it.getAttribute('data-sauna-type') || '';
          if (!(stAttr.split(' ').indexOf(state.type) >= 0 || (state.showTypeUnknown && stAttr.split(' ').indexOf('unknown') >= 0))) ok = false;
        }
        var show;
        if (!ok) show = false;
        else if (!on) { show = true; nPrice++; }
        else {
          var pm = it.getAttribute('data-price-min');
          if (pm === null) { u++; show = state.unknown; if (show) uShown++; }
          else {
            var v = parseInt(pm, 10);
            show = (state.max === null || v <= state.max) && (state.min === null || v >= state.min);
            if (show) nPrice++;
          }
        }
        it.style.display = show ? '' : 'none';
        if (show) shown++;
      });
      root.classList.toggle('is-budget-filtered', on);
      if (unknownCount) unknownCount.textContent = u;
      if (empty) {
        empty.hidden = shown !== 0;
        if (shown === 0) {
          var hint = empty.querySelector('[data-filter-empty-hint]');
          if (hint) {
            var parts = [];
            if (on) parts.push('予算（' + (state.min === null ? '下限なし' : fmt(state.min) + '円') + ' 〜 ' + (state.max === null ? '上限なし' : fmt(state.max) + '円') + '）');
            if (state.people !== 'all') parts.push('人数（' + (PEOPLE_LABEL[state.people] || '') + '）');
            if (state.pref !== 'all') parts.push('都道府県');
            else if (state.area !== 'all') parts.push('地域（' + (AREA_LABEL[state.area] || '') + '）');
            if (state.type !== 'all') parts.push('サウナの種類');
            hint.textContent = parts.length ? 'いま重なっている条件は ' + parts.join('・') + ' です。まず1つだけ外すと候補が戻ります。' : '';
          }
        }
      }
      syncSelects();
      if (status) {
        var total = items.length;
        var labels = [];
        if (state.scene === 'couple') labels.push('カップル・夫婦向け');
        if (state.people !== 'all') labels.push(PEOPLE_LABEL[state.people] || '');
        if (state.area !== 'all') labels.push(AREA_LABEL[state.area] || '');
        if (state.pref !== 'all') {
          var prefName = '';
          var pb = root.querySelector('[data-filter-pref="' + state.pref + '"]');
          if (pb) prefName = pb.textContent.replace(/[0-9０-９]+\s*$/, '').trim();
          if (!prefName && prefSel) {
            var po = prefSel.querySelector('option[value="' + state.pref + '"]');
            if (po) prefName = po.textContent.replace(/（\d+軒）\s*$/, '').trim();
          }
          if (prefName) labels.push(prefName);
        }
        if (state.type !== 'all') labels.push('サウナ種別');
        var head = labels.length ? labels.join('・') + 'の宿 ' : '';
        if (!on) {
          status.textContent = (labels.length ? head + shown + '軒' : '全' + total + '軒') + 'を表示中' + (labels.length ? '（全' + total + '軒）' : '');
        } else if (state.unknown) {
          status.textContent = head + shown + '軒を表示中：料金確認済み' + nPrice + '軒＋料金未確認' + uShown + '軒（全' + total + '軒）';
        } else {
          status.textContent = head + '料金確認済みの' + nPrice + '軒を表示中。料金未確認の' + u + '軒は非表示です（全' + total + '軒）';
        }
      }
      syncPriceControls();
      if (sortSel) {
        var ordered = state.sort === 'price' ? items.slice().sort(function (a, b) {
          var pa = a.getAttribute('data-price-min'), pb = b.getAttribute('data-price-min');
          if (pa === null && pb === null) return origOrder.indexOf(a) - origOrder.indexOf(b);
          if (pa === null) return 1;
          if (pb === null) return -1;
          return (parseInt(pa, 10) - parseInt(pb, 10)) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }) : origOrder;
        var parent = items[0] && items[0].parentNode;
        if (parent) ordered.forEach(function (it) { parent.appendChild(it); });
      }
      root.querySelectorAll('[data-sub-for]').forEach(function (row) {
        row.hidden = row.getAttribute('data-sub-for') !== state.area;
      });
    }

    function wire(attr, key, after) {
      var btns = Array.prototype.slice.call(root.querySelectorAll('[' + attr + ']'));
      function sync() { btns.forEach(function (b) { var on2 = b.getAttribute(attr) === state[key]; b.classList.toggle('is-active', on2); b.setAttribute('aria-pressed', on2 ? 'true' : 'false'); }); }
      btns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          state[key] = btn.getAttribute(attr);
          if (after) after();
          sync(); apply(); writeQuery(); syncTypeNote();
        });
      });
      sync();
      return sync;
    }
    var typeNote = root.querySelector('#type-unknown-note');
    var typeToggle = root.querySelector('#type-unknown-toggle');
    function syncTypeNote() { if (typeNote) typeNote.hidden = state.type === 'all'; }
    if (typeToggle) typeToggle.addEventListener('click', function () { state.showTypeUnknown = !state.showTypeUnknown; typeToggle.setAttribute('aria-pressed', state.showTypeUnknown ? 'true' : 'false'); apply(); });
    syncTypeNote();

    wire('data-filter-scene', 'scene');
    wire('data-filter-people', 'people');
    wire('data-filter-area', 'area', function () { state.pref = 'all'; syncPref(); });
    var syncPref = wire('data-filter-pref', 'pref');
    wire('data-filter-type', 'type');

    if (range) {
      range.addEventListener('input', function () {
        var idx = parseInt(range.value, 10);
        state.max = idx >= STOPS.length ? null : STOPS[idx];
        if (state.max !== null && state.min !== null && state.min > state.max) state.min = state.max;
        apply();
      });
      range.addEventListener('change', function () { writeQuery(); });
    }
    if (minRange) {
      minRange.addEventListener('input', function () {
        var idx = parseInt(minRange.value, 10);
        state.min = idx <= 0 ? null : STOPS[idx - 1];
        if (state.min !== null && state.max !== null && state.min > state.max) state.max = state.min;
        apply();
      });
      minRange.addEventListener('change', function () { writeQuery(); });
    }
    if (peopleSel) peopleSel.addEventListener('change', function () { state.people = peopleSel.value; apply(); writeQuery(); });
    if (areaSel) areaSel.addEventListener('change', function () { state.area = areaSel.value; state.pref = 'all'; apply(); writeQuery(); });
    if (prefSel) prefSel.addEventListener('change', function () {
      state.pref = prefSel.value;
      if (state.pref !== 'all') {
        var po = prefSel.querySelector('option[value="' + state.pref + '"]');
        if (po && po.getAttribute('data-area')) state.area = po.getAttribute('data-area');
      }
      apply(); writeQuery();
    });
    if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; apply(); });
    var clearPriceBtn = root.querySelector('[data-clear-price]');
    if (clearPriceBtn) clearPriceBtn.addEventListener('click', function () { state.min = null; state.max = null; apply(); writeQuery(); });
    var clearAreaBtn = root.querySelector('[data-clear-area]');
    if (clearAreaBtn) clearAreaBtn.addEventListener('click', function () { state.area = 'all'; state.pref = 'all'; apply(); writeQuery(); });
    var clearPeopleBtn = root.querySelector('[data-clear-people]');
    if (clearPeopleBtn) clearPeopleBtn.addEventListener('click', function () {
      state.people = 'all'; state.scene = 'all';
      root.querySelectorAll('[data-filter-people]').forEach(function (b) { var on2 = b.getAttribute('data-filter-people') === 'all'; b.classList.toggle('is-active', on2); b.setAttribute('aria-pressed', on2 ? 'true' : 'false'); });
      apply(); writeQuery();
    });
    if (minTag) minTag.addEventListener('click', function () { state.min = null; apply(); writeQuery(); });
    if (unknownBox) unknownBox.addEventListener('change', function () { state.unknown = unknownBox.checked; apply(); writeQuery(); });
    window.addEventListener('pageshow', function () { apply(); });
    apply();
  }

  document.querySelectorAll('[data-filter-root]').forEach(setup);
})();
