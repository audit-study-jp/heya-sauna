/* ============================================================
   サウなお宿 filter.js — その場で絞り込み・並べ替え（ページ遷移なし）
   /* agy-pass-b2-filter-v1 */
   既存機能（人数 / 予算デュアルスライダー / 地域・都道府県連動 / サウナ種別 / URL同期）を
   100%維持したまま、都道府県ページ・検索ページの6軸絞り込み＆並べ替え＆カード/表切替に拡張:
   - 価格帯チップ: [data-filter-pband="all"|"u30"|"mid"|"o50"|"confirmed"]
   - サウナ種別: [data-filter-type="all"|"room"|"villa"|"private"|"other"]
   - 水風呂: [data-filter-water="all"|"yes"|"chiller"]
   - ロウリュ: [data-filter-loyly="all"|"yes"]
   - 外気浴: [data-filter-outdoor="all"|"yes"]
   - 2名同時利用: [data-filter-pair="all"|"yes"]
   - 並べ替え: [data-filter-sort] (default / price / price-asc / price-desc / spec-rich / capacity-asc)
   - 表示切替: [data-view-toggle="cards"|"table"] + [data-compare-tbody] 行連動
   ============================================================ */
(function () {
  var AREA_LABEL = { hokkaido: '北海道', tohoku: '東北地方', kanto: '関東地方', chubu: '中部地方', kansai: '関西地方', chugoku: '中国地方', shikoku: '四国地方', kyushu: '九州地方', okinawa: '沖縄' };
  var PEOPLE_LABEL = { 1: '1人で', 2: '2人で', 3: '3人で', 4: '4人以上' };
  var TYPE_LABEL = { room: '客室内サウナ', villa: '棟・敷地内専用', private: '貸切・プライベート' };
  var PBAND_LABEL = { u30: '1泊3万円未満', mid: '1泊3〜5万円', o50: '1泊5万円以上', confirmed: '料金確認済み' };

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
    var compareTbody = root.querySelector('[data-compare-tbody]');
    var rowMap = {};
    if (compareTbody) {
      Array.prototype.forEach.call(compareTbody.querySelectorAll('[data-compare-row]'), function (tr) {
        rowMap[tr.getAttribute('data-compare-row')] = tr;
      });
    }

    var state = {
      people: 'all', scene: 'all', min: null, max: null,
      area: 'all', pref: 'all', type: 'all',
      pband: 'all', water: 'all', loyly: 'all', outdoor: 'all', pair: 'all',
      unknown: false, showTypeUnknown: false, sort: 'default'
    };
    var sortSel = root.querySelector('[data-filter-sort]');
    var origOrder = items.slice();
    var syncFns = [];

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
        if (lp === 'u30') { if (range) state.max = 29999; else state.pband = 'u30'; }
        else if (lp === 'mid') { if (range) { state.min = 30000; state.max = 49999; } else state.pband = 'mid'; }
        else if (lp === 'o50') { if (range) state.min = 50000; else state.pband = 'o50'; }
      }
      var pb = q.get('pband');
      if (['u30', 'mid', 'o50', 'confirmed'].indexOf(pb) >= 0) state.pband = pb;
      if (q.get('unknown') === '1') state.unknown = true;
      var pref = q.get('pref');
      if (pref && PREF_AREA[pref]) { state.pref = pref; state.area = PREF_AREA[pref]; }
      else if (AREA_LABEL[q.get('area')]) state.area = q.get('area');
      var t = q.get('type');
      if (['room', 'villa', 'private', 'other'].indexOf(t) >= 0) state.type = t;
      var w = q.get('water');
      if (['yes', 'chiller'].indexOf(w) >= 0) state.water = w;
      if (q.get('loyly') === 'yes') state.loyly = 'yes';
      if (q.get('outdoor') === 'yes') state.outdoor = 'yes';
      if (q.get('pair') === 'yes') state.pair = 'yes';
      var srt = q.get('sort');
      if (['price', 'price-asc', 'price-desc', 'spec-rich', 'capacity-asc'].indexOf(srt) >= 0) state.sort = srt;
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
      if (state.pband !== 'all') q.set('pband', state.pband);
      if (state.area !== 'all') q.set('area', state.area);
      if (state.pref !== 'all') q.set('pref', state.pref);
      if (state.type !== 'all') q.set('type', state.type);
      if (state.water !== 'all') q.set('water', state.water);
      if (state.loyly !== 'all') q.set('loyly', state.loyly);
      if (state.outdoor !== 'all') q.set('outdoor', state.outdoor);
      if (state.pair !== 'all') q.set('pair', state.pair);
      if (state.sort !== 'default') q.set('sort', state.sort);
      try { history.replaceState(null, '', q.toString() ? '?' + q.toString() : location.pathname); } catch (e) {}
    }

    items.forEach(function (it) {
      if (it.classList.contains('pref-card-b2')) return;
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
      if (sortSel && sortSel.value !== String(state.sort)) {
        if (state.sort === 'price' && sortSel.querySelector('option[value="price-asc"]') && !sortSel.querySelector('option[value="price"]')) {
          sortSel.value = 'price-asc';
        } else {
          sortSel.value = String(state.sort);
        }
      }
      if (prefSel) {
        Array.prototype.forEach.call(prefSel.options, function (o) {
          var oa = o.getAttribute('data-area');
          var hide = state.area !== 'all' && oa && oa !== state.area;
          o.hidden = hide; o.disabled = hide;
        });
        if (prefSel.value !== String(state.pref)) prefSel.value = String(state.pref);
      }
    }

    function sortItems(list) {
      var mode = state.sort;
      if (mode === 'default') return origOrder;
      return list.slice().sort(function (a, b) {
        if (mode === 'price' || mode === 'price-asc') {
          var pa = a.getAttribute('data-price-min'), pb = b.getAttribute('data-price-min');
          if (pa === null && pb === null) return origOrder.indexOf(a) - origOrder.indexOf(b);
          if (pa === null) return 1;
          if (pb === null) return -1;
          return (parseInt(pa, 10) - parseInt(pb, 10)) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        if (mode === 'price-desc') {
          var pa2 = a.getAttribute('data-price-min'), pb2 = b.getAttribute('data-price-min');
          if (pa2 === null && pb2 === null) return origOrder.indexOf(a) - origOrder.indexOf(b);
          if (pa2 === null) return 1;
          if (pb2 === null) return -1;
          return (parseInt(pb2, 10) - parseInt(pa2, 10)) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        if (mode === 'spec-rich') {
          var sa = parseInt(a.getAttribute('data-spec-score') || '0', 10);
          var sb = parseInt(b.getAttribute('data-spec-score') || '0', 10);
          return (sb - sa) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        if (mode === 'capacity-asc') {
          var ca = parseInt(a.getAttribute('data-capacity') || '999', 10);
          var cb = parseInt(b.getAttribute('data-capacity') || '999', 10);
          return (ca - cb) || (origOrder.indexOf(a) - origOrder.indexOf(b));
        }
        return origOrder.indexOf(a) - origOrder.indexOf(b);
      });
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
        if (ok && state.pband !== 'all') {
          if (state.pband === 'confirmed') {
            if (it.getAttribute('data-price-confirmed') !== '1' && !it.getAttribute('data-price-min')) ok = false;
          } else {
            var hasEligiblePrice = it.getAttribute('data-price-min') !== null;
            if (!hasEligiblePrice || it.getAttribute('data-price-group') !== state.pband) ok = false;
          }
        }
        if (ok && state.water !== 'all') {
          var wAttr = it.getAttribute('data-water') || '';
          if (state.water === 'yes') {
            if (wAttr !== 'yes' && wAttr !== 'chiller') ok = false;
          } else if (wAttr !== state.water) {
            ok = false;
          }
        }
        if (ok && state.loyly !== 'all' && it.getAttribute('data-loyly') !== 'yes') ok = false;
        if (ok && state.outdoor !== 'all' && it.getAttribute('data-outdoor') !== 'yes') ok = false;
        if (ok && state.pair !== 'all' && it.getAttribute('data-pair') !== '1') ok = false;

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
        var slug = it.getAttribute('data-slug');
        if (slug && rowMap[slug]) rowMap[slug].style.display = show ? '' : 'none';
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
            if (state.pband !== 'all') parts.push('価格帯（' + (PBAND_LABEL[state.pband] || '') + '）');
            if (state.people !== 'all') parts.push('人数（' + (PEOPLE_LABEL[state.people] || '') + '）');
            if (state.pref !== 'all') parts.push('都道府県');
            else if (state.area !== 'all') parts.push('地域（' + (AREA_LABEL[state.area] || '') + '）');
            if (state.type !== 'all') parts.push(TYPE_LABEL[state.type] || 'サウナ種別');
            if (state.water !== 'all') parts.push('水風呂あり');
            if (state.loyly !== 'all') parts.push('ロウリュ可');
            if (state.outdoor !== 'all') parts.push('外気浴あり');
            if (state.pair !== 'all') parts.push('サウナ2名同時可');
            hint.textContent = parts.length ? 'いま重なっている条件は ' + parts.join('・') + ' です。条件を1つ外すと候補が戻ります。' : '';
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
          var pb2 = root.querySelector('[data-filter-pref="' + state.pref + '"]');
          if (pb2) prefName = pb2.textContent.replace(/[0-9０-９]+\s*$/, '').trim();
          if (!prefName && prefSel) {
            var po = prefSel.querySelector('option[value="' + state.pref + '"]');
            if (po) prefName = po.textContent.replace(/（\d+軒）\s*$/, '').trim();
          }
          if (prefName) labels.push(prefName);
        }
        if (state.type !== 'all') labels.push(TYPE_LABEL[state.type] || 'サウナ種別');
        if (state.pband !== 'all') labels.push(PBAND_LABEL[state.pband] || '価格帯');
        if (state.water !== 'all') labels.push(state.water === 'chiller' ? 'チラー・水温明記' : '水風呂あり');
        if (state.loyly !== 'all') labels.push('ロウリュ可');
        if (state.outdoor !== 'all') labels.push('外気浴あり');
        if (state.pair !== 'all') labels.push('サウナ2名同時可');
        var head = labels.length ? labels.join('・') + 'の宿 ' : '';
        if (!on) {
          status.textContent = (labels.length ? head + shown + '軒' : '全' + total + '軒') + 'を表示中' + (labels.length ? '（全' + total + '軒中）' : '');
        } else if (state.unknown) {
          status.textContent = head + shown + '軒を表示中：料金確認済み' + nPrice + '軒＋料金未確認' + uShown + '軒（全' + total + '軒）';
        } else {
          status.textContent = head + '料金確認済みの' + nPrice + '軒を表示中。料金未確認の' + u + '軒は非表示です（全' + total + '軒）';
        }
      }
      syncPriceControls();
      if (sortSel || compareTbody) {
        var ordered = sortItems(items);
        var parent = items[0] && items[0].parentNode;
        if (parent) ordered.forEach(function (it) { parent.appendChild(it); });
        if (compareTbody) {
          ordered.forEach(function (it) {
            var s = it.getAttribute('data-slug');
            if (s && rowMap[s]) compareTbody.appendChild(rowMap[s]);
          });
        }
      }
      root.querySelectorAll('[data-sub-for]').forEach(function (row) {
        row.hidden = row.getAttribute('data-sub-for') !== state.area;
      });
    }

    function wire(attr, key, after, allowToggleOff) {
      var btns = Array.prototype.slice.call(root.querySelectorAll('[' + attr + ']'));
      if (!btns.length) return function () {};
      function sync() {
        btns.forEach(function (b) {
          var on2 = b.getAttribute(attr) === state[key];
          b.classList.toggle('is-active', on2);
          b.setAttribute('aria-pressed', on2 ? 'true' : 'false');
        });
      }
      btns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          if (btn.disabled) return;
          var val = btn.getAttribute(attr);
          if (allowToggleOff && val !== 'all' && state[key] === val) state[key] = 'all';
          else state[key] = val;
          if (after) after();
          sync(); apply(); writeQuery(); syncTypeNote();
        });
      });
      sync();
      syncFns.push(sync);
      return sync;
    }
    var typeNote = root.querySelector('#type-unknown-note');
    var typeToggle = root.querySelector('#type-unknown-toggle');
    function syncTypeNote() { if (typeNote) typeNote.hidden = state.type === 'all'; }
    if (typeToggle) typeToggle.addEventListener('click', function () { state.showTypeUnknown = !state.showTypeUnknown; typeToggle.setAttribute('aria-pressed', state.showTypeUnknown ? 'true' : 'false'); apply(); });
    syncTypeNote();

    wire('data-filter-scene', 'scene', null, true);
    wire('data-filter-people', 'people', null, false);
    wire('data-filter-area', 'area', function () { state.pref = 'all'; syncPref(); }, false);
    var syncPref = wire('data-filter-pref', 'pref', null, true);
    wire('data-filter-type', 'type', null, true);
    wire('data-filter-pband', 'pband', null, true);
    wire('data-filter-water', 'water', null, true);
    wire('data-filter-loyly', 'loyly', null, true);
    wire('data-filter-outdoor', 'outdoor', null, true);
    wire('data-filter-pair', 'pair', null, true);

    var viewBtns = Array.prototype.slice.call(root.querySelectorAll('[data-view-toggle]'));
    if (viewBtns.length) {
      viewBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          var mode = btn.getAttribute('data-view-toggle') || 'cards';
          root.setAttribute('data-view-mode', mode);
          viewBtns.forEach(function (b) {
            var active = b.getAttribute('data-view-toggle') === mode;
            b.classList.toggle('is-active', active);
            b.setAttribute('aria-pressed', active ? 'true' : 'false');
          });
        });
      });
    }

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
    if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; apply(); writeQuery(); });
    var clearPriceBtn = root.querySelector('[data-clear-price]');
    if (clearPriceBtn) clearPriceBtn.addEventListener('click', function () { state.min = null; state.max = null; state.pband = 'all'; syncFns.forEach(function (fn) { fn(); }); apply(); writeQuery(); });
    var clearAreaBtn = root.querySelector('[data-clear-area]');
    if (clearAreaBtn) clearAreaBtn.addEventListener('click', function () { state.area = 'all'; state.pref = 'all'; syncFns.forEach(function (fn) { fn(); }); apply(); writeQuery(); });
    var clearPeopleBtn = root.querySelector('[data-clear-people]');
    if (clearPeopleBtn) clearPeopleBtn.addEventListener('click', function () {
      state.people = 'all'; state.scene = 'all'; state.pair = 'all';
      syncFns.forEach(function (fn) { fn(); });
      apply(); writeQuery();
    });
    Array.prototype.forEach.call(root.querySelectorAll('[data-clear-all-filters]'), function (btn) {
      btn.addEventListener('click', function () {
        state.people = 'all'; state.scene = 'all'; state.min = null; state.max = null;
        state.area = 'all'; state.pref = 'all'; state.type = 'all';
        state.pband = 'all'; state.water = 'all'; state.loyly = 'all'; state.outdoor = 'all'; state.pair = 'all';
        state.sort = 'default';
        syncFns.forEach(function (fn) { fn(); });
        apply(); writeQuery(); syncTypeNote();
      });
    });
    if (minTag) minTag.addEventListener('click', function () { state.min = null; apply(); writeQuery(); });
    if (unknownBox) unknownBox.addEventListener('change', function () { state.unknown = unknownBox.checked; apply(); writeQuery(); });
    window.addEventListener('pageshow', function () { apply(); });
    apply();
  }

  document.querySelectorAll('[data-filter-root]').forEach(setup);
})();
