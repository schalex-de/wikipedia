# Wikipedia.de-Klon

Ein kleiner, statischer Klon von wikipedia.de zum Hosten auf **GitHub Pages**.
Kein Build-Server nötig – reines HTML/CSS/JS.

## Hauptfeature: Zufälliger Artikel
Jede Seite hat oben rechts den Button **🎲 Zufälliger Artikel**. Er springt
per JavaScript zu einem zufällig gewählten Artikel aus der Sammlung
(`assets/wiki.js`, Funktion `wikiGoRandom`).

## Enthaltene Artikel (13)
Pommesgabel · Fliegendes Spaghettimonster · Arno Dübel · Brügge · Bunny Man ·
Ventilatortod · Absurdistan · Bielefeld-Verschwörung · Liste fiktionaler Tiere ·
Mill Ends Park · Allwissende Müllhalde · Official Monster Raving Loony Party ·
Raufutter verzehrende Großvieheinheit

## Struktur
```
index.html            Startseite mit Artikelliste + Zufalls-Button
wiki/<slug>.html       die einzelnen Artikel
assets/style.css       gemeinsames Stylesheet (Wikipedia-Look)
assets/wiki.js         Artikel-Registry + Zufalls-Logik
build.py               Generator: baut wiki/*.html aus articles_content.py
articles_content.py    Artikelinhalte (Quelle für den Generator)
.nojekyll              verhindert Jekyll-Verarbeitung auf GitHub Pages
```

## Lokal ansehen
```bash
python3 -m http.server 8000
# dann http://localhost:8000 öffnen
```

## Artikel ändern/hinzufügen
Inhalt in `articles_content.py` bearbeiten, neuen Eintrag auch in
`assets/wiki.js` (`WIKI_ARTICLES`) ergänzen, dann:
```bash
python3 build.py
```

## Auf GitHub Pages veröffentlichen
1. Repo auf GitHub anlegen und pushen.
2. **Settings → Pages → Source:** Branch `main`, Ordner `/ (root)`.
3. Die Seite erscheint unter `https://<user>.github.io/<repo>/`.

## Lizenz / Hinweis
Die Texte basieren auf Artikeln der freien Enzyklopädie Wikipedia und stehen
unter [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de).
Dies ist eine private, nicht-offizielle Kopie zu Demonstrationszwecken und kein
Angebot der Wikimedia Foundation.
