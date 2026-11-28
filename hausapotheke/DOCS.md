# Hausapotheke

Medikamenten-Bestand der Familie: Boxen zuhause und Reiseapotheke, mit Einkaufsliste, Packliste und PDF.

> KI-generiertes Projekt für private Zwecke. Keine medizinische Beratung – Dosierungen immer laut Ärztin, Arzt oder Beipackzettel.

## Einrichten

1. Add-on installieren und starten.
2. **„In Seitenleiste anzeigen“** einschalten.
3. „Hausapotheke“ in der Seitenleiste öffnen.
4. Unter **Verwalten → Familie** die Namen und Bilder eintragen.
5. Unter **Boxen → Boxen bearbeiten** die Boxen so benennen, wie sie bei euch heißen.

Wer zuhause noch nicht dabei ist, braucht nur ein Konto in Home Assistant. Die App erscheint dann bei ihr oder ihm ebenfalls in der Seitenleiste.

## Bedienung in Kürze

- **Neu** (runder Knopf unten): Packung von Hand eintragen.
- **Karten:** „Angebrochen“, „Fast leer“, „Aufgebraucht“, „Teil in Reise“ und „Entsorgt“ direkt antippen. Jede Aktion lässt sich rückgängig machen.
- **Reiseapotheke:** oben die Packliste. Fehlt etwas, das zuhause liegt: „Aus Box … nachfüllen“.
- **Einkauf:** Nachkaufen, „Im Blick“ (Gesamtbestand reicht noch) und eigene Einträge.
- **PDF:** Dokument-Symbol oben rechts. Das PDF öffnet sich in einem neuen Tab zum Speichern oder Teilen.

## Daten und Sicherung

- Die Daten liegen in `/data/hausapotheke.json` im Add-on.
- Sie sind in jedem Home-Assistant-Backup enthalten, das dieses Add-on einschließt.
- Wird das Add-on **deinstalliert**, sind die Daten weg. Vorher ein Backup machen.

## Bekannte Grenzen

- Kein Foto-Auslesen von Packungen (das gibt es nur in der Claude-Fassung).
- Gleichzeitige Änderungen an **derselben** Packung: Es gilt die zuletzt gespeicherte.
