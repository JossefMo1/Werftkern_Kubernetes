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

Die bestehende ci.yml besitzt den manuellen Parameter `run_real_vm_e2e`. Für den exakten Kandidaten kann der Lauf weiterhin mit `run_real_vm_e2e=true` gestartet werden. Zusätzlich akzeptiert die Workflow-Grenze einen ausdrücklich markierten Merge-Push des unveränderten Kandidaten auf `main`, wenn die Commit-Nachricht `[run-real-vm-e2e]` enthält. Dieser einmalige Marker ist ein Connector-kompatibler Ausführungsweg, wenn Tag-Erstellung und Workflow-Dispatch nicht verfügbar sind; gewöhnliche Main-Pushes starten den privilegierten Job nicht. Der Marker ist nur ein Trigger und schließt kein Gate: Commit-, Paket-Digest-, Evidence-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- und Signaturprüfung bleiben verpflichtend. Zusätzlich läuft der reale etcd-Test auf einem ephemeren Ubuntu-Runner.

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

Der Workflow läuft nur nach `workflow_dispatch` mit `run_real_upgrade_rollback=true` oder nach genau einem Main-Push mit `[run-real-upgrade-rollback]`. Die bisherige Live-Evidence eines älteren Commits darf für den geänderten Kandidaten nicht wiederverwendet werden.

## Abschluss

Erst wenn der Native-Single-Host-Vertrag, die Artefaktsignierung, die Runbooks und die Go/No-Go-Prüfung erfolgreich sind, darf die Version als Production Release veröffentlicht werden. Die Release Notes müssen die zurückgestellten HA-, Kubernetes- und Site-Recovery-Funktionen sichtbar nennen.
## Restart-Readiness-Korrektur vor dem nächsten Live-Lauf (PR #607)

Der erste korrigierte Upgrade-Lauf [46252064050](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46252064050) scheiterte nach dem erfolgreichen Baseline-Setup und der Demo-Readiness unmittelbar nach dem kontrollierten systemd-Neustart mit `COMMAND_FAILED:werft`. PR [#607](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/607) (Merge [4e75aa1b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4e75aa1b3299e7b06046db3476168ac72af96466)) ergänzt dafür eine begrenzte Status-Readiness-Wartephase: nur die transienten Prozessfehler `COMMAND_FAILED:werft`/`COMMAND_TIMEOUT:werft` werden höchstens 90 Sekunden erneut geprüft; semantische oder beschädigte Antworten bleiben fail-closed. Die Änderung ist durch Unit- und CI-Checks belegt, aber selbst kein Live-Gate.

Es wird genau ein neuer `[run-real-upgrade-rollback]`-Marker auf dem unveränderten neuen Main-Kandidaten verwendet. Bei Erfolg müssen Vorwärts-Upgrade, Finish, Workload-/Dienstprüfung, expliziter Rollback und erneutes Finish auf demselben Ubuntu-24.04-Host vollständig nachgewiesen werden. Bei Fehler bleibt die Evidence negativ und der Countdown bei **47/100**; `productionReady=false`.
