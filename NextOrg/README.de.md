# NextOrg

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

> Dieses private Repository wurde anhand der Framework-Spezifikation eingerichtet. Implementierung, Veröffentlichung und Betriebsreife erfordern eine gesonderte Prüfung. Originalmaterial und Historie bleiben im Framework erhalten.
>
> [Quellspezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextOrg/README.de.md) · [Planung und Analyse](https://github.com/human-centered-computing/nextroadmap/tree/main/NextOrg)

> **Lokalisierungsstandard:** Englisch ist die maßgebliche Standard- und Ausweichsprache; Deutsch, Türkisch und Arabisch sind obligatorische auswählbare Übersetzungen. Bestehende zusätzliche Sprachen können beibehalten werden. Siehe [HCC-Richtlinie](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

## Repository und Modulabhängigkeiten

- **Eigenständiges Produkt-Repository:** [NextOrg](https://github.com/human-centered-computing/nextorg)
- [Framework-Repository-Katalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.de.md)

**Verbundene Module und Repositories (Entwurfsreferenzen, kein Nachweis laufender Integrationen):**

- [NextID](https://github.com/human-centered-computing/nextid) · [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.de.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.de.md)
- [NextPerson](https://github.com/human-centered-computing/next-person) · [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextPerson/README.de.md)

## Zweck

NextOrg ist der NextLife-Anwendungsarbeitsbereich für Organisationsstrukturen, Organisationseinheiten und Mitgliedschaftsbeziehungen.

## Entwurfs- und Abnahmekriterien (vorgeschlagen)

Definieren Sie Organisationshierarchie, Mitgliedschaft, Verantwortungsbereiche und historische Änderungen. Organisationsmitgliedschaft allein darf keinen uneingeschränkten Zugriff gewähren.

## Architektur

Anwendungsspezifische Konfiguration, Schnittstellen und Integrationen gehören hierher. Gemeinsame Open-Source-Core-Komponenten bleiben unabhängig versioniert und werden über den zentralen [Core-Katalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/Core/README.md) referenziert, statt in dieses Modul kopiert zu werden.

## Bestehende Arbeiten

Das persönliche NextLife-Repository enthält einen [bestehenden NextOrg-Anwendungsarbeitsbereich](https://github.com/muratdelen/NextLife/tree/main/apps/NextOrg). Er dient als Referenz für spätere Bewertung und Migration; **sein Quellcode und seine Konfiguration wurden noch nicht hierher kopiert**. Prüfen Sie Abhängigkeiten, Lizenzen, Datenschutz und Geheimnisse vor jeder Migration.

**Status:** Nur Dokumentationsgerüst; dieses Repository enthält noch keine migrierte Anwendungsimplementierung.

## Implementierte Institutions-API (Entwicklung)

Institutionen und Einheiten werden in PostgreSQL gespeichert. Jede Einheit verweist auf die Institutions-UUID. NextConfig liefert Startdaten im Schema 2; manuelle Änderungen und Löschmarkierungen bleiben erhalten. Inaktive Vorfahren verbergen untergeordnete Routingziele. Verwaltungsoberfläche und Mitgliedschaften sind noch nicht implementiert; diese Version wurde noch nicht lokal mit Docker bereitgestellt.

Signierte NextID-Tokens benötigen die Zielgruppe `nextorg-api`, den Institutionsbereich (`institution_id` oder `institution_ids`) und die jeweilige Rolle: `nextorg.view`, `nextorg.create`, `nextorg.update`, `nextorg.deactivate`, `nextorg.delete`. `nextorg.global` erweitert nur den Bereich. Allgemeine Administratorrollen ersetzen keine Berechtigung. Zuweisung erfolgt über NextRole/NextID, niemals automatisch.

Dauerhaftes Löschen verlangt einen inaktiven Datensatz ohne abhängige Einheiten. Versionsprüfungen verhindern veraltete Änderungen. Aktionen werden mit Subjekt, ID und Zeit protokolliert. Start: `.env.example` nach `.env` kopieren, private Werte und NextConfig-Pfad ergänzen, dann `docker compose --env-file .env up -d --build`. Nur die lokale API auf Port 8199 wird gestartet. NextID-Schlüssel müssen aus dem Container erreichbar und vertrauenswürdig sein; keine Signaturprüfung deaktivieren. Tests: `mvn -f backend/pom.xml verify`. Keine abgeschlossene Verwaltungsoberfläche oder Produktionsfreigabe.

## Scoped routing reader

`GET /api/nextorg/routing-targets?institutionId=<uuid>` liefert nur aktive Routing-Metadaten. Erfordert `nextorg.routing.read`, passenden Institutionsbereich und NextOrg-Zielgruppe. Der Leser erhält keine Verwaltungsrechte. Feedbackautoren benötigen keine NextOrg-Verwaltungsberechtigung. 19 Tests bestanden.
