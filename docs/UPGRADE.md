# Update-Abschluss mit Laufzeitprüfung — dev.4

**Same-Schema-Controller-Hostupdater, keine vollständige Upgrade-Orchestrierung.**
`upgrade apply` und `upgrade recover` heben den clusterweiten Wartungs-Lock nicht mehr
nach einem bloßen Status-Read auf. Sie enden in `awaiting-runtime-qualification`.
Der vorherige voreilige Abschluss ist durch Regressionstests abgedeckt.

Signaturprüfung, Installationsjournal und Recoveryargumente: RECOVERY.md.
Vorher Quell-/Ziel-Version, Schema, Agentkompatibilität, Backups und verfügbares Quorum
kontrolliert festlegen. Docker/etcd/PostgreSQL werden vom Paketupdater nicht aktualisiert.
Keine autonome Wiederaufnahme von Datenmigrationen oder Ersatz unbestätigter Writer.

```sh
sudo werft health --all --json --expected-version 0.2.0-dev.4
sudo werft-ops upgrade finish \
  --journal /var/lib/werftkern/updates/ACTUAL_DIGEST/journal.json \
  --confirm-operation ACTUAL_OPERATION_ID
```

`health` kontaktiert jeden KONFIGURIERTEN Endpoint direkt. Ein alter/nicht erreichbarer
Controller kann nicht durch Failover auf einen anderen grünen Controller verborgen
werden. Das erkennt keinen absichtlich aus der Konfiguration weggelassenen Controller.
Eine unabhängige vollständige Topologie-/Quorumprüfung bleibt nötig.

`finish` prüft Paket/Binary/Services, Cluster-ID, Schema und Zielversion aller konfigurierten
Controller. Drei Beobachtungen im Abstand von sechs Sekunden verlangen aktuelle,
fortschreitende Heartbeats, bekannte gesunde Nodes, richtige Workload-UID/Generation/Spec,
passende Replikazahl und tatsächlich ready beobachtete aktive Allocations. Unbekannte
oder veraltete Ausführung blockiert den Abschluss. Pausierte Anwendungen dürfen keine
aktive Allocation haben. Dies ist Laufzeitvertragsprüfung, kein HTTP-/SQL-Geschäftstest.

Der Abschlussintent wird VOR dem Entsperren gespeichert. Geht nur die Antwort auf das
Entsperren verloren, prüft die Wiederholung Zustand/Gesundheit und bereits freien Lock,
ohne blind fremde Locks zu lösen. Ein neuer Lock eines anderen Vorgangs blockiert.
Bereits abgeschlossene Journale liefern nur einen historischen Beleg zurück, keine neue
Gesundheitszusage. Keine automatische ablaufende Wartungs-Lease.

## Kandidatenbindung und Nachweisgrenze

Der bisher live geprüfte Kandidat `0901cbefef9d2450e97360a8d85894ad0375cb27`
belegt Installation, Docker-/etcd-Lifecycle sowie Backup/Restore auf Ubuntu 24.04.5
amd64 ([Run 46213713374](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374)).
Dieser Lauf enthielt **keinen** Upgrade-/Rollback-Schritt. Die Punkte 71–80 bleiben daher
offen; ein Unit-Test, ein Journal-Fixture oder ein bereits abgeschlossener Restore-Lauf
darf diese Live-Gates nicht ersetzen.

Für den nächsten qualifizierten Lauf müssen alle Nachweise denselben unveränderten
Kandidaten binden:

1. `candidate.sourceCommit`, Checkout-Commit und `BUILD-INFO.json` müssen identisch
   sein.
2. Paketdigest, Release-Manifest, SBOM und Signatur/Provenienz müssen zu diesem Commit
   gehören.
3. Vorwärts-Upgrade, Daten-/Schema-Prüfung, API-Kompatibilität, Workload-Readiness,
   Dienstneustart und expliziter Rollback müssen als maschinenlesbare Evidence mit
   Journal- und Fehlerlogs gesichert werden.
4. Ein Fehler bleibt ein No-Go: Host nicht wiederverwenden, Evidence erhalten und die
   offene Stufe im Tracker belassen.

`upgrade recover` ist ausschließlich die explizite Reparatur eines unterbrochenen
Journals mit einer erneut signaturgeprüften, Schema-2-kompatiblen Version.

Ein Übergang muss außerdem tatsächlich eine Versionsänderung darstellen. `upgrade apply` verweigert ein Ziel, das bereits installiert ist. `recover` akzeptiert nur die im Journal erwartete Quell- oder Zielversion; eine unerwartete installierte Version bleibt vor Wartungs-Lock und Paketmutation gesperrt. Doppelte Einträge in der Quellen-Allowlist werden als ungültiges Release-Manifest behandelt.

Vor jeder externen Aktion validieren `recover` und `finish` das im Journal persistierte
Zielmanifest vollständig: Formatkennung, SemVer-/Debian-Version, SHA-256-Digest,
`amd64`-Architektur, State-Schema und die begrenzte Quellenliste. Fehlende oder
verfälschte Felder führen zu `RECOVERY_TARGET_INVALID`; ein unvollständiges Journal
wird weder verifiziert noch in den Wartungszustand überführt. Es ist kein
automatischer Downgrade und darf keinen fremden Wartungs-Lock übernehmen. Nach jedem
Recovery-/Rollback-Versuch sind Paketversion, Cluster-ID, Schema, Controller-/Worker-
Health und Workload-UID/Generation/Spec erneut zu prüfen.

## dev.2 nach dev.3

Beide Versionen nutzen StateSchema2. Der Agentvertrag verlangt dennoch eine EINHEITLICHE
Runtimeversion. **Kein N/N−1- oder ungeprüfter Rolling-Upgradepfad.** Für dev.2→dev.3 ist
koordinierte Offlinewartung aller Runtime-Controller/Agenten erforderlich. Neue Installation
auf isolierten Test-VMs ist die hier beschriebene Laborverwendung. Die gepackte dev.3 ist
unsigniert; sie erfüllt absichtlich NICHT die Signaturvoraussetzung einer Produktionsupdatekette.

Für diesen historischen Übergang weiterhin offen: Worker-Wellen, Canary-Strategie, automatischer Quorumnachweis, vollständige
Migrations-/Rückwegqualifikation, fachliche Anwendungsprobe und getrennte Datenbankupdates.

## dev.4: Worker getrennt koordinieren

[Worker-Updatewellen](WORKER-ROLLOUT.md) erlauben ausschließlich das explizite
Schema2-Protokollfenster dev.3 → dev.4, nachdem alle Controller bereits dev.4 betreiben.
Das ist keine beliebige Versionskompatibilität. Der bisherige hostbezogene Updater
orchestriert noch keine vollständige HA-Controllerwelle. Fehlerbelege/Lock dürfen nicht
entfernt werden, um ein Update zu erzwingen. Ein `.deb`-Dateiname genügt nie zur Freigabe.
## Same-Schema-Kompatibilitätsnachweis für den Native-Single-Host-RC

Der Native-Upgradepfad dev.3 → dev.4 verwendet weiterhin State-Schema 2. Eine echte
Schema-Migration ist für diese Release-Kante daher **nicht erforderlich**; der Live-Harness
muss den Status vor dem Upgrade, nach dem Finish und nach dem Rollback mit
`schema=2` prüfen und diesen Befund in der redigierten Evidence speichern. Zusätzlich
prüft `werft health --all --json --expected-version VERSION` jeden konfigurierten
Controller direkt auf Bereitschaft, erwartete Runtime-Version, Cluster-Identität und
State-Schema. Das ist API-/Wire-Kompatibilitätsnachweis für die unterstützte Kante, kein
Versprechen beliebiger Versionsmischung.

Der explizite Rückweg ist nur ein **gleiches State-Schema auf demselben Host**: Er verlangt
das abgeschlossene Vorwärtsjournal, den exakten Ziel-/Paketdigest, dieselbe Schema-Nummer,
den verschlüsselten Pre-Update-Backup und einen signierten, erlaubten Baseline-Quellwert.
Es gibt keinen automatischen Downgrade, keinen N/N-1-Rolling-Support und keine
Cross-Host-/Site-Wiederherstellung. Ein negativer oder unvollständiger Nachweis lässt das
Journal im Wartungszustand und darf nicht als Production-Gate zählen.
