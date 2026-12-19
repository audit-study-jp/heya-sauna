(function () {
  "use strict";

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /* 1. Interactive Finder on /en/ */
  var root = document.getElementById("en-finder");
  if (root) {
    var dataUrl = root.getAttribute("data-src") || "facilities-en.json";
    var elRegion = document.getElementById("enf-region");
    var elPref = document.getElementById("enf-pref");
    var elType = document.getElementById("enf-type");
    var elQuery = document.getElementById("enf-q");
    var elCold = document.getElementById("enf-cold");
    var elLoyly = document.getElementById("enf-loyly");
    var elOpen = document.getElementById("enf-open");
    var elPhotos = document.getElementById("enf-photos");
    var elAgoda = document.getElementById("enf-agoda");
    var elAccess = document.getElementById("enf-access");
    var elSort = document.getElementById("enf-sort");
    var elQuickAgoda = document.getElementById("enf-quick-agoda");
    var elQuickPhotos = document.getElementById("enf-quick-photos");
    var elQuickAccess = document.getElementById("enf-quick-access");
    var elCount = document.getElementById("enf-count");
    var elResults = document.getElementById("enf-results");
    var elMoreWrap = document.getElementById("enf-more-wrap");
    var elMoreBtn = document.getElementById("enf-more-btn");
    var elReset = document.getElementById("enf-reset");

    var allItems = [];
    var filtered = [];
    var shown = 24;

    function specScore(it) {
      var s = 0;
      if (it.water === "chiller") s += 2;
      else if (it.water === "yes") s += 1;
      if (it.loyly === "yes") s += 1;
      if (it.outdoor === "yes") s += 1;
      if (it.price_min) s += 1;
      if (it.access_en) s += 1;
      return s;
    }

    function sortItems(list) {
      var mode = elSort ? elSort.value : "agoda";
      return list.slice().sort(function (a, b) {
        if (mode === "photos") {
          var pa = a.photo_count > 0 ? 1 : 0;
          var pb = b.photo_count > 0 ? 1 : 0;
          if (pb !== pa) return pb - pa;
          var aa = a.agoda_url ? 1 : 0;
          var ab = b.agoda_url ? 1 : 0;
          if (ab !== aa) return ab - aa;
          var sd = specScore(b) - specScore(a);
          if (sd !== 0) return sd;
          return a.name_en.localeCompare(b.name_en);
        }
        if (mode === "price") {
          var pra = a.price_min ? Number(a.price_min) : 999999999;
          var prb = b.price_min ? Number(b.price_min) : 999999999;
          if (pra !== prb) return pra - prb;
          var aa2 = a.agoda_url ? 1 : 0;
          var ab2 = b.agoda_url ? 1 : 0;
          if (ab2 !== aa2) return ab2 - aa2;
          return a.name_en.localeCompare(b.name_en);
        }
        if (mode === "name") {
          return a.name_en.localeCompare(b.name_en);
        }
        /* Default: Direct Agoda booking first, then EN official photos, then verified spec depth */
        var hasA = a.agoda_url ? 1 : 0;
        var hasB = b.agoda_url ? 1 : 0;
        if (hasB !== hasA) return hasB - hasA;
        var phA = a.photo_count > 0 ? 1 : 0;
        var phB = b.photo_count > 0 ? 1 : 0;
        if (phB !== phA) return phB - phA;
        var scDiff = specScore(b) - specScore(a);
        if (scDiff !== 0) return scDiff;
        return a.name_en.localeCompare(b.name_en);
      });
    }

    function syncQuickButtons() {
      if (elQuickAgoda && elAgoda) {
        elQuickAgoda.setAttribute("aria-pressed", elAgoda.checked ? "true" : "false");
        elQuickAgoda.classList.toggle("is-active", elAgoda.checked);
      }
      if (elQuickPhotos && elPhotos) {
        elQuickPhotos.setAttribute("aria-pressed", elPhotos.checked ? "true" : "false");
        elQuickPhotos.classList.toggle("is-active", elPhotos.checked);
      }
      if (elQuickAccess && elAccess) {
        elQuickAccess.setAttribute("aria-pressed", elAccess.checked ? "true" : "false");
        elQuickAccess.classList.toggle("is-active", elAccess.checked);
      }
    }

    function populatePrefs(region) {
      var cur = elPref.value;
      var map = {};
      allItems.forEach(function (it) {
        if (region && region !== "all" && it.region !== region) return;
        map[it.pref_slug] = (map[it.pref_slug] || { name: it.pref_en, count: 0 });
        map[it.pref_slug].count += 1;
      });
      var keys = Object.keys(map).sort(function (a, b) {
        return map[a].name.localeCompare(map[b].name);
      });
      var opts = '<option value="all">All Prefectures</option>';
      keys.forEach(function (k) {
        opts += '<option value="' + esc(k) + '">' + esc(map[k].name) + " (" + map[k].count + ")</option>";
      });
      elPref.innerHTML = opts;
      if (cur && map[cur]) elPref.value = cur;
    }

    function renderCard(it) {
      var chips = [];
      chips.push('<span class="spec-chip">' + esc(it.sauna_badge) + "</span>");
      if (it.water === "chiller") chips.push('<span class="spec-chip">Chiller Cold Plunge</span>');
      else if (it.water === "yes") chips.push('<span class="spec-chip">Cold Plunge</span>');
      if (it.loyly === "yes") chips.push('<span class="spec-chip">Self-Löyly</span>');
      if (it.outdoor === "yes") chips.push('<span class="spec-chip">Open-Air Rest</span>');
      if (it.price_min) chips.push('<span class="spec-chip">From ¥' + Number(it.price_min).toLocaleString("en-US") + " JPY</span>");

      /* Property photos appear on each property's own page only (permission scope / photoScope: page_only) */
      var thumb = "";

      var photoBadge = it.photo_count > 0
        ? '<span class="badge warm">Official Photos (' + it.photo_count + ")</span>"
        : "";
      var agodaBadge = it.agoda_url
        ? '<span class="badge en-agoda-badge">Agoda Direct</span>'
        : "";

      var accessRow = it.access_en
        ? '<p class="en-stay-card__access"><strong>Access:</strong> ' + esc(it.access_en) + "</p>"
        : "";

      var agodaBtn = it.agoda_url
        ? '<a class="en-stay-card__btn" href="' + esc(it.agoda_url) + '" target="_blank" rel="sponsored nofollow noopener">Book on Agoda →</a>'
        : "";

      return (
        '<article class="en-stay-card" data-has-agoda="' + (it.agoda_url ? "1" : "0") + '">' +
        thumb +
        '<div class="en-stay-card__top">' +
        '<span class="badge">' + esc(it.pref_en) + "</span>" +
        agodaBadge +
        photoBadge +
        "</div>" +
        '<h3><a href="hotel/' + esc(it.slug) + '.html">' + esc(it.name_en) + "</a></h3>" +
        '<p class="en-stay-card__jp">' + esc(it.subarea_en) + "</p>" +
        accessRow +
        '<div class="spec-chips">' + chips.join("") + "</div>" +
        '<div class="en-stay-card__actions">' +
        '<a class="en-stay-card__btn secondary" href="hotel/' + esc(it.slug) + '.html">Details</a>' +
        agodaBtn +
        "</div>" +
        "</article>"
      );
    }

    function applyFilter(resetLimit) {
      if (resetLimit) shown = 24;
      syncQuickButtons();
      var r = elRegion.value;
      var p = elPref.value;
      var t = elType.value;
      var q = (elQuery.value || "").trim().toLowerCase();
      var wantCold = elCold.checked;
      var wantLoyly = elLoyly.checked;
      var wantOpen = elOpen.checked;
      var wantPhotos = elPhotos.checked;
      var wantAgoda = elAgoda.checked;
      var wantAccess = elAccess ? elAccess.checked : false;

      var isPrivacyQuery = q === "tattoo" || q === "tattoos" || q === "private" || q === "no shared bath";

      filtered = allItems.filter(function (it) {
        if (r !== "all" && it.region !== r) return false;
        if (p !== "all" && it.pref_slug !== p) return false;
        if (t !== "all" && it.type_group !== t) return false;
        if (wantCold && it.water !== "yes" && it.water !== "chiller") return false;
        if (wantLoyly && it.loyly !== "yes") return false;
        if (wantOpen && it.outdoor !== "yes") return false;
        if (wantPhotos && !(it.photo_count > 0)) return false;
        if (wantAgoda && !it.agoda_url) return false;
        if (wantAccess && !it.access_walk) return false;
        if (q && !isPrivacyQuery) {
          var hay = (
            it.name_en + " " + it.name_ja + " " + it.pref_en + " " +
            it.subarea_en + " " + it.region_en + " " + (it.access_en || "")
          ).toLowerCase();
          if (hay.indexOf(q) === -1) return false;
        }
        return true;
      });

      filtered = sortItems(filtered);

      var agodaMatches = filtered.filter(function (it) { return !!it.agoda_url; }).length;
      if (isPrivacyQuery) {
        elCount.textContent =
          filtered.length + " private-sauna stays (no shared bath needed for the sauna; confirm each property's bathing rules before booking)";
      } else {
        elCount.textContent =
          filtered.length + " of " + allItems.length + " verified stays (" + agodaMatches + " direct on Agoda)";
      }

      if (filtered.length === 0) {
        elResults.innerHTML = '<p class="meta">No stays match all selected filters. Try clearing one filter or switching to All Regions.</p>';
        elMoreWrap.hidden = true;
        return;
      }
      var slice = filtered.slice(0, shown);
      elResults.innerHTML = slice.map(renderCard).join("");
      if (filtered.length > shown) {
        elMoreWrap.hidden = false;
        elMoreBtn.textContent = "Show more (" + (filtered.length - shown) + " remaining)";
      } else {
        elMoreWrap.hidden = true;
      }
    }

    function applyInitialQueryParams() {
      try {
        var params = new URLSearchParams(window.location.search);
        if (params.get("agoda") === "1" && elAgoda) elAgoda.checked = true;
        if (params.get("photos") === "1" && elPhotos) elPhotos.checked = true;
        if (params.get("access") === "walk" && elAccess) elAccess.checked = true;
      } catch (e) {}
    }

    fetch(dataUrl)
      .then(function (res) { return res.json(); })
      .then(function (json) {
        allItems = json.facilities || [];
        populatePrefs("all");
        applyInitialQueryParams();
        applyFilter(true);
      })
      .catch(function () {
        elCount.textContent = "Browse all stays via the region links below.";
      });

    elRegion.addEventListener("change", function () {
      populatePrefs(elRegion.value);
      applyFilter(true);
    });
    [elPref, elType, elCold, elLoyly, elOpen, elPhotos, elAgoda, elAccess, elSort].forEach(function (el) {
      if (el) el.addEventListener("change", function () { applyFilter(true); });
    });
    if (elQuickAgoda && elAgoda) {
      elQuickAgoda.addEventListener("click", function () {
        elAgoda.checked = !elAgoda.checked;
        applyFilter(true);
      });
    }
    if (elQuickPhotos && elPhotos) {
      elQuickPhotos.addEventListener("click", function () {
        elPhotos.checked = !elPhotos.checked;
        applyFilter(true);
      });
    }
    if (elQuickAccess && elAccess) {
      elQuickAccess.addEventListener("click", function () {
        elAccess.checked = !elAccess.checked;
        applyFilter(true);
      });
    }
    elQuery.addEventListener("input", function () { applyFilter(true); });
    elMoreBtn.addEventListener("click", function () {
      shown += 36;
      applyFilter(false);
    });
    elReset.addEventListener("click", function () {
      elRegion.value = "all";
      populatePrefs("all");
      elPref.value = "all";
      elType.value = "all";
      elQuery.value = "";
      elCold.checked = false;
      elLoyly.checked = false;
      elOpen.checked = false;
      elPhotos.checked = false;
      elAgoda.checked = false;
      if (elAccess) elAccess.checked = false;
      if (elSort) elSort.value = "agoda";
      applyFilter(true);
    });

    document.querySelectorAll("[data-jump-agoda]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        if (elAgoda) {
          elAgoda.checked = true;
          applyFilter(true);
        }
      });
    });
  }

  /* 2. Lightweight Agoda-first filter toolbar on Area & Guide pages */
  document.querySelectorAll("[data-en-list-toolbar]").forEach(function (bar) {
    var gridSel = bar.getAttribute("data-target") || "#en-stay-grid";
    var grid = document.querySelector(gridSel);
    if (!grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".en-stay-card"));
    var btnAll = bar.querySelector('[data-filter="all"]');
    var btnAgoda = bar.querySelector('[data-filter="agoda"]');
    var status = bar.querySelector("[data-list-status]");

    function setFilter(mode) {
      var visible = 0;
      cards.forEach(function (c) {
        var hasAgoda = c.getAttribute("data-has-agoda") === "1";
        var show = mode === "all" || hasAgoda;
        c.hidden = !show;
        if (show) visible += 1;
      });
      if (btnAll) {
        btnAll.classList.toggle("is-active", mode === "all");
        btnAll.setAttribute("aria-pressed", mode === "all" ? "true" : "false");
      }
      if (btnAgoda) {
        btnAgoda.classList.toggle("is-active", mode === "agoda");
        btnAgoda.setAttribute("aria-pressed", mode === "agoda" ? "true" : "false");
      }
      if (status) {
        status.textContent = "Showing " + visible + " of " + cards.length + " stays";
      }
    }

    if (btnAll) btnAll.addEventListener("click", function () { setFilter("all"); });
    if (btnAgoda) btnAgoda.addEventListener("click", function () { setFilter("agoda"); });
  });
})();
