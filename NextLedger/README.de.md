# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)


## Lokaler Anwendungspilot — 2026-12-02

Der echte NextLedger-ABCI-Kern ist mit vier separaten CometBFT-Knoten verbunden. Jeder Knoten
besitzt eine eigene API, eine persistente Warteschlange signierter Transaktionen und eine
Statusoberfläche. Englisch ist Standard; Türkisch, Deutsch und Arabisch (RTL) sind wählbar.
Dieselbe Anwendung läuft unabhängig und in NextLife. [Analyse](docs/LOCAL-PILOT-ANALYSIS.md)
und [Installation / Tests](docs/LOCAL-DEPLOYMENT.md) sind die kanonischen englischen Quellen.
Synthetischer Einzelhost-Pilot; unabhängige kryptografische Belegprüfung steht noch aus.
Keine tatsächlichen Institutionen oder Quelldatensätze sind verbunden.

## Purpose

NextLedger ist das eigenständige gemeinsame Modul für Datenintegrität und Nachweise auf einer zugangsbeschränkten Blockchain von NextLife. Kryptografische Nachweise für autorisierte Datensatzrevisionen ermöglichen die Erkennung von Manipulationen, Kürzungen und unbefugten Ersetzungen in unabhängig verwalteten Prüfbereichen. Das Modul gibt keine Währung aus und besitzt keine Quelldaten.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- Versionierte kryptografische Verpflichtungen, signierte Nachweishüllen, nur anhängbare Belege und überprüfbare Nachweise erstellen.
- Autorisierte Korrekturen als neue verknüpfte Revision, Rücknahme oder Ablösung erfassen; frühere Nachweise nicht unbemerkt überschreiben.
- Dokumente und strukturierte Daten außerhalb der Blockchain im autorisierten Quellsystem, NextData oder NextStorage halten; verschlüsselte Speicherung und Aufbewahrung nach Richtlinie. Keine personenbezogenen Rohdaten, Zugangsdaten, Stimmzettel oder verknüpfbaren Personenkennungen auf der Blockchain. Auch Hashes und Metadaten können Daten offenlegen; randomisierte Verpflichtungen und minimale genehmigte Metadaten verwenden.
- Unabhängige Überprüfung und Governance; ein einzelner Administrator ist keine unabhängige Vertrauensdomäne. CometBFT v0.40.0 ist der ausgewählte synthetische Pilotkandidat; Fabric bleibt die historische Alternative.
- Ausstehende, gültig bestätigte, ungültige und nicht überprüfbare Belege unterscheiden. Ein Nachweis bestätigt Integrität, nicht Wahrheit, Rechtmäßigkeit, menschliche Genehmigung oder Nutzen.

## Network Topology

Vier gleich gewichtete Validator-Kandidaten: Harran University (Koordination), Hacettepe University, Şanlıurfa Metropolitan Municipality und Almanya Üniversitesi (vorläufig). Drei Stimmen bestätigen Blöcke; der Proposer wechselt automatisch. Bei zwei aktiven Knoten pausiert die Finalisierung. Eine dauerhafte Warteschlange ist eine geplante Produktfunktion. Rückkehrende Knoten synchronisieren sich. Keine bestätigte Teilnahme.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

NextLedger verantwortet kryptografische Nachweise, Belege und anhängbare Revisionsreferenzen, nicht Quelldaten, Identitäten, Autorisierung oder unabhängige Prüfentscheidungen. NextID/NextRole identifizieren und autorisieren, NextApproval dokumentiert menschliche Entscheidungen, NextAudit prüft unabhängig, NextLog liefert beschränkte Betriebsereignisse, NextMonitor überwacht und NextConfig hält private Einstellungen und Schlüsselreferenzen. NextCollect, NextContribution, NextResult und NextApproval liefern geeignete Nachweise. NextVote wahrt das Wahlgeheimnis; nur genehmigte aggregierte oder nicht zuordenbare Nachweise.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.de.md)
- [NextRoadmap-Analyse](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [CometBFT Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [Implementation roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)
- [Synthetic Docker testnet](deploy/testnet/README.md)
- [Historical Fabric alternative](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**Status:** Ausführbarer lokaler synthetischer Anwendungspilot. Siehe datierten Abnahmeeintrag oben; Produktionsreife und institutionelle Bereitstellung sind nicht verifiziert.
