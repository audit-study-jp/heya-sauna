/* ============================================================
   サウなお宿 共通表示順ルール（単一管理モジュール）
   他サイト（かぞくお宿 等）へそのまま転用可能な純粋関数定義。

   既定の並び順（4段階ルール）:
     Tier 1: 公式写真あり (hasPhoto) かつ 予約アフィリンクあり (hasAff)
     Tier 2: 公式写真あり (hasPhoto) のみ
     Tier 3: 予約アフィリンクあり (hasAff) のみ
     Tier 4: その他
   同段内は「設備スコア降順 → 公式写真枚数降順 → 元の順序」で並べる。
   ============================================================ */
(function (global) {
  function toBool(v) {
    if (typeof v === 'boolean') return v;
    if (typeof v === 'number') return v > 0;
    if (typeof v === 'string') {
      var s = v.trim().toLowerCase();
      return s === '1' || s === 'true' || s === 'yes' || parseInt(s, 10) > 0;
    }
    return false;
  }

  function toInt(v, fallback) {
    var n = parseInt(v, 10);
    return isFinite(n) ? n : (fallback || 0);
  }

  function readFeature(item) {
    if (!item) return { hasPhoto: false, photoCount: 0, hasAff: false, specScore: 0 };
    if (typeof item.getAttribute === 'function') {
      var photoCount = toInt(item.getAttribute('data-official-photos'), 0);
      var hasPhoto = photoCount > 0 || toBool(item.getAttribute('data-has-photo'));
      var hasAff = toBool(item.getAttribute('data-has-aff'));
      var specScore = toInt(item.getAttribute('data-spec-score'), 0);
      return { hasPhoto: hasPhoto, photoCount: photoCount, hasAff: hasAff, specScore: specScore };
    }
    var pc = toInt(item.photoCount != null ? item.photoCount : item.pc, 0);
    var hp = item.hasPhoto != null ? toBool(item.hasPhoto) : pc > 0;
    var ha = toBool(item.hasAff != null ? item.hasAff : item.aff);
    var ss = toInt(item.specScore != null ? item.specScore : item.ss, 0);
    return { hasPhoto: hp, photoCount: pc, hasAff: ha, specScore: ss };
  }

  function getTier(item) {
    var f = readFeature(item);
    if (f.hasPhoto && f.hasAff) return 1;
    if (f.hasPhoto) return 2;
    if (f.hasAff) return 3;
    return 4;
  }

  function compareDefault(a, b, origOrder) {
    var fa = readFeature(a);
    var fb = readFeature(b);
    var ta = (fa.hasPhoto && fa.hasAff) ? 1 : (fa.hasPhoto ? 2 : (fa.hasAff ? 3 : 4));
    var tb = (fb.hasPhoto && fb.hasAff) ? 1 : (fb.hasPhoto ? 2 : (fb.hasAff ? 3 : 4));
    if (ta !== tb) return ta - tb;
    if (fb.specScore !== fa.specScore) return fb.specScore - fa.specScore;
    if (fb.photoCount !== fa.photoCount) return fb.photoCount - fa.photoCount;
    if (origOrder && typeof origOrder.indexOf === 'function') {
      return origOrder.indexOf(a) - origOrder.indexOf(b);
    }
    return 0;
  }

  function canShowListPhoto(item) {
    if (!item) return false;
    if (typeof item.getAttribute === 'function') {
      return (item.getAttribute('data-photo-scope') || '') !== 'page_only';
    }
    if (item.photoScope === 'page_only' || item.photo_scope === 'page_only') return false;
    return !!item.img;
  }

  global.SAUNA_HOTEL_RANKING = {
    version: '1.0.0',
    tiers: [
      { tier: 1, key: 'photo_and_aff', label: '公式写真あり・予約リンクあり' },
      { tier: 2, key: 'photo_only', label: '公式写真あり' },
      { tier: 3, key: 'aff_only', label: '予約リンクあり' },
      { tier: 4, key: 'other', label: 'その他' }
    ],
    getTier: getTier,
    readFeature: readFeature,
    compareDefault: compareDefault,
    canShowListPhoto: canShowListPhoto
  };
})(typeof window !== 'undefined' ? window : globalThis);
