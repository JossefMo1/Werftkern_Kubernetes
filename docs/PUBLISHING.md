# Werftkern: Veröffentlichung als eigenständiges Open-Source-Projekt

**Aktuelles Repository:** `JossefMo1/Werftkern_Kubernetes` (PUBLIC seit
2026-10-15 auf ausdrückliche Anweisung des Repository-Eigentümers). Das
Repository wurde bereits angelegt; die frühere Anleitung zur Erstellung eines
neuen `ClusterPilot-System/werftkern`-Repositories ist überholt.

**Entscheidung: PUBLIC-Source ist erfolgt; Produktionsfreigabe bleibt HOLD, bis
alle Bedingungen in [OPEN-SOURCE-LAUNCH-CHECKLIST.md](OPEN-SOURCE-LAUNCH-CHECKLIST.md)
und den Produktionsqualifikationsverträgen erfüllt sind.**

Die Quellen enthalten zwei getrennte, experimentelle Komponenten:
Werftkern Kubernetes `0.1.0-dev.3` (k0s/k0sctl-basiert) und Werftkern
Native Runtime `0.2.0-dev.4` (kein Kubernetes-Ersatz). Die öffentlichen
Quell-Prereleases `v0.1.0-alpha.1`, `v0.1.0-alpha.2` und `v0.1.0-alpha.3`
existieren bereits. `release/alpha-version.txt` nennt aktuell
`v0.1.0-alpha.3`. Diese Tags bleiben
unverändert. Neue Dokumentationsänderungen sind erst nach Merge auf `main`
sichtbar und gehören nicht rückwirkend zu diesen Releases. Eine öffentliche
Quell-Alpha ist keine Produktions- oder CNCF-Freigabe.

## Rechte und Sicherheitsgrenzen

`LICENSE` nennt Apache-2.0. `NOTICE.md` nennt ClusterPilot-bezogene
Provenienz. Das ist kein unabhängiger Nachweis, dass sämtliche betroffenen
Urheber- und Nutzungsrechte übertragen wurden. Der Repository-Eigentümer muss
diese Rechte sowie Fremdlizenzen und Geheimhaltungsverpflichtungen weiterhin
für jede Produktions- oder kommerzielle Freigabe explizit bestätigen. Die
Public-Sichtbarkeit ist kein solcher Nachweis.

Ein ignoriertes Secret kann weiterhin in alten Git-Objekten vorkommen.
Der historische Scanner (`scripts/audit-git-history.py`) erkennt nur
bestimmte Muster. Vertrauliche Inhalte sind unabhängig zu prüfen, betroffene
Schlüssel zu widerrufen und gegebenenfalls die komplette veröffentlichte
Historie vor dem ersten PUBLIC-Schritt neu aufzubauen.

## Automatisierte Schutzmaßnahmen

- `.github/workflows/publication-audit.yml` prüft Quellbaum und
  erreichbare Git-Historie mit readonly Checkout. Die bestehenden
  CI-Workflows prüfen Entwicklungs- und Kontrakttests.
- Die Native-Release-Qualifikation in `release/native-qualification.json`
  bleibt absichtlich **BLOCKED**. JSON-Felder allein sind keine Freigabe.
  `release/qualification.json` bleibt als separater Full-Masterplan-
  Erweiterungspfad erhalten und blockiert den ersten Native-Single-Host-
  Release nicht.
- Branchschutz, Pull-Request-Reviews, Dependabot, Secret Scanning, Push
  Protection und Private Vulnerability Reporting sind nach der Public-
  Umstellung live verifiziert; ein unabhängiger Reviewer für die geschützte
  PR-Pipeline muss noch hinzugefügt werden.
- Keine öffentlichen Kunden-, Cloud-, Kubeconfig-, SSH-, PKI-, Backup-
  oder persönlichen Daten. Keine privilegierten Tests von fremden Forks
  auf langlebigen selbstgehosteten Runnern.

## Bestehende Alpha-Releases

Die überprüfbaren Versionshinweise befinden sich in
[releases/v0.1.0-alpha.1.md](../releases/v0.1.0-alpha.1.md),
[releases/v0.1.0-alpha.2.md](../releases/v0.1.0-alpha.2.md) und
[releases/v0.1.0-alpha.3.md](../releases/v0.1.0-alpha.3.md).
Die Freigaben und Schritte für den PUBLIC-Wechsel stehen in der
[Checkliste](OPEN-SOURCE-LAUNCH-CHECKLIST.md).

Der [Prüfbericht vom 12. Oktober 2026](validation/PUBLICATION-REVIEW-2026-10-12.md)
trennt nachgewiesene GitHub-Ergebnisse von offenen Freigaben. Der PUBLIC-Wechsel
am 2026-10-15 hat bestehende Tags, Releases und erreichbare Historie öffentlich
gemacht. Bei jeder weiteren Veröffentlichung müssen daher nicht nur die aktuelle
README, sondern auch alle erreichbaren Refs geprüft werden.

## Reproduzierbarer Native-Build

Ein Native-Paket ist nur dann ein möglicher Release-Kandidat, wenn sein
Buildzeitpunkt an den unveränderten Quell-Commit gebunden ist. Für lokale
Prüfungen kann das Paket weiterhin ohne Variable gebaut werden; dadurch bleibt
es absichtlich ein zeitabhängiges Laborartefakt. Für Evidence und Releases
verwende:

```bash
SOURCE_DATE_EPOCH="$(git show -s --format=%ct HEAD)" \
  bash scripts/build-deb.sh
```

`scripts/build-deb.sh` normalisiert damit die eingebettete Build-Zeit, Go-VCS-
Metadaten, Paketdatei-Zeitstempel und `dpkg-deb` auf denselben Epoch-Wert. Die
Native-CI baut das Paket zweimal mit diesem Wert und vergleicht die SHA-256-
Digests. Ein erfolgreicher Vergleich ist notwendige Build-Evidence, aber keine
Freigabe: Installation, Backup/Restore, Upgrade/Rollback, Load/Soak, Signatur,
Provenienz und Maintainer-Go/No-Go müssen weiterhin für denselben unveränderten
Kandidaten nachgewiesen werden.

## Native Release Candidate v0.2.0-rc.1

Der erste geplante Native-Kandidat ist `v0.2.0-rc.1`. Der Tag darf erst auf
einen sauberen, vollständig grünen `main`-Commit gesetzt werden, nachdem der
RC-Workflow und seine Verträge gemergt sind. Ein Branch- oder manueller
Workflow-Dispatch ist absichtlich nicht zulässig. Der Tag-Build leitet die
Runtime-Version `0.2.0-rc.1` und das Debian-Paket
`werftkern_0.2.0~rc1_amd64.deb` ausschließlich aus dem passenden Tag-Event ab.

`.github/workflows/native-rc.yml` baut das Native-Paket zweimal, vergleicht die
SHA-256-Digests, führt Race-, Static-, Source-/Privacy-, Vulnerability-,
Package- und Contract-Prüfungen aus und erzeugt eine digestgebundene SPDX-SBOM.
Erst nach diesen Prüfungen erstellt der Workflow mit kurzlebiger GitHub-OIDC-
Identität signierte SLSA-Provenienz-, SBOM- und vollständige Release-Set-
Attestierungen. Die Bundles werden im Actions-Artefakt aufbewahrt und im selben
Lauf mit `gh attestation verify` gegen Repository, Workflow, Tag-Ref und
Source-Commit geprüft. Es werden keine dauerhaften Signierschlüssel benötigt.

Der Workflow veröffentlicht bewusst **kein** GitHub Release. Erfolgreicher
Build und gültige Attestierungen schließen lediglich die RC-/Supply-Chain-
Vorbereitung. Die Ubuntu-24.04-Live-Gates müssen anschließend auf genau diesem
Tag, Commit und Paketdigest laufen. `qualified=false` und
`productionReady=false` bleiben unverändert.

Die Maintainer-Prüfung benötigt mindestens eine Zustimmung, die unabhängig von
der Implementierung erfolgt. Vorzulegen sind Tag/Commit, alle Paket-/SBOM-/
Manifest-/Checksum-Digests, die verifizierten Attestierungen, sämtliche
anwendbaren Single-Host-Liveberichte, dokumentierte Einschränkungen und der
Rollback-Pfad. Ohne diese Prüfung, Nutzerfeedback und dokumentiertes Go bleibt
die Entscheidung No-Go. Der maschinenlesbare Vorbereitungsstand steht in
`release/native-rc-plan.json`.

## Go module identity

For commits after the issue #6 module migration, the canonical Go module and
internal imports use `github.com/JossefMo1/Werftkern_Kubernetes`, matching the
actual GitHub remote. The earlier private `v0.1.0-alpha.1` tag predates this
migration, so do not retroactively claim that it used the new module path.
This does not establish endorsement by Kubernetes or ClusterPilot.
