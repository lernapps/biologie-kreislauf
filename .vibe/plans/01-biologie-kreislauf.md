---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks: never change a key or a value by hand.
archetype: explainer
phase: explore
prePushFailures: 0
failedChecks: {}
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
- [ ] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.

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

- [ ] Map the content as "Map the content" of skill `lernapps-explainer-design` says, and write the result under
      "Content method".
- [ ] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [ ] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [ ] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [ ] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [ ] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [ ] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.

### Content method

<!-- One line each: the patterns and where; the figures and how they are made; the data files; each component, what it
checks and what it cannot; how a later agent adds a chapter. It becomes the content guide in Code. -->
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
-->

### Tasks

- [ ] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype explainer`.
- [ ] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [ ] Load skill `lernapps-explainer`.
- [ ] Load skill `lernapps-content-questions`. Read whole, with your file tool, each reference that "Read when" of
      skill `lernapps-explainer` names for this app's content.
- [ ] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
<!-- tasks: pattern: the one page or screen that is the pattern for the others -->
- [ ] Load skill `lernapps-learner-check` and do its learner check on the pattern page. Fix what it finds.
- [ ] Do the subject check of skill `lernapps-learner-check` on the pattern page. Fix what it finds.
- [ ] **Checkpoint:** the pattern page. Show the creator the page and ask whether the others may follow it. Stop
      and wait. A change: change the pattern first.
<!-- tasks: pages: the other pages or screens, after the pattern -->
- [ ] Update the content guide so that it describes the app as built (`app-content-matches`).
- [ ] Run `npx --no -- lernapps check` until it passes.
- [ ] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [ ] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds; write under "Notes" what.
- [ ] Do the subject check of skill `lernapps-learner-check` on all pages. Fix what it finds; write under "Notes" what.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [ ] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [ ] Load skill `lernapps-github`. Set up the repository and Pages as it says.
- [ ] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [ ] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
- [ ] Load skill `lernapps-commit`. Publish as skill `lernapps-github` says, and confirm at the address it names that
      the app shows.
- [ ] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [ ] Fill the retrospective.
- [ ] Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

<!-- Last phase completed, checkpoints passed. E.g. "commit; confirmed, published". -->

### Creator turns after the plan

<!-- Number of creator messages after the confirmation, topic of each. Target: at most 3. -->

### Where I had to guess

<!-- Each gap in plan, skills, messages or answers, and your choice. "None" if none. -->
