# Εγώ είμαι το τέρας / I Am the Monster

<img src="art/app-icon.png" width="150" alt="A dark monster with red eyes reaching out under a red moon">

<p><img src="hub/screens/2.jpg" width="24%" alt="The lava monster executes a hero"> <img src="hub/screens/3.jpg" width="24%" alt="The Minotaur in the lava room"> <img src="hub/screens/4.jpg" width="24%" alt="Medusa in the spider crypt"> <img src="hub/screens/5.jpg" width="24%" alt="The Cyclops against the Chosen One"></p>

Είσαι το τελικό boss και έρχονται 8 παρέες ηρώων να σε σκοτώσουν. Όποιος ξεφύγει λέει στους επόμενους πώς πολεμάς, και εκείνοι έρχονται προετοιμασμένοι. Έχει πολύ αίμα, που κλείνει από την Παύση.

You are the final boss, and 8 parties of heroes come to kill you. Whoever escapes tells the next ones how you fight, and they come prepared. Very bloody; the blood can be switched off in the pause menu. In English and Greek, with voices in both.

- 24 τέρατα / 24 monsters, 9 μπουντρούμια / dungeons, χάρτης με 28 περιοχές / a map of 28 areas
- 9 γίγαντες θεοί / 9 giant gods, ο Τυφώνας / Typhon, η Κάθοδος με 30 ορόφους / the Descent, 30 floors

**Εγκατάσταση:** κατέβασε το `IAmTheMonster.apk` από τις [εκδόσεις](../../releases). Θέλει Android 8 ή νεότερο. Μετά ενημερώνεται μόνο του. Παίζεται χωρίς ίντερνετ, χωρίς διαφημίσεις.

**Install:** get `IAmTheMonster.apk` from [Releases](../../releases). It needs Android 8 or newer. After that it updates itself. Works offline, no ads.

## How it is made
- `web/` is the whole game: one HTML page with three.js r128 (MIT). `app/` is a small Android app that shows it, with the self update
- `node tools/bots.js 40 web/index.html` plays the rules with bots, to check the balance
- `version.txt` holds the version name and code. Every push builds an APK. On `main`, a version without a release gets one, if the signing secrets exist
- Fonts: GFS Didot, Sofia Sans, Sofia Sans Extra Condensed (SIL Open Font License, `web/fonts/`)

Repository secrets: `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASS` (key alias `iamthemonster`).
