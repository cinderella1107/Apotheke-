# Changelog

Versionen sind Datumsstempel (`JJJJ.MM.TT`). Die neueste Version steht oben.

## 2026.12.04

- Die Hausapotheke erscheint jetzt für alle Benutzer in der Seitenleiste, nicht nur für Administratoren.

## 2026.11.28.2

- Installation repariert: Auf aktuellen Home-Assistant-Versionen schlug das Installieren mit „unknown error … build the image“ fehl. Das Add-on gibt sein Basis-Image jetzt selbst an und lässt sich wieder installieren.
- Logo ist jetzt auch im dunklen Design gut lesbar.

## 2026.11.28

Erste Version als Home-Assistant-Add-on.

- **Gemeinsamer Bestand:** Die App läuft über die Home-Assistant-Seitenleiste (Ingress). Alle angemeldeten Personen sehen dieselben Daten. Änderungen erscheinen bei den anderen nach wenigen Sekunden.
- **Datenspeicherung im Add-on** (`/data/hausapotheke.json`), enthalten in Home-Assistant-Backups.
- **Hausapotheke und Reiseapotheke** getrennt. Zuhause sind die Boxen gleichzeitig die Kategorien.
- **Teilbare Packungen:** „Teil in Reise“ (1 Blister, 2 Blister, ¼ oder ½ Packung oder eigene Angabe). Beide Einträge bleiben verbunden.
- **Gesamtbestand:** Nachkaufen nur, wenn nirgends mehr etwas Brauchbares da ist. Dazu der Bereich „Im Blick“ in der Einkaufsliste und das Fenster „Prüft auch …“ bei „Fast leer“.
- **Füllstände** Neu, Angebrochen, Fast leer, Aufgebraucht. **Status** Haltbar, Fast abgelaufen, Abgelaufen.
- **„Wofür?“ und „Wie viel?“** in eigenen Worten auf jeder Karte.
- **Familie** mit Avataren, **Packliste** mit Vorlage, **Durchsehen-Modus**, **Schnellaktionen** mit Rückgängig.
- **PDF-Export** im Look der App.
- Startwerte: Boxen und Packliste der Reiseapotheke sind vorbereitet. Familie bitte unter „Verwalten“ eintragen.
- Nicht enthalten: Foto-Auslesen der Packungen (gibt es nur in der Claude-Fassung).
