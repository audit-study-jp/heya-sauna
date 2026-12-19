/* ============================================================
   サウなお宿 filter.js（Phase 1 強化版）
   - 6軸絞り込み・価格帯・デュアルスライダー・地域/都道府県連動・URL同期
   - #33: 30軒ずつ表示（さらに30軒ボタン、絞り込み・並び替えは全件対象）
   - #34: スマホ用絞り込みボトムシート開閉・適用中条件チップ・該当件数常時表示
   - #35: キーワード検索（宿名・都道府県・エリア名、全角半角/ひらカタ正規化）
   - #37: 既定並び順「確認できた設備が多い順 (spec-rich)」対応
   ============================================================ */
(function () {
  var AREA_LABEL = { hokkaido: '北海道', tohoku: '東北地方', kanto: '関東地方', chubu: '中部地方', kansai: '関西地方', chugoku: '中国地方', shikoku: '四国地方', kyushu: '九州地方', okinawa: '沖縄' };
  var PEOPLE_LABEL = { 1: '1人で', 2: '2人で', 3: '3人で', 4: '4人以上' };
  var TYPE_LABEL = { room: '客室内サウナ', villa: '棟・敷地内専用', private: '貸切・プライベート' };
  var PBAND_LABEL = { u30: '1泊3万円未満', mid: '1泊3〜5万円', o50: '1泊5万円以上', confirmed: '料金確認済み' };

  function normalizeText(str) {
    if (!str) return '';
    var s = String(str).normalize('NFKC').toLowerCase();
    // カタカナをひらがなへ正規化
    s = s.replace(/[\u30a1-\u30f6]/g, function (ch) {
      return String.fromCharCode(ch.charCodeAt(0) - 0x60);
    });
    return s.replace(/\s+/g, ' ').trim();
  }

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
    var kwInput = root.querySelector('[data-filter-keyword]');
    var output = root.querySelector('[data-price-output]');
    var minTag = root.querySelector('[data-price-min-tag]');
    var unknownBox = root.querySelector('[data-filter-unknown-price]');
    var unknownCount = root.querySelector('[data-unknown-price-count]');
    var compareTbody = root.querySelector('[data-compare-tbody]');
    var activeChipsEl = root.querySelector('[data-active-chips]');
    var countPills = Array.prototype.slice.call(root.querySelectorAll('[data-filter-count-pill]'));
    var rowMap = {};
    if (compareTbody) {
      Array.prototype.forEach.call(compareTbody.querySelectorAll('[data-compare-row]'), function (tr) {
        rowMap[tr.getAttribute('data-compare-row')] = tr;
      });
    }

    var pageSize = parseInt(root.getAttribute('data-page-size') || '0', 10);
    if (!pageSize && items.length > 60) pageSize = 30;
    var displayLimit = pageSize > 0 ? pageSize : items.length;

    // 検索用正規化インデックスを事前構築
    items.forEach(function (it) {
      var nameEl = it.querySelector('.fac-name');
      var metaEl = it.querySelector('.fac-meta');
      var areaCode = it.getAttribute('data-area') || '';
      var prefCode = it.getAttribute('data-pref') || '';
      var areaName = AREA_LABEL[areaCode] || '';
      var hay = [
        nameEl ? nameEl.textContent : '',
        metaEl ? metaEl.textContent : '',
        areaName,
        areaCode,
        prefCode,
        it.getAttribute('data-slug') || ''
      ].join(' ');
      it._searchNorm = normalizeText(hay);
    });

    var sortSel = root.querySelector('[data-filter-sort]');
    var defaultSort = root.getAttribute('data-default-sort') || 'default';

    var state = {
      q: '',
      people: 'all', scene: 'all', min: null, max: null,
      area: 'all', pref: 'all', type: 'all',
      pband: 'all', water: 'all', loyly: 'all', outdoor: 'all', pair: 'all',
      unknown: false, showTypeUnknown: false, sort: defaultSort
    };
    var origOrder = items.slice();
    var syncFns = [];

    function intOrNull(v) { var n = parseInt(v, 10); return (isFinite(n) && n > 0) ? n : null; }
    (function readURL() {
      var q = new URLSearchParams(location.search);
      var kw = q.get('q');
      if (kw) state.q = kw.trim();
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
      if (['default', 'price', 'price-asc', 'price-desc', 'spec-rich', 'newest', 'capacity-asc'].indexOf(srt) >= 0) state.sort = srt;
      if (q.get('who') === 'couple' && !range && root.querySelector('[data-filter-scene]')) state.scene = 'couple';
    })();

    if (kwInput && state.q) kwInput.value = state.q;

    function priceOn() { return state.min !== null || state.max !== null; }
    function writeQuery() {
      var q = new URLSearchParams();
      if (state.q) q.set('q', state.q);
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
      if (state.sort !== defaultSort) q.set('sort', state.sort);
      try { history.replaceState(null, '', q.toString() ? '?' + q.toString() : location.pathname); } catch (e) {}
    }

    items.forEach(function (it) {
      if (it.classList.contains('pref-card-b2') || it.closest('.fac-list--cards')) return;
      if (!it.getAttribute('data-price-min') && !it.querySelector('.badge-price-unknown')) {
        var b = document.createElement('span');
        b.className = 'badge-price-unknown';
        b.setAttribute('title', '公式情報で料金を確認できていません。選んだ予算に合うかは未確認です。');
        b.textContent = '料金未確認';
        it.appendChild(b);
      }
    });

    // ページネーションUI (#33)
    var pagerWrap = root.querySelector('[data-pager-wrap]');
    var loadMoreBtn = root.querySelector('[data-load-more]');
    if (pageSize > 0 && !pagerWrap) {
      var listEl = items[0].parentNode;
      pagerWrap = document.createElement('div');
      pagerWrap.className = 'search-pager';
      pagerWrap.setAttribute('data-pager-wrap', '');
      loadMoreBtn = document.createElement('button');
      loadMoreBtn.type = 'button';
      loadMoreBtn.className = 'btn ghost search-load-more';
      loadMoreBtn.setAttribute('data-load-more', '');
      pagerWrap.appendChild(loadMoreBtn);
      if (listEl && listEl.parentNode) {
        listEl.parentNode.insertBefore(pagerWrap, listEl.nextSibling);
      }
    }
    if (loadMoreBtn) {
      loadMoreBtn.addEventListener('click', function () {
        displayLimit += pageSize;
        apply(false);
      });
    }

    // モバイルボトムシート制御 (#34)
    var sheetOpenBtns = Array.prototype.slice.call(root.querySelectorAll('[data-filter-sheet-open]'));
    var sheetCloseBtns = Array.prototype.slice.call(root.querySelectorAll('[data-filter-sheet-close]'));
    var sheetBackdrop = root.querySelector('[data-filter-sheet-backdrop]');
    var setSheet = function (open) {
      root.classList.toggle('is-sheet-open', open);
      document.documentElement.classList.toggle('filter-sheet-open', open);
      sheetOpenBtns.forEach(function (b) { b.setAttribute('aria-expanded', open ? 'true' : 'false'); });
    };
    sheetOpenBtns.forEach(function (b) {
      b.addEventListener('click', function () { setSheet(!root.classList.contains('is-sheet-open')); });
    });
    sheetCloseBtns.forEach(function (b) {
      b.addEventListener('click', function () { setSheet(false); });
    });
    if (sheetBackdrop) {
      sheetBackdrop.addEventListener('click', function () { setSheet(false); });
    }
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && root.classList.contains('is-sheet-open')) setSheet(false);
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
      if (kwInput && kwInput.value !== state.q) kwInput.value = state.q;
      if (peopleSel && peopleSel.value !== String(state.people)) peopleSel.value = String(state.people);
      if (areaSel && areaSel.value !== String(state.area)) areaSel.value = String(state.area);
      if (sortSel && sortSel.value !== String(state.sort)) {
        if (state.sort === 'price' && sortSel.querySelector('option[value="price-asc"]') && !sortSel.querySelector('option[value="price"]')) {
          sortSel.value = 'price-asc';
        } else if (sortSel.querySelector('option[value="' + state.sort + '"]')) {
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

    function compareByRankingRule(a, b) {
      if (window.SAUNA_HOTEL_RANKING && typeof window.SAUNA_HOTEL_RANKING.compareDefault === 'function') {
        return window.SAUNA_HOTEL_RANKING.compareDefault(a, b, origOrder);
      }
      var pha = parseInt(a.getAttribute('data-official-photos') || '0', 10);
      var phb = parseInt(b.getAttribute('data-official-photos') || '0', 10);
      var haa = a.getAttribute('data-has-aff') === '1';
      var hab = b.getAttribute('data-has-aff') === '1';
      var ta = (pha > 0 && haa) ? 1 : (pha > 0 ? 2 : (haa ? 3 : 4));
      var tb = (phb > 0 && hab) ? 1 : (phb > 0 ? 2 : (hab ? 3 : 4));
      if (ta !== tb) return ta - tb;
      var sa = parseInt(a.getAttribute('data-spec-score') || '0', 10);
      var sb = parseInt(b.getAttribute('data-spec-score') || '0', 10);
      if (sb !== sa) return sb - sa;
      if (phb !== pha) return phb - pha;
      return origOrder.indexOf(a) - origOrder.indexOf(b);
    }

    function sortItems(list) {
      var mode = state.sort;
      if (mode === 'default') return list.slice().sort(compareByRankingRule);
      if (mode === 'newest') return origOrder.slice().reverse();
      return list.slice().sort(function (a, b) {
        if (mode === 'price' || mode === 'price-asc') {
          var pa = a.getAttribute('data-price-min'), pb = b.getAttribute('data-price-min');
          if (pa === null && pb === null) return compareByRankingRule(a, b);
          if (pa === null) return 1;
          if (pb === null) return -1;
          return (parseInt(pa, 10) - parseInt(pb, 10)) || compareByRankingRule(a, b);
        }
        if (mode === 'price-desc') {
          var pa2 = a.getAttribute('data-price-min'), pb2 = b.getAttribute('data-price-min');
          if (pa2 === null && pb2 === null) return compareByRankingRule(a, b);
          if (pa2 === null) return 1;
          if (pb2 === null) return -1;
          return (parseInt(pb2, 10) - parseInt(pa2, 10)) || compareByRankingRule(a, b);
        }
        if (mode === 'spec-rich') {
          var sa = parseInt(a.getAttribute('data-spec-score') || '0', 10);
          var sb = parseInt(b.getAttribute('data-spec-score') || '0', 10);
          if (sb !== sa) return sb - sa;
          var pha = parseInt(a.getAttribute('data-official-photos') || '0', 10);
          var phb = parseInt(b.getAttribute('data-official-photos') || '0', 10);
          if (phb !== pha) return phb - pha;
          return origOrder.indexOf(a) - origOrder.indexOf(b);
        }
        if (mode === 'capacity-asc') {
          var ca = parseInt(a.getAttribute('data-capacity') || '999', 10);
          var cb = parseInt(b.getAttribute('data-capacity') || '999', 10);
          return (ca - cb) || compareByRankingRule(a, b);
        }
        return compareByRankingRule(a, b);
      });
    }

    function getPrefLabel() {
      if (state.pref === 'all') return '';
      var pb2 = root.querySelector('[data-filter-pref="' + state.pref + '"]');
      if (pb2) return pb2.textContent.replace(/[0-9０-９]+\s*$/, '').trim();
      if (prefSel) {
        var po = prefSel.querySelector('option[value="' + state.pref + '"]');
        if (po) return po.textContent.replace(/（\d+軒）\s*$/, '').trim();
      }
      return state.pref;
    }

    function renderActiveChips() {
      if (!activeChipsEl) return;
      var chips = [];
      if (state.q) chips.push({ label: 'キーワード: ' + state.q, clear: function () { state.q = ''; } });
      if (state.type !== 'all') chips.push({ label: TYPE_LABEL[state.type] || state.type, clear: function () { state.type = 'all'; } });
      if (state.water !== 'all') chips.push({ label: state.water === 'chiller' ? 'チラー・水温明記' : '水風呂あり', clear: function () { state.water = 'all'; } });
      if (state.loyly !== 'all') chips.push({ label: 'ロウリュ可', clear: function () { state.loyly = 'all'; } });
      if (state.outdoor !== 'all') chips.push({ label: '外気浴あり', clear: function () { state.outdoor = 'all'; } });
      if (state.pair !== 'all') chips.push({ label: 'サウナ2名同時可', clear: function () { state.pair = 'all'; } });
      if (state.pref !== 'all') chips.push({ label: getPrefLabel(), clear: function () { state.pref = 'all'; } });
      else if (state.area !== 'all') chips.push({ label: AREA_LABEL[state.area] || state.area, clear: function () { state.area = 'all'; } });
      if (state.people !== 'all') chips.push({ label: PEOPLE_LABEL[state.people] || (state.people + '人'), clear: function () { state.people = 'all'; } });
      if (state.pband !== 'all') chips.push({ label: PBAND_LABEL[state.pband] || state.pband, clear: function () { state.pband = 'all'; } });
      if (priceOn()) chips.push({ label: (state.min === null ? '下限なし' : fmt(state.min) + '円') + '〜' + (state.max === null ? '上限なし' : fmt(state.max) + '円'), clear: function () { state.min = null; state.max = null; } });

      activeChipsEl.innerHTML = '';
      activeChipsEl.hidden = chips.length === 0;
      chips.forEach(function (ch) {
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'active-filter-chip';
        btn.textContent = ch.label + ' ×';
        btn.addEventListener('click', function () {
          ch.clear();
          syncFns.forEach(function (fn) { fn(); });
          apply(true);
          writeQuery();
          syncTypeNote();
        });
        activeChipsEl.appendChild(btn);
      });
    }

    function apply(resetLimit) {
      if (resetLimit !== false && pageSize > 0) displayLimit = pageSize;

      // 先に並び替えてからフィルタリング＆ページネーション適用
      var ordered = (sortSel || compareTbody) ? sortItems(items) : items;
      var parent = items[0] && items[0].parentNode;
      if (parent && (sortSel || compareTbody)) {
        ordered.forEach(function (it) { parent.appendChild(it); });
        if (compareTbody) {
          ordered.forEach(function (it) {
            var s = it.getAttribute('data-slug');
            if (s && rowMap[s]) compareTbody.appendChild(rowMap[s]);
          });
        }
      }

      var kwTokens = state.q ? normalizeText(state.q).split(' ').filter(Boolean) : [];
      var matched = 0, visibleCount = 0, nPrice = 0, u = 0, uShown = 0;
      var on = priceOn();

      ordered.forEach(function (it) {
        var ok = true;
        if (kwTokens.length) {
          for (var ki = 0; ki < kwTokens.length; ki++) {
            if (it._searchNorm.indexOf(kwTokens[ki]) < 0) { ok = false; break; }
          }
        }
        if (ok && state.scene !== 'all' && it.getAttribute('data-couple') !== '1') ok = false;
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

        var pass;
        if (!ok) pass = false;
        else if (!on) { pass = true; nPrice++; }
        else {
          var pm = it.getAttribute('data-price-min');
          if (pm === null) { u++; pass = state.unknown; if (pass) uShown++; }
          else {
            var v = parseInt(pm, 10);
            pass = (state.max === null || v <= state.max) && (state.min === null || v >= state.min);
            if (pass) nPrice++;
          }
        }

        if (pass) matched++;
        var showNow = pass && (pageSize <= 0 || matched <= displayLimit);
        it.style.display = showNow ? '' : 'none';
        if (showNow) visibleCount++;
        var slug = it.getAttribute('data-slug');
        if (slug && rowMap[slug]) rowMap[slug].style.display = showNow ? '' : 'none';
      });

      root.classList.toggle('is-budget-filtered', on);
      if (unknownCount) unknownCount.textContent = u;
      countPills.forEach(function (el) { el.textContent = matched + '軒'; });

      if (pagerWrap && loadMoreBtn) {
        var remaining = matched - visibleCount;
        pagerWrap.hidden = remaining <= 0;
        if (remaining > 0) {
          var nextStep = Math.min(pageSize, remaining);
          loadMoreBtn.textContent = 'さらに' + nextStep + '軒を表示（残り' + remaining + '軒／該当' + matched + '軒）';
        }
      }

      if (empty) {
        empty.hidden = matched !== 0;
        if (matched === 0) {
          var hint = empty.querySelector('[data-filter-empty-hint]');
          if (hint) {
            var parts = [];
            if (state.q) parts.push('キーワード（' + state.q + '）');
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
      renderActiveChips();
      if (status) {
        var total = items.length;
        var labels = [];
        if (state.q) labels.push('「' + state.q + '」');
        if (state.scene === 'couple') labels.push('カップル・夫婦向け');
        if (state.people !== 'all') labels.push(PEOPLE_LABEL[state.people] || '');
        if (state.area !== 'all') labels.push(AREA_LABEL[state.area] || '');
        if (state.pref !== 'all') {
          var prefName = getPrefLabel();
          if (prefName) labels.push(prefName);
        }
        if (state.type !== 'all') labels.push(TYPE_LABEL[state.type] || 'サウナ種別');
        if (state.pband !== 'all') labels.push(PBAND_LABEL[state.pband] || '価格帯');
        if (state.water !== 'all') labels.push(state.water === 'chiller' ? 'チラー・水温明記' : '水風呂あり');
        if (state.loyly !== 'all') labels.push('ロウリュ可');
        if (state.outdoor !== 'all') labels.push('外気浴あり');
        if (state.pair !== 'all') labels.push('サウナ2名同時可');
        var head = labels.length ? labels.join('・') + 'の宿 ' : '';
        var pageSuffix = (pageSize > 0 && visibleCount < matched) ? '（' + visibleCount + '軒を表示中）' : '';
        if (!on) {
          status.textContent = (labels.length ? head + matched + '軒' : '全' + total + '軒') + (pageSuffix || 'を表示中') + (labels.length ? '（全' + total + '軒中）' : '');
        } else if (state.unknown) {
          status.textContent = head + matched + '軒該当' + pageSuffix + '：料金確認済み' + nPrice + '軒＋料金未確認' + uShown + '軒（全' + total + '軒）';
        } else {
          status.textContent = head + '料金確認済みの' + nPrice + '軒該当' + pageSuffix + '。料金未確認の' + u + '軒は非表示です（全' + total + '軒）';
        }
      }
      syncPriceControls();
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
          sync(); apply(true); writeQuery(); syncTypeNote();
        });
      });
      sync();
      syncFns.push(sync);
      return sync;
    }
    var typeNote = root.querySelector('#type-unknown-note');
    var typeToggle = root.querySelector('#type-unknown-toggle');
    function syncTypeNote() { if (typeNote) typeNote.hidden = state.type === 'all'; }
    if (typeToggle) typeToggle.addEventListener('click', function () { state.showTypeUnknown = !state.showTypeUnknown; typeToggle.setAttribute('aria-pressed', state.showTypeUnknown ? 'true' : 'false'); apply(true); });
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

    if (kwInput) {
      var kwTimer = null;
      kwInput.addEventListener('input', function () {
        clearTimeout(kwTimer);
        kwTimer = setTimeout(function () {
          state.q = kwInput.value.trim();
          apply(true);
          writeQuery();
        }, 120);
      });
    }

    if (range) {
      range.addEventListener('input', function () {
        var idx = parseInt(range.value, 10);
        state.max = idx >= STOPS.length ? null : STOPS[idx];
        if (state.max !== null && state.min !== null && state.min > state.max) state.min = state.max;
        apply(true);
      });
      range.addEventListener('change', function () { writeQuery(); });
    }
    if (minRange) {
      minRange.addEventListener('input', function () {
        var idx = parseInt(minRange.value, 10);
        state.min = idx <= 0 ? null : STOPS[idx - 1];
        if (state.min !== null && state.max !== null && state.min > state.max) state.max = state.min;
        apply(true);
      });
      minRange.addEventListener('change', function () { writeQuery(); });
    }
    if (peopleSel) peopleSel.addEventListener('change', function () { state.people = peopleSel.value; apply(true); writeQuery(); });
    if (areaSel) areaSel.addEventListener('change', function () { state.area = areaSel.value; state.pref = 'all'; apply(true); writeQuery(); });
    if (prefSel) prefSel.addEventListener('change', function () {
      state.pref = prefSel.value;
      if (state.pref !== 'all') {
        var po = prefSel.querySelector('option[value="' + state.pref + '"]');
        if (po && po.getAttribute('data-area')) state.area = po.getAttribute('data-area');
      }
      apply(true); writeQuery();
    });
    if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; apply(true); writeQuery(); });
    var clearPriceBtn = root.querySelector('[data-clear-price]');
    if (clearPriceBtn) clearPriceBtn.addEventListener('click', function () { state.min = null; state.max = null; state.pband = 'all'; syncFns.forEach(function (fn) { fn(); }); apply(true); writeQuery(); });
    var clearAreaBtn = root.querySelector('[data-clear-area]');
    if (clearAreaBtn) clearAreaBtn.addEventListener('click', function () { state.area = 'all'; state.pref = 'all'; syncFns.forEach(function (fn) { fn(); }); apply(true); writeQuery(); });
    var clearPeopleBtn = root.querySelector('[data-clear-people]');
    if (clearPeopleBtn) clearPeopleBtn.addEventListener('click', function () {
      state.people = 'all'; state.scene = 'all'; state.pair = 'all';
      syncFns.forEach(function (fn) { fn(); });
      apply(true); writeQuery();
    });
    Array.prototype.forEach.call(root.querySelectorAll('[data-clear-all-filters]'), function (btn) {
      btn.addEventListener('click', function () {
        state.q = '';
        state.people = 'all'; state.scene = 'all'; state.min = null; state.max = null;
        state.area = 'all'; state.pref = 'all'; state.type = 'all';
        state.pband = 'all'; state.water = 'all'; state.loyly = 'all'; state.outdoor = 'all'; state.pair = 'all';
        state.sort = defaultSort;
        syncFns.forEach(function (fn) { fn(); });
        apply(true); writeQuery(); syncTypeNote();
      });
    });
    if (minTag) minTag.addEventListener('click', function () { state.min = null; apply(true); writeQuery(); });
    if (unknownBox) unknownBox.addEventListener('change', function () { state.unknown = unknownBox.checked; apply(true); writeQuery(); });
    window.addEventListener('pageshow', function () { apply(false); });
    apply(true);
  }

  document.querySelectorAll('[data-filter-root]').forEach(setup);
})();
