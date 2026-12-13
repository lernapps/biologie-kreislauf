---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

Explainer „Atmung, Blut und Kreislauf“ (Biologie, Klasse 5-6, nur Deutsch, du-Anrede). Strang `biologie/mensch` der Lernlandkarte. Gebaut in Welle 1 (Stufe 5-6); höhere Stufen kommen später als Inkrement (Branch `increment/<stufe>`).

## Curriculum

- Deutschland, Sekundarstufe I, Klasse 5-6. Fachlich: Lernlandkarte Biologie (`https://lernapps.net/apps/map/biologie.json`), KMK-Bildungsstandards Biologie 2024 (gelten für Klasse 10; Orientierung für Begriffe). Länderlehrpläne: nicht geprüft.
- Die Karte gibt die Reihenfolge. Von außerhalb des Explainers braucht die App `verdauungsorgane` (#410) und `zellatmung` (#405); beide stehen auf je einer Wiederholungsseite (`recap`) am Kapitelanfang.
- Abgrenzung: nicht hier Verdauung (#410), Zellatmung als Vorgang (#405; hier nur, wofür die Muskelzelle Sauerstoff braucht), Sucht als Vorgang im Gehirn (#412; Rauchen steht hier als Schaden an Lunge und Kreislauf), Abwehr im Blut (#414; weiße Blutkörperchen nur benannt).

## Competencies

Jede Seite übt genau eine Kompetenz (`competencies:` im Kopf der Seite). Ids und „Ich kann“-Sätze stammen aus der Karte und werden nicht umformuliert.

1. Kapitel `atmen` (Atmen und Gasaustausch); Wiederholungsseite `atmen/start` (recap: `verdauungsorgane`)
   - `atmung-und-gasaustausch` · zwei Seiten, `atmen/atmung-und-gasaustausch` (Der Weg der Luft) und `atmen/gasaustausch` (Gasaustausch in den Lungenbläschen; geteilt nach der Prüfung wegen der Textmenge): Ich kann den Weg der Atemluft beschreiben und erklären, wie in den Lungenbläschen Sauerstoff und Kohlenstoffdioxid ausgetauscht werden.
   - `rauchen` · `atmen/rauchen`: Ich kann beschreiben, wie Rauchen Lunge und Kreislauf schädigt und warum Nikotin abhängig macht.
   - `oberflaechenvergroesserung` · `atmen/oberflaechenvergroesserung`: Ich kann an Lungenbläschen und Darmzotten erklären, warum eine große Oberfläche den Stoffaustausch verbessert.
2. Kapitel `blut-und-kreislauf` (Blut, Herz und Kreislauf); Wiederholungsseite `blut-und-kreislauf/start` (recap: `zellatmung`)
   - `blut` · `blut-und-kreislauf/blut`: Ich kann beschreiben, woraus Blut besteht, und erklären, wie es Nährstoffe, Sauerstoff und Kohlenstoffdioxid im Körper transportiert.
   - `herz-und-blutkreislauf` · zwei Seiten, `blut-und-kreislauf/herz-und-blutkreislauf` (Das Herz als Pumpe) und `blut-und-kreislauf/kreislauf` (Gefäße und der doppelte Kreislauf): Ich kann den Bau des Herzens beschreiben und den Weg des Blutes durch Körper- und Lungenkreislauf mit Arterien, Venen und Kapillaren verfolgen.
   - `koerperliche-belastung` · `blut-und-kreislauf/koerperliche-belastung`: Ich kann Puls und Atemfrequenz in Ruhe und bei Belastung messen und die Unterschiede mit dem Bedarf der Zellen an Sauerstoff und Nährstoffen erklären.

Übungen je Seite (id, Art; `★` = verlangt mehr als Wiedergabe):
- `atmen/atmung-und-gasaustausch`: lunge-benennen (matching, Bild), erdnuss ★ (single-choice mit Bild, neuer Fall), lungenmodell-vorhersage ★ (Vorhersage), zwerchfell-gelaehmt ★ (neuer Fall), weg-der-luft (ordering)
- `atmen/gasaustausch`: wege-zuordnen (matching), aufgenommen (number, Zahlen der Tabelle), tuete-deuten ★ (Daten deuten), richtung-warum ★ (Erklären), bild-deuten ★ (Bild deuten), fluessigkeit ★ (neuer Fall, Lungenentzündung)
- `atmen/rauchen`: stoff-wirkung (matching), husten ★ (neuer Fall), staffellauf ★ (Anwenden), filter (true-false), urteil ★ (open-task, Urteil am Fall)
- `atmen/oberflaechenvergroesserung`: wuerfel-teilen ★ (generated), bau-prinzip (matching), kiemen ★ (neuer Fall), darm-glatt ★ (Vorhersage), lunge-darm ★ (multiple-choice, Vergleich)
- `blut-und-kreislauf/blut`: bestandteile (matching), teilchen-mitfahrt ★ (Story), hoehe ★ (neuer Fall, zu wenig Hämoglobin), schnittwunde ★ (neuer Fall), blaues-blut (true-false)
- `blut-und-kreislauf/herz-und-blutkreislauf`: herz-benennen (matching, 3D-Poster), klappe-undicht ★ (Vorhersage), scheidewand-loch ★ (Vorhersage), linke-wand ★ (Erklären)
- `blut-und-kreislauf/kreislauf`: lungenarterie ★ (Fehlvorstellung), venenklappen ★ (neuer Fall), lungenvene ★ (Bild deuten), weg-des-blutes (ordering)
- `blut-und-kreislauf/koerperliche-belastung`: puls-berechnen ★ (generated, Fehlwerte), kontrolle ★ (Experiment planen), ruhepuls-kind-b ★ (Diagramm deuten), erholung-lesen ★ (Diagramm ablesen), kette (ordering), herz-allein ★ (Vorhersage)

Struktur und Funktion (Nachtrag 7 des Epics): Jede Seite erklärt zu jedem Teil Bau, Aufgabe und Grund („weil …, darum …“) im Text vor den Übungen; die Tabelle dazu steht in `.vibe/research/struktur-funktion.md`. Je Seite gibt es mindestens eine Übung an einem neuen Fall (Kennzeichnung „neuer Fall“). Einstiege verraten keinen Zusammenhang vorab. Neue Seiten brauchen dieselbe Tabelle.
Selbsteinschätzung: je Kapitel in `chapter.yaml`, drei Übungen je Seite (Komponenten über ihre `id`).

## Content structure

- Seitenabschnitte mit festen ids: `ziel` (Was kannst du danach? Anschluss an die vorige Seite), `einstieg` (etwas sehen, ertasten oder ausprobieren), `erklaerung`, optional `versuch` (Anleitung zum Mitmachen mit Sicherheitshinweis), `merke` (Box: häufige Fehlvorstellung), `uebung` (mindestens vier Übungen, vom Wiedererkennen zum Anwenden). Titel der Abschnitte sagen, was der Abschnitt auf dieser Seite tut.
- Eine Seite: höchstens 350 Wörter Lesetext, höchstens vier Textblöcke in Folge, in den ersten vier Blöcken etwas zum Ansehen oder Tun.
- Kapitelende: ein Rückblick (`rueckblick`) „Das kannst du jetzt“ auf der letzten Seite des Kapitels.
- Rückblick: `atmen/oberflaechenvergroesserung#rueckblick` und `blut-und-kreislauf/koerperliche-belastung#rueckblick`.
- Geschichte: der Sporttag der Klasse 6b geht weiter (aus #410). Figuren: Jona, Selin, Mia und Frau Berg (Lehrerin), das Nährstoff-Teilchen (aus #410) und neu das Sauerstoff-Teilchen. Alle werden beim ersten Auftritt kurz vorgestellt, damit die App ohne #410 verständlich ist. Kapitel 1: Mia ist nach dem Staffellauf außer Atem; das Sauerstoff-Teilchen reist mit der Atemluft. Kapitel 2: beide Teilchen steigen ins Blut und kommen in der Muskelzelle an. Rauchen: erfundener Fall (Jonas Onkel will aufhören), niemand aus der Klasse raucht, keine Übung fragt nach eigenem Verhalten. Personen sind erfunden; keine Fotos von Menschen.
- Körper: Körperumriss neutral und schematisch; keine Übung fragt nach dem eigenen Körper; Puls und Atemfrequenz messen ist eine Anleitung (Klasse oder zu Hause), die Übung nutzt erfundene Werte.
- `scope` steht in `src/app.yaml` und auf jeder Seite, wenn die App eine `open-task` hat (Urteil am Fall `rauchen`).

## Terminology

- Wie KMK 2024 und Lernlandkarte: Zelle, Gewebe, Organ, Organsystem, Organismus; Angepasstheit; Zellatmung (mit f). Hier: Atemwege, Luftröhre, Bronchien, Lungenbläschen, Lungenflügel, Zwerchfell, Gasaustausch, Sauerstoff, Kohlenstoffdioxid, Blut, Blutplasma, rote Blutkörperchen, weiße Blutkörperchen, Blutplättchen, Herz, Vorhof, Kammer, Herzklappe, Arterie, Vene, Kapillare, Körperkreislauf, Lungenkreislauf, Puls, Atemfrequenz, Oberfläche. Nicht benutzt: „Anpassung“ für ein Merkmal; „Blut ist blau“; „Arterie = sauerstoffreiches Blut“ (Arterie = vom Herz weg).
- Experiment-Wörter in allen Biologie-Explainern gleich: **Vermutung, Variable, Kontrolle, Ergebnis**.
- Fachwörter werden beim ersten Vorkommen auf jeder Seite kurz erklärt und als `definition` ins Glossar aufgenommen.
- Einheiten mit Leerzeichen und SI-Zeichen (0,1 mm, 37 °C, 100 m²), Dezimalkomma; Pulsschläge „pro Minute“. Wortgleichungen ohne Formeln mit Pfeil.
- Zahlen, gerundet und mit „etwa“ (Quellen widersprechen sich, `.vibe/research/fakten.md`): Lungenbläschen etwa 300 Millionen, Fläche rund 100 m²; Luft eingeatmet etwa 21 % Sauerstoff, ausgeatmet etwa 17 %; Atemfrequenz in Ruhe etwa 15 bis 25 pro Minute; Blut etwa 5 l bei Erwachsenen; Herz faustgroß; Ruhepuls bei Kindern etwa 70 bis 110 pro Minute (verschieden von Kind zu Kind); ein Umlauf des Blutes etwa eine Minute.
- Anrede „du“; einfache Sprache (ISO 24495), kurze Sätze.

## Exercise patterns

- **Anspruch (Regel des Menschen, Nachtrag 4):** Keine Übung, die ein Kind ohne die Seite lösen kann. Mindestens die Hälfte je Seite verlangt Anwenden, Erklären oder Deuten (neuer Fall, Beobachtung deuten, Vorhersage begründen, Fehler finden, vergleichen). Falsche Antworten sind Fehlvorstellungen, die Kinder wirklich haben. Die richtige Option steht nicht immer an Platz 1 und ist nicht die längste oder freundlichste; keine Wörter der Frage in der richtigen Option; die Regel steht nicht im Aufgabentext; „immer/nie“ nicht nur in falschen Optionen; keine Figur behauptet etwas offensichtlich Falsches.

Jede Übung steht auch in der Selbsteinschätzung und auf der Tutor-Seite: verständlich ohne „oben“, ohne „drück Prüfen“, ohne Antwort vor der ersten Eingabe. Ein Bild, das zur Übung gehört, kommt als `material`. Jede falsche Antwort hat ein eigenes `info` mit dem Grund.

- **Teile benennen**: `labelled-figure` (Legende bei der Erklärung) und `matching` mit `pairsFrom: material` (`legend: false`) in der Übung.
- **Bau → Funktion → Grund**: `matching` mit `distractors`, `single-choice` am neuen Fall (Luftröhre ohne Knorpelspangen, Vene ohne Klappen, rotes Blutkörperchen ohne Delle, Herz mit Loch in der Scheidewand).
- **Daten deuten**: `single-choice`/`multiple-choice` mit Tabelle oder Diagramm als `material` (Atemluft, Pulswerte erfundener Kinder).
- **Rechnen**: `number` und `generated` (Puls aus 15 s × 4, Atemzüge je Minute, Würfel teilen); typische Fehler als `mistakes`.
- **Fehlvorstellung prüfen**: `true-false` mit Grund (Arterie = sauerstoffreich, Herz links, Blut in Venen blau, Ausatemluft ohne Sauerstoff, Filter machen Rauchen harmlos).
- **Reihenfolge**: `ordering` (Weg der Luft, Weg des Blutes, Kette bei Belastung); „ordering+“ nach dem Ausbau.
- **Urteilen am Fall**: `open-task` zu Rauchen mit „Fakt oder Wertung“ und „dafür oder dagegen“. Die Fakten kommen aus dem Modell der Seite; geprüft werden die Gründe.
- **Komponenten** (je ≤ 20 kB gzip, importieren nur `vue` und die Runtime, Herkunft im Dateikopf, `nojs`-Text, Test): `Koerperumriss` (aus #410, mit Ebenen Atmung und Kreislauf; auf den Seiten `atmung-und-gasaustausch` und `herz-und-blutkreislauf`), `Lungenmodell` (Flasche, Ballon, Gummihaut-Regler; reine Anzeige, Seite `atmung-und-gasaustausch`), `PulsDiagramm` (zwei erfundene Pulsreihen aus `src/data/pulsmessung.yaml`, Wertetabelle zum Aufklappen; Seite `koerperliche-belastung`). Nicht gebaut, weil ein Block dasselbe leistet: `TeilchenReise` (Weg des Blutes ist `ordering` mit Schema) und `FlaechenModell` (die Würfelrechnung ist `generated`).
- **Versuche zum Mitmachen** als Anleitung mit Sicherheitshinweis (Box `note`): Brustkorb und Atemzüge zählen, Lungenmodell aus Flasche und Ballons, Puls messen in Ruhe und nach leichter Bewegung (wer sich unwohl fühlt, hört auf; niemand muss Werte nennen). Kein Versuch mit Tieren oder Tierteilen.
- Datendateien in `src/data/`: `pulsmessung.yaml` (Minute, Puls von Kind A und B, erfunden). Die Luftwerte stehen im Text.

## Figures

- **Körperumriss** (aus #410; geteilt mit #412, #414, #403): neutrale Silhouette von vorn, viewBox 0 0 400 900; Ebenen aus #410 bleiben unverändert (Skelett `#5a4a3a`/`#e8dcc8`, Muskeln `#9b2d2d`/`#e8a5a0`, Verdauung `#a04f00`/`#f5c26b`). Neu in dieser App: Ebene `ebene-atmung` (Linie `#1f5f8b`, Füllung `#bfe0f2`; Muster Bläschen-Kreise in der Lunge, Querringe in der Luftröhre, Zwerchfell als gestrichelte Kuppel) und Ebene `ebene-kreislauf` (Linie `#6b1a6b`, Füllung `#e3b5e3`; Muster schräges Gitter im Herzen, Arterien durchgezogen, Venen gestrichelt); `ebene-nerven` bleibt ein leerer Platzhalter. Dateien `src/images/koerper-*.svg`, im Bundle `KoerperumrissZeichnung.ts` (erzeugt aus `koerper-gesamt.svg` mit `.vibe/research/werkzeug/zeichnung.mjs`; die Ebenen erzeugt `ebenen.mjs`). Beschreibung, Koordinaten und Kontraste: `.vibe/research/koerper-umriss-README.txt`.
- **Fremde Bilder**: nur gemeinfrei, CC0, CC BY, CC BY-SA; Lizenz je Datei auf der Commons-Seite geprüft; jede Datei mit Quelle, Urheber, Lizenz, Link und Bearbeitung in `source`/`author`/`licence` (Seite „Medienübersicht“); Alternativtext sagt, was man sehen soll. Keine Fotos von Menschen. Keine Schock- oder Ekelbilder (Rauchen: Schema).
- **Eigene Zeichnungen (Fable-Agent, CC BY-SA 4.0, Urheber Oliver Jägle)**, weil keine freie Vorlage in brauchbarer Qualität erreichbar war (Commons antwortete mit HTTP 429, englische oder zu dichte Beschriftung, Ekelbild): Ebenen im Körperumriss, Szenen und Figuren (`klasse-6b-atmen.svg`, `klasse-6b-blut.svg`, `klasse-6b-puls.svg`, `figur-sauerstoff-teilchen.svg`, `figuren-blatt-2.svg`), `alveole-gasaustausch.svg`, `rauchen-atemweg.svg`, `papier-flaeche.svg`, `darmzotte-schema.svg`, `blut-bestandteile.svg`, `blutgefaesse.svg`, `doppelkreislauf.svg`, `pulstasten.svg`, die Komponente `Lungenmodell` (mit eigener Zeichnung). Kein Text im SVG, unten rechts frei für das Lizenz-Abzeichen. Beschriftung über `labelled-figure`. Die Kreislauf-Farben: Blut mit viel Sauerstoff hellrot `#e0392b` und durchgezogen, mit wenig Sauerstoff dunkelpurpur `#8c2f5a` und gestrichelt; Sauerstoff blaue Kreise, Kohlenstoffdioxid graue Rauten. In `blutgefaesse.svg` ist die Farbe neutral, damit Kinder nicht „Arterie = rot, Vene = blau“ lernen.
- **3D** (BodyParts3D, DBCLS; die Archivseite nennt jetzt CC BY 4.0, Bearbeitung unter CC BY-SA 4.0; Nachweis in `src/models/<name>.yaml`): `lunge.glb` (aus Z-Anatomy, Fassung vom 12.12.2026, CC BY-SA 4.0; Z-Anatomy beruht auf BodyParts3D; etwa 25 700 Dreiecke, 0,48 MB; Luftröhre, Hauptbronchien, Bronchialbaum, Lungenlappen (rechts 3, links 2, mit Herzbucht) und Zwerchfell-Kuppel; die BodyParts3D-Fassung mit berechneter Hülle liegt nur noch als Sicherung außerhalb des Repos) und `herz.glb` (Räume, Klappen, große Gefäße echt, Herzmuskel halbdurchsichtig). Jeder Marker nennt genau einen `node`, Herzklappen zusätzlich `at:` auf einen leeren Knoten. Poster = Rendering der ersten Ansicht (`modell-lunge.png`, `modell-herz.png`); jedes Modell in vier Drehungen geprüft; unter 1,5 MB. Z-Anatomy ist seit Nachtrag 9 erlaubt; die Fassung vom 12.12.2026 steht unter CC BY-SA 4.0 (Z-LICENSE nennt ab 2027 NC-SA: nur diese Fassung verwenden). Große Fassung (66 860 Dreiecke) in `.vibe/research/lunge-z/`. Werkzeug: `.vibe/research/werkzeug/` (Lunge: `lunge_bauen.py`; Herz: `herz_bauen.py`; Ansicht: `*_ansehen.cjs`).

## Sources

- Klexikon (klexikon.zum.de, CC BY-SA 4.0): Lunge, Atmung, Blut, Herz, Blutkreislauf, Puls; eigene Sätze, Fakten übernommen.
- DKFZ (Tabak), rauchfrei-info.de (BIÖG), Lungeninformationsdienst, lernhelfer, ADAC und dm (Ruhepuls); Wikipedia nur für Zahlen.
- Belege der „weil“-Gründe (Erythrozyt-Form, Plättchen, linke Kammer, Nikotin, Venenklappen): `.vibe/research/fakten.md`, Abschnitt „Belege“; weitere: Wikipedia Erythrozyt, DocCheck, DAK.
- Ungeprüft: Länderlehrpläne, Herzwanddicke in mm, Erholungszeit des Pulses bei Kindern. Notizen: `.vibe/research/fakten.md`; Bilder: `.vibe/research/bilderliste.md`.

## Adding a chapter or round

1. Kompetenzen des neuen Kapitels aus der Karte nehmen (id und „Ich kann“-Satz unverändert); prüfen, ob die Voraussetzungen im Explainer stehen, sonst `recap`.
2. Ordner `src/<kapitel-id>/` mit `chapter.yaml` (`title`, `summary`, `pages`), eine Datei je Seite mit `competencies`; Kapitel in `chapters` von `src/app.yaml` eintragen; `scope` auf jede Seite.
3. Seiten nach der Struktur oben, Übungen nach den Mustern, Tabelle Struktur und Funktion ergänzen, Daten nach `src/data/`.
4. Bilder prüfen (Lizenz auf der Dateiseite), nach `src/images/` mit Nachweis; Zeichnungen an einen Fable-Agenten mit vollständigem Auftrag.
5. Körperumriss weiterverwenden (neue Ebene in derselben viewBox), Figuren der 6b beibehalten.
6. 1 bis 3 Übungen je Seite in `selfAssessment` des Kapitels aufnehmen (Skill `lernapps-explainer-self-assessment`).
7. `npx vp check --fix`, `npx --no -- lernapps check`, Eigenschaftsprüfung der Übungen, Seiten bei 360 und 1280 px ansehen, committen.

## Rules learned from mistakes

- Marker-Nummern sind in Erklärung und Übung dieselben für dasselbe Bild.
- Eine Übung wiederholt keinen Satz aus Tabelle oder Merke-Kasten wörtlich: sie wendet an. Der Merke-Kasten nennt nicht die Antwort einer Übung.
- Kein Trick in falschen Optionen; falsche Optionen sind echte, glaubhafte Irrtümer.
- Jede Seite beantwortet am Ende die Frage, mit der sie begann, und nennt den nächsten Schritt; das Ende einer Seite und der Anfang der nächsten schließen aneinander an.
- Wiederkehrende Figuren werden einmal erklärt und danach wiederverwendet.
- Fachwörter werden vor der Übung erklärt, die sie braucht.
- Plan-Aufgaben nur mit `lernapps plan` ändern (Rückticks in der Shell als Text mit einfachen Anführungszeichen übergeben).
- Mit `lernapps screenshots` und Playwright bei 360 und 1280 px prüfen.
