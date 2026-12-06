/* ============================================================
   サウなお宿 filter.js — その場で絞り込み（ページ遷移なし）
   - 対象: [data-filter-root] の中の [data-fac-item] 要素
   - 軸1 シーン: [data-filter-scene="all"|"couple"] … アイテムの data-couple="1" で判定
   - 軸2 予算:   [data-filter-price="all"|"u30"|"mid"|"o50"] … アイテムの data-price-group で判定
     (u30 = 〜30,000円 / mid = 30,000円〜50,000円 / o50 = 50,000円〜。金額は公式確認済みの目安のみ)
   - 軸3 地域:   [data-filter-area="all"|<area slug>] … アイテムの data-area で判定
     (地域チップの無いページ (都道府県ページ等) では軸3は常に全件扱い)
   - 料金未確認 (data-price-group="none") の扱い (Fable構造レビュー実施フェーズ 2026-12-06):
     予算を選ぶと未確認の宿は初期では非表示だが、件数をステータスに明示し、
     「料金未確認の宿も表示する」トグル (初期OFF) でいつでも戻せる。黙って消さない。
     トグルと「料金未確認」バッジはこのスクリプトが動的に付ける (静的HTMLは変更しない)。
   - 件数は [data-filter-status] に表示。0件時は [data-filter-empty] を出す。
   - JS が無くても全件表示のまま（絞り込みはプログレッシブ・エンハンスメント）。
   ============================================================ */
(function () {
  var PRICE_LABEL = { u30: '1泊 〜30,000円', mid: '1泊 30,000円〜50,000円', o50: '1泊 50,000円〜' };
  var AREA_LABEL = { hokkaido: '北海道', tohoku: '東北', kanto: '関東', chubu: '中部', kansai: '関西', chugoku: '中国', shikoku: '四国', kyushu: '九州', okinawa: '沖縄' };

  function setup(root) {
    var items = Array.prototype.slice.call(root.querySelectorAll('[data-fac-item]'));
    if (!items.length) return;
    var status = root.querySelector('[data-filter-status]');
    var empty = root.querySelector('[data-filter-empty]');
    var state = { scene: 'all', price: 'all', area: 'all', showUnknown: false };

    // 料金未確認バッジを未確認アイテムへ付ける (予算選択中のみ CSS で表示される)
    items.forEach(function (it) {
      if (it.getAttribute('data-price-group') === 'none' && !it.querySelector('.badge-price-unknown')) {
        var b = document.createElement('span');
        b.className = 'badge-price-unknown';
        b.setAttribute('title', '公式情報で料金を確認できていません。選んだ予算に合うかは未確認です。');
        b.textContent = '料金未確認';
        it.appendChild(b);
      }
    });

    // 「料金未確認の宿も表示する」トグルをステータスの直後に差し込む
    var toggleWrap = document.createElement('label');
    toggleWrap.className = 'price-unknown-toggle';
    toggleWrap.hidden = true;
    toggleWrap.innerHTML = '<input type="checkbox" data-filter-unknown> 料金未確認の宿も表示する（<span data-unknown-count>0</span>軒）' +
      '<span class="price-unknown-note">料金未確認の宿は、選んだ予算に合うか分かりません。</span>';
    var toggleBox = toggleWrap.querySelector('[data-filter-unknown]');
    var unknownCount = toggleWrap.querySelector('[data-unknown-count]');
    if (status && status.parentNode) {
      status.parentNode.insertBefore(toggleWrap, status.nextSibling);
    } else {
      root.appendChild(toggleWrap);
    }
    toggleBox.addEventListener('change', function () {
      state.showUnknown = toggleBox.checked;
      apply();
    });

    function apply() {
      var n = 0; // 料金確認済みで表示される件数 (予算未選択時は表示件数そのもの)
      var u = 0; // 予算以外の条件に合う料金未確認の件数
      var shown = 0;
      var priceOn = state.price !== 'all';
      items.forEach(function (it) {
        var okScene = state.scene === 'all' || it.getAttribute('data-couple') === '1';
        var okArea = state.area === 'all' || it.getAttribute('data-area') === state.area;
        var okOther = okScene && okArea;
        var g = it.getAttribute('data-price-group');
        var show;
        if (!priceOn) {
          show = okOther;
          if (show) n++;
        } else if (g === state.price) {
          show = okOther;
          if (show) n++;
        } else if (g === 'none') {
          if (okOther) u++;
          show = okOther && state.showUnknown;
        } else {
          show = false;
        }
        it.style.display = show ? '' : 'none';
        if (show) shown++;
      });
      root.classList.toggle('is-budget-filtered', priceOn);
      toggleWrap.hidden = !priceOn;
      unknownCount.textContent = u;
      if (empty) empty.hidden = shown !== 0;
      if (status) {
        var total = items.length;
        if (!priceOn) {
          if (state.scene === 'all' && state.area === 'all') {
            status.textContent = '全' + total + '軒を表示中';
          } else {
            var labels = [];
            if (state.scene === 'couple') labels.push('カップル・夫婦向け');
            if (state.area !== 'all') labels.push(AREA_LABEL[state.area] || '');
            status.textContent = labels.join('・') + 'の宿 ' + shown + '軒を表示中（全' + total + '軒）';
          }
        } else {
          var pre = [];
          if (state.scene === 'couple') pre.push('カップル・夫婦向け');
          if (state.area !== 'all') pre.push(AREA_LABEL[state.area] || '');
          var prefix = pre.length ? pre.join('・') + '：' : '';
          if (state.showUnknown) {
            status.textContent = prefix + shown + '軒を表示中：料金確認済み' + n + '軒＋料金未確認' + u + '軒（全' + total + '軒）';
          } else if (n === 0) {
            status.textContent = prefix + 'この予算で料金を確認できた宿はありません。料金未確認の' + u + '軒は非表示です（全' + total + '軒）';
          } else {
            status.textContent = prefix + '料金確認済みの' + n + '軒を表示中。料金未確認の' + u + '軒は非表示です（全' + total + '軒）';
          }
        }
      }
    }

    function wire(attr, key) {
      var btns = Array.prototype.slice.call(root.querySelectorAll('[' + attr + ']'));
      btns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          state[key] = btn.getAttribute(attr);
          btns.forEach(function (b) {
            var on = b === btn;
            b.classList.toggle('is-active', on);
            b.setAttribute('aria-pressed', on ? 'true' : 'false');
          });
          apply();
        });
      });
    }
    wire('data-filter-scene', 'scene');
    wire('data-filter-price', 'price');
    wire('data-filter-area', 'area');
    apply();
  }

  document.querySelectorAll('[data-filter-root]').forEach(setup);
})();
