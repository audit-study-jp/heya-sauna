(function () {
  "use strict";
  var root = document.getElementById("en-finder");
  if (!root) return;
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
  var elCount = document.getElementById("enf-count");
  var elResults = document.getElementById("enf-results");
  var elMoreWrap = document.getElementById("enf-more-wrap");
  var elMoreBtn = document.getElementById("enf-more-btn");
  var elReset = document.getElementById("enf-reset");

  var allItems = [];
  var filtered = [];
  var shown = 24;

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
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
    if (it.price_min) chips.push('<span class="spec-chip">From ¥' + Number(it.price_min).toLocaleString("en-US") + "</span>");

    var thumb = it.thumb
      ? '<div class="en-stay-card__thumb"><a href="hotel/' + esc(it.slug) + '.html"><img src="../' + esc(it.thumb) + '" alt="' + esc(it.name_en) + '" loading="lazy"></a></div>'
      : "";

    var photoBadge = it.photo_count > 0
      ? '<span class="badge warm">Official Photos (' + it.photo_count + ")</span>"
      : "";

    var agodaBtn = it.agoda_url
      ? '<a class="en-stay-card__btn" href="' + esc(it.agoda_url) + '" target="_blank" rel="sponsored noopener">Agoda →</a>'
      : "";

    return (
      '<article class="en-stay-card">' +
      thumb +
      '<div class="en-stay-card__top">' +
      '<span class="badge">' + esc(it.pref_en) + "</span>" +
      photoBadge +
      "</div>" +
      '<h3><a href="hotel/' + esc(it.slug) + '.html">' + esc(it.name_en) + "</a></h3>" +
      '<p class="en-stay-card__jp">' + esc(it.subarea_en) + "</p>" +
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
    var r = elRegion.value;
    var p = elPref.value;
    var t = elType.value;
    var q = (elQuery.value || "").trim().toLowerCase();
    var wantCold = elCold.checked;
    var wantLoyly = elLoyly.checked;
    var wantOpen = elOpen.checked;
    var wantPhotos = elPhotos.checked;
    var wantAgoda = elAgoda.checked;

    filtered = allItems.filter(function (it) {
      if (r !== "all" && it.region !== r) return false;
      if (p !== "all" && it.pref_slug !== p) return false;
      if (t !== "all" && it.type_group !== t) return false;
      if (wantCold && it.water !== "yes" && it.water !== "chiller") return false;
      if (wantLoyly && it.loyly !== "yes") return false;
      if (wantOpen && it.outdoor !== "yes") return false;
      if (wantPhotos && !(it.photo_count > 0)) return false;
      if (wantAgoda && !it.agoda_url) return false;
      if (q) {
        var hay = (it.name_en + " " + it.name_ja + " " + it.pref_en + " " + it.subarea_en + " " + it.region_en).toLowerCase();
        if (hay.indexOf(q) === -1) return false;
      }
      return true;
    });

    elCount.textContent = filtered.length + " of " + allItems.length + " verified stays";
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

  fetch(dataUrl)
    .then(function (res) { return res.json(); })
    .then(function (json) {
      allItems = json.facilities || [];
      populatePrefs("all");
      applyFilter(true);
    })
    .catch(function () {
      elCount.textContent = "Browse all 266 stays via the region links below.";
    });

  elRegion.addEventListener("change", function () {
    populatePrefs(elRegion.value);
    applyFilter(true);
  });
  [elPref, elType, elCold, elLoyly, elOpen, elPhotos, elAgoda].forEach(function (el) {
    el.addEventListener("change", function () { applyFilter(true); });
  });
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
    applyFilter(true);
  });
})();
