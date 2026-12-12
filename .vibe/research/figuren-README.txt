Figuren und Szenen: Der Sporttag der Klasse 6b
================================================
Eigene Zeichnungen, von Hand als SVG. Lizenz: CC BY-SA 4.0, Urheber Oliver Jägle.
Das Lizenzzeichen ist NICHT im Bild; unten rechts (x 605-640, y 305-340) ist dafür frei.
Alle Dateien: viewBox 0 0 640 340, <title> auf Deutsch, kein Text, kein Skript, keine externen Verweise.

Dateien
-------
figuren-blatt.svg      5,5 kB  alle Figuren nebeneinander, Hintergrund #f4efe2
szene-sporttag.svg     7,3 kB  Sportplatz, für die Seite "Skelett"
szene-pausenbrot.svg   7,1 kB  Schulhof mit Bank, für Kapitel 2 (Verdauung)
szene-kiosk.svg        9,4 kB  Pausenkiosk, für Kapitel 3
preview/*.png                  Kontrollbilder, je Datei 360 und 1280 px breit
README.txt                     diese Datei

Figuren (in jeder Datei gleich in <defs>, Aufruf mit <use href="#id" transform="translate(x,y) scale(s)">)
-------
Maße bei scale 1: 100 breit, 180 hoch; Körperunterkante bei y = 176 (Selins Zopf reicht bis x = 101).
Umriss überall #333, Stärke 2.

kind-jona      Jona, Junge: kurze dunkelblonde Haare (#a9843c) mit Pony, helle Haut (#f3d2b3), grünes Sportshirt (#2f9e5b).
kind-selin     Selin, Mädchen: lange schwarze Haare (#222), Zopf als Oval rechts am Kopf mit gelbem Haargummi (#f2d24b), mittlere Haut (#d9a67a), oranges Shirt (#e8782e).
kind-mia       Mia, Mädchen: kurze rote Locken (#c8452a), blaugrünes Stirnband (#2a8f9d), drei Sommersprossen (#a85a2a), helle Haut (#f6dcc3), gelbes Shirt (#e8c21f).
lehrerin-berg  Frau Berg, Lehrerin: kurze graue Haare (#c4c4c4), runde Brille, dunkle Haut (#8a5a3c), dunkelblaue Trainingsjacke (#2c4a7c) mit hellem Reißverschluss, Trillerpfeife (#e9e9e9) am gelben Band (#f2d24b); immer 1,15-mal so groß wie die Kinder.
teilchen       Nährstoff-Teilchen: goldbraune Brotkrume (#d9a441, Poren #b07c22), 36 breit, 32 hoch, zwei Punktaugen, Lächeln.
pylon          nur in szene-sporttag.svg: orange Pylone (#f07a1c), Ursprung unten Mitte.

Lage der Figuren je Datei: translate(x,y) scale
-------
figuren-blatt.svg     lehrerin-berg (30,97.6) 1.15 | kind-jona (175,124) 1 | kind-selin (300,124) 1 | kind-mia (425,124) 1 | teilchen (550,266) 1
szene-sporttag.svg    lehrerin-berg (66,160) .92 | kind-jona (210,181) .8 | kind-selin (326,181) .8 | kind-mia (442,181) .8 | kein Teilchen
szene-pausenbrot.svg  kind-jona (124,166) .88 | kind-selin (330,174) .84 | kind-mia (455,174) .84 | teilchen (238,184) 1.25 (schaut oben aus dem Brot; Brot x 222-298, y 222-274)
szene-kiosk.svg       lehrerin-berg (26,160) .92 | kind-selin (250,181) .8 | kind-mia (400,181) .8 | kein Teilchen

Hintergrundfarben hinter den Figuren
-------
Sporttag: heller Sandplatz #efe6c8 (Laufbahn #cf6a45, Rasen #7cc05f dahinter)
Pausenbrot: Hofpflaster #dcd8cd, Wand #f3e4c6, Bank #a9713f / #c08850
Kiosk: Thekenfront #a87848, Thekenplatte #d6a868, Wand #f3e4c6, Boden #dcd8cd

Prüfung
-------
Gerendert mit Playwright/Chromium (globales Paket; das Paket im Projekt, Version 1.65.2, findet den installierten Browser nicht).
Bekannte Schwächen: siehe Abschlussbericht (Selins Shirt vor der Holztheke flächig kontrastarm, Sommersprossen bei 360 px kaum sichtbar).
