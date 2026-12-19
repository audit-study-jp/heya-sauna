/* #18 厳選した宿（共通4段階ルールによる自動選出・単一管理）
   表示順ルール: 1) 公式写真あり＆予約リンクあり 2) 公式写真あり 3) 予約リンクあり 4) その他。
   同段内は確認できた設備数（spec_score）降順・写真枚数降順。
   オーナー差し替え時はこの配列を更新し、scripts/build_aff_and_ranking.py で再生成してください。 */
window.SAUNA_FEATURED_HOTELS = [
  "asobiyuku-villa-rurikei",
  "beach-terrace-boso",
  "ton-saku",
  "grandome-oshino",
  "villa-makino",
  "betsuniwa-shizuku-tateyama",
  "kasumi-hanazumi",
  "aiken-villa-itoshima",
  "hitaru-ishibashitei"
];
