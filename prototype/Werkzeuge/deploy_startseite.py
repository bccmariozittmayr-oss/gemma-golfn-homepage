# -*- coding: utf-8 -*-
"""Rollt genau zwei Dateien auf gemma-golfn.at aus: index.html und .htaccess (FTPS, Hetzner).

Nutzung (Ordner mit der .env angeben, falls die Arbeitskopie keine hat):
  python deploy_startseite.py --env "<Projektordner>/.env"            Probelauf: nur lesen und vergleichen
  python deploy_startseite.py --env "<Projektordner>/.env" --write    ausrollen
  python deploy_startseite.py --env "<Projektordner>/.env" --zurueck  Stand aus --basis wieder hochladen

Bricht ab, wenn der Server nicht genau dem Stand --basis (Standard origin/master) entspricht: nie blind ueberschreiben.
Nach dem Ausrollen werden Startseite und Weiterleitungen geprueft; stimmt etwas nicht, geht es automatisch zurueck.
"""
import argparse, io, subprocess, sys, urllib.request, urllib.error
from ftplib import FTP_TLS
from pathlib import Path

PROTO = Path(__file__).resolve().parent.parent
HOST, WEBROOT, SEITE = "www193.your-server.de", "public_html_backup_wordpress", "https://gemma-golfn.at"
DATEIEN = ["index.html", ".htaccess"]
WEITER = {"golfschule/": "#golfschule", "events/": "#events", "sponsoren/": "#sponsoren", "webshop/": "#shop", "toptracer/": "#toptracer"}

a = argparse.ArgumentParser(); a.add_argument("--env", default=str(PROTO.parent / ".env")); a.add_argument("--basis", default="origin/master")
a.add_argument("--write", action="store_true"); a.add_argument("--zurueck", action="store_true"); o = a.parse_args()
norm = lambda b: b.replace(b"\r\n", b"\n")
basis = {d: norm(subprocess.run(["git", "show", f"{o.basis}:prototype/{d}"], cwd=PROTO, capture_output=True, check=True).stdout) for d in DATEIEN}
neu = {d: norm((PROTO / d).read_bytes()) for d in DATEIEN}

env = dict(z.split("=", 1) for z in Path(o.env).read_text(encoding="utf-8-sig").splitlines() if "=" in z and not z.strip().startswith("#"))
ftp = FTP_TLS(HOST, timeout=60); ftp.login(env["HETZNER_USER"].strip(), env["HETZNER_PASSWORD"].strip()); ftp.prot_p(); ftp.cwd(WEBROOT)

def holen(d):
    b = io.BytesIO(); ftp.retrbinary("RETR " + d, b.write); return b.getvalue()
def legen(d, inhalt):   # zuerst unter Zwischennamen, dann umbenennen: Besucher sehen nie eine halbe Datei
    zw = d.lstrip(".") + ".neu-deploy"; ftp.storbinary("STOR " + zw, io.BytesIO(inhalt)); ftp.rename(zw, d)
    if holen(d) != inhalt: raise RuntimeError(d + ": Kontrolle nach dem Hochladen stimmt nicht")

class Ohne(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *x): return None
def abruf(pfad):
    try: r = urllib.request.build_opener(Ohne).open(f"{SEITE}/{pfad}", timeout=20); return r.status, "", r.read()
    except urllib.error.HTTPError as e: return e.code, e.headers.get("Location", ""), b""
def pruefen():
    f = []; s, _, inhalt = abruf("")
    if s != 200 or norm(inhalt) != neu["index.html"]: f.append(f"Startseite {s}, Inhalt gleich: {norm(inhalt) == neu['index.html']}")
    for p, z in WEITER.items():
        s, ziel, _ = abruf(p)
        if s != 301 or ziel != f"{SEITE}/{z}": f.append(f"/{p} -> {s} {ziel}")
    return f

live = {d: norm(holen(d)) for d in DATEIEN}
if o.zurueck:
    for d in DATEIEN: legen(d, basis[d])
    print("ZURUECKGESETZT auf", o.basis); ftp.quit(); sys.exit(0)
for d in DATEIEN: print(f"{d}: Server = {o.basis}: {live[d] == basis[d]} · Aenderung: {live[d] != neu[d]}")
if any(live[d] != basis[d] for d in DATEIEN): ftp.quit(); sys.exit("ABBRUCH: Server weicht ab, nichts veraendert.")
if not o.write: ftp.quit(); print("PROBELAUF, nichts veraendert."); sys.exit(0)
try:
    for d in DATEIEN: legen(d, neu[d]); print("  ausgerollt:", d)
    fehler = pruefen()
except Exception as e: fehler = [repr(e)]
if fehler:
    for d in DATEIEN: legen(d, live[d])
    ftp.quit(); sys.exit("ZURUECKGESETZT, Pruefung fehlgeschlagen: " + "; ".join(fehler))
ftp.quit(); print("FERTIG: Startseite und", len(WEITER), "Weiterleitungen in Ordnung.")
