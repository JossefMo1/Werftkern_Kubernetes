## Fresh-Runner-Paket-Smoke: Docker Engine, Readiness und fail-closed Auth nach PR #771 (2026-12-06)

[PR #771](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/771) wurde als Merge [31391765e17365e2cfd5c721375ae6c2ac273bd1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/31391765e17365e2cfd5c721375ae6c2ac273bd1) übernommen. Der Fresh-Runner-Smoke prüft auf Ubuntu 24.04 amd64 nun zusätzlich die Erreichbarkeit der installierten Docker Engine (systemd-Readiness plus docker info), validiert Controller-Health und Cluster-Status als JSON mit begrenzten Wiederholungen und wartet vor sowie nach dependency-ordered Neustarts von etcd, Control und Agent. Die negative Secret-Prüfung verlangt jetzt ausdrücklich, dass der Agent-Private-Key vorhanden ist, und prüft anschließend als unabhängiger Account den verweigerten Zugriff; Credential-Inhalte werden nicht ausgegeben.

Die Post-Merge-Prüfungen waren erfolgreich: [Native inklusive Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493678), [Test-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493678/job/146268421927), [Real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493678/job/146268421630), [Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493735) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493777). Frühere Läufe fanden dabei zwei echte Testfehler (fehlquotierter Contract-Marker und fehlende Root-Berechtigung im test -f-Check); beide wurden korrigiert und erst danach als bestanden gewertet.

Die Evidence bleibt ausdrücklich "fresh-runner-package-preflight-only; not immutable RC production evidence". RC3 bleibt unverändert No-Go (Tag-Commit 6fad5ce4f13120d45f5bd0b47e6597dc9a472987), productionReady=false, Countdown **84/100**. Der nächste Kandidat muss als neuer unveränderlicher RC exakt auf Main 31391765e17365e2cfd5c721375ae6c2ac273bd1 getaggt und anschließend durch alle taggebundenen Live-Gates geführt werden.

## Fresh-Runner-Paket-Smoke: Readiness, Neustarts und negative Secret-Autorisierung nach PR #769 (2026-12-06)

[PR #769](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/769) wurde als `5855dbb48616fcc04afb79daaa455de914836160` gemergt. Der Fresh-Runner-Smoke installiert das Debian-Paket auf Ubuntu 24.04 amd64 und führt nun zusätzlich eine begrenzte Controller-Readiness-Wartephase, Neustarts in Abhängigkeitsreihenfolge (`werftkern-etcd.service`, `werftkern-control.service`, `werftkern-agent.service`) sowie eine negative Prüfung der privaten Agent-Schlüsselberechtigung für einen unabhängigen Account aus. Es werden keine Geheimnisinhalte ausgegeben.

Die Post-Merge-Prüfungen waren erfolgreich: [Native inklusive Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47701050642), [Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47701050658) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47701050669). Die Evidence bleibt ausdrücklich `fresh-runner-package-preflight-only; not immutable RC production evidence`; `productionReady=false`.

RC3 bleibt unverändert No-Go (Tag-Commit `6fad5ce4f13120d45f5bd0b47e6597dc9a472987`). Der nächste Kandidat muss als neuer unveränderlicher RC exakt auf Main `5855dbb48616fcc04afb79daaa455de914836160` getaggt und anschließend durch alle taggebundenen Live-Gates geführt werden. Countdown bleibt **84/100**; Punkte 10–13, 57–58 und 91–100 bleiben offen.

## RC3-Live-Gates: No-Go und Installationsfix (2026-12-06)

Der Pre-Release-Candidate [v0.2.0-rc.3](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.3) war exakt an den Tag-Commit `6fad5ce4f13120d45f5bd0b47e6597dc9a472987` gebunden. Build/Attestation, Source/Privacy, Kubernetes-Contracts, Native-Test und Real-etcd liefen erfolgreich. Die taggebundenen [Real-VM](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47670843259/job/146150233979), [Upgrade/Rollback](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47670843259/job/146150233945) und [Load/Soak](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47670843259/job/146150233914)-Läufe scheiterten jedoch beim installierten Setup mit `CREDENTIAL_PARENT_DIRECTORY_UNSAFE`. RC3 bleibt unverändert **No-Go** und wird nicht nachqualifiziert; die Release-Metadaten melden `immutable=false` und keine Assets.

[PR #766](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/766) wurde als `5b11887d46c1e0c0a1a92fcd34a744405edf50a7` gemergt. Der echte [Ubuntu-24.04-Paket-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47695200886/job/146226482952) besteht nun: Debian-Paketinstallation, privilegiertes `werft setup`, etcd/Controller/Agent, mTLS-Health, CLI-Status und Berechtigungsgrenzen. Dieser Lauf ist ausdrücklich Fresh-Runner-Preflight und kein unveränderliches Production-Gate.

Countdown bleibt **84/100**, `productionReady=false`, Entscheidung **no-go**. Für den nächsten Lauf ist ein neuer unveränderlicher RC auf Main `5b11887d46c1e0c0a1a92fcd34a744405edf50a7` erforderlich; RC3 bleibt unverändert.

## RC2-Live-Gates: No-Go und Root-Setup-Fix (2026-12-06)

Der Pre-Release-Candidate [v0.2.0-rc.2](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.2) ist unveränderlich an den Tag-Commit `cd2fda5f00e02d348b861460c7c7c0b386763fb1` gebunden. Build/Attestation, Contracts, Publication-Audit und Real-etcd liefen erfolgreich. Die taggebundenen Ubuntu-Upgrade/Rollback- und Load/Soak-Läufe scheiterten jedoch beide beim Setup mit `PARENT_OWNER_UNTRUSTED`; deshalb wurde kein Production-Gate geschlossen und RC2 wird nicht nachqualifiziert.

[PR #763](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/763) wurde als `a1b514242b557c4a022d90a02c1adc37d71e77b6` gemergt. Root darf damit service-owned Setup-Eltern initialisieren; unprivilegierte Parent-Owner-/Writable-Grenzen bleiben fail-closed. Native-Test, Contracts, Publication-Audit und Real-etcd des PRs waren erfolgreich. Diese Härtung ist nur Preflight-Evidence und kein Production-Gate.

Der Tracker-Sync [PR #764](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/764) wurde als `e9800929199c67257ad193ced6575576ffb2fbe8` gemergt. Countdown bleibt **84/100**, `productionReady=false`, Entscheidung **no-go**. Für einen neuen RC ist ein neuer Tag auf dem aktuellen Main und ein vollständiger taggebundener Live-Lauf erforderlich; RC2 bleibt unverändert.

## QA-Vertrag für historische dev.3-Kompatibilität nach PR #761 (2026-12-06)

[PR #761](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/761) ergänzt einen Contract-Test für den historischen Native-Kompatibilitätspfad. Der Test bindet den exakten dev.3-Commit, verlangt bei fehlender Historie den fail-closed-Status `previousAgentCompatibilityVerified=false` und stellt sicher, dass der echte Vorgänger-Test nur bei `WERFT_COMPAT_BASE_AVAILABLE=true` läuft. Externe Bundles bleiben an Manifest und SHA-256 gebunden; Mock-Fallbacks sind ausgeschlossen.

Die PR- und Post-Merge-Checks waren erfolgreich: [PR Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664029422), [PR Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664029395), [PR Publication Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664029382), [Post-Merge Native inkl. Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664415986), [Post-Merge Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664415945) und [Post-Merge Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664415941).

Dies ist QA-/CI-Vertragsevidence und kein Live-Production-Gate. Issue #8 bleibt offen; Countdown **84/100**, `productionReady=false`, die RC1-No-Go-Entscheidung und die offenen Punkte 10–13, 57–58 sowie 91–100 bleiben unverändert.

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

## Discovery-Zonen-Härtung nach PR #735 (2026-12-05)

[PR #735](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/735) schreibt die dynamische CoreDNS-Zone aus `werft discovery` jetzt atomar mit Dateimodus `0600` statt `0644`. Die Zone enthält Live-Workload-Endpunkte und bleibt damit auf den bereits unprivilegierten Service-Pfad begrenzt. Der neue Go-Test `TestDiscoveryZoneIsPrivate` prüft den effektiven Modus.

PR-Native [47579821516](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47579821516), PR-Contracts [47579821451](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47579821451), PR-Source/Privacy [47579821461](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47579821461) sowie die Post-Merge-Prüfungen Native [47580803448](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47580803448), Contracts [47580803408](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47580803408) und Source/Privacy [47580803418](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47580803418) waren erfolgreich; der Native-Lauf enthielt einen erfolgreichen Real-etcd-Job.

Diese Änderung ist automatisierte Security-/Runtime-Preflight-Evidence für künftige Kandidaten. Der unveränderte RC1 bleibt auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**; kein Production-Gate wurde geschlossen.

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

# Aktueller Produktionsstand — 2026-12-05

> Dieser Abschnitt ist der maßgebliche Stand für den ersten Native-Single-Host-Release. Ältere Laufberichte und Handoffs weiter unten bleiben historische Evidence und dürfen nicht als aktueller Status interpretiert werden.

## Runtime-Verzeichnisgrenze nach PR #713

- [PR #713](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/713) wurde als Merge [758313fd4da2242a387c5f9429105f690386f95b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/758313fd4da2242a387c5f9429105f690386f95b) übernommen.
- Vor `MkdirAll` werden bestehende Parent-Verzeichnisse auf Symlinks, Eigentümer und Schreibbarkeit geprüft. Secret- und Volume-Roots müssen danach `0700` besitzen und dem effektiven Service-User gehören.
- Regressionen zeigen, dass symlink-basierte Parent-Umleitungen keine Secret- oder Volume-Roots im Zielverzeichnis erzeugen.
- Native [47475814039](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47475814039), Kubernetes/Contracts [47475813988](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47475813988) und Source/Privacy [47475813958](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47475813958) waren erfolgreich; Native-Test und Real-etcd waren erfolgreich. Privilegierte VM-, Upgrade/Rollback-, Load/Soak- und PITR-Jobs wurden planmäßig übersprungen.
- Diese nach dem RC-Freeze gemergte Security-Härtung schließt kein Production-Gate. RC1 bleibt unverändert auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**.

## mTLS-Credential-Parent-Grenze nach PR #710

- [PR #710](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/710) wurde als Merge [7bf3634e4f4036772d565f88f749d57dc63019ab](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7bf3634e4f4036772d565f88f749d57dc63019ab) übernommen.
- readCredential weist jetzt alle group/other-writable Parent-Verzeichnisse sowie untrusted Owner-Konstellationen fail-closed ab. Root-owned sticky Temp-Verzeichnisse wie /tmp bleiben für isolierte Testpfade zulässig; die no-follow-/Regular-File-Prüfungen bleiben aktiv.
- Regressionstest: TestClientFilesRejectsWritableCredentialParent prüft ein group-writable Credential-Verzeichnis.
- Native [47470712120](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47470712120), Kubernetes/Contracts [47470712124](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47470712124), Source/Privacy [47470712109](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47470712109) und Real-etcd waren erfolgreich. Privilegierte VM-, Upgrade/Rollback-, Load/Soak- und PITR-Jobs wurden planmäßig übersprungen.
- Die nach dem RC-Freeze gemergte Security-Härtung schließt kein Production-Gate. RC1 bleibt unverändert auf db27ffd49965aea952e13826e0899960b4a5898a, Countdown **84/100**, productionReady=false, Entscheidung **no-go**.

## Restore-Zielzustand gegen stale Receipts gehärtet nach PR #707

- [PR #707](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/707) ist als Merge [`e95c2e2017495e0ad8928a262297c0ea4bdcca73`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e95c2e2017495e0ad8928a262297c0ea4bdcca73) in `main` übernommen.
- `PrepareRestoreMapped` weist Zielzustände mit alten Idempotency-Receipts jetzt mit `RESTORE_TARGET_NOT_EMPTY` ab. Workloads und Allocations werden beim Restore bewusst verworfen; veraltete Receipts dürfen danach keine alten Erfolge mehr liefern.
- Regressionstest: `TestEncryptedBackupRestoreIsPausedAndRekeys` prüft die fail-closed Zielzustandsgrenze. PR-[Native 47464328650](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47464328650), [Kubernetes/Contracts 47464328643](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47464328643) und [Source/Privacy 47464328619](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47464328619) waren erfolgreich; Real-etcd war erfolgreich.
- Privilegierte Ubuntu-VM-, Upgrade/Rollback-, Load/Soak- und PITR-Jobs wurden im PR-Kontext planmäßig übersprungen. Die nach dem RC-Freeze gemergte Recovery-Härtung schließt kein Production-Gate.
- Main steht auf `e95c2e2017495e0ad8928a262297c0ea4bdcca73`; RC1 bleibt unverändert auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**.

## Primär-Endpunkt-Reihenfolge nach PR #704

- [PR #704](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/704) ist als Merge [`d5e297ef4933f26a1e0c94cb2801529a7d35e87b`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d5e297ef4933f26a1e0c94cb2801529a7d35e87b) in `main` übernommen.
- Der API-Client verwendet bei gesetzter `server`-Adresse diese Adresse deterministisch zuerst. Die `servers`-Liste wird als geordnete Failover-Liste dedupliziert; mehr als fünf eindeutige Endpunkte werden fail-closed abgewiesen.
- Regressionstests prüfen Primärreihenfolge, HA-Deduplizierung und die Endpoint-Obergrenze. PR-[Native 47457911775](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47457911775), [Kubernetes/Contracts 47457911764](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47457911764) und [Source/Privacy 47457911785](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47457911785) waren erfolgreich.
- Privilegierte Ubuntu-VM-, Upgrade/Rollback-, Load/Soak- und PITR-Jobs wurden im PR-Kontext planmäßig übersprungen. Die nach dem RC-Freeze gemergte Runtime-Härtung schließt daher kein Production-Gate.
- Main steht auf `d5e297ef4933f26a1e0c94cb2801529a7d35e87b`; RC1 bleibt unverändert auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**.

## Join-/Endpoint-Härtung nach PR #702

- [PR #702](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/702) validiert im Worker-Join jetzt die vollständige primäre und Failover-Endpunktliste, bevor `agent.json` geschrieben wird. Manipulierte oder nicht TLS-geschützte `servers`-Einträge werden mit `JOIN_BUNDLE_INVALID_OR_EXPIRED` fail-closed abgewiesen.
- Regressionstest: `TestValidateJoinClientRejectsUntrustedFailoverEndpoint`.
- PR-Checks: [Native 47454635409](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47454635409), [Kubernetes/Contracts 47454635495](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47454635495), [Source/Privacy 47454635474](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47454635474) erfolgreich.
- Post-Merge: [Native 47455183239](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47455183239) und real-etcd erfolgreich, [Kubernetes/Contracts 47455183236](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47455183236) sowie [Source/Privacy 47455183233](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47455183233) erfolgreich; privilegierte Real-VM-, Upgrade/Rollback-, Load/Soak- und PITR-Jobs wurden planmäßig übersprungen.
- Main-Commit: `83d7264bc45b568192e400516bcd29bdff36c086`. RC1 bleibt unverändert auf `db27ffd49965aea952e13826e0899960b4a5898a`; Countdown **84/100**, `productionReady=false`. Diese Härtung ist keine RC-/Production-Evidence.

## Runtime-/Security-Härtung nach PR #696

- Main-Commit: [`da1db8c8fbddc63c5293415dfe2819320c188cf0`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/da1db8c8fbddc63c5293415dfe2819320c188cf0).
- [PR #696](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/696) bindet digest-gepinnte Docker-Images an die vom Daemon gemeldete Identität. Abweichende lokale Content-IDs oder Registry-Digests werden vor der Container-Erstellung mit `IMAGE_DIGEST_MISMATCH` fail-closed abgewiesen.
- Regressionen decken lokalen Identitätskonflikt sowie passende und abweichende Registry-RepoDigests ab.
- Post-Merge-Prüfungen: [Native 47442906710](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47442906710), [Kubernetes/Contracts 47442905996](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47442905996) und [Source/Privacy 47442906149](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47442906149) erfolgreich. Privilegierte VM-/Upgrade-/Rollback-/Load-/Soak-/PITR-Jobs wurden im Push-Kontext nicht als Production-Evidence ausgeführt.
- Diese Änderung requalifiziert `v0.2.0-rc.1` nicht. Countdown bleibt **84/100**, `productionReady=false`, Entscheidung **no-go**.

## Scope und Entscheidung

Der erste Production-Zielumfang bleibt Ubuntu 24.04 LTS amd64 auf **einem Host** mit einem Controller, lokalem Worker, Docker Engine, etcd, mTLS, CLI und lokalem Dashboard. HA/Multi-Host, Quorum-/Partitionstoleranz, produktiver Kubernetes-/k0s-Lifecycle, Cloud-/Site-Recovery, Datenbank-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb dieses Releases. Die Entscheidung ist **no-go**; `productionReady=false`.

## Release Candidate v0.2.0-rc.1

- Tag: [`v0.2.0-rc.1`](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.1), exakt auf [`db27ffd49965aea952e13826e0899960b4a5898a`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a).
- Der GitHub-Release ist ein Pre-Release; die Release-Metadaten melden derzeit `immutable=false` und **keine Assets**. Deshalb ist die RC-Unveränderlichkeits-/Artefaktprüfung nicht geschlossen.
- Taggebundener Build: [Workflow 47334875813](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875813), Evidence-Digest `sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`.
- Paket `werftkern_0.2.0~rc1_amd64.deb`, SHA-256 `82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`.
- Der taggebundene Native-Lauf [47334875776](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875776) bestand die damals ausgeführten Jobs; PITR wurde übersprungen. Diese Daten werden nicht als vollständiger Production-Nachweis ausgegeben.

## Manuelle RC-Asset-Publikation (2026-12-04)

Der gemergte Workflow [`native-release-publish.yml`](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/1b323b1ef60b430e97627335cd191a441896d279/.github/workflows/native-release-publish.yml) ist ausschließlich manuell und append-only. Er akzeptiert nur ein bereits vorhandenes `v0.2.0-rc.N`-Pre-Release mit leerer Asset-Liste, prüft den exakten Tag-Commit, lädt ausschließlich den erfolgreichen passenden [`native-rc.yml`](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/workflows/native-rc.yml)-Lauf herunter und verifiziert Identitäts-, Supply-Chain-, `SHA256SUMS`- und Attestierungsnachweise.

Die Assets werden ohne `--clobber` hochgeladen und anschließend fail-closed auf exakte Asset-Anzahl, eindeutige Basenames und den GitHub-Release-API-SHA-256-Digest jedes Assets gegen die lokale `sha256sum` geprüft. Der Receipt `native-release-publication.json` bleibt ausdrücklich `assetsUploaded=false`, `productionReady=false` und `release-asset-publication-only; not production evidence`, bis der autorisierte Workflow tatsächlich ausgeführt wurde. Der aktuelle Main-Stand [`6a1eef6`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6a1eef62d3821b269680435cda7b1af8f681fea1) ändert keine RC-Evidence.

Der Workflow wurde in diesem Lauf nicht dispatcht. Für `v0.2.0-rc.1` bleiben daher `immutable=false` und **keine Assets** der belegte GitHub-Stand; Countdown und `productionReady=false` bleiben unverändert. Es wird kein weiterer Tag-/Dispatch-Versuch wiederholt.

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


## Kanonischer v0.2.0-rc.1-Nachweis (2026-12-04)

Der kanonische Native-Release-Candidate ist **v0.2.0-rc.1** auf
[db27ffd49965aea952e13826e0899960b4a5898a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a).
Der Tag und die GitHub-Pre-Release sind vorhanden:
[Release v0.2.0-rc.1](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.1).

Die taggebundene Build-/Supply-Chain-Prüfung
([Workflow 47334875813](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875813))
lief auf genau diesem Tag erfolgreich. Sie erzeugte zwei identische Paket-Builds
(Paket-SHA-256
`82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`,
SPDX-SBOM, Release-Manifest sowie verifizierte GitHub-OIDC-Signaturen für
Provenienz, SBOM und den Evidence-Satz. Das signierte RC-Evidence-Artefakt
hat den Digest
`sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`.

Der taggebundene Native-Lauf
([Workflow 47334875776](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875776))
bestand die automatisierten, real-etcd-, Ubuntu-24.04-VM-, Upgrade/Rollback-
und begrenzten Load-/Soak-Jobs. Die zugehörigen Evidence-Digests sind:
VM `sha256:44a022a8e9ce092611b805d9e82401800075ce53436bc9c6db1a945db31938d3`,
Upgrade/Rollback `sha256:dff3975214e4c5db3928c114ed8fb936d3706acecaf1ae95200b1631b0a14b17`
und Load/Soak
`sha256:6122d8004864fb55fb96de0aa1939836c10e39c825981e9b1efa7cc39e29f728`.
Der PITR-Job wurde übersprungen; daraus wird kein PITR-Nachweis abgeleitet.

Diese Nachweise sind **unqualified-lab-mechanics-only** und keine Production-
Freigabe. `productionReady=false` und die Entscheidung bleibt `no-go`.
Der aktuelle Main-Commit ist
[ea3be7c1709f78396075814d5abd60b78b0804ad](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea3be7c1709f78396075814d5abd60b78b0804ad);
er liegt nach dem eingefrorenen RC und darf nicht als RC-Artefakt ausgegeben
werden. Die nachfolgenden Main-Änderungen sind Dokumentations-/Tracker-Synchronisierung
sowie nachgelagerte Härtung und werden separat geprüft.

Der Tracker dokumentiert **84/100** geschlossene Punkte. Offen bleiben
`10, 11, 12, 13, 57, 58, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100`.
Die Punkte 91–95 werden erst nach Maintainer-validierter Evidence-Konsolidierung
als geschlossen bewertet. HA/Multi-Host, Quorum-/Partitionstoleranz,
Kubernetes-Production, Cloud-/Site-Recovery, Datenbank-HA, GPU, Air-Gap und
hostile Multi-Tenancy bleiben außerhalb des ersten Native-Single-Host-Scopes.

## Aktueller Main-Stand nach Docker-Transport-Härtung (2026-12-04)

PR [#664](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/664) wurde als [bc3d967d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bc3d967dd6c76ad3bbc8e6762169ed0987aea1a4) gemergt. Der Docker-API-Transport ist für privilegierte Unix-Socket-Aufrufe mit Proxy: nil gegen Host-Umgebungsproxy isoliert; der Regressionstest und alle verpflichtenden PR-/Post-Merge-Checks bestanden. Das ist eine Security-/Runtime-Härtung nach dem RC-Freeze, keine RC- oder Production-Evidence.

Der eingefrorene Kandidat bleibt db27ffd49965aea952e13826e0899960b4a5898a; der geplante Tag v0.2.0-rc.1 wurde nicht erstellt. Countdown 64/100, productionReady=false, No-Go. Die einmalige Tag-Berechtigungsblockade wird nicht wiederholt; bis zu einem extern autorisierten Tag bleiben die RC-, SBOM-, Provenienz-, Live-, Maintainer- und Go/No-Go-Gates offen.

## Tracker nach Merge #661 auf aktuellem Main (2026-12-04)

Der Dokumentations- und Tracker-PR [#661](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/661) wurde als [db27ffd4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a) in `main` übernommen. Der Tracker steht damit auf dem aktuellen Main-Stand; die RC-Live-Gate-Korrektur aus PR #660 bleibt unverändert dokumentiert. Die PR-Checks [Native 47295705407](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47295705407), [Kubernetes 47295705245](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47295705245) und [Source/Privacy 47295705222](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47295705222) bestanden.

Diese Synchronisierung schließt kein Production-Gate: Countdown **64/100**, `productionReady=false`, No-Go. Der nächste autorisierte Schritt bleibt ein `v0.2.0-rc.1`-Tag exakt auf `db27ffd4`; der einmalige Tag-Berechtigungsblocker wird nicht erneut versucht.

## RC-Live-Gates an unveränderliches Paket gebunden (2026-12-04)

PR [#660](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/660) ist als Main [bc37712d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bc37712d9f1b75719f9157337ddb22c84e96728f) gemergt. Die Korrektur bindet die drei privilegierten RC-Live-Gates an das im selben `v0.2.0-rc.N`-Tag-Lauf gebaute `native-rc-package`: `real-vm`, Upgrade/Rollback und Load/Soak prüfen Debian-Version, BUILD-INFO, Tag und Quell-Commit; die erwartete Runtime-Version wird fail-closed an die Harnesses weitergegeben. Damit kann alte `dev4`-Evidence nicht mehr als RC-Nachweis verwendet werden.

Die PR-Prüfungen waren erfolgreich: [Native/runtime 47294032349](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47294032349) (Test und Real-etcd; privilegierte Live-Jobs auf PR-Push planmäßig übersprungen), [Kubernetes 47294032153](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47294032153) und [Source/Privacy 47294032218](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47294032218). Das ist eine CI-/Harness-Korrektur und schließt kein Production-Gate. Ein autorisierter `v0.2.0-rc.1`-Tag auf dem aktuellen unveränderten Main-Stand `bc37712d` ist weiterhin erforderlich; der einmalige Tag-Berechtigungsblocker wird nicht wiederholt.

Countdown **64/100**, `productionReady=false`, No-Go unverändert. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## RC-Tag-Erstellung einmalig an Berechtigung blockiert (2026-12-04)

Der damalige unveränderte Main-Commit [9659f0c9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9659f0c92a490b6205738ab989dd4b8029c40d6d) enthielt die synchronisierte Dokumentation und bestand die nachgelagerten Main-Checks: [Native 47232465938](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47232465938), [Kubernetes-Verträge 47232465978](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47232465978) und [Source-/Privacy-Audit 47232465992](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47232465992). Der aktuelle Main-Stand ist nach PR #660 `bc37712d`; die historische Tag-Blockade bleibt unverändert dokumentiert.

Der einmalige autorisierte Versuch, `v0.2.0-rc.1` exakt auf diesem Commit zu taggen, wurde von der verfügbaren GitHub-Schreibverbindung abgelehnt: `git push ... refs/tags/v0.2.0-rc.1` konnte keine GitHub-Anmeldedaten lesen (`fatal: could not read Username for 'https://github.com'`). Es wurde kein Tag und kein alternativer Branch angelegt. Dieser Tag-Berechtigungsblocker wird nicht wiederholt.

Damit konnte der taggebundene Workflow [native-rc.yml](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/9659f0c92a490b6205738ab989dd4b8029c40d6d/.github/workflows/native-rc.yml) noch nicht laufen; es gibt keine RC-SBOM-, Signatur-, Provenienz- oder Live-Evidence. Countdown **64/100**, `productionReady=false`, No-Go unverändert. Unabhängige Entwicklung und automatisierte Prüfungen laufen weiter; die aktuelle externe Aktion ist die Erstellung des Tags `v0.2.0-rc.1` auf dem unveränderten Main-Stand `bc37712d`.

## Taggebundener Native-RC-Workflow gemergt — tatsächlicher RC-Lauf steht aus (2026-12-03)

PR [#657](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/657) ist als [04f962e8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/04f962e88db596d07c0f356bd6c439a8967f81ad) in `main` gemergt. Der neue Workflow akzeptiert ausschließlich Tags im Muster `v0.2.0-rc.N`, bindet Tag, `refs/tags/<tag>`, Checkout-Commit und Source-Epoch aneinander, baut das Native-Debian-Paket zweimal und verifiziert identische SHA-256-Digests. Danach erzeugt er SPDX-SBOM, Release-Manifest und GitHub-OIDC-Attestierungen für Provenienz, SBOM und den vollständigen Evidence-Satz; jede Attestierung wird gegen Repository, exakten Source-Digest, Source-Ref und Signer-Workflow verifiziert.

Die PR-Prüfungen waren erfolgreich: [Native 47214268592](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214268592) einschließlich Race-/Static-/Vulnerability-/Negative-Authorization-Checks und Real-etcd, [Kubernetes-Verträge 47214268486](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214268486) sowie [Source-/Privacy-Audit 47214268567](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214268567). Die Main-Prüfungen [Native 47214876080](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214876080), [Kubernetes-Verträge 47214875780](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214875780) und [Source-/Privacy-Audit 47214879298](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214879298) bestätigen denselben Stand.

Es existiert noch kein `v0.2.0-rc.1`-Tag und daher noch kein tatsächlicher signierter RC-Evidence-Satz. Der Workflow veröffentlicht absichtlich kein Production-Release und hält `qualified=false` sowie `productionReady=false`. Countdown **64/100**; Gates 88–90 und 91–100 bleiben offen. Nächster Schritt ist die Synchronisierung des Trackers auf diesen Main-Stand, danach der exakte RC-Tag und die Auswertung des taggebundenen Laufs. HA/Multi-Host und Kubernetes-Production bleiben außerhalb des ersten Releases.

## Unveränderliche Native-RC-Identität als Preflight verifiziert — Gates 88–90 offen (2026-12-01)

PR [#649](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/649) ist als [9e4c9503](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9e4c95035c314df086817645c7cec4a79d4876d9) in `main` gemergt. Der neue Contract verlangt für einen künftigen Release Candidate ein explizites Tag-Muster `vX.Y.Z-rc.N`, die identische Referenz `refs/tags/<tag>`, den gebundenen Source-Commit, `immutable=true` und einen SHA-256-formatierten Manifest-Artefaktdigest. Regressionen blockieren mutable/experimentelle Tags sowie Manifest-Commit-Drift.

Die Post-Merge-Checks liefen erfolgreich: [Native 46698599467](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46698599467), [Kubernetes-Verträge 46698599145](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46698599145) und [Source-/Privacy-Audit 46698599513](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46698599513). Das ist ein Identitäts-Preflight; es wurde kein Tag erstellt, kein Artefakt signiert und keine Provenienz erzeugt.

Der Countdown bleibt **64/100**, `productionReady=false`, Entscheidung `no-go`. Gates 88–90 sowie 91–100 bleiben offen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## Supply-Chain-Doppel-Digest fail-closed verifiziert — Gate 88–90 bleiben offen (2026-12-01)

PR [#646](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/646) ist als [06e0cabb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/06e0cabb4829cf993cc79a547085293b9a1b8dbc) in `main` gemergt. Die CI schreibt jetzt `firstSha256`, `secondSha256`, `packageSha256`, `equal` und `sourceCommit` in die reproduzierbare Build-Evidence. Der Supply-Chain-Contract prüft beide Einzel-Digests, ihre Gleichheit und die Bindung an den tatsächlich gelesenen Paketdigest; fehlende, abweichende oder manipulierte Werte werden blockiert. Die Regression deckt einen absichtlich abweichenden zweiten Digest ab.

Die Post-Merge-Checks liefen erfolgreich: [Native 46688921291](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688921291), [Real-etcd-Job 142790570615](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688921291/job/142790570615), [Kubernetes-Verträge 46688922559](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688922559) und [Source-/Privacy-Audit 46688921367](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688921367). Das ist automatisiertes Preflight, kein unveränderlicher Release-Candidate und kein Nachweis für Signierung/Provenienz.

Der Countdown bleibt **64/100**, `productionReady=false`, Entscheidung `no-go`. Gates 88 (RC-spezifische Security-/Dependency-Evidence), 89 (RC-SBOM), 90 (signierte Artefakte/Provenienz) sowie 91–100 bleiben offen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## Security-/Dependency-/Negative-Authorization-Preflight integriert — Gate 88 bleibt offen (2026-12-01)

[PR #636](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/636) wurde als [d5253c21](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d5253c21970f70631880c06469028c8832ee8cd9) in `main` übernommen. Der fail-closed Contract führt `go mod verify`, den gepinnten `govulncheck v1.9.0`-Nachweis, Race-Tests für `internal/control`, `internal/dashboard` und `internal/engine` sowie Source-Policy-Marker für mTLS, Admin-Routen, Dashboard- und Docker-Härtung aus.

Der Post-Merge-Native-Lauf [46662350383](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46662350383) bestand mit [Test-/Security-Job 142695041138](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46662350383/job/142695041138) und [Real-etcd 142695041770](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46662350383/job/142695041770); der Security-Schritt ist als automatisiertes Preflight grün. Kubernetes-Verträge [46662350317](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46662350317) und der Source-/Privacy-Audit [46662350450](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46662350450) bestanden ebenfalls. Die Live-VM-, Upgrade-, Load-/Soak- und PITR-Jobs wurden in diesem Lauf übersprungen, weil kein unveränderlicher RC vorlag.

Damit ist Gate 88 nicht geschlossen: Die Checks wurden noch nicht auf einem unveränderten, signierten RC mit gebundenem SBOM/Provenienz ausgeführt. Der Countdown bleibt **64/100**, `productionReady=false`, die Entscheidung bleibt `no-go`; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## Tracker handoff for corrected journal review (2026-12-01)

The synchronized tracker update is [PR #634](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/634), merged as `e9e9df3286a14b6268b994fef920cd3c5ce9365f`. The current Main handoff is bound to this commit and to live run [46648790536](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46648790536); `productionReady=false`, production decision remains no-go, and the next action stays `E2E-N01-SINGLE-HOST` while points 88–100 remain open.

## Journal-/Leak-Review bestanden — Gate 87 geschlossen (2026-12-01)

Der korrigierte markergebundene Main-Lauf [46648790536](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46648790536) auf Ubuntu 24.04 amd64 ist abgeschlossen. Candidate-Bindung: `e9e9df3286a14b6268b994fef920cd3c5ce9365f`; Package-SHA256: `92c07f400aa2d6d86774da164928cd1b5c6255386c9297224163e76b342138fb`; Artifact [15489741613](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46648790536/artifacts/15489741613), Digest `sha256:45c6c8ca1be4ca394fb33306bc2e19a1dd71c54418d84449b646562e678c554d`.

- Load-/Soak: 60 Sekunden, 56/56 ready Samples, 112/112 erfolgreiche HTTP-Requests, Health-/Request-Fehler 0.
- Ressourcen: RSS-Wachstum 7392 KiB (Grenze 16384 KiB), Spitzen-CPU 1.4 %, Leak-Check bestanden.
- Journal: 50 Zeilen, 1 exakte etcd-Info-Meldung, `knownInformationalMarkers=1`, `unexpectedErrorLines=0`, `leakMarkers=0`, Review bestanden.
- Die redigierte Meldung lautet exakt `failed to detect default host (address family not supported by protocol)`; sie wird nur aufgrund der dokumentierten etcd-3.4.30-Info-Fallback-Quelle allowlisted. Unbekannte Fehler bleiben fail-closed.

Damit ist Countdown-Punkt 87 als unqualifizierte Labor-Evidence geschlossen; der Zähler steigt auf 64/100. `productionReady=false` bleibt unverändert, weil RC-Unveränderlichkeit, Security/Dependencies, SBOM, Signierung/Provenienz, Feedback, Maintainer-Prüfung und finaler Go/No-Go noch offen sind.

## etcd-Info-Fallback: korrigierte Live-Prüfung angefordert (2026-12-01)

PR #633 korrigiert die Parser-Spaltenreihenfolge zwischen dem Python-Journal-Parser und der Bash-Evidence-Bindung. Der vorherige markergebundene Lauf [46636705994](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46636705994) erkannte den exakten etcd-Text `failed to detect default host (address family not supported by protocol)` pro Dienst, schrieb den Zähler aber vertauscht als `knownInformationalMarkers=0` und `unexpectedErrorLines=1`. Das ist Harness-Evidence und kein neuer Runtime-Befund.

Nach Merge dieses Markers wird genau ein weiterer Ubuntu-24.04-amd64-Lauf verlangt. Nur wenn die korrigierte JSON-Evidence `knownInformationalMarkers=1`, `unexpectedErrorLines=0`, `leakMarkers=0`, vollständige Readiness/Health/HTTP-Samples und `productionReady=false` zeigt, kann Gate 87 geschlossen werden. Unbekannte Fehler bleiben fail-closed.

## etcd-Info-Fallback klassifiziert — Live-Nachweis angefordert (2026-12-01)

PR [#631](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/631) klassifiziert ausschließlich den exakt beobachteten Text `failed to detect default host (address family not supported by protocol)` als `knownInformationalMarkers`. Der etcd-3.4.30-Quellcode protokolliert diesen Fallback als Info und Werftkern verwendet explizite Loopback-Advertise-/Listen-URLs ([etcdmain.go](https://github.com/etcd-io/etcd/blob/v3.4.30/etcdmain/etcd.go), [routes_linux.go](https://github.com/etcd-io/etcd/blob/v3.4.30/pkg/netutil/routes_linux.go)). Unbekannte Fehler- und Leakmarker bleiben fail-closed. Der vorherige Befund [46634043695](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46634043695) bleibt historische negative Evidence; nach dem markergebundenen Lauf wird Gate 87 nur bei passender Evidence geschlossen. `productionReady=false`, Countdown bleibt bis dahin **63/100**.

## Redigierte etcd-Diagnose nach Harness-Korrektur erneut angefordert (2026-12-01)

PR [#629](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/629) korrigiert die JSON-Bindung des redigierten Journal-Diagnosepfads; der vorherige Lauf [46631810708](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46631810708) wurde deshalb nicht als Produktbefund gewertet (der Evidence-Trap meldete `JSONDecodeError: Extra data`). Nach dem Korrekturlauf wird genau ein weiterer markergebundener Live-Lauf angefordert. Der etcd-Fehlermarker bleibt unbekannt und Gate 87 offen; `productionReady=false`, Countdown **63/100**, production decision remains no-go.

## Redigierte etcd-Fehlermeldung angefordert — nächster einmaliger Diagnose-Lauf (2026-12-01)

PR [#627](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/627) wurde als [ab5cf6fe6152e4e6c983e49f64f4fcbc](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ab5cf6fe6152e4e6c983e49f64e5357e64f4fcbc) gemergt. Der letzte Live-Lauf [46265450039](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46265450039) blieb bei **63/100** und scheiterte fail-closed an genau einem unbekannten Journal-Fehlermarker in `werftkern-etcd.service` (50 Journalzeilen, 1 Fehlerzeile, 0 Leakmarker). Der neue Harness exportiert deshalb beim nächsten ausdrücklich einmaligen Diagnose-Lauf nur redigierte Fehlermeldungs-Signaturen pro systemd-Dienst; Rohjournale, Pfade, Zeitstempel, IPs, Hexwerte und Secret-ähnliche Werte werden nicht veröffentlicht. Gate 87 bleibt bis zur Ursachenklärung offen; `productionReady=false` und die production decision remains no-go.

## Same-Schema-/API-/Downgrade-Evidence live bestanden — unqualifizierter Laborlauf (2026-11-29)

PR [#614](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/614) wurde als Marker-Merge [7cb9093fe2b7e24e3450377ee8eba5c6a9570991](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7cb9093fe2b7e24e3450377ee8eba5c6a9570991) ausgeführt. Der privilegierte Lauf [46257572299](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257572299) auf Ubuntu 24.04 amd64 bestand den korrigierten Upgrade-/Rollback-Harness bis `stage=complete`: Baseline/Target-Installation, Upgrade/Finish, zwei ready Allocations, Controller-/Agent-Dienste, expliziten Rollback/Finish sowie Status-Schema 2 vor/nach beiden Richtungen. `werft health --all --json` bestätigte die erwartete Version und API-Kompatibilität in beiden Richtungen.

Die maschinenlesbare Evidence [Artifact 15308319627](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257572299/artifacts/15308319627) trägt Digest `sha256:f2b5c3fbede70e88f422dde5d29b9474723436dde6a80435e25d8a60add7db83`; Paketdigests sind Baseline `48eaf83e69d4a38b80ec2ecc3ed93f902e1c25eb2e7904795d5697b6bb9fa7dc` und Ziel `6fb0bd60acfeb02c23b2f9b4ae5175856f3752be33cde3964f8c63c94768a2e9`. Die Evidence trägt ausdrücklich `productionReady=false` und `unqualified-lab-mechanics-only; not production evidence`. Damit sind die Prüfungen für Countdown-Punkte **73 (same-schema-v2-no-migration-required), 74 (API-Health) und 79 (same-schema-explicit-only)** dokumentiert; Countdown **57/100**. Unveränderlicher RC, Load/Soak/Leak, SBOM, Signierung/Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go/No-Go bleiben offen; die production decision remains no-go.

## Korrigierter Upgrade-Harness gemergt — Marker-Lauf angefordert (2026-11-29)

PR [#613](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/613) wurde als [07d82d6a19bd4af5771d28e4c63dc7bc7f84e796](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/07d82d6a19bd4af5771d28e4c63dc7bc7f84e796) gemergt. Der fehlerhafte Heredoc ist korrigiert, die Fehler-Evidence bleibt bei unvollständiger Harness-Ausführung parsebar und der Contract-Test schützt beide Grenzen. Die Checks des Korrektur-Heads [51271b8ffeeeaacd1798071f02f17cf3094bd677](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/51271b8ffeeeaacd1798071f02f17cf3094bd677) waren erfolgreich: Native [46257019799](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257019799), Kubernetes [46257019752](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257019752) und Source/Privacy [46257019827](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46257019827). Diese Checks sind automatisierte Qualität; sie ersetzen keinen privilegierten Upgrade-/Rollback-Live-Nachweis.

PR [#614](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/614) fordert jetzt mit dem exakten Merge-Titel `[run-real-upgrade-rollback] docs: request corrected compatibility evidence marker run (#614)` genau einen neuen privilegierten Ubuntu-24.04-Lauf auf dem unveränderten Korrekturstand an. Erst dessen Ergebnis darf die Punkte 73 (Migration), 74 (API-Kompatibilität) und 79 (Downgrade-Grenze) bewerten. Bis dahin bleiben Countdown **54/100**, `productionReady=false` und die production decision remains no-go.

## Negativer Harness-Lauf dokumentiert — Heredoc-Korrektur ausstehend (2026-11-29)

Der einmalige Marker-Lauf [46256196829](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46256196829) auf dem unveränderten Kandidaten `8818dbad781c3d5cfa74fd1337d55ff9cd53ac54` schlug im separaten Upgrade-/Rollback-Harness in der Stufe `workload` fehl. Ursache war ein fehlerhaft geschlossenes Python-Heredoc (`<<'PY"`) in der neuen Schema-Prüfung; der Trap konnte zusätzlich leere Schema-Felder nicht serialisieren. Native-Test [141325235654](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46256196829/job/141325235654) und Real-etcd [141325235797](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46256196829/job/141325235797) blieben erfolgreich, sind aber kein Upgrade-/Rollback-Nachweis.

Das redigierte Ergebnis [Artifact 15307558559](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46256196829/artifacts/15307558559) trägt den Digest `sha256:f9cc0e6c0ef15b17cca13b117e59b830c8008faaff92347beca4dbbb77857952`. Der Lauf ist ein reproduzierbarer negativer Harness-Nachweis; **kein** Production-Gate wird geschlossen. PR [#613](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/613) korrigiert ausschließlich diese Testinfrastruktur. Nach dem Merge wird genau ein neuer Marker-Lauf auf dem korrigierten Commit zugelassen. Bis dahin bleiben Countdown **54/100**, `productionReady=false` und die production decision remains no-go.

## Same-Schema-/API-Evidence-Harness gemergt — Marker-Lauf ausstehend (2026-11-29)

[PR #611](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/611) wurde als
[650e581895d71011a30943166693fd9d235f5787](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/650e581895d71011a30943166693fd9d235f5787)
gemergt. Der Upgrade-/Rollback-Harness prüft jetzt vor dem Upgrade, nach dem Finish und
nach dem Rückweg explizit State-Schema 2 sowie `werft health --all --json` mit erwarteter
Runtime-Version. Die Evidence enthält damit die Aussage, dass dev.3 → dev.4 keine
Schema-Migration benötigt, API-/Health-Kompatibilität an jedem konfigurierten Endpoint
beobachtet wurde und der Rückweg nur gleiches Schema auf demselben Host ist.

Diese Änderung ist noch nicht live qualifiziert. Es wird genau ein neuer
`[run-real-upgrade-rollback]`-Marker-Merge auf dem unveränderten neuen Kandidaten
verwendet. Bis zu seinem Ergebnis bleibt der letzte belegte Stand **54/100**;
`productionReady=false`, die production decision remains no-go.

## Native Upgrade-/Rollback-Live-Evidence — Main-Kandidat e4addfa (2026-11-29)

Der exakte Main-Kandidat [e4addfa7883d9848b580521945255eb15c0133ba](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e4addfa7883d9848b580521945255eb15c0133ba) aus [PR #609](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/609) wurde durch den einmaligen privilegierten Ubuntu-24.04-amd64-Lauf [46254018313](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313) geprüft. Native-Test [141318449673](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313/job/141318449673) und Real-etcd [141318449440](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313/job/141318449440) waren erfolgreich; der dedizierte Upgrade-/Rollback-Job [141319179532](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313/job/141319179532) war ebenfalls erfolgreich.

Die redigierte Evidence [actual-ubuntu-upgrade-rollback-evidence](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46254018313/artifacts/15307206695) hat den Digest sha256:c20c2bf50f41a4b8781117f4a8e30a026c66da3577bbea4e7b3c0a0c93be0986. Sie bindet den Quell- und Checkout-Commit an e4addfa, Baseline Werftkern 0.2.0-dev.3 (Paket-SHA dca8558ff9331b52f1ee45643c07a487fab9511c5513362a2c0e35b0f37b71b1) und Ziel Werftkern 0.2.0-dev.4 (Paket-SHA 01a51077932bae70b65eb34e93d8983f775043046a933ca1052df0cff7838530). Nachgewiesen sind Vorwärts-Upgrade/Finish, zwei bereite Demo-Allocations, aktive Controller-/Agent-Dienste, expliziter Rollback und erneutes Finish mit anschließendem Baseline-/Workload-/Dienstcheck.

Die Evidence trägt ausdrücklich productionReady=false und unqualified-lab-mechanics-only; not production evidence. Deshalb schließt dieser Lauf nur die mechanisch belegten Countdown-Punkte **71, 72, 75, 76, 77, 78 und 80**; Datenmigration (73), API-Kompatibilität (74) und Downgrade-Grenzen (79) bleiben offen. Der Countdown steht bei **54/100**. Der Kandidat ist weiterhin ungetaggt, unsigniert und nicht unveränderlich; Load-/Soak, SBOM, Signierung/Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go/No-Go fehlen. Die Produktionsentscheidung bleibt no-go (production decision remains no-go); HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## Marker-Trigger korrigiert — privilegierter Lauf noch ausstehend (2026-11-29)

Der Merge von [PR #608](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/608) als [4e9cb37b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4e9cb37b1ec9201840e10233637ceed11e105b41) hat den privilegierten Job `real-upgrade-rollback` nicht gestartet: Der Merge-Titel enthielt den erforderlichen Marker `[run-real-upgrade-rollback]` nicht, daher wurde der Job in [Run 46253387338](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46253387338) korrekt übersprungen. Das ist kein Test- oder Gate-Nachweis; der aktuelle Kandidat bleibt unqualifiziert.

Dieser Prozessfehler wird einmalig durch einen neuen Merge-Titel mit dem exakten Marker behoben. Der neue Main-Commit wird danach auf dem vorhandenen ephemeren Ubuntu-24.04-Runner geprüft. Upgrade-/Rollback-Punkte bleiben bis zu einem tatsächlich ausgeführten, unveränderten Kandidatenlauf offen; `productionReady=false`, Countdown **47/100**, die production decision remains no-go.

## Aktueller Main-Kandidat: bounded restart readiness fix — einzelner Live-Lauf ausstehend (2026-11-29)

[PR #607](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/607) wurde als [4e75aa1b3299e7b06046db3476168ac72af96466](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4e75aa1b3299e7b06046db3476168ac72af96466) gemergt. Der Native-Upgrade-/Recovery-Pfad wartet nach einem kontrollierten systemd-Neustart nun begrenzt auf die Rückkehr des mTLS-/etcd-Statusendpunkts. Ausschließlich die transienten Prozessfehler `COMMAND_FAILED:werft` und `COMMAND_TIMEOUT:werft` werden bis zu 90 Sekunden erneut geprüft; semantische oder beschädigte Antworten bleiben fail-closed. Unit-Tests decken beide Fälle ab.

Der korrigierte Live-Lauf [46252064050](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46252064050) war zuvor in `forward-upgrade` mit `COMMAND_FAILED:werft` unmittelbar nach dem Dienstneustart fehlgeschlagen (Artifact [15306388740](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46252064050/artifacts/15306388740), Digest `sha256:7cda94ed46d294ca756f2afd635721e5842b66dd5baebe94d0ce896cbd7334ab`). Kein Upgrade-/Rollback-Gate wurde geschlossen; dieses negative Ergebnis bleibt erhalten.

Jetzt wird genau ein neuer Marker-Push mit `[run-real-upgrade-rollback]` auf dem neuen Main-Commit ausgelöst. Nur wenn der ephemere Ubuntu-24.04-Runner Baseline, Ziel, Service-/API-Readiness, Workload-Zustand und den expliziten Rückweg vollständig bestätigt, dürfen die entsprechenden Countdown-Punkte bewertet werden. `productionReady=false`; die production decision remains no-go. Countdown **47/100**. HA/Multi-Host, Quorum-/Partitionstoleranz und Kubernetes-Production bleiben außerhalb des ersten Scopes.

## Aktueller Main-Kandidat: Upgrade-/Rollback-Live-Lauf nach Versionsfix ausstehend (2026-11-29)

Der korrigierte Main-Commit [a8d3c3829b7a788826864c8b6ae93ead7abcc59e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a8d3c3829b7a788826864c8b6ae93ead7abcc59e) enthält den fail-closed Rollback-Pfad, den Ubuntu-Harness und den Versionsbindungsfix aus [PR #605](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/605).

Der erste echte markergebundene Lauf [46250945665](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46250945665) auf dem Vorgänger [c65a1c0af8ed69f81d1a7200ae4dcaccd709a470](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c65a1c0af8ed69f81d1a7200ae4dcaccd709a470) schlug in der Installationsphase korrekt fehl: Debian/BUILD-INFO des Baseline-Pakets meldeten `0.2.0~dev3`, die Binärdatei aber `Werftkern 0.2.0-dev.4`. Das redigierte Ergebnis [Artifact 15306386646](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46250945665/artifacts/15306386646) trägt Digest `sha256:d91c06fd866753e7eee33d660e526d853886e86220a17874dd431a7272ac84a9`; es ist ein negativer Live-Nachweis und schließt kein Gate.

PR #605 macht `internal/model.Version` build-time überschreibbar und bindet den Build per `-ldflags -X` an die gewählte Laborversion. Alle PR-Checks waren erfolgreich: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46251400813), [Real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46251400813/job/141310211281), [Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46251400785) und [Publication Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46251400761). Die privilegierte Real-VM-Ausführung blieb in PRs planmäßig übersprungen.

Jetzt wird genau ein neuer Marker-Push mit `[run-real-upgrade-rollback]` auf dem korrigierten Kandidaten ausgelöst. Nur ein erfolgreiches Ergebnis darf die tatsächlich beobachteten Upgrade-/Rollback-Stufen bewerten; immutable RC, Load/Soak, SBOM, Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go-/No-Go bleiben unabhängig offen.

Countdown bleibt **47/100**; production decision remains no-go. `productionReady=false`. HA/Multi-Host, Quorum-/Partitionstoleranz und Kubernetes-Production bleiben außerhalb des ersten Scopes.

## 2026-11-29 — Current-Candidate-Lauf angefordert

Der nächste unveränderte Main-Kandidat wird einmalig mit `[run-real-vm-e2e]` auf dem vorhandenen Ubuntu-24.04-Runner geprüft. Der Lauf muss Paketdigest, BUILD-INFO-Commit, Ubuntu-Installation, Docker-/etcd-/mTLS-Lifecycle, Restart/Recovery, Backup/Restore und Dashboard-/CLI-Nachweis an denselben Checkout binden. Ein fehlgeschlagener Lauf bleibt ein No-Go; alte Kandidaten-Evidence wird nicht wiederverwendet. Upgrade/Datenmigration/API-Kompatibilität/Rollback, Load/Soak und signierte Provenienz bleiben unabhängig offen. Bis zum Ergebnis bleiben Countdown **47/100** und `productionReady=false`.

## 2026-11-29 — CI-Baseline-Evidence synchronisiert (PR #598)

[PR #598](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/598) wurde als Merge-Commit `16172a39d13c221f911082f94f92235c5852a0db` übernommen und synchronisiert die ausführbare Paketvorbereitung aus [PR #597](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/597). Der Native-CI-Job baut und inspiziert ein `0.2.0~dev3`-Baseline-Paket mit exakt gebundenem Commit und explizitem `qualified=false`/`signed=false`. Das bleibt ein Labor-Build: keine Datenmigration, API-Kompatibilität, Upgrade- oder Rollback-Aussage.

Die exakten Checks des PR-Heads `f299aea07f6e19270b325015d0a4562e84c0c3bc` waren erfolgreich: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790) mit [Test-Job 141293600496](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141293600496) und [Real-etcd-Job 141293600099](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141293600099), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138835/job/141293600368) sowie [Source-/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138820/job/141293600206). Real-VM [141295479123](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141295479123) und Real-PITR [141295479086](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141295479086) blieben übersprungen.

Countdown bleibt **47/100**, `productionReady=false`, Go/No-Go `no-go`. Der live geprüfte Kandidat `0901cbefef9d2450e97360a8d85894ad0375cb27` bleibt unverändert. Nächster Handoff: Baseline/Ziel auf einem ephemeren Ubuntu-Runner installieren, signiertes Testmanifest und Journal verwenden, Daten-/API-Kompatibilität prüfen und explizit zurückrollen; danach Load/Soak und signierte Provenienz.

## 2026-11-29 — Upgrade-Lab-Baseline im CI tatsächlich gebaut (PR #597)

[PR #597](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/597) wurde als Merge-Commit `b43c1d9e2df18ed30d59abf59573f37002af633f` übernommen. Der Native-CI-Job baut jetzt zusätzlich ein ausdrücklich unqualifiziertes Baseline-Paket `0.2.0~dev3` mit gepaarten Versionseinstellungen, prüft Debian-Metadaten und extrahiertes `BUILD-INFO.json` gegen den exakten Kandidaten und entfernt das Laborpaket vor dem normalen reproduzierbaren dev.4-Build. Das ist eine ausführbare Paketvorbereitung, keine Migrations- oder Rollback-Qualifikation.

Die exakten Checks des unveränderten PR-Heads `f299aea07f6e19270b325015d0a4562e84c0c3bc` waren erfolgreich: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790) mit [Test-Job 141293600496](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141293600496) und [Real-etcd-Job 141293600099](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141293600099), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138835/job/141293600368) sowie [Source-/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138820/job/141293600206). Real-VM [141294307867](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141294307867) und Real-PITR [141294307677](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46246138790/job/141294307677) wurden übersprungen.

Countdown bleibt **47/100**, `productionReady=false`, Go/No-Go bleibt `no-go`. Der live geprüfte Kandidat `0901cbefef9d2450e97360a8d85894ad0375cb27` wird dadurch nicht verändert. Nächster Nachweis: Baseline/Ziel auf einem ausschließlich ephemeren Ubuntu-Runner installieren, echten Versionsübergang samt Daten-/API-Prüfung und Journal-Evidence ausführen und explizit zurückrollen; anschließend Load/Soak und signierte Provenienz.

## 2026-11-29 — Reproduzierbare Upgrade-Lab-Pakete vorbereitet (PR #595)

[PR #595](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/595) wurde als Merge-Commit `00a549ae760d2a7a7644b9e3ff7a8c55be92809e` übernommen. `scripts/build-deb.sh` akzeptiert für ein ausdrücklich nicht-produktionsqualifiziertes Upgrade-Lab jetzt nur gepaarte `WERFT_RELEASE_VERSION`-/`WERFT_PACKAGE_VERSION`-Overrides, prüft Format und gemeinsamen numerischen Versionskern vor dem Build und bindet BUILD-INFO, Debian-Paketpfad und `SHA256SUMS` an die gewählte Version. Die Standardausgabe `0.2.0-dev.4`/`0.2.0~dev4` bleibt unverändert.

Die exakten Checks des unveränderten PR-Heads `5ed392222efefc83f76b44fd84106f771f96571e` waren erfolgreich: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191211) mit [Test-Job 141290724012](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191211/job/141290724012) und [Real-etcd-Job 141290724201](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191211/job/141290724201), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191235/job/141290700774) sowie [Source-/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191255/job/141290685164). Real-VM [141291322953](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191211/job/141291322953) und Real-PITR [141291322906](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46245191211/job/141291322906) wurden übersprungen.

Die Änderung verbessert nur die Paketvorbereitung für einen späteren Upgrade-/Rollback-Lauf; sie schließt kein Live-Gate. Der live geprüfte Kandidat bleibt unverändert `0901cbefef9d2450e97360a8d85894ad0375cb27`; Countdown **47/100**, `productionReady=false`, Go/No-Go bleibt `no-go`. Als nächstes sind auf einem unveränderten Kandidaten ein echter Ubuntu-Upgrade-/Datenmigrations-/API-Kompatibilitäts-/Package-Rollback-Lauf, danach Load/Soak und signierte Supply-Chain-Evidenz erforderlich.

## 2026-11-29 — Upgrade-Übergang vor Recovery-Mutation begrenzt

[PR #593](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/593) wurde als Merge-Commit `ac5d937ac2cc4780bd4e24f810892b941e5f58d0` übernommen. `upgrade apply` weist ein bereits installiertes Ziel vor Staging und Wartungs-Lock zurück. `upgrade recover` akzeptiert nur die im Journal erwartete Quell- oder Zielversion; eine unerwartete installierte Version bleibt vor Recovery-Mutation gesperrt. Doppelte Quellversionen im signierten Manifest werden fail-closed abgewiesen. Die Regressionen decken No-op, stale journal, Recovery-Identität und doppelte Quellen ab.

Die exakten Checks des unveränderten PR-Heads `920e75db3df2aedef01bfec9c5d29f222aaa029d` waren erfolgreich: [Native-Testlauf 46240451394](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46240451394) (Test-Job [141275851467](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46240451394/job/141275851467), Real-etcd [141275851309](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46240451394/job/141275851309)), [Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46240451371/job/141275851226) und [Source-/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46240451385/job/141275851181). Real-VM und Real-PITR blieben planmäßig übersprungen.

Die Härtung schließt kein Live-Upgrade-/Rollback-Gate und erzeugt keinen neuen Release-Kandidaten. Der unveränderte live geprüfte Kandidat bleibt `0901cbefef9d2450e97360a8d85894ad0375cb27`; Countdown **47/100**, `productionReady=false`, Go/No-Go bleibt `no-go`. Als nächstes müssen Upgrade, Datenmigration/API-Kompatibilität und expliziter Rollback auf demselben unveränderten Kandidaten live nachgewiesen werden.

## 2026-11-29 — Upgrade-Zielmanifest vollständig fail-closed validiert

[PR #591](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/591) wurde als Merge-Commit `077ffb9c273edd951755835e96255599f3fb0a65` übernommen. `upgrade.recover` und `upgrade.finish` akzeptieren ein persistiertes Zielmanifest jetzt nur noch mit Formatkennung, strikt validierten Ziel-/Paketversionen, SHA-256-Digest, `amd64`-Architektur, State-Schema 2 und einer begrenzten Versionsquellenliste. Fehlende oder manipulierte Felder werden mit `RECOVERY_TARGET_INVALID` vor Verifier-, Paket-, Dienst-, Health- oder Unlock-Aktionen abgewiesen. Der Regressionstest prüft den unveränderten Journalzustand und null externe Befehle.

Die Native-Prüfung [Run 46235442135](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46235442135) lief nach einer korrigierten Fixture-Nachbesserung erfolgreich: Compile/Race/Static, Go-Vulnerability-Checks, Root-Integration, Paket-Smokes und Regressionen waren grün; Real-etcd war erfolgreich, Real-VM und Real-PITR blieben planmäßig übersprungen. Contract [Run 46235442121](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46235442121) und Source-/Privacy-Audit [Run 46235442103](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46235442103) waren ebenfalls erfolgreich.

Die Härtung schließt kein Live-Upgrade-/Rollback-Gate. Der unveränderte live qualifizierte Kandidat bleibt `0901cbefef9d2450e97360a8d85894ad0375cb27`; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **47/100**. Der nächste echte Nachweis muss auf demselben unveränderten Kandidaten Upgrade, Datenmigration/API-Kompatibilität und expliziten Rollback ausführen.

## 2026-11-29 — Upgrade-Journalquelle fail-closed gehärtet

[PR #588](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/588) validiert im `upgrade.recover`- und `upgrade.finish`-Pfad jetzt auch die persistierte `from`-Paketversion mit demselben strikten Versionsmuster wie Ziel- und Manifestversionen. Fehlende oder manipulierte Quellen werden als `RECOVERY_SOURCE_VERSION_INVALID` vor Verifier-, Paket-, Dienst-, Health- oder Unlock-Aktionen abgewiesen; die Regressionstests prüfen explizit, dass dabei kein externer Befehl läuft. Die Native-, Contract-, Real-etcd- und Source-/Privacy-Prüfungen des PR-Heads [8baf5153bd93525c7a98f2c4a9f07e5217a43882](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8baf5153bd93525c7a98f2c4a9f07e5217a43882) waren erfolgreich; der Real-VM-Pfad blieb planmäßig übersprungen.

Die Härtung schließt kein Live-Upgrade-/Rollback-Gate. Der unveränderte live qualifizierte Kandidat bleibt `0901cbefef9d2450e97360a8d85894ad0375cb27`; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **47/100**. Der nächste echte Nachweis muss auf demselben unveränderten Kandidaten Upgrade, Datenmigration/API-Kompatibilität und expliziten Rollback ausführen.

## 2026-11-29 — Upgrade-Journalgrenze und Dokumentationshandoff

[PR #580](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/580) validiert im `upgrade.finish`-Pfad jetzt die persistierte Service-Allowlist vor Paket-, Health- oder Unlock-Aktionen. Ein fehlendes oder malformed `services`-Feld wird mit `RECOVERY_SERVICE_LIST_INVALID` ohne externe Befehle abgewiesen; die Regression ist durch die grünen Native-, Contract- und Real-etcd-Prüfungen des PR-Heads belegt. [PR #583](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/583) ergänzt dieselbe fail-closed Grenze für Ziel- und Paketversionen im Upgrade-/Recovery-Journal; manipulierte Versionen werden vor externen Aktionen abgewiesen. [PR #586](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/586) bindet die Journalgrenze zusätzlich an `clusterId` und exakt `stateSchema=2`; alte oder manipulierte Journale werden vor externer Mutation abgewiesen. [PR #581](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/581) synchronisiert die Restore-/Upgrade-Grenzen in `RECOVERY.md` und `UPGRADE.md`.

Diese Änderungen schließen kein Live-Upgrade-/Rollback-Gate. Der unveränderte live qualifizierte Restore-Kandidat bleibt `0901cbefef9d2450e97360a8d85894ad0375cb27`; `productionReady=false`, Go/No-Go bleibt `no-go`. Der nächste echte Nachweis muss Upgrade, Datenmigration/API-Kompatibilität und expliziten Rollback auf demselben immutable Kandidaten ausführen; Real-VM wurde in den PR-Prüfungen planmäßig übersprungen.

## Native Single-Host Live-Handoff — Dashboard/CLI nach Restore bestanden (2026-11-29)

Der einmalige [Marker-PR #575](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/575) führte den Lauf [46213713374](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374) auf dem unveränderten Kandidaten [0901cbefef9d2450e97360a8d85894ad0375cb27](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0901cbefef9d2450e97360a8d85894ad0375cb27) bestand auf Ubuntu 24.04.5 LTS amd64 bis `stage=complete`. Der Lauf installierte das Paket, startete Docker/etcd/mTLS, führte einen Datenverlust-Restore auf eine neue Cluster-Identität aus, prüfte den pausierten Zustand, Resume/Readiness und zwei bereite Allocations. Der neu gestartete Dashboard-Prozess wurde frisch authentifiziert; [`dashboard-state-after-restore.json`](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/artifacts/15291006702) zeigt die Ziel-Cluster-ID `da3b3468573c507b51da4c2c92e4316d`, Workload `demo` und beide Allocations mit `phase=ready`.

Das Evidence-Artefakt [15291006702](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/artifacts/15291006702) hat Digest `sha256:0e5d77d4749b4e6db10b392b2e6b054878212c34bf0dd3b892c8d76b6699c006`; Paketdigest `1bdad2a9db09373f22b0b51567e3d1f08d72ef90b5189ec5791565ab817463c3`, Backupdigest `2758f8657f63c71b0cd3b57cc78c7929dcfc173ce3194d74b15393e94bf8d114`. Der zugehörige [Real-VM-Job 141193449957](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141193449957), [Test-Job 141192898168](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141192898168) und [Real-etcd-Job 141192898005](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141192898005) waren erfolgreich; Real-PITR blieb planmäßig übersprungen.

Damit ist Punkt 69 (Dashboard-/CLI-Nachweis nach Restore) durch den Lauf geschlossen. Das separate [Native-Single-Host-Restore-Runbook](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/577) wurde dokumentiert und mit dem Tracker-Update [PR #578](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/578) als Punkt 70 erfasst: **47/100**. Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz, Maintainer-Prüfung und Go-/No-Go bleiben offen; `productionReady=false`, Entscheidung `no-go`. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.

## Native Single-Host Live-Handoff — Dashboard-503 nach Restore (2026-11-29)

Der markierte Lauf [46212202229](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46212202229) auf dem Kandidaten [214b2f60cdcd4ff2361711706c560039ff9cdca0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/214b2f60cdcd4ff2361711706c560039ff9cdca0) erreichte auf Ubuntu 24.04.5 amd64 den echten Restore auf neuer Cluster-Identität, den pausierten Zustand, Resume/Readiness und zwei bereite Allocations. Danach antwortete die Dashboard-State-Anfrage mit dem vor dem Identitätswechsel gestarteten Prozess mit HTTP 503; `dashboard-state-after-restore.json` blieb leer und der Job [141188728337](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46212202229/job/141188728337) ist deshalb fehlgeschlagen.

Das Evidence-Artefakt [15289279789](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46212202229/artifacts/15289279789) hat Digest `sha256:162e9439862cd4607e5c87b9d2c435a4f4c40b551f7b5ccded0b29919d66a5c0`; Paketdigest `5207f5c8e6a3dc43b6dc3ec75849b9773878bb7628ec1de8cc12ce0753abb5a4`, Backupdigest `c9519eccf44c36eddc7380c895e2bd62f3b7fdbde191849f89da78122ecbe2c5`.

PR [#573](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/573) wurde als [e6d94a67c16936e428cc42088d5b3a2cfb3b92ce](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e6d94a67c16936e428cc42088d5b3a2cfb3b92ce) gemergt. Der Harness beendet den alten Dashboard-Prozess nach dem Restore, startet ihn auf einem neuen Port neu und authentifiziert eine frische lokale Session. Nur ein neuer unveränderter Live-Lauf kann Punkt 69 schließen. Countdown bleibt **45/100**, `productionReady=false`, Go/No-Go `no-go`; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native Single-Host Handoff — Dashboard-State nach Restore (2026-11-29)

PR [#571](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/571) wurde als [5dac5d22f656a1385ebe08375834f860a6e11cb2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5dac5d22f656a1385ebe08375834f860a6e11cb2) gemergt. Der Harness prüft jetzt nach dem erfolgreichen Restore/Resume zusätzlich den authentifizierten lokalen Dashboard-State: neue Ziel-Cluster-ID, bereites `demo`-Workload und zwei bereite Allocations; `dashboard-state-after-restore.json` wird über die nicht-geheime Allowlist veröffentlicht.

Diese Änderung ist automatisiert verifiziert, aber noch nicht live qualifiziert. Der nächste einzelne Marker-Lauf muss auf dem daraus gebauten Kandidaten vollständig durchlaufen, bevor Punkt 69 geschlossen wird. `productionReady=false`, Countdown bleibt **45/100**, Produktionsentscheidung bleibt `no-go`; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native Single-Host Live-Evidence — Restore vollständig bestanden (2026-11-29)

Der einmalige Marker-PR [#569](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/569) wurde als [ea5378ed4d5ad6a73fd85e0cc6152174d83bb7f6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea5378ed4d5ad6a73fd85e0cc6152174d83bb7f6) gemergt und startete [Run 46210299853](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46210299853) auf dem vorhandenen Ubuntu-24.04-Runner. Der [Real-VM-Job 141182844439](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46210299853/job/141182844439) meldet `stage=complete`, `exitCode=0`, Ubuntu 24.04.5 LTS amd64 und identische Source-/Checkout-Commits `ea5378ed4d5ad6a73fd85e0cc6152174d83bb7f6`.

Die Evidence [15290021220](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46210299853/artifacts/15290021220) hat Digest `sha256:f2cc80a5914e3b8bf074eafa139609d65e130b2232d5e364c2053056c929a204`; der Debian-Paketdigest ist `7c4c33719e2ac93e621345073e91c8980320b33a03a5c12874cba3cfa92ffa4e`, der verschlüsselte Backupdigest `4df54e951866a7f97ca2f9b2f396babd86657bdd48d723aca3ffe7da242bb43c`. Die Artefakte enthalten `restore-new-identity.json`, `restore-status-paused.json`, `restore-status-after-resume.json`, zwei bereite Allocations, Pause/Resume/Delete- und Doctor-Nachweise. Damit sind im konservativen Countdown nur die Punkte **64–68** zusätzlich geschlossen; Countdown **45/100**.

Weiter offen: Dashboard-/CLI-Nachweis nach dem Restore, Restore-Runbook, Punkte 57–58 und 69–70 sowie Upgrade/Rollback, Load/Soak, SBOM, signierte Artefakte/Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go-/No-Go. `productionReady=false`, Produktionsentscheidung bleibt `no-go`; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native Single-Host Live-Handoff — optionales paused-Feld (2026-11-29)

PR [#567](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/567) wurde als [338abaf23b05e7e6e949752c3207c6c5091a24db](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/338abaf23b05e7e6e949752c3207c6c5091a24db) in `main` übernommen. Der Fix behandelt die im echten Restore-Lauf ausgelöste falsche Harness-Annahme, dass ein nicht pausiertes Workload-Objekt zwingend das optionale Feld `paused: false` enthalten muss.

Der sechste markierte Ubuntu-Lauf [46208743998](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46208743998) auf [Real-VM-Job 141177951274](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46208743998/job/141177951274) lief auf dem unveränderten Main-Commit [18d9a769](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/18d9a7691e130a02d965426660b2eba0e0f0782a) bis in den echten Datenverlust-/Restore-Pfad: neue Cluster-Identität, pausierter Restore, Resume und zwei bereite Allocations wurden beobachtet. Das Evidence-Artefakt [15287954884](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46208743998/artifacts/15287954884) hat Digest `sha256:0b2362cd7565b360254fcc4f7b636dd7b3a0eb79086ec5d5860fac185faacf2f`; Paketdigest `b92cf2e61cb193d50e9b0f35f592211a4468f0906148f56bb270287988780ad4`, Backupdigest `1202c456801530b6cff99df1f3f87f692a203a6fc2274cc5eedf98d5454d57e5`.

Der Lauf ist dennoch **fehlgeschlagen**: Die nachgelagerte Identitätsprüfung griff auf `workload["paused"]` zu, obwohl die API das Feld bei `false` auslassen darf (`KeyError: 'paused'`). Deshalb wurden `restore-new-identity.json` und der vollständige nachgelagerte Cleanup nicht erzeugt. Die partielle Restore-/Resume-Evidenz schließt kein vollständiges Production-Gate. Ein neuer unveränderter Kandidat aus PR #567 muss den gesamten Pfad wiederholen. `productionReady=false`, Countdown bleibt konservativ **40/100**, Produktionsentscheidung bleibt **no-go**; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## 2026-11-29 — Restore-Harnessfehler nach erfolgreicher Worker-Readiness (Main 86ae14ee)

Der fünfte echte Ubuntu-24.04-Lauf [46207672508](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46207672508) bestätigte nach dem kontrollierten Datenverlust einen aktiven etcd-Leader, laufendes Control und einen authentifizierten, bereiten lokalen Worker. Die Zielinitialisierung erzeugte bereits eine neue Cluster-ID und den leeren Zielzustand. Danach stoppte die E2E-Prüfung jedoch vor dem eigentlichen Restore mit `KeyError: 'secrets'`: Eine leere Secretsammlung wird im Statusobjekt korrekt ausgelassen, die Prüfung griff fälschlich per Index darauf zu. Der [Real-vm-Job 141174436432](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46207672508/job/141174436432) ist daher korrekt fehlgeschlagen; kein positiver Restore-/Resume-Gate wurde geschlossen. [Artifact 15288845869](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46207672508/artifacts/15288845869) trägt Digest `sha256:caaa1885445bba704c065c6896425ce151c52e057c7bcf08fc20ab358cddc055`; Paketdigest: `sha256:ea2e9d31dc6daf748898e7b67fa4525fadbf6bb81fdce2ab24ca5a3200dcad10`; Backupdigest: `sha256:be70a9b6d3a0d026a89b5a2b3e3a0d49de5ba50c1f60a0b1b1d36f3adb2bc939`.

[PR #565](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/565) wurde als `86ae14eed5f587ae060d5c093286d7ea512541cd` gemergt. Die E2E-Prüfung verwendet nun `state.get("secrets", {})` und testet diese Regression; der Harness-Fix ist noch nicht live qualifiziert.

`productionReady=false`, Go-/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den Dokumentationshandoff auf Main `86ae14ee` mit genau einem `[run-real-vm-e2e]`-Marker ausführen. Dieser unveränderte Kandidat muss erstmals die pausierte Restore-Evidenz, Resume/Readiness und die neue Cluster-Identität erzeugen.

## 2026-11-29 — Restore-Worker-Fehler als systemd 226/NAMESPACE konkretisiert (Main 9e02aa8d)

Der vierte echte Ubuntu-24.04-Lauf [46206142139](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46206142139) erreichte nach dem kontrollierten Datenverlust einen aktiven etcd-Leader und einen laufenden `werftkern-control.service`. Der Restore scheiterte danach reproduzierbar an `NODE_NOT_READY`: `werftkern-agent.service` beendete sich mit `226/NAMESPACE`, weil `/var/lib/werftkern/volumes` nach dem destruktiven State-Move fehlte, obwohl systemd diesen Pfad über `ReadWritePaths` benötigt. Der [Real-vm-Job 141169692466](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46206142139/job/141169692466) wurde daher korrekt als fehlgeschlagen gewertet. [Artifact 15288275856](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46206142139/artifacts/15288275856) trägt Digest `sha256:acd61f7a4b7699ece51de9224cce654bf85c054b194ba0abe42afbc8f605b838`; Paketdigest: `sha256:bbb8df7509d36f55c7ae8f3f2b68ab9e974151b9277eae2d1223848c360b9cbe`; Backupdigest: `sha256:21774d0f450062f0e12e957b72da3b895aa94a03cdd8ee7191a0b6bd3f35cc9a`.

[PR #563](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/563) wurde als `9e02aa8d8760f355abf75031a367beb99cd7aa15` gemergt. Der Setup-Fix rekonstruiert `<data>/volumes` mit privatem `0700`, weist Symlinks/Nicht-Verzeichnisse fail-closed zurück und enthält Regressionstests. Dieser Fix ist noch nicht live qualifiziert; der positive Restore-Gate bleibt offen.

`productionReady=false`, Go-/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den Dokumentationshandoff auf Main `9e02aa8d` mit genau einem `[run-real-vm-e2e]`-Marker ausführen und den unveränderten Kandidaten erneut prüfen. Keine Fixture- oder Parser-Evidenz schließt das Gate.

## 2026-11-29 — Daten-Root live behoben; Restore scheitert jetzt an Worker-Readiness (Main 2e8051e6)

Der dritte echte Ubuntu-24.04-Lauf [46204678619](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46204678619) erreichte nach dem kontrollierten Datenverlust den frisch erzeugten etcd-Store erfolgreich: Der Dienst war aktiv, wählte einen Leader und der vorherige STORE_UNAVAILABLE-Fehler trat nicht mehr auf. Danach scheiterte der Befehl werft setup --name restored-e2e mit NODE_NOT_READY, bevor eine neue Cluster-Identität oder ein positiver Restore/Resume-Nachweis erstellt werden konnte. Der [Real-vm-Job 141165076825](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46204678619/job/141165076825) ist daher fehlgeschlagen; [Artifact 15287192603](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46204678619/artifacts/15287192603) trägt Digest sha256:a3d1b423b6b36d0a33b56c0935ea3c53a0a77783b4433ec2af918ed1052be847. Paketdigest: sha256:e61d43b87de935c19052cb88e4fbe56dc8dbfb53a589e9f2f8b708a47ea0ba0c; Backupdigest dieses Laufes: sha256:99d241378158ef68ad42a9ff7246720703363ac56c9508a46ce04a73f8dbe65d.

[PR #559](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/559) ist damit teilweise live bestätigt: Die Daten-Root-Erzeugung ist traversierbar und etcd startet. Der Worker-Readiness-Fehler ist ein eigenständiger offener Blocker. [PR #561](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/561), gemergt als 76116d6b5c859b9cd34ddad6050676fc38ead342, erweitert den nächsten echten Lauf um redigierte Agent-/Control-/Docker-Diagnosen. Kein Restore-Gate wird künstlich geschlossen.

productionReady=false, Go/No-Go bleibt no-go, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den einmaligen [run-real-vm-e2e]-Marker auf dem aktualisierten Kandidaten mergen und die Worker-Readiness-Ursache anhand des neuen Evidence-Artefakts beheben oder verifizieren.

## 2026-11-29 — Zweiter positiver Restore-Lauf scheitert am Daten-Root; Runtime-Fix queued (Main 43dd0044)

Der zweite echte Ubuntu-24.04-Lauf [46203233307](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46203233307) erreichte erneut den kontrollierten Datenverlust, bestand aber den positiven Restore nicht. Nach dem Verschieben von `/var/lib/werftkern` erzeugte die Zielinitialisierung den fehlenden Elternpfad durch `MkdirAll(..., 0700)`; der `wk-runtime`-Dienst konnte deshalb den neuen etcd-Datenpfad nicht traversieren. Die Diagnose blieb als [actual-ubuntu-vm-evidence, Artifact 15286577208](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46203233307/artifacts/15286577208) mit Digest `sha256:dacd041d279daa3ad574fabcd8beb250910e58340e4df16d22a62ce02d196aab` erhalten. Der [Real-vm-Job 141160510894](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46203233307/job/141160510894) ist fehlgeschlagen; Paketdigest dieses Versuchs: `sha256:7d0878ae9a5042b4aa396a5b3ca6dafd55e5525594ac1976a2d76b80935ed3f1`; Backupdigest: `sha256:d86791629c963a9c817034a6734b4dff7869b65eeb15e2d4712642d37e82923c`.

[PR #559](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/559) wurde als `43dd0044498ab65320df4352f491a163961fbb78` übernommen. Der Runtime-Fix stellt den Daten-Root vor den etcd/control-Kindverzeichnissen mit traversierbarem `0755` und root:root her und weist Symlinks/Nicht-Verzeichnisse fail-closed ab. Die Regressionstests sowie Test-, Real-etcd-, Vertrags- und Source-Prüfungen waren grün; der Live-Nachweis dieses Fixes steht noch aus.

Dies ist die zweite echte Restore-Blockade nach dem vorherigen Listener-Fix in [PR #557](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/557). Kein Restore-Gate wird künstlich geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den einmaligen `[run-real-vm-e2e]`-Marker auf dem unveränderten Post-Fix-Kandidaten mergen und das Ergebnis mit neuer Paket-/Artifact-Bindung dokumentieren.

## 2026-11-29 — Positiver Restore-Lauf am etcd-Restart-Grenzpunkt fehlgeschlagen; Post-Fix-Lauf queued (Main 3517f0ac)

Der markierte Live-Lauf [46201693233](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46201693233) auf dem unveränderten Kandidaten [1f6006c74d623edcf800722eb9dfea99403776b7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1f6006c74d623edcf800722eb9dfea99403776b7) bestand die vorherigen Installations-, Runtime-, Restart-, Dashboard-, Prozess-Recovery- und Backup-Stufen. Beim anschließenden kontrollierten Datenverlust schlug jedoch `werft setup --name restored-e2e` für die neue Zielidentität mit `STORE_UNAVAILABLE` fehl, nachdem Quellservices, alte Container sowie `/etc/werftkern` und `/var/lib/werftkern` entfernt worden waren. Der [Real-vm-Job 141155777350](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46201693233/job/141155777350) wurde deshalb korrekt als fehlgeschlagen gewertet; [Artifact 15286665399](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46201693233/artifacts/15286665399) trägt Digest `sha256:f07bf1b7520f3c52cee0d32914900bcc9875a152580cd79398c4b4dc0e2afcf6`. Paketdigest dieses Versuchs: `sha256:971097a4395135ce223223769ef93caaeb1f457ad7794d70b697dd06e2c709a9`; der veröffentlichte Backupdigest lautet `sha256:d86791629c963a9c817034a6734b4dff7869b65eeb15e2d4712642d37e82923c`.

[PR #557](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/557) wurde als `3517f0ac1db877a43eec4a0e2e2f6548cd41121f` übernommen. Der Fix stoppt und verifiziert den etcd-Listener nach dem Dienststopp, beseitigt stale Listener-Prozesse und legt bei erneutem Setup-Fehler ein redigiertes Diagnoseartefakt ab. Ein neuer `[run-real-vm-e2e]`-Marker wird jetzt vorbereitet; sein Ergebnis ist offen. Der Fehler schließt kein Production-Gate.

`productionReady=false`, Go/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet. Der Countdown bleibt konservativ **40/100**.

Nächster Handoff: den einmaligen Post-Fix-Lauf auf frischem Ubuntu abwarten; bei Erfolg Restore-Evidenz binden, bei Fehlern das redigierte Diagnoseartefakt auswerten.

## 2026-11-29 — Positiver Restore-Lauf für neue Cluster-Identität queued (Main b7a26651)

[PR #555](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/555) ist als `b7a2665178f3d422e8357143676af8dd3e4084a8` in Main übernommen. Die reale Ubuntu-Qualifikation des unveränderten Kandidaten führt jetzt erstmals einen kontrollierten Datenverlust durch: Services, alte Container sowie `/etc/werftkern` und `/var/lib/werftkern` werden auf dem ausschließlich ephemeren Runner entfernt, danach wird eine neue lokale Cluster-Identität angelegt und der verschlüsselte logische Backup-Datensatz in den pausierten Zielzustand eingespielt.

Der anschließende Marker-Merge startet den vorhandenen Ubuntu-24.04-Runner mit `[run-real-vm-e2e]`; live bestanden ist dieser neue Lauf zum Zeitpunkt dieses Eintrags noch nicht. Die erwartete Evidenz bleibt nicht geheim: nur Quell-/Ziel-Cluster-ID, pausierter Restore-Status, bereiter Status nach Resume und ein Identitätsmanifest werden veröffentlicht; Backup und Schlüssel verbleiben privat.

`productionReady=false`, Go/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet. Der Countdown bleibt bis zum tatsächlichen Live-Nachweis **40/100**.

Nächster Handoff: den exakten Marker-Lauf abwarten, bei Erfolg Tracker und Issue #16 mit den Digest-gebundenen Restore-Nachweisen synchronisieren; bei Fehlern den konkreten Live-Blocker beheben.

## 2026-11-28 — Dashboard, Prozess-Recovery und Backup-Digest live bestanden (Main 0e9df26f)

[PR #553](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/553) wurde mit dem einmaligen `[run-real-vm-e2e]`-Marker in Main übernommen. Der unveränderte Kandidat `0e9df26fcb96d16bb35519762cae461b8142ab62` lief auf einem frischen Ubuntu 24.04.5 amd64-Runner.

- [Workflow 46199046786](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46199046786), [Real-vm-Job 141147599319](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46199046786/job/141147599319): bestanden.
- [Live-Evidenzartefakt](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46199046786/artifacts/15285226133), Digest `sha256:ec47331ff7640689699fdc117b53171cbb1cf321fc16302226f8fef0f15b7a00`.
- Paket-Digest: `sha256:f534c94e57772994652a0c92587bb2c7ba408d090ca946b11c2b07213f62fc57`.
- Verschlüsselter Backup-Digest: `sha256:74a51a1c892fb4f5cf0ff1bfc6d2d70124b97c2e8031e06e1debc515f3415df6`; nur der Digest, nicht Backup oder Schlüssel, wurde veröffentlicht.
- Zusätzlich zu den vorherigen Installations-/Runtime-Stufen wurden Dashboard-Login und State-Anzeige, negative Authorization-/Host-Prüfung sowie Prozessfehler-Recovery mit Container-Ersatz live geprüft.

Der Build ist weiterhin ausdrücklich **unsigned/unqualified**. Positiver Restore nach Datenverlust auf neuer Cluster-Identität, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz, Maintainer-Feedback und Go/No-Go bleiben offen. `productionReady=false`, Entscheidung `no-go`, Countdown **40/100**. HA/Multi-Host und Kubernetes-Production werden nicht behauptet.

Nächster Handoff: positiver Restore auf neuer Cluster-Identität, danach Upgrade/Rollback und begrenzter Load-/Soak-Test auf demselben Kandidaten.

## 2026-11-28 — Echter Ubuntu-24.04-Single-Host-Lauf bestanden: Installations- und Runtime-Stufen (Main 0c476715554ebcd9056b2c25ac8ec749da8a455c)

Der explizit markierte Main-Merge von [PR #551](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/551) startete [Workflow 46196419946](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946) mit dem unveränderten Kandidatenpfad auf einem frischen Ubuntu 24.04.5 amd64-Runner. Der [Real-vm-Job 141139106381](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/job/141139106381) bestand vollständig; die maschinenlesbare Evidenz ist als [actual-ubuntu-vm-evidence](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/artifacts/15283642854) mit Digest `sha256:c5370a01c9fe5d570ab77de1494dfbe69ec564ae49483c02dcac088ab7e76ab7` hinterlegt.

Live nachgewiesen wurden: Ubuntu-Voraussetzungen, Debian-Installation, Docker Engine, etcd-Installation/Neustart, mTLS-Bootstrap, Controller und lokaler Worker, CLI-Verbindung, echter Docker-Workload, Container-Sicherheitsdefaults, Dienst-/Docker-/etcd-Neustarts mit Recovery und Zustandskontinuität, Secret-Mount, verschlüsseltes Backup mit Inhaltsprüfung, fail-closed Same-Cluster-Restore sowie Cleanup. Die automatisierten Test-, Real-etcd-, Vertrags- und Source/Privacy-Prüfungen waren ebenfalls erfolgreich ([Test 141138514925](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/job/141138514925), [Real-etcd 141138514737](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/job/141138514737), [Contracts 141138515773](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196420218/job/141138515773), [Publication audit 141138514555](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419921/job/141138514555)).

Dies ist echte Live-Evidenz, aber noch kein Production-Release: Dashboard-UI-Prüfung, Prozessfehler-Simulation, Backup-Digest, positiver Datenverlust-/Restore-Lauf, Upgrade/Rollback, Load/Soak, signierte Artefakte/Provenienz, Maintainer-Prüfung und Go-/No-Go fehlen. Der Build ist ausdrücklich unsigned/unqualified. `productionReady=false`, Go-/No-Go bleibt `no-go`. Der konservative Countdown steigt von 9 auf **36/100**: 27 zusätzliche Punkte sind durch die oben verlinkte Live-Evidenz belegt; alle übrigen Punkte bleiben offen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

Nächster Handoff: auf demselben unveränderten Commit den positiven lokalen Backup/Restore-Lauf mit Digest-Bindung und danach Upgrade/Rollback vorbereiten; anschließend Load/Soak und signierte unveränderliche Artefakte/Provenienz.

## 2026-11-28 — Verifier-Antworten am Upgrade-Grenzpunkt fail-closed (PR #536)

[PR #536](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/536) wurde als [8e4d505d0aea1af59e7375666aa6a43b5cd1154a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8e4d505d0aea1af59e7375666aa6a43b5cd1154a) in `main` übernommen. Der Python-Upgrade-Orchestrator validiert die Ausgabe des signaturprüfenden `werft release verify` jetzt an einer schema-strikten Grenze: malformedes oder nicht-objektförmiges JSON, falsche Release-Struktur, ungültige Versionen/Quellen, falscher SHA-256, falsches amd64-Format oder ein nicht unterstütztes State-Schema werden kontrolliert mit `RELEASE_VERIFICATION_INVALID` abgewiesen. So fallen keine JSON-/Typ-/Key-Fehler aus dem fail-closed Upgrade-/Recovery-Pfad.

Lokal bestanden 18 gezielte Upgrade-/Worker-Tests, 115 Operations-Tests, `compileall`, `git diff --check`, Source-/Privacy-, Tracker- und Scope-Checks. Die GitHub-Prüfungen für den PR-Head bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46167609121/job/141048521808), [Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46167609121/job/141048522058), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46167608947) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46167608945). [Real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46167609121/job/141049175603) und [Real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46167609121/job/141049175068) wurden übersprungen.

Diese automatisierte Runtime-/Security-Evidenz schließt kein Live-Single-Host-Production-Gate. `productionReady=false`, Go-/No-Go bleibt `no-go`, Countdown **9/100**. Nächster Handoff bleibt ein unveränderlicher Kandidat aus diesem Main-Commit mit autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-28 — Worker-Identität vor Upgrade fail-closed validieren (PR #533)

[PR #533](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/533) wurde als [9df90eb01eb8e41c444d342ceec4331f0fdd0a70](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9df90eb01eb8e41c444d342ceec4331f0fdd0a70) in `main` übernommen. Der Worker-Upgrade-Pfad validiert die persistierte `/etc/werftkern/agent.json`-Identität jetzt vor Signaturprüfung, Statusabfrage, Docker-, systemd- oder dpkg-Befehlen: Cluster-/Node-Bindung, 32-stellige Instance-ID sowie kanonische private/Loopback-IPv4-Adresse müssen stimmen. Beschädigte Identitäten liefern kontrolliert `WORKER_CONFIG_INVALID` statt `KeyError`/`AttributeError`; dadurch bleibt der Pfad vor jeder externen Mutation blockiert.

Lokal bestanden vier gezielte Worker-Upgrade-Regressionstests, 112 Operations-Tests, `compileall`, `git diff --check`, Source-/Privacy-, Tracker- und Scope-Checks. Die finalen GitHub-Prüfungen bestanden: Native/runtime [Run 46162850002](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162850002) mit [Test 141033813761](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162850002/job/141033813761) und [Real-etcd 141033813878](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162850002/job/141033813878), Kubernetes-Verträge [Run 46162850031](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162850031) sowie Source/Privacy [Run 46162849978](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162849978). Real-vm [Job 141034601991](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162850002/job/141034601991) und real-PITR [Job 141034602064](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46162850002/job/141034602064) wurden übersprungen.

Diese automatisierte Runtime-/Security-Evidenz schließt kein Live-Single-Host-Production-Gate. `productionReady=false`, Go-/No-Go bleibt `no-go`, Countdown **9/100**. Der nächste Handoff ist ein unveränderlicher Kandidat aus diesem Main-Commit mit anschließend autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-28 — Recovery-Journale gegen malformed Targets fail-closed (PR #530)

[PR #530](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/530) wurde als [e13c33ccaa5c12983f481ef2e1a5993266fa4fc0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e13c33ccaa5c12983f481ef2e1a5993266fa4fc0) in `main` übernommen. Recovery- und Finish-Journale validieren Operation-ID sowie `target`/`recoveryTarget` jetzt vor externer Verifikation und Zustandsmutation. Fehlende oder beschädigte Target-Metadaten werden mit `RECOVERY_TARGET_INVALID` fail-closed abgewiesen, statt in einen ungeordneten `KeyError`-/Type-Abbruch zu laufen.

Lokal bestanden 11 Upgrade-Tests, 110 Operations-Tests, Compile- und Diff-Prüfungen sowie Source-/Privacy-, Tracker- und Scope-Checks. Die finalen GitHub-Prüfungen für den PR-Head [3c9796560f5dfb7040c8ad7c8300ad22609c8569](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3c9796560f5dfb7040c8ad7c8300ad22609c8569) bestanden: Native [Run 46156688946](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946) mit [Test 141014790338](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141014790338) und [Real-etcd 141014790656](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141014790656), Kubernetes [Run 46156688984](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688984) sowie Source/Privacy [Run 46156688952](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688952). Real-vm [Job 141015408938](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141015408938) und real-PITR [Job 141015409167](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141015409167) wurden übersprungen. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; the production decision remains no-go.

`productionReady=false`, Go-/No-Go bleibt `no-go`, Countdown **9/100**. Der nächste Handoff ist ein unveränderlicher Kandidat aus diesem Main-Stand mit anschließender autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit.

## 2026-11-28 — Upgrade-Recovery an Controller-Identität gebunden (PR #526)

[PR #526](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/526) wurde als [5ff7903fba44c95e64fd1a943873138d8a353e1e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5ff7903fba44c95e64fd1a943873138d8a353e1e) in `main` übernommen. Unterbrochene Host-Update-Journale werden jetzt vor Signaturprüfung, Maintenance-Mutation oder Paketinstallation gegen die private lokale Controller-Identität aus `/etc/werftkern/admin.json` geprüft. Fehlende, ungültige oder abweichende Cluster-IDs werden fail-closed abgewiesen; ein Regressionstest belegt `RECOVERY_CLUSTER_ID_MISMATCH` ohne externe Befehle.

Die finalen GitHub-Prüfungen für den PR-Head [044abdec92153fa25cdc4b7e7e320248f5856d2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/044abdec92153fa25cdc4b7e7e320248f5856d2) bestanden: Native [Run 46152080057](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057) mit [Test 141000686509](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057/job/141000686509) und [Real-etcd 141000686326](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057/job/141000686326), Kubernetes [Run 46152080100](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080100) sowie Source/Privacy [Run 46152080068](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080068). Real-vm [Job 141001135210](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057/job/141001135210) und real-PITR [Job 141001135330](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057/job/141001135330) wurden übersprungen. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; the production decision remains no-go.

`productionReady=false`, Countdown **9/100**. Der nächste Handoff ist ein unveränderlicher Kandidat aus diesem Main-Stand mit anschließend autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit.

## 2026-11-28 — Native-Mutationsgrenze zentralisiert (PR #524)

[PR #524](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/524) wurde als [948381049e3a8c781eb841d678fb012a7954b70e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/948381049e3a8c781eb841d678fb012a7954b70e) in `main` übernommen. Alle mutierenden Native-Control-API-Pfade validieren den resultierenden Zustand jetzt an einer gemeinsamen Grenze gegen das Single-Host-Profil; Heartbeat, Reconcile, Maintenance, Gateway-, Secret- und Volume-Mutationen können die Node-/Workload-Grenzen nicht mehr umgehen. Ein API-Regressionstest deckt den zuvor möglichen Bypass ab.

Die finalen GitHub-Prüfungen für den PR-Head bestanden: Native [Run 46145627998](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998) mit [Test 140980936015](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140980936015) und [Real-etcd 140980936215](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140980936215), Kubernetes [Run 46145628010](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145628010) sowie Source/Privacy [Run 46145628001](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145628001). Real-vm [Job 140981600059](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140981600059) und real-PITR [Job 140981600105](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140981600105) wurden übersprungen. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate.

`productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der nächste Handoff ist ein unveränderlicher Kandidat aus dem aktuellen Main-Stand mit anschließender autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit; der veraltete `v0.2.0-dev.4-test.17`-Kandidat bleibt unqualifiziert.

## 2026-11-28 — Persistierte Events gegen Unicode-Steuerzeichen härten ([PR #518](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/518))

- **Security/Runtime:** `Event.Validate` verwendet jetzt die zentrale `model.ValidReason`-Regel. Persistierte Event-Aktionen und -Ziele werden damit nicht nur auf NUL, CR, LF und TAB, sondern auf sämtliche Unicode-Control-Characters geprüft; ANSI-ESC- und U+0085-Injection werden vor Status-, Dashboard- und Log-Ausgabe fail-closed abgewiesen.
- **QA/SDET:** Neue Modell-Regressionen decken ANSI-ESC und U+0085 ab. GitHub Actions Native/runtime [Run 46142366611](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611) bestand mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611/job/140970916553) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611/job/140970916301); Kubernetes-Verträge [Run 46142366641](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366641) und Source/Privacy [Run 46142366642](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366642) bestanden. Die Schritte für historische dev.3-Kompatibilität und ephemere Signaturprüfung waren erwartungsgemäß übersprungen.
- **Release:** `real-vm` ([Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611/job/140971457727)) und `real-PITR` ([Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611/job/140971457014)) wurden übersprungen. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.
- **Nächster Handoff:** Einen unveränderlichen RC aus Main [96e0a901c4eab232bc15ba97278e8800f6af7ab9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/96e0a901c4eab232bc15ba97278e8800f6af7ab9) bauen und Installation, Docker-/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak sowie signierte Provenienz auf demselben Kandidaten nachweisen. Der veraltete `v0.2.0-dev.4-test.17`-Kandidat bleibt unqualifiziert.

## 2026-11-28 — Heartbeat-/Persistenzgründe gegen Steuerzeichen härten (PR #515)

[PR #515](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/515) wurde als [ca2c8ca8230826708f76de4e0b6f634b2ed81f7a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ca2c8ca8230826708f76de4e0b6f634b2ed81f7a) gemergt. Der autorisierte Heartbeat- und Persistenzpfad verwendet jetzt eine gemeinsame `model.ValidReason`-Prüfung mit 100-Zeichen-Grenze und Ablehnung von Unicode-Steuerzeichen. NUL, ESC, TAB und Newline werden vor Persistenz oder Dashboard-/CLI-Ausgabe fail-closed abgewiesen; Workload- und Allocation-Inventur validiert gespeicherte Gründe erneut. Modell-, Persistenz- und Endpoint-Regressionstests prüfen zusätzlich, dass ein abgelehnter Heartbeat den Allocation-Zustand nicht verändert.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137477003) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137477003/job/140955904209) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137477003/job/140955904014), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137476952) sowie [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137476959). [Real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137477003/job/140956341132) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137477003/job/140956340877) wurden übersprungen. Das ist automatisierte Evidenz; kein Live-Single-Host-Production-Gate ist geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` ist weiterhin veraltet, unsigniert und nicht unveränderlich. Offen bleiben ein neuer unveränderlicher Kandidaten-Build mit Paket-/Artefakt-Digests, frische Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore-Nachweis, Upgrade/Rollback, Load/Soak, SBOM/Vulnerability-Abschluss, Signierung/Provenienz und Maintainer-Freigabe.

Nächster Schritt: einen unveränderlichen Kandidaten exakt aus Main **ca2c8ca8230826708f76de4e0b6f634b2ed81f7a** bauen und erst danach den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 — Persistierte Node-Kapazitäten fail-closed begrenzen (PR #513)

[PR #513](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/513) wurde als [f1d8bb41e4cc389b2e3fef9d194685b359fa7a95](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f1d8bb41e4cc389b2e3fef9d194685b359fa7a95) gemergt. Das Modell verwendet jetzt gemeinsame CPU-/RAM-Obergrenzen für Heartbeat-Admission und die Validierung persistierter Node-Inventur. Negative oder unrealistisch große Kapazitäten werden vor Scheduler-Entscheidungen mit `NODE_CAPACITY_INVALID` zurückgewiesen; uninitialisierte Registrierungs-Nodes mit 0/0 und die dokumentierten Maximalgrenzen bleiben gültig. Der Regressionstest deckt beide ungültigen Richtungen und die gültigen Grenzen ab.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790805) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790805/job/140941440782) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790805/job/140941440689), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790971) sowie [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790827). [Real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790805/job/140941924545) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790805/job/140941924730) wurden übersprungen. Das ist automatisierte Evidenz; kein Live-Single-Host-Production-Gate ist geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` ist weiterhin veraltet, unsigniert und nicht unveränderlich. Offen bleiben ein neuer unveränderlicher Kandidaten-Build mit Paket-/Artefakt-Digests, frische Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore-Nachweis, Upgrade/Rollback, Load/Soak, SBOM/Vulnerability-Abschluss, Signierung/Provenienz und Maintainer-Freigabe.

Nächster Schritt: einen unveränderlichen Kandidaten exakt aus Main **f1d8bb41e4cc389b2e3fef9d194685b359fa7a95** bauen und erst danach den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 — Strict-JSON-Migration gegen doppelte Mitglieder (PR #511)

[PR #511](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/511) wurde als [268dee48c1d02f6a9481194ae91ba18a81438a1e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/268dee48c1d02f6a9481194ae91ba18a81438a1e) gemergt. Der Offline-Schema-Migrationspfad validiert die vollständigen Quellbytes jetzt vor der typisierten Dekodierung mit dem bestehenden Strict-JSON-Vertrag. Doppelte oder case-foldierte JSON-Mitglieder werden fail-closed abgewiesen; dadurch kann kein mehrdeutiger last-member-wins-Inhalt mit einem Quellhash migriert werden. Der neue Regressionstest deckt ein doppeltes `clusterId`-Mitglied ab.

Die finalen Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348680) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348680/job/140927874322) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348680/job/140927874140), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348659) sowie [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348685). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348680/job/140928337734) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46128348680/job/140928338032) wurden übersprungen. Damit ist kein Live-Single-Host-Production-Gate geschlossen; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben unveränderlicher Kandidaten-Build/Digest, frische Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore-Nachweis, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Freigabe.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main **268dee48c1d02f6a9481194ae91ba18a81438a1e** bauen und erst danach den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – Strictes Schema-Migrations-Replay fail-closed (PR #509)

[PR #509](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/509) wurde als [a92ad2141b36c7699a49d37ebb8e358599e6c165](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a92ad2141b36c7699a49d37ebb8e358599e6c165) gemergt. Der Offline-Schema-Migrations-Replay verwendet für bereits migrierte Zustände jetzt denselben Strict-JSON-Vertrag wie der Etcd-Read-Pfad. Unbekannte oder eingeschleuste Persistenzfelder werden dadurch im Idempotenzpfad fail-closed zurückgewiesen, statt eine nicht mehr lesbare Persistenz als bereits erledigt zu bestätigen. Der Regressionstest injiziert ein unbekanntes Feld per Compare-and-Swap in das reale Etcd-Test-Setup und prüft zusätzlich, dass kein Migrations-Callback läuft.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918313165) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918313281), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251703) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251681). [Real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918837810) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918837993) wurden übersprungen; dafür wird kein Live-Nachweis behauptet. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Der aktuelle Main-Code-Stand ist [a92ad2141b36c7699a49d37ebb8e358599e6c165](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a92ad2141b36c7699a49d37ebb8e358599e6c165); die neuen automatisierten Nachweise dürfen nicht rückwirkend auf test.17 übertragen werden. Offen bleiben unveränderlicher RC und Paket-/Artefakt-Digests, frische Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM-/Vulnerability-Abschluss, Signierung/Provenienz sowie Maintainer-Go/No-Go.

Nächster Schritt: einen unveränderlichen Kandidaten aus diesem Main-Commit bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – Volume-Restore-Maintenance-Bindung fail-closed (PR #507)

[PR #507](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/507) wurde als [3e5c2e45ec2400f6e49005e69560c108e407862e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3e5c2e45ec2400f6e49005e69560c108e407862e) gemergt. Eine reservierte Volume-Wiederherstellung speichert jetzt dauerhaft die Maintenance-ID, die das Volume quiesziert hat. Replay oder administrative Bestätigung unter einer späteren Maintenance-Übergabe wird fail-closed mit `VOLUME_RESTORE_MAINTENANCE_MISMATCH` abgewiesen. Legacy-Snapshots bleiben lesbar; ungebundene alte Restore-Reservierungen dürfen jedoch nicht erneut bestätigt werden. Der Regressionstest deckt genau diese Übergabegrenze ab.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654516) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654516/job/140913373907) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654516/job/140913374156), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654515) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654506). Real-vm und real-PITR wurden übersprungen; dafür wird kein Live-Nachweis behauptet. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Der nächste Kandidatenstand ist der unveränderte Main-Commit [3e5c2e45ec2400f6e49005e69560c108e407862e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3e5c2e45ec2400f6e49005e69560c108e407862e). Offen bleiben frische Ubuntu-Installation, Docker-/etcd-Lifecycle, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM-/Vulnerability-Abschluss, Signierung/Provenienz und Maintainer-Go/No-Go.

Nächster Schritt: einen unveränderlichen Kandidaten aus diesem Main-Commit bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – SBOM-Quellidentität fail-closed (PR #498)

[PR #498](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/498) wurde als [8f2f8dfed8073e449b7c9076f9a7d5e7a0e8d2fd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8f2f8dfed8073e449b7c9076f9a7d5e7a0e8d2fd) gemergt. Die Native-SBOM-Erzeugung verlangt jetzt einen vollständigen 40-stelligen kleingeschriebenen Source-Commit-SHA und weist Symlink-Pfade für Debian-Pakete zurück. Damit kann ein SBOM-Nachweis nicht mehr mit einer mehrdeutigen verkürzten Git-Identität oder einem indirekt aufgelösten Paketpfad erzeugt werden. Der Vertrag entspricht nun dem bereits strengeren Native-Release-Manifest.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178573) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178573/job/140840598387) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178573/job/140840598258), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178592) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178605). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178573/job/140841101550) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46100178573/job/140841101422) wurden übersprungen. Die Evidenz ist automatisiert und schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der Kandidatenstand bleibt unverändert: `v0.2.0-dev.4-test.17` ist veraltet, unsigniert und nicht unveränderlich; der einzufrierende candidate-bearing Quellstand bleibt `e6602a54f1f0efdc8a6b6a6840d92904f2078601`. Offen bleiben immutable RC-Digest, frische Ubuntu-Installation, Docker-/etcd-Lifecycle, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM-/Vulnerability-Abschluss, Signierung/Provenienz und Maintainer-Go/No-Go.

Nächster Schritt: einen unveränderlichen Kandidaten aus dem eingefrorenen candidate-bearing Quellstand bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – Upgrade-Abschluss-Failure-Boundary (PR #496)

[PR #496](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/496) wurde als [90d60ffb13e20c8e283fc13c601006291ecf981b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/90d60ffb13e20c8e283fc13c601006291ecf981b) gemergt. Die QA-Regressionsabdeckung prüft zwei bereits implementierte Fail-Closed-Grenzen des nativen Upgrade-Abschlusses: Eine gemischte Controller-Gesundheitsantwort mit einem Peer auf falscher Zielversion darf keine Runtime-Qualifikation oder Entsperrung auslösen; ein Wechsel der Maintenance-Identität zwischen frischen Beobachtungen muss den Abschluss abbrechen und das Journal gesperrt lassen.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881606) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881606/job/140826988568) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881606/job/140826988925), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881508) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881484). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881606/job/140827757486) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46095881606/job/140827756580) wurden übersprungen. Das ist automatisierte Regressionsevidenz und schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der Kandidatenstand bleibt unverändert: Der alte `v0.2.0-dev.4-test.17` ist veraltet, unsigniert und nicht unveränderlich; der eingefrorene candidate-bearing Quellstand bleibt `e6602a54f1f0efdc8a6b6a6840d92904f2078601`. Offen bleiben unveränderlicher RC-Digest, frische Ubuntu-Installation, Docker-/etcd-Lifecycle, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go.

Nächster Schritt: einen unveränderlichen Kandidaten aus dem eingefrorenen candidate-bearing Quellstand bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – PITR-Backup-Zeitfenster fail-closed (PR #494)

[PR #494](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/494) wurde als [1e3c51352db7a753e3d6fbdc05bedb1993df35d0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1e3c51352db7a753e3d6fbdc05bedb1993df35d0) gemergt. `backup_identity` akzeptiert jetzt nur Katalogeinträge mit positivem Startzeitpunkt und einem strikt späteren Stopzeitpunkt. Regressionen in `tests/ops/test_pitr.py` weisen fehlende/ungültige Startzeiten sowie ein leeres Zeitfenster zurück. Dadurch kann eine manipulierte pgBackRest-Katalogantwort keine intern widersprüchliche PITR-Identität erzeugen.

Die automatisierten PR-Prüfungen bestanden: [Native/runtime + Package-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140810469597) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140810469383), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637151) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637159). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140811096036) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140811095923) wurden übersprungen. Diese Evidenz ist automatisiert und schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`.

Der Kandidaten-Quellstand bleibt `e6602a54f1f0efdc8a6b6a6840d92904f2078601`; `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben gleichkandidater RC-Digest, frische Ubuntu-Installation, Docker-/etcd-Lifecycle, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go.

## 2026-11-28 – Worker-Upgrade-Scope-Fail-Closed (PR #492)

[PR #492](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/492) wurde als [21550cc71af767b0ea0090ca2c9e809efd8797bc](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/21550cc71af767b0ea0090ca2c9e809efd8797bc) gemergt. Die neuen Regressionen in `tests/ops/test_worker_upgrade.py` schützen zwei Single-Host-Betriebsinvarianten: Nach dem Stop eines Workers blockiert eine geänderte Maintenance-Identität die Installation und den Neustart mit `OWNED_DRAINED_EMPTY_NODE_REQUIRED`; ein bereits persistiertes, passendes Installations-Replay-Receipt führt weder erneut `dpkg` noch einen Dienststart aus. Die Tests prüfen damit den fail-closed Upgrade-/Rollback-Rand und vermeiden doppelte Paket- oder Dienstmutationen.

Die automatisierten PR-Prüfungen bestanden: [Native/runtime + Package-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140791735638) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140791735953), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794743) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794740). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140792330276) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140792330039) wurden übersprungen. Das ist belastbare automatisierte Regressionsevidenz, aber kein Live-Single-Host-Production-Gate; `productionReady=false` und Go/No-Go bleibt `no-go`.

Der eingefrorene Kandidaten-Quellstand bleibt `e6602a54f1f0efdc8a6b6a6840d92904f2078601`; der veröffentlichte `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben unveränderlicher Build/Digest, Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore, Upgrade/Rollback auf demselben Kandidaten, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go.

Nächster Schritt: aus dem eingefrorenen Quellstand einen unveränderlichen Kandidaten bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-27 – Upgrade-/Rollback-Fail-Closed-Regression (PR #488)

- PR #488 merged as `b81c30530662d8190d0ebe78018c32cf9d2dee74`.
- `tests/ops/test_upgrade.py::test_recover_package_identity_mismatch_keeps_explicit_recovery_locked` proves that a signed repair package with a mismatching Debian identity fails after the durable maintenance lock, leaves the journal at `explicit-recovery`, and performs no service stop/start or `dpkg` mutation.
- Native/runtime, Kubernetes and Source/Privacy checks passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46079217499), [test job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46079217499/job/140774018307), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46079217499/job/140774017972), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46079217544), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46079217501).
- The real-vm and real-PITR jobs were skipped. This is automated regression evidence only and closes no live Single-Host production gate.
- Countdown remains **9/100**; `productionReady=false`, decision `no-go`.

## 2026-11-27 — Negativer Same-Cluster-Restore im Native-E2E (PR #486)

[PR #486](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/486) wurde als [8b57afb5fb113a713ec2cd25ec088218971765a9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8b57afb5fb113a713ec2cd25ec088218971765a9) gemergt. Der echte Ubuntu-E2E-Harness erstellt und inspiziert nun ein verschlüsseltes logisches Backup und versucht anschließend bewusst eine Wiederherstellung in dieselbe Cluster-Identität. Der Versuch muss mit `RESTORE_REQUIRES_A_NEW_CLUSTER_IDENTITY` fail-closed scheitern; Generation, Phase und Pausenstatus des laufenden Workloads werden vor und nach dem Fehlversuch verglichen. Dadurch wird kein Restore in den Quellzustand als scheinbar sichere Aktion akzeptiert.

Die finalen PR-Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921187) mit [Test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921187/job/140757086611) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921187/job/140757086160), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921697) sowie [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921258). Real-VM und real-PITR wurden übersprungen; dadurch ist kein Live-Single-Host-Production-Gate geschlossen.

`productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der alte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben unveränderlicher Kandidaten-Build/Digest-Abgleich, frische Ubuntu-Installation, positiver Backup/Restore-Nachweis, Upgrade/Rollback, Load/Soak, Signierung/Provenienz, Maintainer-Feedback und finale Entscheidung.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main **8b57afb5fb113a713ec2cd25ec088218971765a9** bauen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. Der dokumentierte Tag-/`workflow_dispatch`-Berechtigungsblocker wird nicht wiederholt; HA/Multi-Host, Quorum und Kubernetes-Production bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-27 — Digest-gebundenes Native-Kandidatenmanifest (PR #482)

[PR #482](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/482) wurde als [56fdfe6130f7e04a41b9589cf0636aa93a5204d0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/56fdfe6130f7e04a41b9589cf0636aa93a5204d0) gemergt. Der CI-Pfad erzeugt jetzt aus dem exakten Debian-Paket und dem SPDX-SBOM ein deterministisches Native-Release-Manifest und eine eigene Manifest-Checksumme. Das Manifest bindet Source-Commit, SOURCE_DATE_EPOCH, Paket-Digest, SBOM-Digest, Namespace und Paketmetadaten; es kennzeichnet ausdrücklich `qualified=false` und `signed=false`. Dadurch wird Supply-Chain-Evidenz reproduzierbar vorbereitet, aber kein Live-Single-Host-Production-Gate geschlossen.

Die finalen Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335149) mit [Test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335149/job/140735833371) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335149/job/140735833571), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335178) sowie [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335203). [Real-VM](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335149/job/140736700528) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46067335149/job/140736699949) wurden übersprungen; kein Live-Gate ist geschlossen.

[PR #483](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/483) synchronisierte den Production-Tracker auf den aktuellen Main [497dcb89633b6cf3797ee443d56d8e4a7a811ac2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/497dcb89633b6cf3797ee443d56d8e4a7a811ac2). `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der runtime-relevante Kandidatenpfad umfasst PR #479 und PR #482; der alte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: unveränderlichen Kandidaten aus dem aktuellen Main [497dcb89633b6cf3797ee443d56d8e4a7a811ac2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/497dcb89633b6cf3797ee443d56d8e4a7a811ac2) bauen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM-/Vulnerability-Abschluss, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen. Der dokumentierte Tag-/`workflow_dispatch`-Berechtigungsblocker wird nicht wiederholt.

## 2026-11-27 — Docker-Engine-Neustart im Native-E2E (PR #479)

[PR #479](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/479) wurde als [ba2b820d735c71a2681fc7b0636fecac5800890e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ba2b820d735c71a2681fc7b0636fecac5800890e) gemergt. Der Ubuntu-24.04-E2E-Harness führt nach dem erfolgreichen Workload-Lifecycle jetzt einen echten `systemctl restart docker.service` aus und prüft anschließend erneut den Zustand, die Endpunkte und die Container-Identitäten. Damit ist der Docker-Neustart als reproduzierbarer Testschritt im Kandidatenpfad verankert; ein Live-Gate ist dadurch noch nicht geschlossen.

Die automatisierten Prüfungen bestanden in [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591366) mit [Test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591366/job/140713614867) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591366/job/140713615283), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591343) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591347). Der [real-vm-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591366/job/140714463881) und der [real-PITR-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46060591366/job/140714463938) wurden übersprungen; Fixture-/CI-Erfolg ersetzt keinen echten Ubuntu-Lauf.

[PR #480](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/480) synchronisierte anschließend den Production-Tracker und wurde als [05365d711f1e7a0b3a09ed8407aa0749b78e7488](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/05365d711f1e7a0b3a09ed8407aa0749b78e7488) gemergt. Der unveränderte runtime- und E2E-relevante Kandidatenstand bleibt [ba2b820d735c71a2681fc7b0636fecac5800890e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ba2b820d735c71a2681fc7b0636fecac5800890e); der aktuelle Main enthält zusätzlich nur die Tracker-Synchronisation.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Offen bleiben: unveränderlicher Build und Digest-Abgleich, Ubuntu-Installation, Docker-/etcd-Lifecycle auf einem frischen Host, Backup/Restore, Upgrade/Rollback, begrenzter Load-/Soak-Test, SBOM, Signierung/Provenienz, Maintainer-Prüfung, Feedback und finale Go-/No-Go-Entscheidung. HA/Multi-Host, Quorum und Kubernetes-Production bleiben Erweiterungspfade außerhalb des ersten Releases.

Nächster Schritt: einen unveränderlichen Kandidaten aus dem runtime-relevanten Stand [ba2b820d735c71a2681fc7b0636fecac5800890e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ba2b820d735c71a2681fc7b0636fecac5800890e) bauen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. Tag- und `workflow_dispatch`-Berechtigungsblocker werden nicht wiederholt.

## 2026-11-27 — Native-Inventur und redigierte State-Antworten fail-closed (PR #474)

[PR #474](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/474) wurde als [d6d730d6f9e4825023a5bbf47cc9ffde62911340](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d6d730d6f9e4825023a5bbf47cc9ffde62911340) gemergt. `ValidateNativeSingleHost()` prüft nun auch die vollständige persistierte Inventur; dadurch werden manipulierte Workload-, Node- und Allocation-Records außerhalb des etcd-CAS-Pfads abgewiesen. Der Go-Client validiert redigierte `GET /v1/state`-Projektionen mit demselben Inventurvertrag, ohne bewusst entfernten Secret-Ciphertext fälschlich als Fehler zu behandeln. Regressionen decken mutable Images, nicht-private Node-Adressen und redigierte/exponierte Secret-Felder ab.

Der finale PR-Lauf bestand mit [Native/runtime + Package-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876961) ([test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876961/job/140688356091), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876961/job/140688356485)), [Kubernetes-Verträgen](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876993) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876906). Real-VM ([Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876961/job/140689199482)) und real-PITR ([Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876961/job/140689198472)) wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. Ein früherer PR-Stand scheiterte am Secret-Projection-Regressionstest und wurde vor dem Merge korrigiert.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der Tag-/`workflow_dispatch`-Berechtigungsblocker bleibt einmalig dokumentiert und wird nicht wiederholt.

Nächster Release-Schritt: unveränderlichen Kandidaten aus dem aktuellen Main-Commit [d6d730d6f9e4825023a5bbf47cc9ffde62911340](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d6d730d6f9e4825023a5bbf47cc9ffde62911340) erstellen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen.

## 2026-11-27 — Persistierte Event-Records fail-closed (PR #471)

[PR #471](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/471) wurde als [bea5189499275880d66c3c486d1ebc0f98232945](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bea5189499275880d66c3c486d1ebc0f98232945) gemergt. Das State-Modell validiert persistierte Event-IDs, Zeitstempel sowie begrenzte control-freie Action-/Target-Texte jetzt vor Status-Ausgabe, Reconciliation und Backup. Manipulierte Log-/Terminal-Injection-Daten werden mit `EVENT_RECORD_INVALID` abgewiesen; Regressionen liegen in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/bea5189499275880d66c3c486d1ebc0f98232945/internal/model/model_test.go).

Die exakten Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46046079313), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46046079314) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46046079372). Real-VM und real-PITR wurden übersprungen; diese State-Härtung schließt kein Live-Single-Host-Production-Gate. Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Nächster Release-Schritt: unveränderlichen Kandidaten aus dem aktuellen Runtime-Commit `bea5189499275880d66c3c486d1ebc0f98232945` erstellen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen.

## 2026-11-27 — Überlappende persistierte Node-PodCIDRs fail-closed (PR #468)

[PR #468](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/468) wurde als [f2c13bd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f2c13bd3360308ab516b553ae46f0f8a4ac5e857) gemergt. Die persistierte Inventur weist jetzt überlappende gültige PodCIDRs zwischen Nodes mit `NODE_POD_CIDR_CONFLICT` zurück; leere PodCIDRs bleiben für zurückgestellte Profile zulässig. Die Registrierung hatte diese Überschneidung bereits abgewiesen, nun gilt dieselbe Invariante auch für Import, Backup und Commit-Validierung. Regressionen für disjunkte und überlappende Netze liegen in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/f2c13bd3360308ab516b553ae46f0f8a4ac5e857/internal/model/model_test.go).

Die exakten Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810984) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810984/job/140637570939) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810984/job/140637571296), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810956) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810943). Real-VM ([Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810984/job/140638597428)) und real-PITR ([Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810984/job/140638595211)) wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: einen unveränderlichen Kandidaten aus dem aktuellen Main-/Runtime-Stand `f2c13bd3360308ab516b553ae46f0f8a4ac5e857` bauen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. HA, Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Persistierte Allocation-Kollisionen fail-closed (PR #465)

[PR #465](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/465) wurde als [e49ffb3](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e49ffb3910f2359c81fc0e4aef24165d6d061d88) gemergt. Die persistierte Inventur weist jetzt doppelte nicht-null HostPorts auf demselben Node sowie doppelte Container-IPs fail-closed zurück. HostPort 0 bleibt ein expliziter, nicht veröffentlichter Legacy-Zustand; HostPorts werden pro Node bewertet. Regressionen liegen in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/e49ffb3910f2359c81fc0e4aef24165d6d061d88/internal/model/model_test.go). Damit sind Architektur, Backend/Runtime, Security und QA gegen persistierte Endpoint-Kollisionen abgesichert.

Die exakten Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185204) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185204/job/140608304585) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185204/job/140608305158), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185179) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185171). Real-VM und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. productionReady=false, Go/No-Go bleibt no-go, Countdown **9/100**. Der veröffentlichte Kandidat v0.2.0-dev.4-test.17 bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main e49ffb3910f2359c81fc0e4aef24165d6d061d88 bauen und den autorisierten Ubuntu-24.04-Pfad mit run_real_vm_e2e=true ausführen; danach Installation, Docker/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak sowie SBOM, Signatur und Provenienz auf demselben Kandidaten belegen. Der Tag-/workflow_dispatch-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Persistierte Allocation-Endpunkte fail-closed (PR #462)

[PR #462](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/462) wurde als [72d4006](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/72d40068e212bc16097e1e01c238bed35fb95173) gemergt. Die persistierte Inventur weist nicht aufgelöste, aber nicht veröffentlichte HostPort-Werte (0) weiterhin als Legacy-Zustand aus und lehnt jeden nicht-null HostPort außerhalb des Scheduler-Bereichs **22000–22999** sowie jede Container-IP außerhalb des PodCIDR des eingeschriebenen Nodes fail-closed ab. Der Regressionstest liegt in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/72d40068e212bc16097e1e01c238bed35fb95173/internal/model/model_test.go). Damit sind Architecture, Backend/Runtime, Security und QA für diesen Persistenzrand synchronisiert.

Die exakten Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683219) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683219/job/140579238073) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683219/job/140579238447), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683085) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683070). Real-VM und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. productionReady=false, Go/No-Go bleibt no-go, Countdown **9/100**. Der veröffentlichte Kandidat v0.2.0-dev.4-test.17 bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main 72d40068e212bc16097e1e01c238bed35fb95173 bauen und den autorisierten Ubuntu-24.04-Pfad mit run_real_vm_e2e=true ausführen; anschließend Installation, Docker/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, begrenzten Load/Soak und Signatur/Provenienz auf demselben Kandidaten belegen. Der Tag-/workflow_dispatch-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Discovery-Endpoints fail-closed (PR #458)

[PR #458](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/458) wurde als [8e44af0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8e44af05417c39a73610890f474180b040b3d980) gemergt. Host-geroutete Discovery-Endpunkte werden jetzt nur im Scheduler-Portbereich **22000–22999** veröffentlicht; Port 0, privilegierte Ports und Bereichsüberschreitungen werden vor CLI-/Dashboard-Ausgabe verworfen. Die Regressionen liegen in `internal/discovery/zone_test.go`.

Die finalen PR-Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46011079766), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46011079783) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46011079925). Real-VM und real-PITR wurden übersprungen; damit ist **kein** Live-Single-Host-Production-Gate geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der alte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: unveränderlichen Kandidaten aus Native Main `8e44af05417c39a73610890f474180b040b3d980` bauen und den autorisierten Ubuntu-24.04-`run_real_vm_e2e=true`-Pfad ausführen. Der Tag-/`workflow_dispatch`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.

## 2026-11-27 — Discovery-CLI-Eingaben fail-closed (PR #455)

- [PR #455](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/455) wurde als [9411d9a421b7161348338e7a773e3e564d772cb5](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9411d9a421b7161348338e7a773e3e564d772cb5) gemergt. Der Native-CLI-Befehl `discovery` weist unerwartete Positionsargumente jetzt vor dem Laden der Agent-Konfiguration mit `DISCOVERY_ARGUMENTS_INVALID` zurück. Der Regressionstest liegt in `internal/cli/cli_test.go`.
- Der finale PR-Stand [2d285db9d1144d2a4a7cd067d923e9a03820fb08](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2d285db9d1144d2a4a7cd067d923e9a03820fb08) bestand [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736642) mit [real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736642/job/140514823272), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736915) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736530). real-vm und real-PITR wurden übersprungen.
- Kein Live-Single-Host-Production-Gate wurde geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.
- Nächster Schritt: unveränderlichen Kandidaten aus Native-Main [9411d9a421b7161348338e7a773e3e564d772cb5](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9411d9a421b7161348338e7a773e3e564d772cb5) bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. Der Tag-/`workflow_dispatch`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt.

## 2026-11-27 — Volume-CLI-Eingaben fail-closed (PR #452)

- [PR #452](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/452) wurde als [89cd8c352d1d9d72bc3201462ac9e5a868c487fb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/89cd8c352d1d9d72bc3201462ac9e5a868c487fb) gemergt. Der Native-CLI-Pfad `volume list/create/release` weist unerwartete Positionsargumente ab und validiert Volume-Namen, Node-/Identitäts-IDs sowie UID/GID-Grenzen, bevor Konfiguration geladen oder das Netzwerk angesprochen wird. Regressionen stehen in `internal/cli/cli_test.go`.
- Der finale PR-Stand [96b3c1f2eb96b8f48e65cb138152e570a0dd5798](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/96b3c1f2eb96b8f48e65cb138152e570a0dd5798) bestand [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517282; real-etcd-Job https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517282/job/140490427375), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517512) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517362); real-vm und real-PITR wurden übersprungen. Ein früherer PR-Stand scheiterte am Compile-Check und wurde vor dem erfolgreichen finalen Lauf korrigiert.
- Dies schließt kein Live-Single-Host-Production-Gate. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt für diesen Code veraltet, unsigniert und nicht unveränderlich; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.
- Nächster Schritt: unveränderlichen Kandidaten aus Main `89cd8c352d1d9d72bc3201462ac9e5a868c487fb` bauen und anschließend den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. Der Tag/\`workflow_dispatch\`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt.

## 2026-11-27 — Maintenance-CLI-Argumente fail-closed (PR #449)

- [PR #449](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/449) wurde als [5e5f1fd93d4618bd9e187615fffdb08fbee0a9e1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5e5f1fd93d4618bd9e187615fffdb08fbee0a9e1) gemergt. Der Native-Befehl `maintenance` lehnt unerwartete Positionsargumente sowie ungültige/fehlende Operation-ID und Reason lokal ab, bevor Admin-Konfiguration oder Netzwerkzugriff erfolgt; die bisherige Prüfung ungültiger Aktionen bleibt erhalten. Regressionen sind in `internal/cli/cli_test.go` dokumentiert.
- Exakte PR-Prüfungen: [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242284), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242341) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242331) erfolgreich; der [real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242284/job/140462483976) war erfolgreich. real-vm und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist dadurch geschlossen.
- Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt auf `28efa7518e171a618d4dcf9ff3aba58cddaf3296` gebunden, veraltet, unsigniert und nicht unveränderlich. `productionReady=false`, Go/No-Go bleibt No-Go; Countdown **9/100**. Sieben-VM-HA, Quorum und Kubernetes-Production bleiben außerhalb des ersten Scopes.
- Nächster Schritt: unveränderlichen Kandidaten aus Main `5e5f1fd93d4618bd9e187615fffdb08fbee0a9e1` bauen und anschließend den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` starten. Der Tag/`workflow_dispatch`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt.

## 2026-11-27 — Recovery-Seal nil-State fail-closed (PR #446)

- [PR #446](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/446) wurde als [cdfc82d970eef770157ae9c41d9bafa142d90707](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cdfc82d970eef770157ae9c41d9bafa142d90707) gemergt. `internal/recovery.Seal` weist einen nil-`State` jetzt deterministisch mit `BACKUP_STATE_INVALID` zurück, bevor `ValidateInventory()` aufgerufen wird; damit bleibt die Backup-Grenze auch bei fehlerhaften Aufrufern panic-frei. Ein Regressionstest deckt den Fehlercode ab.
- Exakte PR-Prüfungen: [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295315), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295203) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295206) erfolgreich; der [real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295315/job/140432117768) war erfolgreich. real-vm und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist dadurch geschlossen.
- Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt auf `28efa7518e171a618d4dcf9ff3aba58cddaf3296` gebunden, veraltet, unsigniert und nicht unveränderlich. `productionReady=false`, Go/No-Go bleibt No-Go; Countdown **9/100**. Sieben-VM-HA, Quorum und Kubernetes-Production bleiben außerhalb des ersten Scopes.
- Nächster Schritt: unveränderlichen Kandidaten aus Main `cdfc82d970eef770157ae9c41d9bafa142d90707` bauen und anschließend den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` starten. Der Connector kann den autorisierten Tag bzw. `workflow_dispatch` nicht ausführen; dieser Blocker wird nicht wiederholt.

## 2026-11-27 — Native-Backup-Profil fail-closed (PR #443)

- [PR #443](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/443) wurde als [551162dd598d1860ec9537a8cdb3bca365b56bb4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/551162dd598d1860ec9537a8cdb3bca365b56bb4) gemergt. Der Native-CLI-Pfad validiert Backup-Erstellung und Restore jetzt mit `ValidateNativeSingleHost`: Quelle, bestehender Zielzustand und der vorbereitete Folgezustand werden vor der Verarbeitung bzw. CAS-Übernahme geprüft. Ungültige oder mehrknotige Zustände werden mit `NATIVE_STATE_PROFILE_INVALID` abgewiesen; die generische Recovery-Bibliothek bleibt für spätere Profile wiederverwendbar.
- Exakte PR-Prüfungen: [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45969482513), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45969482599) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45969482748) erfolgreich. real-vm und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist dadurch geschlossen.
- Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt auf `28efa7518e171a618d4dcf9ff3aba58cddaf3296` gebunden, veraltet, unsigniert und nicht unveränderlich. `productionReady=false`, Go/No-Go bleibt No-Go; Countdown **9/100**. Sieben-VM-HA, Quorum und Kubernetes-Production bleiben außerhalb des ersten Scopes.
- Nächster Schritt: unveränderlichen Kandidaten aus Main `551162dd598d1860ec9537a8cdb3bca365b56bb4` bauen und anschließend den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` starten.

## 2026-11-27 — Native-Startup-State fail-closed (PR #441)

- [PR #441](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/441) wurde als [52dff842451a1bf3c4709acf1c1651c02cd9c2d7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/52dff842451a1bf3c4709acf1c1651c02cd9c2d7) gemergt. Der Control-Daemon validiert den persistierten Zustand jetzt vor dem TLS-Listener gegen das Native-Single-Host-Profil; auch ein Setup-Resume stoppt bei ungültiger Inventur oder Profilüberschreitung. Die Native-Grenzen bleiben 1 Node, 20 Workloads und 50 Allocations; generische Mehrhost-Grenzen bleiben für den späteren Erweiterungspfad erhalten.
- Exakte PR-Prüfungen: [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45961609946), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45961610067) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45961610025) erfolgreich. real-vm und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist dadurch geschlossen.
- Der veröffentlichte Kandidat v0.2.0-dev.4-test.17 bleibt auf 28efa7518e171a618d4dcf9ff3aba58cddaf3296 gebunden, veraltet, unsigniert und nicht unveränderlich. productionReady=false, Go/No-Go bleibt No-Go; Countdown **9/100**. Sieben-VM-HA, Quorum und Kubernetes-Production bleiben außerhalb des ersten Scopes.
- Nächster Schritt: unveränderlichen Kandidaten aus dem aktuellen Main bauen und anschließend den autorisierten Ubuntu-24.04-Lauf mit run_real_vm_e2e=true starten.

## 2026-11-27 — Native Single-Host admission profile wired to the control process (PR #439)

- [PR #439](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/439) wurde als [5d848c585aa24b065bd1807aeab550482dd6ff6c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5d848c585aa24b065bd1807aeab550482dd6ff6c) gemergt. Der echte Native-Control-Prozess setzt jetzt NativeSingleHost=true; damit gelten NativeMaxNodes=1, NativeMaxWorkloads=20 und NativeMaxAllocations=50 nur für den verbindlichen Single-Host-Pfad. Die generischen Modellgrenzen bleiben für den ausdrücklich deferred Mehrhost-Erweiterungspfad erhalten.
- Exakte Prüfungen: [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45955910147), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45955915226) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45955915225) erfolgreich. real-vm und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist dadurch geschlossen.
- Der veröffentlichte Kandidat v0.2.0-dev.4-test.17 bleibt auf 28efa7518e171a618d4dcf9ff3aba58cddaf3296 und ist für diese Änderung veraltet. productionReady=false, Go/No-Go bleibt No-Go; sieben-VM-HA und Kubernetes-Production bleiben außerhalb des ersten Scopes.
- Nächster Schritt: neuer unveränderlicher Kandidat aus dem aktuellen Main und anschließend autorisierter Ubuntu-24.04-run_real_vm_e2e=true-Lauf.

## 2026-11-27 — Native allocation boundary aligned (PR #437)

- [PR #437](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/437) wurde als [0ce8e8254a073464081211ad4920262d47b68cf0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0ce8e8254a073464081211ad4920262d47b68cf0) gemergt. Die Native-Runtime begrenzt die persistierte Allocation-Inventur jetzt auf 50 Einträge und stimmt damit mit dem verbindlichen Single-Host-Scope überein; ein Regressionstest weist den 51. Eintrag mit `STATE_CAPACITY_REACHED` zurück.
- Exakte PR-Prüfungen: [Native/runtime einschließlich real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45949044127), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45949044133) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45949044189) erfolgreich. real-vm und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist dadurch geschlossen.
- Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt stale, unsigniert und nicht unveränderlich. Ubuntu-Installation, Backup/Restore, Upgrade/Rollback, Load/Soak, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen; `productionReady=false`, Entscheidung `no-go`, Countdown **9/100**.
- Nächster Handoff: unveränderlichen Kandidaten aus Main [0ce8e8254a073464081211ad4920262d47b68cf0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0ce8e8254a073464081211ad4920262d47b68cf0) bauen und mit `run_real_vm_e2e=true` auf Ubuntu 24.04 qualifizieren. Tag/Workflow-Dispatch bleiben ein einmalig dokumentierter Connector-Blocker; keine sieben-VM-HA- oder Kubernetes-Production-Qualifikation starten.

## 2026-11-27 — Restore-tree verification bounded (PR #426)

- [PR #426](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/426) wurde als [124a176fd9a6897ae9931c32070e1b7a74fdfb43](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/124a176fd9a6897ae9931c32070e1b7a74fdfb43) gemergt. Die Native-Volume-Restore-Integritätsprüfung begrenzt jetzt Bytes, Einträge und Tiefe auf dieselben Archivgrenzen wie Export/Extract. Ein lokal vergrößertes oder manipuliertes Restore-Ziel kann bei ACK-Replays nicht mehr ungebunden gelesen werden; ein neuer Regressionstest deckt die Byte-Grenze ab.
- Exakter PR-Head [8dd7bfd74d3b455c7a5a2adf6da9eb9bb5ff7687](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8dd7bfd74d3b455c7a5a2adf6da9eb9bb5ff7687): [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45919510060), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45919510070) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45919510172) erfolgreich; real-vm und real-PITR wurden übersprungen.
- Diese Recovery-/Runtime-Härtung schließt kein Single-Host-Production-Gate. Der Countdown bleibt bei **9/100**; `productionReady=false`, Entscheidung `no-go`.
- Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt an `28efa7518e171a618d4dcf9ff3aba58cddaf3296` gebunden, unsigniert und nicht unveränderlich. Ubuntu-Installation, Backup/Restore, Upgrade/Rollback, Load/Soak, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen.

## 2026-11-27 — Docker response-boundary hardening (PR #424)

- [PR #424](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/424) wurde als [7e07433ca88a8c00dba699260a2f97f2394deb4a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7e07433ca88a8c00dba699260a2f97f2394deb4a) gemergt. Der Native-Docker-Adapter begrenzt jetzt Image-Pull-, Image-Load- und Container-Log-Antworten; jeder JSON-Stream wird strict validiert. Überlange, abgeschnittene, doppelte/case-ambige, nachgestellte oder fehlerhafte Ereignisse werden fail-closed behandelt; explizite Docker-Pullfehler behalten den stabilen Fehlercode `IMAGE_PULL_FAILED`.
- Exakter PR-Head [ee2f90a166760369a89d64cb8ce46850bc7f6963](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ee2f90a166760369a89d64cb8ce46850bc7f6963): [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45913630095) erfolgreich (Test und real-etcd erfolgreich; real-vm und real-PITR übersprungen), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45913630058) erfolgreich, [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45913630098) erfolgreich.
- Die Regression deckt Response-Limits, strict JSON, Mehrdeutigkeit, Fehlerereignisse und gültige Docker-Ereignis-Streams ab. Diese Evidenz ist Runtime-/Security-Härtung; sie schließt kein Single-Host-Production-Gate. Der Countdown bleibt bei **9/100**; `productionReady=false`.
- Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` ist weiterhin an einen älteren Commit gebunden, unsigniert und nicht unveränderlich. Ubuntu-Installation, Backup/Restore, Upgrade/Rollback, Load/Soak, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen.

## 2026-11-26 — PostgreSQL-Operationspfade fail-closed (PR #422)

- [PR #422](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/422) wurde als [796f26e2ddcf754b02c007af4ce0f025d4a87da9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/796f26e2ddcf754b02c007af4ce0f025d4a87da9) gemergt. Ungültige Datenbank-Endpunkte werden mit `PRIVATE_DATABASE_ENDPOINT_REQUIRED`, fehlerhafte WireGuard-Routen mit `WIREGUARD_ROUTE_INVALID` und ungültige UTF-8-Ausgaben der PostgreSQL-Clients mit `POSTGRES_CLIENT_VERSION_INVALID` fail-closed abgewiesen; negative Regressionstests decken alle drei Pfade ab.
- Exakter PR-Head [318f46820542aa05c0f91b199e2ec3ceae1052c7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/318f46820542aa05c0f91b199e2ec3ceae1052c7): [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45907729007) erfolgreich (Test und real-etcd erfolgreich; real-vm und real-PITR übersprungen), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45907728933) erfolgreich und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45907729047) erfolgreich.
- Diese Operations-/Security-Härtung schließt kein Live-Production-Gate. `v0.2.0-dev.4-test.17` bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.
- Der nächste Kandidat muss aus Main [796f26e2ddcf754b02c007af4ce0f025d4a87da9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/796f26e2ddcf754b02c007af4ce0f025d4a87da9) gebaut und anschließend mit `run_real_vm_e2e=true` auf Ubuntu 24.04 qualifiziert werden. Der Connector kann Tag/`workflow_dispatch` nicht ausführen; der Blocker wird nicht wiederholt.
- HA/Multi-Host/Quorum und Kubernetes-Production bleiben Erweiterungspfade außerhalb des ersten Native-Single-Host-Scopes.

## 2026-11-26 — PITR-Konfiguration fail-closed (PR #420)

- [PR #420](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/420) wurde als [15ceb4ec891387268e816a79366dec1768917c0e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/15ceb4ec891387268e816a79366dec1768917c0e) gemergt. PITR weist ungültiges UTF-8 im privaten Cipher-Secret mit `PITR_CIPHER_SECRET_ENCODING_INVALID` zurück und normalisiert nicht numerische `pg1-port`-Werte auf `PITR_PORT_INVALID`; beide Pfade haben Regressionstests.
- Exakte CI-Nachweise für den PR-Head [f5f5f3dfaff0d444bd316ab9fd7b4cf75cb77d0b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f5f5f3dfaff0d444bd316ab9fd7b4cf75cb77d0b): [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45900689098) erfolgreich (real-vm und real-PITR übersprungen), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45900689080) erfolgreich und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45900689051) erfolgreich.
- Diese Operations-/Recovery-Input-Validation schließt kein Live-Production-Gate. `v0.2.0-dev.4-test.17` bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.
- HA/Multi-Host/Quorum und Kubernetes-Production bleiben außerhalb des ersten Native-Single-Host-Scope.
- Nächster Handoff: unveränderlichen Kandidaten aus Main [15ceb4ec891387268e816a79366dec1768917c0e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/15ceb4ec891387268e816a79366dec1768917c0e) bauen und darauf Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- sowie Signatur-/Provenance-Gates ausführen.

## 2026-11-26 — Native-Bootstrap-Eingaben fail-closed (PR #418)

- [PR #418](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/418) wurde als [4224039d0addb0a541785a94b3dd3e3983a4b61e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4224039d0addb0a541785a94b3dd3e3983a4b61e) gemergt. Native Bootstrap weist ungültiges UTF-8 in `/etc/hosts`, `known_hosts` und Remote-Preflight-Ausgaben mit stabilen Fehlercodes zurück.
- Regressionen verwenden echte ungültige Bytes und prüfen alle drei Eingabepfade.
- Exakte CI-Prüfung: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45893968020), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45893968015) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45893968183) erfolgreich; `real-vm` und `real-PITR` übersprungen.
- Diese Operations-/Input-Validation-Härtung schließt kein Live-Production-Gate. `v0.2.0-dev.4-test.17` bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.
- HA/Multi-Host/Quorum und Kubernetes-Production bleiben außerhalb des ersten Native-Single-Host-Scope.
- Nächster Handoff: unveränderlichen Kandidaten aus Main 4224039d0addb0a541785a94b3dd3e3983a4b61e bauen und darauf Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- sowie Signatur-/Provenance-Gates ausführen.

## 2026-11-26 — Persistierte Allocation-Phasen fail-closed (PR #416)

- [PR #416](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/416) wurde als [2627e37201db7ebfdbc31b0a05c9f331d9eef6df](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2627e37201db7ebfdbc31b0a05c9f331d9eef6df) gemergt. Persistierte Allocation-Phasen werden vor Inventory-Validierung und Reconciliation gegen die explizite Native-State-Machine geprüft; leere oder unbekannte Werte werden fail-closed abgewiesen.
- Regressionen decken leere, unbekannte und nicht unterstützte Phasen ab; die betroffenen State-Fixtures tragen jetzt die gültige Phase `assigned`.
- Exakte CI-Prüfung des Heads: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45887037586) erfolgreich, [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45887037581) erfolgreich und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45887037638) erfolgreich. `real-vm` und `real-PITR` waren übersprungen.
- Diese Runtime-/State-Härtung schließt kein Live-Production-Gate. Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.
- HA/Multi-Host/Quorum und Kubernetes-Production bleiben außerhalb des ersten Native-Single-Host-Scope.
- Nächster Handoff: neuen unveränderlichen Kandidaten aus Main 2627e37201db7ebfdbc31b0a05c9f331d9eef6df bauen und darauf die Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- sowie Signatur-/Provenance-Gates mit `run_real_vm_e2e=true` ausführen; der Tag-/Dispatch-Blocker ist dokumentiert und wird nicht wiederholt.

## 2026-11-26 — Dashboard-Login strikt validiert

- PR #401 wurde aus Main `029b2d4ff29e590f2621adb574c14381dcf254f9` rebasiert und als `07c5d127687fdd9948919cacde6e9ad6f404a349` gemergt: https://github.com/JossefMo1/Werftkern_Kubernetes/pull/401
- Der lokale Dashboard-Login akzeptiert jetzt nur noch einen vollständigen, strikt validierten JSON-Wert. Nachlaufende JSON-Werte und case-fold doppelte Felder werden vor dem Vergleich des Einmalcodes abgewiesen; die 2-KiB-Eingangsgrenze bleibt aktiv.
- Exakte Verifikation des Heads `dad2580ec927dd7389673fed54c47ead76eda6c2`: Native (inkl. real-etcd) https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45832879069, Kubernetes-Contracts https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45832878958 und Source-/Publication-Audit https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45832878968 erfolgreich. `real-vm` und `real-PITR` waren übersprungen.
- Diese Security-/UX-Härtung schließt kein Live-Production-Gate. Der alte `v0.2.0-dev.4-test.17`-Kandidat bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.
- Aktueller Handoff: Main `07c5d127687fdd9948919cacde6e9ad6f404a349`; ein neuer unveränderlicher RC muss daraus für Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- und Signaturprüfungen gebaut werden.
## 2026-11-26 — Dashboard-Proxy-Grenze und CI-Runner-Evidenz

- PR #399 wurde aus dem aktuellen Main b13a51f3b0e75901cd4f654def766254293ce56e rebasiert und als 3f3301ecd5d20d8dcf176aba63d5c3e6d05b8076 gemergt: https://github.com/JossefMo1/Werftkern_Kubernetes/pull/399
- Der Dashboard-Control-Plane-Proxy liest Antworten nur noch bis zur dokumentierten Zustandsgrenze; nicht lesbare oder zu große Antworten werden mit 502 und stabilen Fehlercodes abgewiesen, statt abgeschnitten weitergereicht zu werden.
- Der erste Native-Lauf für #399 scheiterte ausschließlich am nicht benötigten packages.microsoft.com-APT-Repository des gehosteten Ubuntu-Runners (403, Paket nicht gefunden). Die CI isoliert solche optionalen Quellen jetzt nur für den Smoke-Test und stellt sie im Cleanup wieder her.
- Verifikation des korrigierten Heads 5c6b6833ccdaf5d8b754841531932c9d1c9ebeb9: Native (inkl. real-etcd) https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45824933962, Kubernetes-Contracts https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45824933974 und Source-/Publication-Audit https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45824933967 erfolgreich. real-vm und real-PITR waren übersprungen.
- Dies ist Runtime-/CI-Härtung, kein Live-Production-Gate. Der alte v0.2.0-dev.4-test.17-Kandidat bleibt stale, unsigniert und nicht unveränderlich; productionReady=false, Entscheidung no-go.
- Aktueller Handoff: Main 3f3301ecd5d20d8dcf176aba63d5c3e6d05b8076; als Nächstes muss ein unveränderlicher RC aus diesem Main für kandidatengebundene Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- und Signaturprüfungen bereitgestellt werden.
# Docker Engine response boundary handoff — PR #397 (2026-11-26)

- Code: [PR #397](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/397), merged commit [fd58520](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/fd585204c834bcd3f80c53aad61bac831ba39a13).
- Runtime change: Docker Engine version responses are bounded to 64 KiB and API JSON responses to 4 MiB; strict validation rejects trailing JSON and case-fold duplicate members before decoding.
- Regression coverage: [Native runtime / Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45823173437), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45823173749) and [Source/Publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45823173424) passed. Real-vm and real-PITR were skipped because candidate-input execution was not enabled.
- No Single-Host production gate closed. productionReady=false, decision no-go; test.17 remains stale, unsigned and mutable.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from current Main fd585204c834bcd3f80c53aad61bac831ba39a13 and run candidate-bound Ubuntu installation, Docker/etcd lifecycle, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks.
# Control-plane error boundary handoff — PR #395 (2026-11-26)

- Code: [PR #395](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/395), merged commit [98cc94b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/98cc94be7b7b6866c49a544b6a484af5dbea6879).
- Runtime/security change: non-2xx control-plane responses are bounded to 8 KiB and validated with the strict JSON contract before an API error code is exposed. Trailing JSON, case-fold duplicate members and oversized responses fail closed with CONTROL_PLANE_ERROR_RESPONSE_INVALID.
- Regression coverage: [Native runtime tests](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45814527042) and the exact PR head's Real-etcd job passed; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45814527078) and [Source/Publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45814527001) passed. Real-vm and real-PITR were skipped because candidate-input execution was not enabled.
- No Single-Host production gate closed. productionReady=false, decision no-go; test.17 remains stale, unsigned and mutable.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from current Main 98cc94be7b7b6866c49a544b6a484af5dbea6879 and run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The connector cannot create the authorized tag or dispatch workflow_dispatch; the blocker remains recorded and is not repeated.
# Recovery and archive integrity handoff — PRs #392/#393 (2026-11-26)

- Code: [PR #392](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/392) merged as [0723e98](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0723e9863db9fdd25f9b3463e4efee1d7421a7cd); [PR #393](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/393) merged as [b5da254](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b5da254fcd4aea95d504dc578a45ab6187d480a2).
- Operations/recovery boundary: #392 validates the journal-controlled service list before signature verification, maintenance-lock acquisition or phase writes, so malformed recovery state cannot strand a host in explicit recovery.
- Backup/restore boundary: #393 validates authenticated volume-archive headers with strict JSON decoding before deriving archive keys; duplicate/case-folded members and trailing JSON are rejected.
- CI evidence: #392 Native/runtime + real-etcd [workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45787124269), Kubernetes contracts [workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45787124345), source/publication [workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45787124208); #393 Native/runtime + real-etcd [workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45806589464), Kubernetes contracts [workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45806589543), source/publication [workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45806589398) — all successful. Real-vm and real-PITR jobs were skipped for #393 because candidate-input execution was not enabled.
- No Single-Host production gate closed. The published test.17 candidate remains stale, unsigned and mutable; productionReady=false and the decision remains no-go.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from current Main b5da254fcd4aea95d504dc578a45ab6187d480a2 and run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The connector cannot create the authorized tag or dispatch workflow_dispatch; that blocker is recorded once and is not repeated.

# Upgrade recovery phase guard handoff — PR #368 (2026-11-25)

- Code: [PR #368](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/368), merged commit [79c8688](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/79c8688286aacd916156dfb638e86c5372812976).
- Runtime/operations change: `werft-ops upgrade recover` now accepts only explicitly interrupted journal phases. Completed or unknown phases fail closed with `RECOVERY_PHASE_NOT_INTERRUPTED` before signature verification or any host mutation.
- Regression coverage: `test_recover_rejects_completed_journal_before_external_commands` writes a completed private journal, asserts the phase error and proves the command runner was never called.
- PR checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45640555952), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45640555833) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45640555904) — all successful. [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45640555952/job/139299258427) and [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45640555952/job/139299257747) were skipped because the candidate-input flag was not enabled.
- No Single-Host production gate closed. `productionReady=false`, decision `no-go`; published test.17 remains stale, mutable and unsigned. The tracker records the exact current Main commit and the connector's tag/dispatch blocker.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from the current Main ref at execution time (the merged runtime hardening from [79c8688](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/79c8688286aacd916156dfb638e86c5372812976) is already in history), then run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The current connector cannot create the authorized tag or dispatch `workflow_dispatch`; that blocker is recorded and not repeated.

# Secret staging content-integrity handoff — PR #365 (2026-11-25)

- Code: [PR #365](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/365), merged commit [fc16c997](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/fc16c9978741fc9d792da781d1b697b2612af653).
- Runtime/security change: reusable secret staging now binds a manifest to the spec hash and a digest for every secret file; reuse rechecks regular-file type, mode, bounded size and bytes. Content drift fails closed with SECRET_MATERIAL_CONTENT_MISMATCH.
- Regression coverage: TestSecretManifestReuseRejectsContentDrift mutates staged secret bytes and verifies fail-closed reuse.
- PR checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45634285219), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45634285314) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45634285257) — all successful; real-vm/PITR skipped.
- No Single-Host production gate closed. productionReady=false, decision no-go; test.17 remains stale, mutable and unsigned.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from [fc16c997](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/fc16c9978741fc9d792da781d1b697b2612af653), then run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The current connector cannot create tags or dispatch workflow_dispatch; that blocker is recorded and not repeated.

# Restore receipt tree-integrity handoff — PR #362 (2026-11-25)

- Code: [PR #362](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/362), merged commit [97d2fd0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/97d2fd03d551df707aeff8895a79e8a179382458).
- Recovery/runtime change: Native volume restore receipts now include a deterministic digest of the extracted data tree (paths, types, permissions, sizes and regular-file bytes). Every retry verifies the receipt before sending the completion acknowledgement; drift, unsafe entries or legacy receipts without a tree digest fail closed and never replace the existing tree.
- Regression coverage: the privileged CLI integration test mutates the extracted tree before a lost-ACK retry and after completion, verifies the integrity error, confirms the pending state is not acknowledged, then confirms a clean retry succeeds.
- PR checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45629127583), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45629127066) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45629128409) — all successful; real-vm/PITR skipped.
- Post-merge Main checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45629751096), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45629750862) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45629750919) — all successful; real-vm/PITR skipped.
- No Single-Host production gate closed. `productionReady=false`, decision `no-go`; the published v0.2.0-dev.4-test.17 remains stale, mutable and unsigned.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from [97d2fd0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/97d2fd03d551df707aeff8895a79e8a179382458), then run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The current connector cannot create tags or dispatch workflow_dispatch; that blocker is recorded and not repeated.

# Failover replay-safety handoff — PR #356 (2026-11-25)

- Code: [PR #356](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/356), merged commit [bc17c84](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bc17c840e8acf22c91f47f354b338f97a8a5a050).
- Runtime/state change: failover retries are allowlisted to GET/HEAD, sequence-safe heartbeat/etcd-range requests, and receipt-backed workload/secret mutations; keyed maintenance, registration, restore and unknown mutations are not replayed after an ambiguous acknowledgement.
- Regression coverage: keyed maintenance is not replayed; keyed secret mutation retries remain supported.
- PR checks: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45598966389), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45598966331), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45598966221) — all successful; real-etcd passed, real-vm/PITR skipped.
- Main checks: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45599427641), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45599428071), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45599427813) — all successful; real-etcd passed, real-vm/PITR skipped.
- No Single-Host production gate closed. productionReady=false, decision no-go; the published v0.2.0-dev.4-test.17 remains stale, mutable and unsigned.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: build one immutable candidate from [bc17c84](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bc17c840e8acf22c91f47f354b338f97a8a5a050), then run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The current connector cannot create tags or dispatch workflow_dispatch; that blocker is recorded and not repeated.

# Allocation spec-integrity handoff — PR #354 (2026-11-25)

- Code: [PR #354](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/354), merged commit [39183a8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/39183a82fb1062674799a3483f5ae30a9e4b2e92).
- Runtime/state change: allocation specs must match the referenced workload's current generation or a retained historical revision; divergent state is rejected before reconciliation and secret/volume authorization.
- PR checks: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45590345023), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45590345226), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45590345089) — all successful; real-etcd passed, real-vm/PITR skipped.
- Main checks: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45590771288), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45590770738), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45590770191) — all successful; real-etcd passed, real-vm/PITR skipped.
- No Single-Host production gate closed. productionReady=false, decision no-go; the published v0.2.0-dev.4-test.17 remains stale, mutable and unsigned.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: create one immutable candidate from [39183a8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/39183a82fb1062674799a3483f5ae30a9e4b2e92), then run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The current connector cannot create tags or dispatch workflow_dispatch; that blocker is recorded and not retried.

---

# Allocation cross-index handoff — PR #352 (2026-11-25)

- Code: [PR #352](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/352), merged commit [408aee6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/408aee69fed10b3974d6022a2e3719a9cd495981).
- Runtime/state change: persisted allocation records are rejected before reconciliation and secret authorization when the allocation name does not match the workload or its generation is ahead of the workload generation; valid current-generation records remain accepted.
- PR checks: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45585269729), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45585269745), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45585269765) — all successful; real-etcd passed, real-vm/PITR skipped.
- Main checks: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45585724784), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45585724789), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45585724912) — all successful; real-etcd passed, real-vm/PITR skipped.
- No Single-Host production gate closed. `productionReady=false`, decision `no-go`; the published `v0.2.0-dev.4-test.17` remains stale, mutable and unsigned.
- HA/multi-host/quorum and Kubernetes-Production remain deferred outside the first Native scope.
- Next handoff: create one immutable candidate from commit [408aee6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/408aee69fed10b3974d6022a2e3719a9cd495981), then run candidate-bound Ubuntu installation, backup/restore, upgrade/rollback, bounded soak and signing/provenance checks. The current connector cannot create tags or dispatch workflow_dispatch; that blocker is recorded and not retried.

---

# Idempotency receipt state handoff — PR #349 (2026-11-25)

[PR #349](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/349) merged as [5d9813c02d243854d9fa33127b7236274a01257c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5d9813c02d243854d9fa33127b7236274a01257c). Persisted idempotency receipts are now validated fail-closed before reconciliation or backup: request ID, SHA-256 hash, workload or validated secret owner, positive generation, and timestamp are required. Secret mutation receipts retain the explicit `secret:<name>/<version>` owner namespace with name/version validation. Negative coverage covers malformed hash, owner, generation and timestamp plus valid secret-owner compatibility.

PR checks passed: Native [45580938962](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45580938962) (test and real-etcd success; real-vm/PITR skipped), Kubernetes [45580938903](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45580938903), Source/Privacy [45580938754](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45580938754). Post-merge Main checks passed: Native [45581360321](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45581360321) (test and real-etcd success; real-vm/PITR skipped), Kubernetes [45581360550](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45581360550), and Source/Privacy [45581360619](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45581360619).

This closes no Single-Host production gate. The current published `v0.2.0-dev.4-test.17` artifact remains stale, mutable and unsigned; `productionReady=false` and the decision remains no-go. HA, multi-host and Kubernetes-production remain deferred outside the first Native single-host scope.

Next handoff: build an immutable candidate from [5d9813c02d243854d9fa33127b7236274a01257c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5d9813c02d243854d9fa33127b7236274a01257c) and run the exact Ubuntu 24.04 path, then separately complete same-candidate backup/restore, upgrade/rollback, bounded load/soak, signing/provenance, user feedback and final maintainer Go/No-Go. The connector cannot create the authorized tag or dispatch `workflow_dispatch`; this external blocker is documented and not repeated.

# Dashboard future-heartbeat handoff — PR #347 (2026-11-25)

[PR #347](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/347) merged as [c8d06d30dc0b8bcf40f7b93892efe3984afeea67](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c8d06d30dc0b8bcf40f7b93892efe3984afeea67). The Dashboard now rejects invalid or more-than-5-second future node heartbeats, matching the Native controller's scheduling tolerance; earlier UI logic treated a future timestamp as healthy because its age was negative. The browser fixture covers a 6-second future heartbeat and recovery to a current heartbeat. This fixture uses in-memory synthetic state and is not live-cluster evidence.

PR checks passed: Native [45572381574](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45572381574) (test and real-etcd; real-vm/PITR skipped), Kubernetes contracts [45572381543](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45572381543), and Source/Privacy [45572381529](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45572381529). Post-merge Main checks passed: Native [45572767523](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45572767523) (test and real-etcd; real-vm/PITR skipped), Kubernetes [45572767551](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45572767551), and Source/Privacy [45572767538](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45572767538).

No exact-candidate Ubuntu installation, backup/restore, upgrade/rollback, bounded-soak or signed-artifact gate closed. The published v0.2.0-dev.4-test.17 artifact remains stale, mutable and unsigned; productionReady=false and the decision remains no-go. HA, multi-host and Kubernetes-production remain deferred outside the first Native single-host scope.

# Native persisted-state index validation handoff — PR #345 (2026-11-25)

[PR #345](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/345) merged as [a2615800318d582997746f77fc7c4646bb98854c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a2615800318d582997746f77fc7c4646bb98854c). The Native state validator now rejects malformed gateway, workload, node, allocation and receipt map indexes and rejects event logs above the bounded 160-entry contract before reconciliation or backup. Regression coverage is in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/a2615800318d582997746f77fc7c4646bb98854c/internal/model/model_test.go) (TestStateRejectsIndexMismatches).

PR checks passed: Native [45564320179](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45564320179) (test and real-etcd success; real-vm/PITR skipped), Kubernetes contracts [45564320159](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45564320159), and Source/Privacy [45564320314](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45564320314). Post-merge Main checks passed: Native [45564642192](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45564642192) (test and real-etcd; real-vm/PITR skipped), Kubernetes [45564642195](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45564642195), and Source/Privacy [45564642260](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45564642260).

No Ubuntu installation, backup/restore, upgrade/rollback, bounded-soak or signed-artifact gate closed. The published v0.2.0-dev.4-test.17 artifact remains stale, mutable and unsigned; productionReady=false and the decision remains no-go. HA, multi-host and Kubernetes-production remain deferred outside the first Native single-host scope.

# Native volume-offline fail-closed handoff — PR #343 (2026-11-25)

[PR #343](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/343) merged as [7ca9f5a603a8b69a99b850b74bbe2dd5d2d9ff4f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7ca9f5a603a8b69a99b850b74bbe2dd5d2d9ff4f). Native volume-offline maintenance now rejects non-absolute or unresolved Docker mount sources instead of continuing with a lexical path. This makes the guard fail closed when canonicalization is unavailable, preventing a foreign or stale mount from bypassing overlap detection. Regression fixtures now create real temporary paths and cover an unresolved source.

The first PR run [45556326419](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556326419) failed because the old synthetic sibling fixture did not exist on the runner; the fixture was corrected before merge. Final PR checks passed: Native [45556658841](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556658841) (test and real-etcd), Kubernetes [45556658615](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556658615), and Source/Privacy [45556658688](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556658688).

Post-merge Main checks passed: Native [45556987066](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556987066) (test and real-etcd; real-vm and real-PITR skipped), Kubernetes [45556987133](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556987133), and Source/Privacy [45556987395](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45556987395). No Ubuntu installation, backup/restore, upgrade/rollback or bounded-soak gate closed. The published v0.2.0-dev.4-test.17 artifact remains stale, mutable and unsigned; productionReady=false and the decision remains no-go.

# Native rollback atomicity handoff — PR #341 (2026-11-25)

[PR #341](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/341) merged as [e2f64d1092ee6a8b088f79262408dbb5fbb2199b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e2f64d1092ee6a8b088f79262408dbb5fbb2199b). The Native model now validates archived rollback secrets and volumes before removing history or changing the active spec. A rejected rollback therefore remains side-effect free for direct callers as well as the etcd transaction path. Regression coverage is in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/e2f64d1092ee6a8b088f79262408dbb5fbb2199b/internal/model/model_test.go) (TestRollbackValidationFailureDoesNotMutateHistory).

PR checks passed: Native test and real-etcd ([45549728444](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45549728444), [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45549728444/job/138987748236), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45549728444/job/138987747757)); Kubernetes contracts ([45549728277](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45549728277)); Source/Privacy ([45549728284](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45549728284)). Post-merge Main checks also passed: Native test and real-etcd ([45550035506](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45550035506), [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45550035506/job/138988746875), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45550035506/job/138988747292)); Kubernetes contracts ([45550035510](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45550035510)); Source/Privacy ([45550035546](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45550035546)). The Main real-vm and real-PITR jobs were skipped; no Ubuntu installation or backup/restore gate was closed.

The published v0.2.0-dev.4-test.17 artifact remains stale, mutable and unsigned. Rebuild an immutable candidate from Main e2f64d1092ee6a8b088f79262408dbb5fbb2199b before reusing any live qualification evidence. productionReady=false; the decision remains no-go. HA, multi-host and Kubernetes-production remain deferred outside the first Native single-host scope.

# Native dashboard accessibility handoff — PR #339 (2026-11-25)

[PR #339](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/339) merged as [de52c82d69f796e826e7d754d046e09568e9a2de](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/de52c82d69f796e826e7d754d046e09568e9a2de). The local dashboard now exposes polite live announcements for connection and mutation state, contextual accessible names for workload/node actions, table caption/header scopes, a busy state, focus return after closing/submitting the rollout form, and reduced-motion handling. The browser fixture contract covers these semantics.

PR checks passed: Native test/package and real-etcd ([run 45543659980](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543659980), [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543659980/job/138967971174), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543659980/job/138967970914)); Kubernetes contracts ([45543659774](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543659774)); Source/Privacy ([45543659723](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543659723)). Post-merge Main checks passed: Native ([run 45543977277](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543977277), [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543977277/job/138968997492), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543977277/job/138968996914)), Kubernetes ([45543978665](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543978665)) and Source/Privacy ([45543977135](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543977135)). Main real-vm and real-PITR were skipped ([real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543977277/job/138969934478), [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45543977277/job/138969935044)); the public-repository alpha publisher skipped release creation ([45544027831](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45544027831)).

Local `node --check`, Python compilation and HTML parser checks passed. The local Chromium fixture was attempted but blocked by `TargetClosedError`; this is not browser or live-cluster evidence. No Single-Host production gate closed. The mutable, unsigned [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) still targets an older commit. The production decision remains no-go.

Next handoff: build a fresh immutable candidate from [de52c82d69f796e826e7d754d046e09568e9a2de](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/de52c82d69f796e826e7d754d046e09568e9a2de), then run the exact-candidate Ubuntu 24.04 path and separately complete backup/restore, upgrade/rollback, bounded load/soak, signing/provenance, RC feedback and Go/No-Go. HA/multi-host and Kubernetes Production remain deferred outside this first scope.

# Post-Merge-Nachweis — Native systemd hardening (2026-11-25)

- PR [#337](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/337) merged as [0c26c3cdae9cbe51086de85b7cae71cbf63c85ff](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0c26c3cdae9cbe51086de85b7cae71cbf63c85ff); the tracker and status now point to the hardened code handoff [#336](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/336).
- Post-merge Main: Native test/package + real-etcd passed ([run 45541303215](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303215), jobs [138960205766](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303215/job/138960205766) and [138960206134](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303215/job/138960206134)); Kubernetes contracts ([45541303232](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303232)) and Source/Privacy ([45541303259](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303259)) passed.
- Main real-vm ([138961198396](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303215/job/138961198396)) and real-PITR ([138961198875](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541303215/job/138961198875)) were skipped because this was a normal push, not an authorized immutable-candidate qualification.
- The private-alpha publisher ([run 45541619379](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45541619379)) correctly created no release because the repository is public. The existing v0.2.0-dev.4-test.17 release remains mutable/unsigned.
- No production gate is closed by this documentation update; Ubuntu installation, exact-candidate restart/recovery, backup/restore, upgrade/rollback, bounded load/soak, signing/provenance, user feedback and maintainer Go/No-Go remain open. `productionReady=false` / `no-go` remain unchanged.

# Native single-host operations handoff — PR #336 (2026-11-25)

[PR #336](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/336) merged as [293d6c76923830ac64df8b67c6cafcdb02396739](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/293d6c76923830ac64df8b67c6cafcdb02396739).

- All five Native systemd units now require consistent kernel/privilege hardening (ProtectKernel*, ProtectClock, LockPersonality, RestrictSUIDSGID, RestrictRealtime, SystemCallArchitectures=native).
- Package-layout contract coverage was added; the pull-request Native test/package and real-etcd jobs passed ([run 45540442228](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45540442228), jobs [138957372510](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45540442228/job/138957372510) and [138957373145](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45540442228/job/138957373145)). Kubernetes contracts ([45540442256](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45540442256)) and Source/Privacy ([45540442304](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45540442304)) passed.
- Real-vm and real-PITR were skipped because this was a pull-request check, not an authorized immutable-candidate qualification run. productionReady=false and the decision remains no-go.
- This hardening does not close Ubuntu installation, exact-candidate Docker/etcd restart, backup/restore, upgrade/rollback, bounded load/soak, signing/provenance, user feedback or maintainer Go/No-Go gates. The existing v0.2.0-dev.4-test.17 artifact set remains mutable and unsigned.

Next handoff: build the next immutable candidate from Main commit 293d6c76923830ac64df8b67c6cafcdb02396739; the current connector cannot create the authorized tag or dispatch workflow_dispatch, so no live-vm claim is made.

# Native single-host release handoff — PR #334 (2026-11-25)

[PR #334](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/334) merged as [fd439384](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/fd439384a19b8aa0a170864675bc6f9e9ddead30). The experimental `-test.N` release workflow now carries the bounded Native SPDX 2.3 document and its SHA-256 sidecar in the manifest and checksum set, and the German runbook documents both assets. This remains experimental evidence plumbing: it does not close OS vulnerability completeness, signing/provenance, exact-candidate Ubuntu installation, Docker/etcd workload lifecycle, backup/restore, upgrade/rollback, load/soak, user feedback or maintainer Go/No-Go.

Main CI for the preceding candidate-bearing code commit [28d4b139](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/28d4b139514e46fbc787e64acf0552d17fc03b83) passed Native source/package and real-etcd, Kubernetes contracts and Source/Privacy checks; real-vm and real-PITR were skipped. The current mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to an older commit, unsigned and non-immutable; the production decision remains no-go.

The next action is to rebuild an immutable candidate from 28d4b139 and run the available Ubuntu 24.04 real-vm path, then complete same-candidate backup/restore, upgrade/rollback, bounded soak and signing/provenance gates. The current connector cannot dispatch workflow_dispatch or create tags; this external blocker is documented and not repeated. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #332 (2026-11-25)

[PR #332](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/332) merged as [28d4b139](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/28d4b139514e46fbc787e64acf0552d17fc03b83). CI now generates a bounded deterministic SPDX 2.3 document and SHA-256 sidecar for the exact Native package build, covering package metadata, declared Debian runtime dependencies and the Go module graph. This is supply-chain evidence plumbing, not a production-readiness claim: OS vulnerability completeness, signing/provenance, Ubuntu installation, Docker/etcd workload lifecycle on the exact candidate, backup/restore, upgrade/rollback, load/soak, user feedback and maintainer Go/No-Go remain open.

Post-merge Main evidence for [Native runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45537412649), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45537412758) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45537412880) passed. The Native real-etcd job passed; real-vm and real-PITR were skipped. The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) is still not an exact candidate for this commit, unsigned and non-immutable; the production decision remains no-go.

The next step is to build an immutable candidate from 28d4b139514e46fbc787e64acf0552d17fc03b83 and run the available Ubuntu 24.04 real-vm path, then complete same-candidate backup/restore, upgrade/rollback, bounded soak and signing/provenance gates. The current connector cannot dispatch workflow_dispatch or create tags; that is a documented external blocker and is not repeated here. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #330 (2026-11-25)

[PR #330](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/330) merged as [545cf797](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/545cf797b30958d1d60e8cf5177ee13c37566e00). Native Debian packaging now validates `SOURCE_DATE_EPOCH`, derives deterministic build metadata, disables VCS stamping, normalizes staging mtimes and passes the fixed epoch to `dpkg-deb`. CI builds the package twice from the same commit and compares SHA-256 digests, emitting `evidence/reproducible-build.json`.

The post-merge Main evidence is explicit: [Native workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813) ([test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813/job/138922880654), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813/job/138922881005) passed; [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813/job/138923825870) and [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813/job/138923826982) skipped), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071723) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071869) passed. Local release contract tests (139) plus shell/Python syntax, diff, YAML, tracker and scope checks passed; the local Go compiler is unavailable. No Single-Host production gate closed. The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains unsigned and non-immutable.

The next candidate must be rebuilt from `545cf797b30958d1d60e8cf5177ee13c37566e00` before Ubuntu installation, Docker/etcd lifecycle, backup/restore, upgrade/rollback, load/soak, signing and provenance evidence. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #326 (2026-11-25)

[PR #326](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/326) merged as [204f5de](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/204f5de445c275efab544ebe1e5c21f900ca1e68); the reviewed code commit was [5203d77](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5203d773732c539283dd50eaad377cabf74a0c7d). The local dashboard now bounds non-success responses to API codes, explains common state/auth/conflict/maintenance failures in German, clears stale mutation errors after success, exposes connection/error/update live regions, and uses Werftkern Native Runtime branding.

PR checks passed: [Native runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522406209), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522406209/job/138897304439), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522406150/job/138897304096) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522406198/job/138897303829). Post-merge Main checks passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522810685), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522810685/job/138898646219), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522810663/job/138898646069) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522810623/job/138898645365) passed. The Main real-vm and real-PITR jobs were skipped ([real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522810685/job/138899740715), [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45522810685/job/138899741045)); local Chromium could not start (`TargetClosedError`) and therefore is not live evidence.

No Single-Host production gate closed. The mutable `v0.2.0-dev.4-test.17` candidate remains unsigned and non-immutable; `productionReady` remains `false` and the decision remains no-go. Rebuild the exact candidate from [204f5de](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/204f5de445c275efab544ebe1e5c21f900ca1e68) before any Ubuntu installation, backup/restore, upgrade/rollback, bounded soak or signing claim.

# Native single-host release handoff — PR #324 (2026-11-25)

[PR #324](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/324) merged as [9671c64](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9671c64edbe67f02ca18a21244abdd0833c55c5b). Native Operations/Platform state writes and operation locks now create parent components without following symlinks; redirected parents fail closed before state creation. Regression coverage is in [tests/ops/test_common.py](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/9671c64edbe67f02ca18a21244abdd0833c55c5b/tests/ops/test_common.py). Local Python Operations tests passed (92 tests).

PR checks passed: [Native test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45513794953/job/138867917441), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45513794953/job/138867917478), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45513794797/job/138867916877) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45513794823/job/138867916474). Post-merge Main checks also passed: [Native test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45514341484/job/138869799701), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45514341484/job/138869799119), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45514341366/job/138869798624) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45514341376/job/138869798675). Real-vm and real-PITR were skipped; no Single-Host production gate closed.

The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. Build the next immutable candidate from [9671c64edbe67f02ca18a21244abdd0833c55c5b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9671c64edbe67f02ca18a21244abdd0833c55c5b) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #322 (2026-11-24)

[PR #322](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/322) merged as [80c091e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/80c091e03d1c7687c46a7ca4543f55b34d281bfe). The Native secret/mTLS boundary now validates the complete SecretRoot parent chain after directory creation; operator-provided symlinked parents fail closed, cleanup uses the same validated/default root, and [internal/engine/secrets_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/80c091e03d1c7687c46a7ca4543f55b34d281bfe/internal/engine/secrets_test.go) covers parent redirection.

PR checks passed: [Native test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45506603126/job/138843311356), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45506603126/job/138843311828), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45506603116/job/138843310531) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45506603184/job/138843310358). Post-merge Main checks also passed: [Native test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45507116192/job/138845062804), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45507116192/job/138845063194), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45507116073/job/138845062009) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45507115923/job/138845061874). Real-vm and real-PITR were skipped; no Single-Host production gate closed.

The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. Build the next immutable candidate from [80c091e03d1c7687c46a7ca4543f55b34d281bfe](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/80c091e03d1c7687c46a7ca4543f55b34d281bfe) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

# Latest code handoff — PR #308 (2026-11-24)

PR [#308](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/308) merged as [c0e7b30](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c0e7b30320f46562177b837f1a0afaf01bf7de17). Native volume backup now rejects missing, non-directory and symlinked archive parents before creating a separate backup key; the existing output-exists and race-safe safefile.CreateExclusive checks remain in place. Regression coverage is in internal/cli/volume_archive_test.go.

PR checks passed: [Native runtime/package and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45454133889) — compile/race/static/package checks and real-etcd **success**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45454133869) — **success**; [Source/Privacy/publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45454133920) — **success**. Real-vm and real-PITR were explicitly skipped. No Single-Host production gate closed.

The mutable, unsigned v0.2.0-dev.4-test.17 candidate remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296 and cannot evidence c0e7b30320f46562177b837f1a0afaf01bf7de17. productionReady=false and the decision remains no-go.

Next handoff: build an immutable candidate from c0e7b30320f46562177b837f1a0afaf01bf7de17, run the existing Ubuntu 24.04 path against that exact candidate, then complete backup/restore, upgrade/rollback, bounded load/soak, signing/provenance and Go/No-Go. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff — PR #305 (2026-11-24)

PR [#305](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/305) merged as [ea980c4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea980c46e04b7939251d9e787f8635b69d2d29d5). Native backup creation and schema migration now reject absolute key/output aliases, missing parents and symlinked parents before creating a new backup key or mutating source state. The final safefile.CreateExclusive call remains the race-safe write guard. Regression coverage is in internal/cli/backup_test.go, internal/cli/schema_test.go and internal/safefile/file_test.go.

PR checks passed: [Native runtime/package and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45443014723) — compile/race/static/package checks and real-etcd **success**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45443013024) — **success**; [Source/Privacy/publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45443013302) — **success**. Real-vm and real-PITR were explicitly skipped. No Single-Host production gate closed.

The mutable, unsigned v0.2.0-dev.4-test.17 candidate remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296; it cannot evidence [ea980c4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea980c46e04b7939251d9e787f8635b69d2d29d5). productionReady=false and the decision remains no-go.

Next handoff: build an immutable candidate from [ea980c4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea980c46e04b7939251d9e787f8635b69d2d29d5), run the existing Ubuntu 24.04 path against that exact candidate, then complete backup/restore, upgrade/rollback, bounded load/soak, signing/provenance and Go/No-Go. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Current main handoff — PR #297 (2026-11-24)

PR [#297](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/297) merged as [70c97f3](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/70c97f3d48bf785a697f01fdf35e0896b3ae68bf). Native failover now fails closed for unkeyed etcd `POST /v3/kv/txn` retries after a lost acknowledgement; only an explicit `Idempotency-Key` permits replay. Regression coverage is in `internal/failover/transport_test.go` (`TestEtcdTxnWithoutIdempotencyKeyIsNotReplayed`).

PR checks passed: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45397864977) — compile/race/static/package checks and real-etcd **success**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45397864834) — **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45397864852) — **success**. Real-vm and real-PITR were explicitly skipped. No Single-Host production gate closed.

The mutable, unsigned `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; it cannot evidence Main `70c97f3d48bf785a697f01fdf35e0896b3ae68bf`. `productionReady=false` and the decision remains `no-go`. Build the next immutable candidate from the current Main commit before any live qualification claim.

# Production qualification evidence review (2026-11-24, Run #1662)

GitHub Actions [Run #1662](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45372806861) was manually dispatched with `run_real_vm_e2e=true` from Main commit `7f1a81ae8eba7042c3c1440ba4151a5a84acd903`. The `actual-ubuntu-vm-evidence` artifact (workflow artifact `14909024562`) contains `ubuntu-vm-result.json` with `status=passed`, exit code 0, Ubuntu 24.04 amd64, Docker Engine 28.0.4, etcd 3.4.30 and package SHA-256 `05042f7c02465c012a34a230a00185b77f014f778de874ed10937e457deb3623`.

This is genuine single-host installation/runtime evidence for that unchanged commit; it does not certify HA or multi-node networking. Main now contains PR #292 recovery hardening and is at [18c0c3d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/18c0c3dd74d263ab155f8988d3a432a44887fdc6), so the run cannot close the current exact-candidate gate. The stale evidence is recorded for traceability only; `productionReady=false` and the decision remains `no-go`.

Next handoff: build an immutable candidate from [479f4be](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/479f4beaecb919b7b376300927282262a7213530), rerun the same Ubuntu path against that exact candidate, then complete backup/restore, upgrade/rollback, bounded load/soak, signing/provenance and Go/No-Go.

# Latest code handoff (2026-11-24, PR #292)

PR [#292](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/292) merged as [479f4be](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/479f4beaecb919b7b376300927282262a7213530). Native restore mapping now fails closed for every workload with an explicit source node selector unless a target-node mapping is provided, including workloads without volumes. This prevents a paused restore from retaining a stale source-node reference. Regression coverage is in `internal/recovery/mapping_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45379013283) — compile/race/static/package checks and real-etcd **success**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45379013752) — **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45379013761) — **success**. Native real-vm and real-PITR were explicitly skipped. No Single-Host production gate closed.

The mutable, unsigned `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296` and cannot evidence this Main commit. `productionReady=false` and the decision remains `no-go`. Fresh Ubuntu installation/reinstallation, Docker/etcd lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed SBOM/provenance, release-candidate feedback and maintainer approval remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [479f4be](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/479f4beaecb919b7b376300927282262a7213530) and dispatch `ci.yml` with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not claim skipped jobs or the private alpha workflow as live qualification evidence.

# Latest code handoff (2026-11-24, PR #289)

PR [#289](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/289) merged as [2d5b982](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2d5b9828f0cd696380259b93ac586ad2d14b31cb). Native release verification now bounds package hashing to 256 MiB before digest verification and rejects oversized regular files with stable `PACKAGE_TOO_LARGE` handling. The sparse-file regression test `TestVerifyRejectsOversizedPackageBeforeHashing` protects this fail-closed resource boundary.

Exact PR checks passed: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680883) with [real-etcd success](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680883), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680853) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680843). Native real-vm and real-PITR were explicitly skipped.

No Single-Host qualification gate closed. The mutable, unsigned `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Fresh Ubuntu installation/reinstallation, Docker/etcd lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed SBOM/provenance, release-candidate feedback and maintainer approval remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [2d5b9828f0cd696380259b93ac586ad2d14b31cb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2d5b9828f0cd696380259b93ac586ad2d14b31cb) and dispatch `ci.yml` with `run_real_vm_e2e=true` when workflow-dispatch access is available. Do not claim skipped jobs or the private alpha workflow as live qualification evidence.

# Latest code handoff (2026-11-24, PR #287)

PR [#287](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/287) merged as [d286279a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d286279a8e9a1728910204293380c6dcf3953f10). Native `werft release verify` now validates all required manifest, signature, public-key and package paths plus positional arguments before reading any file, returning stable `RELEASE_ARGUMENTS_INVALID` for incomplete input. The regression test `TestReleaseCommandRejectsIncompleteInputBeforeReadingFiles` covers the fail-closed path.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308382126) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308382080) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308382109) **success**. Post-merge Main checks also passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308989520), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308989479) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308989539).

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [d286279a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d286279a8e9a1728910204293380c6dcf3953f10) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-24, PR #285)

PR [#285](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/285) merged as [e564148b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e564148b89a883190aa116ea5848540ebd48c922). Native certificate dispatch now rejects unknown operations before reading the configured CA certificate. The regression test `TestCertificateUnknownOperationFailsBeforeCARead` proves malformed input returns `UNKNOWN_CERTIFICATE_OPERATION` even when the CA path is unavailable.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45292645090) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45292645074) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45292645094) **success**. Post-merge Main checks also passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45293062402), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45293062401) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45293062474).

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [e564148b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e564148b89a883190aa116ea5848540ebd48c922) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-23, PR #282)

PR [#282](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/282) merged as [8800325a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8800325ab64dd701a69d65a39f332e6153c9da0d). Native `volume`, `secret` and `gateway` dispatch now rejects unknown actions before loading admin configuration or attempting controller access. A regression table uses an unavailable configuration path and verifies stable fail-closed errors for all three command families.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45284152469) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45284152601) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45284152514) **success**. The documented second self-review was recorded on the PR; GitHub correctly disallows self-approval.

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [8800325a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8800325ab64dd701a69d65a39f332e6153c9da0d) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-23, PR #279)

PR [#279](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/279) merged as [bfc74495](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bfc74495a3248d98df9cfc770eac3a519811e2d0). Native node drain|uncordon|revoke NAME now validates the policy action before loading admin configuration or reading controller state. Malformed two-argument actions therefore fail closed without an unnecessary control-plane request. TestNodePolicyBody covers all supported bodies and the NODE_ACTION_UNKNOWN contract.

PR checks:
- Native runtime/package [45274712039](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45274712039) — **success**; compile, race/static checks, package smoke checks and reachable Go vulnerability check passed; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45274712036](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45274712036) — **success**.
- Source/Privacy audit [45274711955](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45274711955) — **success**.

No Single-Host qualification gate closed. The unchanged [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296, reports immutable=false and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [bfc74495](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bfc74495a3248d98df9cfc770eac3a519811e2d0) and use the existing ephemeral Ubuntu path with run_real_vm_e2e=true when workflow-dispatch access is available; do not start a seven-VM lab for this first release.
# Latest code handoff (2026-11-23, PR #277)

PR [#277](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/277) merged as [2c4cbd4e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2c4cbd4ec54e63b52e45dde557809dfa13d2b88e). Native gateway enrollment now reads controller state before creating the credential directory or writing mTLS files. A transient controller/API failure therefore leaves no incomplete directory that blocks a safe retry with the same gateway identity. The generated ingress example was extracted into a deterministic helper and regression-tested for stable CIDR de-duplication, scoped routes and gateway/client identity.

PR checks:
- Native runtime/package [45264880235](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45264880235) — **success**; compile, race/static checks, package smoke checks and reachable Go vulnerability check passed; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45264880291](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45264880291) — **success**.
- Source/Privacy audit [45264880241](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45264880241) — **success**.

The first PR attempt exposed a source-transfer error in the remote Go blob; the Native compile check failed, the exact blob was republished, and the corrected head passed all available PR workflows before merge. This is recorded as a corrected publication defect, not as a production qualification result. The connector exposed no post-merge Main workflow runs for [2c4cbd4e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2c4cbd4ec54e63b52e45dde557809dfa13d2b88e) at handoff time.

No Single-Host qualification gate closed. The unchanged [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [2c4cbd4e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2c4cbd4ec54e63b52e45dde557809dfa13d2b88e) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM lab for this first release.

# Latest code handoff (2026-11-23, PR #274)

PR [#274](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/274) merged as [960ddafc](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/960ddafc6ab99b883ebdb2c180be41e71d3a071f). Native volume archive CLI dispatch now rejects unknown actions before root, state, Docker or filesystem access; a regression test covers the fail-closed boundary. The initial blob transfer was truncated and caught by CI; the complete file was republished before merge.

PR checks:
- Native runtime/package [45253629415](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45253629415) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45253629612](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45253629612) — **success**.
- Source/Privacy audit [45253629987](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45253629987) — **success**.

Post-merge Main checks:
- Native runtime/package [45254149973](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254149973) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45254150050](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254150050) — **success**.
- Source/Privacy audit [45254149998](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254149998) — **success**.
- Alpha publication guard [45254244539](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254244539) — **success**; source-only publication was **skipped** because no new release was created.

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff (2026-11-23, PR #272)

PR [#272](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/272) merged as [d92c922f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d92c922fa8f1d46fc98e9dd5580124dacfdba001). Native `CreateBundle` now validates the join-bundle output destination before loading PKI material or registering the worker through `POST /v1/nodes`. Empty paths, existing destinations, final symlinks and symlinked parents are rejected; regression coverage verifies safe missing paths and each rejection case. This prevents a deterministic remote registration without a materialized local bundle.

PR checks:
- Native runtime/package [45244001391](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244001391) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45244001496](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244001496) — **success**.
- Source/Privacy audit [45244001445](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244001445) — **success**.

Post-merge Main checks:
- Native runtime/package [45244598160](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244598160) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45244598234](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244598234) — **success**.
- Source/Privacy audit [45244598089](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244598089) — **success**.

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff (2026-11-23, PR #270)

PR [#270](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/270) merged as [f7ab7e5a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f7ab7e5a0d3f10a6fa182222fb24c61c5dbb6b85). Native worker join-bundle input now uses no-follow safefile.OpenRead and bounded strict-JSON parsing from the opened descriptor. Final and parent symlink redirection, group-readable inputs and oversize bundles are rejected; regression coverage pins those cases and the exact 32 KiB boundary.

PR checks:
- Native runtime/package [45233988541](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45233988541) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45233988578](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45233988578) — **success**.
- Source/Privacy audit [45233988580](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45233988580) — **success**.

Post-merge Main checks:
- Native runtime/package [45234652978](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45234652978) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45234652991](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45234652991) — **success**.
- Source/Privacy audit [45234653067](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45234653067) — **success**.

This defensive change closes no Single-Host qualification gate. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296, reports immutable=false and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff (2026-11-23, PR #268)

PR [#268](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/268) merged as [f73662f4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f73662f4e957cf0489319d34445715d17c626cd4). Native `safefile.DirectoryLock` now validates absolute, clean and non-symlink parent directories before and after creation, opens lock files with no-follow/close-on-exec flags, and rejects non-regular files, non-0600 modes or unexpected owners. Regression coverage verifies a parent-symlink lock directory is rejected.

PR checks:
- Native runtime/package [45220888940](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45220888940) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45220888882](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45220888882) — **success**.
- Source/Privacy audit [45220889258](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45220889258) — **success**.

Post-merge Main checks:
- Native runtime/package [45221411990](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45221411990) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45221412038](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45221412038) — **success**.
- Source/Privacy audit [45221412406](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45221412406) — **success**.

No Single-Host qualification gate closed. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; immutable=false and unsigned assets mean it cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed artifacts/provenance and Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native Single-Host scope.
# Latest code handoff (2026-11-23, PR #266)

PR [#266](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/266) merged as [cdc929e8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cdc929e8651bef08ee4744edc234fa4c52f9ff35). Native `werft control` and agent local-lock paths now validate absolute, clean and non-symlink parent directories before and after creation, open lock files with no-follow/close-on-exec flags, and reject non-regular files, non-0600 modes or unexpected owners. Regression coverage verifies final and parent symlink rejection.

PR checks:
- Native runtime/package [45211017062](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45211017062) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45211016964](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45211016964) — **success**.
- Source/Privacy audit [45211016962](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45211016962) — **success**.

Post-merge Main checks:
- Native runtime/package [45212279490](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45212279490) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45212279129](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45212279129) — **success**.
- Source/Privacy audit [45212279244](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45212279244) — **success**.

No Single-Host qualification gate closed. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; immutable=false and unsigned assets mean it cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed artifacts/provenance and Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native Single-Host scope.
# Latest code handoff (2026-11-23, PR #264)

PR [#264](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/264) merged as [1b24e6cd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1b24e6cd7b0f38c13797f2ab161a609e2641ca48). The `werft doctor` path now reads the configured admin certificate through `safefile.OpenRead` with a regular-file and 64 KiB size bound before parsing. Final and parent symlink redirection is rejected consistently with other credential paths. Regression coverage verifies a valid certificate and both symlink forms.

PR checks:
- Native runtime/package [45198552808](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45198552808) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45198553068](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45198553068) — **success**.
- Source/Privacy audit [45198552768](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45198552768) — **success**.

Post-merge Main checks:
- Native runtime/package [45199052283](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45199052283) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45199052324](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45199052324) — **success**.
- Source/Privacy audit [45199052375](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45199052375) — **success**.

No Single-Host qualification gate closed. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; immutable=false and unsigned assets mean it cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [1b24e6cd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1b24e6cd7b0f38c13797f2ab161a609e2641ca48) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #262)

PR [#262](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/262) merged as [b99d5b8d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b99d5b8d25b839f94fc1ed1e3c82cc658c74f4fe). The packaged demo archive verification path now opens the archive through `safefile.OpenRead` before hashing, rejecting final and parent symlink redirection and non-regular inputs consistently with Docker image loading. Regression coverage verifies a valid archive and both symlink forms.

PR checks:
- Native runtime/package [45189154392](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189154392) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45189154412](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189154412) — **success**.
- Source/Privacy audit [45189154242](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189154242) — **success**.

Post-merge Main checks:
- Native runtime/package [45189685437](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189685437) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45189685472](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189685472) — **success**.
- Source/Privacy audit [45189685479](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189685479) — **success**.

No Single-Host qualification gate closed. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; immutable=false and unsigned assets mean it cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [b99d5b8d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b99d5b8d25b839f94fc1ed1e3c82cc658c74f4fe) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #260)

PR [#260](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/260) merged as [5cfd4726](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5cfd47267648840f57d947e2bc9f14443e2bf2b2). The read-only `werft assess DATEI.json` path now opens Kubernetes inventory files through `safefile.OpenRead`, rejecting final and parent symlink redirection before bounded assessment. Regression coverage verifies a valid inventory and both symlink forms. Input size limits, strict JSON, read-only behavior and the migration assessment contract are unchanged.

PR checks:
- [Native runtime/package 45179199727](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45179199727) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45179199695](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45179199695) — **success**.
- [Source/Privacy audit 45179199809](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45179199809) — **success**.

Post-merge Main checks:
- [Native runtime/package 45180128482](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45180128482) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45180128580](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45180128580) — **success**.
- [Source/Privacy audit 45180128505](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45180128505) — **success**.

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [5cfd4726](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5cfd47267648840f57d947e2bc9f14443e2bf2b2) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #257)

PR [#257](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/257) merged as [bafbf1e9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bafbf1e98d93490282117b36a26a89eb3f51581b). Native secret-directory reuse now opens `.manifest` through `safefile.OpenRead`, rejecting final and parent symlink redirection. Reuse additionally requires a regular 0400 manifest with the exact expected hash length and a bounded read. Regression coverage rejects a symlinked manifest. Allocation APIs, state schema, stdin input, Kubernetes manager behavior and production flags are unchanged.

PR checks:
- [Native runtime/package 45169953738](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45169953738) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45169953783](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45169953783) — **success**.
- [Source/Privacy audit 45169953690](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45169953690) — **success**.

Post-merge Main checks:
- [Native runtime/package 45170406716](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45170406716) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45170406949](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45170406949) — **success**.
- [Source/Privacy audit 45170407002](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45170407002) — **success**.

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [bafbf1e9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bafbf1e98d93490282117b36a26a89eb3f51581b) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #255)

PR [#255](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/255) merged as [e1586312](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e15863120152e08e280c65e8d00b00d27c06ea61). The Native `apply DATEI.json` path now opens manifest inputs through `safefile.OpenRead`, rejecting final and parent symlink traversal before a mutating manifest is parsed. Regression coverage verifies a valid file and both symlink forms. Stdin input (`-`), strict JSON, size limits, API contracts and state schema are unchanged.

Post-merge Main checks:
- [Native runtime/package 45160914694](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45160914694) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45160914910](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45160914910) — **success**.
- [Source/Privacy audit 45160914778](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45160914778) — **success**.

No Single-Host qualification gate closed. The existing `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [e1586312](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e15863120152e08e280c65e8d00b00d27c06ea61) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #253)

PR [#253](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/253) merged as [39965f40](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/39965f40c5103e64cfe563da4d4631df9032fb6a). Native volume restore archive inputs now use `safefile.OpenRead`, rejecting final and parent symlink traversal before archive bytes are consumed. A focused regression covers a valid archive and a parent-symlink path. Archive format, restore state and authorization policy are unchanged.

Post-merge Main checks:
- [Native runtime/package 45151283506](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45151283506) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45151283604](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45151283604) — **success**.
- [Source/Privacy audit 45151283665](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45151283665) — **success**.

No Single-Host qualification gate closed. The existing `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [39965f40](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/39965f40c5103e64cfe563da4d4631df9032fb6a) and use the existing ephemeral Ubuntu path when dispatch access is available.

## Latest code handoff (2026-11-23, PR #244)

PR [#244](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/244) merged as [6faf2fbe](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6faf2fbe819ae7a0775d27727986bc02be07228e). Native ingress gateway credentials now use the existing no-follow certificate/private-key readers, and edge TLS PEM loading uses bounded no-follow reads instead of path-based `tls.LoadX509KeyPair`. Regression coverage rejects final and parent symlinks for edge certificates and private keys. No certificate format, routing policy or qualification claim changed.

PR checks:
- [Native PR run 45120310439](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120310439) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes PR run 45120310428](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120310428) — **success**.
- [Source/Privacy PR run 45120310459](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120310459) — **success**.

Post-merge Main checks:
- [Native Main run 45120597182](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120597182) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes Main run 45120597181](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120597181) — **success**.
- [Source/Privacy Main run 45120597194](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120597194) — **success**.

Production remains **not ready**: the immutable/signed release candidate, fresh Ubuntu installation, backup/restore, upgrade/rollback, bounded load/soak and final Go/No-Go evidence are still open. The tagged dev.4-test.17 candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296` and cannot evidence this newer Main commit. Next handoff: build a new candidate from [6faf2fbe](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6faf2fbe819ae7a0775d27727986bc02be07228e), then run the existing ephemeral Ubuntu path when dispatch access is available.

## Latest code handoff (2026-11-23, PR #242)

PR [#242](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/242) merged as [485fcfd2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/485fcfd2b9f53abc857dfe19d66e8741981aa864). Native `certificate bundle/renew/install` now reads CA and leaf certificate inputs through `safefile.OpenRead`, rejecting final and parent symlinks and enforcing a 1 MiB input bound. Regression coverage rejects both symlink forms. The change does not alter certificate formats or qualification claims.

PR checks:
- [Native PR run 45115171200](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115171200) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes PR run 45115171140](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115171140) — **success**.
- [Source/Privacy PR run 45115171174](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115171174) — **success**.

Post-merge Main checks:
- [Native Main run 45115468629](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115468629) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes Main run 45115468670](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115468670) — **success**.
- [Source/Privacy Main run 45115468624](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115468624) — **success**.

Production remains **not ready**: the immutable/signed release candidate, fresh Ubuntu installation, backup/restore, upgrade/rollback, bounded load/soak and final Go/No-Go evidence are still open. The tagged dev.4-test.17 candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296` and must not be treated as evidence for this newer Main commit. Next handoff: build a new candidate from [485fcfd2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/485fcfd2b9f53abc857dfe19d66e8741981aa864), then run the existing ephemeral Ubuntu path when dispatch access is available.

## Latest code handoff (2026-11-23, PR #239)

PR [#239](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/239) merged as [43bcfb46](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/43bcfb468680d976b181a5ca8a745d55bd1d63ff). Native `backup inspect/restore --file` now opens privileged backup inputs through `safefile.OpenRead`, rejecting final and parent symlinks and enforcing the existing 3x `MaxPlaintext` limit after opening. Regression tests cover both symlink forms and regular-file reads. The first CI attempt exposed a self-introduced truncated-file error; it was corrected before the merged head.

PR and post-merge required checks:
- [Native PR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108527662) and [Native Main](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108824975) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes Main](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108825010) — **success**.
- [Source/Privacy Main](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108824979) — **success**.

No qualification gate was closed. The tagged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and remains `productionReady=false`/No-Go. The next candidate must be built from `43bcfb468680d976b181a5ca8a745d55bd1d63ff`. Live Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed provenance/immutability, user feedback and final Go/No-Go remain open. The connector still cannot dispatch `ci.yml`; this is a blocker, not a passed gate.

# Aktuelle Production-Entscheidung — 23.11.2026

## Latest code handoff (2026-11-23, PR #237)

PR [#237](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/237) merged as [6463c29d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6463c29de2a1bfcb6c9e7dbcfbfeae26585d427d). Native `werft release verify` liest Manifest-, Signatur- und Public-Key-Eingaben jetzt über `safefile.OpenRead`, weist finale und übergeordnete Symlinks ab und erzwingt das Größenlimit auch nach dem Öffnen. Regressionstests decken beide Symlinkformen und das Limit ab.

Exact Main checks for the merge commit:
- [Native runtime/package 45103114622](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103114622) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts/package 45103114692](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103114692) — **success**.
- [Source/Privacy audit 45103114649](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103114649) — **success**.

Private alpha publication jobs [45103144455](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103144455), [45103152906](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103152906) and [45103316680](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103316680) completed successfully but are not stable release or production evidence. No qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains **no-go**.

The next candidate must be package-built from `6463c29de2a1bfcb6c9e7dbcfbfeae26585d427d`. Live Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed provenance/immutability, user feedback and final Go/No-Go remain open. The current GitHub connector still cannot dispatch `ci.yml`; this is a blocker, not a passed gate.

## Previous handoff history
## Previous handoff history

## Latest code handoff (2026-11-23, PR #232)

PR [#232](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/232) merged as [29418520](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/29418520bc4198a2e8102fe7518ef8e1e23893fe). Native `Docker.Load` now opens local image archives through `safefile.OpenRead`, refusing final symlinks and symlinked parent paths before Docker ingestion; regression tests cover both paths.

Exact PR checks passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45091069067), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45091068980) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45091069003). Post-merge Main checks passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45091414068), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45091414150) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45091414089). Real-etcd passed; real-vm and real-PITR were skipped.

This is security-boundary hardening only. The tagged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, its release metadata reports `immutable=false` and unsigned assets, `productionReady=false`, and no qualification gate was closed. The next candidate must be built from `29418520bc4198a2e8102fe7518ef8e1e23893fe`; live installation, backup/restore, upgrade/rollback, bounded load/soak, signing/provenance and final Go/No-Go remain open.


Der offizielle erste Production-Scope ist jetzt **Native Single-Host Production**. Die Hauptversion soll produktiv nutzbar sein, aber nur innerhalb dieses ausdrücklich dokumentierten Umfangs. HA/Multi-Host, Kubernetes-Production und Site-Recovery sind zurückgestellt und keine Blocker für den ersten Native-Release.

Der aktuelle Status bleibt **No-Go**, bis der exakte Native-Kandidat die Single-Host-Gates, Signierung, Runbooks und Go/No-Go-Prüfung bestanden hat. Die alten Full-Masterplan-Einträge darunter sind historische Nachweise; sie gelten nicht mehr als Pflichtumfang für den ersten Release.

The scope decision is recorded in [PR #203](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/203), merged at
`f75845424286c1c8bed6c9ef17d2b172066e6309`. The current tagged candidate remains
older and must not be treated as evidence for this changed scope; GitHub release metadata reports immutable=false and its assets are unsigned.

The tracker contract is hardened by [PR #204](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/204), merged at
`83c06425600749418994d34a1f197d4ad64f6d50`; the follow-up documentation synchronization is
tracked in PR #205. The candidate remains an older, unsigned lab artifact and does not
qualify any Native Single-Host gate.

The next live candidate must be built from package-bearing Main code handoff `29418520bc4198a2e8102fe7518ef8e1e23893fe`; documentation-only Main commits may have newer SHAs, so evidence must bind the runner-reported `GITHUB_SHA` and package digest rather than a guessed predecessor. The current connector cannot dispatch `ci.yml`, so this remains a documented blocker rather than a passed gate.


## Previous code handoff (2026-11-23, PR #230)

PR [#230](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/230) merged as [397e0ff](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/397e0ff6de39404f631aab92c12ed9719108c617). Native release verification now opens the candidate package through `safefile.OpenRead`, which validates non-symlink parent components, refuses final symlinks and rejects non-regular files before hashing. Regression coverage protects both final-package and parent-symlink paths.

Exact PR checks passed: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45085446362), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45085446302) and [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45085446373). Real-etcd passed; real-VM and real-PITR were skipped. The first PR attempt failed only because of a self-introduced Go formatting mistake, which was corrected before these final checks. This is release-artifact path hardening only: `v0.2.0-dev.4-test.17` remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, release metadata reports `immutable=false` and unsigned assets, `productionReady=false`, and no qualification gate was closed. Build the next candidate from `397e0ff6de39404f631aab92c12ed9719108c617` before live evidence can cover this fix.

# Release status — 0.2.0-dev.4

**NOT_PRODUCTION_READY. Full masterplan incomplete. State schema 2.**

The [candidate production scope](PRODUCTION-SCOPE.md) records a proposed,
bounded first support matrix for the Native and Kubernetes paths. It is a
planning and drift-detection contract, not qualification evidence. All listed
live, security, supply-chain and operational gates remain open until evidence
for one unchanged release candidate is verified.

The active [German E2E production plan](PRODUCTION-E2E-PLAN-DE.md) and the
machine-readable [`production-tracker.json`](../release/production-tracker.json)
make the next blocked and independent steps explicit between runs. They are
tracking aids only; their status never closes a qualification gate.

The Kubernetes matrix now selects hcloud-csi 2.24.2 as a candidate RWO storage
path with a digest-bound chart and `Retain` StorageClass. Its six upstream OCI
index digests are pinned after each registry digest header matched the SHA-256 of
the received manifest body, and the checker can repeat that online comparison.
The hash-checked chart was rendered with the conservative values and exact image
multiset; the generated manifest is committed and hash-bound. The chart, Helm and
images have not been signature- or vulnerability-verified, executed or independently
reviewed; real Volume lifecycle, failure, backup and restore evidence remains absent.
The exact render now also has a fail-closed static privilege audit: RBAC contains no
wildcards or Secret access, and the only accepted privileged container/host-path set
is the CSI node driver boundary. The exact render now selects a separately hash-bound
node ServiceAccount with automatic API-token mounts disabled. Both workloads set
`RuntimeDefault` at pod level, covering their non-privileged containers; Kubernetes
privileged-container semantics leave the CSI node driver as an explicit exception.
The linux/amd64 manifest and config blobs behind all six locked image indexes were
also hash-checked. Their image configs select root explicitly (`User: 0`) or implicitly
(empty `User`), while the upstream chart exposes no per-container security-context
values. Pod-level `runAsNonRoot` is therefore explicitly unsafe for this candidate,
not a completed control. An exact-input, fail-closed post-render step now makes every
root identity explicit. The seven non-privileged container instances disable privilege
escalation, drop every Linux capability and bind `RuntimeDefault` at container level;
the privileged node driver retains only its reviewed explicit root/privileged context.
Hardening remains blocked pending qualified non-root identities and disposable-cluster
runtime evidence. Every rendered CSI container has a hash-bound CPU/memory request and
limit; these conservative starting budgets have not been measured under load or soak
and are not production capacity claims.
These audits are not runtime security or live CSI compatibility evidence.

The authoring-environment observations below are historical, including the
compiler version and whether CI had run at that time. For subsequently verified
GitHub CI and public-source preparation, see
[the dated publication review](validation/PUBLICATION-REVIEW-2026-10-12.md).
That review does not qualify the production features listed here.
The later [production qualification review](validation/PRODUCTION-READINESS-2026-10-12.md)
records a successful exact-commit single-host Ubuntu test. Multi-host, Kubernetes,
database recovery and signed production acceptance remain unqualified.

## Current tagged lab candidate

The latest tagged experimental candidate is [`v0.2.0-dev.4-test.17`](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17), built from source commit `28efa7518e171a618d4dcf9ff3aba58cddaf3296`. GitHub release metadata reports immutable=false and its assets are unsigned. Its Native, Kubernetes-package and source-audit workflows passed; the Native real-etcd job passed, while VM/PITR jobs were skipped. The release includes the auto-discovery known-hosts replay guard, is unsigned and remains a lab artifact only: it does not qualify installation, HA, recovery, Kubernetes lifecycle, supply-chain or production readiness. The machine-readable tracker records the exact asset digests and open gates.

Main contains [PR #122](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/122), merged at `c95511a5f1e1c8ca6aa909b3e69bb21558b00634`, [PR #140](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/140), [PR #143](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/143), [PR #148](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/148), [PR #152](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/152), [PR #154](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/154), [PR #156](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/156) and [PR #158](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/158). The code-bearing handoff commit remains `2ab2ebe5433b938925b4aebd57c84a7939d92a43`; the latest tracker-synchronized Main handoff is `9403d55e2deae30f4c99e889a56cfffbafb0390b`, with this status/roadmap/tracker synchronization following PR #158. Native auto-discovery binds both the explicit `--hosts-file` path and its exact bytes in the private resume journal; changed content is rejected with `AUTO_DISCOVERY_HOSTS_FILE_CONTENT_CHANGED`, and legacy journals without the byte binding fail closed. PR #140 adds fail-closed TCP port-range validation for Native control-plane endpoints. PR #143 makes the Native package `postinst` execute `/usr/bin/werft --help` and `/usr/bin/werft-ops --help` before declaring the package configured, with a release regression test protecting both checks. PR #148 adds a release-contract regression test that covers every service stop/disable action and prevents uninstall scripts from deleting persisted state, identities or workloads. PR #152 adds a release-contract regression test for both Kubernetes recovery/repair systemd templates, preserving their explicit root, token/assets and sandbox boundaries. PR #154 adds hermetic Kubernetes-manager wrapper tests for staged package-root execution and exit-78 fail-closed behavior when Python modules are missing. PR #156 requires the Kubernetes wrapper entrypoint to exist before selecting an installed, staged or source-tree module path and regression-tests incomplete package trees. PR #158 requires the Native `werft-ops` wrapper to find both `werftops/__init__.py` and `werftops/__main__.py` before selecting a module path and regression-tests incomplete package trees. Post-merge Native, Kubernetes-package, source-audit and Private-Alpha workflows passed; real-vm/real-pitr remain skipped. Test17 remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; GitHub release metadata reports immutable=false and its assets are unsigned and does not contain PR #140, PR #143, PR #148, PR #152, PR #154, PR #156 or PR #158; a new candidate is required before live testing the updated package. The production decision remains no-go.

## Latest code handoff (2026-11-21)

PR #160 is merged at [a04b0b4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a04b0b4c9db7f4f0aa5e408446b45cb5fe25dd1a). The Kubernetes-manager `werft-kube plan` command now rejects valid non-object JSON before format dispatch and returns the stable `KUBE_PLAN_OBJECT_REQUIRED` block instead of an uncaught traceback; the regression test covers the JSON response and stderr. This is a CLI error-handling guard only. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296` and does not contain PR #160. Post-merge source, contract, Real-etcd and publication-audit checks passed; `real-vm` and `real-pitr` remain skipped. Production remains no-go.


## Implemented in this increment

Owned sequential worker rollout, separately authorized node maintenance reads and drain,
signed remote staging, conservative uncertain-install recovery, local Docker-smoke command,
restarted observation windows, identity-bound final unlock and a narrowly supported
dev.3-agent/dev.4-controller compatibility edge. Stale probe observations no longer
count as ready in scheduling or discovery. Paused applications require zero live executions.

Both previous and new agent executables were actually built and started using a real
persistent local journal, real TLS and OS processes. The Docker endpoint and etcd store
were fixtures. This is stronger than changing a version string, but NOT real container,
Ubuntu, SSH, hardware, quorum or production upgrade evidence.

The new `werft-ops native-bootstrap` coordinator now covers the intended
three-controller/worker bootstrap flow in code: it resolves an explicit
inventory against a trusted hosts file, performs fail-closed SSH/Ubuntu/systemd/
cgroup-v2 preflight on every target, generates one bound HA kit set, installs
the unchanged package through the existing SSH bootstrap primitive, and resumes
from a private journal without overwriting foreign or incomplete state. The
coordinator has fixture tests only; no real six-host run was executed in this
authoring environment, so this does not close any live qualification gate.

All controllers must already be dev.4 before a dev.3 worker wave starts. General mixed
versions, old controllers accepting new agents, automated controller waves and the
historical dev.2→dev.3 edge are not supported by this compatibility test. Active pinned
or local-volume workloads require separately planned offline maintenance, not forced drain.

## Inherited integrations and boundaries

Native three-host PostgreSQL17/Patroni4 with mandatory watchdog and independent etcd DCS;
pgBackRest/POSIX encrypted backup and PITR adapter; offline CA leaf renewal and combined-PEM
live reload; physical encrypted local-volume archives; own Go TLS ingress; HA/mesh/DNS/
Hetzner tooling. These are not independently qualified multi-host production services.
Database HA runs on dedicated native hosts, not in the ordinary Docker scheduler.
File restore, actual WAL replay and business validation remain separate gates.

## Still missing or unqualified

Replicated generic storage/CSI; qualified physical fencing; complete site-wide DR;
integrated database service lifecycle; production NetworkPolicy and HA ingress endpoint;
full CA rotation/online issuer; automated controller upgrade orchestration; direct
containerd; IONOS/ClusterPilot connector and broader roadmap features. No model size
limit is a measured scalability claim. No SLA/RPO/RTO commitment.

Real Ubuntu/systemd/Docker/SSH/cloud/WireGuard/CoreDNS/PostgreSQL/Patroni/watchdog tests,
three-host failures, actual signed package upgrades, soak/load and independent security
assessment have not passed here. Opt-in etcd/PITR attempts fail explicitly if dependencies
are absent. All production qualification gates remain BLOCKED.

Local compiler: Go1.23.2 on Debian13. Prepared CI: Go1.27.1, not executed here. A separately
supplied `.deb` is unsigned, unqualified and for fresh disposable lab VMs only. Actual
counts and evidence scopes: `validation/TEST-REPORT.md`.



## Latest code handoff (2026-11-21, PR #162)

PR #162 merged at [2ad8daeb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2ad8daebed99f8ea2b6735f9f626e500666cd694). The Kubernetes wrapper now requires both `werftops/__init__.py` and `werftops/kube_main.py` before selecting installed, staged or source modules; a missing package marker fails closed with exit 78 and is covered by a regression test. This is a packaging/error-boundary fix for the Kubernetes manager only. Post-merge test, contracts, real-etcd, publication-audit and private-alpha checks passed; real-vm and real-pitr remain skipped because no authorized disposable lab is configured. The immutable test17 candidate is unchanged, and `productionReady=false` remains the honest status.
## Latest code handoff (2026-11-21, PR #164)

PR [#164](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/164) merged at [552a9aeb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/552a9aeb46097d703300475ff21c87ecbffa282c). The Kubernetes conformance evidence parser now validates archived `serverversion.json` and `gitVersion` before comparison, returning stable blocked reasons for malformed evidence. Post-merge automated checks passed; real-VM/PITR remain skipped because no authorized disposable lab is configured. Test17 is unchanged and `productionReady=false` remains the honest status.

## Latest code handoff (2026-11-21, PR #166)

[PR #166](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/166) merged as [e88b667](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e88b6679829be356710cc88a35e090093054ec8b). Kubernetes supply-chain evidence verification now validates top-level and nested SBOM, vulnerability-scan and provenance document shapes before access, returning stable blocked reasons for malformed evidence. Regression coverage and post-merge automated checks are green.

This is a code-quality handoff only. No live qualification gate was closed: authorized disposable Ubuntu/k0s execution, installation/upgrade/rollback, backup/restore, HA/partition, load/soak and independent-review evidence remain open. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` remains the honest status.

## Latest code handoff (2026-11-21, PR #168)

[PR #168](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/168) merged as [7b1408a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7b1408a38f830405af52da47143cffa6058068c9). The Kubernetes evidence verifier now validates the trust-policy `keys` inventory before iteration and returns stable `TRUST_KEYS_REQUIRED` for null, empty or non-list inventories. Regression coverage and post-merge automated checks are green.

This is a code-quality handoff only. No live qualification gate was closed: authorized disposable Ubuntu/k0s execution, installation/upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent-review evidence remain open. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` remains the honest status.

## Latest code handoff (2026-11-21, PR #170)

[PR #170](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/170) merged as [289c0f2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/289c0f2c37e4ce011e2c1c4827a2646915c3b340). The Kubernetes evidence verifier now requires every signed environment identity to be a non-empty string and returns stable `EVIDENCE_IDENTITIES_INVALID` for malformed entries. Regression coverage and post-merge automated checks are green.

This is a code-quality handoff only. No live qualification gate was closed: authorized disposable Ubuntu/k0s execution, installation/upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent-review evidence remain open. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` remains the honest status.


## Latest code handoff — PR #172 (2026-11-21)

[PR #172](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/172) merged at [77bdc1d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/77bdc1d1af128f5c98fefec3f6720d74df01b3d7). The Kubernetes evidence verifier now rejects trust-policy key roles and organization metadata unless they are non-empty strings, preserving stable `TRUST_KEY_INVALID` handling. Regression tests cover both malformed trust-key paths. Exact post-merge Kubernetes, Native, Source/Privacy and private-alpha audits passed:
[Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959520639),
[Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959520655),
[Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959520708),
[Private Alpha](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959717872).

This does not qualify production. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains no-go. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #174 (2026-11-22)

[PR #174](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/174) merged at [0245997](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0245997861b9eb663f261cf0d7bcc5623c4627e1). The Kubernetes supply-chain evidence verifier now rejects CycloneDX SBOM component entries unless each is a JSON object, preserving stable `SBOM_COMPONENT_INVALID` handling. A regression test covers `components: [null]`. Exact post-merge audits passed:
[Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964222806),
[Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964222823),
[Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964222792),
[Private Alpha](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964385448).

This does not qualify production. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains no-go. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #176 (2026-11-22)

[PR #176](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/176) merged at [33d8780](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/33d87805b952fcfff1b98ff43e18a60cb041db32). The Kubernetes Trivy-v2 evidence verifier now rejects empty or whitespace-only result targets, preserving stable `VULNERABILITY_RESULT_INVALID` handling. Nullable `Vulnerabilities` fields remain supported; a regression test covers the malformed target. Exact post-merge audits passed:
[Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969159822),
[Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969159864),
[Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969159804),
[Private Alpha](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969356902).

This does not qualify production. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains no-go. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #179 (2026-11-22)

[PR #179](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/179) merged at [6b44496](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6b44496ed69a0feb25e11e2ba0ea358802dc8945). The Kubernetes Trivy-v2 evidence verifier now rejects boolean, numeric and other scalar `Vulnerabilities` inventories while preserving missing/`null` inventories as empty, with stable `VULNERABILITY_RESULT_INVALID` handling and a regression test. Exact PR checks passed: [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44973221312), [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44973221342), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44973221313); real-VM and real-PITR remained skipped.

This does not qualify production. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains no-go. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.



## Latest code handoff — PR #181 (2026-11-22)

PR [#181](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/181) merged at [f38d33c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f38d33c77394d321ec8229033dda5e48299d16cf). The Kubernetes CycloneDX evidence parser now requires every component object to carry a non-empty string `name`; malformed entries are rejected fail-closed with `SBOM_COMPONENT_INVALID`, and a regression test covers an empty component object.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44982393959), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44982393878) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44982393890). Real-VM and real-PITR remain skipped. This is not SBOM validity, vulnerability clearance or production qualification.

The immutable `v0.2.0-dev.4-test.17` candidate is unchanged at `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #183 (2026-11-22)

PR [#183](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/183) merged at [8c0bc4a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8c0bc4aa21575891eb782ad6943bfe42c24cb4d6). The Kubernetes Trivy-v2 evidence parser now requires each LOW/MEDIUM finding to carry a non-empty string `VulnerabilityID`; malformed findings are rejected fail-closed with `VULNERABILITY_FINDING_INVALID`, and a regression test covers a nameless LOW finding.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44986729213), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44986729235) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44986729267). Real-VM and real-PITR remain skipped. This is not vulnerability clearance or production qualification.

The immutable `v0.2.0-dev.4-test.17` candidate is unchanged at `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #185 (2026-11-22)

PR [#185](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/185) merged at [3cfe2e9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3cfe2e9f25b68cce70a8e9684d8dd4dd957c8fa8). The Kubernetes release-candidate evidence parser now requires `sourceRepository` to be a canonical public GitHub repository URL, with an optional `.git` suffix; malformed identities are rejected fail-closed with `SOURCE_REPOSITORY_INVALID`, and a regression test covers a truncated URL.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44991036663), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44991036674) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44991036662). Real-VM and real-PITR remain skipped. This is not provenance validity or production qualification.

The immutable `v0.2.0-dev.4-test.17` candidate is unchanged at `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #187 (2026-11-22)

PR [#187](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/187) merged at [1954916](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/19549167b5a18c1e741d1603aaa990a67e5bbb11). The Kubernetes SLSA-provenance parser now rejects each `resolvedDependencies` entry unless it has a non-empty URI, a non-empty digest object and non-empty string digest values, returning stable `PROVENANCE_DEPENDENCIES_INVALID` handling. Regression coverage protects the malformed-material case.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44995447185), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44995447134) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44995447123). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is evidence-shape hardening only; it does not close a live qualification gate. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #189 (2026-11-22)

PR [#189](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/189) merged at [93b0cb3](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/93b0cb3672cd6889114e2e6f7b5e358057979fdf). The Kubernetes evidence verifier now rejects whitespace-only `builderId` values with stable `BUILD_IDENTITY_REQUIRED` handling, with regression coverage for the malformed identity.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45000512976), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45000512956) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45000512896). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is evidence-shape hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #191 (2026-11-22)

PR [#191](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/191) merged at [94b5110](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/94b51103edeaf16e1e381e5acac4232bf2ac58cc). The Kubernetes evidence verifier now rejects empty or whitespace-only digest keys in `resolvedDependencies` entries with stable `PROVENANCE_DEPENDENCIES_INVALID` handling, with regression coverage for malformed digest-key data.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45004517185), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45004517149) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45004517249). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is evidence-shape hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #193 (2026-11-22)

PR [#193](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/193) merged at [e660826](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e66082608f67f4f51d996f86afc1ce94652b455d). The Kubernetes evidence verifier now rejects candidate `builderId` values with leading or trailing whitespace using stable `BUILD_IDENTITY_REQUIRED` handling, with regression coverage for a non-canonical identity.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45009520825), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45009520832) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45009520854). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is evidence-identity hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #195 (2026-11-22)

PR [#195](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/195) merged at [c587354](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c58735426626ee71dc9755fc3a38a6c7edb6c740). The Kubernetes evidence verifier now requires trust-policy `organization` identifiers to be non-empty and canonically free of leading or trailing whitespace; malformed identities fail closed with stable `TRUST_KEY_INVALID` handling, with regression coverage.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45014532273), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45014532243) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45014532236). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is trust-identity hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Latest code handoff — PR #197 (2026-11-22)

PR [#197](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/197) merged at [71f1dfd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/71f1dfddc2be51ad6a1c54371cac4339c9910167). The production-tracker validator now requires non-empty string lists for `nextAction.blockers`, `nextAction.successCriteria` and every workstream's `requiredGateFamilies`; the previous empty-list `all([])` acceptance is closed with regression tests.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45019865245), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45019865193) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45019865239). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is release-tracker validation hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #199 (2026-11-22)

PR [#199](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/199) merged at [f532b26](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f532b264a9f8bcc20ce26bfe2da6e4ab4debcc9d). The production-tracker validator now rejects empty or whitespace-only decision evidence lists, rollback contracts, next-action evidence strings and gate-family strings. Blocked workstreams reject scalar, object or blank-entry blocker fields with stable `TRACKER_BLOCKERS_INVALID` handling; regression tests cover malformed shapes.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45025092826), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45025092830) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45025092833). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is release-tracker validation hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #201 (2026-11-22)

PR [#201](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/201) merged at [a768d0e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a768d0e304bc7c28ca8f3da7732a179e504001e6). The production-tracker validator now requires non-empty `nextAction.summary` and `nextAction.nextStep` strings, with regression coverage for missing actionable text. This closes a fail-open shape where a blocked release handoff could omit the operator-facing next step.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45029736383), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45029736359) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45029736350). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is release-tracker validation hardening only; no qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. Live Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Latest code handoff — PR #209 (2026-11-22)

PR [#209](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/209) merged at [fe052af](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/fe052af52ab80509f325b9ebee8338649f49ecdd). The Native API now evaluates mTLS certificate validity through its injected UTC clock, with a regression test for certificates outside that validity window. This is a code-quality/security-boundary handoff only; no qualification gate was closed.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45042904516), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45042904485) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45042904486). Real-VM and real-PITR remain skipped because the authorized disposable runner dispatch is not available through the current connector. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`.


## Latest code handoff — PR #211 (2026-11-22)

PR [#211](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/211) merged as [0a785a8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0a785a85435c6796a34cadd24d66e7c1256f553c). The ingress Gateway now evaluates edge TLS leaf validity through its injected clock, matching the existing snapshot-freshness boundary; `TestServeUsesInjectedClockForCertificateValidity` covers an out-of-window certificate.

Exact PR checks passed: [Native test and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45046437255), [contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45046437247) and [publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45046437285). Real-VM and real-PITR were skipped; no live qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. The next candidate must be package-built from `0a785a85435c6796a34cadd24d66e7c1256f553c`.


## Latest code handoff — PR #213 (2026-11-22)

PR [#213](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/213) merged as [ea83bb6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea83bb618edd82586a269930f388a66e04ade566). The Native agent now restores the allocation ID when an engine returns a zero report on failure; this keeps failure reports valid for the heartbeat contract and preserves node liveness. Regression coverage verifies the failed report identity.

Exact PR checks passed: [Native test and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45051874344), [contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45051874104) and [publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45051874099). Real-VM and real-PITR were skipped; no live qualification gate was closed. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and the decision remains `no-go`. The next candidate must be package-built from `ea83bb618edd82586a269930f388a66e04ade566`.

## Latest code handoff — PR #246 (2026-11-23)

PR [#246](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/246) merged as [7154c11](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7154c11c58ec2b77c839b0ec1dd8745c630756e2). The privileged Native `node bundle` path now reads the authority certificate and issuing private key through bounded, no-follow file handling. Private keys require a regular file with mode 0600; final and parent symlinks, oversized inputs and permissive key modes are rejected. Regression coverage is in `internal/setup/setup_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45126994589), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45126994424) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45126994355). Post-merge Main checks also passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45127397668), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45127397549) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45127397616). Real-VM and real-PITR remained skipped; no live qualification gate was closed.

The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new candidate must be built from [7154c11c58ec2b77c839b0ec1dd8745c630756e2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7154c11c58ec2b77c839b0ec1dd8745c630756e2) before these Native changes can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. The decision remains `no-go`.


## Latest code handoff — PR #248 (2026-11-23)

PR [#248](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/248) merged as [5c564ac](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5c564acb4972041bc3a9e3733404cc356594b4e7). Native vault key creation and logical/schema/volume backup outputs now use `safefile.CreateExclusive`: parent-chain validation, exclusive no-follow creation, regular-file verification and exact permissions prevent final or parent symlink redirection. Regression tests cover valid creation, existing destinations, final symlinks and parent symlinks.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45134771753), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45134771842) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45134771745). Post-merge Main checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45135169259), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45135169243) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45135169232). Real-VM and real-PITR remain skipped; no live qualification gate was closed.

The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new candidate must be built from [5c564acb4972041bc3a9e3733404cc356594b4e7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5c564acb4972041bc3a9e3733404cc356594b4e7) before this hardening can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. The decision remains `no-go`.


## Latest code handoff — PR #251 (2026-11-23)

PR [#251](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/251) merged as [e0bc69a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e0bc69abf0793b7fbae20301f09be97fc706ace6). Existing Native vault key reads now use `safefile.OpenRead`, so final and parent symlink traversal fails closed while the 32-byte/private-mode contract remains enforced. A regression test creates a valid key behind a symlinked parent and verifies rejection.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142398350), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142398485) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142398600). Post-merge Main checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142835351), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142834906) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142834912). Real-VM and real-PITR remain skipped; no live qualification gate was closed.

The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new candidate must be built from [e0bc69a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e0bc69abf0793b7fbae20301f09be97fc706ace6) before this Native hardening can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. The decision remains `no-go`.

## Code handoff — PR #299 (2026-11-24)

[PR #299](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/299) merged as [b6ad0aa](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b6ad0aa1baf034407b15be7b194eed476b5a2195). The Native backup CLI now validates the destination before loading or creating the separate backup key. Invalid, colliding, or already-existing destinations therefore fail closed without leaving orphaned key material; regression coverage is in `internal/cli/backup_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45408696336), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45408696528) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45408696330). Real-VM and real-PITR were skipped; no live single-host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new immutable candidate must be built from [b6ad0aa](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b6ad0aa1baf034407b15be7b194eed476b5a2195) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. The decision remains `no-go`.


## Latest code handoff — PR #301 (2026-11-24)

[PR #301](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/301) merged as [88daa16](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88daa16106e73724a6c7b5ad51436aa123b932c). The Native `volume backup` path now rejects an existing or symlinked archive destination before loading or creating the separate encryption key. The exclusive `safefile.CreateExclusive` call remains the race-safe final guard, and regression coverage is in `internal/cli/volume_archive_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45419523693), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45419490186) and [publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45419523403). Real-VM and real-PITR were skipped by the workflow; no Single-Host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new immutable candidate must be built from [88daa16106e73724a6c7b5ad51436aa123b932c6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88daa16106e73724a6c7b5ad51436aa123b932c6) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. The decision remains `no-go`.


## Latest code handoff — PR #303 (2026-11-24)

[PR #303](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/303) merged as [76f6656](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/76f6656ce4c21c67f203f50ad467417fa65835a1). The Native `schema migrate` path now rejects an existing or symlinked backup destination and normalized key/output collisions before local state access, key creation or schema migration. The final `safefile.CreateExclusive` guard remains in place, with regression coverage in `internal/cli/schema_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45430965312), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45430965426) and [publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45430965344). Real-VM and real-PITR were skipped by the workflow; no Single-Host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new immutable candidate must be built from [76f6656ce4c21c67f203f50ad467417fa65835a1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/76f6656ce4c21c67f203f50ad467417fa65835a1) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. The decision remains `no-go`.


## Latest code handoff — PR #310 (2026-11-24)

[PR #310](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/310) merged as [6892578](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/689257882c58acb511d9e4be106e20ea88f18fe8). The privileged secret CLI now rejects extra arguments: `secret list` requires no operands, while `secret put` rejects positional leftovers before reading the private input or loading cluster configuration. Regression coverage is in [internal/cli/cli_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/689257882c58acb511d9e4be106e20ea88f18fe8/internal/cli/cli_test.go).

Exact PR checks passed: [Native test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138695864774), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138695864389), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464555873/job/138695855480) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556095/job/138695854545). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138697069149) and [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138697277903) were skipped; no live Single-Host production gate closed.

The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. A new immutable candidate must be built from `689257882c58acb511d9e4be106e20ea88f18fe8` before this hardening can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. `productionReady=false`; the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.


## Latest code handoff — PR #313 (2026-11-24)

[PR #313](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/313) merged as [02307049](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/02307049c72fc07b0d96926a81a7ce54a6963559). The privileged Native `backup` command now rejects positional leftovers immediately after flag parsing, before loading the separate encryption key, reading cluster state or mutating output. Regression coverage is in [internal/cli/backup_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/02307049c72fc07b0d96926a81a7ce54a6963559/internal/cli/backup_test.go). The first PR run exposed a missing `context` import in that new test; corrected commit `f581975edebb233db418cea7be183b149ccf7c99` passed on rerun.

Exact corrected PR checks passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475224114/job/138733544212), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475224114/job/138733543730), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475224098/job/138733542950) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475224313/job/138733544148). Post-merge Main checks also passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475656056/job/138735077398), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475656056/job/138735076795), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475655945/job/138735076776) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475656131/job/138735076728). The private-alpha workflow was successful, but it is not a production qualification gate.

[Real-VM](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475656056/job/138736198297) and [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45475656056/job/138736198518) were skipped; no Single-Host production gate closed. The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. A new immutable candidate must be built from `02307049c72fc07b0d96926a81a7ce54a6963559`; `productionReady=false` and the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.


## Native CLI release handoff — PR #315 (2026-11-24)

[PR #315](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/315) merged as [22aacc9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/22aacc9082832c5debdfd6d4753af5e627a7f8c8). The privileged Native `control` and `agent` daemon entry points now reject unexpected positional arguments immediately after flag parsing, before configuration, lock, mTLS, etcd or Docker access. Regression coverage is in [internal/cli/cli_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/22aacc9082832c5debdfd6d4753af5e627a7f8c8/internal/cli/cli_test.go).

PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485407944/job/138769338557), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485408137/job/138769338289) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485407967/job/138769338136). Post-merge Main checks also passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485924593/job/138771150701), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485924592/job/138771153651) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485924586/job/138771150000). Real-vm and real-PITR were skipped; no Single-Host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. Build the next immutable candidate from `22aacc9082832c5debdfd6d4753af5e627a7f8c8`; `productionReady=false` and the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Native CLI argument hardening — PR #318 (2026-11-24)

[PR #318](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/318) merged as [dd94bb4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/dd94bb41f4264b0b463d522d282050c646b52e5c). Native `wait`, `dashboard`, `status`, `tunnel`, `demo` and `node bundle` now reject unexpected positional arguments immediately after flag parsing, before configuration, metadata, network or workload access. Negative regression coverage is in [internal/cli/cli_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/dd94bb41f4264b0b463d522d282050c646b52e5c/internal/cli/cli_test.go).

PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495534346/job/138804884945), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495534341/job/138804884632) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495534555/job/138804889721). Post-merge Main checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495995923/job/138806524918), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495995874/job/138806524314) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495995860/job/138806524987). Real-vm and real-PITR remained skipped; no Single-Host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. Build the next immutable candidate from `dd94bb41f4264b0b463d522d282050c646b52e5c`; `productionReady=false` and the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Latest code handoff — PR #358 (2026-11-25)

[PR #358](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/358) merged as [3c485fb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3c485fb92ee4a5c8dc017aec555e5adcb873d8e7). Idempotency receipts now expire before generic replay checks, and the Secret API applies the same expiry before its direct replay lookup. Keys older than the bounded 24-hour window can therefore be reused instead of remaining permanently occupied. Regression coverage is in `internal/model/model_test.go`.

PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45609603951), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45609604084) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45609603974). Real-vm and real-PITR were skipped; no Single-Host production gate closed. The published `v0.2.0-dev.4-test.17` candidate remains unsigned/non-immutable and bound to an earlier source commit. `productionReady=false`; the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Latest QA handoff — PR #360 (2026-11-25)

[PR #360](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/360) merged as [6d766d4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6d766d44b6c8366e89d812b50ad9006b28797008). Added a control/API regression test proving that a Secret idempotency key can be reused for the next expected version after its receipt exceeds the bounded 24-hour replay window. PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45617899164), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45617899253) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45617899229). Real-vm and real-PITR were skipped; no Single-Host production gate closed. The published `v0.2.0-dev.4-test.17` candidate remains unsigned/non-immutable and bound to an earlier source commit. `productionReady=false`; the decision remains `no-go`.

## Latest code handoff — PR #403 (2026-11-26)

PR [#403](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/403) merged as [96dff4f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/96dff4f49427c3baa2e131272c6455dbda3651e4). The Native etcd client now bounds response reads to the state response budget plus one byte, rejects trailing JSON and case-fold duplicate members with `internal/strictjson`, and decodes only after validation. `internal/store/store_test.go` covers both ambiguous response forms.

Exact checks for the PR head passed: [Native runtime/source/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45843642774), [Kubernetes contracts/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45843642926) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45843642920). The Native run's `test` and `real-etcd` jobs succeeded; `real-vm` and `real-PITR` were skipped. These are code-hardening checks only: no Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with non-immutable metadata and unsigned assets. A new candidate must be built from [96dff4f49427c3baa2e131272c6455dbda3651e4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/96dff4f49427c3baa2e131272c6455dbda3651e4) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Latest operations handoff — PR #405 (2026-11-26)

PR [#405](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/405) merged as [6ce5423e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6ce5423ef2a848e64a69387610f99d20ba4a607e). Native setup no longer treats a positive-revision local agent journal as proof that a worker is connected. It now verifies the authenticated `GET /v1/health` response and requires the exact cluster ID, `ready` status and state schema. Regression coverage rejects wrong cluster, status and schema responses.

Exact checks for the PR head passed: [Native runtime/source/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45853993836), [Kubernetes contracts/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45853993755) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45853993732). The Native run's `test` and `real-etcd` jobs succeeded; `real-vm` and `real-PITR` were skipped. These are code-hardening checks only: no Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with non-immutable metadata and unsigned assets. A new candidate must be built from [6ce5423ef2a848e64a69387610f99d20ba4a607e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6ce5423ef2a848e64a69387610f99d20ba4a607e) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the production decision remains no-go. HA, multi-host and Kubernetes-production remain deferred.


## Latest runtime handoff — PR #408 (2026-11-26)

PR [#408](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/408) merged as [cc0c5b5e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cc0c5b5e835712b819ec227c5d6ca4d7094467ee). The Native agent now validates every persisted journal allocation before startup and every newly accepted journal before persistence. Allocation identity, node ownership, desired/phase values, port bounds, timestamps, resource specification and map-key consistency fail closed with JOURNAL_RECORD_INVALID; malformed durable state cannot reach reconciliation.

Exact checks for the PR head passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45856235848), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45856235446) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45856235860). The Native run's test and real-etcd jobs succeeded; real-vm and real-PITR were skipped. These are CI/code-hardening checks only: no Single-Host production gate closed.

The published v0.2.0-dev.4-test.17 candidate remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296, with non-immutable metadata and unsigned assets. A new immutable candidate must be built from [cc0c5b5e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cc0c5b5e835712b819ec227c5d6ca4d7094467ee) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. productionReady=false; the production decision remains no-go. HA, multi-host and Kubernetes-production remain deferred.


## Latest persistence hardening handoff — PR #410 (2026-11-26)

PR [#410](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/410) merged as [247dd11a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/247dd11a32cfbedd7fb4f7f056b49f0f672e2144). Native etcd state reads now use the strict JSON contract, so unknown persisted state fields fail closed before inventory validation or reconciliation. The first PR attempt exposed an incorrectly escaped JSON fixture and failed at compile; corrected commit `998bef39f58ec5d29002405b4adcc38f0f2a2c17` passed.

Corrected checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45863201801), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45863201851) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45863201751). The Native test and real-etcd jobs succeeded; real-vm and real-PITR were skipped. This is CI/code-hardening evidence only: no Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with non-immutable metadata and unsigned assets. A new immutable candidate must be built from [247dd11a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/247dd11a32cfbedd7fb4f7f056b49f0f672e2144) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.



## Latest Native runtime hardening — PR #412 (2026-11-26)

PR [#412](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/412) merged as [`1f722497`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1f722497196366881136689d6dad30659abb22e8). The Docker adapter now validates the cluster identity with `model.ValidID` before API negotiation or container-name prefix slicing and returns `CLUSTER_ID_INVALID` without touching Docker for malformed identities. A negative regression test verifies that no adapter request is made.

Exact checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45871614939), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45871614507) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45871614434). The Native run's `real-vm` and `real-PITR` jobs were skipped. This is runtime/security hardening evidence only; no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. A new immutable candidate must be built from `1f722497196366881136689d6dad30659abb22e8` before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this change. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.


## Latest Native allocation safety handoff — PR #414 (2026-11-26)

PR [#414](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/414) merged as [`940682d8`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/940682d868cce16e77bc4f6549c2bd14e6e25b3c). Allocation node selectors are now enforced at both boundaries: the agent rejects a pinned selector that differs from the selected node, and persisted state validation rejects the mismatch before reconciliation. Regression tests cover the assignment and inventory paths.

Exact checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45879376876), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45879376935) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45879377042). The Native `real-vm` and `real-PITR` jobs were skipped. This is runtime/state hardening evidence only; no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. A new immutable candidate must be built from `940682d868cce16e77bc4f6549c2bd14e6e25b3c` before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this change. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.


## Latest Native setup hardening — PR #429 (2026-11-27)

[PR #429](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/429) merged as [6cb1436f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6cb1436fc5bf458defeb8260bc75901ae3e96599). The `werft setup --bundle` path now persists the private worker join bundle before registering the node in the control-plane state. A local write failure therefore cannot leave an enrolled worker without usable credentials. Regression tests cover write-before-register ordering and fail-closed registration.

Corrected PR checks passed: [Native/runtime including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45925849361), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45925849407) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45925849350). A previous native attempt exposed an invalid test fixture; it was corrected before merge. real-vm and real-PITR remain skipped, so no live Single-Host production gate closed.

The old v0.2.0-dev.4-test.17 candidate remains stale, non-immutable and unsigned. Build the next immutable candidate from `6cb1436fc5bf458defeb8260bc75901ae3e96599`; productionReady=false and the production decision remains no-go. HA, multi-host and Kubernetes-production remain deferred.

## Latest Native security handoff — PR #431 (2026-11-27)

[PR #431](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/431) merged as [e42ee2a1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e42ee2a1f9aff03abc6a7b23d130e4d74554f22c). Native join-bundle persistence now uses exclusive creation: an existing destination or symlink cannot be replaced, and node registration remains fail-closed. Regression coverage verifies private permissions, exclusive creation, symlink rejection and that registration is not called after a destination collision.

Exact checks passed: [Native/runtime including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45931400751), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45931400814) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45931400747). The Native test and real-etcd jobs succeeded; real-vm and real-PITR were skipped. This is security/reliability evidence only: no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. Build the next immutable candidate from `e42ee2a1f9aff03abc6a7b23d130e4d74554f22c` before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Latest CI/QA handoff — PR #433 (2026-11-27)

[PR #433](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/433) merged as [b97963a7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b97963a7a43349ef3c66e1f26a62af858129a3de). The Native post-install package smoke test no longer contains a duplicated `werft --help` invocation on one shell line; the installed CLI contract is now explicit and deterministic.

Exact checks passed: [Native/runtime including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45937156110), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45937156087) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45937156140). The Native test and real-etcd jobs succeeded; real-vm and real-PITR were skipped. This is CI/QA evidence only: no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. Build the next immutable candidate from `b97963a7a43349ef3c66e1f26a62af858129a3de` before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this workflow correction. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.
## Latest Supply-Chain handoff — PR #435 (2026-11-27)

[PR #435](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/435) merged as [06f9850b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/06f9850bbd97f74682b9d8d84af6d271dbc4e9d7). The Native SPDX SBOM now records the exact SHA-256 checksum of the Debian package in the root package entry and its package comment. Regression tests cover deterministic checksum binding and the generated document shape.

Exact checks passed: [Native/runtime including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45942567592), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45942567598) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45942567619). The Native test and real-etcd jobs succeeded; real-vm and real-PITR were skipped. This is supply-chain hardening evidence only: no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. A new immutable candidate must be built from `06f9850bbd97f74682b9d8d84af6d271dbc4e9d7` before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this SBOM change. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Native Docker-runtime hardening — PR #500 (2026-11-28)

[PR #500](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/500) merged as [3544da5b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3544da5bc9807f6fa6e7a5398e5417b0073e9d7e). Docker container-name path construction is now total for malformed short cluster IDs: the adapter returns the existing fail-closed `CLUSTER_ID_INVALID` error instead of panicking while slicing the identifier. Regression coverage proves that both `Ensure` and `Stop` reject the invalid configuration before any Docker adapter mutation.

Exact checks passed: [Native runtime/package workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664413) with [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664413/job/140857719106) and [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664413/job/140857719332), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664411/job/140857719214) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664373/job/140857719069). The Native `real-vm` and `real-PITR` jobs were skipped. These are automated reliability/security checks only; no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. Build the next immutable candidate from [3544da5b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3544da5bc9807f6fa6e7a5398e5417b0073e9d7e) before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.



## Native Docker log-read hardening — PR #502 (2026-11-28)

[PR #502](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/502) is merged in [7a0c7ca35ab9730c995de1aa811f05cd94a64608](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7a0c7ca35ab9730c995de1aa811f05cd94a64608). The exported Docker runtime method `Logs` now validates allocation IDs before container-name/path construction. Empty, short, non-hex and path-like IDs fail closed with `ALLOCATION_ID_INVALID` without reaching the Docker adapter; regression coverage is in `internal/engine/docker_test.go`.

Automated evidence: Native [run 46109665119](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119) passed (test [140870152506](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870152506), real-etcd [140870152325](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870152325)); real-vm [140870663493](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870663493) and real-PITR [140870663191](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870663191) were skipped. Kubernetes contracts [140870152159](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665047/job/140870152159) and Source/Privacy [140870152092](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665063/job/140870152092) passed.

This is runtime/security hardening only. It closes no live Single-Host Production gate. The historical v0.2.0-dev.4-test.17 candidate remains stale, unsigned and non-immutable; productionReady remains false/no-go. The next candidate must be built from the current Native runtime commit above. HA/Multi-Host and Kubernetes-Production remain deferred.


## 2026-11-28 – PostgreSQL-Readiness Exec-ID-Härtung (PR #504)

[PR #504](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/504) wurde als [bdd0e5496272874b61c4ab6d8a107674397ff54c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bdd0e5496272874b61c4ab6d8a107674397ff54c) in \`main\` übernommen. Der PostgreSQL-Readiness-Pfad akzeptiert Docker-Exec-IDs vor der Interpolation in \`/exec/<id>/start\` und \`/exec/<id>/json\` nur noch als exakt 64-stellige Kleinbuchstaben-Hexwerte. Regressionstests decken nicht-hexadezimale, zu kurze, zu lange und pfadartige Daemon-Antworten ab und stellen sicher, dass kein Start-Request gesendet wird.

Die automatisierten Nachweise sind grün: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034851) (Test-Job [140899229674](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034851/job/140899229674), real-etcd [140899229518](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034851/job/140899229518)), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034856/job/140899229400) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034849). Real-vm und real-PITR wurden übersprungen; dadurch wurde kein Live-Gate geschlossen.

Der veröffentlichte Kandidat \`v0.2.0-dev.4-test.17\` bleibt veraltet, unsigniert und nicht unveränderlich. \`productionReady=false\` und No-Go bleiben unverändert; der nächste Kandidat muss aus dem aktuellen Main-Commit gebaut und anschließend auf Ubuntu 24.04 mit \`run_real_vm_e2e=true\` qualifiziert werden. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.



## Native command-response boundary hardening — PR #538 (2026-11-28)

[PR #538](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/538) wurde als [1b97a12d343019868361415bdb9689d135b47732](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1b97a12d343019868361415bdb9689d135b47732) in `main` übernommen. Die Native-Upgrade-/Recovery-Orchestrierung validiert Prozessantworten jetzt an einer zentralen, begrenzten JSON-Grenze. Beschädigtes, nicht-objektförmiges oder nicht parsebares `werft status/health`- bzw. Worker-Status-JSON wird mit stabilen `Blocked`-Fehlern abgewiesen. Die Controller-Statusantwort wird vor Staging und Journal-Erzeugung geprüft, damit keine verwaiste Update-Struktur ohne Journal entsteht; der Worker bleibt vor und nach dem Agent-Stopp fail-closed.

Automatisierte Nachweise: [Native/runtime/source/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46172768442) mit [Test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46172768442/job/141064656602) und [Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46172768442/job/141064656531) erfolgreich; [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46172768394) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46172768430) erfolgreich. Real-vm und Real-PITR wurden übersprungen. Lokal bestanden 118 Ops-Tests, `compileall` und `git diff --check`.

Diese Änderung ist Runtime-/Recovery-Härtung und schließt kein Live-Single-Host-Production-Gate. Der alte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, unsigniert und nicht unveränderlich; ein neuer Kandidat muss aus `1b97a12d343019868361415bdb9689d135b47732` gebaut werden. `productionReady=false`, die Produktionsentscheidung bleibt no-go; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.


## Native single-host release handoff — PR #540 (2026-11-28)

[PR #540](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/540) wurde als [15844736](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/158447367dc64ce4a1e1fe0ae95905ae974801e0) gemergt. Die lokale Demo-Image-Importgrenze verlangt jetzt ein unveränderliches `sha256:`-Image, validiert den Archiv-Digest vor `Docker.Load` und weist nicht-reguläre, leere oder über 256 MiB große Archive fail-closed zurück. Regressionstests decken mutable Metadaten, ungültige Digests und übergroße Archive ab.

Automatisierte Evidenz: [Native/runtime/package Run 46179197810](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197810) mit [Test 141084691541](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197810/job/141084691541) und [Real-etcd 141084691290](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197810/job/141084691290), [Kubernetes-Verträge 46179197845](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197845/job/141084691597) sowie [Source/Privacy 46179197865](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197865/job/141084691572) bestanden. Real-vm und Real-PITR wurden nicht ausgeführt; kein Live-Single-Host-Production-Gate ist geschlossen.

Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, nicht unveränderlich und unsigniert. Der nächste Kandidat muss aus [15844736](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/158447367dc64ce4a1e1fe0ae95905ae974801e0) gebaut und auf dem autorisierten Ubuntu-24.04-Runner mit `run_real_vm_e2e=true` qualifiziert werden. `productionReady=false`; die Produktionsentscheidung bleibt `no-go`. HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native single-host release handoff — PR #544 (2026-11-28)

[PR #544](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/544) wurde als [88fdc4a2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88fdc4a22fc3b501780de4f675d8b56425077300) gemergt. Die lokale Demo-Image-Importgrenze bindet den deklarierten `sha256:`-Image-Digest jetzt an die tatsächlich im Docker-Tar enthaltene Konfigurationsdatei und weist fehlende, doppelte oder abweichende Config-Digests vor `Docker.Load` fail-closed zurück. Regressionstests decken einen ungebundenen Image-Digest ab.

Automatisierte Evidenz: [Native/runtime/package Run 46183655647](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655647) mit [Test 141098615883](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655647/job/141098615883) und [Real-etcd 141098616139](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655647/job/141098616139), [Kubernetes-Verträge 46183655558](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655558/job/141098615625) sowie [Source/Privacy 46183655550](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655550/job/141098615610) bestanden. Real-vm und Real-PITR wurden nicht ausgeführt; kein Live-Single-Host-Production-Gate ist geschlossen.

Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, nicht unveränderlich und unsigniert. Der nächste Kandidat muss aus [88fdc4a2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88fdc4a22fc3b501780de4f675d8b56425077300) gebaut und auf dem autorisierten Ubuntu-24.04-Runner mit `run_real_vm_e2e=true` qualifiziert werden. `productionReady=false`; die Produktionsentscheidung bleibt `no-go`. HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native release-pipeline handoff — PR #547 (2026-11-28)

[PR #547](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/547) wurde als [b2983b58](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b2983b582e43abc9a022ee8571528c6c5e9dbba1) gemergt. Der experimentelle Kandidaten-Workflow baut das Native-Debian-Paket nun zweimal aus demselben Commit-Timestamp, vergleicht die Bytes und veröffentlicht `reproducible-build.json` mit Manifest und Checksums. Ein erster PR-Head scheiterte an einem veralteten Release-Contract; die Korrektur wurde in den finalen Head aufgenommen.

Finale automatisierte Evidenz: [Native/runtime 46188601938](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938) mit [Test 141114022341](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114022341) und [Real-etcd 141114022140](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114022140), [Kubernetes-Verträge 46188601915](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601915) sowie [Source/Privacy 46188601947](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601947) bestanden. Real-vm [141114646809](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114646809) und Real-PITR [141114647530](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114647530) wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen.

Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, nicht unveränderlich und unsigniert. Der nächste Kandidat muss aus [b2983b58](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b2983b582e43abc9a022ee8571528c6c5e9dbba1) gebaut und auf dem autorisierten Ubuntu-24.04-Runner mit `run_real_vm_e2e=true` qualifiziert werden. `productionReady=false`; die Produktionsentscheidung bleibt `no-go`. HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Bounded Load-/Soak-Labormechanik bestanden — PR #616/#617 (2026-11-29)

Der fail-closed Harness aus [PR #616](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/616) wurde im einmaligen Marker-Lauf [46259728355](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355) auf dem unveränderten Main-Commit `14e83ed45216491f47ef72024a4d3b26ffd48448` ausgeführt. Der Ubuntu-24.04-amd64-Runner lief 60 Sekunden mit 1-Sekunden-Intervall und zwei Demo-Replikas. Der Load-/Soak-Job [141337025854](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355/job/141337025854) meldet 56/56 ready Samples, 112 erfolgreiche Requests, null Health-/Request-Fehler, 7.316 KiB RSS-Wachstum bei einem Grenzwert von 16.384 KiB und `leakCheck=passed`; die höchste gemessene Service-CPU lag bei 1,5 %. Native-Test [141336406620](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355/job/141336406620) und Real-etcd [141336406737](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355/job/141336406737) bestanden ebenfalls.

Das Evidence-Artefakt [15309955750](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46259728355/artifacts/15309955750) hat Digest `sha256:0747188e49d0a8b14cdadbd7a183e27336e4c3339837abeef5096ec7886b8c46`; das kandidatengebundene Paket hat SHA-256 `7a9829c0efa10203c3d3f66b996aa14ac48bffcad5b08df5d960886a14448b13`. Die maschinenlesbare Evidence trägt `productionReady=false` und `unqualified-lab-mechanics-only; not production evidence`. Damit sind die bounded Mechanics der Countdown-Punkte 81–86 dokumentiert. Punkt 87 (explizite Fehlerjournal-/Leak-Review), immutable RC, SBOM, Signierung/Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go/No-Go bleiben offen; der Countdown steht bei **63/100**. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.


Der Tracker-Handoff ist in [PR #617](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/617) dokumentiert; der exakte Kandidaten-Commit bleibt `14e83ed45216491f47ef72024a4d3b26ffd48448`.


## Negativer Journal-/Leak-Review-Lauf — [PR #623](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/623) (2026-11-29)

Der Merge-Commit [97a5d2b0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/97a5d2b08c674ce7e4c1e38dcf1bcaf75bd71082) trug den exakten Marker `[run-real-load-soak]`; damit wurde der Live-Lauf [46263773731](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46263773731) auf dem frischen Ubuntu-24.04-amd64-Runner tatsächlich ausgeführt. Der Job [141349754369](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46263773731/job/141349754369) lief 60 Sekunden mit 56/56 ready Samples, 112/112 erfolgreichen Requests, null Health-/Request-Fehlern und 6.644 KiB RSS-Wachstum unter dem Grenzwert von 16.384 KiB. Der Leak-Marker-Zähler war null.

Der Review blieb jedoch fail-closed: `errorLines=1`, `knownTransientMarkers=0`, `unexpectedErrorLines=1`, `leakMarkers=0`, daher `errorLogReview.review=failed`. Die Evidence [15311471789](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46263773731/artifacts/15311471789) hat Digest `sha256:9d1f891049cc969a7f0ad29e2bfa32d67c07ab3b4a42137c9d0b397fca0d43db` und bindet Paket-SHA-256 `b9e1a352d41a4fb573a563e40893ca605b2bd07db09f8885c1b2ba8fa28bf8e5` sowie den Quell-Commit. Der einzelne Fehler-Marker ist nicht identifiziert; er wird nicht weiter freigeschaltet. Punkt 87 bleibt offen, der Countdown bleibt **63/100**, und `productionReady=false`/No-Go bleiben unverändert.


## Supply-Chain-Preflight und apt-Retry-Härtung synchronisiert (2026-12-01)

PR #639 (Merge [34a0b627](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/34a0b6273e6c7c72763cf738b3ead65c99c34f54)) ergänzt den fail-closed Contract `scripts/check-native-supply-chain-contract.py`; PR #641 (Merge [7a7cde08](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7a7cde0820bc1dd7ab6116eff0a8f4748cfa78bf)) macht den apt-basierten Paket-Smoke-Test auf ephemeren Ubuntu-Runnern durch begrenzte Mirror-Retries reproduzierbarer. Die zugehörigen PR-Prüfungen liefen für Test, Real-etcd, Contracts und Source-/Privacy-Audit erfolgreich; die Live-Jobs bleiben ohne unveränderlichen RC übersprungen.

Diese Änderungen sind Preflight-/CI-Härtung. Gate 88 (RC-spezifische Security-/Dependency-/Negative-Authorization-Evidence), Gate 89 (RC-gebundene SBOM) und Gate 90 (signierte Artefakte/Provenienz) bleiben offen. Der aktuelle Live-Nachweis stammt weiterhin vom unqualifizierten Laborlauf [46648790536](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46648790536) auf Commit `e9e9df3286a14b6268b994fef920cd3c5ce9365f`; er darf nicht auf `7a7cde08` übertragen werden. Countdown **64/100**, `productionReady=false`, Entscheidung `no-go`; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.


## Reproducible-Build-Evidence fail-closed gebunden (2026-12-01)

[PR #644](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/644) wurde als [f0c4c543](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f0c4c5433ca3961f784b3df850602623f98a3adc) gemergt. Der Native-Supply-Chain-Contract verlangt jetzt zusätzlich `evidence/reproducible-build.json` und prüft Source-Commit, Paket-SHA-256 sowie `reproducible=true`. Manipulierte Reproduzierbarkeitsdaten werden durch Regressionstests blockiert.

Die PR-Prüfungen [Native 46685160989](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46685160989), [Contracts 46685160902](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46685160902) und [Source-/Privacy-Audit 46685160952](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46685160952) bestanden; Real-etcd war erfolgreich. Diese Änderung ist weiterhin nur ein fail-closed Preflight: Gates 88–90 bleiben offen, weil kein unveränderlicher RC mit verifizierter Signatur/Provenienz live nachgewiesen wurde. Countdown **64/100**, `productionReady=false`.

## Native Control-Plane-Transport-Härtung — PR #667 (2026-12-04)

[PR #667](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/667) wurde als [c3ad3e62](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c3ad3e623edb314cd6d17ae65d65443bd072b58c) gemergt. Der mTLS-Control-Plane-Client deaktiviert jetzt ambienten `HTTP_PROXY`/`HTTPS_PROXY`-Proxy-Fallback durch `Proxy: nil`; ein Regressionstest verhindert eine spätere Aufweichung. Native [47329145634](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47329145634), Kubernetes/Contracts [47329145288](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47329145288), Source/Privacy [47329145725](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47329145725) sowie die Post-Merge-Läufe [47329583590](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47329583590), [47329583615](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47329583615) und [47329583572](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47329583572) bestanden. Diese Härtung ist Security-/Runtime-Preflight; sie schließt kein Live-Single-Host-Production-Gate. Der unveränderte RC-Kandidat bleibt `db27ffd4`, `v0.2.0-rc.1` ist weiterhin nicht erstellt, Countdown **64/100**, `productionReady=false`.

## Same-commit-RC-Evidence-Konsolidierung — PR #694 (2026-12-04)

[PR #694](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/694) wurde als Merge [4bce48b2d6f032e601980e74910958017e601615](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4bce48b2d6f032e601980e74910958017e601615) übernommen. Der neue fail-closed Checker \
`scripts/check-native-rc-evidence-consolidation.py` bindet für den unveränderten RC \
`v0.2.0-rc.1` den Tag, den Quell-Commit, Paket-/Artefakt-Digests, die Live-Qualification und die Operator-Dokumentation an denselben Kandidaten. CI erzeugt dafür \
`evidence/native-rc-evidence-consolidation.json`; ein blockierter Bericht ist zulässig und bleibt \
`productionReady=false`.

Die Prüfung qualifiziert den RC nicht: Die Native-Qualification-Datei ist nicht an den RC-Commit gebunden, die GitHub-Pre-Release meldet `immutable=false` und enthält keine Assets. Punkte 91–95, Maintainer-Review, Nutzerfeedback und Go/No-Go bleiben offen. Die taggebundenen RC-Digests bleiben unverändert: Source \
`db27ffd49965aea952e13826e0899960b4a5898a`, Paket \
`82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`, RC-Artefakt \
`sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`. \
`productionReady=false`, Entscheidung `no-go`; HA/Multi-Host/Kubernetes-Production bleiben zurückgestellt.


## Native etcd-State-Identitäts-Härtung — PR #699 (2026-12-05)

PR [#699](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/699) wurde als [e4f8fbf0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e4f8fbf07f8e702bd647ba3b3a26f59379f3b30b) gemergt. Der Native-etcd-Adapter akzeptiert Range-State nur noch, wenn die Antwort exakt den erwarteten Base64-State-Key enthält; Txn-Antworten mit Revision 0 oder ungültiger Revision werden fail-closed abgewiesen. Regressionstests decken falsche Schlüssel und ungültige Revisionen ab.

Die PR-Checks [Native/runtime 47450589517](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47450589517), [Kubernetes/Contracts 47450589595](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47450589595) und [Source/Privacy 47450589504](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47450589504) sowie die Post-Merge-Läufe [Native/runtime 47451356357](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47451356357), [Kubernetes/Contracts 47451356297](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47451356297) und [Source/Privacy 47451356310](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47451356310) bestanden; der Native-Lauf enthielt einen erfolgreichen real-etcd-Job. Privilegierte Real-VM-, Upgrade/Rollback-, Load/Soak- und PITR-Jobs wurden planmäßig übersprungen. Diese Härtung ist keine RC-Evidence und schließt kein Production-Gate; RC1 bleibt unverändert, Countdown **84/100**, `productionReady=false`. HA/Multi-Host/Kubernetes-Production bleiben zurückgestellt.


## Safefile-Parent-Grenze gehärtet — PR #716 (2026-12-05)

PR [#716](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/716) wurde als Merge [9d6725d6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9d6725d64f662c6dd5ff6d16b184bb7601d8056a) übernommen. Die safefile-Schicht prüft bei atomaren Schreibvorgängen jetzt den direkten Ziel-Parent auf Root-/Service-Ownership und weist Group-/Other-writable-Verzeichnisse fail-closed zurück; Root-owned sticky-Verzeichnisse wie /tmp bleiben als sichere Staging-Eltern zulässig. Für schreibgeschützte Zugriffe bleiben private, anwendungsbesessene Volume-Daten lesbar, während Symlink- und writable-Parent-Prüfungen für die gesamte Kette aktiv bleiben. Der Regressionstest TestRefusesWritableParent deckt die Umleitung über ein group-writable Verzeichnis ab.

Die PR-Nachweise sind GitHub-native: Native/runtime [47482305689](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305689) mit Test [145555922923](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305689/job/145555922923) und Real-etcd [145555923226](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305689/job/145555923226), Kubernetes/Contracts [47482305559](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305559) sowie Source/Privacy [47482305558](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305558) bestanden. Die privilegierten Real-VM-, Upgrade/Rollback-, PITR- und Load/Soak-Jobs wurden im PR-Kontext planmäßig übersprungen; sie sind kein Live-Production-Nachweis.

Die Änderung ist nach dem RC-Freeze erfolgt und qualifiziert v0.2.0-rc.1 nicht nach. RC-Tag, RC-Commit und Artefaktdigests bleiben unverändert; productionReady=false, Countdown 84/100, No-Go und offene Punkte 10, 11, 12, 13, 57, 58, 91–100 bleiben bestehen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.
