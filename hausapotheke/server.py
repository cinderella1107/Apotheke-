#!/usr/bin/env python3
"""Hausapotheke – kleiner Server für das Home-Assistant-Add-on.

Liefert die Web-App aus und speichert alle Daten (Packungen, Einkaufsliste,
Einstellungen) als JSON-Datei in /data. Der Ordner /data bleibt bei
Neustarts und Updates erhalten und ist in Home-Assistant-Backups enthalten.

Zugriff nur über Home-Assistant-Ingress: Home Assistant prüft die Anmeldung,
das Add-on selbst öffnet keinen Port nach außen.
"""

import json
import os
import re
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

PORT = int(os.environ.get("PORT", "8099"))
DATA_DIR = os.environ.get("DATA_DIR", "/data")
WWW_DIR = os.environ.get("WWW_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "www"))
DATA_FILE = os.path.join(DATA_DIR, "hausapotheke.json")
MAX_BODY = 256 * 1024
PATH_RE = re.compile(r"^(meds|shop|config)/[A-Za-z0-9_\-.:~@+]{1,80}$")

# Startwerte beim allerersten Start (keine persönlichen Daten)
SEED = {
    "config/main": {
        "orte": [
            {"id": "haus", "name": "Hausapotheke", "reise": False},
            {"id": "reise", "name": "Reiseapotheke", "reise": True},
        ],
        "kats": [
            {"id": "fieber", "name": "Fieber & Schmerzen"},
            {"id": "erkaeltung", "name": "Erkältung & Husten"},
            {"id": "magen", "name": "Magen & Darm"},
            {"id": "allergie", "name": "Allergie"},
            {"id": "augen", "name": "Augen & Ohren"},
            {"id": "verband", "name": "Verband, Pflaster & Haut"},
            {"id": "sonstiges", "name": "Sonstiges"},
        ],
        "soll": [
            {"id": "s%d" % i, "ort": "reise", "kat": "", "name": n, "min": 1}
            for i, n in enumerate(
                ["Fiebersaft", "Ibuprofen", "Pflaster", "Wunddesinfektion", "Mückenschutz",
                 "Sonnenbrand-Gel", "Zeckenzange", "Fieberthermometer", "Nasenspray"]
            )
        ],
        "warn": 3,
        "checks": {},
    }
}

CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".png": "image/png",
    ".svg": "image/svg+xml",
    ".json": "application/json",
    ".webmanifest": "application/manifest+json",
}

_lock = threading.Lock()


def _load():
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            store = json.load(f)
        if isinstance(store, dict) and isinstance(store.get("docs"), dict):
            store.setdefault("rev", 0)
            return store
    except FileNotFoundError:
        pass
    except (OSError, ValueError) as err:
        print("Datei konnte nicht gelesen werden, Sicherung wird angelegt:", err, flush=True)
        try:
            os.replace(DATA_FILE, DATA_FILE + ".kaputt")
        except OSError:
            pass
    return {"rev": 1, "docs": dict(SEED)}


def _save(store):
    os.makedirs(DATA_DIR, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=DATA_DIR, prefix=".hausapotheke-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(store, f, ensure_ascii=False)
    os.replace(tmp, DATA_FILE)


STORE = _load()
if not os.path.exists(DATA_FILE):
    _save(STORE)


class Handler(BaseHTTPRequestHandler):
    server_version = "Hausapotheke"

    def log_message(self, fmt, *args):  # ruhigeres Log
        if os.environ.get("DEBUG"):
            super().log_message(fmt, *args)

    def _send(self, code, body, ctype="application/json; charset=utf-8", cache=False):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "public, max-age=300" if cache else "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def _route(self):
        # Ingress leitet ohne Präfix weiter; sicherheitshalber alles vor /api/ bzw. dem Dateinamen abschneiden
        path = urlparse(self.path).path
        if "/api/" in path:
            return "api/" + path.split("/api/", 1)[1]
        return path.lstrip("/")

    def _body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > MAX_BODY:
            return None
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None

    def do_GET(self):
        route = self._route()
        if route == "api/state":
            with _lock:
                return self._send(200, {"rev": STORE["rev"], "docs": STORE["docs"]})
        if route == "api/health":
            return self._send(200, {"ok": True})
        name = route or "index.html"
        if name.endswith("/"):
            name += "index.html"
        full = os.path.realpath(os.path.join(WWW_DIR, name))
        if not full.startswith(os.path.realpath(WWW_DIR) + os.sep) or not os.path.isfile(full):
            full = os.path.join(WWW_DIR, "index.html")
        ext = os.path.splitext(full)[1].lower()
        with open(full, "rb") as f:
            return self._send(200, f.read(), CONTENT_TYPES.get(ext, "application/octet-stream"), cache=ext not in (".html",))

    def do_POST(self):
        route = self._route()
        body = self._body()
        if not isinstance(body, dict):
            return self._send(400, {"error": "Ungültige Anfrage"})
        path = body.get("path")
        if not isinstance(path, str) or not PATH_RE.match(path):
            return self._send(400, {"error": "Ungültiger Pfad"})
        with _lock:
            if route == "api/doc":
                data = body.get("data")
                if not isinstance(data, dict):
                    return self._send(400, {"error": "Ungültige Daten"})
                STORE["docs"][path] = data
            elif route == "api/delete":
                STORE["docs"].pop(path, None)
            else:
                return self._send(404, {"error": "Unbekannt"})
            STORE["rev"] += 1
            try:
                _save(STORE)
            except OSError as err:
                return self._send(500, {"error": "Speichern fehlgeschlagen: %s" % err})
            return self._send(200, {"rev": STORE["rev"]})


if __name__ == "__main__":
    print("Hausapotheke läuft auf Port %d, Daten in %s" % (PORT, DATA_FILE), flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
