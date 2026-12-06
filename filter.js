/* ============================================================
   サウなお宿 filter.js — その場で絞り込み（ページ遷移なし）
   - 対象: [data-filter-root] の中の [data-fac-item] 要素
   - 軸1 シーン: [data-filter-scene="all"|"couple"] … アイテムの data-couple="1" で判定
   - 軸2 予算:   [data-filter-price="all"|"u30"|"mid"|"o50"] … アイテムの data-price-group で判定
     (u30 = 〜30,000円 / mid = 30,000〜50,000円 / o50 = 50,000円〜。料金未確認は "none" で、
      予算を指定すると非表示になる。金額は公式確認済みの目安のみが対象)
   - 軸3 地域:   [data-filter-area="all"|<area slug>] … アイテムの data-area で判定
     (エリア区分はサイトの9エリア: hokkaido/tohoku/kanto/chubu/kansai/chugoku/shikoku/kyushu/okinawa。
      地域チップの無いページ (都道府県ページ等) では軸3は常に全件扱いで既存の挙動を変えない)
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
    var state = { scene: 'all', price: 'all', area: 'all' };

    function apply() {
      var n = 0;
      items.forEach(function (it) {
        var okScene = state.scene === 'all' || it.getAttribute('data-couple') === '1';
        var okPrice = state.price === 'all' || it.getAttribute('data-price-group') === state.price;
        var okArea = state.area === 'all' || it.getAttribute('data-area') === state.area;
        var ok = okScene && okPrice && okArea;
        it.style.display = ok ? '' : 'none';
        if (ok) n++;
      });
      if (empty) empty.hidden = n !== 0;
      if (status) {
        if (state.scene === 'all' && state.price === 'all' && state.area === 'all') {
          status.textContent = '全' + items.length + '軒を表示中';
        } else {
          var labels = [];
          if (state.scene === 'couple') labels.push('カップル・夫婦向け');
          if (state.price !== 'all') labels.push(PRICE_LABEL[state.price] || '');
          if (state.area !== 'all') labels.push(AREA_LABEL[state.area] || '');
          status.textContent = labels.join('・') + 'の宿 ' + n + '軒を表示中（全' + items.length + '軒）';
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
