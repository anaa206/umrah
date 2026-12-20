# Umrah Companion

A calm, mobile-first companion for Umrah, in a single web page.

- **Guided checklist** in eight stages, with separate guidance for men and women
- **Duʿāʾs tab** and **Ṭawāf and Saʿi counters** with the duʿāʾs from the Sunnah, a duʿāʾ library, your own duʿāʾs and a reading list
- **Prayer times** for Makkah (Umm al-Qura method), with the imam for each prayer
- **Itinerary** for flights, hotels and trains
- English and Arabic (right-to-left), light and dark appearance

Everything you enter is saved in your browser on your own device.

## Use it

Turn on GitHub Pages for this repository (Settings → Pages → Deploy from branch → `main`) and open https://anaa206.github.io/umrah/ on your phone. In Chrome, use the menu → **Add to Home screen → Install** to install it as an app; it then works without a connection.

When app files change, bump `VERSION` in `sw.js` so installed copies pick up the update.

## Credits

- Steps and rulings summarised from *Hajj and Umrah Guide*, compiled by Talal bin Ahmad al-Aqeel from the works of Ibn Bāz, Ibn ʿUthaymīn, al-Fawzān and the Permanent Committee.
- Qur'an text: the Noble Qur'an Encyclopedia (Uthmani), via the `quran-json` package. Hadith wording and grades checked on sunnah.com.
- Arabic font: KFGQPC HAFS Uthmanic Script, © King Fahd Glorious Qur'an Printing Complex, included unmodified as its licence requires.
- Meanings and transliterations of the duʿāʾs are our own. Please have anything you are unsure of checked by a qualified scholar.

## Tools

`tools/build_duas.py` rebuilds the duʿāʾ library; `tools/i18n_ar.py` holds the Arabic text; `tools/recolor_map.py` recolours the Ḥaram map to the app's palette.
