# Echte Ubuntu-Qualifikation – hier NICHT ausgeführt

`ubuntu-vm.sh` läuft nur als root und mit `WERFT_DISPOSABLE_VM=1` auf einer frischen,
wegwerfbaren Ubuntu-24.04-amd64-VM mit systemd/cgroup v2. Bestehende Cluster werden abgewiesen.
Für einen verwertbaren Nachweis müssen Quell-Commit und Paket identisch gebunden sein:
`WERFT_CANDIDATE_COMMIT` muss der vollständige SHA des ausgecheckten Quellstands sein;
das Skript prüft ihn zusätzlich gegen `BUILD-INFO.json` im Debian-Paket.
Die Umgebung benötigt vertrauenswürdige Ubuntu-Paketquellen mit `docker.io` und `etcd-server`.

```bash
sudo env WERFT_DISPOSABLE_VM=1 \
  WERFT_CANDIDATE_COMMIT="$(git rev-parse HEAD)" \
  WERFT_CANDIDATE_RUN_ID=manual \
  WERFT_CANDIDATE_WORKFLOW=manual \
  bash tests/e2e/ubuntu-vm.sh \
  "$PWD/dist/werftkern_0.2.0~dev4_amd64.deb"
```

Der Test installiert echte Pakete, startet echte Dienste, lädt das mitgelieferte Image,
prüft Container-Sicherheitsoptionen und HTTP, startet Controller/Agent/etcd neu,
prüft unveränderte Container-IDs beim Service-Neustart, skaliert, rollt zurück und löscht.
Der Ergebnisdatensatz entsteht ausschließlich auf der tatsächlich ausführenden VM und
enthält Commit-, Workflow-, Paketnamen- und SHA-256-Identität. Ein ungebundener oder
signierter/qualifizierter Fremdbaustein wird abgewiesen.
Ein abgebrochener Test bleibt fehlgeschlagen. Keine Erfolgsdatei wird vorab mitgeliefert.
Bei Fehlschlag bleiben Schlüssel und Daten zur Diagnose erhalten. VM danach bewusst entsorgen.

## Zusätzliche Multi-VM-Abnahme (offen)

Drei frisch provisionierte VMs im selben privaten Netz verwenden. Controller installieren;
Worker gemäß `docs/INSTALL-UBUNTU-DE.md` beitreten lassen. Dann mindestens prüfen:

1. `demo` mit drei Replikaten läuft verteilt; alle privaten HTTP-Endpoints sind erreichbar.
2. `werft node drain worker-2` erhält Readiness, entfernt erst danach dessen Container.
3. Verbindung eines Workers zur API gezielt unterbrechen: nach >30 Sekunden muss der Node
   `Unknown` sein. Seine Reservierungen bleiben; kein ungeprüfter Ersatz auf einem anderen Node.
4. Verbindung wiederherstellen: derselbe Node/Agent nimmt seine Journal-Identität wieder auf.
5. Neu verbundenes geklontes Agent-InstanceID wird mit `NODE_ALREADY_CLAIMED` abgelehnt.
6. Controllerhost neu starten. Dieselbe Cluster-ID, CA, etcd-Daten und laufende Container erhalten.
7. DNS-/Internet-Ausfall nach Installation: die mitgelieferte Demo braucht keinen Registry-Pull.
8. Docker-Neustart, Diskdruck, Paketupdate/Deinstallation und CA-Ablauf separat qualifizieren.

Diese Anleitung ist kein automatisierter Multi-VM-Test und kein bestehender Erfolgsnachweis.
Keine Produktionsdaten oder bestehenden Unternehmenscluster verwenden.

Der Kubernetes-Lauf `kubernetes-real.sh` verlangt zusätzlich die exakte Umgebungsvariable
`WERFT_DISPOSABLE_CLUSTER_ATTESTATION=WERFTKERN-DISPOSABLE-K0S-ONLY`. Vor jedem mutierenden
Schritt prüft `scripts/check-e2e-k01-preflight.py`, dass Assets und Plan absolute, nicht
symbolische Dateien sind und das Management-Root kein breites Systemverzeichnis ist.
Fehlende oder unsichere Vorbedingungen beenden den Lauf mit Status `BLOCKED` und Exit 3;
es werden dabei keine Cluster- oder Cloud-Aktionen ausgeführt.

Alpha2 ergänzt im Skript echte Secretdatei-Bindprüfung per Docker, verschlüsseltes logisches
Backup/Inspect sowie Pause/Resume. Temporäre Secrets/Backupkeys liegen außerhalb der
Evidence-Uploadliste. Auch diese neuen Schritte wurden hier nicht auf Ubuntu ausgeführt.
Ein Hostreboot-/Cross-Host-Restoretest ist damit ausdrücklich noch nicht abgedeckt.


## Begrenzter Load-/Soak-Lauf (angefordert, noch kein Nachweis)

Der CI-Lauf `[run-real-load-soak]` verwendet `tests/e2e/ubuntu-load-soak.sh` auf einer frischen
Ubuntu-24.04-amd64-VM. Er ist auf höchstens 300 Sekunden und zwei Demo-Replikate begrenzt,
bindet Quell-Commit und `BUILD-INFO.json` des Debian-Pakets und misst echte Controller-/Agent-/etcd-
Ressourcen, CLI-/Health-Checks und lokale Demo-HTTP-Endpunkte. Das Ergebnis enthält immer
`productionReady=false` und `unqualified-lab-mechanics-only; not production evidence`; erst ein
vollständiger Live-Lauf für den unveränderten Kandidaten darf diesen Gate bewerten.


## Einmaliger Live-Lauf: Journal-/Leak-Review

Nach dem Merge von PR #619 wird genau ein `[run-real-load-soak]`-Marker-Lauf auf dem unveränderten Main-Commit ausgeführt. Der Harness prüft bounded Load-/Soak-Mechanik und eine zeitlich begrenzte systemd-Journalprüfung für Controller, Agent und etcd. Nur eine Evidence mit `errorLogReview.review=passed`, null Fehler-/Leak-Markern, passender Paket-`BUILD-INFO` und `productionReady=false` ist gültig. Dieser Lauf bleibt `unqualified-lab-mechanics-only; not production evidence`; ein Fehlschlag lässt Punkt 87 offen.


## Einmaliger Live-Lauf: Journal-/Leak-Review nach expliziter Allowlist

Nach dem Merge von PR #621 wird genau ein neuer `[run-real-load-soak]`-Marker-Lauf auf dem unveränderten Main-Commit ausgeführt. Der Harness klassifiziert den bekannten transienten Marker `heartbeat_failed; keeping last durable desired state` separat und lehnt jeden anderen Fehler- oder Leak-Marker ab. Die Evidence muss `errorLogReview.review=passed`, `unexpectedErrorLines=0`, `leakMarkers=0`, die exakte Allowlist, passende Paket-`BUILD-INFO` und `productionReady=false` ausweisen. Dieser Lauf bleibt `unqualified-lab-mechanics-only; not production evidence`; ein Fehlschlag lässt Punkt 87 offen.


Der einmalige Ausführungsschritt wird über einen Merge-Commit mit dem exakten Commit-Marker `[run-real-load-soak]` ausgelöst, da der Workflow nur diesen unveränderlichen Push-Marker akzeptiert. Ein übersprungener Job ist kein Live-Nachweis und schließt kein Gate.


## Einmaliger Diagnose-Lauf: redigierte Journal-Zählung pro Dienst

Nach dem Merge von PR #625 wird genau ein `[run-real-load-soak]`-Marker-Lauf auf dem neuen unveränderten Main-Commit ausgeführt. Die Evidence exportiert keine Rohlogs, sondern nur `errorLogReview.byUnit` mit Journal-, Fehler-, bekannter-Transient- und Leak-Zählungen je systemd-Dienst. Der Lauf darf den unbekannten Marker nicht allowlisten: `productionReady=false`, `unqualified-lab-mechanics-only; not production evidence`; Punkt 87 bleibt offen, bis die Ursache konkret belegt ist.
