#!/usr/bin/env python3
"""Insert Ikyu.com (ValueCommerce MyLink) into reserve lists.
- Pages with .reserve-list: append Ikyu <li> at end of each list.
- Pages with only .cta-slot (Agoda-only): convert slots to reserve-list
  (Agoda href taken from page, a8mat unchanged) + Ikyu as 2nd link.
Idempotent: skips pages already containing the VC referral URL.
"""
import re, pathlib
root = pathlib.Path(__file__).parent
PIXEL = '<img src="https://ad.jp.ap.valuecommerce.com/servlet/gifbanner?sid=3791743&pid=892769613" height="1" width="0" alt="">'
LINKS = {
    "hokkaido-hotel": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000786%2F",
    "kitakobushi-shiretoko": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001005%2F",
    "otanisanso": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000731%2F",
    "hotel-hisoca-ikebukuro": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003465%2F",
    "hotel-great-morning": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00050713%2F",
    "good-nature-kyoto": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002671%2F",
    "hotel-ao-kanazawa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003294%2F",
    "ishinoya-atami": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002844%2F",
    "mifuneyama-rakuen": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031090%2F",
    "nasu-bettei-kai": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001830%2F",
    "hakuunsou-yugawara": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002058%2F",
    "atami-fuga": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031031%2F",
    "minamikan-matsue": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001329%2F",
    "suigan-honkan": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003083%2F",
    "housen-ruri": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000813%2F",
    "ureshino88": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003062%2F",
    "new-akan-hotel": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00030778%2F",
    "arima-nebi": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003498%2F",
    "kahou-tsukioka": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000751%2F",
    "koyo-kaminoyama": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000807%2F",
    "sengokuhara-cocon": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003125%2F",
    "mark-grand-hotel": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003330%2F",
    "moana-coast": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000320%2F",
    "kasan-kirishima": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003436%2F",
    "androoms-naha": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082395%2F",
    "androoms-sapporo": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082446%2F",
    "annex-umine": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031254%2F",
    "asunowa-fukui": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052535%2F",
    "base-layer-nagoya": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082648%2F",
    "dansetsu-sapporo": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003318%2F",
    "edit-seven-gotemba": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003343%2F",
    "essence-karuizawa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003537%2F",
    "hakkei-yubara": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00030327%2F",
    "kirinosato": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003332%2F",
    "lepo-chahal": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002968%2F",
    "maikovilla-kobe": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000422%2F",
    "rakuten-stay-villa-nikko": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051827%2F",
    "richmond-sendai": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00080012%2F",
    "aiken-villa-itoshima": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052382%2F",
    "tsumunagi-kitaken": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051354%2F",
    "j-island-awaji": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051893%2F",
    "erusa-rusutsu": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052648%2F",
    "crystal-villa-shirahama": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00050738%2F",
    "coral-resort-atsuhama": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052079%2F",
    "crystal-villa-shirarahama": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051709%2F",
    "iluvio-motobu": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052215%2F",
    "villa-mon-temps-awaji": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00050369%2F",
    "the-panali-miyako": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051649%2F",
    "lake-villa-chitose": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052240%2F",
    "base-layer-kobe": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082817%2F",
    "classe-hotel-otaru": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00030415%2F",
    "gajoen-tokyo-lxr": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003530%2F",
    "okura-tokyo-heritage": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002620%2F",
    "lequ-okinawa-chatan": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002854%2F",
    "mikiya-kinosaki": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002006%2F",
    "milione-jozankei": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00030433%2F",
    "niseko-northern-annupuri": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000934%2F",
    "oarai-park-hotel": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031351%2F",
    "toya-manseikaku": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00030990%2F",
    "suizan-tei-jozankei": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000988%2F",
    "yumoto-noboribetsu": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001873%2F",
    "richmond-premier-tokyo-schole": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00081056%2F",
    "villa-fontaine-shinjuku": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00080635%2F",
    "fav-lux-hida-takayama": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082552%2F",
    "fav-lux-kagoshima": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082637%2F",
    "fav-lux-miyazaki": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082769%2F",
    "fav-lux-nagasaki": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082587%2F",
    "fav-lux-sapporo-susukino": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082678%2F",
    "kusatsu-now": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002206%2F",
    "club-jozankei": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001391%2F",
    "biaclyn-hakodate": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003368%2F",
    "gekkoju-yufuin": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003187%2F",
    "hakone-fuga": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031181%2F",
    "hotel-anaga-totonou": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000817%2F",
    "hotel-mei-fukuoka": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00081949%2F",
    "hotel-minato-azabujuban": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082282%2F",
    "kitanokaze-saryo": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001768%2F",
    "kuriya-suizan": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002457%2F",
    "okuyugawara-yui": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001700%2F",
    "rusutsu-resort-wellness": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000810%2F",
    "sakura-garden-hotel-osaka": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00081213%2F",
    "sky-hill-izukogen": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031323%2F",
    "tsuruko-kanazawa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003366%2F",
    "fuji-seiran": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003319%2F",
    "glamday-kawanone": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003292%2F",
    "glamday-yamanofumoto": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003290%2F",
    "hotel-nansui": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003299%2F",
    "il-azzurri": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00000960%2F",
    "old-rookie-kisarazu": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052288%2F",
    "ond-hotel": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003206%2F",
    "rakuten-stay-izumo": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051948%2F",
    "rakuten-terrace-hakone-kowakudani": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052040%2F",
    "rakuten-villa-hakone-gora": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052618%2F",
    "setre-himeji": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001435%2F",
    "soratomori": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00030532%2F",
    "tennojaku-amakusa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003088%2F",
    "unzen-kyushu-hanare": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00001108%2F",
    "rakuten-stay-villa-aso-kurokawa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051825%2F",
    "rakuten-stay-villa-kawaguchiko-mori": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051824%2F",
    "rakuten-villa-hakone-togendai": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052234%2F",
    "rakuten-villa-kamogawa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051676%2F",
    "rakuten-villa-kinugawa": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051949%2F",
    "rakuten-villa-kusatsu": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052632%2F",
    "yorozuya-hita": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00003076%2F",
    "ohtaya-toba": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00031194%2F",
    "hotel-sails-osaka": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00082568%2F",
    "root2-hotel-kyoto": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051971%2F",
    "sou-rifu": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052409%2F",
    "waraku-bettei": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051616%2F",
    "wakatsuki-tsuwano": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051798%2F",
    "mitoyotsuru-toji": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052006%2F",
    "konjakuso-tsutenkaku": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00052163%2F",
    "konjakuso-nara": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051920%2F",
    "hitaru-ishibashitei": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051600%2F",
    "satoyama-jujo-sen": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002026%2F",
    "onesuite-the-grand": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00002924%2F",
    "lentement-awaji": "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3791743&pid=892769613&vc_url=https%3A%2F%2Fwww.ikyu.com%2F00051756%2F",
}

def ikyu_li(href):
    return (f'<li><a href="{href}" target="_blank" rel="sponsored noopener nofollow">'
            f'<span class="rs-name">一休.com</span><span class="rs-act">空室と総額を見る →</span></a>{PIXEL}</li>')

for slug, href in LINKS.items():
    p = root / "hotel" / f"{slug}.html"
    t = p.read_text(encoding="utf-8")
    if "ck.jp.ap.valuecommerce.com" in t:
        print(f"skip already {slug}"); continue
    li = ikyu_li(href)
    if "reserve-list" in t:
        t2, n = re.subn(r'(<ul class="reserve-list">.*?)</ul>', lambda m: m.group(1) + li + '</ul>', t, flags=re.S)
        p.write_text(t2, encoding="utf-8")
        print(f"appended {slug}: {n} lists")
    else:
        def repl(m):
            block = m.group(0)
            a = re.search(r'<a class="btn gold" href="([^"]+)"[^>]*>(.*?)</a>', block, re.S)
            if not a: return block
            agoda_href = a.group(1)
            notes = re.findall(r'<p>(※.*?)</p>', block, re.S)
            pr = [x for x in notes if "PR" in x]
            room = [x for x in notes if "PR" not in x]
            rows = [f'<li><a href="{agoda_href}" target="_blank" rel="sponsored noopener"><span class="rs-name">Agoda</span><span class="rs-act">空室と総額を見る →</span></a></li>', li]
            out = '<div class="cta-slot"><p class="cta-title">予約先を比べる</p><ul class="reserve-list">' + "".join(rows) + '</ul>'
            out += '<p>価格は各予約サイトの表示が正本です。日程・人数を指定して、リンク先で総額を確認してください。</p>'
            for x in pr + room:
                out += f'<p>{x}</p>'
            out += '</div>'
            return out
        t2, n = re.subn(r'<div class="cta-slot">.*?</div>', repl, t, flags=re.S)
        if t2 != t:
            p.write_text(t2, encoding="utf-8")
            print(f"converted {slug}: {n} slots")
        else:
            print(f"NO CHANGE {slug}")
