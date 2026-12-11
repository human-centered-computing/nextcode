[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextCode

![Zwei Personen vergleichen lokale Entwurfsskizzen mit veröffentlichten Aufzeichnungen.](assets/module-cover.jpg)

[Ablauf und Algorithmus (Englisch)](docs/WORKFLOW.md)

> Dieses private Repository wurde anhand der Framework-Spezifikation eingerichtet. Implementierung, Veröffentlichung und Betriebsreife erfordern eine gesonderte Prüfung. Originalmaterial und Historie bleiben im Framework erhalten.
>
> [Quellspezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextCode/README.de.md) · [Planung und Analyse](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCode)

> **Lokalisierungsstandard:** Englisch ist die maßgebliche Standard- und Ausweichsprache; Deutsch, Türkisch und Arabisch sind obligatorische auswählbare Übersetzungen. Bestehende zusätzliche Sprachen können beibehalten werden. Siehe [HCC-Richtlinie](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

NextCode ist die vorgeschlagene anbieterunabhängige Komponente von NextLife zur Verwaltung von Quellcode und Versionen. GitHub ist das erste operative Backend; lokale Infrastruktur dient der Kontinuität und künftigen Integration und ist nicht lediglich ein optionales Veröffentlichungsziel.

## Repository und Modulabhängigkeiten

- **Eigenständiges Produkt-Repository:** [NextCode](https://github.com/human-centered-computing/nextcode)
- [Framework-Repository-Katalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.de.md)

**Verbundene Module und Repositories (Entwurfsreferenzen, kein Nachweis laufender Integrationen):**

- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) · [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextDeveloper/README.de.md)
- [NextID](https://github.com/human-centered-computing/nextid) · [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.de.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.de.md)

## Umfang

- Unabhängige Produkt-Repositories, Git-Verlauf, Branches, Tags, Pull Requests, Prüfbelege und Release-Metadaten.
- Zunächst GitHub Repositories und Pull Requests unter Human-Centered Computing nutzen. Projektsichtbarkeit und Zugriffskontrollen beibehalten; nur genehmigte Veröffentlichungen werden öffentlich.
- Stabile Repository-/Revisions-IDs, Adapterverträge und Beitragsereignisse für NextDeveloper und NextContribution definieren.
- Forgejo oder selbstverwaltetes GitLab für autorisierten lokalen Betrieb prüfen; keines ist verbindlich ausgewählt. GitHub bleibt integriert, wenn die lokalen Dienste von NextCode bereit sind.
- Git-Verlauf und LFS sicher spiegeln; Issues, Reviews, Projektmetadaten und Anhänge getrennt exportieren. Wiederherstellung, unabhängige CI und Abhängigkeits-Caches testen; divergierende Änderungen durch ausdrückliche Konfliktlösung statt blindes Überschreiben abgleichen.

## Lieferphasen

1. GitHub-zuerst-Workflows und anbieterneutrale Verträge.
2. Lokaler Sicherungs- und Wiederherstellungspilot; Offline-Build/Tests und kontrollierte Resynchronisierung.
3. Unabhängige NextCode-Dienste entwickeln und GitHub und das validierte lokale Backend integrieren.

**Status:** Nur Dokumentation und Planung; kein NextCode-Dienst und keine lokale Forge-Installation werden behauptet. Siehe [Fabrikarchitektur](https://github.com/human-centered-computing/nextlife-framework/blob/main/docs/software-factory-architecture.md).

## Implementierter lokaler Pilot: zentraler Anwendungscode

NextCode enthält jetzt Quellcodeordner nach Anwendungsnamen, validierte Commit-Importwerkzeuge und einen privaten Forgejo-Git-Server in Docker. Lokales Git funktioniert ohne GitHub; ausdrücklich gestartete Synchronisierung bewahrt abweichende Historien. Bestehende Repositories und Originalmaterial bleiben erhalten. Diese Entscheidung ersetzt die bisherige unabhängige Quellcodeablage. [Betrieb, Befehle und Grenzen](docs/OPERATIONS.md) und [Importstatus](docs/import-status.json). Serverbereitstellung, NextID-SSO und vollständig offline arbeitende Fabrik sind noch nicht verifiziert. Die ausführliche Betriebsanleitung ist Englisch.

## NextLife-Zugriff aktualisiert

Das lokale NextLife-Menü und NextID-SSO sind verbunden. Der Administratorzugriff von `muratdelen` einschließlich der NextCode-Verwaltung wurde im Browser bestätigt. Dies bleibt eine lokale Bereitstellung. Drittanbieterquellen werden in [NextOpenSource/Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core) registriert; Anpassungen bleiben in NextCode. [Betrieb](docs/OPERATIONS.md).

## Deployment

[Installationsanleitung](docs/DEPLOYMENT.de.md)
