# Auftrag: lernapps/apps#411

> Abschrift des Issues vom 2026-12-08. Bei Abweichung gilt das Issue; die gemeinsamen Regeln in .epic/regeln.md gehen dem Issue vor.

## Explainer Biologie: Atmung, Blut und Kreislauf

> Bauauftrag für einen Explainer im Fach Biologie. Er ist fertig entworfen und kann ohne Rückfrage umgesetzt werden.

**Leitidee:** Ich verstehe, wie Luft in die Lunge und Sauerstoff ins Blut kommt, wie das Blut mit dem Herzen Sauerstoff und Nährstoffe zu jeder Zelle bringt, warum Rauchen schadet und wie der Körper auf Anstrengung reagiert.

| | |
|---|---|
| Explainer | Strang-App `biologie/mensch` (Strang „Der Mensch als Lebewesen“) |
| Stufen | 5-6 |
| Kapitel · Bausteine | 2 · 6 |

## Didaktik
Der **Körperumriss** aus #410 wird weitergezeichnet: Lunge, dann Herz und Gefäße. Eine zweite **Figur**, ein Sauerstoff-Teilchen aus der Luft, reist durch den Körper; im Blut trifft es das Nährstoff-Teilchen aus #410, am Ende kommen beide in der Muskelzelle an. Messen am eigenen Körper (Atemfrequenz, Puls) und Funktionsmodelle (Lungenmodell, Herz als Pumpe).

## Abgrenzung
Hier geht es um Atmung, Blut, Herz und Kreislauf. Nicht hier: Ernährung und Verdauung (#410), die Zellatmung als Vorgang in der Zelle (#405; hier nur, wofür die Muskelzelle Sauerstoff braucht), Sucht als Vorgang im Gehirn (#412; Rauchen steht hier als Schaden an Lunge und Kreislauf), die Abwehr im Blut (#414).

## Kapitel

### 1 · Atmen und Gasaustausch (5-6)
Ich kann den Weg der Atemluft und den Gasaustausch in den Lungenbläschen erklären, das Prinzip der Oberflächenvergrößerung an Lunge und Darm zeigen und begründen, warum Rauchen schadet.

*Führt die zweite Figur ein: das Sauerstoff-Teilchen. Der Körperumriss aus #410 bekommt die Lunge. Ein Lungenmodell (Glocke mit Luftballons) zeigt das Ein- und Ausatmen. Lungenbläschen und Darmzotten (aus #410) werden nebeneinandergestellt: Viel Fläche auf wenig Raum ist ein Prinzip (zerknülltes Papier, Handtuch). Rauchen als Fall: Was der Rauch im Modell anrichtet.*

Bausteine: [Atmung und Gasaustausch](https://lernapps.net/apps/map/biologie/c/atmung-und-gasaustausch/) · [Oberflächenvergrößerung](https://lernapps.net/apps/map/biologie/c/oberflaechenvergroesserung/) · [Rauchen](https://lernapps.net/apps/map/biologie/c/rauchen/)

### 2 · Blut, Herz und Kreislauf (5-6)
Ich kann die Aufgaben des Blutes und den Weg des Blutes durch Herz und Körper beschreiben und erklären, warum Puls und Atmung bei Belastung steigen.

*Greift beide Figuren auf: Sie steigen ins Blut und fahren mit dem Kreislauf (doppelter Kreislauf als zwei Schleifen, das Herz als zwei Pumpen) bis zur Muskelzelle, wo sie sich treffen. Puls und Atemfrequenz werden in Ruhe und nach Sport gemessen und als Diagramm ausgewertet.*

Bausteine: [Blut](https://lernapps.net/apps/map/biologie/c/blut/) · [Herz und Blutkreislauf](https://lernapps.net/apps/map/biologie/c/herz-und-blutkreislauf/) · [Puls und Atmung bei Belastung](https://lernapps.net/apps/map/biologie/c/koerperliche-belastung/)

## So gehst du vor
1. **Karte lesen:** [Lernlandkarte für Biologie](https://lernapps.net/apps/map/biologie/) und die Seiten der Bausteine oben. Die Karte sagt, worauf jeder Baustein aufbaut. Was ein Kapitel von außerhalb dieses Explainers braucht, wiederholst du am Anfang dieses Kapitels auf einer kompakten Sammel-Wiederholung (`recap` mit einer Liste von Bausteinen).
2. **Bauen:** ein Explainer im Format 2 mit `strand: biologie/mensch`, die Kapitel wie oben, jede Seite nennt ihre Bausteine. Folge den Skills von lernapps/tooling (`lernapps-app`, `lernapps-explainer`, `lernapps-explainer-design`). Wo und mit welchen Werkzeugen du baust, entscheidest du. Die Didaktik oben ist die Richtung; Kapitel darfst du anders schneiden, wenn es didaktisch besser wird, solange alle Bausteine geübt werden.
3. **Prüfen:** `lernapps check` ohne Fehler.
4. **Eintragen:** im Katalog von lernapps.net (Skill `lernapps-listing`), dann dieses Issue mit einem Link auf den Eintrag schließen.

Ändere die Lernlandkarte nicht. Fällt dir an ihr etwas auf, notiere es im Issue „Lernlandkarte: offene Prüfpunkte“ (Label `map-review`).

## Fertig, wenn
- Der Explainer ist gebaut und im Katalog eingetragen; seine Seiten üben alle 6 Bausteine.
- `lernapps check` meldet keine Fehler.
