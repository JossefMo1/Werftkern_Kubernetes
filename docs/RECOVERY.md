# Updates, Recovery und Datenerhalt

**Kein vollständiges Disaster-Recovery-Produkt.** Implementiert sind separat:
logisches, verschlüsseltes Runtime-Konfigurationsbackup; konservative Referenzzuordnung
auf ein neues Ziel; PostgreSQL-Dump/Restore; signierte Paketprüfung und ein begrenzter
Controller-Host-Update-/Recoveryablauf. Die Restore-/Dashboard-Qualifikation ist für den dokumentierten
Kandidaten live belegt; die Upgrade-/Rollbackqualifikation fehlt weiterhin.

## Native Single-Host Restore-Runbook (Ubuntu 24.04 amd64)

Dieses Runbook gilt für den ersten Production-Scope: ein Controller, ein lokaler Worker,
Docker Engine und ein lokales etcd auf **einem** Ubuntu-24.04-amd64-Host. Es ist kein
HA-, Standort- oder Kubernetes-Recoveryverfahren. Das Konfigurationsbackup enthält keine
Datenbytes und ersetzt weder Datenbank-/Volume-Backups noch unabhängige PKI- und
Schlüsselkopien.

### Voraussetzungen und Schutzgrenzen

1. Einen frischen, entbehrlichen Zielhost verwenden. Kunden-, Entwicklungs- und
   Produktivhosts niemals für den destruktiven Restore verwenden.
2. Vor dem Backup Cluster-ID, Paketversion, Schema, gesunde Node-Heartbeats und die
   Workload-/Allocation-Zustände mit werft status --json, werft health --all --json
   und dem lokalen Journal festhalten. Laufende Änderungen einfrieren.
3. Backup-Key, Mapping und Zielhost getrennt und geschützt bereitstellen. Das Mapping
   muss alte Node-IDs auf vorher registrierte Zielnodes und alte Volumenamen auf freie
   Zielvolumes abbilden. Niemals den Backup-Key in Evidence oder GitHub hochladen.
4. Backup vor dem Restore mit werft backup inspect und dem veröffentlichten SHA256
   prüfen. Ein Digest- oder Paketabweichung, eine wiederverwendete Cluster-ID, ein alter
   Writer oder ein nicht-leerer Zielzustand ist ein Stop-Kriterium.
5. Der Betreiber muss einen signierten Release-Manifest-/Provenienz-Nachweis verwenden.
   Die hier referenzierte Live-Evidence stammt aus einem ausdrücklich unsigned und
   unqualified Testpaket und ist kein Production-Release-Nachweis.

### Ablauf

    # Quelle sichern und Digest außerhalb des Backups notieren
    sudo werft backup create --out /root/config.backup --key-file /root/offline-backup.key
    sha256sum /root/config.backup > /root/config.backup.sha256
    sudo werft backup inspect --file /root/config.backup --key-file /root/offline-backup.key

    # Nur auf einem neuen, leeren Zielcluster mit neuer Identität:
    sudo werft backup restore --file /root/config.backup \
      --key-file /root/offline-backup.key \
      --target-cluster TARGET_CLUSTER_ID \
      --mapping /root/restore-map.json

Nach dem Restore bleibt die Anwendung zunächst pausiert. Erst wenn Zielnodes registriert,
die Zielidentität bestätigt und die pausierte State-Antwort unverändert gesichert wurde,
darf der Betreiber den Resume-Schritt nach dem installierten CLI-/API-Vertrag ausführen.
Danach mindestens zwei aufeinanderfolgende Health-/Statusbeobachtungen abwarten und
die Allocations sowie ihre Readiness prüfen. Erst anschließend den lokalen Dashboard-
Prozess mit einer frischen Session gegen den Zielcluster prüfen. Ein HTTP-503 des alten
Prozesses ist ein Fehler und darf nicht als Restore-Erfolg interpretiert werden; Prozess
stoppen, neu starten, neu authentifizieren und die State-Anfrage wiederholen.

### Nachweis und Freigabeentscheidung

Ein vollständiger Single-Host-Nachweis muss dieselbe sourceCommit, denselben
Paketdigest und denselben Backupdigest in allen Evidence-Dateien tragen:

- ubuntu-vm-result.json mit stage=complete und Exitcode 0;
- candidate-package.json sowie config.backup.sha256;
- restore-source-cluster-id.txt und restore-target-cluster-id.txt mit verschiedenen IDs;
- restore-status-paused.json ohne aktive Allocations und mit pausiertem Workload;
- restore-status-after-resume.json mit Ziel-ID, ready Workload und zwei ready Allocations;
- dashboard-state-after-restore.json mit derselben Ziel-ID und den sichtbaren ready Allocations;
- doctor.txt, Journal und Cleanup-Nachweis.

Die reale Evidence [Run 46213713374](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374)
auf [Ubuntu 24.04.5 LTS amd64](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141193449957)
lief bis stage=complete. Das Artefakt [15291006702](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/artifacts/15291006702)
hat Digest sha256:0e5d77d4749b4e6db10b392b2e6b054878212c34bf0dd3b892c8d76b6699c006,
Paketdigest 1bdad2a9db09373f22b0b51567e3d1f08d72ef90b5189ec5791565ab817463c und
Backupdigest 2758f8657f63c71b0cd3b57cc78c7929dcfc173ce3194d74b15393e94bf8d114.
Damit ist der Restore-/Dashboard-State auf einer neuen Identität reproduziert; es bleiben
jedoch Upgrade/Rollback, Load/Soak, Signierung/Provenienz, Maintainer-Prüfung und Go-/No-Go
offen.

### Fehlerbehandlung und Grenzen

- **Gleiche Cluster-ID:** Restore ablehnen und den unveränderten Zielzustand beweisen.
- **HTTP 503/alte Dashboard-Session:** alten Prozess nicht weiterverwenden; Neustart und
  neue Authentisierung durchführen, dann State erneut sichern.
- **etcd-/Control-/Worker-Fehler:** keine halb restaurierten Daten als gültig markieren;
  Journal und Logs sichern, Zielhost verwerfen und den Restore auf einem frischen Host
  wiederholen.
- **Datenbytes fehlen:** Anwendungsspezifisches Datenbank-/Volume-Backup zurückspielen und
  fachlich prüfen; dieses Runbook stellt nur Runtime-Konfiguration wieder her.
- **Rollback:** keinen alten Node oder Container als Writer reaktivieren. Der alte Cluster
  bleibt bis zur fachlichen Abnahme isoliert; Standortverlust, Quorum-Recovery und
  Cross-Host-Failover sind außerhalb dieses ersten Scopes.

## Konfiguration

```sh
sudo werft backup create --out /root/config.backup --key-file /root/offline-backup.key
sudo werft backup inspect --file /root/config.backup --key-file /root/offline-backup.key
# Nur gegen einen neuen, leeren Zielcluster:
sudo werft backup restore --file /root/config.backup --key-file /root/offline-backup.key \
  --target-cluster TARGET_CLUSTER_ID --mapping /root/restore-map.json
```

Ein Mapping enthält `nodes` (alteID → neueID) und `volumes` (alterName → neuerName).
Zielnodes und freie Zielvolumes müssen zuvor registriert sein. Eigentum wird neuen
Workload-UIDs zugewiesen. Historische Specs werden verworfen, damit Rollback nicht alte
Storagebezüge reaktiviert. Anwendungen bleiben pausiert. Kein alter Node, Allocation,
Zertifikat oder Containerzustand wird als neuer legitimer Writer ausgegeben.

Die Zuordnung restauriert **keine Datenbytes** und löst **kein Source-Fencing** aus.
Für Datenbankmigration: Source-Dump → Zielisolierung → neue Ziel-Datenbank bereitstellen →
SQL-Restore und fachlich prüfen → Traffic umschalten. PostgreSQL-Backupdetails: STORAGE.md.
Für kontrolliert offline gehaltene reguläre Volumedaten existiert jetzt der separate
physische Pfad in VOLUME-BACKUP.md. Er ersetzt weder Live-Snapshots noch Standort-DR.
Nur ein Konfigurationsbackup ist kein ausreichender Schutz produktiver Daten.

## Signierte Hostupdates

Das Release-Manifest (`werftkern-release/v1`) enthält Version, Debian-Paketversion,
SHA256, Schema2, erlaubte Quell-Paketversionen und amd64. Eine Ed25519-Signatur wird
über die **exakten Manifestbytes** geprüft. Der öffentliche Schlüssel wird vom Betreiber
separat als vertrauenswürdig installiert. Private Releasekeys gehören nie ins Repository.

```sh
werft release verify --manifest release.json --signature release.sig \
  --public-key /root/trusted-release-public.pem --package target.deb
sudo werft-ops upgrade apply --manifest release.json --signature release.sig \
  --public-key /root/trusted-release-public.pem --package target.deb --confirm-version VERSION
```

Die Operation schreibt ein lokales Journal, nimmt einen clusterweiten Wartungs-Lock,
erstellt ein logisches Konfigurationsbackup, stoppt nur die lokalen Runtime-Dienste,
installiert das Paket und prüft Status/Version. Der Lock bleibt danach bestehen;
`upgrade finish` in UPGRADE.md prüft die Laufzeit vor der Freigabe. Docker, etcd und
Datenbankdaten werden dabei nicht aktualisiert. Bestehende Prozesse werden nicht allein
wegen einer Managementwartung getötet. Neue Deployments/Bindings sind eingefroren.

Der Wartungs-Lock hat absichtlich keinen automatischen Timeout. Ein abgebrochener
Paketwechsel darf nicht durch einen gleichzeitigen zweiten Hostwechsel verschlimmert
werden. Journal und Lock-ID stehen lokal unter `/var/lib/werftkern/updates/DIGEST/`.
Bei Fehlschlag bleiben Daten und Freeze erhalten. Wiederherstellung mit explizit
signiertem Reparatur-/Rollbackpaket desselben Schemas:

```sh
sudo werft-ops upgrade recover --journal /var/lib/werftkern/updates/DIGEST/journal.json \
  --package repair.deb --manifest repair.json --signature repair.sig \
  --public-key /root/trusted-release-public.pem --confirm-operation OPERATION_ID
```

Das Verfahren gilt nur für Controllerhosts mit Admin-Konfiguration. Worker-Update-
Orchestrierung, Canary-Wellen, automatisch bewiesene verbleibende Quorumgesundheit,
Forward-only-Datenmigrationen und autonome Wiederaufnahme sämtlicher Crashpunkte sind
noch nicht fertig. Der Betreiber muss die anderen Controller vor jedem Wechsel prüfen.
Der zusätzliche finale Check umfasst Versionen, frische Heartbeats und Allocationzustände,
aber **kein** Anwendungs-E2E oder Datenbankrollback. Siehe UPGRADE.md.

Kompletter Standortverlust benötigt zusätzlich unabhängige PKI-/Keybackups, etcd-
Snapshots, Images, Vault-Masterkey und Anwendungsdaten mit geprobter Recovery. Dafür
existiert hier kein qualifiziertes Gesamt-RPO/RTO. Niemals einen leeren etcd-State
initialisieren, um verschwundene produktive Zustände zu übergehen.

## Schemawechsel

Dev.1→dev.2 erfordert die explizite Offline-Prozedur in SCHEMA-MIGRATION.md.
Der Same-Schema-Hostupdater darf sie nicht ersetzen.