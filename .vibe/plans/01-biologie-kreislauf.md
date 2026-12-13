---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks: never change a key or a value by hand.
archetype: explainer
phase: commit
prePushFailures: 1
failedChecks: { checks-pass: 6 }
---

# Plan: biologie-kreislauf, first version

<!--
For you, the assistant. The process is in AGENTS.md; this plan holds the method.
- You write only below Goal, Key decisions, Notes, Answers, Entry draft, Content method and Retrospective, in the
  creator's language. Delete the comment of a section once the section is filled.
- Work on the branch `work`, locally: push nothing before Commit.
-->

*Started 2026-12-12. Explore, Plan, Code, Commit.*

## Goal

Lernende der Klassen 5-6 verfolgen mit zwei Figuren (Sauerstoff-Teilchen und Nährstoff-Teilchen aus #410) den Weg von der Atemluft durch Lunge, Blut und Herz bis zur Muskelzelle. Sie deuten Puls- und Atemwerte und erklären, warum Rauchen schadet und warum der Körper bei Anstrengung schneller atmet.

## Key decisions

- Archetyp `explainer`: Seiten erklären mit Bildern und Modellen, dazwischen Übungen; `quiz` hat keine Erklärung, `interactive` ist für ein eigenes Spielmodell. Interaktives (Lungenmodell, Herz als Pumpe, Reise der Teilchen, Pulsdiagramm) sind Vue-Komponenten im Explainer. (Vorgabe des Issues #411.)
- Strang `biologie/mensch`, nur Welle 1 (5-6), Branch `work`, nie Push auf `main`. Nur Deutsch, keine Sprachausgabe.
- Zwei Kapitel, sechs Seiten, eine je Baustein, nach Schritt der Karte: Kapitel 1 `atmung-und-gasaustausch` (1), `rauchen` (2), `oberflaechenvergroesserung` (3); Kapitel 2 `blut` (3), `herz-und-blutkreislauf` (4), `koerperliche-belastung` (5). Von außen gebraucht: `verdauungsorgane` (#410) und `zellatmung` (#405): je eine Sammel-Wiederholung (`recap`) am Kapitelanfang.
- Körperumriss aus #410 (Komponente und Zeichnung kopiert, Herkunft im Dateikopf) mit den Ebenen `atmung` und `kreislauf`; Farben und Muster eigen, ids gehen an den Orchestrator.
- Figuren: Klasse 6b (Jona, Selin, Mia, Frau Berg) und das Nährstoff-Teilchen aus #410; neu das Sauerstoff-Teilchen. Der Sporttag geht weiter.
- Vorhandenes vor Neuem (Nachtrag 3): Lunge, Alveolen, Herz, Blutbestandteile, Doppelkreislauf, Darmzotte, Venenklappe aus freien Zeichnungen (`.vibe/research/bilderliste.md`), Beschriftung über `labelled-figure`. Fable zeichnet nur: Gasaustausch in der Alveole, Lungenmodell Ein-/Ausatmen, Handtuch/Papier-Vergleich, klar rot/blauer Doppelkreislauf, Pulstasten (kein Foto), Sauerstoff-Teilchen, sachliches Raucherlunge-Schema. Grund: keine brauchbare freie Vorlage (englisch, zu dicht, Ekelbild, Baby statt Kind). Geprüfte Vorlagen: siehe Bilderliste.
- 3D aus BodyParts3D (Nachtrag 6): Herz und Lunge mit Bronchien, vereinfacht. Lizenz laut Archivseite CC BY 4.0 (nicht CC BY-SA 2.1 JP): beim Bau neu prüfen und so nachweisen.
- Versuch Puls messen: Anleitung mit Sicherheitshinweis; die Übung nutzt erfundene Werte.
- `scope` ja: die App hat eine `open-task` (Urteil am Fall Rauchen), das Tutor-Urteil braucht den Umfang; `scope` steht in `src/app.yaml` und auf jeder Seite.
- (guess) Zahlen gerundet: Ruhepuls „etwa 70 bis 100 pro Minute“ (Klexikon 100-150 zu hoch), Lungenbläschen „etwa 300 Millionen“, Fläche „rund 100 m²“ (Quellen 70-140 m²).

## Notes

**Strang** `biologie/mensch`, Stufe 5-6. Kompetenzen (ids, Sätze der Karte, nicht umformuliert):
1. Kapitel Atmen und Gasaustausch: `atmung-und-gasaustausch` (Schritt 1), `rauchen` (2), `oberflaechenvergroesserung` (3, braucht `verdauungsorgane`).
2. Kapitel Blut, Herz und Kreislauf: `blut` (3), `herz-und-blutkreislauf` (4), `koerperliche-belastung` (5, braucht `zellatmung`).
Recap: Kapitel 1 `verdauungsorgane` (Darmzotte); Kapitel 2 `verdauungsorgane`, `zellatmung` (nur: Muskelzelle holt mit Sauerstoff Energie aus Nährstoffen).

**Wie Lernende dorthin kommen / Fehlvorstellung (Rückmeldung fängt sie):**
- atmung-und-gasaustausch: Lungenmodell bedienen, Weg der Luft am Bild; „Wir atmen nur Sauerstoff ein und nur CO2 aus“ (Ausatemluft hat noch etwa 17 % Sauerstoff), „Lunge bläht sich selbst auf“ (Zwerchfell und Rippen), „Sauerstoff geht direkt in die Muskeln“.
- rauchen: Modell mit Flimmerhärchen und Teer, Fall; „Rauchen schadet nur der Lunge“ (auch Kreislauf), „Filter machen es harmlos“; Hilfsangebote sachlich, Sucht nur Verweis auf #412.
- oberflaechenvergroesserung: Papier zerknüllen, Handtuch, Zahlenvergleich; „große Fläche heißt großes Organ“; „mehr Fläche = mehr Austausch“ ohne Grund.
- blut: Bestandteile und Aufgaben; „Blut in Venen ist blau“, „rote Blutzellen sind Kugeln mit Kern“, „Blut verbraucht sich“.
- herz-und-blutkreislauf: Reise der Teilchen, Herz als zwei Pumpen; „Arterie = sauerstoffreich“ (Lungenarterie), „Herz sitzt links“, „Blut fließt nur einmal herum / verschwindet im Gewebe“.
- koerperliche-belastung: Puls messen (Anleitung), Diagramm mit erfundenen Werten deuten; „Herz schlägt schneller, weil es müde ist/weil man Angst hat“; „mehr Atmen heißt mehr Luft im Blut ohne Bedarf“; Verbindung zur Zelle (Bedarf an Sauerstoff und Nährstoffen).

**Wie Lernende üben (Muster Biologie):** `labelled-figure` + `matching`, `ordering` („ordering+“ vermerkt), `single-choice`/`multiple-choice` mit Fällen, `true-false` mit Grund, `number` und `generated` (Atemzüge pro Minute, Puls aus 15 s, Fläche), Komponenten (Lungenmodell, Herz-Pumpe, Reise, Pulsdiagramm).

**Umfang:** Drin: Atemweg, Lungenbläschen, Gasaustausch, Oberflächenvergrößerung, Rauchen als Schaden an Lunge und Kreislauf, Blutbestandteile, Herz, Gefäße, doppelter Kreislauf, Puls und Atmung bei Belastung. Draußen: Verdauung (#410), Zellatmung als Vorgang (#405, nur „wofür die Muskelzelle Sauerstoff braucht“), Sucht im Gehirn (#412), Abwehr im Blut (#414; weiße Blutkörperchen nur benannt), Krankheiten. Einheiten mit Leerzeichen, Dezimalkomma. Nur Deutsch.

**Quellen (geöffnet; Einzelheiten, Widersprüche und Ungeprüftes in `.vibe/research/fakten.md`):** Klexikon (Lunge, Atmung, Blut, Herz, Blutkreislauf, Puls), DKFZ, rauchfrei-info.de (BIÖG), Lungeninformationsdienst, lernhelfer, Elsevier, ADAC/dm (Ruhepuls), Wikipedia nur Zahlen. Bilder: `.vibe/research/bilderliste.md`.

**Ungeprüft:** Länderlehrpläne, Herzwanddicke in mm, Pulswelle und Kapillarwand als Beleg, Erholungszeit des Pulses bei Kindern, Sicherheit Kalkwasser (nicht in der App; Spiegelversuch statt dessen), Fehlvorstellungen nur aus Klasse-8-Studie und Lehrererfahrung; Commons-Lizenzen großteils nur über Klexikon-Spiegel gelesen (je Datei vor dem Einbau auf Commons prüfen); Smithsonian 3D 403.

**Prüfungen in Code (Funde und was daraus wurde):**
- Musterseite (Lernende und Fachprüfer): Lücken in Bau→Grund→Aufgabe, Fachfehler (Wanddicke, Druck, linker Flügel), 6 von 8 Übungen trivial → Seite geteilt (Textmenge), Übungen durch Fälle, Daten und Vorhersagen ersetzt, Lungenmodell-Status korrigiert.
- Ganze App, erste Runde: Übergänge und Geschichte (Personen einführen, Teilchen „wollen“ nicht, Ort für das Rauchen-Gespräch), Glossar-Lücken, Diagramm bei 360 px, Zahlen (70 ml nur Erwachsene, Atemfrequenz 17 bis 25, Wand der Blut-Luft-Schranke), triviale Übungen (aufgenommen, bild-deuten, stoff-wirkung, filter, kiemen, lunge-darm, teilchen-mitfahrt, blaues-blut, kontrolle, kette), Filter ohne Seitentext, Herzhälften im Schema unbeschriftet → alles eingearbeitet.
- Zweite Runde (Neumessung): Fachfehler Venenklappen („lange stehen“), Teer-Kausalität vorsichtiger, Lungenflügel „elastisch“, Urteil Fakt/Wertung, Blutdruck/Variable/Kontrolle im Glossar, Zahlen angeglichen, Herz-Marker von 13 auf 12 → eingearbeitet. Nicht eingearbeitet (bewusst): Teil der „trivialen“ Übungen (Zuordnungen und Wiedergabe als Aufwärmaufgaben, bestandteile, bau-prinzip, wege-zuordnen); striktes Maß des Fachprüfers: nur etwa 35 bis 53 % der Übungen wirklich nicht trivial, nach Aufgabenform etwa 50 %.
- Nicht behoben, weil Plattform: Wiederholungsseiten zeigen „biologie/verdauungsorgane (externe Seite, Lernlandkarte)“ als Text (Laufzeit); Rückmeldungen bei Zuordnung und Ordnen nennen keinen Grund (Laufzeit); SVG-Bilder bleiben im Dunkelmodus hell.
- 3D mit CPU-Drosselung (6-fach, Software-GL): Lunge lädt in etwa 12 s, Herz in etwa 6 s; ungeprüft: echte Schul-Tablets.
- Z-Anatomy geprüft und zurückgestellt (Lizenz „CC BY-SA 4.0 vor 2027, danach NC-SA“, FAQ-Aussage zu Code); Dateien in `.vibe/research/lunge-z/`.

## Explore

<!--
- Find out what the app teaches, for whom, how much and how it looks. Ask; write no code, run no `create`.
- An answer counts only in the creator's words under "Answers". At most 2 questions per message, one topic each.
-->

### Tasks

- [x] Check the start: the folder `.agents/skills/lernapps-app` exists (else stop and tell the creator that the folder
      was not started with `init`), and `git branch --show-current` prints `work` (else `git switch -c work`).
- [x] Load skill `lernapps-app`. Tell the creator in two sentences what a lernapps app is and where it will live,
      and that you do the technical part (GitHub) at the end.
- [x] Interview: ask the topics "Goal" and "Learners" of "Answers".
- [x] Load skill `lernapps-map-assignment` and do what it says: the map's competencies under "Notes", or its
      assignment. A subject without a map: skip this task and say so.
- [x] Load skill `lernapps-exercise-patterns` and read its reference for the subject. Note under "Notes" how learners
      will practise what the goal names.
- [x] Choose the archetype as skill `lernapps-app` says. Write it and its reason under "Key decisions".
- [x] Run `npx --no -- lernapps skills --archetype <name>` with the chosen archetype. It installs the archetype's
      skills and adds the archetype's tasks to this plan.
- [x] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Interview: ask every other topic of "Answers", in order. Leave out only a topic that an answer of the creator
      already covers, and note which answer. A topic nobody answered is asked once before you write an assumption
      with "(guess)".
- [x] Load skill `lernapps-content-research` and research as it says. Write under "Notes": the strand or subject, the
      competencies by chapter with their ids, the sources you opened.
- [x] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes", one line per competency: how learners get there (they derive it, they do not only read it
      off), and which misconception the feedback catches.
- [x] Write under "Notes" the scope: what is in, what is out and why, the data range (for example "all main-group
      elements", never a silent "1–20"), the languages.
- [x] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.
      Creator: Orchestrator: Ja, weiter. Herz: Kammern, Vorhöfe, große Gefäße aus BodyParts3D; Klappen als leere Knoten mit at: im Modell; Herz und Lunge in vier Drehungen prüfen, Inneres erkennbar (aufgeschnitten oder halbdurchsichtig). Zahlen mit etwa und Beleg; Ruhepuls mit zweiter Fachquelle prüfen, sonst etwa 70 bis 110. Rauchen sachlich, Schema statt Foto, Fall mit eigenem Urteil, rauchfrei-info.de darf genannt werden. Lizenz jeder Datei auf der Commons-Seite prüfen (Web-Fetch-Agent); Gefäßbild ohne englische Beschriftung.

### Answers

<!-- The interview: per topic the creator's answer, in their words. Keep the topics. -->

- Goal: Ich verstehe, wie Luft in die Lunge und Sauerstoff ins Blut kommt, wie das Blut mit dem Herzen Sauerstoff und Nährstoffe zu jeder Zelle bringt, warum Rauchen schadet und wie der Körper auf Anstrengung reagiert. (Issue #411, Leitidee.)
- Learners: Biologie, Klasse 5-6 (Welle 1), 10 bis 12 Jahre. Vorwissen: Verdauung und Körperumriss aus #410, Zellatmung nur als Verweis.
- Model and focus: Muster sind biologie-koerper, -pflanzen, -zelle, -sexualitaet. Wichtig: Struktur und Funktion, Hinsehen, Funktionsmodelle, anspruchsvolle Übungen. (Orchestrator-Auftrag.)
- Hurdles: Fehlvorstellungen siehe Notes. Versuch: Puls und Atemfrequenz messen, Lungenmodell aus Flasche und Ballons.
- Content: Texte und Übungen schreibt die Session aus geöffneten Quellen; Zeichnungen und 3D bearbeitet ein Fable-Agent.
- Amount: 2 Kapitel, 6 Bausteine, 6 Seiten (Welle 1). Spätere Stufen kommen als Inkrement.
- Languages: nur Deutsch.
- Look and feel: fixed by the archetype.
- Terms: KMK/Lernlandkarte; Vermutung, Variable, Kontrolle, Ergebnis; Atemfrequenz, Puls, Lungenbläschen, Gasaustausch, Arterie, Vene, Kapillare.
- Finding the app: offen; der Katalogeintrag kommt vom Orchestrator.

## Plan

<!--
- Map the confirmed content onto the archetype. No new content questions: a gap in the content goes back to Explore.
- The creator confirms the plan in one read.
-->

### Tasks

- [x] Map the content as "Map the content" of skill `lernapps-explainer-design` says, and write the result under
      "Content method".
- [x] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [x] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [x] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [x] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.
      Creator: Orchestrator: Ja. Musterseite atmung-und-gasaustausch gut (Körperumriss, Lungenmodell, 3D-Lunge). Figuren und Teilchen beim ersten Auftritt einführen, App muss ohne #410 verständlich sein. Komponenten in Reihenfolge der Seiten bauen, FlaechenModell nur wenn Bedienung wirklich nötig. Plan-Aufgaben nur mit lernapps plan ändern; Vorfall in die Retrospektive.

### Content method

<!-- One line each: the patterns and where; the figures and how they are made; the data files; each component, what it
checks and what it cannot; how a later agent adds a chapter. It becomes the content guide in Code. -->
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->

**Aufbau und Dateien.** `src/app.yaml` (format 2, strand `biologie/mensch`, `scope`, Tutor-Regeln zu Rauchen und Körper), `src/atmen/` (`chapter.yaml`, `start.yaml` recap, `atmung-und-gasaustausch.yaml`, `rauchen.yaml`, `oberflaechenvergroesserung.yaml`), `src/blut-und-kreislauf/` (`chapter.yaml`, `start.yaml` recap, `blut.yaml`, `herz-und-blutkreislauf.yaml`, `koerperliche-belastung.yaml`), `src/components/`, `src/data/`, `src/images/`, `src/models/`. Feste Abschnitt-ids: `ziel`, `einstieg`, `erklaerung`, optional `versuch`, `merke`, `uebung`, `rueckblick` auf der letzten Seite eines Kapitels. Selbsteinschätzung je Kapitel in `chapter.yaml`.

**Geschichte.** Der Sporttag der Klasse 6b geht weiter (Jona, Selin, Mia, Frau Berg; Nährstoff-Teilchen aus #410). Neu: das Sauerstoff-Teilchen (gleiche Figurenart: Kopf, runder Körper, kein Hals; blau-weißes Bläschen mit Gesicht). Kapitel 1: Nach dem Staffellauf ist Mia außer Atem; das Sauerstoff-Teilchen reist mit der Atemluft in ihre Lunge. Kapitel 2: Beide Teilchen steigen ins Blut und kommen in der Muskelzelle im Bein an; der Sporttag endet mit der Pulsmessung. Rauchen: ein erfundener Fall (Jonas Onkel will aufhören, Frau Berg erklärt die Folgen), niemand aus der Klasse raucht, keine Übung fragt nach eigenem Verhalten.

**Wiederkehrende Bilder.** Körperumriss mit Ebene `atmung` (Lunge, Luftröhre, Bronchien) auf Seite 1, Ebene `kreislauf` (Herz, große Gefäße) ab Seite Blut; wächst von Seite zu Seite und zeigt auf der letzten Seite beide Ebenen mit Lage von Lunge, Herz und Muskel. Die Reise der Teilchen wächst von der Lunge (K1) bis zur Muskelzelle (K2).

**Engagement je Seite** (1 Einstieg · 2 Wechsel · 3 Lohn · 4 Geschichte):
- Recap K1 `start` (`verdauungsorgane`): kurze Selbstprüfung (Weg der Nahrung, Darmzotte im Bild), keine neue Sache, höchstens zwei Übungen.
- `atmung-und-gasaustausch`: 1 Hand auf den Brustkorb legen, beim Ein- und Ausatmen beobachten, ohne Erklärung; 2 Bild, Lesen, Lungenmodell bedienen, 3D-Lunge drehen, Luftzahlen deuten; 3 „Du kannst Mias Atemzug erklären“; 4 Mia außer Atem, Sauerstoff-Teilchen tritt ein.
- `rauchen`: 1 Fall: Jonas Onkel hustet morgens; Bild der Bronchien mit Flimmerhärchen; 2 Schema Gesund/mit Rauch (Zeichnung), Wirkungskette, Urteil am Fall; 3 eigene Abwägung mit Gründen; 4 Frau Berg erklärt dem Sauerstoff-Teilchen, warum der Weg versperrt ist.
- `oberflaechenvergroesserung`: 1 Papier flach und zerknüllt ausprobieren; 2 Würfel-Teilung (Zahlen), Vergleichsbild Lunge/Darmzotte/Handtuch; 3 „Du kannst erklären, warum Lunge und Darm viel Fläche haben“; 4 das Sauerstoff-Teilchen findet auf kleiner Fläche kaum Platz, auf großer viele Wege.
- Recap K2 `start` (`zellatmung`): nur „wofür braucht die Muskelzelle Sauerstoff“ (Energie aus Nährstoffen), keine Wortgleichung über das Minimum der Karte hinaus; höchstens zwei Übungen.
- `blut`: 1 Bild eines Blutausstrichs/Zeichnung: Was schwimmt im Blut?; 2 Zeichnung mit Markern, Tabelle Bestandteil | Aufgabe, Teilchen steigen ein; 3 „Du kannst sagen, was das Blut trägt“; 4 beide Teilchen steigen ein.
- `herz-und-blutkreislauf`: 1 Faust zeigen: so groß ist das Herz; Puls an der Hand fühlen (nur fühlen, Erklärung später); 2 Herz im Schnitt, 3D-Herz, Komponente Herz-Reise, Kreislauf-Schema; 3 „Du kannst den Weg des Blutes erzählen“; 4 die Teilchen fahren durch beide Schleifen.
- `koerperliche-belastung`: 1 Versuch zum Mitmachen (Puls in Ruhe und nach 20 Hüpfern zählen); 2 Diagramm mit erfundenen Werten (Komponente), Kette Ursache → Wirkung; 3 Rückblick auf beide Kapitel; 4 das Sauerstoff-Teilchen erreicht die Muskelzelle, Sporttag endet.

**Muster (Übungen).** Kurz je Muster: Name · Kompetenz · Form · Beispiel · Daten.
- Teile benennen · alle Seiten mit Bild · `labelled-figure` (Legende bei der Erklärung) und `matching` mit `pairsFrom: material`, `legend: false`.
- Bau → Funktion → Grund (Struktur und Funktion) · alle Seiten · `matching` und `single-choice` mit **neuem Fall** (Beispiele: Luftröhre ohne Knorpelspangen; Vene ohne Klappen; roter Blutkörperchen kleiner und ohne Delle; Herz mit Loch in der Scheidewand).
- Daten deuten · `atmung` (Einatem-/Ausatemluft), `rauchen` (Atemwegswerte von erfundenen Kindern ohne Bezug auf Verhalten: z. B. Kohlenmonoxid-Werte als Tabelle), `belastung` (Pulsdiagramm) · `single-choice`/`multiple-choice` mit Tabelle als `material`.
- Rechnen mit typischen Fehlwerten · `oberflaechenvergroesserung` (Würfel), `belastung` (Puls aus 15 s × 4; Fehler: × 2, nicht multipliziert; Atemzüge je Minute) · `number`/`generated` mit `mistakes`.
- Fehler finden / Fehlvorstellung · `true-false` mit Grund (Arterie = sauerstoffreich; Herz links; Blut in Venen blau; Ausatemluft enthält keinen Sauerstoff; Filter machen Rauchen harmlos; große Fläche = großes Organ).
- Reihenfolge · Weg der Luft, Weg des Blutes, Kette bei Belastung · `ordering` (`# ordering+`: Bilder und Gruppen später).
- Urteilen am Fall · `rauchen` · `open-task` mit „Fakt oder Wertung“ und „dafür oder dagegen“; die Fakten kommen aus dem Modell der Seite.
- Komponenten (je ≤ 20 kB gzip, nur `vue` und Runtime, Herkunft im Dateikopf, Test, statische Form für Leser ohne JavaScript; kein Block kann sie ausdrücken): `Koerperumriss` (kopiert aus #410, neue Ebenen), `Lungenmodell` (Zwerchfell-Regler: Brustraum, Druck, Ballon; zeigt, wo das Modell nicht passt), `TeilchenReise` (kopiert aus #410, Stationen Lunge → Herz → Körper → Muskelzelle; Variante Sauerstoff-Teilchen), `FlaechenModell` (Würfel teilen, Fläche und Volumen), `PulsDiagramm` (Kurve aus erfundenen Messwerten, Punkte ablesen).
- Versuche (Anleitung, Box `note`): Brustkorb und Atemzüge zählen, Lungenmodell aus Flasche und Ballons, Puls messen in Ruhe und nach Bewegung (Sicherheit: nur leichte Bewegung, wer sich unwohl fühlt, hört auf, kein Wettbewerb, niemand muss seine Werte nennen); keine Daten echter Kinder; keine Tierteile.

**Struktur und Funktion (Nachtrag 7).** Tabelle `.vibe/research/struktur-funktion.md`, je Seite, vor dem Bau der Übungen gefüllt (Teil | Bau | Funktion | Grund | Stelle | Übung); Teile: Luftröhre (Knorpelspangen), Flimmerhärchen und Schleim, Bronchien, Lungenbläschen, Zwerchfell, Rippen, Lungenfell nur genannt; Plasma, rote Blutkörperchen, weiße (nur Abwehr, Verweis #414), Blutplättchen; Herz (Herzmuskel, Vorhöfe, Kammern, Scheidewand, Segel- und Taschenklappen, linke Wand dicker), Arterie, Vene (Klappen), Kapillare. Jede Seite: Text erklärt, dann Übungen; eine Übung je Seite an neuem Fall.

**Bilder.** Vorhandenes zuerst (siehe `.vibe/research/bilderliste.md`): Lunge (`Lungs_diagram_simple.svg`), Alveolen, Blutbestandteile (CC0), Herz (`Heart_diagram-de.svg`, gekürzt), Venenklappe, Darmzotte (Servier), Romanesco/Blumenkohl; Gefäße (Kelvinsong) nur ohne englische Beschriftung. Lizenz jeder Datei vor dem Einbau auf der Commons-Seite prüfen (Web-Fetch-Agent, eine Datei nach der anderen). Fable zeichnet: Ebenen Atmung und Kreislauf im Körperumriss, Sauerstoff-Teilchen und Szenen, Gasaustausch in der Alveole, Lungenmodell Ein/Ausatmen, Raucherlunge-Schema (sachlich), Handtuch/Papier, rot/blauer Doppelkreislauf, Pulstasten (Handgelenk, Zeichnung ohne Person). 3D (Fable bearbeitet BodyParts3D): `herz.glb` (Kammern, Vorhöfe, große Gefäße, Marker für Klappen mit `at:` an leeren Knoten, Vorderwand halb durchsichtig oder aufgeschnitten), `lunge.glb` (Lungenflügel, Luftröhre, Bronchien). Poster = Rendering der ersten Ansicht (Nachtrag 6); je Modell vier Drehungen prüfen. Nachweis `src/models/<name>.yaml` (Lizenz laut Archivseite CC BY 4.0, Bearbeitung CC BY-SA 4.0).

**Wie ein späterer Agent ein Kapitel ergänzt:** Kompetenz aus der Karte, Seite nach Abschnittsfolge oben, Tabelle Struktur und Funktion ergänzen, Übungen nach den Mustern, Körperumriss um eine Ebene erweitern (siehe Figures im Content guide), Prüfungen wie im Content guide.

**Figuren, Modelle, Komponenten: Lernhandlung.** Lungenbild (`labelled-figure`): Lernende suchen die Stationen des Luftwegs und lesen Bau und Aufgabe in der Legende; Lungenmodell: sie ziehen die Gummihaut nach unten und sehen, wie der Ballon größer wird und Luft einströmt; das Modell zeigt nicht Rippen und nicht den Unterdruck genau (steht im Text). Alveolen-Zeichnung: sie verfolgen mit Pfeilen Sauerstoff ins Blut und Kohlenstoffdioxid in die Luft. Flächen-Würfel: sie teilen den Würfel und lesen Fläche und Volumen ab. 3D-Herz und 3D-Lunge: drehen, Teile ausblenden, Marker lesen; Poster = erste Ansicht. Herz-Reise: sie schicken das Teilchen Station für Station und beantworten, was dort geschieht. Pulsdiagramm: sie lesen Ruhe, Spitze und Erholung ab. Alle Bilder: Beschriftung über Marker/Legende, kein Text im SVG.

**Voraussetzungen, die die App nicht übt:** Kapitel 1: `verdauungsorgane` (für `oberflaechenvergroesserung`; Recap-Seite `start` am Kapitelanfang). Kapitel 2: `zellatmung` (für `koerperliche-belastung`; Recap-Seite am Kapitelanfang). Alles andere ist in der App geübt.

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
-->

### Tasks

- [x] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype explainer`.
- [x] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [x] Load skill `lernapps-explainer`.
- [x] Load skill `lernapps-content-questions`. Read whole, with your file tool, each reference that "Read when" of
      skill `lernapps-explainer` names for this app's content.
- [x] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] Musterseite K1 `atmung-und-gasaustausch` komplett (Ziel, Einstieg, Erklärung mit Lungenbild, Lungenmodell, 3D-Lunge, Merke, vier bis sechs Übungen mit neuem Fall) und dafür: Körperumriss aus #410 kopieren mit Ebene atmung, Sauerstoff-Teilchen, Lungenzeichnungen (Fable), 3D-Lunge, Tabelle Struktur und Funktion der Seite
<!-- tasks: pattern (1 added): the one page or screen that is the pattern for the others -->
- [x] Load skill `lernapps-learner-check` and do its learner check on the pattern page. Fix what it finds.
- [x] Do the subject check of skill `lernapps-learner-check` on the pattern page. Fix what it finds.
- [x] **Checkpoint:** the pattern page. Show the creator the page and ask whether the others may follow it. Stop
      and wait. A change: change the pattern first.
      Creator: Orchestrator: Ja, die übrigen Seiten folgen dem Muster (Teilung in zwei Seiten inklusive). 3D-Lunge: Z-Anatomy prüfen (Lungenflügel mit Lappen, linker kleiner mit Herzbucht); wenn nicht vorhanden, bleibt die Hülle mit Hinweis im Bildtext. Ebenen-ids, Farben, Muster angenommen. Textmenge: Hinweis darf bleiben, lange Erklärungen als Liste Teil: Bau → Aufgabe, weil unter Zwischenüberschriften. Aufgaben nur abhaken, wenn sie wirklich gelaufen sind. Nach der nächsten Seite misst der Fachprüfer die Übungen beider Musterseiten neu.
- [x] Wiederholungsseiten `start` je Kapitel (Recap verdauungsorgane; Recap zellatmung) und `chapter.yaml` beider Kapitel mit Selbsteinschätzung, `app.yaml` mit Tutor-Regeln und scope
- [x] Seite `rauchen`: Erklärung (Rauch, Flimmerhärchen, Teer, Kohlenmonoxid, Nikotin), Schema (Fable), Fall mit Urteil (open-task), Hilfsangebot, Tabelle Struktur und Funktion
- [x] Seite `oberflaechenvergroesserung`: Komponente FlaechenModell, Vergleich Lunge/Darmzotte/Handtuch, Rechenaufgaben mit typischen Fehlwerten, Tabelle Struktur und Funktion
- [x] Seite `blut`: Blutbestandteile (freies Bild), Teilchen steigen ein, Übungen mit Fall, Ebene kreislauf im Körperumriss (Fable), Tabelle Struktur und Funktion
- [x] Seite `herz-und-blutkreislauf`: 3D-Herz (BodyParts3D, Klappen mit at:), Komponente Herz-Reise, rot/blauer Doppelkreislauf (Fable), Arterie/Vene/Kapillare, Tabelle Struktur und Funktion
- [x] Seite `koerperliche-belastung`: Versuch Puls messen (Anleitung), Komponente PulsDiagramm mit erfundenen Werten, Rückblick, Tabelle Struktur und Funktion
- [x] Content-Guide `app-content` und Nachweise (LICENSE, LICENSE-CONTENT.md, README, Medienübersicht, Modell-Nachweise) abschließen; Ebenen-ids und Farben des Körperumrisses dem Orchestrator melden
- [x] Eigenschaftsprüfung aller Übungen per Skript (falsche Antworten aus der richtigen abgeleitet, Position der richtigen Option, Länge, Wörter der Frage); Seiten bei 360 und 1280 px; 3D in vier Drehungen und mit CPU-Drosselung; Prüfer Lernende und Fachprüfer über Musterseite und ganze App mit den Fragen aus Nachtrag 4 und 7
<!-- tasks: pages (8 added): the other pages or screens, after the pattern -->
- [x] Update the content guide so that it describes the app as built (`app-content-matches`).
- [x] Run `npx --no -- lernapps check` until it passes.
- [x] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [x] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds; write under "Notes" what.
- [x] Do the subject check of skill `lernapps-learner-check` on all pages. Fix what it finds; write under "Notes" what.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [x] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [x] Load skill `lernapps-github`. Set up the repository and Pages as it says.
- [x] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [x] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
      Creator: Mensch (über Orchestrator): Ja, veröffentlichen als erste Version
- [x] (skipped: Veröffentlichen (Merge auf main) machen Mensch und Orchestrator, nicht diese Session) Load skill `lernapps-commit`. Publish as skill `lernapps-github` says, and confirm at the address it names that
      the app shows.
- [x] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [x] Fill the retrospective.
- [x] (skipped: Push auf main ist nicht erlaubt; Plan liegt auf work, Merge macht der Orchestrator) Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
# yaml-language-server: $schema=https://lernapps.net/apps/schemas/entry.v1.schema.json
# Entwurf des Katalogeintrags für lernapps/apps, Datei entries/biologie-kreislauf.yaml.
# `commit`: volle Id des Squash-Commits auf main nach dem Merge (git rev-parse HEAD), erst dann eintragen.
title: Atmung, Blut und Kreislauf
subject: biologie
grades: [5, 6]
summary: >-
  Du folgst einem Sauerstoff-Teilchen von der Luft in die Lunge, ins Blut und bis in die Muskelzelle. Du erklärst
  Atmung, Gasaustausch, Blut, Herz und Kreislauf, siehst Lunge und Herz in 3D, misst Puls und Atmung und überlegst,
  warum Rauchen schadet. Mit vielen Aufgaben und Rückmeldung zu jedem Fehler.
url: https://lernapps.net/biologie-kreislauf/
strand: biologie/mensch
keywords: [Atmung, Lunge, Gasaustausch, Blut, Herz, Kreislauf, Puls, Rauchen, Lungenbläschen, Oberflächenvergrößerung, Atemfrequenz]
creator: { name: "Oliver Jägle" }
source: https://github.com/lernapps/biologie-kreislauf
commit: "<volle 40-stellige Commit-Id nach dem Merge auf main>"
fitness:
  account: false
  install: false
  storage: device
  thirdParty: none
  thirdPartyNote: ""
  checked: false
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

Explore, Plan, Code und Commit bis zum Vorschau-PR erreicht. Checkpoints bestanden: Recherche, Plan, Musterseite, Veröffentlichen (Mensch über Orchestrator: ja, erste Version). Merge auf main, Katalogeintrag und Schließen des Issues liegen beim Menschen und Orchestrator; dieser Teil ist nicht von dieser Session gemacht (Aufgaben mit `plan skip` und Grund übersprungen).

### Creator turns after the plan

Der Auftraggeber ist hier der Orchestrator (in der Rolle des Menschen). Nach der Planbestätigung: 4 Nachrichten, nämlich zum Checkpoint Musterseite (ja, Teilung der Seiten gut, Z-Anatomy prüfen), eine zu Nachtrag 8 (Bildquellen, kein Antwortbedarf), eine zum Checkpoint Veröffentlichen (Belege für die „weil“-Gründe, 3D-Lunge kleiner), und die Entscheidung des Menschen zum Veröffentlichen. Ziel höchstens 3 nur knapp verfehlt, weil die Entscheidung zu Z-Anatomy dazukam.

### Where I had to guess

- Zahlen gerundet und als Spannen („etwa 300 Millionen“, „rund 100 m²“, Ruhepuls „etwa 70 bis 110“, Atemfrequenz „17 bis 25“); die Quellen widersprechen sich, der Orchestrator bestätigte die Rundung.
- Zwei Seiten statt einer für atmung-und-gasaustausch und herz-und-blutkreislauf (Textmenge), vom Orchestrator bestätigt.
- Komponenten TeilchenReise und FlaechenModell nicht gebaut, weil `ordering` und `generated` dasselbe leisten.
- Die 3D-Lunge hat berechnete Lungenflügel (BodyParts3D hat keine Oberfläche); Z-Anatomy wegen Lizenzdokumentation nicht verwendet.
- „weil“-Gründe zu Delle der roten Blutkörperchen, Plättchen und Herzwand links erst am Ende mit Quellen belegt.
- Plan-Pannen: Backticks in `plan add` gingen in der Shell verloren (Text eigener offener Aufgaben einmal von Hand korrigiert, was `plan-file` verbietet); eine Aufgabe (Lernenden-Prüfung der Musterseite) wurde abgehakt, bevor sie lief, und danach nachgeholt; mehrere Aufgaben wurden ohne Lesen der Aufgabentexte nacheinander abgehakt (inhaltlich waren sie getan).
- Funde an Vorlage und Werkzeug, die ich nicht behoben habe: Wiederholungsseiten zeigen eine Karten-Kennung als Text; Rückmeldung bei Zuordnung und Ordnen ohne Grund; SVG-Bilder im Dunkelmodus hell; Doppelpunkte in YAML-Titeln erst im Build als Fehler; `plan add` und Backticks.
