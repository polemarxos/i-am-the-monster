# Εγώ είμαι το τέρας / I Am the Monster

<img src="art/app-icon.png" width="150" alt="A horned stone monster with lava cracks charging in a dungeon">

<p><img src="hub/screens/1.jpg" width="30%" alt="An execution in the spider crypt"> <img src="hub/screens/2.jpg" width="30%" alt="The Minotaur tears a hero apart"> <img src="hub/screens/3.jpg" width="30%" alt="The Cyclops in the lava room"></p>

Είσαι το τελικό boss και έρχονται 8 παρέες ηρώων να σε σκοτώσουν. Όποιος ξεφύγει λέει στους επόμενους πώς πολεμάς, και εκείνοι έρχονται προετοιμασμένοι. Έχει πολύ αίμα, που κλείνει από την Παύση.

You are the final boss, and 8 parties of heroes come to kill you. Whoever escapes tells the next ones how you fight, and they come prepared. Very bloody; the blood can be switched off in the pause menu. The game is in Greek only for now.

- 4 τέρατα / 4 monsters, 3 boss, 3 αίθουσες / rooms, 18 μεταλλάξεις / mutations
- Μόνιμη φωλιά / a permanent lair, 10 βαθμοί τρόμου για κάθε τέρας / 10 dread ranks per monster

## How it is made
- `web/` is the whole game: one HTML page with three.js r128 (MIT). `app/` is a small Android app that shows it, with the self update
- `node tools/bots.js 40 web/index.html` plays the rules with bots, to check the balance
- `version.txt` holds the version name and code. Every push builds an APK. On `main`, a version without a release gets one, if the signing secrets exist
- Fonts: GFS Didot, Sofia Sans, Sofia Sans Extra Condensed (SIL Open Font License, `web/fonts/`)

Repository secrets: `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASS` (key alias `iamthemonster`).
