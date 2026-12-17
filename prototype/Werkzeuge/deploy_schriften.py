"""Schriften vom eigenen Server statt Google Fonts ausrollen (17.12.2026): fonts/ und 6 Seiten nach gemma-golfn.at.
  python deploy_schriften.py            Probelauf: zeigt nur die Liste, verbindet sich nicht
  python deploy_schriften.py --echt     prueft zuerst, ob jede Live-Seite dem Stand in VORHER entspricht (sonst Abbruch),
                                        laedt dann zuerst die Schriften, danach die Seiten
  python deploy_schriften.py --zurueck  Rueckweg: spielt die 6 Seiten aus VORHER wieder ein (fonts/ bleibt liegen, stoert nicht)
Nur nach Marios Freigabe. Zugangsdaten aus ../../.env, werden nie ausgegeben."""
import io, subprocess, sys
from ftplib import FTP_TLS
from pathlib import Path

VORHER = "4fa6e9e"   # Stand auf master, der live sein muss
PROTO = Path(__file__).resolve().parent.parent
SEITEN = ["agb.html", "barrierefreiheit.html", "datenschutz.html", "impressum.html", "range-ordnung.html", "index.html"]
norm = lambda b: b.replace(b"\r\n", b"\n")


def alt(name):
    return subprocess.run(["git", "show", f"{VORHER}:prototype/{name}"], cwd=PROTO, check=True, capture_output=True).stdout


def verbinden():
    env = {}
    for z in (PROTO.parent / ".env").read_text(encoding="utf-8-sig").splitlines():
        if "=" in z and not z.strip().startswith("#"):
            k, v = z.split("=", 1); env[k.strip()] = v.strip()
    ftp = FTP_TLS("www193.your-server.de", timeout=60)
    ftp.login(env["HETZNER_USER"], env["HETZNER_PASSWORD"]); ftp.prot_p(); ftp.cwd("public_html_backup_wordpress")
    return ftp


def holen(ftp, name):
    teile = []; ftp.retrbinary(f"RETR {name}", teile.append); return b"".join(teile)


def ausrollen(ftp, zurueck=False):
    neu = {n: (PROTO / n).read_bytes() for n in SEITEN}
    if zurueck:
        for n in SEITEN: ftp.storbinary(f"STOR {n}", io.BytesIO(alt(n))); print("zurueck:", n)
        return
    for n in SEITEN:
        if norm(holen(ftp, n)) not in (norm(alt(n)), norm(neu[n])):
            sys.exit(f"ABBRUCH: {n} ist live anders als {VORHER}. Nichts hochgeladen.")
    schriften = sorted((PROTO / "fonts").iterdir())
    if "fonts" not in ftp.nlst(): ftp.mkd("fonts")
    for f in schriften: ftp.storbinary(f"STOR fonts/{f.name}", io.BytesIO(f.read_bytes()))
    for f in schriften:
        if holen(ftp, f"fonts/{f.name}") != f.read_bytes(): sys.exit(f"ABBRUCH: fonts/{f.name} kam nicht richtig an. Seiten unveraendert.")
    print(f"{len(schriften)} Schriftdateien hochgeladen und gegengelesen")
    for n in SEITEN: ftp.storbinary(f"STOR {n}", io.BytesIO(neu[n])); print("hochgeladen:", n)


if __name__ == "__main__":
    arg = sys.argv[1:]
    if arg not in ([], ["--echt"], ["--zurueck"]): sys.exit(__doc__)
    for n in SEITEN:
        if b"fonts.googleapis.com" in (PROTO / n).read_bytes(): sys.exit(f"ABBRUCH: {n} enthaelt noch Google Fonts.")
    if not arg:
        print(f"[Probelauf] {len(list((PROTO / 'fonts').iterdir()))} Dateien in fonts/, dann: {', '.join(SEITEN)}"); sys.exit(0)
    f = verbinden(); ausrollen(f, arg == ["--zurueck"]); f.quit()
