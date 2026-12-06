# Governance

Initial model: maintainer-led experimental project. The repository owner appoints maintainers
using GitHub permissions; this document grants no account access and names no unconfirmed team.

API/architecture/security changes need a written decision with alternatives, migration impact,
negative tests and rollback limits. Breaking changes remain possible during alpha but must be
announced and tested. Do not silently change persisted state or reuse identities.

Source merges and production releases are different decisions. The owner must configure branch
protection, required reviews/checks and a protected release environment in GitHub. Files in this
repository cannot enforce those repository settings by themselves. A public alpha is not GA.

Security concerns use SECURITY.md. Contributions are reviewed on technical substance. Be respectful;
no harassment, disclosure of personal data or publication of secrets. Moderation is exercised by
appointed repository maintainers, not an unstaffed or fictitious committee.

## Production-RC-Maintainerprüfung (Prozessdefinition)

Für den ersten Native-Single-Host-Release muss die Maintainerprüfung auf einem
unveränderten, exakt identifizierten Kandidaten erfolgen. Die prüfende Person
darf nicht die alleinige Implementierung des geprüften Changes sein und benötigt
lesenden Zugriff auf Repository, Actions-Evidence und Release-Metadaten.

Die Prüfung dokumentiert in einem GitHub-Issue oder Release-PR mindestens:

1. Candidate-Tag, Source-Commit, Paket-/Artefakt-Digests und die Bindung aller
   Evidence an denselben Commit.
2. Erfolgreiche Unit-, Race-, Static-, Source-/Privacy-, Dependency- und
   Vulnerability-Checks.
3. Ubuntu-24.04-amd64-Installation sowie Docker-/etcd-/mTLS-/Controller-/
   Worker-/Dashboard-/CLI- und Workload-Lifecycle-Evidence.
4. Dienst- und etcd-Neustart, Backup/Restore, Upgrade/Rollback, negative
   Autorisierung und begrenzte Load-/Soak-Evidence.
5. SBOM, Signaturen, Provenienz, Release-Manifest, Checksums, Runbooks,
   Einschränkungen und dokumentiertes Nutzerfeedback.
6. Offene Risiken, nicht qualifizierte HA-/Kubernetes-/Cloud-Funktionen und
   eine begründete Go-/No-Go-Entscheidung.

Fehlt ein anwendbarer Nachweis, ist das Ergebnis **No-Go**; Fixtures,
Parser-Ausgaben, alte Kandidaten oder Main-Evidence dürfen nicht als Ersatz
verwendet werden. Die Prozessdefinition weist keine Maintainerrolle zu und
ersetzt keine tatsächliche unabhängige Prüfung. Bis zur dokumentierten Prüfung
bleiben `productionReady=false` und der Release auf Hold.

