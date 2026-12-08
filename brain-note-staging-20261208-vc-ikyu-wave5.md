# サウなお宿 一休リンク組み込み 第5波（2026-12-08）

- 対象18軒（5万円超特集の未処理14軒＋ホテル系4軒）を一休.comサイト内検索で実在確認: 掲載あり11軒／掲載なし7軒。
- 設置11軒: erusa-rusutsu(00052648)、crystal-villa-shirahama(00050738)、coral-resort-atsuhama(00052079)、crystal-villa-shirarahama(00051709)、iluvio-motobu(00052215)、villa-mon-temps-awaji(00050369)、the-panali-miyako(00051649)、lake-villa-chitose(00052240)、base-layer-kobe(00082817)、classe-hotel-otaru(00030415)、club-jozankei(00001391)。いずれもAgodaのみ→reserve-list化、a8mat不変、validate不一致0件。
- 掲載なし確定7軒: boxy-awaji、villa-virgin-valley-awaji、glammare-awaji、grandome-oshino、awana-awaji、villa-makino、armeria-rozeo。
- push commit 63cf34e9cede3aa4ba94c3ababccda0e7f11e9ee（12ファイル）。ライブ確認で Erusa Rusutsu・翠山亭倶楽部定山渓の一休リンク表示を実確認。
- 進捗: 設置52軒／掲載なし27軒／残186軒（全265軒）。5万円超特集掲載軒は全軒処理済み。
- 後継: 第6波 runonce ジョブ sauna-ikyu-embed-wave6-20261208 を起票。
- 教訓: browser.open のテキスト取得はキャッシュで旧表示になることがある。公開確認の正はライブブラウザ確認とする（第5波で実証）。
