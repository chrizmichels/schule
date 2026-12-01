# Klasse 4b – Apps und Druckmaterial (Übergabe)

Christian Michels, Fachlehrer (QUEST, PH Zürich), Klasse 4b, Living Space School Bühl, Kanton Zürich.
Dieses Repo enthält die Web-Apps für die Kinder und die Werkzeuge für die Papier-PDFs.

## Arbeitsweise (wichtig)
- **Sprache:** Deutsch (Schweizer Schreibweise: «ss», kein «ß»). Kurz und direkt. Strukturierte Antworten.
- **Kindermaterial:** sehr konkret, logisch, einfach. Kurze Sätze. Möglichst wenig Lehrerinnen-/Lehrertext, maximale Selbstständigkeit der Kinder.
- **Erst messen, dann verstehen:** Messen allein reicht nicht. Jede Akte braucht einen Schritt, in dem die Kinder ihre eigenen Zahlen erklären.
- **Nichts erfinden:** Keine erfundenen Messwerte oder Watt-Zahlen. Faktenquellen: Klexikon (klexikon.zum.de), Energiesparmeister, MeteoSchweiz, Stadt Zürich. Quellen bei Beweisstücken verlinken.
- Nach jeder Änderung testen (Playwright, Handybreite 420 px, keine JS-Fehler, `scrollWidth` = 420), dann committen und pushen. Vercel deployt automatisch aus `main`.

## Deployment
- GitHub: `chrizmichels/schule`, Branch `main`. Vercel-Projekt `freiday-4b`, Root Directory `landing/`, `cleanUrls: true`.
- Live: https://freiday-4b.vercel.app/ (Startseite), `/wetter`, `/detektive`, `/energie`, `/einsaetze`.
- **Kurzadresse für die Kinder: `425.co`**. Achtung: `425.co/` (ohne Pfad) leitet weiterhin auf `https://4arge.com/` (Christians andere Seite, Regel in `vercel.json` nur für Host 425.co). Alle anderen Pfade auf 425.co (ausser den bekannten Seiten, Kurzwegen, `/api`, `/img`) leiten mit gleichem Pfad auf `https://4arge.com/<pfad>` weiter (Sammelregel in `vercel.json`; bei neuen Seiten die Ausnahmeliste dort ergänzen). Die **Lernwerkstatt-Startseite ist `425.co/sol`** (Rewrite auf `index.html`). (Domain im Vercel-Projekt eingetragen, DNS bei GoDaddy). Kurzwege in `landing/vercel.json` (Rewrites, die Kurzadresse bleibt in der Adresszeile): **`/k` = Kommissariat 4b** (eigene Seite `kommissariat.html` nur mit den Fällen; `/sol` ist die ganze Lernwerkstatt), `/e` Energie, `/w` Wetter, `/f` FreiDay, `/h` Hilfe. **Fall-Kürzel auf `/k`** (Weiterleitung per Script in `kommissariat.html`): `/k#k` Klimadetektive, `/k#e` Energiedetektive, mit Zahl direkt zur Akte (`/k#k3`, `/k#e2`). `/e` bleibt als Alias gültig. Auf den Papier-Akten steht die Adresse gross neben dem QR-Code (QR-Scannen klappt in der Klasse nicht gut). Alte Adresse `freiday-4b.vercel.app` bleibt gültig.
- **Deep Links** (alle drei Apps, per `#<id>`; kurz: `425.co/f#spatz`, `425.co/k#e2`, `425.co/k#k3`): `/einsaetze#spatz` (ids: igel, spatz (Pixabay, Raureif-Hecke), futter, znueni, waerme, strom, zuhause), `/energie#1`, `/energie#2`, `/detektive#1` bis `#3`. Ungültiger Hash → Startansicht. Zurück-Taste geht (`render0()` zeichnet, `render()` zeichnet + `syncHash()` mit pushState). Neue Akte/Einsatz: Schlüssel in `validView` ergänzen.
- Lokal testen: `cd landing && python3 -m http.server 8765`. JS-Syntax prüfen: letztes `<script>` extrahieren, `node --check`.
- `/api/ogd?st=SMA` (`landing/api/ogd.js`) liefert MeteoSchweiz-Messwerte (10-Min-Daten, ca. 21 Tage) als JSON-Zeilen `[zeit, temp, wind m/s, Böe, Richtung, Druck, Regen, Globalstrahlung, Luftfeuchte]`, neueste zuerst. Zeiten sind Zürcher Ortszeit (Quelle ist UTC).

## Apps (alles einzelne HTML-Dateien, Vanilla-JS, kein Build)
| Datei | Inhalt |
|---|---|
| `landing/index.html` | Startseite: Wetterstation, SOL-Fälle («kommissariat 4b»), FreiDay-Einsätze |
| `landing/wetter.html` | Wetterstation. Standard zeigt die letzte Messzeit **8:30** (vor 8:30 Uhr: gestern). Stationen: Zürich-Fluntern (MeteoSchweiz) und Mythenquai (tecdottir, oft verspätet) |
| `landing/kommissariat.html` | **Kommissariat 4b** (`425.co/k`): nur die SOL-Fälle (Klima-, Energiedetektive) und das Fall-Kürzel-Script (`#k`, `#e`, `#k3`, `#e2`). Neuer Fall: hier Liste und Knopf ergänzen, ebenso auf `index.html` |
| `landing/detektive.html` | **Klimadetektive**, 3 Akten (Wetter): Akte 01–03 |
| `landing/energie.html` | **Energiedetektive**, 2 Akten: 01 «Warm und kalt» (Fühl-Test mit Metalllöffel, Holzlöffel, Plastikbecher, Wollsocke und Fühl-Rundgang an 4 Orten, kein Thermometer, keine Wartezeit, mit Verstehen-Schritt «5 · Verstehen»: 4 Fragen mit sofortiger Rückmeldung), 02 «Strom und Watt» (Watt ablesen, Lampe beim Hausabwart erfragen) |
| `landing/hilfe.html` | **Hilfe für Lehrpersonen** (`425.co/h`): alle Kurzadressen und Deep Links mit «Kopieren»-Knopf, Hinweise zu 425.co. Erreichbar über das kleine «?» oben rechts auf der Startseite. Bei neuen Akten/Einsätzen die Listen `KURZ`/`DEEP` im Script ergänzen |
| `landing/einsaetze.html` | FreiDay-Einsätze (7 Stück, mit Geschichte, Logbuch) |

**Aufbau der Detektiv-Apps** (`detektive.html`, `energie.html`): State-Objekt `S` (`f1`, `f2`, … je Akte mit `c` = Häkchen, `show`, `res`, `self`), Render-Funktionen `viewF1`, `sol1` usw., Datenobjekte `BW[n]` (Beweisstück: `t`, `m` Merksätze, `s` Klexikon-Seiten, `x` Zusatz) und `KAP[n]` (Geschichte: `i` Einstieg, `a` Auflösung). Fortschritt in `localStorage` (`kd_solved` bzw. `ke_solved`). Ablauf jeder Akte: **1 Vermuten → 2 Spuren sichern → 3 Lösung → 4 Beweisstück lesen**. Zu jeder Akte gehört eine Papier-Akte (PDF) mit QR-Code zur App.

`energie.html` wurde aus `detektive.html` abgeleitet. Gemeinsame Hilfsfunktionen (`stepper`, `head`, `FB`, `box`, `ol`, `checks`, `selfBox`) sind in beiden Dateien kopiert. Änderungen daran in beiden Dateien nachziehen.

## PDF-Werkzeuge (`pdf-werkzeuge/`)
- Einmalig `./setup.sh` (Schriften via npm, Python: playwright, qrcode, pymupdf).
- HTML → PDF via Playwright/Chromium, A4. `akten11.py` ist der Stil der Papier-Akten (Deckblatt, Kapitel, Beweisstück, QR). `akte_en1.py` / `akte_en2.py` erzeugen die Energie-Akten, `akten_wdh.py` das Wiederholungsblatt Fall 1+2. `kap.py` enthält die Geschichten-Texte der Akten 1–3.
- Ausgabe nach `out/` (nicht im Git). Prüfen mit PyMuPDF: Inhalt muss auf A4 passen (unterste Textkante unter ca. 290 mm).
- `einsaetze_data.py` + `einsatz_gen.py`: Daten und Generator der Einsatz-Logbücher. `patch_app.py` schreibt die Einsatz-Daten in `landing/einsaetze.html`. Hinweis: `einsatz_gen.py` braucht weitere Einsatz-Vorlagen, die nicht alle im Repo sind. Bei Bedarf neu aufbauen.
- Namen der Akten-PDFs: `Energie_Akte01_Warm_und_kalt_A4.pdf`, `Energie_Akte02_Strom_und_Watt_A4.pdf`, `Klimadetektive_Wiederholung_Fall1-2_A4.pdf`.

## Ordner auf Christians Computer (OneDrive «Klasse 4b»)
- Druckdateien: `00 Drucken/<MMTT Wochentag>/`, z. B. `1127 Freitag`. Ersetzte Dateien nach `00 Drucken/_ersetzt` verschieben, nicht löschen.
- **Reihenfolge:** Zuerst in den Lektionsordner (`13 Freiday/5 Lektionsplanung/Wo5_…`), dann nach `00 Drucken`. Der Lektionsordner für Fr 20.11. und 27.11. existiert noch nicht.
- Aktuell: Energie Akte 01 → `00 Drucken/1127 Freitag/`, Energie Akte 02 → `00 Drucken/1211 Freitag/` (Termin vorläufig), Wiederholung Fall 1+2 → `00 Drucken/1120 Freitag/`.

## Offene Aufgaben
1. **Verstehen-Schritt für die Energie-Akten** (Christian: «messen und verstehen ist besser als messen und staunen»). Plan:
   - Akte 01: **erledigt** (1.12.). Kein Klassensatz Thermometer, Eiswürfel dauern zu lange: Fühl-Test (Teil A: am kältesten/am wärmsten, alle vier Gegenstände sind gleich warm) und Fühl-Rundgang (Teil B: Fensterscheibe, Aussenwand, Innenwand, Heizkörper, kalt/kühl/warm), Balken aus den eigenen Angaben, 4 Verständnisfragen. Papier-Akte mit `akte_en1.py`.
   - Akte 02: **erledigt** (1.12.). «5 · Verstehen» in App und Papier: 4 Fragen mit sofortiger Rückmeldung, gerechnet mit den eigenen Watt-Zahlen (Beamer × 2 h; Lampe 10 h gegen Beamer 1 h), Standby, Strom sparen. Beweisstück: «Watt × Stunden = Wattstunden». Papier mit `akte_en2.py`.
   - Beide Papier-Akten haben «5 · Verstehen».
2. Akte 02: Hausabwart informieren (Kinder fragen selbst nach den Watt der Zimmerlampe). Bei Laptop-Netzteilen steht oft nur V und A, dann V × A.
3. Fotos für die Einsatz-Einstiege: echte Fotos statt Emoji. Fertig: alle 7 (igel: Pixabay, Monicore; waerme: Pexels, canshotz; futter: Pexels, on3sign Buchfink) (Quellenzeile im `cap`; zuhause = Pixabay, Michelle Maria). `landing/img/specht.jpg` (Fleckenspecht am Futterspender, CC BY 2.0, Bobolink) liegt bereit für das Kapitel «Das Umsetzen» der Futterstelle. `landing/img/steckerleiste.jpg` (Steckerleiste, Ivy Main, CC BY-SA 3.0) liegt bereit (Zuhause, Runde C). `landing/img/lampen.jpg` (Glühlampe und Sparlampe, Marcello Casal Jr/Agência Brasil, CC BY 3.0 BR) liegt bereit, noch nicht eingebunden. Fotos in `landing/img/` und in `einsaetze.html` über `foto.img` einbinden.
4. Lektionsplanung Fr 20.11. und 27.11. und Material in den Lektionsordner kopieren.
5. Offene Klärungen: Schulgarten/Hort/Hauswart-Erlaubnisse für die Einsätze; Wiederholung für Akte 03 «Drei Orte» (noch nicht bearbeitet, daher normaler Fall); Test 1 (Haltestelle 1+2) am 4.12.; Budget-Blatt für Fr 27.11.
6. Ermittlungsakten 1–3 (Papier) tragen noch «Klima-Kommissariat» auf dem Deckblatt (bereits gedruckt, bei Neudruck auf «Kommissariat 4b» ändern).

## Bekannte Stolpersteine
- Das Plakat «Heiz- und Stromtipps» (Energiesparmeister) stammt aus Deutschland. Richtwerte können in der Schweiz abweichen.
- Klexikon hat keine Standby-Seite. Das Beweisstück zu Standby ist eigener Text mit verlinkten Quellen.
- Es gibt keinen Klassensatz Thermometer (Stand 29.11.). Energie-Akten müssen ohne Thermometer laufen. Das Angebot der Vogelwarte-Materialien ist ungeprüft.
- Fühl-Test (Akte 01): Keine Messwerte erfunden. Alle Gegenstände haben Zimmertemperatur (liegen seit Stunden im Raum). Die App sagt «Meistens …» und fragt bei abweichenden Angaben «Was war anders?». Heizkörper nur kurz anfassen (vorher prüfen, ob er nicht zu heiss ist).
- Mythenquai (tecdottir) liefert nachts teils Stunden alte Werte. Die Seite zeigt dann eine Verspätungs-Warnung.
