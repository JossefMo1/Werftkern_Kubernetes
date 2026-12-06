## RC1-Attestation-Prüfung nach PR #749/#750 (2026-12-06)

Die Prüfung des unveränderten Pre-Release-Candidates `v0.2.0-rc.1` auf `db27ffd49965aea952e13826e0899960b4a5898a` fand im ausgelieferten Workflow-Artefakt einen echten Integritätsfehler: `ATTESTATION_SHA256SUMS` enthielt `release-assets/attestations/*`, obwohl das extrahierte Artefakt `attestations/*` als Root enthält. Die Basis-`SHA256SUMS` war erfolgreich; die selbständige Attestation-Prüfung schlug fehl.

RC1 wurde nicht verändert und nicht nachqualifiziert. [PR #749](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/749) erzeugt und prüft die Attestation-Prüfsummen künftig relativ zum Upload-Root; [PR #750](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/750) dokumentiert Befund und erforderliche Neubewertung. Die PR-/Post-Merge-Checks waren erfolgreich, einschließlich Real-etcd im Native-Workflow. Die lokale relative Nachprüfung bestand, ist aber keine Live- oder RC1-Evidence.

Ein neuer unveränderlicher RC muss aus dem korrigierten Workflow gebaut und vollständig verifiziert werden. Countdown bleibt **84/100**, `productionReady=false`; kein Production-Gate wird dadurch geschlossen.

## Native-Datenwurzel auf 0750 nach PR #743 (2026-12-06)

[PR #743](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/743) begrenzt die Native-Datenwurzel `/var/lib/werftkern` auf Modus `0750` und `root:wk-runtime`. Debian-Postinst und `ensureDataRoot` setzen dieselbe Parent-Grenze; die darunterliegenden Secret-/Volume-Pfade bleiben privat. Package-Layout- und Setup-Regressionen sichern die Grenze.

Die automatisierten PR- und Post-Merge-Prüfungen liefen erfolgreich: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590591448), [Kubernetes/Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590591367), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590591359) sowie [Post-Merge Native inklusive Real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590820143). Privilegierte Ubuntu-E2E-, Upgrade/Rollback-, Load/Soak- und PITR-Läufe wurden dabei nicht ausgeführt.

Dies ist automatisierte Security-/Runtime-Preflight-Evidence und kein Live-Production-Gate. RC1 `v0.2.0-rc.1` bleibt am unveränderten Commit `db27ffd49965aea952e13826e0899960b4a5898a`, der Countdown bleibt `84/100`, `productionReady=false` und die Go-/No-Go-Entscheidung bleibt offen.

## CoreDNS-Ausführung ohne Root nach PR #739 (2026-12-06)

[PR #739](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/739) führt das separat verifizierte CoreDNS-Binary im systemd-Dienst jetzt als `wk-runtime` statt als root aus. Für den DNS-Listener wird ausschließlich `CAP_NET_BIND_SERVICE` über `AmbientCapabilities`/ `CapabilityBoundingSet` gewährt; Corefile und private DNS-Zone sind für den Dienst explizit read-only. Die Package-Layout-Regression prüft Benutzer-/Gruppenbindung, Capability- und Pfadgrenze.

Die PR-Prüfungen [Native 47585151864](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585151864), [Kubernetes/Contracts 47585151871](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585151871) und [Source/Privacy 47585151848](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585151848) sowie die Post-Merge-Prüfungen [Native 47585404265](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404265), [Kubernetes/Contracts 47585404500](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404500) und [Source/Privacy 47585404339](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404339) waren erfolgreich; der Native-Lauf enthielt den erfolgreichen Real-etcd-Job [145879147362](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404265/job/145879147362).

Diese Änderung ist automatisierte Security-/Runtime-Preflight-Evidence für künftige Kandidaten. Der unveränderte RC1 bleibt auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**; kein Production-Gate wurde geschlossen.

## Nachlaufende Discovery-Ausgabe-Härtung nach PR #735 (2026-12-05)

PR [#735](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/735) setzt für die atomare DNS-Zone des headless Discovery-Dienstes den Dateimodus `0600`. Der Modus wird durch `TestDiscoveryZoneIsPrivate` verifiziert. Die automatisierten PR- und Post-Merge-Prüfungen bestanden; der Post-Merge-Native-Lauf enthielt einen erfolgreichen Real-etcd-Job.

Dies ist keine rückwirkende RC-Evidence: v0.2.0-rc.1 bleibt unverändert, die Release-Metadaten bleiben `immutable=false` ohne Assets, Countdown **84/100** und `productionReady=false`. Privilegierte Ubuntu-VM-, Upgrade/Rollback-, Load/Soak- und PITR-Läufe bleiben für einen exakten, unveränderten Kandidaten erforderlich.

## Compatibility-Input-Härtung nach PR #729 (2026-12-05)

[PR #729](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/729) bindet externe dev.3-Kompatibilitätsbundles vor dem Entpacken an ein Sidecar-Manifest. Die Prüfung erzwingt den historischen Commit `67f5617188a8536d0ce915267a27ed552e55687e`, Paket `0.2.0~dev3`, Architektur `amd64`, den genehmigten Bundle-SHA-256 `ae14dd172a8286876b0f6d8f1b2806d4d1da5012ca633b48cf1eecad5a9b7fd8` und `productionReady=false`; doppelte JSON-Schlüssel, Symlinks sowie Commit-, Versions-, Architektur- und Digest-Abweichungen werden fail-closed abgewiesen.

Die PR-Prüfungen [Native 47568135550](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568135550), [Kubernetes 47568135608](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568135608) und [Source/Privacy 47568135514](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568135514) sowie die Post-Merge-Prüfungen [Native 47568406874](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568406874), [Kubernetes 47568406898](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568406898) und [Source/Privacy 47568406876](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568406876) waren erfolgreich.

Dies ist ausschließlich Release-Input-/Security-Preflight. Die autorisierte historische Bundle-Lieferung fehlt weiterhin (Issue [#8](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/8)); kein Single-Host-Production-Gate wird dadurch geschlossen. RC1, Countdown **84/100**, `productionReady=false` und die No-Go-Entscheidung bleiben unverändert. Funktionaler Main-Pointer: [a7a31018](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a7a310186f0c2673f8cce08943bdf5dea03bb537).

## Release-/Security-Preflight nach PR #719–#725 (2026-12-05)

Der letzte funktionale Main-Tip vor diesem Dokumentations-Commit ist [34b4a705](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/34b4a705e5c98fef7d6a84f4383fa172b138979d); der aktuelle Branch-Tip enthält zusätzlich diese Dokumentationsänderung. Die nach dem RC-Freeze integrierten Änderungen sind Preflight-Härtungen für einen künftigen Kandidaten:

- [PR #719](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/719) bindet RC-Asset-Publikation an Release-Tag, Candidate-Commit und Main-Ancestor.
- [PR #720](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/720) weist malformed RC-Trigger-Tags fail-closed ab.
- [PR #722](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/722) weist normalisierte Asset-Namenskollisionen bei abweichendem SHA-256-Digest ab.
- [PR #723](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/723) prüft PKI-Bundle- und Credential-Parent-Grenzen vor Rotation und Lock-Erzeugung.
- [PR #725](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/725) synchronisiert den Tracker mit den gemergten PRs.

PR- und Post-Merge-Checks waren erfolgreich, einschließlich Real-etcd im Native-Workflow:
[Native 47564116856](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47564116856),
[Kubernetes 47564116850](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47564116850),
[Source/Privacy 47564116803](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47564116803).

Diese Nachweise schließen kein Production-Gate und requalifizieren den RC nicht rückwirkend. Der unveränderte RC1 bleibt auf `db27ffd49965aea952e13826e0899960b4a5898a`, Paket-SHA-256 `82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`, Evidence-Digest `sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`, `productionReady=false`, Countdown **84/100** und Entscheidung **no-go**.

Offen bleiben insbesondere die Punkte 10–13, 57–58 und 91–100 sowie unabhängige Maintainer-Prüfung, Nutzerfeedback und unveränderliche Release-Assets. HA/Multi-Host und Kubernetes-Production bleiben außerhalb des ersten Scopes.

# Aktueller Produktionsstand — 2026-12-04

> Dieser Abschnitt ist der maßgebliche Stand für den ersten Native-Single-Host-Release. Ältere Laufberichte und Handoffs weiter unten bleiben historische Evidence und dürfen nicht als aktueller Status interpretiert werden.

## Evidence-Grenze und Entscheidung

### Scope und Entscheidung

Der erste Production-Zielumfang bleibt Ubuntu 24.04 LTS amd64 auf **einem Host** mit einem Controller, lokalem Worker, Docker Engine, etcd, mTLS, CLI und lokalem Dashboard. HA/Multi-Host, Quorum-/Partitionstoleranz, produktiver Kubernetes-/k0s-Lifecycle, Cloud-/Site-Recovery, Datenbank-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb dieses Releases. Die Entscheidung ist **no-go**; `productionReady=false`.

## Release Candidate v0.2.0-rc.1

- Tag: [`v0.2.0-rc.1`](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.1), exakt auf [`db27ffd49965aea952e13826e0899960b4a5898a`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a).
- Der GitHub-Release ist ein Pre-Release; die Release-Metadaten melden derzeit `immutable=false` und **keine Assets**. Deshalb ist die RC-Unveränderlichkeits-/Artefaktprüfung nicht geschlossen.
- Taggebundener Build: [Workflow 47334875813](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875813), Evidence-Digest `sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`.
- Paket `werftkern_0.2.0~rc1_amd64.deb`, SHA-256 `82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`.
- Der taggebundene Native-Lauf [47334875776](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875776) bestand die damals ausgeführten Jobs; PITR wurde übersprungen. Diese Daten werden nicht als vollständiger Production-Nachweis ausgegeben.

## Aktueller Main-Harness (nicht RC-Evidence)

- Funktionaler Main-Commit: [`08ad4c81139e6dca1fb9d142b23f0979c201ce16`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/08ad4c81139e6dca1fb9d142b23f0979c201ce16).
- Tracker-Synchronisierung auf Main: [`f86312388c521e5e16e0f2569ee00ff479870dba`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f86312388c521e5e16e0f2569ee00ff479870dba).
- Main-Lauf [47377220899](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47377220899), Ubuntu-VM-Job [145196789394](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47377220899/job/145196789394).
- Main-Artefakt [15861493211](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47377220899/artifacts/15861493211), Digest `sha256:4a2753003136f30d1a2fd52e99222e1ea7b829b5832cb78fd0ea3fab5722f98b`; Paket `werftkern_0.2.0~dev4_amd64.deb`, SHA-256 `a2c928afb5909a8b59f71b2b30e13b70751ed9112174e5f2ba0efd9599645394`.
- Negativtest: ungültiges Image-Referenz-Manifest wurde mit Exit-Code 1 und Marker `IMAGE_DIGEST_REQUIRED` abgewiesen; `stateUnchanged=true`.
- Fehlerjournal: 113 Zeilen, 5 Fehlerzeilen, 2 informative, 3 erwartete, 0 unerwartete Marker, 0 Leaks; Review bestanden.
- Diese Main-Evidence ist ausdrücklich `unqualified-lab-mechanics-only; not production evidence` und **requalifiziert den RC1 nicht**. Main-Pakete und Main-Artefakte dürfen nicht als RC-Artefakte ausgegeben werden.

## Tracker und offene Gates

Der Tracker steht auf **84/100** geschlossenen Punkten. Offen sind `10, 11, 12, 13, 57, 58, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100`. Besonders offen bleiben die unveränderte RC-Evidence-Konsolidierung, Paket-/Artefaktabgleich, Einschränkungs- und Troubleshooting-Dokumentation, Maintainer-Feedback, Go/No-Go und die Veröffentlichung. Issue [#16](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/16) und die PRs [#676](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/676) bis [#680](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/680) enthalten die zugehörigen Handoffs.

Die historische Kompatibilitätsbasis in Issue [#8](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/8) bleibt ohne owner-authorisierten, digestgebundenen dev.3-Nachweis unverifiziert. Die gewünschte Branch-Protection aus Issue [#7](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/7) bleibt wegen fehlender GitHub-Administration offen. Es werden keine weiteren Tag-/Dispatch-Versuche wiederholt, solange die dafür nötige Autorisierung bzw. Release-Immutability nicht nachgewiesen ist.


## Manuelle RC-Asset-Publikation (2026-12-04)

Der gemergte Workflow [`native-release-publish.yml`](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/1b323b1ef60b430e97627335cd191a441896d279/.github/workflows/native-release-publish.yml) ist ausschließlich manuell und append-only. Er akzeptiert nur ein bestehendes `v0.2.0-rc.N`-Pre-Release mit leerer Asset-Liste, prüft den exakten Tag-Commit, lädt nur den erfolgreichen passenden [`native-rc.yml`](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/workflows/native-rc.yml)-Lauf herunter und verifiziert Identitäts-, Supply-Chain-, `SHA256SUMS`- und Attestierungsnachweise.

Die Assets werden ohne `--clobber` hochgeladen. Vor dem Upload prüft der Workflow, dass die von GitHub mögliche Normalisierung von `~` zu `.` keine Basename-Kollision erzeugt; nach dem Upload wird je Datei entweder der exakte oder der normalisierte Basename mit dem GitHub-Release-API-SHA-256-Digest gegen die unveränderten lokalen Bytes geprüft. Der Receipt `native-release-publication.json` behauptet ausdrücklich weder unveränderliche Release-Metadaten noch Live-Gates, Maintainer-Freigabe oder Go/No-Go; `productionReady` bleibt `false`. Der Workflow wurde in diesem Lauf nicht dispatcht, daher bleiben für `v0.2.0-rc.1` `immutable=false` und **keine Assets** der belegte GitHub-Stand. Countdown und No-Go bleiben unverändert; ein weiterer Tag-/Dispatch-Versuch wird nicht wiederholt.

## RC1-E2E-Handoff (2026-12-04)

Der verbindliche Native-Single-Host-Kandidat ist
`v0.2.0-rc.1` auf dem unveränderlichen Commit
`db27ffd49965aea952e13826e0899960b4a5898a`. Die taggebundenen Läufe
[Build/Supply-Chain 47334875813](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875813)
und [Native runtime 47334875776](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875776)
sind die alleinige RC-Evidence-Quelle. Paket-SHA-256:
`82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`;
RC-Artefakt-Digest:
`sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`.

Die Läufe bestätigen nur die tatsächlich ausgeführten Single-Host-Labor-
Mechaniken. VM-, etcd-, Upgrade/Rollback- und Load/Soak-Evidence ist mit den
jeweiligen Artefaktdigests im Tracker gebunden; der PITR-Schritt wurde
übersprungen und bleibt offen bzw. außerhalb des ersten Scopes. Fixtures,
frühere Kandidaten und Evidence-Parser-Verbesserungen werden nicht
wiederverwendet. `productionReady=false`; die Entscheidung bleibt `no-go`.

Der aktuelle Main-Stand
`6a1eef62d3821b269680435cda7b1af8f681fea1` liegt nach dem RC-Freeze; der Merge enthält die fail-closed Asset-Digest-Prüfung. Der
funktionale Harness-Merge `7294394e77c2bd813c0768a940fbab233c3831e0` enthält
die fail-closed Negativ-/Journal-Prüfung; PR #675 synchronisiert den Tracker.
Diese Main-Commits dürfen nicht als Build- oder Live-Nachweis für
`v0.2.0-rc.1` ausgegeben werden. Offene Handoffs sind die Punkte `57, 58,
91–95`, Maintainer-/Feedback-/Go-No-Go-Punkte `10, 96–100`.
HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Negativ-/Journal-Harness für den nächsten Kandidaten

[PR #674](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/674) ergänzt
im Ubuntu-VM-Harness zwei nichtgeheime, fail-closed Evidence-Dateien:
`invalid-state-rejection.json` bestätigt die Ablehnung eines ungültigen
Image-Referenz-Manifests ohne Mutation des bestehenden Workload-Zustands;
`error-journal-review.json` prüft das Fehlerjournal der drei Native-Dienste
auf unerwartete Fehler- und Leak-Marker. Beide Dateien werden ausschließlich
über die explizite VM-Allowlist exportiert.

Der folgende einmalige Main-Marker-Lauf wird mit `[run-real-vm-e2e]` ausgelöst,
um den Harness auf einem frischen Ubuntu-24.04-Runner zu verifizieren. Er ist
kein RC1-Nachweis und schließt keine Gates rückwirkend. Für die spätere RC-
Qualifikation müssen die Dateien auf demselben unveränderten taggebundenen
Kandidaten erneut erzeugt und mit dessen Paket-/Artefaktdigest verknüpft
werden; `productionReady=false` bleibt unverändert.

## Journal-/Leak-Review: korrigierter Live-Nachweis

Der Main-Lauf [46648790536](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46648790536) bindet Source-Commit `e9e9df3286a14b6268b994fef920cd3c5ce9365f`, Paketdigest `92c07f400aa2d6d86774da164928cd1b5c6255386c9297224163e76b342138fb` und Artifact-Digest `sha256:45c6c8ca1be4ca394fb33306bc2e19a1dd71c54418d84449b646562e678c554d`. Auf einem frischen Ubuntu-24.04-amd64-Runner liefen 56/56 ready Samples, 112/112 HTTP-Requests ohne Health-/Request-Fehler, RSS-Wachstum 7392 KiB und Spitzen-CPU 1.4 %. Der redigierte Journal-Review zählt exakt eine bekannte etcd-Info-Fallback-Meldung (`knownInformationalMarkers=1`) und keine unerwarteten Fehler oder Leak-Marker. Gate 87 ist als unqualifizierte Labor-Evidence geschlossen; `productionReady=false` und der Go/No-Go bleibt no-go.

# Produktions-E2E-Plan und Arbeitsrhythmus

**Aktueller Zielumfang: Native Single-Host Production. Status: noch nicht qualifiziert.**

Der erste Production-Release benötigt keine sieben VMs. Er wird auf einem frischen, entbehrlichen Ubuntu-24.04-amd64-Runner als Single-Host-Produkt qualifiziert. HA, Multi-Host und Kubernetes werden separat weitergeführt und blockieren diesen ersten Scope nicht.

Der maschinenlesbare Handoff steht in release/production-tracker.json. Jeder Lauf beginnt mit dem Tracker, dem Native-Scope, offenen Issues/PRs und den exakten CI-Ergebnissen.

## Regeln

- Nur frische, ausdrücklich entbehrliche Linux-Runner oder Testhosts verwenden.
- Keine Kunden-, Entwicklungs- oder Produktivsysteme für destruktive Tests verwenden.
- Jeder Live-Nachweis bindet Kandidaten-Commit, Paket-Digest, Start/Ende, Exit-Status und bereinigtes Evidence.
- Ein fehlender oder abweichender Kandidat bleibt blockiert; Fixtures ersetzen keinen Live-Nachweis.
- productionReady=true ist nur für den unveränderten Kandidaten zulässig, nachdem alle anwendbaren Single-Host-Gates bestanden sind.

## Reihenfolge

| Priorität | E2E-ID | Nachweis | Status |
| --- | --- | --- | --- |
| P0 | E2E-00 | sauberer Build, SBOM, Digest-Identität und signierbares Release-Artefakt | vorbereitet |
| P0 | E2E-N01 | frische Ubuntu-Installation, Setup, echte Docker-/etcd-Workloads, Dienst-/etcd-Neustart, Cleanup | bereit zur Ausführung |
| P1 | E2E-N02 | lokales Backup/Restore und Datenintegrität | offen |
| P1 | E2E-N03 | unterstütztes Paket-Upgrade und Rollback auf demselben Host | offen |
| P1 | E2E-P01 | begrenzter Single-Host-Load-/Soak-Test | offen |
| P1 | E2E-R01 | Release Candidate, Nutzerfeedback, Runbooks und Go/No-Go | offen |
| — | E2E-H01 | Multi-Host-HA, Quorum und Netzwerkpartition | zurückgestellt, nicht Bestandteil des ersten Scopes |
| — | E2E-K01 | produktiver k0s/Kubernetes-Lifecycle | zurückgestellt, nicht Bestandteil des ersten Scopes |

## Native-Single-Host-Lauf

Die bestehende ci.yml besitzt den manuellen Parameter `run_real_vm_e2e`. Für den exakten Kandidaten kann der Lauf weiterhin mit `run_real_vm_e2e=true` gestartet werden. Ein positiver, unveränderter Tag `v0.2.0-rc.N` startet zusätzlich automatisch die reale VM-, Upgrade/Rollback- und Load/Soak-Prüfung. Diese drei Jobs verwenden dabei ausschließlich das im selben Tag-Lauf aus dem Tag-Checkout gebaute `native-rc-package`; die Debian-Version und BUILD-INFO müssen den Tag und den Quell-Commit exakt bestätigen. Dadurch kann keine alte `dev4`-Paket-Evidence versehentlich als RC-Nachweis erscheinen. Zusätzlich akzeptiert die Workflow-Grenze einen ausdrücklich markierten Merge-Push des unveränderten Kandidaten auf `main`, wenn die Commit-Nachricht `[run-real-vm-e2e]` enthält. Dieser einmalige Marker ist ein Connector-kompatibler Ausführungsweg, wenn Tag-Erstellung und Workflow-Dispatch nicht verfügbar sind; gewöhnliche Main-Pushes starten den privilegierten Job nicht. Tag und Marker sind nur Trigger und schließen kein Gate: Commit-, Paket-Digest-, Evidence-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- und Signaturprüfung bleiben verpflichtend. Zusätzlich läuft der reale etcd-Test auf einem ephemeren Ubuntu-Runner.

Der E2E-N01-Nachweis muss mindestens enthalten:

- Paket- und BUILD-INFO-Commit stimmen mit dem Kandidaten überein;
- Ubuntu 24.04, amd64, systemd und cgroup v2;
- frische Paketinstallation und werft setup;
- reale Demo-Workloads in Docker;
- Workload-Neustart nach Controller-/Agent-Neustart;
- etcd-Neustart und erneute Status-/Health-Prüfung;
- Skalierung, Rollback, Secret-Mount- und Cleanup-Prüfung;
- verschlüsseltes Backup mit negativer Same-Cluster-Restore-Prüfung (Ablehnung
  wegen neuer Zielidentität und unveränderter Workload vor/nach dem Fehlversuch);
- nicht-sensitive, kandidatengebundene Evidence.

Danach werden Backup/Restore, Upgrade/Rollback und der begrenzte Soak-Lauf als eigene Nachweise gegen denselben Kandidaten ergänzt. Keine HA- oder Kubernetes-Evidence wird als Ersatz dafür akzeptiert.

## Live-Handoff Restore/Dashboard (2026-11-29)

Der markierte Lauf [46213713374](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374)
qualifizierte auf Ubuntu 24.04.5 LTS amd64 den Restore auf eine neue Cluster-Identität,
den pausierten Zustand, Resume/Readiness, zwei ready Allocations und den neu gestarteten
Dashboard-/CLI-State. Das Artefakt [15291006702](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/artifacts/15291006702)
hat Digest sha256:0e5d77d4749b4e6db10b392b2e6b054878212c34bf0dd3b892c8d76b6699c006,
Paketdigest 1bdad2a9db09373f22b0b51567e3d1f08d72ef90b5189ec5791565ab817463c und
Backupdigest 2758f8657f63c71b0cd3b57cc78c7929dcfc173ce3194d74b15393e94bf8d114.
Der Nachweis ist an sourceCommit 0901cbefef9d2450e97360a8d85894ad0375cb27 gebunden.
Countdown-Punkt 69 ist damit geschlossen; das Restore-Runbook (Punkt 70) bleibt bis zum
Dokumentationshandoff offen. Upgrade/Rollback, Load/Soak, Signierung/Provenienz,
Maintainer-Prüfung und Go-/No-Go bleiben ebenfalls offen.

## Upgrade-/Rollback-Harness — Live-Lauf ausstehend

[PR #602](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/602) implementiert den expliziten `werft-ops upgrade rollback`-Pfad mit fail-closed Journal-, Manifest-, Paket-, Service- und Cluster-Identitätsprüfungen. [PR #603](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/603) baut daraus einen getrennten Labor-Harness für Ubuntu 24.04:

- Baseline `0.2.0~dev3` und Ziel `0.2.0~dev4` werden aus dem Kandidaten-Checkout gebaut und per `BUILD-INFO`, Architektur und SHA-256 gebunden.
- Ein temporäres OpenSSL-Ed25519-Testmanifest wird signiert; die Schlüssel bleiben ausschließlich im ephemeren Runner.
- Der Harness installiert Baseline und Ziel, führt `upgrade apply`/ `upgrade finish` aus, prüft Workload- und Dienstzustand und führt danach den expliziten Rollback mit anschließendem Finish durch.
- Die veröffentlichte Ergebnisdatei ist redigiert und trägt immer `productionReady=false`; sie ist Laborqualifikation und ersetzt weder immutable RC noch Migration/API-, Load-/Soak-, SBOM-, Provenienz- oder Maintainer-Nachweis.

Der Workflow läuft nach `workflow_dispatch` mit `run_real_upgrade_rollback=true`, nach einem positiven `v0.2.0-rc.N`-Tag oder nach genau einem Main-Push mit `[run-real-upgrade-rollback]`. Bei einem RC-Tag werden Zielversion und Debian-Version aus der Tagnummer abgeleitet und an den Harness weitergegeben; die bisherige Live-Evidence eines älteren Commits darf für den geänderten Kandidaten nicht wiederverwendet werden.

## Abschluss

Erst wenn der Native-Single-Host-Vertrag, die Artefaktsignierung, die Runbooks und die Go/No-Go-Prüfung erfolgreich sind, darf die Version als Production Release veröffentlicht werden. Die Release Notes müssen die zurückgestellten HA-, Kubernetes- und Site-Recovery-Funktionen sichtbar nennen.
## Restart-Readiness-Korrektur vor dem nächsten Live-Lauf (PR #607)

Der erste korrigierte Upgrade-Lauf [46252064050](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46252064050) scheiterte nach dem erfolgreichen Baseline-Setup und der Demo-Readiness unmittelbar nach dem kontrollierten systemd-Neustart mit `COMMAND_FAILED:werft`. PR [#607](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/607) (Merge [4e75aa1b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4e75aa1b3299e7b06046db3476168ac72af96466)) ergänzt dafür eine begrenzte Status-Readiness-Wartephase: nur die transienten Prozessfehler `COMMAND_FAILED:werft`/`COMMAND_TIMEOUT:werft` werden höchstens 90 Sekunden erneut geprüft; semantische oder beschädigte Antworten bleiben fail-closed. Die Änderung ist durch Unit- und CI-Checks belegt, aber selbst kein Live-Gate.

Es wird genau ein neuer `[run-real-upgrade-rollback]`-Marker auf dem unveränderten neuen Main-Kandidaten verwendet. Bei Erfolg müssen Vorwärts-Upgrade, Finish, Workload-/Dienstprüfung, expliziter Rollback und erneutes Finish auf demselben Ubuntu-24.04-Host vollständig nachgewiesen werden. Bei Fehler bleibt die Evidence negativ und der Countdown bei **47/100**; `productionReady=false`.

## Live-Upgrade-/Rollback-Evidence für e4addfa (2026-11-29)

Der exakte Main-Commit [e4addfa7883d9848b580521945255eb15c0133ba](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e4addfa7883d9848b580521945255eb15c0133ba) bestand den einmaligen privilegierten Lauf [46254018313](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313) auf Ubuntu 24.04 amd64. Der Upgrade-/Rollback-Job [141319179532](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313/job/141319179532) installierte Baseline 0.2.0~dev3, führte Upgrade/Finish auf 0.2.0~dev4 aus, prüfte zwei bereite Demo-Allocations sowie Controller-/Agent-Dienste und führte anschließend den expliziten Rollback mit Finish auf die Baseline aus. Nach dem Rollback waren Version, Workload und Dienste wieder geprüft bereit.

Das Artefakt [15307206695](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313/artifacts/15307206695) hat den Digest sha256:c20c2bf50f41a4b8781117f4a8e30a026c66da3577bbea4e7b3c0a0c93be0986. Paketdigests: Baseline dca8558ff9331b52f1ee45643c07a487fab9511c5513362a2c0e35b0f37b71b1, Ziel 01a51077932bae70b65eb34e93d8983f775043046a933ca1052df0cff7838530. Die JSON-Evidence bleibt ausdrücklich unqualified-lab-mechanics-only und productionReady=false. Countdown-Punkte 71, 72, 75, 76, 77, 78 und 80 sind damit mechanisch belegt; 73 Datenmigration, 74 API-Kompatibilität und 79 Downgrade-Grenzen bleiben offen. Ein immutable RC, Signierung/Provenienz, Load/Soak, SBOM, Maintainer-Feedback und Go/No-Go fehlen weiterhin.


## Same-Schema-/API-Live-Lauf für den nächsten Kandidaten (2026-11-29)

Nach [PR #611](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/611) prüft der
Upgrade-/Rollback-Harness zusätzlich `schema=2` vor/nach Upgrade und Rollback sowie
jeden konfigurierten Controller über `werft health --all --json` mit erwarteter Version.
Der Nachweis `same-schema-v2-no-migration-required` ist für dev.3 → dev.4 die explizite
Migrationsaussage; `same-schema-explicit-only` dokumentiert die Downgrade-Grenze.
Ein neuer, einmaliger Marker-Lauf ist erforderlich, weil die Evidence-Struktur geändert
wurde. Alte Laufdaten werden nicht wiederverwendet; bis zum Ergebnis bleiben Countdown
54/100 und `productionReady=false`.


## Negativer Upgrade-Harness-Lauf (2026-11-29)

Der Marker-Lauf [46256196829](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46256196829) auf Commit `8818dbad781c3d5cfa74fd1337d55ff9cd53ac54` scheiterte in der Harness-Stufe `workload`, bevor ein Upgrade-/Rollback-Schritt ausgeführt wurde. Die Schema-Erweiterung enthielt ein falsch geschlossenes Python-Heredoc (`<<'PY"`); außerdem war die Trap-Evidence bei leeren Schemafeldern nicht robust. Das Artefakt [15307558559](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46256196829/artifacts/15307558559) ist mit Digest `sha256:f9cc0e6c0ef15b17cca13b117e59b830c8008faaff92347beca4dbbb77857952` dokumentiert. Dieser negative Harness-Nachweis schließt kein Production-Gate. PR [#613](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/613) korrigiert nur die Testinfrastruktur; danach ist genau ein korrigierter Marker-Lauf vorgesehen. Countdown bleibt 54/100 und `productionReady=false`.

## Korrigierter Upgrade-/Rollback-Harness — genau ein Marker-Lauf (2026-11-29)

PR [#613](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/613) ist als Commit `07d82d6a19bd4af5771d28e4c63dc7bc7f84e796` gemergt. Die automatischen Checks des Korrektur-Heads waren erfolgreich; der negative Harness-Lauf bleibt als Testinfrastruktur-Evidence erhalten. PR [#614](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/614) wird mit dem exakten Merge-Titel `[run-real-upgrade-rollback] docs: request corrected compatibility evidence marker run (#614)` gemergt, damit genau ein privilegierter Ubuntu-24.04-Lauf auf dem korrigierten unveränderten Kandidaten startet. Nur ein bestandenes Ergebnis darf Migration (same-schema-v2-no-migration-required), API-Health-Kompatibilität und die explizite Downgrade-Grenze als Countdown-Punkte 73, 74 und 79 bewerten. Bis zum Ergebnis bleibt der Stand 54/100, `productionReady=false` und No-Go.

## Same-Schema-/API-/Downgrade-Evidence bestanden (2026-11-29)

Der korrigierte Marker-Lauf [46257572299](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257572299) auf dem unveränderten Commit `7cb9093fe2b7e24e3450377ee8eba5c6a9570991` lief auf Ubuntu 24.04 amd64 bis `stage=complete`. Neben Upgrade/Finish und explizitem Rollback/Finish prüfte der Harness State-Schema 2 vor/nach beiden Richtungen sowie `werft health --all --json --expected-version`. Die Ergebnisdatei [15308319627](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257572299/artifacts/15308319627) hat Digest `sha256:f2b5c3fbede70e88f422dde5d29b9474723436dde6a80435e25d8a60add7db83`; Baseline- und Zielpaket sind mit `48eaf83e69d4a38b80ec2ecc3ed93f902e1c25eb2e7904795d5697b6bb9fa7dc` und `6fb0bd60acfeb02c23b2f9b4ae5175856f3752be33cde3964f8c63c94768a2e9` gebunden.

Die Aussage lautet explizit `same-schema-v2-no-migration-required`, die Grenze `same-schema-explicit-only`, und `productionReady=false`. Damit sind Punkte 73, 74 und 79 auf dieser unqualifizierten Labormechanik geprüft; der Countdown steht bei 57/100. Die Evidence ist kein Production-Nachweis. Als Nächstes folgen unveränderlicher RC, Load/Soak/Leak, SBOM, Signierung/Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go/No-Go.


## Bounded Load-/Soak-Lauf — Labor-Evidence (2026-11-29)

Der einmalige Marker-Lauf [46259728355](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355) auf dem unveränderten Commit `14e83ed45216491f47ef72024a4d3b26ffd48448` hat den neuen bounded Harness auf Ubuntu 24.04 amd64 ausgeführt. Der Job [141337025854](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355/job/141337025854) lief 60 Sekunden mit 1-Sekunden-Intervall und zwei Replikas: 56/56 ready Samples, 112 erfolgreiche Requests, keine Health-/Request-Fehler, RSS-Wachstum 7.316 KiB unter 16.384 KiB und `leakCheck=passed`. Das Artefakt [15309955750](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355/artifacts/15309955750) ist mit `sha256:0747188e49d0a8b14cdadbd7a183e27336e4c3339837abeef5096ec7886b8c46` gebunden; der Paketdigest ist `7a9829c0efa10203c3d3f66b996aa14ac48bffcad5b08df5d960886a14448b13`.

Diese Evidence ist ausschließlich `unqualified-lab-mechanics-only; not production evidence` und trägt `productionReady=false`. Sie dokumentiert die bounded Mechanics der Punkte 81–86. Die explizite Fehlerjournal-/Leak-Review (Punkt 87), der unveränderliche RC, SBOM/Signierung/Provenienz, Feedback, Maintainer-Prüfung und Go/No-Go sind weiterhin offen. Der Tracker steht bei **63/100**.


## Negativer Journal-/Leak-Review-Lauf (2026-11-29)

Nach PR [#623](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/623) wurde der Merge-Commit [97a5d2b0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/97a5d2b08c674ce7e4c1e38dcf1bcaf75bd71082) mit dem exakten `[run-real-load-soak]`-Marker ausgeführt. Der Live-Lauf [46263773731](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46263773731) auf Ubuntu 24.04 amd64 erreichte 56/56 ready Samples, 112 erfolgreiche Requests, null Health-/Request-Fehler und 6.644 KiB RSS-Wachstum bei 16.384 KiB Grenzwert. Die explizite Journalprüfung meldete `errorLines=1`, `knownTransientMarkers=0`, `unexpectedErrorLines=1`, `leakMarkers=0`; deshalb blieb `errorLogReview.review=failed`. Der einzelne Marker ist nicht identifiziert und wird nicht weiter allowlisted. Das Artefakt [15311471789](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46263773731/artifacts/15311471789) hat Digest `sha256:9d1f891049cc969a7f0ad29e2bfa32d67c07ab3b4a42137c9d0b397fca0d43db`. Punkt 87 bleibt offen; der Countdown bleibt **63/100**, die Evidence ist `unqualified-lab-mechanics-only; not production evidence`, und `productionReady=false`.

Nächster Schritt ist die Ursachenanalyse dieses unbekannten Journal-Markers auf einem frischen Runner. Ein neuer Review-Lauf darf erst nach konkreter Ursachen-Evidence oder einer korrigierten, fail-closed Implementierung stattfinden; Fixtures, Rohlogs oder eine unbelegte Allowlist schließen das Gate nicht.

## Same-Commit-Evidence-Konsolidierung (PR #694)

Der Checker \
`scripts/check-native-rc-evidence-consolidation.py` ist in CI eingebunden. Er erhält den expliziten RC-Tag und die explizite RC-Source-SHA aus dem Tracker und prüft:

- RC-Tag, `refs/tags` und Source-SHA;
- Paket-SHA-256 sowie RC-/VM-/Upgrade-/Load-Artefaktdigests;
- `release/native-qualification.json` gegen exakt denselben Source-Commit;
- `docs/STATUS.md`, `docs/ROADMAP.md` und dieses Runbook gegen Tag, Source-SHA, Paketdigest und `productionReady=false`;
- dass die Punkte 91–95 offen bleiben und die Entscheidung `no-go` bleibt.

Der aktuelle Bericht ist erwartungsgemäß blockiert: \
`v0.2.0-rc.1` zeigt auf \
`db27ffd49965aea952e13826e0899960b4a5898a`, aber die Qualification-Datei ist noch nicht auf diesen RC gebunden; die GitHub-Pre-Release ist nicht unveränderlich und hat keine Assets. Die Prüfung ist nur Konsolidierungstooling und schließt kein Live-Gate. Eine spätere erfolgreiche Konsolidierung darf nur mit einem unveränderten RC und echten taggebundenen Nachweisen erfolgen.


## Safefile-Parent-Grenze — PR #716 (2026-12-05)

Der Sicherheits-PR [#716](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/716) wurde mit [9d6725d6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9d6725d64f662c6dd5ff6d16b184bb7601d8056a) gemergt. internal/safefile weist atomare Schreibvorgänge über nicht vertrauenswürdige direkte Parents (fremder Owner oder group/other-writable) zurück, erlaubt root-owned sticky Staging wie /tmp und hält Read-Pfade für private application-owned Volume-Daten funktionsfähig. Symlink- und writable-Parent-Prüfungen gelten weiterhin für alle vorhandenen Komponenten. Die Regression TestRefusesWritableParent und der Root-only Volume-CLI-Test liefen im Native-Workflow [47482305689](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305689) erfolgreich; Real-etcd [145555923226](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305689/job/145555923226) war erfolgreich.

Dies ist eine nach dem RC-Freeze erfolgte Security-/Runtime-Härtung. Sie ist keine unveränderte-RC-Evidence und schließt keinen Countdown-Punkt. Die privilegierten Real-VM-, Upgrade/Rollback-, PITR- und Load/Soak-Läufe wurden nicht ausgeführt.
