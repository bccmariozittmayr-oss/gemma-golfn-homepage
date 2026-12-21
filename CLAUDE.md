# Projekt: Gemma Golfn Homepage

Website **gemma-golfn.at** (Golfschule, Toptracer, Pro Shop, BAR71, Golfpark Metzenhof). Statischer Eigenbau im Unterordner `prototype/`, **LIVE**.
Session-Start: zuerst `KOMPASS.md` (wo was liegt), letzte 5 Commits, **nicht** fragen „was willst du machen“. Global und Kunden-`CLAUDE.md` eine Ebene höher gelten
zusätzlich und gehen im Zweifel vor.

## Diese Seite ist LIVE: Regeln fürs Ausrollen

- **Ausgerollt wird per FTPS-Skript**, nicht über Git: `prototype/Werkzeuge/deploy_workshops_september_2026.py`. Ein Push auf GitHub ändert an der Live-Seite
  **nichts**, es gibt kein automatisches Deployment. Das Skript liest die Zugangsdaten aus der `.env` **im Projektordner** (eine Ebene über `prototype/`).
- **Vor jedem Ausrollen: Freigabe von Mario für genau diesen einen Vorgang.** Vorher sagen, welche Dateien hochgehen und wie man es rückgängig macht. Eine Freigabe
  gilt nie für den nächsten Vorgang mit.
- Nie blind überschreiben, erst den Stand am Server prüfen: Repo und Server können auseinanderlaufen, weil einzelne Dateien manuell hochgehen.

## Struktur: nicht flach machen

Das Git-Repo liegt auf **Projektordner-Ebene**, die Website bleibt in `prototype/`. `prototype/` darf **nicht** aufgelöst und der Inhalt nach oben gezogen werden: Die
Deploy-Skripte finden `.env` und Pfade über die Verzeichnistiefe (`parents[4]`). Eine reine Umbenennung `prototype/` → `site/` wäre unkritisch.

## Was nicht im Git liegt

CI-Material (Logos, Schriften, Druckvorlagen) und die alte WordPress-Sicherung liegen **bewusst in keinem Repo** (Mario 30.08.2026), gesichert unter
`13 Claude Sicherung/Claude Code/gemma-golfn/`. Ebenfalls ausgeschlossen: Videos (`*.mp4`), generierte Hero-Bilder, `Werkzeuge/output/`.

## Zwei .env-Dateien

- `.env` im Projektordner: Hetzner-FTPS-Zugang fürs Ausrollen
- `prototype/Werkzeuge/.env`: Gemini-API für die Grafikerzeugung

Beide sind über `.gitignore` doppelt ausgeschlossen. **Inhalte nie anzeigen, nie ins Git, nie nach OneDrive.** Vorlagen ohne Werte: `.env.example`.

## Einfach halten

Statische Seite, keine Datenbank, kein Framework. So bleibt es: Die Seite muss auch in zwei Jahren ohne Einarbeitung änderbar sein.
