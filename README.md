# Apotheke – Hausapotheke als Home-Assistant-Add-on

> **Hinweis:** Dieses Projekt wurde mit KI (Claude von Anthropic) erstellt, nach meiner eigenen Idee und meinen Vorgaben.
> Es ist für **private Zwecke** gedacht und **noch nicht offiziell veröffentlicht**.
> Das Repository ist nur **testweise öffentlich** (damit Home Assistant es als Add-on-Quelle einbinden kann).
> Keine Gewähr, kein Support, keine medizinische Beratung.

Eine kleine Web-App für den Medikamenten-Bestand der Familie, die als Add-on in Home Assistant läuft.
Alle, die bei Home Assistant angemeldet sind, sehen denselben Bestand – zum Beispiel beide Eltern am Handy.

## Was die App kann

- **Hausapotheke und Reiseapotheke getrennt.** Zuhause liegen die Medikamente in Boxen nach Beschwerden (z. B. „Magen & Darm“). Die Reiseapotheke ist immer gepackt.
- **Ganze und teilbare Packungen.** Eine Flasche Fiebersaft liegt komplett an einem Ort. Von Tabletten im Blister kann ein Teil (z. B. „1 Blister“) in die Reiseapotheke – beide Einträge bleiben verbunden.
- **Gesamtbestand.** Nachkaufen wird erst vorgeschlagen, wenn zuhause und in der Reiseapotheke zusammen nichts Brauchbares mehr da ist. Beim Tippen auf „Fast leer“ erscheint „Prüft auch …“ mit den anderen Packungen.
- **Füllstand und Status.** Neu → Angebrochen → Fast leer → Aufgebraucht. Dazu nach Datum: Haltbar, Fast abgelaufen, Abgelaufen.
- **„Wofür?“ und „Wie viel?“** in eigenen Worten direkt auf jeder Karte.
- **Familie** mit gezeichneten Avataren, Filter nach Person.
- **Einkaufsliste**, **Packliste** der Reiseapotheke mit Vorlage, **Durchsehen-Modus**, **PDF-Export** des Bestands.

## Installation in Home Assistant

1. In Home Assistant: **Einstellungen → Add-ons → Add-on Store**.
2. Oben rechts **⋮ → Repositories** und diese Adresse hinzufügen:
   `https://github.com/cinderella1107/Apotheke-`
3. Das Add-on **„Hausapotheke“** öffnen, **Installieren**, dann **Starten**.
4. **„In Seitenleiste anzeigen“** einschalten. Die App erscheint als „Hausapotheke“ in der Seitenleiste – auch in der Home-Assistant-App am Handy.

Mehr dazu in der [Add-on-Dokumentation](hausapotheke/DOCS.md).

## Daten

- Gespeichert wird im Add-on unter `/data/hausapotheke.json`. Die Daten bleiben bei Neustarts und Updates erhalten und sind in den Home-Assistant-Backups enthalten.
- Der Zugriff läuft ausschließlich über Home Assistant (Ingress). Das Add-on öffnet keinen eigenen Port.
- Im Repository selbst liegen keine persönlichen Daten.

## Aufbau

```
repository.yaml          Add-on-Repository für Home Assistant
hausapotheke/
  config.yaml            Add-on-Konfiguration (Version = Datum)
  Dockerfile             Container auf Basis der Home-Assistant-Images
  server.py              kleiner Server: liefert die App aus, speichert die Daten
  www/index.html         die App
  CHANGELOG.md           Versionshinweise
  DOCS.md                Anleitung, wird in Home Assistant angezeigt
```

## Versionen

Versionsnummern sind Datumsstempel im Format `JJJJ.MM.TT` (bei mehreren Ständen am selben Tag `JJJJ.MM.TT.2` usw.).
Was sich geändert hat, steht im [Changelog](hausapotheke/CHANGELOG.md).
