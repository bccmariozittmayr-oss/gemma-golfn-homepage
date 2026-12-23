# CHANGELOG — Gemma Golfn Homepage

Neueste Einträge oben. Details stehen in der Git-Historie (`git log`);
hier steht nur, was fachlich wichtig war.

## 2026-12-23 — Shop am 7. und 8.1. von 10 bis 16 Uhr (LIVE)

- Bisher Do 14–19 und Fr 11–18 (Mail Markus 04.12.2026). Neu 27.12. bis 8.1. täglich 10–16 Uhr außer 1.1. (Markus und Mario 23.12.2026).
- Rückweg: `deploy_startseite.py --basis f27c258 --zurueck`.

## 2026-12-22 — Workshop-Preise und Playing Lesson (LIVE)

- Florian 22.12.2026: Pitchen/Bunker, Langes Spiel, Driver 49 €; „Spielen am Platz“ heißt Playing Lesson (18 Loch, ca. 4 h, 129 € p.P., max. 3).
- Übersicht und FAQ „ab € 49,-“; Putten & Chippen bleibt 50 €, bis Florian den Preis nennt.
- Freigabe Mario 22.12.2026 (Klick). Rückweg: `deploy_startseite.py --basis fbd76b2 --zurueck`.

## 2026-12-21 — Workshops 1,5 statt 2 Stunden (LIVE)

- 7 Stellen der Startseite, Preis bleibt 50 € (Armin 28.09.2026, Freigabe Mario 21.12.2026). „Spielen am Platz“ bleibt vorerst 2h, Frage an Florian.
- Rückweg: `deploy_startseite.py --basis 1e1a897 --zurueck`.

## 2026-12-21 — Kurspreis 149 € und alte Weiterleitungen (LIVE)

- Platzerlaubniskurs an vier Stellen 149 € inkl. Mitgliedschaft statt „ab € 99,-“ (Florian 19.12.2026: 99 € Kurs + 50 € Mitgliedschaft).
- `.htaccess`: 9 Weiterleitungen auf Abschnitte (z. B. /golfschule/) endeten auf 404, Zusatz `NE` ergänzt.
- Freigabe Mario 21.12.2026 (Klick). Merge 518ec27, ausgerollt mit `prototype/Werkzeuge/deploy_startseite.py` (vergleicht vorher den
  Serverstand, prüft danach, geht bei Fehler selbst zurück; sicherer als `deploy_index.py`). Rückweg: `--basis 5ee392e --zurueck`.

## 2026-12-04 — Öffnungszeiten Weihnachten & Jahreswechsel (LIVE)

- Karte „Shop & Sekretariat“: Block „Weihnachten & Jahreswechsel“ (23.12. 10–16 · 24.–26.12. zu · 27.–31.12. 10–16 · 1.1. zu · 2.–6.1. 10–16 ·
  7.1. 14–19 · 8.1. 11–18 · 9.–10.1. zu), `data-bis="2027-01-10"` → ab 11.01. automatisch weg. Label der Dauerzeiten jetzt „Regulär“.
- Quelle: Mail Markus (Sekretariat Metzenhof, im Auftrag Florian) 04.12.2026. Freigabe Mario 04.12.2026 (Klick). Merge 17ab60b,
  `deploy_index.py --echt`, Live-Stand vorher = master (geprüft), live nachgeprüft. Toptracer-Boxen/BAR71 (08–21) unverändert.

## 2026-12-04 — Touchkey-Aufladebonus nur noch bis 08.01.2027 (LIVE)

- Kachel „Touchkey-Aufladebonus“: Ende 28.02. → 08.01.2027, Text beginnt mit „Nur noch bis 8. Jänner 2027!“. Ab 01.03.2027 (Saisonbeginn)
  startet der Bonus laut Florian wieder → dann neue Kachel.
- Quelle: Florians Mail 04.12.2026. Freigabe Mario 04.12.2026 (Klick). Ausgerollt mit `deploy_aktionen.py --echt`; Live-Stand vorher = Git f7a0557
  (inhaltlich geprüft), live nachgeprüft.
- Offen: Preistabelle Golfschule ab 11.01.2027 (25 Min. € 49/54, 50 Min. € 89/94) – Blockpreise ab 11.01. fehlen noch (Rückfrage Florian).

## 2026-11-18 — Aktion SiSiSi Bowls in der BAR71 (LIVE)

- Kachel „SiSiSi Bowls in der BAR71“ unter „Das läuft gerade“, sichtbar 18.11.–02.12.2026, danach automatisch ausgeblendet.
  Video `videos/sisisi-bowls.mp4` (720×720, 19 s, ohne Ton, Bowl-Karussell mit Preisen) + Standbild 1080×1080; Knopf „Zur BAR71“.
- Quelle/Bau: `marketing/bar71-sisisi/flo-video/bau_homepage_1x1.py`. Auftrag Mario 18.11.2026 („für die nächsten 14 Tage und dann
  wieder automatisch rausnehmen“).
- Ausgerollt mit `deploy_datei.py` (Video) und `deploy_aktionen.py --echt`; Live-Stand vorher = Git geprüft.
  Rückweg: `expires` auf vergangenes Datum, neu ausrollen.

## 2026-11-12 — Aktion Charity-Weihnachtsmarkt Metzenhof (LIVE)

- Kachel „Charity-Weihnachtsmarkt am Metzenhof“ unter „Das läuft gerade“, sichtbar 12.11.–21.11.2026,
  danach automatisch ausgeblendet. Bild 1080×1080 + Video `videos/weihnachtsmarkt.mp4` (720×720, ohne Ton)
  aus dem unveränderten Flyer; Knopf „Tisch reservieren“ → Mail an golf@metzenhof.at.
- Quelle/Bau: `marketing/social-media/2026-11-12_charity-weihnachtsmarkt/bau.py homepage`. Freigabe Mario 12.11.2026.
- Ausgerollt mit `deploy_datei.py` (Video) und `deploy_aktionen.py --echt`; Live-Stand vorher = Git geprüft.
  Rückweg: `expires` auf vergangenes Datum, neu ausrollen.

## 2026-09-28 — Team-Bereich mit neuen Fotos (Zweig `team-fotos-2026-09`, noch nicht live)

- Alle Mitarbeiterfotos gegen die neuen Aufnahmen getauscht. Bilder liegen
  jetzt lokal in `prototype/team/` statt auf den alten WordPress-Uploads.
  Einheitlich 4:5, 360×450 px (doppelte Anzeigegröße für scharfe Displays),
  je ca. 20 KB, ohne Metadaten. Auch die zwei Bilder bei „Unsere
  Professionals" (Golfschule) nutzen jetzt die neuen Fotos.
- Gruppenfoto neu über den Einzelkarten (1600 px und 800 px fürs Handy).
- Melanie Leitner entfernt, Hermann Rohm aufgenommen (Titel vorläufig
  „Allround-Pro").
- Maskottchen Spike (Flos Hund) als eigene Karte, lokal freigestellt (rembg,
  kein Cloud-Dienst, nichts dazuerfunden).
- Handy-Ansicht der Teamkarten: Name und Funktion stehen jetzt untereinander
  statt in zwei schmalen Spalten nebeneinander.

## 2026-08-30 — Projektstruktur auf Hausstandard gebracht

- Git-Repo von `prototype/` auf Projektordner-Ebene gezogen. Nur der
  `.git`-Ordner wurde verschoben, keine Website-Datei angefasst. Historie
  vollständig erhalten (`git log --follow` für einzelne Dateien).
- Projektordner aus dem BCC-Zentrale-Repo ausgetragen — er lag vorher in
  zwei Repos gleichzeitig, `git status` zeigte deshalb den falschen Stand.
- CI-Material (49 MB) und alte WordPress-Sicherung (58 MB) aus dem Git
  genommen. Liegen weiter auf der Platte und in der OneDrive-Sicherung.
- `CLAUDE.md`, `AGENTS.md`, `STATUS.md`, `CHANGELOG.md` erstmals angelegt —
  fehlten bisher komplett. KOMPASS korrigiert (behauptete fälschlich, es gebe
  keine `.env`; es gibt zwei).
- Vollständige OneDrive-Sicherung vor dem Umbau: 384 Dateien, 172 MB.

## 2026-08-24 — Workshops September, Flyer-Werkzeug v2

- Workshop-Sujets September 2026 ausgerollt
- Flyer-Werkzeug auf Originalfoto und Originallogo umgestellt
- Cache-Buster für Aktionsbilder (Browser zeigte bei gleichem Dateinamen
  das alte Bild)
- Deploy-Skript und Social-Bilder ergänzt

## Davor

Siehe `git log`. Die neue statische Seite löste die alte WordPress-Seite ab;
deren Sicherung liegt in `backup-alte-homepage/` (nicht mehr im Git).
