# Hinweise für Änderungen an diesem Repository

Privates, KI-generiertes Projekt: Home-Assistant-Add-on „Hausapotheke“. Sprache in App, Doku und Changelog: Deutsch.

## Bei jeder Änderung (Release-Regeln)

1. **Version** in `hausapotheke/config.yaml` auf das heutige Datum setzen: `JJJJ.MM.TT`. Gab es am selben Tag schon eine Version, `JJJJ.MM.TT.2`, `.3` usw. Ohne neue Version zeigt Home Assistant kein Update an.
2. **Changelog** `hausapotheke/CHANGELOG.md`: oben einen neuen Abschnitt `## <Version>` mit verständlichen Stichpunkten, was sich für die Nutzer ändert.
3. Bei Bedarf README und `hausapotheke/DOCS.md` anpassen.

## Aufbau

- `hausapotheke/server.py`: Python-Standardbibliothek, keine Abhängigkeiten. Liefert `www/` aus. API: `GET api/state`, `POST api/doc {path,data}`, `POST api/delete {path}`. Pfade: `meds/<id>`, `shop/<id>`, `config/main`.
- `hausapotheke/www/index.html`: die komplette App in einer Datei. Der Script-Block am Anfang verbindet die App mit der API (relative Adressen, wegen Ingress).
- Keine persönlichen Daten ins Repository (es ist öffentlich).
